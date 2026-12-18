# OpenAI release connections to spectral optimization

6 October 2026. No identified release theorem resolves the full conformal local branch or the global compactness problem. Even uniform two-sided curvature bounds, convergence of every eigenvalue and positive-time heat trace, and a determinant approaching its maximum do not imply the smooth compactness needed by the plateau argument. Exact criticality or an equivalent differential estimate remains essential.

The manuscript claims below refer to [release snapshot adc7f124](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a). The full proofs have not been audited. The conformal sequence below and the finite-rank approximation argument were checked directly.

## The existing analytic targets

[Note 08](08-research-program.tex), Sections 3–5, identifies the first local target: prove positivity of the exact torus lattice multiplier in every nonzero Fourier mode, uniformly through $|\xi|^2\asymp\Lambda$, then control the nonlinear remainder in the same parameter-dependent norm. The Euclidean heat multiplier in [Note 06](06-frequency-response.tex) satisfies

$$
 m_t(r)\asymp\frac{r}{(1+tr)^2}>0.
$$

At high frequencies the derivative gains two derivatives; a fixed finite-dimensional implicit-function argument does not give an inverse on the full conformal space. A curved version must also control lower-order terms, kernels and metric-parameter derivatives.

The global target is different. [Note 05](05-compactness-obstruction.tex) already shows that changing finite spectral windows cannot enforce compactness through their values alone. Exact balance, second variation, or a genuinely multiscale hypothesis must rule out oscillations below the spectral resolution. [Note 09](09-ops-determinant-stability.tex) gives background $H^1$ control from determinant deficit; it does not give high derivatives.

## An obstruction with bounded curvature and convergent heat traces

Let $g_0=dx^2+dy^2$ on the unit-area square torus $(\mathbb R/\mathbb Z)^2$. Put

$$
 u_n(x,y)=\frac{\sin(2\pi nx)}{(2\pi n)^2},\qquad
 c_n=\frac12\log\int_{\mathbb T^2}e^{2u_n}\,dx\,dy,
 \qquad g_n=e^{2f_n}g_0,
 \quad f_n=u_n-c_n.
$$

Every $g_n$ has area one in the same conformal class. Since $u_n$ has mean zero, Taylor expansion gives $c_n=O(n^{-4})$. The densities tend uniformly to one, and $f_n\to0$ in $C^1$. With the curvature convention $K_{e^{2f}g_0}=-e^{-2f}(\partial_x^2+\partial_y^2)f$,

$$
 K_{g_n}=e^{-2f_n}\sin(2\pi nx).
$$

Thus $|K_{g_n}|\le2$ for all sufficiently large $n$. Nevertheless,

$$
 \partial_x K_{g_n}(0,y)=2\pi n\,e^{2c_n},
$$

so the intrinsic curvature-gradient norms are unbounded. There is no smoothly convergent subsequence, even after arbitrary pullbacks, because their supremum norms are diffeomorphism invariant. More directly, the uniformly vanishing $f_n$ have second derivatives $-\sin(2\pi nx)$, excluding $C^2$ convergence in the fixed conformal chart.

Conformal invariance of the two-dimensional Dirichlet energy and the min–max principle give, with $\eta_n=\|f_n\|_\infty\to0$,

$$
 e^{-2\eta_n}\lambda_k(g_0)
 \le\lambda_k(g_n)
 \le e^{2\eta_n}\lambda_k(g_0).
$$

Hence every ordered eigenvalue converges. The same bound dominates the heat series by $\sum_k e^{-t_0\lambda_k(g_0)/2}$ for $t\ge t_0>0$, so heat traces converge locally uniformly on strictly positive times. Finally, the flat Polyakov identity of [Note 09](09-ops-determinant-stability.tex) gives

$$
 \mathcal D(g_0)-\mathcal D(g_n)
 =\frac1{12\pi}\int|\nabla u_n|^2\,dA_{g_0}
 =\frac1{96\pi^3 n^2}\longrightarrow0.
