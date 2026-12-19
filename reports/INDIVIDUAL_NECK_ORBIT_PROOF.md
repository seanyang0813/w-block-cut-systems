# Exact orbit classification for the displayed individual (W)-block necks

Status: complete proof for the neck occurrences displayed by the words
(D_{m,r}). It is not a classification of all embedded
(Sigma_2\times S^1) hypersurfaces or all fiber-sum necks in (X_m).

The geometric implication used in the converse is isolated in
[RELATIVE_SIDEWISE_HURWITZ_LEMMA.md](RELATIVE_SIDEWISE_HURWITZ_LEMMA.md).

## 1. Statement

For (m\ge1) and (0\le r\le m), put

\[
D_{m,r}=W_1^{m-r}W_2^rW_3^rW_4^{m-r}.
\]

The (2m-1) native boundaries between adjacent blocks give individual necks
(Y_{m,r,j}), where (j) is the number of blocks to the left and
(1\le j<2m). Transport the native systems through the already proved
section-preserving isomorphisms into one fixed fibration
((X_m,f_m,S_m)).

> **Theorem.** Among the ((m+1)(2m-1)) displayed occurrences
> (Y_{m,r,j}), there are exactly
> 
> \[
> (m+1)^2-2
> \]
> 
> orbits under ambient diffeomorphisms of (X_m). The only collisions between
> different occurrences are:
> 
> \[
> \{Y_{m,r,j}:0\le r\le m-j\},\qquad 1\le j<m,
> \]
> 
> and
> 
> \[
> \{Y_{m,r,2m-j}:0\le r\le m-j\},\qquad 1\le j<m.
> \]
> 
> Consequently, the (2m-1) displayed necks inside any one
> (mathcal Y_{m,r}) are pairwise ambient-diffeomorphism inequivalent.

Here and below an ambient diffeomorphism is not required to preserve the
fibration, section, base, or gluing coordinates.

## 2. The necessary ambient invariant

Cut (X_m) along one neck and cap its two boundary components separately by
(Sigma_2\times D^2). Record the unordered pair

\[
\mathcal C(Y)=\{(e_L,\sigma_L),(e_R,\sigma_R)\}.
\]

The total fibration has type ((22m,4m)), hence

\[
\sigma(X_m)=-\frac{3(22m)+4m}{5}=-14m\ne0.
\]

An orientation-reversing self-diffeomorphism would identify the intersection
form with its negative and force (sigma(X_m)=0). Thus every
self-diffeomorphism of (X_m) preserves orientation. It may exchange the two
sides of a neck, but it preserves their unordered capped Euler/signature
pair. Capping adds Euler characteristic (-2) and signature (0), so this
claim does not require a diffeomorphism to preserve any fibration data.

For a genus-two factorization of type ((n,s)),

\[
e=n+s-4,\qquad -5\sigma=3n+s.
\]

The inverse formulas are

\[
n=\frac{-5\sigma-(e+4)}2,
\qquad
s=e+4-n.
\]

Therefore (mathcal C(Y)) recovers the unordered pair of capped-side
((n,s))-types. Equality of this unordered type pair is necessary for ambient
neck equivalence.

It is not sufficient in an arbitrary (W)-word: for example,

\[
W_3^3:(k,n,s)=(3,48,6),\qquad
W_2^2W_4^2:(k,n,s)=(4,48,6).
\]

The two words have the same ((n,s)), but their products in
(Gamma_2^1) are (t_\delta^3) and (t_\delta^4). The collision proof below
therefore keeps the full side data ((k,n,s)) when proving the converse.

## 3. All oriented prefix types

Fix (m), write (a=m-r), and let

\[
T=(22m,4m)
\]

be the total ((n,s))-type. Orient an edge temporarily by calling its first
(j) blocks the prefix. Every prefix belongs to one of the following four
families.

| family | parameters | prefix | prefix type (u=(n,s)) | (h(u)=n+2s) |
|---|---|---|---|---:|
| A | (1\le j\le a) | (W_1^j) | ((4j,3j)) | (10j) |
| B | (1\le p\le r) | (W_1^aW_2^p) | ((4a+6p,3a+2p)) | (10(a+p)) |
| C | (1\le q\le r-1) | (W_1^aW_2^rW_3^q) | ((4m+2r+16q,3m-r+2q)) | (10m+20q) |
| S | (1\le \ell\le a) | complement (W_4^\ell) | (T-(18\ell,\ell)) | (30m-20\ell) |

The endpoint (q=r) is assigned to S, because its complement is (W_4^a).
For (r=0), the central edge can be assigned to A rather than S; it is one
singleton occurrence and does not affect any collision.

## 4. Equality of oriented prefix types

The table already gives uniqueness within each family:

- A recovers (j);
- B recovers (d=a+p) from (h=10d), then
  (a=s-2d), hence (p=d-a) and (r=m-a);
- C recovers (q=(h-10m)/20), then
  (r=3m+2q-s);
- S recovers (ell=(30m-h)/20).

The cross-family equations leave only the stated common prefixes or suffixes:

- A=B gives (j=a+p) from (h), and then
  (3j=3a+2p), forcing (p=0), outside B.
- A and B have (h\le10m), while C has (h>10m), so A=C and B=C are
  impossible.
- A=S gives (10j=30m-20\ell) and
  (3j=4m-\ell). Hence (j=\ell=m), which can occur only at the single
  central edge of (D_{m,0}).
- B=S first forces (a+p=3m-2\ell\le m), so
  (ell=m) and (a+p=m); the (s)-coordinate then forces (p=0),
  outside B.
