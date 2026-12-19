# Knots

[Open Notebook](../README.md) · [Results index](../README.md#results-index) · [Research](research/) · [Naming and updates](../README.md#notebook-conventions)

## Start here

For a smooth knot $K$ in the unit round $S^3$, the **conformal spectrum** of its
knot type at holonomy angle $\theta$ is the sequence $(L_j(K,\theta))_{j\geq1}$, where

$$
\Lambda_j(K,\theta)=\sup_{\varphi\in\operatorname{Conf}(S^3)}
  \lambda_j(\varphi K;\theta),\qquad
L_j(K,\theta)=\inf_{J\sim K}\Lambda_j(J,\theta).
$$

Here $\lambda_j$ is the $j$th Friedrichs eigenvalue of the flat complex line
with meridional holonomy $e^{i\theta}$, where $0\leq\theta\leq 2\pi$ with the
endpoints identified. At each index the infimum runs
over all smooth embeddings ambient isotopic to $K$. We write $L_j(K)$ and
$\Lambda_j(K)$ at half flux, $\theta=\pi$. The program asks about continuity
in flux, rigidity of the unknot benchmark, surgery, extremal knot types,
and the topology determined by the family. [Research program](research/variable-flux/aharonov-bohm-knot-research-program.tex)

## Reading map

The [variable-flux notes](research/variable-flux/) cover the full holonomy circle. The [half-flux guide](research/half-flux/README.md) indexes the branched-cover arguments at $\theta=\pi$.

- [Flux continuity](research/variable-flux/flux-continuity-handoff.tex) collects the estimates and the unresolved selection step at half flux.
- [Distinguishing nontrivial knots](research/variable-flux/distinguishing-nontrivial-knots-handoff.tex) asks for a separation between two nontrivial knot types and proposes a third-eigenvalue test.
- [Uniform spectral bounds](research/variable-flux/uniform-spectral-bounds.tex) reconstructs the proof from the ribbon construction and spectral localization. For each knot type and index, one representative works for every flux angle. The strict comparison with complementary Dirichlet caps gives $\sup_\theta L_1(K,\theta)<3$.

### Continuity at half flux

Prove lower semicontinuity of $\theta\mapsto L_1(K,\theta)$ at $\theta=\pi$.
The program proves an explicit modulus on bounded conformal-length
sublevels. For the unrestricted infimum it obtains upper semicontinuity
and continuity at trivial holonomy ($\theta=0\bmod 2\pi$).

Given $\theta_n\to\pi$, it suffices to select almost-minimizers $K_n$ at
$\theta_n$ for which the Möbius supremum of the first eigenvalue at the
increment $\theta_n-\pi$ tends to zero. High-winding unknots show why
bounded optimized eigenvalues alone cannot provide this control. The
smallest-bad-scale argument excludes concentration in shrinking tubes about
a smooth core compact in the chosen stereographic chart. The general
selection problem remains open. [Program, Sections 3–6](research/variable-flux/aharonov-bohm-knot-research-program.tex)

### Half-flux results used by the program

At $\theta=\pi$ the operator is the odd Laplacian of the round double
branched cover.

| Question | Half-flux result |
|---|---|
| Rigidity and extremal types | Every nontrivial type has first entry at least $5/4+\delta$, with a universal $\delta>0$. Ribbon competitors give a common upper bound $c_1<3$. The value of the nontrivial infimum and its attainment remain open. [Knot gap](research/half-flux/conformal-spectrum/uniform-mobius-gap.tex) · [Ribbon construction](research/half-flux/conformal-spectrum/conformal-spectra-connected-sums.tex) |
| Higher unknot eigenvalues | At each index the optimized value is the larger of the great-circle odd eigenvalue and the ordinary round eigenvalue, counting zero first. The higher-index benchmark at $0<\theta<\pi$ remains open. [Mixed-boundary proof](research/half-flux/branched-cover-spectral-geometry.tex) |
| Connected sums | At every index, the invariant of a connected sum is at most the larger summand value. Equality holds for the stabilized invariant. The reverse inequality for the original invariant remains open. [Surgery and stabilization](research/half-flux/conformal-spectrum/conformal-spectra-connected-sums.tex) |

### Can a single spectrum detect the unknot?

For each $N\ge1$ there is a nonempty open set of lists that every knot type
can realize as its [first $N$ odd eigenvalues](research/half-flux/scalar-spectrum/finite-spectral-prescription-for-knots.tex).
A [full scalar spectrum](research/half-flux/scalar-spectrum/spectral-compactness.tex)
allows only finitely many knot types. Whether an unknot and a nontrivial
knot can share one remains open. The [half-flux guide](research/half-flux/README.md)
also covers the gap for links and the extra information carried by eigenfunctions.

## Adding a note

Link a variable-flux note in the reading map above. Link a half-flux note in the [branched-cover guide](research/half-flux/README.md). If it changes an input to the [variable-flux program](research/variable-flux/aharonov-bohm-knot-research-program.tex), update that comparison here and in the program.

## Building

Compile from the directory containing the chosen source. The [TeX instructions](../BUILD.md) give an example. Keep the [variable-flux notes](research/variable-flux/) beside the [half-flux collection](research/half-flux/README.md) so the links to the companion proofs resolve.
