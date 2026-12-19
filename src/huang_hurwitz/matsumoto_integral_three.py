"""Actual-origin witnesses for the complete integral framed cubic collision.

No zero-arc surrogate is used to realize a basis. Every basis is an
integer product of actual top-kernel origins, retaining all 750 entries.
"""
from copy import deepcopy
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
from math import prod
from pathlib import Path
import json
import logging
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form

from .certificate import certificate_json
from .class_three_groupoid import GroupoidThree,GENERATORS,IDENTITY,fold
from .class_two_groupoid import ia_coordinates,from_ia_coordinates
from .integral_lattice_witness import integer_preimages
from .matsumoto_framed_collision import NORMAL_WORDS
from .matsumoto_finite_three import correction_word
from .matsumoto_source_presentation import generator_words,relation_specs

ROOT=Path(__file__).resolve().parents[2]
SCHEMA="huang-hurwitz/matsumoto-integral-three-collision/v1"
REGISTRY="actual-origin-integral-cubic-module/v1"
LOG=logging.getLogger(__name__)


def decode(d):return GroupoidThree(tuple(tuple(w) for w in d["images"]),tuple(tuple(w) for w in d["inverse_images"]),tuple(d["inverse_arc"]))
def inverse_word(w):return tuple(-x for x in reversed(w))
def conj(a,b):return a.compose(b).compose(a.inverse())
def comm(a,b):return conj(a,b).compose(b.inverse())


def power(s,n):
    if type(n) is not int:raise ValueError("nonintegral word exponent")
    if n<0:s,n=s.inverse(),-n
    out=IDENTITY
    while n:
        if n&1:out=out.compose(s)
        s=s.compose(s);n//=2
    return out


def powers(states,coefficients):
    if len(states)!=len(coefficients):raise ValueError("wrong power-vector dimension")
    out=IDENTITY
    for s,n in zip(states,coefficients):
        if type(n) is not int:raise ValueError("nonintegral power coordinate")
        if n:out=out.compose(power(s,n))
    return out


def top(s):
    if s.inverse_arc[:30]!=(0,)*30:raise ValueError("arc is not trivial through degree two")
    for a,b,e in zip(s.images,s.inverse_images,GENERATORS):
        if a[:30]!=e[:30] or b[:30]!=e[:30] or b[30:]!=tuple(-x for x in a[30:]):
            raise ValueError("not an exact cubic-kernel action")
    return tuple(x for w in s.images for x in w[30:])+s.inverse_arc[30:]


def top_state(values):
    """Algebraic encoding only; actual realization comes from origin witnesses."""
    if len(values)!=750 or any(type(x) is not int for x in values):raise ValueError("bad integral top vector")
    a=tuple(e[:30]+tuple(values[125*i:125*i+125]) for i,e in enumerate(GENERATORS))
    b=tuple(e[:30]+tuple(-x for x in values[125*i:125*i+125]) for i,e in enumerate(GENERATORS))
    return GroupoidThree(a,b,(0,)*30+tuple(values[625:]))


def combine(states,coefficients):
    if len(states)!=len(coefficients) or any(type(x) is not int for x in coefficients):raise ValueError("bad top-kernel combination")
    vectors=[top(s) for s in states]
    return top_state(tuple(sum(c*v[i] for c,v in zip(coefficients,vectors)) for i in range(750)))


def ints(matrix):
    if any(sp.denom(x)!=1 for x in matrix):raise ValueError("nonintegral matrix")
    return [[int(x) for x in row] for row in matrix.tolist()]


def module_lifts(source,u,old):
    z=fold((1,2,3,4)*2,source)
    seeds=[conj(u,s).compose(fold(w,source).inverse()) for s,w in zip(source,NORMAL_WORDS)]
    origins=[z]+seeds
    for x in (1,2,3,-1,-2,-3):
        h=source[abs(x)-1] if x>0 else source[-x-1].inverse()
        origins += [conj(h,s) for s in seeds]
    basis=[powers(origins,[row[j] for row in old["basis_from_origins"]]) for j in range(4)]
    for j,s in enumerate(basis):
        if s.project_two()!=from_ia_coordinates([row[j] for row in old["basis"]]):raise AssertionError("old actual module lift changed")
    return z,seeds,origins,basis


