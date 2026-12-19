#!/usr/bin/env python3
"""Exact external source-coordinate check and independent raw lift controls.

Shares flipper with discovery, NOT its rational geometry implementation.
No project or producer import. The marked covering argument is ordinary.
"""
import argparse
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import runpy

import flipper

ROOT=Path(__file__).resolve().parents[1]
G=runpy.run_path(str(ROOT/'scripts/verify_matsumoto_filling.py'))
E=runpy.run_path(str(ROOT/'scripts/verify_matsumoto_elliptic_factor_centralizer.py'))
ARTIFACT=ROOT/'search/matsumoto_filling_source.json'
canonical=G['canonical']


@lru_cache(maxsize=1)
def _baseline():
    geometry=json.loads(G['ARTIFACT'].read_text());G['verify'](geometry)
    if flipper.__version__!='0.15.6':raise ValueError('source-coordinate backend version changed')
    S=flipper.load('SB_6');T=S.triangulation
    if tuple(tuple(e.label for e in t.edges) for t in T.triangles)!=G['TRI']:
        raise ValueError('sphere triangulation changed')
    if tuple(tuple(e.source_vertex.label for e in t.edges) for t in T.triangles)!=G['VERT']:
        raise ValueError('sphere puncture labels changed')
    chain=tuple(S.mapping_class(f's_{i}').inverse() for i in range(5))
    def evaluate(w):
        value=T.id_encoding()
        for x in w:value=value*(chain[x-1] if x>0 else chain[-x-1].inverse())
        return value
    rows=[]
    def record(name,before,after):
        rows.append({'position':len(rows),'operation':name,'input':before,'output':after,'checker':True})
    if not all(chain[i]**2==S.lamination(chr(97+i)).encode_twist(-1) for i in range(5)):
        raise ValueError('right half-twist calibration failed')
    record('native-sphere-and-right-half-twist-calibration',{'surface':'SB_6','version':'0.15.6'},
           {'triangles':G['TRI'],'triangle_vertices':G['VERT'],'five_twist_square_controls':True})
    a,b,c,j,*_=E['V']['sources']()
    base=T(G['BASE'])
    if not base.is_curve() or base.encode_twist(-2)!=evaluate(c):
        raise ValueError('base normal curve is not the source separating twist image')
    cut=[0]*T.zeta
    for e in T.edges:
        if e.label>=0:cut[e.index]=int((e.source_vertex.label in {0,1,2})!=(e.target_vertex.label in {0,1,2}))
    if tuple(cut)!=G['BASE']:raise ValueError('base PL cut identification failed')
    record('source-separating-curve-by-exact-twist-equality',{'source_c':c,'base':G['BASE']},
           {'right_sphere_twist_power':2,'equals_source_c':True,'PL_cut_vertices':[0,1,2]})
    h=E['reduce'](E['inverse'](a)+b)
    image=evaluate(h)(base);wrong=evaluate(a+b)(base)
    if h!=G['H'] or tuple(image.geometric)!=G['IMAGE'] or tuple(wrong.geometric)!=G['WRONG_SIGN_IMAGE']:
        raise ValueError('source conjugator or sign control coordinates failed')
    if base.geometric_intersection(image)!=4 or base.geometric_intersection(wrong)!=2:
        raise ValueError('external intersection cross-check differs from rational overlay')
    record('actual-source-image-and-wrong-sign-control',{'a':a,'b':b,'factor_word':[-1,2],'chain_word':h},
           {'image':G['IMAGE'],'wrong_ab_image':G['WRONG_SIGN_IMAGE'],
            'external_intersection_cross_check':[4,2],'PA_classifier_used':False})
    prior=E['expected']()
    lifts={r['input']['basis_index']:tuple(r['input']['normalizer_word'])
           for r in prior['steps'] if r['operation']=='actual-symmetric-Schreier-lift'}
    hw=E['reduce'](E['inverse'](lifts[3])+lifts[4]);raw=E['chain'](hw)
    difference=E['closed_difference'](raw,h)
    if not difference or len(difference)%2 or E['raw_equal'](raw,h):
        raise ValueError('symmetric transporter was confused with the raw source h')
    if not E['raw_equal'](E['conj'](raw,j),j) or E['raw_equal'](E['conj'](h,j),j):
        raise ValueError('raw elliptic transporter centrality control failed')
    u=E['reduce'](c+E['conj'](j,c));ut=E['conj'](raw,u)
    if not E['raw_equal'](E['conj'](j,ut),ut):raise ValueError('transported paired twist fails raw elliptic symmetry')
    record('actual-symmetric-lift-not-raw-source-lift',{'index':[-3,4],'seven_letter_source_word':hw,
           'raw_symmetric_transporter':raw,'closed_target':h},
           {'even_closed_difference_loop':difference,'raw_source_equals_symmetric':False,
            'symmetric_commutes_j':True,'raw_source_commutes_j':False,'raw_u':u,'raw_transported_u':ut})
    return {'schema':'huang-hurwitz/filling-source-controls/v1',
            'relation_registry':'filling-source-controls/v1','geometry_sha256':sha256(G['ARTIFACT'].read_bytes()).hexdigest(),
            'scope':{'source_coordinates':'exact_external_flipper_0.15.6',
                     'geometry_checker_imports_flipper':False,'marked_geometry_formalized':False,
                     'new_elementary_Hurwitz_certificate':False,'PA_classifier_used':False},'steps':rows}


def expected():return json.loads(canonical(_baseline()))
def verify(data):
    if canonical(data)!=canonical(_baseline()):raise ValueError('filling source/lift controls mismatch')
    return len(data['steps'])


def main():
    parser=argparse.ArgumentParser(description=__doc__);mode=parser.add_mutually_exclusive_group()
    mode.add_argument('--write',action='store_true');mode.add_argument('--check',action='store_true')
    args=parser.parse_args()
    if args.write:ARTIFACT.write_text(canonical(expected()))
    count=verify(json.loads(ARTIFACT.read_text()))
    print(f'PASS filling source coordinates and marked lift:{count} operations; no PA classifier')
    print('Scope: flipper shared for source coordinates; raw Artin controls independent; marked geometry ordinary.')


if __name__=='__main__':main()
