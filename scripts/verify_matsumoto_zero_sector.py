#!/usr/bin/env python3
"""Independent tuple-groupoid and full quadratic-Magnus verifier.

No producer/project-model imports, SymPy or flipper. Existing independent
free-word/orbifold primitives are reused. The class-two computation uses
all 25 quadratic Magnus coefficients, not the producer's BCH word scan.
"""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json
import runpy

ROOT = Path(__file__).resolve().parents[1]
K = runpy.run_path(str(ROOT/"scripts/verify_matsumoto_peripheral.py"))
red,inv,sub,comp,cover,orbi_sub,same = (K[k] for k in ("red","inv","sub","compose","cover","orbi_sub","same"))
ID = tuple((i,) for i in range(1,6))
B = (1,-2,3,-4,-1,2,-3,4)
U,V = (-1,2,-3,4),(1,-2,3,-4)
NEW,OLD = ID[:4]+(red(inv(V)+(5,)),),ID[:4]+(V+(5,),)
SECOND = (-5,)+B
PAIRS = tuple(combinations(range(5),2))
EYE = [[Q(i == j) for j in range(5)] for i in range(5)]
ZERO = [[Q(0)]*5 for _ in PAIRS]


def pair(a,b,c):
    if comp(a,b) != ID or comp(b,a) != ID or sub((5,),a) != (5,) or sub(SECOND,a) != red(c+SECOND+inv(c)):
        raise ValueError("inconsistent invertible boundary groupoid action")
    return a,b,c


IDENTITY = pair(ID,ID,())


def pmul(left,right):
    a,b,c = left
    d,e,f = right
    return pair(comp(a,d),comp(e,b),red(sub(f,a)+c))


def pinv(value):
    a,b,c = value
    return pair(b,a,sub(inv(c),b))


def power(value,n):
    if n < 0:
        value,n = pinv(value),-n
    out = IDENTITY
    for _ in range(n):
        out = pmul(out,value)
    return out


def raw(x):
    i = abs(x)
    def old(s):
        orb = [(j,) for j in range(1,7)]
        orb[i-1],orb[i] = ((i,i+1,i),(i,)) if s > 0 else ((i+1,),(i+1,i,i+1))
        return tuple(cover(orbi_sub((j,6),tuple(orb))) for j in range(1,6)),tuple(orb)
    a,orb = old(x)
    b,_ = old(-x)
    arc = red(inv(sub(U,a))+cover(orbi_sub((6,),orb)+(6,))+U)
    return pair(comp(NEW,comp(a,OLD)),comp(NEW,comp(b,OLD)),sub(arc,NEW))


def extension(x):
    return pair(K["pointed_images"]((x,))+((5,),),K["pointed_images"]((-x,))+((5,),),())


def raw_word(value):
    out = IDENTITY
    for x in value:
        out = pmul(out,raw(x))
    return out


def pdict(value):
    a,b,c = value
    return {"images":[list(x) for x in a],"inverse_images":[list(x) for x in b],"arc_image_prefix":list(c)}


def old_action(value):
    return comp(OLD,comp(value[0],NEW))


def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def inverse(a):
    rows = [list(map(Q,row))+list(e) for row,e in zip(a,EYE)]
    for i in range(5):
        j = next(j for j in range(i,5) if rows[j][i])
        rows[i],rows[j] = rows[j],rows[i]
        scale = rows[i][i]
        rows[i] = [x/scale for x in rows[i]]
        for j in range(5):
            if j != i:
                scale = rows[j][i]
                rows[j] = [x-scale*y for x,y in zip(rows[j],rows[i])]
    return [row[5:] for row in rows]


def minus(a,b):
    return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]


def canonical(t):
    v = [(1 if k < (k+1)%5 else -1)*t[PAIRS.index(tuple(sorted((k,(k+1)%5))))][(k+1)%5] for k in range(5)]
    return [[t[r][j]-sum(v[k]*(int(a == k and b == j)-int(b == k and a == j)) for k in range(5))
             for j in range(5)] for r,(a,b) in enumerate(PAIRS)]


def act(a,t):
    wedge = [[a[i][r]*a[j][s]-a[i][s]*a[j][r] for r,s in PAIRS] for i,j in PAIRS]
    return canonical(mul(mul(wedge,t),inverse(a)))


