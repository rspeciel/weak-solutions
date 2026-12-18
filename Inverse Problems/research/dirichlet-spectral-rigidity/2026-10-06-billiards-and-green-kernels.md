# Billiard and Green kernel leads from the OpenAI mathematics release

**6 October 2026.** The strongest lead for this project is the analytic regularity mechanism in the two near-boundary Birkhoff manuscripts, release family 147. It suggests a precise intermediate statement about sparse rational caustics, followed by a substantially harder route toward ellipse rigidity. Family 369 supplies a secondary positivity mechanism for the conformal Green-operator formulation. Neither presently closes ordinary Dirichlet spectral rigidity.

The references below use the release snapshot [adc7f124](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a). Statements attributed to these manuscripts remain source claims unless a separate check is specified. The calculations below check a geometric reduction and a model linearization; they do not certify the full new Birkhoff theorem. This distinction matters because [the release README](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/README.md) explicitly allows issues in unformalized results.

## The dynamical hypothesis and the spectral target

[Physical-collar rigidity][B1], Theorem 1.2, asserts that a bounded strictly convex planar domain with smooth boundary of positive curvature is an ellipse if a full physical collar is continuously foliated by smooth closed strictly convex caustics. [Phase-foliation rigidity][B2], Theorem 1.1, instead starts with a full grazing phase annulus continuously foliated by individually invariant essential curves. Its Theorem 1.3 constructs an analytic physical collar before applying the companion theorem. No small eccentricity, proximity to an ellipse, or symmetry hypothesis appears in these statements. A Cantor family of grazing invariant curves does not meet either hypothesis.

This is relevant to [Note 03](03-wave-trace-and-billiards.tex), especially the localization gap for arbitrary ellipses, and to target A in [Note 09](09-research-program.tex). The useful intermediate problem is more precise than replacing the local Birkhoff theorem by a global one. In [Koval][K], Appendix A, Proposition A.1, global length-spectral determination of ellipses is conditional on the following assertion: there is a fixed numerator bound $p_0$ such that existence of integrable $p/q$-caustics for every $1\le p\le p_0$ and every sufficiently large $q$ forces a smooth convex table to be an ellipse. Here an **integrable rational caustic** means that its entire invariant curve consists of periodic points, as in Koval's Definition 1.2.

The new full-collar theorem does not supply that sparse-caustic assertion. With finitely many allowed numerators, these rotation numbers accumulate only at zero and do not fill an interval. Ordinary Laplace spectra create a further difficulty: Koval's Lemma 8.8 and Appendix B obtain visibility of the extreme lengths of a periodic-orbit family under non-incidence and local geometric hypotheses. Wave-trace singularities cannot be replaced by an independently marked length spectrum. Nor does the new dynamical theorem show that an arbitrary smooth isospectral competitor is strictly convex with positive curvature.

## A conditional regularity corollary

The first concrete target is the following.

**Proposed corollary of the release estimates.** Let $\Omega$ be a bounded strictly convex planar domain with $C^\infty$ boundary and positive curvature. Suppose that, for every integer $q\ge q_0$, its billiard admits an integrable rational caustic of rotation number $1/q$. Then $\partial\Omega$ is real analytic.

The argument in [B1, Section 2][B1s2] says explicitly that its regularity step uses only the $1/q$-leaves. Extracting the statement above therefore looks considerably more accessible than proving the sparse-caustic ellipse theorem. Its analytic dependence is Proposition 2.4 and the subsequent Wiener-space inversion. The geometric reduction can be isolated as follows.

Write the boundary support function as $h(\theta)$, with curvature radius $r=h+h''>0$. Normalize
$$
\frac{dx}{d\theta}=k r(\theta)^{1/3},\qquad
\theta=\phi(x),\qquad u=\log\phi',
$$
so that $x$ has period $2\pi$. Subtracting a telescoping endpoint integral from the oriented-line action and dividing by the normalization constant gives the source's action $D_u$, with
$$
D_u(X,X+s)=-s^3/24+O(s^5),\qquad
(D_u)_1(X,X+s)=s^2/8+a(X)s^4+O(s^5).
$$
Antisymmetry of $D_u$ and the stationary equation imply, for consecutive small positive steps $s,t$,
$$
|t-s|\le C s^4.
$$
The absence of a cubic term in the endpoint derivative is essential for the resulting estimates.

