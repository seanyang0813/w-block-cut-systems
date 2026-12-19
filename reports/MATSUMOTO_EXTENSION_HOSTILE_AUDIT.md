# Hostile audit of the Matsumoto barbell extension

> **Superseding correction, 2026-09-06:** the barbell extension's required
> fixed proper transverse disks contradict Budney--Gabai's cocore variation.
> The extension and unstabilized total-space conclusion below are historical,
> not current proved results. The closed monodromy classification is separate.
> See [the independent correctness audit](MATSUMOTO_GPT6_CORRECTNESS_AUDIT.md).

**Audit outcome: all F1--F15 attacks are resolved.**  The audit did expose
one real defect in the earlier exposition: Niu's statement that the slice
twists become trivial near parameter endpoints does not, by itself, prove
that four open polar neighborhoods are pointwise fixed.  The proof now uses
a separate relative cuff-neighborhood straightening.  No theorem is made to
depend on the endpoint shorthand.

The references to equations below are to
[`MATSUMOTO_EXTENSION_HARDENED.md`](MATSUMOTO_EXTENSION_HARDENED.md) unless
otherwise stated.

## F1--F15

| Test | Concern / attempted failure | Resolution | Exact evidence |
|---|---|---|---|
| **F1** | One cuff has the wrong integral framing. | The framing is calculated separately on each matching hemisphere, not inferred from the square of the closed sphere.  Both values are zero. | \(e(\nu\widehat D_i,n)=-1-1+2=0\), equation (10), for \(i=1,2\). |
| **F2** | The bar crosses \(\Sigma\) in an uncontrolled way. | The framed bar is an embedded arc \(a\subset P\subset\Sigma\).  Its interior is deliberately contained in the active slice and has no transverse crossings.  The regular neighborhood is chosen after separating all four isolated cuff intersections from \(P\). | Pair of pants (7), decomposition (12), and compactness/tubular-neighborhood choice. |
| **F3** | The two curves are not the source-locked type-IIA \(B_0\) pair. | The first curve is Hamada's literal \(B_{0,1}\); the second is Baykur--Hamada's literal transported curve (5).  Partial capping keeps their twists unequal; full capping makes them equal. | Hamada equation (4); Baykur--Hamada Appendix formula (5); faithful \(B_6\) partial-cap and closed-model full-cap checks in `matsumoto_extension.py`. |
| **F4** | Section resolution changes, rather than repairs, the prescribed framing. | The resolution is computed relative to the normal to \(B_0\) in \(\Sigma\).  Each \((-1)\)-section and positive intersection changes \(-1\) to \(0\). | Equation (10).  The aggregate check (11) independently gives \(\widehat R^2=0\). |
| **F5** | An "inactive" polar disk is actually moved. | The earlier endpoint argument was discarded.  The based-ball map fixes the cuff spheres pointwise; the normal derivative on each cuff is null-homotopic because \([S^2,SO(2)]=0\).  Relative tubular-neighborhood straightening makes the representative identity on open cuff neighborhoods containing all four disks. | Section 5 of the hardened report and the Relative-collar lemma in `MATSUMOTO_BARBELL_LOCAL_LEMMA.md`. |
| **F6** | A hidden collar rotation adds a Dehn twist. | Each inactive disk lies in a four-dimensional open set on which the map is literally the identity.  On the active pair of pants, the only twists are the three explicit boundary twists; the normal quotient map is \(I_2\). | Equations (8), (12), (13); derivative block matrix in Section 6. |
| **F7** | The outer action is \(d^2\), not \(d\). | The central pair-of-pants mapping class has exponent vector \((1,-1,-1)\).  There is one outer boundary component and it occurs once.  The two inner twists combine to \(t_{B_0}^{-2}\) and are canceled by two monodromy extensions. | Budney--Gabai boundary-orientation sign rule; Niu Figure 2.10; equations (13)--(14). |
| **F8** | The twist is about the wrong separating curve. | The outer boundary of \(P\) is defined to be \(\delta=\partial N(c_3\cup c_4)\).  The two-chain relation gives \(t_\delta=(t_4t_3)^6\).  Exact sphere-braid normal coordinates independently identify that support and verify \(i(B_0,\delta)=0\). | `D_SUPPORT_COORDINATES` and `B0_ARC_COORDINATES` in `src/huang_hurwitz/matsumoto_extension.py`; exact checks in `tests/test_matsumoto_extension.py`. |
| **F9** | The local map does not glue smoothly to the identity. | Niu arranges the defining path away from \(\partial\mathcal B\).  Choose the resulting representative compactly supported in the interior; equivalently apply boundary-collar straightening. | Niu Section 2.1, thesis pp. 8--9, and N5 in the hypothesis table. |
| **F10** | The map reverses an orientation needed in the fiber sum. | The barbell implantation and monodromy extension are orientation preserving.  Their product preserves the oriented normal plane to \(\Sigma\).  The gluing map alone reverses the normal circle, as a fiber-sum boundary identification must. | Product germ (1), gluing convention (2), and equation (15). |
| **F11** | The exceptional sections cannot be used simultaneously or cannot avoid the remaining data. | Hamada's four sections are pairwise disjoint.  Equation (6) selects exactly \(E_1,E_2\).  The two section crossings occur at distinct matching parameters, so the reference fibre is chosen between them and the two resolutions take place in disjoint balls. | Hamada Section on \((-1)\)-sections; planar component (6); embeddedness argument in Section 5. |
| **F12** | The construction exists only after changing the pair \((Y,\Sigma)\). | All operations are ambient isotopies, local resolutions using the already embedded sections, push-offs, and an implantation inside the original \(Y\).  No surgery on \(Y\) or on \(\Sigma\) is performed.  The resolutions construct auxiliary cuff spheres; they do not modify the ambient pair. | Construction in Sections 2, 4, and 5. |
| **F13** | Niu is applied in the wrong dimension or without framed cuffs/boundary control. | The local neighborhood is exactly \(\mathcal B_{2,2}^4=(S^2\times D^2)\natural(S^2\times D^2)\).  Equations (10)--(11) give trivial oriented normal bundles; the bar is framed; the map is boundary relative. | N1--N5 in the exact hypothesis table. |
| **F14** | A picture silently blows down, stabilizes, or changes the fibration. | No blowdown or stabilization occurs.  The four-holed-sphere statement is derived from printed mod-two classes plus an exact cap comparison, not a diagrammatic curve equality.  Section resolution is an internal connected sum of auxiliary surfaces in fixed \(Y\). | Equations (5)--(6); machine cap audit; explicit resolution formula (10). |
| **F15** | The argument proves only \(X_n\cong X_{-n}\), not \(X_n\cong X_0\). | Apply \(\Phi^n\) to the first exterior and the identity to the second.  The exact boundary identity is \(g_0\widehat\Phi^n=g_n\), valid for all \(n\in\mathbb Z\). | Equation (15). |