- C=S gives (q+\ell=m) from (h), while the (s)-coordinate gives
  (q=r), excluded by (q\le r-1).

Thus oriented equality occurs only for the same B or C occurrence, the same
central occurrence, a fixed A parameter (j), or a fixed S parameter
(ell). A fixed A parameter is precisely the literal-prefix family

\[
\{(r,j):0\le r\le m-j\},
\]

and a fixed S parameter is the literal-suffix family

\[
\{(r,2m-j):0\le r\le m-j\}.
\]

## 5. No extra equality after exchanging sides

Because the invariant is unordered, two prefixes (u,v) have the same
two-side type data when either (u=v) or (u+v=T). Section 4 handled the
first case. We now rule out (u+v=T).

Two low-family prefixes (A or B) each satisfy (h\le10m), whereas
(h(T)=30m), so every low-low pair is impossible. The remaining cases are
the following. Capital letters (R,Q,L) denote parameters belonging to the
second occurrence when two contexts are involved.

| pair | equation from (h(u)+h(v)=30m) | consequence of the (s)-equation | contradiction |
|---|---|---|---|
| A+C | (j=2m-2q) | (R=5m-4q) | (R\le m) gives (q\ge m), but (q\le R-1\le m-1) |
| A+S | (j=2\ell) | (ell=3j) | (j=0) |
| B+C | (a+p=2m-2q) | (R=3m+a-2q) | (R\le m) gives (q\ge m+a/2), but (q\le R-1\le m-1) |
| B+S | (a+p=2\ell) | (3a+2p=\ell) | substitution gives (a+3\ell=0) |
| C+C | (2(q+Q)=m) | (r+R=3m) | (r+R\le2m) |
| C+S | (ell=m/2+q) | (ell=3m-r+2q) | (r=5m/2+q>m) |
| S+S | (2(\ell+L)=3m) | (ell+L=4m) | forces (m=0) |

All parameters in the table are positive where their family requires it, and
(m\ge1). Hence side exchange introduces no additional collision.

Sections 4 and 5 prove the complete necessity classification.

## 6. Full boundary-sensitive data at every collision

For the displayed occurrences, Sections 4 and 5 show that equality of the
ambiently necessary unordered ((n,s))-pair occurs only in the collision
families below. The calculation in this section shows that (k) agrees in
every one of those families. Consequently, on this displayed set,

\[
\text{equal unordered side }(n,s)
\quad\Longleftrightarrow\quad
\text{equal unordered side }(k,n,s).
\tag{5}
\]

This equivalence is special to the (D_{m,r}) occurrences; it is false for
arbitrary (W)-words. Its contrapositive proves the requested necessity:
distinct full side-data pairs among the displayed necks have distinct
cut-and-cap ((n,s))-data and are therefore ambiently inequivalent.

For a common-prefix collision of length (j), one side is literally
(W_1^j), with

\[
(k,n,s)=(j,4j,3j),
\]

and its complement has

\[
(k,n,s)=(2m-j,22m-4j,4m-3j).
\]

For a common-suffix collision of length (j), one side is literally
(W_4^j), with

\[
(k,n,s)=(j,18j,j),
\]

and its complement has

\[
(k,n,s)=(2m-j,22m-18j,4m-j).
\]

Thus every necessary-invariant collision also has identical full unordered
side ((k,n,s))-data. The literal side needs no moves. On the other side, the
arbitrary-(W) classification theorem gives a pure-Hurwitz equivalence from
equality of ((k,n,s)). Applying the Relative Sidewise Hurwitz Lemma produces
a section-preserving fibration isomorphism carrying the selected native neck.

Let (Psi_{m,r}) transport the fibration defined by (D_{m,r}) to the fixed
((X_m,f_m,S_m)). If (Phi) is the relative isomorphism between two native
presentations, then

\[
\Psi_{m,r'}\circ\Phi\circ\Psi_{m,r}^{-1}
\]

is an ambient self-diffeomorphism of (X_m) carrying one transported neck to
the other. This proves sufficiency for every collision listed above.

## 7. Counting the orbits

There are ((m+1)(2m-1)) occurrences. For each (1\le j<m), a common-prefix
family has (m-j+1) occurrences and therefore removes (m-j) duplicates.
The common-suffix family removes the same number. The collision families are
pairwise disjoint by Sections 4 and 5. Hence

\[
\begin{aligned}
N_m
&=(m+1)(2m-1)-2\sum_{j=1}^{m-1}(m-j)\\
&=(m+1)(2m-1)-m(m-1)\\
&=(m+1)^2-2.
\end{aligned}
\]

No collision family contains two occurrences with the same (r). Therefore
all (2m-1) displayed necks in each fixed system are mutually inequivalent.

## 8. Computational audit

The deterministic artifact
[individual_neck_orbit_audit.json](../search/individual_neck_orbit_audit.json)
records, for every enumerated occurrence:

- its unordered capped-side ((n,s))-types;
- its unordered full side ((k,n,s))-triples;
- its unordered Euler/signature pairs;
- the complete collision partition.

The finite enumeration through its declared bound is falsification and replay
evidence only. The formulas in Sections 3--7, rather than that enumeration,
prove the result for arbitrary (m).

## 9. Scope boundary

The exact result concerns the displayed block-boundary occurrences transported
from the (D_{m,r}). It does not prove that these are all fiber-sum necks in
(X_m), that ((k,n,s)) classifies arbitrary genus-two summands, or that
pairwise equivalence of individual necks determines equivalence of complete
cut systems.
