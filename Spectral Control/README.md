# Spectral Control

[Open Notebook](../README.md) · [Results index](../README.md#results-index) · [Research](research/) · [Naming and updates](../README.md#notebook-conventions)

## Start here

The three questions are how to prescribe a low spectrum, how to optimize a spectral functional in a conformal class and how the determinant varies among polygons of fixed area. The [optimization guide](research/functional-optimizers.tex) introduces the numbered series.

## Reading map

### Prescribing small eigenvalues

On [closed connected oriented hyperbolic surfaces](research/small-eigenvalues.tex) of genus $g\ge2$, how many positive eigenvalues can one prescribe? For $1\le k\le2g-3$, Theorem A gives the threshold $g\ge\binom{k}{2}$ for arbitrary prescription near zero with a uniform gap above the list. Theorem B gives the logarithmic correction to the graph approximation. By Theorem C, every nondecreasing list of $2g-3$ values in $(0,1/4]$ is realizable in genera two and three. In each higher genus some lists are impossible.

### Spectral optimization

Notes 01–09 develop the variational approach. The central open step is to pass from finite-dimensional approximations to the full conformal space.

| Note | Scope and recorded limitation |
|---|---|
| [01 · First variation](research/01-variation-and-balance.tex) | First variation at multiple eigenvalues and exact spectral balance. |
| [02 · Plateau expansion](research/02-plateau-and-ricci.tex) | Ricci-flow and determinant comparison conditional on a parameter-uniform all-orders plateau expansion. |
| [03 · Galerkin approximation](research/03-finite-dimensional-uniformization.tex) | Fixed-Galerkin critical metrics and flows under the same analytic input. |
| [04 · Heat cutoff](research/04-heat-cutoff-and-determinant.tex) | Heat-cutoff approximation and curvature control on a common compact metric family. |
| [05 · Compactness](research/05-compactness-obstruction.tex) | Even growing finite windows admit centered values tending to zero while the logarithmic determinant tends to $-\infty$. |
| [06 · Frequency response](research/06-frequency-response.tex) | The flat multipliers are explicit. The curved, parameter-uniform counterpart remains open. |
| [07 · Hyperbolic residual](research/07-hyperbolic-heat-residual.tex) | Hyperbolic response and a fixed-Galerkin loop correction; transfer to a finite spectral cutoff remains open. |
| [08 · Research program](research/08-research-program.tex) | Proposed local branches, global truncation, compactness, and further directions. |
| [09 · Determinant stability](research/09-ops-determinant-stability.tex) | Fixed-area logarithmic determinant deficit controls the background $H^1$ norm, with Hersch balancing on the sphere. |

#### Scope of the estimates

The guide explicitly treats the all-orders plateau expansion, including
metric-parameter derivatives, as an assumed external input. The fixed-Galerkin
theorems do not establish a flow or uniformization theorem on the full
conformal space. Flat response calculations also require new estimates before
they can be used on varying curved backgrounds.

In Note 09 the squared $H^1$ norm of the mean-zero coordinate is
bounded by $C\delta$, where $\delta$ is the logarithmic determinant
deficit. The full conformal exponent has the bound
$C(\delta+\delta^2)$. The estimate using the unlogged determinant gap
applies near the maximum.

The dated [OpenAI release assessment](research/2026-10-06-spectral-convergence-and-compactness.md) compares
new spectral-convergence and geometric-regularity claims with the local gaps
and gives a bounded-curvature obstruction to smooth compactness.

### Polygonal domains

For convex polygons of fixed positive area and any fixed number of sides, [Theorem 1](research/polygonal-determinants.tex) shows that the Dirichlet determinant is unbounded above. The infimum is positive and attained for triangles and zero for four or more sides. Theorem 2 explains how the local stability of regular polygons changes with area.

## Adding a note

Link the source under the corresponding question above. For a new numbered optimization note, add its entry and dependencies to the [optimization guide](research/functional-optimizers.tex). Keep independent articles separate from that numbering.

## Building

The guide, nine numbered notes and both articles have independent preambles and inline bibliographies. Compile from [research/](research/) using the [TeX instructions](../BUILD.md).