def initial_origins(source,gen,u,old):
    z,seeds,origins,basis=module_lifts(source,u,old)
    records=[];values=[]
    def add(record,s):
        vector=top(s)
        if any(vector):records.append({**record,"vector":list(vector)});values.append(s)
    add({"kind":"source-c"},source[3]);add({"kind":"second-c"},gen[7])
    for i,s in enumerate(origins):
        add({"kind":"origin-reconstruction","index":i},s.compose(powers(basis,old["origin_coordinates"][i]).inverse()))
    for i,j in combinations(range(4),2):add({"kind":"module-commutator","left":i,"right":j},comm(basis[i],basis[j]))
    for action in old["generator_actions"]:
        x=action["source_letter"];h=source[abs(x)-1] if x>0 else source[-x-1].inverse()
        for j in range(4):
            rhs=powers(basis,[row[j] for row in action["matrix"]])
            add({"kind":"module-action","source_letter":x,"basis_index":j},conj(h,basis[j]).compose(rhs.inverse()))
    j=fold((1,2,3,4),source);translations=[comm(j,s) for s in source[:3]]
    zv=ia_coordinates(z.project_two());pivot=next(i for i,x in enumerate(zv) if x)
    for i,j in combinations(range(3),2):
        s=comm(translations[i],translations[j]);v=ia_coordinates(s.project_two());q=sp.Rational(v[pivot],zv[pivot])
        if sp.denom(q)!=1 or v!=tuple(int(q)*x for x in zv):raise AssertionError("source commutator charge changed")
        add({"kind":"translation-commutator","left":i,"right":j,"charge":int(q)},s.compose(power(z,-int(q))))
    abstract=tuple(fold(w,source) for w in generator_words())
    for name,raw,q in relation_specs():
        rel=raw+((6,)*(-q) if q<=0 else (-6,)*q)
        add({"kind":"complete-source-relator","name":name},fold(rel,abstract))
    return records,values,basis


def close_kernel(source,gen,u,old,max_rounds=16):
    LOG.info("reconstructing actual cubic relator origins")
    origins,values,oldbasis=initial_origins(source,gen,u,old)
    rounds=[]
    for depth in range(max_rounds):
        LOG.info("closure round %s: %s actual inputs",depth,len(values))
        a=sp.Matrix.hstack(*(sp.Matrix(top(s)) for s in values))
        a=sp.Matrix(a.rows,a.cols,[int(x) for x in a])
        rows=list(a.T.rref()[1]);columns=list(a.rref()[1]);c=a[:,columns]
        minor=c[rows,:];h=hermite_normal_form(a[rows,:],D=abs(int(minor.det())))
        b=c*(minor.inv()*h)
        if any(sp.denom(x)!=1 for x in b):raise AssertionError("nonintegral lifted HNF")
        b=sp.Matrix(b.rows,b.cols,[int(x) for x in b])
        LOG.info("closure round %s: rank %s; finding integral origin witnesses",depth,b.cols)
        pre=integer_preimages(a,b,rows,columns)
        output=[combine(values,[int(x) for x in pre[:,j]]) for j in range(b.cols)]
        if sp.Matrix.hstack(*(sp.Matrix(top(s)) for s in output))!=b:raise AssertionError("actual-origin basis lost its arc")
        inverse_minor=h.inv()
        inside=inverse_minor*a[rows,:]
        if b*inside!=a or any(sp.denom(x)!=1 for x in inside):raise AssertionError("basis does not contain its inputs")
        actions=[];missing=[];seen=set()
        for x in tuple(y for i in range(1,9) for y in (i,-i)):
            g=gen[abs(x)-1] if x>0 else gen[-x-1].inverse()
            vectors=[conj(g,s) for s in output]
            target=sp.Matrix.hstack(*(sp.Matrix(top(s)) for s in vectors));coords=inverse_minor*target[rows,:]
            valid=b*coords==target and all(sp.denom(v)==1 for v in coords)
            if valid:actions.append({"generator":x,"matrix":ints(coords)})
            else:
                for j,s in enumerate(vectors):
                    v=sp.Matrix(top(s));cc=inverse_minor*v[rows,:]
                    if b*cc!=v or any(sp.denom(z)!=1 for z in cc):
                        key=top(s)
                        if key not in seen:seen.add(key);missing.append((x,j,s))
        if any(h[i,j] for i in range(h.rows) for j in range(i)):raise AssertionError("rank minor is not triangular")
        determinant=prod(int(h[i,i]) for i in range(h.rows))
        LOG.info("closure round %s: rank %s, minor %s, %s signed actions stable, %s new inputs",depth,b.cols,determinant,len(actions),len(missing))
        rounds.append({"position":depth,"operation":"actual-origin-integral-basis-and-orbit-check",
            "basis":ints(b),"basis_from_inputs":ints(pre),"inputs_from_basis":ints(inside),
            "pivot_rows":rows,"minor_determinant":determinant,
            "stable":not missing,"signed_actions":actions,
            "next_inputs":[{"generator":x,"basis_index":j} for x,j,s in missing]})
        if not missing:return {"origins":origins,"rounds":rounds},output,b,rows,inverse_minor,oldbasis
        values=output+[s for x,j,s in missing]
    raise ValueError("integral orbit closure round cap reached; no complete result")


