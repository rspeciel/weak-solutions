# Inverse Problems

[Open Notebook](../README.md) · [Results index](../README.md#results-index) · [Research](research/) · [Naming and updates](../README.md#notebook-conventions)

## Start here

The main distinction is what one can measure. The full Dirichlet-to-Neumann map sends each boundary voltage to its boundary flux. Its Steklov spectrum records eigenvalues with multiplicities. Interior Dirichlet eigenvalues give another data set. The filling area problem asks how small the interior can be under a lower bound on boundary distances.

## Reading map

| Given data | Question | Reading guide |
|---|---|---|
| Full Dirichlet-to-Neumann map | Is the interior metric determined up to a boundary-fixing diffeomorphism? | [Calderón problem](research/calderon-problem/README.md) |
| Finitely many Dirichlet-to-Neumann pairings | For a fixed $m$-dimensional real subspace $E\subset C_c^\infty(\Omega)$, can $m$ fixed pairings recover conductivities in $1+E$ near $1$? | [Calderón Note 11, Theorem 2.1](research/calderon-problem/11-noncta-research-routes.tex) gives local Lipschitz recovery for an open dense set of smooth background metrics on a smooth bounded connected domain $\Omega\subset\mathbb R^n$, $n\ge3$. |
| Interior Dirichlet eigenvalues | Can smooth connected planar domains be isospectral without being congruent? | [Dirichlet spectral rigidity](research/dirichlet-spectral-rigidity/README.md) |
| A finite set of eigenvalues of a flat torus | Can one dispense with ranks and multiplicities? | [Spectral overlap and determination](research/flat-tori/2026-12-19-flat-torus-overlap.tex) gives a finite test at fixed volume under rational independence of the dual Gram entries. |
| Nodal sets of a wave on a flat torus | How often do prescribed components persist? | [Long intervals of prescribed topology](research/flat-tori/2026-12-19-flat-torus-waves.tex) takes the long-time limit first. The balls can vary with time and there is no effective waiting-time estimate. |
| Nonlinear electromagnetic waves | Which Taylor coefficients do interacting waves determine? | [Higher-order responses](research/nonlinear-waves/2026-12-21-nonlinear-electromagnetic-waves.tex) assumes agreement of the linear terms in the indicated causal region. Smooth nonlinearities can have the same Taylor series. |
| Distances between boundary points | If distances through an orientable filling dominate distances on the unit circle, must its area be at least $2\pi$? | [Filling area conjecture](research/filling-area-conjecture/README.md) · [Signed coarea](research/filling-area-conjecture/25-signed-coarea-filling-area.tex) · [Fourier bound](research/filling-area-conjecture/03-fourier-and-hilbert-calibrations.tex) after [normalization](research/filling-area-conjecture/01-normalization-variation-and-surgery.tex) |
| Steklov eigenvalues | Which geometric quantities and domains can one hear? | [Steklov spectrum and DtN operators](research/steklov-spectrum-and-dtn-operators/README.md) |
| Commutation with the boundary Laplacian | Which symmetry or classification conclusions follow? | [Commutation and symmetry](research/steklov-spectrum-and-dtn-operators/commutation-and-symmetry/README.md) · [Surface classification](research/steklov-spectrum-and-dtn-operators/commutation-and-symmetry/04-surface-classification.tex) |

### Questions connecting the projects

- **The ball.** Compare [Steklov rigidity for Euclidean domains](research/steklov-spectrum-and-dtn-operators/rigidity/ball-rigidity.tex) with [equality of the full map for Riemannian fillings](research/calderon-problem/06-ball-rigidity-program.tex). Both the measurements and the comparison class change.
- **Extra spectral data.** The [boundary triple-product note](research/steklov-spectrum-and-dtn-operators/boundary-data/enhanced-data-and-dirichlet-comparison.tex) studies reconstruction of the static boundary operator. [Dirichlet Note 07](research/dirichlet-spectral-rigidity/07-enhanced-data-and-missing-information.tex) compares eigenvalues with additional boundary traces and interior multiplication data. [Note 12](research/dirichlet-spectral-rigidity/12-dirichlet-multiplication-slices.tex) reduces the latter to finitely many complete matrix slices for a smooth source.
- **Deformations.** [Calderón Note 13](research/calderon-problem/13-dtn-preserving-spectral-invariants.tex) asks whether a smooth path with fixed boundary map comes from a smooth family of boundary-fixing diffeomorphisms. [Note 14](research/calderon-problem/14-one-patch-and-pathwise-rigidity.tex) deduces this and stationarity of the determinant from the cited scalar patch theorem on a fixed manifold.
- **Knots.** The [branched-cover guide](../Knots/research/half-flux/README.md) treats the related question of recognizing a knot from a single spectrum.

## Adding a note

Choose the subproject by the data being measured. Link the note in that subproject’s README and follow its guide to the numbered sequence, if any. Add a row here for a new subproject, or a cross-reference above if an argument connects two measurements.

## Building

See the [TeX instructions](../BUILD.md) and the subproject README. The Dirichlet and Steklov guides specify which sources use BibTeX. Filling Area has separate [computations](research/filling-area-conjecture/computations/README.md).
