"""Exact source-push decision using the ordinary marked-centralizer theorem.

This is not a search or a Hurwitz-log emitter. The geometric bridge is
proved in reports/MATSUMOTO_FULL_TWO_BOUNDARY_STABILIZER.md.
"""
from .free_group import FreeWord
from .pointed_outer import reduce_closed_surface_word
from .two_boundary_groupoid import BoundaryAction, old_action, old_inverse_action, old_deck, push_basis


def source_word(letters):
    letters = tuple(letters)
    if any(type(x) is not int or not 1 <= abs(x) <= 4 for x in letters):
        raise ValueError("expected signed source PUSH letters 1,...,4, not braid generators")
    return FreeWord.from_letters(letters)


def push_action(letters):
    w = source_word(letters)
    qs = push_basis()
    out = BoundaryAction.identity()
    for x in w.letters:
        out = out.compose(qs[x-1] if x > 0 else qs[-x-1].inverse())
    if out.push_loop() != w:
        raise ValueError("actual source loop disagrees with the requested word")
    return out


def inner_conjugator(automorphism):
    """Complete inner test in F5, with a fully checked witness if positive.

    For an inner action by w, at least one basis letter is different
    from the last letter of w; its reduced image displays all of w.
    Thus finitely many displayed prefixes suffice, without word search.
    """
    if automorphism.rank != 5:
        raise ValueError("expected an exact rank-five automorphism")
    for i, image in enumerate(automorphism.images, 1):
        a = image.letters
        if len(a) % 2 != 1:
            continue
        m = len(a)//2
        w = FreeWord(a[:m])
        if a[m] == i and a[m+1:] == w.inverse().letters and all(
                y == w*FreeWord.generator(j)*w.inverse() for j, y in enumerate(automorphism.images, 1)):
            return w
    return None


def deck_commutator(action):
    a, ai, d = old_action(action), old_inverse_action(action), old_deck()
    return a.compose(d).compose(ai).compose(d)


def symmetric_mod_framing(action):
    return inner_conjugator(deck_commutator(action)) is not None


def push_stabilizes(letters):
    """Decide P_w in the full PURE-Hurwitz stabilizer of the fixed F.

    Completeness uses the ordinary full two-boundary stabilizer theorem,
    not a finite quotient. No global conjugation is included in this
    stabilizer definition. No elementary Hurwitz log is emitted.
    """
    w = source_word(letters)
    if reduce_closed_surface_word(w).letters:
        return False
    return symmetric_mod_framing(push_action(w.letters))
