#!/usr/bin/env python3
"""Rational normal-arc filling replay on the actual six-punctured sphere.

Stdlib only; no flipper, project model or discovery import. Source-word
identification is checked separately, not inferred from a puncture partition.
"""
import argparse
from collections import defaultdict
from fractions import Fraction as Q
from functools import cmp_to_key, lru_cache
from itertools import permutations, product
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
ARTIFACT=ROOT/"search/matsumoto_filling.json"
TRI=((-12,6,-8),(-11,5,-7),(-10,4,-6),(-9,-1,-5),
     (-4,2,10),(-3,1,9),(-2,0,8),(3,11,7))
VERT=((0,1,4),(1,2,4),(2,3,4),(3,5,4),(1,4,2),(2,4,3),(3,4,5),(4,1,0))
BASE=(0,0,1,1,0,1,1,1,0,1,0,0)
IMAGE=(1,2,3,2,2,1,0,1,1,1,1,1)
WRONG_SIGN_IMAGE=(1,0,1,0,2,1,2,1,1,1,1,1)
H=(1,2,3,4,-5,-4,-3,-2,-1,2,1,1,2,3,-2,-1,-1,-2)
UNIT=((Q(0),Q(0)),(Q(1),Q(0)),(Q(0),Q(1)))


def norm(e):return e if e>=0 else ~e
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def qpair(x):return [x.numerator,x.denominator]
def canonical(data):return json.dumps(data,indent=2,sort_keys=True,allow_nan=False)+"\n"


def angle_cmp(a,b):
    ha=int(a[1]<0 or (a[1]==0 and a[0]<0))
    hb=int(b[1]<0 or (b[1]==0 and b[0]<0))
    if ha!=hb:return -1 if ha<hb else 1
    det=cross(a,b)
    if not det:raise ValueError("overlapping planar edge rays")
    return -1 if det>0 else 1


