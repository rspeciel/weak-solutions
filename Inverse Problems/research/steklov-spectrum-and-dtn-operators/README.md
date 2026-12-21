# Steklov Spectrum and DtN Operators

[Open Notebook](../../../README.md) · [Inverse Problems](../../README.md)

## Start here

Start with the [survey](survey.tex) for the ordinary Steklov spectrum. For questions about the full operator, see [commutation and symmetry](commutation-and-symmetry/README.md) and the [guide to Notes 01–21](commutation-and-symmetry/00-project-guide.tex). [Note 21](commutation-and-symmetry/21-entire-steklov-modes-and-commutation.tex) uses one entire Steklov extension to exclude the logarithmic ovals.

The [6 October 2026 assessment](2026-10-06-spectral-finiteness.md) compares analytic inversion
and finite-dimensional counting with the unresolved relative-tail and
finite-branch requirements for full spectral fibers.

## Reading map

### Ordinary Steklov spectrum

| Source or folder | Role |
|---|---|
| [Planar weight methods](boundary-data/planar-weight-tools.tex) | Simply connected conformal reduction, operator domains, gauge, and geometric weights. |
| [Planar Area](boundary-data/) | Area formulas and second- and third-order disk calculations; start with [planar area](boundary-data/planar-area.tex), then [the cubic zeta obstruction](boundary-data/area-cubic-zeta-obstruction.tex). |
| [Enclosed Volume](boundary-data/volume-audibility.tex) | Enclosed volume versus audible boundary measure and one-sided bounds. |
| [Ball rigidity](rigidity/ball-rigidity.tex) | The earlier heat-invariant argument with its own dimension and boundary hypotheses. |
| [Triply Connected Domains](rigidity/conformal-type.tex) | Conformal moduli, boundary weights, and the remaining higher-connectivity obstacles. |
| [Global finiteness](spectral-fibers/) | Start with [the open questions](spectral-fibers/research-frontier.tex); detailed notes cover finite Fourier models, linearization, spectral fibers, tails, and moment equations. |
| [Planar rigidity](rigidity/planar-rigidity-attempt.tex) | Corrected planar-rigidity status, cluster calculations, and exact separation of two specified triangle collisions. |
| [Certificates](rigidity/certificates/) | Scripts for the [affine-cluster calculation](rigidity/certificates/affine_cluster_certificate.py) and [triangle interval bounds](rigidity/certificates/triangle_interval_certificate.py). |
| [Polygonal Domains](rigidity/polygonal-domains.tex) | Polygonal characteristic data and finite triangle fibers. |
| [Three-Dimensional Rigidity](rigidity/three-dimensional-steklov-rigidity-attempt.tex) | Boundary-isometric rigidity under Anosov and simple-length hypotheses; the unrestricted route retains a marking gap. |

<details>
<summary>All twelve notes on global finiteness</summary>

- Scope — [research frontier](spectral-fibers/research-frontier.tex), [global finiteness](spectral-fibers/global-finiteness.tex)
- Linearization — [linearized map](spectral-fibers/linearized-map.tex), [local rigidity](spectral-fibers/local-rigidity-attempts.tex), [second-order cokernel](spectral-fibers/second-order-cokernel-attempts.tex)
- Finite models — [finite Fourier models](spectral-fibers/finite-fourier-models.tex), [invariant algebra](spectral-fibers/invariant-algebra-attempts.tex), [finite spectral bifurcation](spectral-fibers/finite-spectral-bifurcation-attempts.tex)
- Infinite tails — [tail coercivity](spectral-fibers/tail-coercivity-attempts.tex), [secant tails](spectral-fibers/secant-tail-attempts.tex)
- Other approaches — [heat density moments](spectral-fibers/heat-density-moment-attempts.tex), [global mechanisms](spectral-fibers/global-mechanisms-attempts.tex)

</details>

### Status distinctions

The September survey and the planar-rigidity note record the refutation of
universal smooth planar rigidity, including pairwise injectivity in a whole
neighborhood of the disk. This does not refute spectral determination of the
disk itself, establish nonaudibility of area, or produce an infinite family
with one fixed spectrum. The references and exact external claims are in
those sources and [steklov-references.bib](steklov-references.bib).

[Theorem A and Corollary 1.2 of *Geometric rigidity from the Dirichlet-to-Neumann operator*](https://arxiv.org/html/2608.05577v2) allow disconnected boundary. For $n\geq3$, a bounded Euclidean domain with smooth boundary is a radius-$r$ ball if the ordered Steklov eigenvalues differ from those of that ball by $o(k^{-1/(n-1)})$. Exact isospectrality suffices for every $n\geq2$. The [short heat-invariant proof](rigidity/ball-rigidity.tex) assumes $n\geq4$ and connected boundary.

Area, enclosed volume, triply connected conformal type, and global finiteness
remain unresolved in the local corpus. Compactness, a finite-family theorem,
and finite spectral agreement do not settle those questions. The
three-dimensional note's positive theorem assumes an isometry of the
connected boundary metrics, Anosov geodesic flow, and simple length spectrum;
it does not recover the boundary marking for arbitrary domains.

The [enhanced-data comparison](boundary-data/enhanced-data-and-dirichlet-comparison.tex) adds boundary triple-product tensors to the eigenvalues. Its reconstruction of the static boundary operator leads to the [Calderón problem](../calderon-problem/README.md) in higher dimensions. The additional tensors matter for that implication.

## Adding a note

Link the note under its question above. For a new spectral fiber argument, update the [research frontier](spectral-fibers/research-frontier.tex). For commutation and symmetry, use the [numbered series](commutation-and-symmetry/README.md). Update the [survey](survey.tex) if a conclusion changes.

## Building

Compile each file from its own directory using the [TeX instructions](../../../BUILD.md). The survey, boundary data, rigidity and spectral fiber notes share [steklov-references.bib](steklov-references.bib) when they use BibTeX. The subfolder sources refer to the database as `../steklov-references`. Preserve that relative layout when building in temporary storage.

The commutation notes have [separate build instructions and references](commutation-and-symmetry/README.md#building). The [certificate scripts](rigidity/certificates/) address only the finite calculations specified in the planar rigidity note.
