"""Exact characteristic mod-two Magnus groupoid through degree three.

This is a finite characteristic quotient, not integral BCH coordinates.
The top kernel over degree two is elementary abelian. Left Cayley edges
give RIGHT Schreier errors, so every top-kernel element is generated.
"""
from functools import lru_cache
from hashlib import sha256
from itertools import product

M5=(1<<5)-1
M25=(1<<25)-1
M30=(1<<30)-1
M125=(1<<125)-1
IDENTITY=(tuple(1<<i for i in range(5)),0)


def bits(value):
    if not isinstance(value,(list,tuple)) or len(value)!=155 or any(type(x) is not int for x in value):
        raise ValueError("expected 155 integer Magnus coefficients")
    return sum((x%2)<<i for i,x in enumerate(value))


def decode(value):
    if not isinstance(value,dict) or set(value)!={"images","inverse_images","inverse_arc"}:
        raise ValueError("bad integral source state")
    if len(value["images"])!=5 or len(value["inverse_images"])!=5:
        raise ValueError("expected five generator images")
    for row in value["inverse_images"]:bits(row)
    return tuple(bits(w) for w in value["images"]),bits(value["inverse_arc"])


def indices(x):
    while x:
        low=x&-x
        yield low.bit_length()-1
        x^=low


def augmentation_product(a,b):
    out=0
    for i in indices(a&M5):
        out^=(b&M5)<<(5+5*i)
        out^=((b>>5)&M25)<<(30+25*i)
    for ij in indices((a>>5)&M25):out^=(b&M5)<<(30+5*ij)
    return out


def unit_product(a,b):return a^b^augmentation_product(a,b)


@lru_cache(maxsize=128)
def substitution(images):
    columns=list(images)+[augmentation_product(a,b) for a in images for b in images]
    columns += [augmentation_product(columns[5+5*i+j],images[k]) for i,j,k in product(range(5),repeat=3)]
    return tuple(columns)


def apply(value,images):
    columns=substitution(images)
    out=0
    for i in indices(value):out^=columns[i]
    return out


def compose(left,right):
    a,c=left
    b,d=right
    return tuple(apply(w,a) for w in b),unit_product(c,apply(d,a))


def inverse_series(a):return a^augmentation_product(a,a)^augmentation_product(augmentation_product(a,a),a)


def inverse_from_dict(value):
    decode(value)
    images=tuple(bits(w) for w in value["inverse_images"])
    return images,apply(inverse_series(bits(value["inverse_arc"])),images)


def lower(value):return tuple(w&M30 for w in value[0]),value[1]&M30


@lru_cache(maxsize=16)
def inverse_linear(columns):
    rows=[sum(((columns[j]>>i)&1)<<j for j in range(5))|(1<<(5+i)) for i in range(5)]
    for i in range(5):
        candidates=[j for j in range(i,5) if (rows[j]>>i)&1]
        if not candidates:raise ValueError("singular linear part")
        pivot=candidates[0]
        rows[i],rows[pivot]=rows[pivot],rows[i]
        for j in range(5):
            if j!=i and (rows[j]>>i)&1:rows[j]^=rows[i]
    return tuple(sum(((rows[i]>>(5+j))&1)<<i for i in range(5)) for j in range(5))


@lru_cache(maxsize=16)
def inverse_tensor(columns):
    return tuple(x>>30 for x in substitution(inverse_linear(columns))[30:])


def right_error(x,y):
    """Encode y^-1*x when their class-two projections agree."""
    if lower(x)!=lower(y):raise ValueError("Schreier error has nontrivial lower projection")
    tensor=inverse_tensor(tuple(w&M5 for w in y[0]))
    out=0
    for j,(a,b) in enumerate(zip(x[0]+(x[1],),y[0]+(y[1],))):
        v=0
        for i in indices((a^b)>>30):v^=tensor[i]
        out|=v<<(125*j)
    return out


def reduce_vector(v,basis):
    for pivot,b in sorted(basis.items(),reverse=True):
        if (v>>pivot)&1:v^=b
    return v


def complete_group(generators,max_states=65536):
    if type(max_states) is not int or max_states<1:raise ValueError("invalid lower-state cap")
    if not generators:raise ValueError("empty generator alphabet")
    representatives=[IDENTITY]
    seen={lower(IDENTITY):0}
    basis={}
    digest=sha256()
    edges=0
    for g in representatives:
        for s in generators:
            target=compose(s,g)
            key=lower(target)
            if key not in seen:
                if len(seen)>=max_states:
                    raise ValueError("lower-state cap reached; no complete group-order claim")
                seen[key]=len(representatives)
                representatives.append(target)
            j=seen[key]
            v=reduce_vector(right_error(target,representatives[j]),basis)
            if v:basis[v.bit_length()-1]=v
            digest.update(j.to_bytes(4,"big"))
            edges+=1
    return {"representatives":representatives,"index":seen,"basis":basis,
            "edges":edges,"edge_digest":digest.hexdigest(),"max_states":max_states}


def membership(value,group):
    j=group["index"].get(lower(value))
    error=None if j is None else right_error(value,group["representatives"][j])
    return {"quotient_index":j,"right_kernel_error":error,
            "member":error is not None and reduce_vector(error,group["basis"])==0}
