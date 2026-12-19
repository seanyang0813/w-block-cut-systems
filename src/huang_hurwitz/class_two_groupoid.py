"""Class-two based action with its connecting-arc inverse retained.

The two-object characteristic quotient is not an outer action. Exact
geometric realization is asserted only for encoded actual primitives.
"""
from dataclasses import dataclass
from fractions import Fraction as Q

from .class_two_outer import EYE,ZERO,PAIRS,multiply,inverse,canonical,serialized
from .two_boundary_groupoid import TO_OLD,P,SECOND,old_action


def add(a,b):return tuple(x+y for x,y in zip(a,b))
def negative(a):return tuple(-x for x in a)
def mv(a,v):return tuple(sum(x*y for x,y in zip(row,v)) for row in a)
def wedge(a):return tuple(tuple(a[i][r]*a[j][s]-a[i][s]*a[j][r] for r,s in PAIRS) for i,j in PAIRS)
def vector_wedge(v,w):return tuple(v[i]*w[j]-v[j]*w[i] for i,j in PAIRS)
def raw_action(l,t):return multiply(multiply(wedge(l),t),inverse(l))


def nilpotent_product(left,right):
    v,z=left;w,u=right
    return add(v,w),add(add(z,u),tuple(Q(x)/2 for x in vector_wedge(v,w)))


def nilpotent_inverse(value):return negative(value[0]),negative(value[1])


def logarithm(word):
    v,z=(Q(0),)*5,(Q(0),)*10
    for x in word.letters:
        if type(x) is not int or not 1<=abs(x)<=5:raise ValueError("invalid rank-five free letter")
        j,s=abs(x)-1,1 if x>0 else -1
        v,z=nilpotent_product((v,z),(tuple(Q(s*int(i==j)) for i in range(5)),(Q(0),)*10))
    return v,z


P_LOG=logarithm(TO_OLD.apply(P))
B_LOG=logarithm(TO_OLD.apply(SECOND))
BOUNDARY_HOMOLOGY=P_LOG[0]


@dataclass(frozen=True)
class GroupoidTwo:
    linear:tuple
    based_IA:tuple
    inverse_arc:tuple

    def __post_init__(self):
        if len(self.linear)!=5 or any(len(row)!=5 for row in self.linear):
            raise ValueError("expected a five-by-five linear matrix")
        if len(self.based_IA)!=10 or any(len(row)!=5 for row in self.based_IA):
            raise ValueError("expected ten-by-five based IA data")
        if len(self.inverse_arc)!=2 or len(self.inverse_arc[0])!=5 or len(self.inverse_arc[1])!=10:
            raise ValueError("expected a rank-five class-two arc logarithm")
        values=[x for row in self.linear for x in row]+[x for row in self.based_IA for x in row]+list(self.inverse_arc[0])+list(self.inverse_arc[1])
        if any(type(x) not in (int,Q) for x in values):raise ValueError("expected exact rational coordinates")

    def apply(self,value):
        v,z=value;w=mv(self.linear,v)
        return w,add(mv(wedge(self.linear),z),mv(self.based_IA,w))

    def compose(self,right):
        acted=raw_action(self.linear,right.based_IA)
        t=tuple(tuple(x+y for x,y in zip(a,b)) for a,b in zip(self.based_IA,acted))
        return GroupoidTwo(multiply(self.linear,right.linear),t,
                           nilpotent_product(self.inverse_arc,self.apply(right.inverse_arc)))

    def inverse(self):
        l=inverse(self.linear)
        t=tuple(tuple(-x for x in row) for row in raw_action(l,self.based_IA))
        a=GroupoidTwo(l,t,((Q(0),)*5,(Q(0),)*10))
        return GroupoidTwo(l,t,a.apply(nilpotent_inverse(self.inverse_arc)))

    def outer(self):return self.linear,canonical(self.based_IA)

    def preserves_boundaries(self):
        return self.apply(P_LOG)==P_LOG and self.apply(B_LOG)==nilpotent_product(
            nilpotent_product(nilpotent_inverse(self.inverse_arc),B_LOG),self.inverse_arc)

    def as_dict(self):
        def ints(v):
            if any(Q(x).denominator!=1 for x in v):raise ValueError("nonintegral homology data")
            return [int(x) for x in v]
        return {"linear":[ints(row) for row in self.linear],"based_IA":serialized(self.based_IA),
                "inverse_arc":{"homology":ints(self.inverse_arc[0]),
                               "central":[[Q(x).numerator,Q(x).denominator] for x in self.inverse_arc[1]]}}


IDENTITY=GroupoidTwo(EYE,ZERO,((Q(0),)*5,(Q(0),)*10))


def encode_groupoid(element):
    columns=[logarithm(w) for w in old_action(element).images]
    l=tuple(zip(*(v for v,z in columns)))
    t=multiply(tuple(zip(*(z for v,z in columns))),inverse(l))
    out=GroupoidTwo(l,t,logarithm(TO_OLD.apply(element.arc.inverse())))
    if not out.preserves_boundaries():raise ValueError("encoded action lost a boundary or arc")
    return out


def fold(word,states):
    value=IDENTITY
    for x in word:
        if type(x) is not int or not 1<=abs(x)<=len(states):raise ValueError("invalid signed primitive")
        value=value.compose(states[abs(x)-1] if x>0 else states[-x-1].inverse())
    return value


def ia_coordinates(value):
    if value.linear!=EYE or mv(value.based_IA,BOUNDARY_HOMOLOGY)!=(0,)*10:
        raise ValueError("not a based boundary-fixing IA state")
    m=value.inverse_arc[0][4]
    if value.inverse_arc[0]!=tuple(m*x for x in BOUNDARY_HOMOLOGY):
        raise ValueError("arc has nonperipheral homology")
    flat=[value.based_IA[i][j] for i in range(10) for j in range(4)]+[m]+[
        z-m*p for z,p in zip(value.inverse_arc[1],P_LOG[1])]
    if any(Q(x).denominator!=1 for x in flat):raise ValueError("nonintegral framed IA coordinates")
    return tuple(int(x) for x in flat)


def from_ia_coordinates(values):
    if len(values)!=51 or any(type(x) is not int for x in values):
        raise ValueError("expected 51 integral IA coordinates")
    v=list(map(Q,values));t=[]
    for i in range(10):
        row=v[4*i:4*i+4]
        row.append(-sum(x*y for x,y in zip(row,BOUNDARY_HOMOLOGY[:4]))/BOUNDARY_HOMOLOGY[4])
        t.append(tuple(row))
    m=v[40];arc=(tuple(m*x for x in BOUNDARY_HOMOLOGY),tuple(m*p+x for p,x in zip(P_LOG[1],v[41:])))
    return GroupoidTwo(EYE,tuple(t),arc)