def encode(phi):
    columns,central = [],[]
    for w in phi:
        v,m = [0]*5,[[0]*5 for _ in range(5)]
        for x in w:
            j,s = abs(x)-1,1 if x > 0 else -1
            for i in range(5):
                m[i][j] += s*v[i]
            if s < 0:
                m[j][j] += 1
            v[j] += s
        columns.append(v)
        central.append([Q(m[i][j]-m[j][i],2) for i,j in PAIRS])
    linear = [list(row) for row in zip(*columns)]
    return linear,canonical(mul([list(row) for row in zip(*central)],inverse(linear)))


def serial(a):
    return [[[Q(x).numerator,Q(x).denominator] for x in row] for row in a]


def mod(a,q):
    return [[Q(x).numerator*pow(Q(x).denominator,-1,q)%q for x in row] for row in a]


def rank(vectors):
    rows = [list(row) for row in vectors]
    pivot = 0
    for i in range(50):
        j = next((j for j in range(pivot,len(rows)) if rows[j][i]%3),None)
        if j is None:
            continue
        rows[pivot],rows[j] = rows[j],rows[pivot]
        scale = pow(rows[pivot][i]%3,-1,3)
        rows[pivot] = [x*scale%3 for x in rows[pivot]]
        for j in range(pivot+1,len(rows)):
            scale = rows[j][i]%3
            rows[j] = [(x-scale*y)%3 for x,y in zip(rows[j],rows[pivot])]
        pivot += 1
    return pivot


