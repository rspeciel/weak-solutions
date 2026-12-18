# Inverse Problems

[Open Notebook](../README.md) · [Research](research/) · [Naming and updates](../README.md#notebook-conventions)

## Start here

The main distinction is what one can measure. The full Dirichlet-to-Neumann map sends each boundary voltage to its boundary flux. Its Steklov spectrum records eigenvalues with multiplicities. Interior Dirichlet eigenvalues give another data set. The filling area problem asks how small the interior can be under a lower bound on boundary distances.

## Reading map

| Given data | Question | Reading guide |
|---|---|---|
| Full Dirichlet-to-Neumann map | Is the interior metric determined up to a boundary-fixing diffeomorphism? | [Calderón problem](research/calderon-problem/README.md) |
| Interior Dirichlet eigenvalues | Can smooth connected planar domains be isospectral without being congruent? | [Dirichlet spectral rigidity](research/dirichlet-spectral-rigidity/README.md) |
| Distances between boundary points | Must every filling that preserves the distances of the circle have at least the area of a hemisphere? | [Filling area conjecture](research/filling-area-conjecture/README.md) |
| Steklov eigenvalues | Which geometric quantities and domains can one hear? | [Steklov spectrum and DtN operators](research/steklov-spectrum-and-dtn-operators/README.md) |
| Commutation with the boundary Laplacian | Which symmetry or classification conclusions follow? | [Commutation and symmetry](research/steklov-spectrum-and-dtn-operators/commutation-and-symmetry/README.md) |

### Questions connecting the projects

- **The ball.** Compare [Steklov rigidity for Euclidean domains](research/steklov-spectrum-and-dtn-operators/rigidity/ball-rigidity.tex) with [equality of the full map for Riemannian fillings](research/calderon-problem/06-ball-rigidity-program.tex). Both the measurements and the comparison class change.
- **Extra spectral data.** The [boundary triple-product note](research/steklov-spectrum-and-dtn-operators/boundary-data/enhanced-data-and-dirichlet-comparison.tex) studies reconstruction of the static boundary operator. [Dirichlet Note 07](research/dirichlet-spectral-rigidity/07-enhanced-data-and-missing-information.tex) compares eigenvalues with additional boundary traces and interior multiplication data.
- **Deformations.** [Calderón Note 13](research/calderon-problem/13-dtn-preserving-spectral-invariants.tex) asks whether a smooth path with fixed boundary map comes from a smooth family of boundary-fixing diffeomorphisms. It also asks the weaker question of stationarity of the interior Dirichlet determinant.
- **Knots.** The [branched-cover guide](../Knots/research/half-flux/README.md) treats the related question of recognizing a knot from a single spectrum.

## Adding a note

Choose the subproject by the data being measured. Link the note in that subproject’s README and follow its guide to the numbered sequence, if any. Add a row here for a new subproject, or a cross-reference above if an argument connects two measurements.

## Building

See the [TeX instructions](../BUILD.md) and the subproject README. The Dirichlet and Steklov guides specify which sources use BibTeX. Filling Area has separate [computations](research/filling-area-conjecture/computations/README.md).
