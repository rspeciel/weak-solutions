# A kernel positivity lead for DtN properties

**6 October 2026.** The reciprocal-kernel theorem in release family 369 may help with planar positivity questions. It does not presently advance the finite-symmetry-channel or higher-dimensional commutator programs. No new DtN theorem is claimed here.

The source is [*Strict hot spots and absence of interior critical points on smooth simply connected planar domains*][H], at release snapshot [adc7f124](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a). Its theorem and analytic limiting arguments were inspected for their hypotheses. The full proof was not independently audited. The [combined manuscript](https://arxiv.org/abs/2608.05577v2) treats smooth potentials and conformal factors on the closed ball. Older supporting notes here use compact-support assumptions.

## The mechanism and its restricted setting

Theorem 5.1 assumes a bounded nonnegative density $a$ on the disk satisfying
$$
\int_{\mathbb D}a|v|^2\le d\int_{\mathbb D}|\nabla v|^2,
\qquad v\in H^1_0(\mathbb D),\quad 0<d<1.
$$
For the associated positive Poisson-resolvent kernel $K(p,s)$ and boundary interaction kernel $N(s,t)$, it asserts that
$$
D_p(s,t)=\frac{K(p,s)K(p,t)}{N(s,t)}\quad(s\ne t),
\qquad D_p(s,s)=0,
$$
is conditionally negative semidefinite. Equivalently, each finite matrix of these values is a matrix of squared Hilbert-space distances. Lemma 5.4 supplies an algebraic ingredient: a positive rank-one update along a kernel column preserves the condition that the entrywise reciprocal matrix has at most one positive eigenvalue. Proposition 5.5 passes from positive finite quadrature to the Green resolvent; the boundary passage is treated in Lemma 5.6.

The sign and spectral range are substantive. In the nonnegative-Laplacian convention of these notes, the source concerns $\Delta-a$, hence potentials $q=-a\le0$, subject to strict subcriticality. It is not a result for arbitrary real $q$ with merely nonresonant zero energy. Shifting the energy to achieve positivity changes the measured static DtN map. The disk geometry also does not provide a higher-dimensional theorem.

A bounded first investigation would ask whether the reciprocal inertia inequality yields a useful constraint on kernels already determined by the full planar boundary operator. One must first identify exactly which boundary limits of $K$ and $N$ are known, and what interior normalization remains. An operator-valued or quantitative consequence would require additional work; neither an explicit coercivity constant nor a commutator estimate follows from conditional negativity alone. The corresponding ordinary-spectrum data obstruction is discussed in the [Dirichlet remarks](../../dirichlet-spectral-rigidity/2026-10-06-billiards-and-green-kernels.md).

## Why the symmetry-channel gap remains

[Document 19](19-finite-symmetry-channels.tex), equations (5.4)–(5.7), gives the exact reflection reduction. For $q=V+W$ and its reflected potential $q^\phi=V-W$, zero off-diagonal channel conversion means
$$
\Lambda_{V+W}=\Lambda_{V-W}.
$$
Showing $W=0$ still requires an argument using the isometry-orbit relation and the exact products of solutions for the two different potentials. A finite-group Fourier transform only reorganizes this equality. A positivity inequality valid for all subcritical potentials does not force an orbit difference to vanish, and the reciprocal-kernel theorem supplies no such equality characterization.

The release review likewise found no direct input for the lower-symbol hierarchy or the twisted-cover sectors in [Document 20](20-research-directions.tex). Those programs ask for transport constraints on higher boundary jets or control in nontrivial deck representations. They should retain their existing status. The kernel theorem is worth remembering when a planar positivity question is isolated, but it does not justify changing the current research priorities.

## Operator-algebra stability requires stronger data

Two further abstracts were screened for the quantitative commutation problem. Family 288, [*Kadison's similarity theorem through uniform derivation estimates*][S], claims a universal hyperreflexivity constant for unital von Neumann algebras. A possible application would require an appropriate bounded model of the DtN operator and uniform commutator control against the unit ball of the entire relevant algebra. A bound on $[\Lambda,\Delta_{\partial M}]$ for one unbounded generator does not supply that hypothesis, especially across small spectral gaps. Family 289, [*Universal strong Kadison–Kastler stability*][KK], assumes two-sided operator-norm closeness of the unit balls of two algebras. Approximate commutation with the boundary Laplacian is not such closeness. These are hypothesis comparisons at abstract level, not audits of the new operator-algebra proofs.

[H]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Strict-hot-spots-and-absence-of-interior-critical-points-on-smooth-simply-connected-planar-domains-September-24-2026/main.pdf
[S]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Kadisons-similarity-theorem-through-uniform-derivation-estimates-September-23-2026/paper.pdf
[KK]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Universal-strong-Kadison-Kastler-stability-September-23-2026/paper.pdf
