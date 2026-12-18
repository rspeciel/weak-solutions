# Eigenalgebra directions from the OpenAI mathematics release

This assessment of the 6 October 2026 release studies how a metric can vary while preserving selected eigenfunctions. It gives a test for statements involving finitely many entries of the multiplication table. The release does not settle finite generation of the spectral algebra or the descent from orbitwise torus actions to local Killing fields discussed in [Note 16, Section 8](../product-complexity/16-row-finite-product-bases.tex).

For $\rho_j=\sqrt{\lambda_j}$ and $c_{ijk}=\int \varphi_i\varphi_j\overline{\varphi_k}\,dV_g$, a separate question asks whether the bounds

$$
 |c_{ijk}|\le C_i\exp\bigl(-a_i|\rho_j-\rho_k|^{1/\sigma}\bigr)
$$

for every fixed $i$ and all $j,k$, with $a_i,C_i>0$, characterize intrinsic Gevrey regularity of order $\sigma>1$. [Note 19, Section 1](../spectral-characterizations/19-analytic-triple-products.tex) treats the real-analytic case $\sigma=1$.

## Preserving selected eigenfunctions under metric changes

In [*Smooth counterexamples to Yau’s nodal upper bound in dimensions three and four*][nodal], Proposition 5.2 makes a selected eigenvalue simple while preserving its eigenfunction and the volume form. Its stated hypotheses concern an eigenfunction on $S^3$ which agrees with $\Re(x_1+ix_2)^n$, $n\ge2$, on a round annulus. Those hypotheses enter the simplicity argument.

The underlying metric identity has a more general elementary formulation, checked directly here. Let $f_1,\ldots,f_r$ be real eigenfunctions on a closed Riemannian manifold. Choose a smooth, compactly supported, $g$-selfadjoint endomorphism $K$ satisfying

$$
 \operatorname{tr}K=0,\qquad K\nabla f_a=0\quad(1\le a\le r),
$$

and define

$$
 g_t(X,Y)=g(e^{-tK}X,Y).
$$

Then

$$
 dV_{g_t}=dV_g,\qquad
 \Delta_{g_t}f=\operatorname{div}_g(e^{tK}\nabla_g f),
 \qquad \Delta_{g_t}f_a=\Delta_gf_a.
$$

Here $\Delta=\operatorname{div}\nabla$; the conclusion is unchanged under the manuscript’s opposite sign convention. The determinant identity gives the first equality, and the inverse metric and unchanged divergence density give the second. Thus the chosen eigenfunctions, their eigenvalues and their mutual triple integrals remain exactly fixed.

On an open set where the gradients span a constant-rank subbundle of codimension at least two, nonzero such $K$ can be constructed as trace-free symmetric endomorphisms of its orthogonal complement. If the gradients span the entire tangent bundle, this construction forces $K=0$; a one-dimensional complement also has no nonzero trace-free symmetric endomorphism.

**First test.** On a round sphere of dimension at least three, preserve one specified spherical harmonic and choose $K$ in a region where its gradient is nonzero. Compute the first variation of scalar curvature to distinguish a metric change from a diffeomorphism variation. This is a manageable finite-data experiment. Preserving several functions requires checking the rank condition first. The identity does not preserve their products as eigenfunctions, the remaining eigenvalues, or the full multiplication algebra; simplicity in the general setting is also a separate question.

## From quasimodes to exact eigenfunctions

Proposition 4.4 of [the same paper][nodal] converts specially prepared quasimodes $U_n$ into exact eigenfunctions $U_n/v_n$, with $v_n>0$, of nearby ordinary metrics on $S^3$. The zero set is preserved and a prescribed round exterior remains unchanged. Besides that exterior condition, its inputs include

$$
 |U_n|+n^{-1}|\nabla U_n|\ge n^{-B}W_n
$$

and weighted derivative bounds for both $U_n$ and its residual through a specified finite order. For every prescribed $k,P$, sufficiently accurate inputs yield a metric change bounded by $n^{-P}$ in $C^k$.

The scalar residual-correction identity in Lemma 4.1 is directly verifiable. Passing from independent conductivity and density to an ordinary metric requires the additional positive conjugating factor and annular determinant repair in Lemma 4.3 and Proposition 4.4. Thus a weighted-operator construction alone is insufficient.

This is useful for constructing selected exact eigenpairs, but the Gevrey question has different quantifiers. Its required estimate controls all derivative orders simultaneously, with factorial growth and a common Gevrey radius. The paper’s finite-order constants and frequency thresholds are not controlled in that way. Smooth convergence of its successive metrics does not establish convergence in any fixed Gevrey class.

A simpler preliminary Gevrey test uses the preceding identity: start with analytic $g,f_a$ and choose compactly supported Gevrey-$\sigma$ tensors $K$, $\sigma>1$, satisfying the annihilation constraints. This preserves the selected data within the Gevrey class. To obtain an intrinsically nonanalytic example, one must additionally rule out an analytic metric after a change of coordinates, for example by a nonconstant curvature invariant which agrees with its constant background value on an open set. Even such examples would test the proposed characterization, not prove the required bounds for all $j,k$.

## Other apparent connections

| Released family | Missing implication for this project |
|---|---|
| [304 Hilbert–Smith][catalogue] | A Lie-group conclusion requires a faithful continuous action of a locally compact group on a manifold. Orbitwise toral dynamics do not supply that global group, local compactness, or descent to the base. |
| [325 Complete Crouzeix][catalogue] | The half-wave generator is selfadjoint. Its ordinary spectral calculus already has the sharper constant one; a general numerical-range bound does not supply multiplication support or locality. |
| [335 Scalar curvature and aspherical manifolds][catalogue] | The relevant flatness conclusion assumes nonnegative scalar curvature and asphericity, neither supplied by row-finiteness in general. |
| [339 Entropy rigidity][katok], Theorem 1.1 | It assumes strictly negative curvature and equality of Liouville and topological entropy. It neither identifies quantum limits nor applies to the zero-entropy dynamics in the row-finite route. |
| [344 Metric Blaschke][blaschke], Theorem 1.1 | It assumes injectivity radius equals diameter. Finite products, balanced projectors and toral orbit closures do not establish this minimizing-distance condition. |
| [349 Solomon–Yau][catalogue] | A volume bound for minimal hypersurfaces gives no closure of a polynomial filtration, and does not establish row-finiteness of focal submanifolds. |

## Evidence scope

The assessment uses the [release catalogue][catalogue] and selected results of the papers linked above. The complete proofs and Lean artifacts have not been independently audited. The metric identity follows directly from the calculation above.

[nodal]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Smooth-counterexamples-to-Yaus-nodal-upper-bound-in-dimensions-three-and-four-September-23-2026/paper.pdf
[katok]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Entropy-equality-and-local-symmetry-in-negative-curvature-September-23-2026/paper.pdf
[blaschke]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-metric-Blaschke-theorem-September-23-2026/paper.pdf
[catalogue]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/CONTENTS.md
