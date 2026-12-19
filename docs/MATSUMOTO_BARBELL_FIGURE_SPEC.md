# Figure specification: the Matsumoto barbell extension

## Purpose

The figure should let a four-manifold topologist verify, at a glance, the
three transitions used in the proof:

\[
\text{type-IIA transported pair}
\longrightarrow
\text{section-completed square-zero sphere}
\longrightarrow
\text{relative Niu barbell with restriction }t_\delta t_{B_0}^{-2}.
\]

It is not a picture of the Hurwitz moves.  It records the geometric data
needed by the extension lemma.

## Format

- One landscape vector figure, preferably 17--18 cm wide.
- Three labeled panels, read left to right.
- Line art must remain legible in grayscale; color is redundant with line
  style and labels.
- The current TikZ implementation is
  [`figures/matsumoto_barbell_extension.tex`](../figures/matsumoto_barbell_extension.tex).

## Panel (a): source-locked type-IIA planar side

Draw a four-holed sphere \(Q\cong\Sigma_0^4\) as a horizontal annular strip
whose left and right boundary circles are

\[
B_{0,1},\qquad
B'_{0,2}=t_{C_2}^{-1}t_{B_{2,2}}^{-1}t_{B_{1,2}}^{-1}(B_{0,2}).
\]

Inside the strip draw two small circular boundary components labeled
\(\delta_1\) and \(\delta_2\).  Put a dot \(p_i\) in the disk used to cap
\(\delta_i\), and draw a short transverse arrow from a sphere/section label
\(E_i^2=-1\) to \(p_i\).  Use a dashed outline for the cap disks so the
reader sees that the four-holed sphere becomes an annulus only after
capping.

Required caption fragment:

> The exact partial/full cap audit selects
> \(\partial Q=B_{0,1}\sqcup B'_{0,2}\sqcup\delta_1\sqcup\delta_2\).

Do not reproduce the published sentence claiming two \(\Sigma_1^4\)
components.

## Panel (b): matching sphere and framing correction

Draw the matching sphere \(R\) as two hemispherical disks
\(D_1,D_2\) glued along an equator labeled \(B_0\).  Label each original
hemisphere framing \(-1\) and the whole sphere \(R^2=-2\).

At one interior point of \(D_i\), draw the \((-1)\)-section \(E_i\) meeting
it transversely.  Show a small local resolution band and label the completed
disk

\[
\widehat D_i=D_i\natural E_i,\qquad
e(\nu\widehat D_i,n)=-1-1+2=0.
\]

After both resolutions, label the closed sphere
\(\widehat R^2=0\).  Draw two fine parallel outlines on either side and
label them \(S_+\) and \(S_-\); these are the two disjoint square-zero cuffs.

The vector \(n\) along the equator must be drawn tangent to the reference
surface \(\Sigma\) and normal to \(B_0\), with the label:

> prescribed equatorial normal; extends over both completed hemispheres.

## Panel (c): adapted barbell in the Matsumoto pair

Draw the relevant one-holed-torus side of \(\Sigma\) schematically.  Inside
it, emphasize the pair of pants

\[
P,\qquad \partial P=\delta\sqcup B_0^+\sqcup B_0^-.
\]

The outer boundary \(\delta=\partial N(c_3\cup c_4)\) should be a thick
solid curve.  The two inner boundary curves \(B_0^+,B_0^-\) should be
parallel dashed/solid copies and must visibly lie on the two cuff spheres
\(S_+,S_-\).  Draw a framed bar \(a\subset P\) from one cuff to the other,
with an arrow fixing its orientation.

On \(P\), draw three twist arrows:

- one positive arrow along \(\delta\);
- one negative arrow along each \(B_0^\pm\).

Label the active restriction

\[
\beta_Y|_\Sigma=t_\delta t_{B_0^+}^{-1}t_{B_0^-}^{-1}
=t_\delta t_{B_0}^{-2}.
\]

Each cuff must also show two isolated transverse disk germs of \(\Sigma\),
one above and one below its equator.  Draw them as filled blue disks with a
thin rectangular or circular collar and label

\[
K_+^N,K_+^S,K_-^N,K_-^S
\quad\text{(fixed pointwise on open neighborhoods)}.
\]

These are the *inactive polar disks*.  They must not be drawn at the
degenerate \(y=\pm1\) levels.  A small inset should show that they lie in a
straightened cuff neighborhood on which \(\beta=\mathrm{id}\).  This is the
key correction to the earlier informal picture.

Finally draw the ordered normal-coordinate arrows \((t,y)\) out of the
active surface and write

\[
D\beta|_{\nu P}=I_2,\qquad
\Phi=M_{B_0}^{2}\circ\beta_Y,\qquad
\Phi|_\Sigma=t_\delta=d.
\]

## Orientation and style key

- Surface orientation: counterclockwise on the displayed planar \(P\).
- Ambient orientation: \(o(P)\oplus(\partial_t,\partial_y)=o(Y)\).
- Bar orientation: from \(S_+\) to \(S_-\); reversing it gives the inverse
  barbell map.
- Solid red with a `+` arrow: positive outer twist.
- Dashed red with `-` arrows: negative inner twists.
- Solid blue disks plus halo: inactive pointwise-fixed neighborhoods.
- Double black outline: square-zero cuff; annotate `framing 0`.
- Section spheres: gray dotted lines labeled \(E_i^2=-1\).

## Required figure caption

> **Matsumoto barbell extension.**  (a) The transported type-IIA
> \(B_0\)-pair bounds the planar component containing exactly the two cap
> centers \(p_1,p_2\).  (b) Resolving the matching hemispheres with the
> corresponding \((-1)\)-sections changes each prescribed relative framing
> from \(-1\) to \(0\), producing two parallel square-zero cuffs.  (c) Their
> framed bar has active slice
> \(P=(\delta,B_0^+,B_0^-)\).  Relative cuff straightening fixes the four
> additional transverse disk germs on open neighborhoods, while the active
> restriction is \(t_\delta t_{B_0}^{-2}\); the framed \(B_0^2\)-monodromy
> correction leaves exactly \(t_\delta=d\).