def overlay(curves=(BASE,IMAGE),shift=101):
    if type(shift) is not int or shift<=1:
        raise ValueError("invalid exact endpoint shift")
    if (not isinstance(curves,(tuple,list)) or len(curves)!=2 or
            any(not isinstance(w,(tuple,list)) or len(w)!=12 or any(type(x) is not int or x<0 for x in w) for w in curves)):
        raise ValueError("invalid integral normal coordinates")
    edge_sides=defaultdict(list)
    for ti,(edges,vertices) in enumerate(zip(TRI,VERT)):
        for i,e in enumerate(edges):
            edge_sides[norm(e)].append((e,vertices[i],vertices[(i+1)%3],ti,i))
    if len(edge_sides)!=12 or set(v for vs in VERT for v in vs)!=set(range(6)):
        raise ValueError("not the locked sphere triangulation")
    corners=list(range(24));triangles=list(range(8))
    def find(parent,a):
        while parent[a]!=a:parent[a]=parent[parent[a]];a=parent[a]
        return a
    def join(parent,a,b):parent[find(parent,a)]=find(parent,b)
    for sides in edge_sides.values():
        if len(sides)!=2 or sides[0][:3]!=(~sides[1][0],sides[1][2],sides[1][1]):
            raise ValueError("inconsistent oriented sphere gluing")
        _,_,_,ti,i=sides[0];_,_,_,tj,j=sides[1]
        join(triangles,ti,tj)
        join(corners,3*ti+i,3*tj+(j+1)%3)
        join(corners,3*ti+(i+1)%3,3*tj+j)
    corner_classes={v:{find(corners,3*ti+i) for ti,vs in enumerate(VERT) for i,x in enumerate(vs) if x==v}
                    for v in range(6)}
    if (len({find(triangles,i) for i in range(8)})!=1 or
            any(len(x)!=1 for x in corner_classes.values()) or
            len({next(iter(x)) for x in corner_classes.values()})!=6):
        raise ValueError("disconnected surface or inconsistent vertex links")
    intervals=defaultdict(list);all_faces=[];crossings=[];rows=[]
    curve_adj=[defaultdict(set),defaultdict(set)]
    rotations={}
    for ti,(edges,vertices) in enumerate(zip(TRI,VERT)):
        points={('v',v):UNIT[i] for i,v in enumerate(vertices)}
        sides=[];arcs=[[],[]]
        for i,e in enumerate(edges):
            slots=[(Q(0),('v',vertices[i])),(Q(1),('v',vertices[(i+1)%3]))]
            n=norm(e)
            for color,w in enumerate(curves):
                for k in range(1,w[n]+1):
                    t=Q(k,w[n]+1) if color==0 else Q(shift*k+1,shift*(w[n]+1))
                    if e<0:t=1-t
                    key=('e',n,color,k)
                    points[key]=tuple((1-t)*UNIT[i][z]+t*UNIT[(i+1)%3][z] for z in range(2))
                    slots.append((t,key))
            slots.sort()
            if any(a[0]==b[0] for a,b in zip(slots,slots[1:])):
                raise ValueError("coincident curve endpoints")
            sides.append(slots)
        for color,w in enumerate(curves):
            ns=[norm(e) for e in edges]
            for i in range(3):
                num=w[ns[i]]+w[ns[(i+1)%3]]-w[ns[(i+2)%3]]
                if num<0 or num%2:raise ValueError("normal-arc triangle constraint failed")
                for k in range(1,num//2+1):
                    ends=[]
                    for side,local in ((i,w[ns[i]]-k+1),((i+1)%3,k)):
                        e,n=edges[side],ns[side]
                        r=local if e>=0 else w[n]-local+1
                        ends.append(('e',n,color,r))
                    arcs[color].append([(Q(0),ends[0]),(Q(1),ends[1])])
        tcross=[]
        for color in (0,1):
            for i,aa in enumerate(arcs[color]):
                a,b=[points[x[1]] for x in aa[:2]]
                for bb in arcs[color][i+1:]:
                    c,d=[points[x[1]] for x in bb[:2]]
                    u,v,w=sub(b,a),sub(d,c),sub(c,a);den=cross(u,v)
                    if den and 0<cross(w,v)/den<1 and 0<cross(w,u)/den<1:
                        raise ValueError("normal arcs of one curve self-intersect")
        for ai,aa in enumerate(arcs[0]):
            a,b=[points[x[1]] for x in aa[:2]]
            for bi,bb in enumerate(arcs[1]):
                c,d=[points[x[1]] for x in bb[:2]]
                u,v,w=sub(b,a),sub(d,c),sub(c,a);den=cross(u,v)
                if den:
                    t,s=cross(w,v)/den,cross(w,u)/den
                    if 0<t<1 and 0<s<1:
                        key=('x',ti,ai,bi)
                        points[key]=(a[0]+t*u[0],a[1]+t*u[1])
                        aa.append((t,key));bb.append((s,key))
                        tcross.append(key);crossings.append(key)
        adjacency=defaultdict(set);boundary=[]
        def edge(a,b,color=None):
            if a==b:raise ValueError("degenerate planar edge")
            adjacency[a].add(b);adjacency[b].add(a)
            if color is not None:
                curve_adj[color][a].add(b);curve_adj[color][b].add(a)
        for side,slots in enumerate(sides):
            for (_,a),(_,b) in zip(slots,slots[1:]):
                edge(a,b);boundary.append((norm(edges[side]),a,b))
        for color,aa in enumerate(arcs):
            for arc in aa:
                arc.sort()
                for (_,a),(_,b) in zip(arc,arc[1:]):edge(a,b,color)
        around={a:sorted(bs,key=cmp_to_key(lambda b,c:angle_cmp(sub(points[b],points[a]),sub(points[c],points[a]))))
                for a,bs in adjacency.items()}
        for x in tcross:rotations[x]=tuple(around[x])
        face_of={};inside={};faces=[]
        for a in sorted(adjacency):
            for b in sorted(adjacency[a]):
                if (a,b) in face_of:continue
                dart=(a,b);cycle=[];darts=[]
                while dart not in face_of:
                    face_of[dart]=len(faces);darts.append(dart);cycle.append(dart[0])
                    x,y=dart;ns=around[y]
                    dart=(y,ns[(ns.index(x)-1)%len(ns)])
                if dart!=darts[0]:raise ValueError("face walk failed to close")
                area=sum(cross(points[x],points[y]) for x,y in darts)
                if not area:raise ValueError("zero-area planar face")
                faces.append((cycle,area))
                if area>0:
                    fid=len(all_faces);inside[len(faces)-1]=fid
                    all_faces.append({'triangle':ti,'cycle':cycle,'area_twice':qpair(area)})
        if sum(area<0 for _,area in faces)!=1 or sum(area for _,area in faces if area>0)!=1:
            raise ValueError("triangle faces do not partition the unit triangle")
        for e,a,b in boundary:
            local=face_of[a,b]
            if local not in inside:raise ValueError("wrong oriented boundary face")
            intervals[(e,tuple(sorted((a,b))))].append(inside[local])
        rows.append({'triangle':ti,'intersections':tcross,
                     'coordinates':[[list(x),qpair(points[x][0]),qpair(points[x][1])] for x in tcross],
                     'positive_faces':[all_faces[inside[k]] for k in sorted(inside)]})
    parent=list(range(len(all_faces)))
    def root(a):
        while parent[a]!=a:parent[a]=parent[parent[a]];a=parent[a]
        return a
    for adjacent in intervals.values():
        if len(adjacent)!=2:raise ValueError("sphere edge interval not paired twice")
        a,b=map(root,adjacent);parent[a]=b
    regions=defaultdict(list)
    for i in range(len(all_faces)):regions[root(i)].append(i)
    result=[];puncture_owner=defaultdict(set)
    for ids in sorted(regions.values()):
        vs=sorted({x[1] for i in ids for x in all_faces[i]['cycle'] if x[0]=='v'})
        sides=sum(x[0]=='x' for i in ids for x in all_faces[i]['cycle'])
        for v in vs:puncture_owner[v].add(len(result))
        result.append({'local_faces':ids,'punctures':vs,'curve_sides':sides})
    if set(puncture_owner)!=set(range(6)) or any(len(x)!=1 for x in puncture_owner.values()):
        raise ValueError("a sphere puncture was split between regions")
    # Check that each color really is ONE simple curve, not a multicurve.
    cycles=[];next_node=[]
    for adj in curve_adj:
        if not adj or any(len(v)!=2 for v in adj.values()):raise ValueError("curve is not a closed embedded one-manifold")
        start=min(adj);previous=None;at=start;cycle=[];following={}
        while at not in cycle:
            cycle.append(at);options=sorted(adj[at]-({previous} if previous is not None else set()))
            new=options[0];following[at]=new;previous,at=at,new
        if at!=start or len(cycle)!=len(adj):raise ValueError("normal data contains multiple curve components")
        cyc=[x for x in cycle if x[0]=='x']
        if len(cyc)!=len(crossings):raise ValueError("curve crossing count mismatch")
        cycles.append(cyc);next_node.append(following)
    if not crossings or len(result)!=len(crossings)+2:
        raise ValueError("connected curve graph does not have spherical disk complement")
    # Exact ribbon rotations and a finite upper bound on the colored stabilizer.
    labels={v:i for i,v in enumerate(cycles[0])}
    color_cycles=[[labels[x] for x in cyc] for cyc in cycles]
    rotation=[]
    for x in cycles[0]:
        r=[]
        for neighbor in rotations[x]:
            colors=[i for i,adj in enumerate(curve_adj) if neighbor in adj[x]]
            if len(colors)!=1:raise ValueError("ambiguous curve germ at intersection")
            color=colors[0];r.append((color,1 if next_node[color][x]==neighbor else -1))
        rotation.append(tuple(r))
    def cyclic(w):return min(w[i:]+w[:i] for i in range(len(w)))
    successors=[]
    for cyc in color_cycles:
        successors.append({v:cyc[(i+1)%len(cyc)] for i,v in enumerate(cyc)})
    automorphisms=[]
    for perm in permutations(range(len(crossings))):
        for signs in product((1,-1),repeat=2):
            okay=True
            for color,succ in enumerate(successors):
                inverse={v:k for k,v in succ.items()}
                step=succ if signs[color]>0 else inverse
                if any(perm[succ[v]]!=step[perm[v]] for v in succ):okay=False;break
            if not okay:continue
            if all(cyclic(tuple((color,sign*signs[color]) for color,sign in rotation[v]))==cyclic(rotation[perm[v]])
                   for v in range(len(crossings))):
                automorphisms.append({'vertices':perm,'curve_orientations':signs})
    return {'surface':{'vertices':6,'edges':12,'triangles':8,'Euler':2,
                       'connected':True,'closed_oriented_vertex_links':True},
            'triangles':rows,'intersections':len(crossings),'regions':result,
            'empty_bigons':[i for i,r in enumerate(result) if r['curve_sides']==2 and not r['punctures']],
            'curve_cycles':color_cycles,'rotations':rotation,'colored_ribbon_automorphisms':automorphisms}


@lru_cache(maxsize=1)
def _baseline():
    data=overlay()
    if data['intersections']!=4 or len(data['regions'])!=6 or data['empty_bigons']:
        raise ValueError("the locked pair is not a minimal four-intersection filling pair")
    if any(len(r['punctures'])!=1 for r in data['regions']):raise ValueError("complementary disk does not contain exactly one branch point")
    wrong=overlay((BASE,WRONG_SIGN_IMAGE))
    if wrong['intersections']!=2 or not any(len(r['punctures'])>1 for r in wrong['regions']):
        raise ValueError("wrong-sign nonfilling negative control failed")
    steps=[]
    def record(operation,before,after):
        steps.append({'position':len(steps),'operation':operation,'input':before,'output':after,'checker':True})
    record('closed-oriented-sphere-and-vertex-links',{'triangles':TRI,'triangle_vertices':VERT},data['surface'])
    for i,row in enumerate(data['triangles']):
        record('rational-triangle-face-partition',
               {'edges':TRI[i],'vertices':VERT[i],'normal_vectors':(BASE,IMAGE),'endpoint_shift':101},row)
    record('oriented-edge-interval-gluing',{'local_partitions':list(range(8))},
           {'regions':data['regions'],'sphere_crossings':4,'regions_count':6,'empty_bigons':[]})
    record('two-simple-curves-and-ribbon-rotations',{'normal_vectors':(BASE,IMAGE)},
           {'curve_cycles':data['curve_cycles'],'rotations':data['rotations']})
    record('complete-colored-ribbon-automorphism-enumeration',
           {'vertex_permutations':24,'independent_curve_orientation_choices':4,
            'preserve_surface_orientation':True,'preserve_each_curve':True},
           {'automorphisms':data['colored_ribbon_automorphisms']})
    record('wrong-sign-nonfilling-negative-control',{'image':WRONG_SIGN_IMAGE,'factor_word':[1,2]},
           {'intersections':wrong['intersections'],'regions':wrong['regions'],'fills':False})
    return {'schema':'huang-hurwitz/sphere-filling-controls/v1',
            'relation_registry':'sphere-normal-arc-filling/v1',
            'input':{'triangles':TRI,'triangle_vertices':VERT,'base':BASE,'image':IMAGE,
                     'source_h':H,'h_factor_word':[-1,2],'symmetric_lift_index':[-3,4],'endpoint_shift':101},
            'scope':{'rational_geometry_only':True,'flipper_imported':False,
                     'source_identification_checked_separately':True,'closed_cover_geometry_formalized':False,
                     'whole_ambient_centralizer_formalized':False,'Hurwitz_certificate':False},
            'overlay':data,'steps':steps}


def expected():return json.loads(canonical(_baseline()))
def verify(data):
    if canonical(data)!=canonical(_baseline()):raise ValueError("sphere filling replay mismatch")
    return len(data['overlay']['regions'])


def main():
    parser=argparse.ArgumentParser(description=__doc__);mode=parser.add_mutually_exclusive_group()
    mode.add_argument('--write',action='store_true');mode.add_argument('--check',action='store_true')
    args=parser.parse_args()
    if args.write:ARTIFACT.write_text(canonical(expected()))
    count=verify(json.loads(ARTIFACT.read_text()))
    print(f'PASS independent rational filling replay:4 crossings,{count} disks,one branch point per disk')
    print('Scope: source identification external; closed covering and marked finite-centralizer arguments ordinary.')


if __name__=='__main__':main()
