from itertools import product

import pytest

from huang_hurwitz.braid import ArtinBraidModel
from huang_hurwitz.braid_sphere import DiskBraidSphereModel,_key


@pytest.mark.parametrize('strands,bound',[(3,4),(6,3)])
def test_exact_sphere_center_keys_match_faithful_artin_partition(strands,bound):
    model=DiskBraidSphereModel(strands)
    reference=ArtinBraidModel(strands)
    forward,back={},{}
    letters=tuple(range(1,strands))+tuple(range(-strands+1,0))
    for n in range(bound+1):
        for w in product(letters,repeat=n):
            if any(a==-b for a,b in zip(w,w[1:])):
                continue
            word=model.word(*w)
            a,b=model.canonical_key(word),reference.canonical_key(word)
            assert forward.setdefault(a,b)==b
            assert back.setdefault(b,a)==a


def test_full_center_is_retained_not_merely_a_sphere_quotient():
    model=DiskBraidSphereModel(6)
    z=model.central_full_twist()
    assert _key(6,z.letters)==_key(6,())
    assert not model.equal(z,model.identity())
    assert model.canonical_key(z)[0]==30
    assert not model.equal(z.power(2),z)
    assert model.equal(z.multiply(model.word(3)),model.word(3).multiply(z))


def test_noncentral_closed_capping_relation_is_not_killed():
    model=DiskBraidSphereModel(6)
    a=model.word(1,2,3,4).multiply(model.word(5)).multiply(model.word(-4,-3,-2,-1))
    b1=model.word(1,1,2,3).multiply(model.word(4)).multiply(model.word(-3,-2,-1,-1))
    b=model.word(2,1,1,2).multiply(model.word(3)).multiply(model.word(-2,-1,-1,-2))
    c=model.word(2,1).power(6)
    j=a.multiply(b1).multiply(b).multiply(c)
    commutator=j.multiply(c).multiply(j.inverse()).multiply(c.inverse())
    assert commutator.exponent_sum==0
    assert not model.equal(commutator,model.identity())
