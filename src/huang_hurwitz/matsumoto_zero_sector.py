"""Exact hypotheses for the zero-elliptic-sector section tower.

The all-parameter geometric consequence is an ordinary proof, not a
bounded search or a theorem inferred from the displayed arithmetic rows.
"""

from copy import deepcopy
from fractions import Fraction
from functools import lru_cache

from .certificate import certificate_json
from .class_two_outer import (EYE, ZERO, action, add, encode, inverse,
                              modulo, multiply, serialized, subtract)
from .free_group import FreeWord
from .two_boundary_groupoid import (BoundaryAction, F, old_action,
                                   positive_boundary_twists, push_basis,
                                   raw_generator, raw_word, extension_generator)


SCHEMA = "huang-hurwitz/matsumoto-zero-sector/v1"
REGISTRY = "matsumoto-two-basepoint-class-two/v1"


def source_words():
    w = FreeWord.from_letters
    conj = lambda a,b: (w(a)*w(b)*w(a).inverse()).letters
    return (conj((1,2,3,4),(5,)),conj((1,1,2,3),(4,)),
            conj((2,1,1,2),(3,)),(2,1)*6)


def finite_linear_group(generators):
    identity = modulo(EYE,3)
    seen,queue = {identity},[identity]
    for state in queue:
        for generator in generators:
            target = modulo(multiply(state,generator),3)
            if target not in seen:
                seen.add(target)
                queue.append(target)
    return tuple(sorted(seen))


def row_basis_mod3(vectors):
    pivots = {}
    for value in vectors:
        row = [x for part in modulo(value,3) for x in part]
        for j,pivot in sorted(pivots.items()):
            scalar = row[j]
            row = [(x-scalar*y)%3 for x,y in zip(row,pivot)]
        j = next((i for i,x in enumerate(row) if x),None)
        if j is not None:
            scalar = pow(row[j],-1,3)
            pivots[j] = tuple(x*scalar%3 for x in row)
    return tuple(pivots[k] for k in sorted(pivots))


def _power(element,n):
    if n < 0:
        element,n = element.inverse(),-n
    result = BoundaryAction.identity()
    for _ in range(n):
        result = result.compose(element)
    return result


