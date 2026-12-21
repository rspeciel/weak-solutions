# Spectral Methods

[Open Notebook](../README.md) · [Results index](../README.md#results-index) · [Research](research/) · [Naming and updates](../README.md#notebook-conventions)

How much of a classical theorem can one recover from an eigenvalue, a spectral projection or a propagation law? The notes include alternative proofs of known results. The references in each note identify the earlier arguments.

## Reading map

### Geometry and topology

- [Four vertices and the Schwarzian](research/geometry/2026-12-19-four-vertices.tex) · For a noncircular smooth Jordan curve, $m$ interior zeros of the Schwarzian of a conformal parametrization force at least $2m+4$ vertices. The converse prescribes the zeros and the preimages of an admissible even number of vertices.
- [Green–Osher and the planar Minkowski problem](research/geometry/2026-12-19-green-osher.tex) · The positive direction of $1+\partial_\theta^2$ gives a relative curvature inequality with the reference body centered at its centroid. The cone-volume uniqueness statement has a parallelogram exception.
- [Division algebras and Borsuk–Ulam](research/geometry/2026-12-19-borsuk-ulam.tex) · An index argument for odd matrix maps yields the divisibility obstruction and the dimensions $1,2,4,8$. The discussion of Gilkey’s spectral proof compares the invariants.

### Harmonic analysis

- [Kadec’s quarter theorem](research/harmonic-analysis/2026-12-19-kadec.tex) · Integrating the perturbation estimate for a bounded self-adjoint generator gives the strict quarter threshold for exponentials.
- [Exponential Riesz bases on convex sets](research/harmonic-analysis/2026-12-21-convex-riesz-bases.tex) · The cited criterion requires a centrally symmetric polytope with centrally symmetric facets, up to closure. The final section gives a quantitative perturbation estimate for a given basis.
- [Sharp Remez inequality on the circle](research/harmonic-analysis/2026-12-19-remez-circle.tex) · The disk Dirichlet-to-Neumann map reduces the estimate to a mixed boundary comparison, including equality.
- [Turán, Logan and sphere packing](research/harmonic-analysis/2026-12-19-turan-ball.tex) · Finite propagation relates three Fourier inequalities to the zero Neumann, first Dirichlet and first positive radial Neumann frequencies of a ball.
- [One-sided Gaussian approximation](research/harmonic-analysis/2026-12-19-gaussian-extrema.tex) · For Fourier support in a ball of radius $2R$, the optimal integrals are diagonal heat kernels at the center of the ball of radius $R$. The two boundary conditions distinguish the minorant and majorant.

### Number theory and complex analysis

- [Four squares](research/number-theory/2026-12-19-four-squares.tex) · Counting modes that descend to torus quotients gives Jacobi’s representation formula.
- [Hurwitz approximation](research/number-theory/2026-12-19-hurwitz-tori.tex) · Changes of the first eigenspace along a family of flat tori give the two largest approximation constants. The bound for the remaining classes is nonoptimal.
- [Irrationality by dimension](research/number-theory/2026-12-19-irrationality-by-dimension.tex) · Raising the dimension by two in a radial Helmholtz equation gives a recurrence and a proof of the irrationality of $\pi^2$.
- [Picard and Montel](research/2026-12-19-picard.tex) · A logarithmic covering and the Fourier integral for transience in dimension three give the normal-family estimate.

## Adding a note

Link each source under its question and state the hypotheses and limitations. Follow the [notebook conventions](../AGENTS.md#adding-a-note).

## Building

Each note is self-contained. Compile from its own directory using the [TeX instructions](../BUILD.md).
