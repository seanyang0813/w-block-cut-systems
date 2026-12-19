"""Find integer column preimages; consumers verify A*X=Y independently.

Uses rational pivot coordinates and denominator congruences. Discovery
uses pinned SymPy; replay of the resulting integer equations does not.
"""
from math import lcm
import sympy as sp


def _solve_prime_power(matrix,rhs,p,e):
    """Solve many right sides by row/column elimination over Z/p^e."""
    modulus=p**e
    a=[[int(x)%modulus for x in row] for row in matrix]
    b=[[int(x)%modulus for x in row] for row in rhs]
    m,n=len(a),len(a[0]);k=len(b[0])
    v=[[int(i==j) for j in range(n)] for i in range(n)]
    def valuation(x):
        q=0
        while x and x%p==0:q+=1;x//=p
        return q
    rank=0
    for t in range(min(m,n)):
        choices=[(valuation(a[i][j]),i,j) for i in range(t,m) for j in range(t,n) if a[i][j]]
        if not choices:break
        val,i,j=min(choices)
        a[t],a[i]=a[i],a[t];b[t],b[i]=b[i],b[t]
        for row in a:row[t],row[j]=row[j],row[t]
        for row in v:row[t],row[j]=row[j],row[t]
        d=p**val;unit=pow(a[t][t]//d,-1,modulus)
        a[t]=[(unit*x)%modulus for x in a[t]]
        b[t]=[(unit*x)%modulus for x in b[t]]
        for i in range(t+1,m):
            c=a[i][t]//d
            if c:
                a[i]=[(x-c*y)%modulus for x,y in zip(a[i],a[t])]
                b[i]=[(x-c*y)%modulus for x,y in zip(b[i],b[t])]
        for j in range(t+1,n):
            c=a[t][j]//d
            if c:
                for i in range(m):a[i][j]=(a[i][j]-c*a[i][t])%modulus
                for i in range(n):v[i][j]=(v[i][j]-c*v[i][t])%modulus
        rank+=1
    y=[[0]*k for _ in range(n)]
    for i in range(rank):
        d=a[i][i]
        if any(x%d for x in b[i]):raise ValueError("no integral preimage: inconsistent prime-power congruence")
        y[i]=[x//d for x in b[i]]
    if any(x for row in b[rank:] for x in row):raise ValueError("no integral preimage: nonzero congruence remainder")
    return [[sum(v[i][j]*y[j][h] for j in range(n))%modulus for h in range(k)] for i in range(n)]


def integer_preimages(a,y,rows=None,columns=None):
    """Return integer X with A*X=Y, or raise ValueError; no rounding."""
    if not isinstance(a,sp.MatrixBase) or not isinstance(y,sp.MatrixBase) or a.rows!=y.rows:
        raise ValueError("incompatible integer matrices")
    if any(getattr(x,"is_Integer",False) is not True for x in list(a)+list(y)):
        raise ValueError("noninteger matrix entries")
    rows=list(a.T.rref()[1]) if rows is None else list(rows)
    columns=list(a.rref()[1]) if columns is None else list(columns)
    if len(rows)!=len(columns):raise ValueError("inconsistent pivot dimensions")
    r=len(rows)
    if not r:
        if any(y):raise ValueError("target outside zero span")
        return sp.zeros(a.cols,y.cols)
    if any(type(x) is not int or not 0<=x<a.rows for x in rows) or any(type(x) is not int or not 0<=x<a.cols for x in columns):
        raise ValueError("invalid pivot positions")
    if len(set(rows))!=r or len(set(columns))!=r:raise ValueError("repeated pivot positions")
    c=a[rows,columns]
    if not c.det():raise ValueError("singular pivot minor")
    ci=c.inv();t=ci*y[rows,:]
    if a[:,columns]*t!=y:raise ValueError("target outside rational column span")
    free=[j for j in range(a.cols) if j not in columns]
    w=ci*a[rows,free]
    denominator=lcm(*(int(sp.denom(x)) for x in list(w)+list(t)))
    nonpivot=sp.zeros(len(free),y.cols)
    if denominator!=1:
        if not free:raise ValueError("no integral preimage in square basis")
        am=[[int(denominator*w[i,j]) for j in range(w.cols)] for i in range(r)]
        bm=[[int(denominator*t[i,j]) for j in range(t.cols)] for i in range(r)]
        parts=[]
        for p,e in sp.factorint(denominator).items():
            q=int(p)**int(e)
            solution=_solve_prime_power(am,bm,int(p),int(e))
            multiplier=(denominator//q)*pow(denominator//q,-1,q)
            parts.append((multiplier,solution))
        nonpivot=sp.Matrix(len(free),y.cols,lambda i,j:sum(m*s[i][j] for m,s in parts)%denominator)
    pivot=t-w*nonpivot
    if any(sp.denom(x)!=1 for x in pivot):raise ValueError("congruence solution did not lift integrally")
    result=sp.zeros(a.cols,y.cols)
    for i,j in enumerate(columns):result[j,:]=pivot[i,:]
    for i,j in enumerate(free):result[j,:]=nonpivot[i,:]
    if a*result!=y:raise AssertionError("integer-preimage witness failed full-row check")
    return sp.Matrix(result.rows,result.cols,[int(x) for x in result])