@lru_cache(maxsize=1)
def _audit():
    identity = BoundaryAction.identity()
    for i in range(1,6):
        if raw_generator(i).compose(raw_generator(-i)) != identity:
            raise AssertionError("raw groupoid inverse failed")
        if raw_generator(i).cap_images() != extension_generator(i).cap_images():
            raise AssertionError("capped extensions do not align")
        for j in range(i+1,6):
            a,b = raw_generator(i),raw_generator(j)
            if j == i+1:
                if a.compose(b).compose(a) != b.compose(a).compose(b):
                    raise AssertionError("actual groupoid braid relation failed")
            elif a.compose(b) != b.compose(a):
                raise AssertionError("actual groupoid commutation failed")
    first,second = positive_boundary_twists()
    full = raw_word((1,2,3,4,5)*6)
    if full != first.compose(second) or second == identity:
        raise AssertionError("a boundary framing was lost")
    pushes = push_basis()
    p,t = encode(old_action(pushes[0]))
    n = subtract(p,EYE)
    if multiply(n,n) != tuple((0,)*5 for _ in range(5)) or action(p,t) != t:
        raise AssertionError("power identities failed")
    sources = []
    encodings = []
    for name,value in zip(("B0","B1","B2","c"),source_words()):
        element = raw_word(value)
        a,u = encode(old_action(element))
        if u != ZERO:
            raise AssertionError("source has a nonzero outer IA component")
        encodings.append((a,u))
        sources.append({"name":name,"chain_word":list(value),"old_images":[list(x.letters) for x in old_action(element).images],
                        "linear":serialized(a),"outer_IA":serialized(u)})
    a = encodings[1][0]
    difference = subtract(t,action(a,t))
    witness = next(((i,j,x) for i,row in enumerate(difference) for j,x in enumerate(row)
                    if modulo(((x,),),3)[0][0]),None)
    if witness is None:
        raise AssertionError("the primitive mod-three obstruction vanished")
    j = EYE
    for matrix,_ in encodings:
        j = multiply(j,matrix)
    if multiply(multiply(multiply(j,encodings[0][0]),inverse(j)),inverse(encodings[0][0])) != multiply(p,p):
        raise AssertionError("the exact homological square control failed")
    group = finite_linear_group([modulo(a,3) for a,_ in encodings])
    if modulo(p,3) not in group:
        raise AssertionError("push is not in the finite source linear image")
    # p fixes t.  Thus its conjugation permutes these augmentation
    # differences and does not change their span.
    basis = row_basis_mod3(subtract(t,action(a,t)) for a in group)
    if len(group) != 216 or len(basis) != 3:
        raise AssertionError("finite outer image calibration failed")
    samples = []
    for exponent in (-2,-1,0,1,2,3):
        actual = encode(old_action(_power(pushes[0],exponent)))
        predicted = add(EYE,tuple(tuple(exponent*x for x in row) for row in n)),tuple(tuple(exponent*x for x in row) for row in t)
        if actual != predicted:
            raise AssertionError("actual push power and class-two formula disagree")
        samples.append({"exponent":exponent,"actual_linear":serialized(actual[0]),"actual_outer_IA":serialized(actual[1])})
    tower = []
    for k in range(6):
        exponent,modulus = 3**k,3**(k+1)
        pn = add(EYE,tuple(tuple(exponent*x for x in row) for row in n))
        conjugated_linear = multiply(multiply(pn,a),inverse(pn))
        ia = tuple(tuple(exponent*x for x in row) for row in subtract(t,action(conjugated_linear,t)))
        if not any(x for row in modulo(ia,modulus) for x in row):
            raise AssertionError("the tower's nonzero IA witness vanished")
        tower.append({"k":k,"exponent":exponent,"modulus":modulus,"B1_conjugate_outer_IA_modulus":[list(r) for r in modulo(ia,modulus)],
                      "next_push_is_identity":modulo(add(EYE,tuple(tuple(3*exponent*x for x in row) for row in n)),modulus)==modulo(EYE,modulus)
                                               and modulo(tuple(tuple(3*exponent*x for x in row) for row in t),modulus)==modulo(ZERO,modulus)})
    return {"schema":SCHEMA,"relation_registry":REGISTRY,
            "marking":{"old_basis":"ai=xi*x6, 1<=i<=5","new_basis":"a1,a2,a3,a4,p; p=(a1 a2^-1 a3 a4^-1)a5",
                       "boundary_word":[1,-2,3,-4,-1,2,-3,4],"capping":"p maps to B; second boundary is p^-1 B",
                       "arc":"beta_new=(a1^-1 a2 a3^-1 a4)^-1 beta_old"},
            "raw_generators":[{"letter":i,**raw_generator(i).as_dict()} for i in range(1,6)],
            "extensions":[{"letter":i,**extension_generator(i).as_dict()} for i in range(1,6)],
            "positive_boundary_twists":[first.as_dict(),second.as_dict()],
            "pushes":[{"loop":list(F[i].letters),**q.as_dict()} for i,q in enumerate(pushes)],
            "source":sources,"push_class_two":{"linear":serialized(p),"outer_IA":serialized(t),"N":serialized(n),
                    "N_squared_zero":True,"rho_P_fixes_T":True,"B1_difference":serialized(difference),
                    "primitive_witness":{"row":witness[0],"column":witness[1],"value":[witness[2].numerator,witness[2].denominator]},
                    "homology_square":"[J,B0]=P^2 on ordinary rank-five H1; not a mapping-class equality"},
            "finite_mod3":{"source_linear_group":[[list(r) for r in x] for x in group],"augmentation_basis":[list(x) for x in basis],
                           "source_outer_order":len(group),"joined_outer_order":len(group)*3**len(basis)},
            "actual_power_samples":samples,"arithmetic_tower_samples":tower,
            "claim_levels":{"finite_and_rational_algebra":"exact_external","section_tower":"exact_external"},
            "proof_reference":"reports/MATSUMOTO_ZERO_SECTOR_SECTION_TOWER.md",
            "scope":"Exact groupoid and rational/finite algebra support an ordinary all-parameter geometric proof; not a Hurwitz log or a complete formalization.",
            "not_claimed":["classification when 3-adic valuations agree","arbitrary ambient section inequivalence","different underlying unsectioned fibrations",
                           "a complete two-boundary stabilizer","a complete Lean theorem or novelty"]}


def audit():
    return deepcopy(_audit())


def verify(data):
    if certificate_json(data) != certificate_json(_audit()):
        raise ValueError("zero-sector section-tower audit mismatch")
