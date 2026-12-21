# Dirichlet Spectral Rigidity

[Open Notebook](../../../README.md) · [Inverse Problems](../../README.md)

## Start here

Start with the [project guide](00-project-guide.tex) for the ordinary Dirichlet spectrum of a Euclidean domain. The main case here is a smooth connected planar domain. Both general rigidity and the construction of a smooth connected isospectral pair remain open in these notes.

The [6 October 2026 assessment](2026-10-06-billiards-and-green-kernels.md) develops the conditional
sparse-caustic analyticity route and a secondary reciprocal Green-kernel
approach, with their exact dependencies and remaining spectral gaps.

## Reading map

| Notes | Scope |
|---|---|
| [01 · Problem and status](01-problem-and-current-status.tex) | Domain classes, precise questions, and status distinctions. |
| [02 · Heat invariants](02-heat-invariants-and-compactness.tex) | Audible heat data and the distinction between compactness and uniqueness. |
| [03 · Wave trace](03-wave-trace-and-billiards.tex) | Length data, cancellation, and restricted billiard rigidity. |
| [04 · Shape variation](04-shape-variation-and-local-rigidity.tex) | Full multiplicity blocks, gauge, and local or infinitesimal questions. |
| [05 · Transplantation](05-transplantation-and-counterexamples.tex) | Exact transplantation and the smooth-seam obstruction. |
| [06 · Model classes](06-positive-results-and-model-classes.tex) | Positive results with their comparison classes. |
| [07 · Enhanced data](07-enhanced-data-and-missing-information.tex) | Stronger boundary data and what ordinary eigenvalues omit. |
| [08 · Finite windows](08-globalization-finite-data-and-compactness.tex) | Finite spectral windows, tails, and globalization gaps. |
| [09 · Research program](09-research-program.tex) | Proof and counterexample directions with stopping criteria. |
| [10 · Green cycles](10-conformal-green-cycle-attack.tex) | Green-operator reduction, disk Hessians, and finite-band quadratic recovery. |
| [11 · Schiffer folds](11-schiffer-counterexample-search.tex) | Schiffer folds, the one-tile seam obstruction, and mixed-boundary doubling. |
| [12 · Multiplication slices](12-dirichlet-multiplication-slices.tex) | For a smooth source the spectrum and finitely many complete triple-product matrices suffice. The number depends on the source. See [07](07-enhanced-data-and-missing-information.tex). |
| [13 · Triangles](13-three-dirichlet-eigenvalues-triangles.tex) | The proposed classification singles out ranks $(1,2,3)$. The positive case depends on a numerical certificate. |
| [14 · Convex drums](14-convex-drums-heat-remainders.tex) | Reported residual uniqueness in Hausdorff topology and finite windows near regular polygons. The $4n$ count is for heat samples. See [08](08-globalization-finite-data-and-compactness.tex) on nested finite fibers. |

For a comparison with boundary measurements, see [enhanced Steklov data and the Dirichlet spectrum](../steklov-spectrum-and-dtn-operators/boundary-data/enhanced-data-and-dirichlet-comparison.tex).

### Open steps

Note 10 records an exact conformal reduction in the simply connected case
and quadratic Fourier-magnitude recovery for band-limited leading profiles,
modulo the stated disk-automorphism gauge. The cutoff concerns Fourier modes
of the perturbation. It gives no cutoff on the required eigenvalues.
Uniform separation of the infinite tail, recovery of individual resonant
phases and nonlinear control between Taylor orders are still missing.
Strict convexity of individual spectral functionals alone does not give
injectivity of the spectral map.

In Note 11, moving disconnected components leaves the connected-domain
problem open. The Hadamard block vanishes on a two-dimensional subspace,
so other parts of the cluster may still move. The mixed-boundary doubling
criterion needs a smooth Euclidean construction. The turning argument excludes smooth
assemblies of an odd number of copies (at least three) of a single disk
tile with at most three active sides under the stated whole-side gluing
rules. Even numbers of copies and multiple tile types remain open here.

## Adding a note

Add the source to the reading map. Include new numbered notes in the [project guide](00-project-guide.tex) and update the open steps above when a gap changes.

## Building

Notes 00–09 and 11 use [dirichlet_spectral_common.inc](dirichlet_spectral_common.inc)
and [dirichlet_spectral_references.bib](dirichlet_spectral_references.bib).
Notes 10 and 12–14 have their own preambles and bibliographies.
Compile each numbered source separately.

Compile from this directory with output in temporary storage, following the
[TeX instructions](../../../BUILD.md). Run BibTeX for roots
using the shared database.