def verify(data):
    expected_keys = {"schema","relation_registry","marking","raw_generators","extensions","positive_boundary_twists","pushes","source",
                     "push_class_two","finite_mod3","actual_power_samples","arithmetic_tower_samples","claim_levels","proof_reference","scope","not_claimed"}
    if set(data) != expected_keys:
        raise ValueError("unknown or missing audit fields")
    same(data["schema"],"huang-hurwitz/matsumoto-zero-sector/v1")
    same(data["relation_registry"],"matsumoto-two-basepoint-class-two/v1")
    same(data["marking"],{"old_basis":"ai=xi*x6, 1<=i<=5","new_basis":"a1,a2,a3,a4,p; p=(a1 a2^-1 a3 a4^-1)a5",
                         "boundary_word":list(B),"capping":"p maps to B; second boundary is p^-1 B","arc":"beta_new=(a1^-1 a2 a3^-1 a4)^-1 beta_old"})
    same(data["raw_generators"],[{"letter":i,**pdict(raw(i))} for i in range(1,6)])
    same(data["extensions"],[{"letter":i,**pdict(extension(i))} for i in range(1,6)])
    first = pair(tuple(red((5,)+x+(-5,)) for x in ID),tuple(red((-5,)+x+(5,)) for x in ID),(5,))
    second = pair(ID,ID,inv(SECOND))
    same(data["positive_boundary_twists"],[pdict(first),pdict(second)])
    if raw_word((1,2,3,4,5)*6) != pmul(first,second) or second == IDENTITY:
        raise ValueError("missing positive boundary framing")
    q4 = pinv(pmul(pmul(extension(4),pmul(raw(5),extension(-5))),extension(-4)))
    pushes = {4:q4}
    for i in (3,2,1):
        pushes[i] = pmul(pmul(extension(i),pushes[i+1]),extension(-i))
    for i,q in pushes.items():
        if tuple(sub(w,ID[:4]+(B,)) for w in q[0][:4]) != ID[:4] or sub(inv(q[2]),ID[:4]+(B,)) != (i,):
            raise ValueError("wrong actual cap or based pushing loop")
    same(data["pushes"],[{"loop":[i],**pdict(pushes[i])} for i in range(1,5)])
    p,t = encode(old_action(pushes[1]))
    n = minus(p,EYE)
    if mul(n,n) != [[0]*5 for _ in range(5)] or act(p,t) != t:
        raise ValueError("all-power structural identities fail")
    conj = lambda a,b:red(a+b+inv(a))
    words = (conj((1,2,3,4),(5,)),conj((1,1,2,3),(4,)),conj((2,1,1,2),(3,)),(2,1)*6)
    source,matrices = [],[]
    for name,w in zip(("B0","B1","B2","c"),words):
        phi = old_action(raw_word(w))
        a,u = encode(phi)
        if u != ZERO:
            raise ValueError("source is not pure-linear in the outer quotient")
        matrices.append(a)
        source.append({"name":name,"chain_word":list(w),"old_images":[list(x) for x in phi],"linear":serial(a),"outer_IA":serial(u)})
    same(data["source"],source)
    difference = minus(t,act(matrices[1],t))
    witness = next((i,j,x) for i,row in enumerate(difference) for j,x in enumerate(row) if mod([[x]],3)[0][0])
    j = EYE
    for a in matrices:
        j = mul(j,a)
    if mul(mul(mul(j,matrices[0]),inverse(j)),inverse(matrices[0])) != mul(p,p):
        raise ValueError("wrong homological commutator control")
    same(data["push_class_two"],{"linear":serial(p),"outer_IA":serial(t),"N":serial(n),"N_squared_zero":True,"rho_P_fixes_T":True,
         "B1_difference":serial(difference),"primitive_witness":{"row":witness[0],"column":witness[1],"value":[witness[2].numerator,witness[2].denominator]},
         "homology_square":"[J,B0]=P^2 on ordinary rank-five H1; not a mapping-class equality"})
    key = lambda a:tuple(tuple(row) for row in a)
    generators = [mod(a,3) for a in matrices]
    group,queue = {key(mod(EYE,3))},[mod(EYE,3)]
    for a in queue:
        for b in generators:
            value = mod(mul(a,b),3)
            if key(value) not in group:
                group.add(key(value))
                queue.append(value)
    if len(group) != 216 or key(mod(p,3)) not in group:
        raise ValueError("finite linear calibration failed")
    same(data["finite_mod3"]["source_linear_group"],[[list(row) for row in a] for a in sorted(group)])
    vectors = [[x for row in mod(minus(t,act(a,t)),3) for x in row] for a in sorted(group)]
    basis = data["finite_mod3"]["augmentation_basis"]
    if not isinstance(basis,list) or len(basis) != 3 or any(not isinstance(row,list) or len(row) != 50 or any(type(x) is not int or not 0 <= x < 3 for x in row) for row in basis):
        raise ValueError("malformed augmentation basis")
    if rank(basis) != 3 or rank(vectors+basis) != 3:
        raise ValueError("augmentation basis does not equal the full orbit span")
    if set(data["finite_mod3"]) != {"source_linear_group","augmentation_basis","source_outer_order","joined_outer_order"}:
        raise ValueError("unknown finite audit field")
    same([data["finite_mod3"]["source_outer_order"],data["finite_mod3"]["joined_outer_order"]],[216,5832])
    samples = []
    for exponent in (-2,-1,0,1,2,3):
        a,u = encode(old_action(power(pushes[1],exponent)))
        predicted_l = [[x+exponent*y for x,y in zip(r,s)] for r,s in zip(EYE,n)]
        if a != predicted_l or u != [[exponent*x for x in row] for row in t]:
            raise ValueError("actual push power contradicts the ring formula")
        samples.append({"exponent":exponent,"actual_linear":serial(a),"actual_outer_IA":serial(u)})
    same(data["actual_power_samples"],samples)
    tower = []
    for k in range(6):
        exponent,modulus = 3**k,3**(k+1)
        pn = [[x+exponent*y for x,y in zip(r,s)] for r,s in zip(EYE,n)]
        linear = mul(mul(pn,matrices[1]),inverse(pn))
        ia = [[exponent*x for x in row] for row in minus(t,act(linear,t))]
        if not any(x for row in mod(ia,modulus) for x in row):
            raise ValueError("missing nonzero tower witness")
        next_linear = [[x+3*exponent*y for x,y in zip(r,s)] for r,s in zip(EYE,n)]
        if mod(next_linear,modulus) != mod(EYE,modulus) or mod([[3*exponent*x for x in row] for row in t],modulus) != mod(ZERO,modulus):
            raise ValueError("the next push is not identity in this finite quotient")
        tower.append({"k":k,"exponent":exponent,"modulus":modulus,"B1_conjugate_outer_IA_modulus":mod(ia,modulus),"next_push_is_identity":True})
    same(data["arithmetic_tower_samples"],tower)
    same(data["claim_levels"],{"finite_and_rational_algebra":"exact_external","section_tower":"exact_external"})
    same(data["proof_reference"],"reports/MATSUMOTO_ZERO_SECTOR_SECTION_TOWER.md")
    same(data["scope"],"Exact groupoid and rational/finite algebra support an ordinary all-parameter geometric proof; not a Hurwitz log or a complete formalization.")
    same(data["not_claimed"],["classification when 3-adic valuations agree","arbitrary ambient section inequivalence","different underlying unsectioned fibrations",
                             "a complete two-boundary stabilizer","a complete Lean theorem or novelty"])
    return {"pushes":4,"finite_outer_orders":[216,5832],"arithmetic_levels":6}


if __name__ == "__main__":
    print("PASS independent groupoid/Magnus audit:",verify(json.loads((ROOT/"search/matsumoto_zero_sector.json").read_text())))
    print("Scope: finite and rational algebra; the infinite section theorem is an ordinary proof.")