## Additional framing and normal-germ attacks

### Could the normal field close with an unrecorded winding?

No.  On each completed disk the obstruction relative to the specified
equatorial field is the integer in (10), and it is zero separately.  This is
strictly stronger than knowing only \(\widehat R^2=0\).  Along the active
surface, Niu's \(t,y\)-level preservation induces the identity on the normal
quotient.  The normal rescaling straightens the whole germ to a product.

### Could the monodromy correction introduce a normal gauge
\(\Sigma\to S^1\)?

Choose the monodromy extension using a trivialization of the oriented normal
planes to the moving fibres along the based loop.  Such a trivialization
closes because an oriented two-plane bundle over \(S^1\) is trivial.  Relative
isotopy extension then gives the germ
\((x,z)\mapsto(t_{B_0}(x),z)\).  Thus the correction in (14) is framed, not
only a pair-map statement.

### Does the printed Baykur--Hamada topology sentence cause a conflict?

Their prose says the displayed bounding pair cobounds two copies of
\(\Sigma_1^4\).  Taken literally, that is incompatible with Euler
characteristic: two such components cannot reconstruct \(\Sigma_2^4\).
The proof does not import that sentence.  It uses their exact transported
word, their explicit disjointness statement, their printed mod-two classes,
and the independent partial/full cap computation.  These force
\(\Sigma_0^4\sqcup\Sigma_1^4\), with \(\delta_1,\delta_2\) on the planar
side.

## Two independent descriptions

1. **Levelwise surface description.**  Niu's coordinates give
   \((t,y,z)\mapsto(t,y,\beta_{t,y}(z))\).  The central slice is a pair of
   pants with exponent vector \((1,-1,-1)\).  This determines the surface
   restriction and the identity normal quotient.

2. **Based-ball/cocore description.**  Budney--Gabai construct the same map
   by isotopy extension of a based loop of one complementary ball around the
   other.  The endpoint fixes the balls and cuff spheres; the cocore action
   records the nontrivial barbell class.  This model supplies the relative
   cuff straightening and independently rules out interpreting the map as a
   merely formal product of surface twists.

The two descriptions agree: the point push is the central slice of the
based-ball motion, while the nontrivial cocore tubing occurs away from the
fixed local cuff collars.

The implantation data also have checks outside either local description.
The faithful six-branch-point quotient identifies the support as
\(\delta=\partial N(c_3\cup c_4)\) and gives \(i(B_0,\delta)=0\).  The
type-IIA four-boundary model supplies the embedded matching annulus and the
two disjoint section intersections.  Finally, the closed calculation
\(\widehat R^2=-2-1-1+2+2=0\) checks the aggregate framing independently of
the two relative Euler-number computations.  Thus support, embeddedness,
framing, and twist sign are not all inferred from a single schematic figure.

## Evidence boundary

The hostile audit is a mathematical audit, not a formal proof assistant
result.  Exact software checks cover the capping distinction, curve support,
intersection zero, integer exponent bookkeeping, and boundary-map
composition.  They do not certify embeddedness of the matching sphere,
relative isotopy extension, or the section resolutions.  Those steps are the
ordinary geometric arguments exposed above for specialist inspection.