Here is a direct way to remove the full-collar assumption from the mesh comparison in Lemma 2.5. On any periodic orbit of a $1/q$-caustic, the positive lifted angular steps sum to $2\pi$. Let $m$ be their minimum, so $m\le2\pi/q$, and start the orbit there. Smooth positive curvature gives a uniform grazing neighborhood in which a small incoming step has a small next step and the displayed recurrence holds. Until a step could first exceed $2m$, its accumulated increase is bounded by
$$
Cq(2m)^4=16Cqm^4.
$$
For sufficiently large $q$, this is less than $m/2$, since $qm^3\le(2\pi)^3/q^2$. A first exit is impossible. Consequently every step is $O(q^{-1})$, adjacent steps differ by $O(q^{-4})$, and their fixed sum gives
$$
s_j=2\pi/q+O(q^{-3}),\qquad
X_j-x-2\pi j/q=O(q^{-2}).
$$
All constants depend on the fixed table, not the orbit or $q$. These are the real uniqueness bounds in Lemma 2.3, so each geometric periodic mesh coincides with the source's stationary mesh for its initial point. This uses all-point periodicity and an invariant graph covering the angular circle; a single periodic orbit would not suffice.

If $W_q(x;u)$ denotes the stationary action, the interior mesh variations cancel when differentiating in $x$. Periodic closure cancels the endpoint terms, hence $W_q'=0$. In the source's notation,
$$
C_{\pm q}(u)=-\frac{q^2}{6\pi}[W_q(\cdot;u)]_{\pm q}=0
\quad(q\gg1).
$$
Thus the sparse hypothesis supplies exactly the equations used in the regularity proof. A complete corollary should write out the uniform near-grazing implication used in the bootstrap and its oriented-line conventions. The bootstrap itself does not need a continuous family between the rational caustics.

## The analytic estimate to audit first

Proposition 2.4 claims that for arbitrary smooth inputs with a fixed finite derivative bound,
$$
dC_n(u)v=[b_n(u)v]_n,
\qquad \|b_n(u)-1\|_{C^m}\le K/|n|.
$$
There is also a Lipschitz estimate in the input and a holomorphic-strip version with relative width loss $1-K/n^2$. These are statements for arbitrary bounded trial inputs, not only for inputs already satisfying the caustic equations. That scope is indispensable for an inverse argument.

An exact model check supports the normalization. At the unit circle, $u=0$ and the stationary mesh is uniform. Put $\delta=2\pi/q$. The first-variation kernel on a cell is
$$
K_q(s)=2+\cos(\pi/q)-3\cos\bigl(\min(s,\delta-s)\bigr),
\qquad 0\le s\le\delta.
$$
For $q\ge2$, direct integration gives
$$
\int_0^\delta K_q(s)e^{iqs}\,ds
=-\frac{6\sin(\pi/q)}{q^2-1},\qquad
dC_q(0)[e^{iqx}]
=\frac{q^3\sin(\pi/q)}{\pi(q^2-1)}=1+O(q^{-2}).
$$
The complex variation denotes the complexification of the real derivative. This verifies the leading diagonal coefficient, not the nonlinear estimate.

Lemma 2.6 turns the claimed coefficient bounds into
$$
A(u)=\Pi_{\ge N}+R(u),\qquad \|R(u)\|\le C/N
$$
on an exponentially weighted Wiener space. The source then constructs an analytic solution of $C(u)=0$ with the original low modes by Newton iteration; the real-space contraction identifies it with the original smooth solution. The weighted matrix summation and the mesh scaling are consistent in the checks above. The first unaudited major input remains the complete uniform nonlinear bound in Proposition 2.4, including input differences, inverse changes of variable, and complex domains. No specific contradiction was found in this limited check, but the proposed corollary remains conditional on that input and the stated mesh construction.