def coordinates(value,basis,rows,inverse_minor):
    v=sp.Matrix(top(value));c=inverse_minor*v[rows,:]
    if basis*c!=v or any(sp.denom(x)!=1 for x in c):raise ValueError("cubic membership has no integer witness")
    return [int(x) for x in c]


@lru_cache(maxsize=1)
def _audit():
    names=("matsumoto_degree_three.json","matsumoto_framed_collision.json","matsumoto_source_presentation.json","matsumoto_class_two_collision.json")
    files={name:json.loads((ROOT/"search"/name).read_text()) for name in names}
    d=files[names[0]];old=files[names[1]];outer=files[names[3]]
    source=tuple(decode(s) for s in d["source_states"]);primitives=tuple(decode(r["state"]) for r in d["primitives"])
    p=primitives[5];r=fold((6,7,-6,-7),primitives)
    targets=[];closures=[]
    for i,u in enumerate((p,p.compose(r))):
        LOG.info("mixed group %s",i)
        gen=source+tuple(conj(u,s) for s in source)
        targets.append(gen);closures.append(close_kernel(source,gen,u,old["modules"][i]))
    hword=correction_word();h=fold(hword,primitives)
    if h.project_two()!=IDENTITY.project_two():raise AssertionError("correction changes lower framed image")
    word=hword+tuple(d["known_conjugator"]["word"]);g=fold(word,primitives)
    if not g.valid():raise AssertionError("corrected actual conjugator lost a boundary or inverse")
    comparisons=[];transport=[]
    for start,end,sign in ((0,1,1),(1,0,-1)):
        LOG.info("checking all eight original generators: group %s to %s",start,end)
        gg=g if sign>0 else g.inverse();cert,topbasis,b,rows,bi,mbasis=closures[end]
        module=old["modules"][end];m=sp.Matrix(module["basis"]);mr=module["pivot_rows"];mi=m[mr,:].inv()
        subst={row["source_index"]+1:tuple(row["source_word"]) for row in outer["source_normalization"] if row["conjugator_sign"]==sign}
        subst[4]=(4,);members=[]
        for j,s in enumerate(targets[start]):
            baseword=(j+1,) if j<4 else NORMAL_WORDS[j-4]
            w=tuple(v for x in baseword for v in (subst[x] if x>0 else inverse_word(subst[-x])))
            residual=conj(gg,s).compose(fold(w,source).inverse())
            v=sp.Matrix(ia_coordinates(residual.project_two()));mc=mi*v[mr,:]
            if m*mc!=v or any(sp.denom(x)!=1 for x in mc):raise AssertionError("lower source membership failed")
            module_coords=[int(x) for x in mc]
            error=residual.compose(powers(mbasis,module_coords).inverse())
            tc=coordinates(error,b,rows,bi)
            if combine(topbasis,tc)!=error:raise AssertionError("positive cubic membership lost inverse arc")
            members.append({"generator_index":j,"target_source_word":list(w),"module_coordinates":module_coords,"top_coordinates":tc})
        comparisons.append({"source_group":start,"target_group":end,"conjugator_sign":sign,"memberships":members})
        cols=[coordinates(conj(gg,s),b,rows,bi) for s in closures[start][1]]
        transport.append(sp.Matrix.hstack(*(sp.Matrix(v) for v in cols)))
    if transport[1]*transport[0]!=sp.eye(44) or transport[0]*transport[1]!=sp.eye(44):raise AssertionError("kernel transports not integral inverses")
    return {"schema":SCHEMA,"relation_registry":REGISTRY,
        "inputs":{name:sha256((ROOT/"search"/name).read_bytes()).hexdigest() for name in names},
        "coordinate_conventions":"five cubic generator images followed by cubic inverse arc, lexicographic triples; 750 integers",
        "kernel_certificates":[v[0] for v in closures],"geometric_word":list(word),"correction_word":list(hword),
        "generator_inclusions":comparisons,"kernel_transports":[ints(v) for v in transport],
        "proof_reference":"reports/MATSUMOTO_INTEGRAL_CUBIC_COLLISION.md",
        "claim_levels":{"actual_origin_lattices_and_inclusions":"exact_external","whole_kernel_presentation_argument":"exact_external"},
        "scope":"Complete integral framed class-three subgroup-image conjugacy by an actual word, not ordered-tuple/Hurwitz or original fibration equivalence.",
        "not_claimed":["Hurwitz equivalence of the original mixed factorizations","Conjugacy of their full geometric generated subgroups",
            "Isomorphism of the original sectioned fibrations","Realizability of arbitrary top tensors",
            "A full Lean formalization or novelty"]}


def audit():return deepcopy(_audit())


def verify(data):
    if certificate_json(data)!=certificate_json(_audit()):raise ValueError("integral cubic collision artifact mismatch")