$$

This strengthens the diagnostic in Note 05 by keeping curvature bounded and determinant near maximal, at the cost of weakening its determinant-collapse conclusion. It does not contradict the proposed theorem for exact critical points: these metrics have not been shown to satisfy the spectral balance equation. It identifies exactly what a compactness proof must use beyond these convergent scalar quantities.

## Spectral convergence and RCD spaces

Family 211, [Spectral convergence for critical FK–Ising planar maps](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Spectral-convergence-for-critical-FK-Ising-planar-maps-October-5-2026/spectral-convergence-critical-fk-ising-planar-maps.pdf), **Lemma 9.2**, gives a transferable functional-analytic template. In a common Hilbert space it constructs approximants with

$$
 \operatorname{rank}Q_{n,j}\le C_0 2^j,
 \qquad
 \|F-Q_{n,j}F\|^2\le C_1 2^{-pj}\mathcal E_n(F),
 \qquad p=7/10,
$$

and compactness of the approximants at each fixed $j$. A diagonal argument gives strong compactness of bounded-energy functions. Applying the rank bound to the span of the first $i+1$ eigenfunctions gives $\lambda_{n,i}\ge c i^p$, which supplies uniform heat tails. **Lemma 9.3** then treats inverse-kernel compactness.

The difficult geometric input in that paper is a multiscale block-energy estimate for its particular random-map ensemble. We do not have its analogue from exact balance. Moreover, compactness of bounded-energy functions is not compactness of the metric coefficients. The torus sequence above already enjoys ordinary uniform elliptic function-space compactness, yet loses smooth metric compactness. These lemmas could organize a proof after the necessary geometric estimates are obtained; they do not obtain those estimates for us.

Family 357, [Bi-Lipschitz Coordinates at Regular Points of Noncollapsed RCD Spaces](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Bi-Lipschitz-Coordinates-at-Regular-Points-of-Noncollapsed-RCD-Spaces-September-25-2026/paper.pdf), **Theorem 1.1**, states open charts with a dimension-only distortion constant; the neighborhood depends on the space and point. It assumes noncollapsed $\mathrm{RCD}(K,n)$ geometry and that all pointed tangents at the point are Euclidean. The source explicitly does not assert Hölder metric coefficients or bounded Laplacians of the resulting coordinates. Our torus sequence has a uniform lower Ricci bound and uniformly controlled coordinates already. Therefore this theorem, even with all its hypotheses supplied, cannot yield the missing smooth bootstrap.

## Other apparent connections

Family 090, [An atomic certificate for triangular lattice universal optimality](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/paper.pdf), **Theorems 1.1–1.2**, constructs sharp Gaussian Fourier minorants for energy minimization among planar point configurations. Gaussian optimization among lattices was already known, as its introduction explains. The missing torus estimate concerns all conformal Fourier perturbations of a fixed lattice, not the lattice's scalar Gaussian energy. No positivity statement for our lattice Hessian follows from those theorems.

Family 349, [The Solomon–Yau least-volume theorem](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Solomon-Yau-least-volume-theorem-September-23-2026/paper.pdf), **Theorem 1.1**, concerns minimal hypersurfaces of round spheres. At a balanced metric, our weighted spectral map has constant norm, but its coordinates generally have different eigenvalues. Constant norm does not imply minimality, isometry, or codimension one; the hypotheses required for that theorem are absent. Its surface volume gap also predates this release.

Family 374's [Brenier-map stability theorem](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Sharp-One-Third-Stability-of-Brenier-Maps-September-25-2026/article.pdf), **Theorem 1.1**, controls map values in $L^2$ from a Wasserstein perturbation of targets. It gives no derivative estimate for the metric reconstructed from a map. It cannot exclude the conformal oscillations above.

The local problem still requires a uniform estimate for the torus multiplier and its nonlinear remainder. The compactness problem calls for derivative bounds from balance or optimality.