## Why analyticity does not yet give an ellipse

[B1, Section 3][B1s3] constructs a parametrization analytic jointly in angle and rotation parameter. Proposition 3.3 is a Newton step across the retained resonances. Lemma 3.4 supplies both residual values and first parameter jets at every reduced rational $t_0=2\pi l/q$ with $q\le N$ in the parameter domain. Its orbit-closing argument invokes the full collar. Lemma 3.5 removes the zeros of
$$
d_n(t)=2i\sin(nt/2)/t
$$
through buffered Fourier division. Two such divisions explain why values alone are insufficient.

Sparse bounded-numerator caustics do not supply all those resonance conditions. Real analyticity of the boundary, which is analyticity in the angular variable, does not itself give analyticity of a conjugacy in the rotation parameter. This is the first clear obstruction to simply reusing the rest of the new proof.

The useful next question is whether sparse rational data can force the missing compatibility after the boundary has become analytic, or whether the global geometric argument can avoid constructing the joint collar. Either advance could address Koval's conditional length-spectrum theorem. Ordinary Dirichlet rigidity would still require a separate noncancellation and competitor-class argument.

## A secondary Green kernel mechanism

[The hot-spots manuscript][H], Theorem 5.1, asserts a kernel theorem independent of its eigenfunction application. For a bounded nonnegative disk density $a$ with
$$
\int_{\mathbb D}a|v|^2\le d\int_{\mathbb D}|\nabla v|^2,
\qquad 0<d<1,
$$
let $K(p,s)$ be its positive Poisson-resolvent kernel and $N(s,t)$ its positive boundary interaction kernel. Then
$$
D_p(s,t)=\frac{K(p,s)K(p,t)}{N(s,t)}\quad(s\ne t),
\qquad D_p(s,s)=0
$$
is conditionally negative semidefinite. Equivalently it is a squared Hilbert-space distance. Lemma 5.4 preserves the property that the entrywise reciprocal of a kernel matrix has at most one positive eigenvalue under a positive rank-one update along one of its columns. Proposition 5.5 applies this to the Green resolvent through positive quadrature.

For [Note 10](10-conformal-green-cycle-attack.tex), set $q=|f'|^2$ and $a=zq$, with $0<z<\lambda_1(\Omega)$. The required subcritical constant is $z/\lambda_1(\Omega)<1$, and the source's weighted Green operator is unitarily equivalent to $zT_q$. The zero-potential endpoint is treated separately in the source's Remark 5.2. Thus the kernel theorem fits the exact conformal reduction. A sensible limited experiment is to expand its finite-point conditional-negativity inequalities at $z=0$ and determine which coefficients can be expressed through the Green-cycle traces already available from the spectrum.

The obstruction is data, not the spectral-parameter interval: pointwise Poisson and interaction kernels contain boundary labels and eigenfunction information that the ordinary spectrum omits. An inequality valid for every admissible weight supplies no phase-recovery theorem by itself. The current missing steps in Note 10 remain uniform odd-mode separation, isolation of individual resonant products, and control of cancellation between Taylor orders. This kernel route should be stopped unless it yields an inequality in genuinely spectral quantities or a new constraint on their realizable values.

[B1]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Rigidity-of-Smooth-Billiards-with-a-Continuous-Caustic-Collar-September-24-2026/paper.pdf
[B2]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Continuous-Phase-Foliations-Create-Analytic-Caustic-Collars-September-24-2026/paper.pdf
[B1s2]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Rigidity-of-Smooth-Billiards-with-a-Continuous-Caustic-Collar-September-24-2026/build/sections/02-analytic.tex
[B1s3]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Rigidity-of-Smooth-Billiards-with-a-Continuous-Caustic-Collar-September-24-2026/build/sections/03-joint.tex
[K]: https://link.springer.com/article/10.1007/s00222-025-01397-y
[H]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Strict-hot-spots-and-absence-of-interior-critical-points-on-smooth-simply-connected-planar-domains-September-24-2026/main.pdf
