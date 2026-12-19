"""Exact disk braids via one-extra-puncture capping plus exponent sum.

B_n/<Delta_n^2> embeds as the stabilizer of the added puncture in
Mod(S_0,n+1). The missing central power is recovered by exponent sum,
since exp(Delta_n^2)=n(n-1). This is NOT the capping to closed Gamma_2.
"""

from dataclasses import dataclass
from functools import lru_cache

import flipper

from .braid import ArtinBraidModel


@lru_cache(maxsize=8)
def _chart(strands):
    surface=flipper.load(f'SB_{strands+1}')
    generators=tuple(surface.mapping_class(f's_{i}').inverse() for i in range(strands-1))
    return surface,generators


@lru_cache(maxsize=256)
def _key(strands,word):
    surface,generators=_chart(strands)
    value=surface.triangulation.id_encoding()
    for letter in word:
        g=generators[abs(letter)-1]
        value=value*(g if letter>0 else g.inverse())
    return tuple(value.identify())


@dataclass(frozen=True,slots=True)
class DiskBraidSphereModel(ArtinBraidModel):
    """Faithful B_n model retaining the full center, for n>=3."""

    def __post_init__(self):
        super(DiskBraidSphereModel,self).__post_init__()
        if self.strands<3:
            raise ValueError('the sphere chart requires n>=3')

    def canonical_key(self,element):
        self._validate(element)
        return element.exponent_sum,_key(self.strands,element.letters)

    def descriptor(self):
        return {'kind':'disk_braid_sphere_exponent','strands':self.strands,
                'surface':f'SB_{self.strands+1}','flipper_version':flipper.__version__,
                'positive_letter':'inverse of flipper encode_halftwist(+1)',
                'equality':'exact sphere key curves plus integer Artin exponent sum',
                'kernel_of_sphere_projection':'<Delta^2>, exponent strands*(strands-1)',
                'multiplication':'(left*right)(curve)=left(right(curve))'}
