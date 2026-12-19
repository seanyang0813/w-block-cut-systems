"""Actual deck involution on the unframed Brunnian SOURCE subgroup.

The deck swaps the objects and boundary units. It does not act on the
entire one-boundary capping kernel. First normalize the genuine boundary
power, then read the source loop; retain the second framing as a check.
The free-factor theorem is an external ordinary Dyer--Scott application,
not a conclusion of these finite full-word calculations.
"""
from dataclasses import dataclass
from functools import lru_cache

from .free_group import FreeGroupAutomorphism, FreeWord
from .matsumoto_two_boundary_stabilizer import push_action, source_word
from .pointed_outer import reduce_closed_surface_word
from .two_boundary_groupoid import (
    B, F, U, P, SECOND, TO_NEW, TO_OLD, BoundaryAction,
    old_deck, positive_boundary_twists,
)


def _inner(w, basis=F):
    return FreeGroupAutomorphism(tuple(w*x*w.inverse() for x in basis))


@lru_cache(maxsize=1)
def deck_data():
    d=TO_NEW.compose(old_deck()).compose(TO_OLD)
    delta=_inner(U.inverse()).compose(d)
    ell=B.inverse()
    if delta.apply(P)!=SECOND or delta.apply(SECOND)!=ell*P*ell.inverse() or delta.apply(ell)!=ell or delta.compose(delta)!=_inner(ell):
        raise ValueError("the actual swapped-object deck/arc data are inconsistent")
    return d,delta,ell


def _changed(a,c):
    _,delta,ell=deck_data()
    q=ell.inverse()*delta.apply(c).inverse()
    return (_inner(q).compose(delta).compose(a).compose(delta),
            q*delta.apply(a.apply(ell)))


def deck_conjugate(g):
    a,c=_changed(g.forward,g.arc)
    gi=g.inverse()
    ai,_=_changed(gi.forward,gi.arc)
    return BoundaryAction(a,ai,c)


def _power(g,n):
    if type(n) is not int:
        raise ValueError("boundary exponent must be an integer, not a Boolean")
    if n<0: g,n=g.inverse(),-n
    out=BoundaryAction.identity()
    while n:
        if n%2: out=out.compose(g)
        n//=2
        if n: g=g.compose(g)
    return out


def _inner_witness(images):
    """Complete prefix test in rank four, not a conjugator word ball."""
    for i,image in enumerate(images,1):
        w=image.letters
        if len(w)%2:
            m=len(w)//2
            v=FreeWord(w[:m])
            if w[m]==i and FreeWord(w[m+1:])==v.inverse() and all(
                y==v*FreeWord.generator(j)*v.inverse() for j,y in enumerate(images,1)):
                return v
    return None


def _boundary_exponent(images):
    v=_inner_witness(images)
    if v is None:
        raise ValueError("marked Brunnian condition did not give a genuine boundary power")
    if not v.letters: return 0
    if len(v.letters)%len(B.letters):
        raise ValueError("first-cap conjugator is not an integral boundary power")
    n=len(v.letters)//len(B.letters)
    if v.letters[0]==B.inverse().letters[0]: n=-n
    base=B if n>0 else B.inverse()
    if v!=FreeWord(base.letters*abs(n)):
        raise ValueError("first-cap conjugator is not the primitive source boundary")
    return n


@lru_cache(maxsize=None)
def _source_action(letters):
    # Full immutable states are reused when applying tau twice. In
    # particular the target of the first transport is the next source.
    return push_action(letters)


@dataclass(frozen=True)
class BrunnianTransport:
    source: FreeWord
    image: FreeWord
    first_exponent: int
    second_exponent: int
    source_state: BoundaryAction
    deck_state: BoundaryAction
    normalized_state: BoundaryAction
    image_state: BoundaryAction


@lru_cache(maxsize=None)
def _transport(letters):
    w=source_word(letters)
    if reduce_closed_surface_word(w).letters:
        raise ValueError("the deck SOURCE involution is defined only on Brunnian words")
    g=_source_action(w.letters)
    h=deck_conjugate(g)
    e=_boundary_exponent(h.cap_images())
    tp,tm=positive_boundary_twists()
    normalized=h.compose(_power(tp,-e))
    image=normalized.push_loop()
    if reduce_closed_surface_word(image).letters:
        raise ValueError("the swapped marked push ceased to be Brunnian")
    target=_source_action(image.letters)
    difference=normalized.compose(target.inverse())
    f=sum(1 if x>0 else -1 for x in difference.arc.letters if abs(x)==5)
    if difference!=_power(tm,f) or h!=_power(tp,e).compose(target).compose(_power(tm,f)):
        raise ValueError("second framing or exact full deck transport failed")
    return BrunnianTransport(w,image,e,f,g,h,normalized,target)


def brunnian_transport(letters):
    # Validate before the cached call, so booleans/floats cannot alias ints.
    w=source_word(letters)
    return _transport(w.letters)


def brunnian_involution(letters):
    return brunnian_transport(letters).image
