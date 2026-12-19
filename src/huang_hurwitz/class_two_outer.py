"""Class-two BCH outer actions over Z[1/2], with exact rational coefficients.

Columns are generator images.  State (L,T) means T=Q L^-1, reduced
modulo the inner maps w -> v wedge w.  This is a characteristic quotient,
not a faithful representation of the surface mapping class group.
"""

from fractions import Fraction
from itertools import combinations


PAIRS = tuple(combinations(range(5), 2))
EYE = tuple(tuple(Fraction(i == j) for j in range(5)) for i in range(5))
ZERO = tuple((Fraction(0),)*5 for _ in PAIRS)


def multiply(a, b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)


def inverse(a):
    rows = [list(map(Fraction,r))+list(e) for r,e in zip(a,EYE)]
    for j in range(5):
        k = next(i for i in range(j,5) if rows[i][j])
        rows[j],rows[k] = rows[k],rows[j]
        scalar = rows[j][j]
        rows[j] = [x/scalar for x in rows[j]]
        for i in range(5):
            if i != j:
                scalar = rows[i][j]
                rows[i] = [x-scalar*y for x,y in zip(rows[i],rows[j])]
    return tuple(tuple(row[5:]) for row in rows)


def canonical(t):
    out = [list(row) for row in t]
    for k in range(5):
        i = (k+1)%5
        sign = 1 if k < i else -1
        scalar = sign*out[PAIRS.index(tuple(sorted((k,i))))][i]
        for r,(a,b) in enumerate(PAIRS):
            for j in range(5):
                out[r][j] -= scalar*(int(a == k and b == j)-int(b == k and a == j))
    return tuple(tuple(row) for row in out)


def action(linear,t):
    wedge = tuple(tuple(linear[i][a]*linear[j][b]-linear[i][b]*linear[j][a]
                        for a,b in PAIRS) for i,j in PAIRS)
    return canonical(multiply(multiply(wedge,t),inverse(linear)))


def encode(automorphism):
    columns,central = [],[]
    for image in automorphism.images:
        v,z = [Fraction(0)]*5,[Fraction(0)]*10
        for x in image.letters:
            j,s = abs(x)-1,1 if x > 0 else -1
            for r,(a,b) in enumerate(PAIRS):
                z[r] += Fraction(s,2)*(v[a]*int(b == j)-v[b]*int(a == j))
            v[j] += s
        columns.append(tuple(v))
        central.append(tuple(z))
    linear = tuple(zip(*columns))
    return linear,canonical(multiply(tuple(zip(*central)),inverse(linear)))


def subtract(a,b):
    return tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(a,b))


def add(a,b):
    return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(a,b))


def compose(left,right):
    l,t = left
    m,u = right
    return multiply(l,m),canonical(add(t,action(l,u)))


def modulo(a,modulus):
    if type(modulus) is not int or modulus <= 1 or modulus%2 == 0:
        raise ValueError("expected an odd integer modulus greater than one")
    return tuple(tuple(Fraction(x).numerator*pow(Fraction(x).denominator,-1,modulus)%modulus
                       for x in row) for row in a)


def serialized(a):
    return [[[Fraction(x).numerator,Fraction(x).denominator] for x in row] for row in a]
