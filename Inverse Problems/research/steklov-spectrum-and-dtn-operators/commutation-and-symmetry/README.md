# Commutation and Symmetry

[Open Notebook](../../../../README.md) · [Inverse Problems](../../../README.md) · [Steklov Spectrum and DtN Operators](../README.md)

## Start here

The [guide](00-project-guide.tex) asks when the boundary Laplacian is a function of the Dirichlet-to-Neumann map and when the two commute. On surfaces, [Note 02](02-surface-topology.tex) gives a short winding argument. [Note 03](03-surface-antibicanonical.tex) uses holomorphic differentials and reflection. [Note 04](04-surface-classification.tex) identifies the possible metrics.

## Reading map

| Topic | Notes |
|---|---|
| General results and boundary isospectrality | [01](01-general-results.tex) |
| Surface topology, classification and Fourier interpretation | [02](02-surface-topology.tex), [03](03-surface-antibicanonical.tex), [04](04-surface-classification.tex), [05](05-surface-fourier-interpretation.tex) |
| Geometric obstructions, separable examples, covers and space forms | [06](06-killing-tensor-obstruction.tex), [07](07-curvature-and-geodesic-consequences.tex), [08](08-separable-caps.tex), [09](09-space-form-classification.tex), [10](10-cover-ascent.tex), [11](11-clifford-annulus-obstruction.tex) |
| Commutator stability and the microlocal norm estimate | [12](12-euclidean-commutator-stability.tex), [13](13-gohberg-lemma.tex) |
| Potential calculus, exact radiality and linearization | [14](14-potential-functional-calculus-and-stability.tex), [15](15-exact-radiality-on-ball.tex), [16](16-infinitesimal-radiality.tex) |
| Symmetry inheritance, connected symmetries and finite channels | [17](17-symmetry-inheritance-reductions.tex), [18](18-connected-symmetry-characters.tex), [19](19-finite-symmetry-channels.tex) |
| Open directions | [20](20-research-directions.tex) |
| Entire Steklov extensions | [21 · A single mode](21-entire-steklov-modes-and-commutation.tex) characterizes the disk among simply connected bounded analytic planar domains with commuting operators. |

The [6 October 2026 assessment](2026-10-06-kernel-positivity.md) records a planar
reciprocal-kernel positivity mechanism, its sign and subcriticality
hypotheses, and the remaining symmetry-channel obstruction.

### Radiality on the ball

[Note 15](15-exact-radiality-on-ball.tex) assumes $n\geq 3$, a real $q\in C_c^\infty(B^n)$ and zero outside the Dirichlet spectrum of $\Delta+q$. It proves that commutation with the spherical Laplacian is equivalent to radiality of $q$. Its conformal corollary assumes that the conformal factor vanishes near the boundary.

[Theorem 4.1 and Theorem C of arXiv:2608.05577v2](https://arxiv.org/html/2608.05577v2) allow smooth real potentials and conformal factors on the closed ball. The nonresonance condition for the potential still applies. The wider symmetry questions in Notes 17–19 retain conditional steps involving Property C and finite symmetry channels.

The stability work acknowledged support from an NSERC-PGSD grant.

## Adding a note

Add the number and link to this reading map and the [project guide](00-project-guide.tex). Revisit [Note 20](20-research-directions.tex) if the new result changes an open direction.

## Building

Compile from this directory. The numbered notes use [the shared bibliography](bib.bib) where needed. The example below builds Note 15.

```sh
tex_name=15-exact-radiality-on-ball
tex_source_dir="$PWD"
tex_build_dir=$(mktemp -d "${TMPDIR:-/tmp}/dtn-tex.XXXXXX")
pdflatex -interaction=nonstopmode -halt-on-error \
  -file-line-error -output-directory="$tex_build_dir" "$tex_name.tex"
```

If the chosen source uses the shared bibliography, run BibTeX in the output
directory while retaining access to the source database:

```sh
(
  cd "$tex_build_dir" || exit
  BIBINPUTS="$tex_source_dir:" bibtex "$tex_name"
)
```

Then run two final TeX passes:

```sh
pdflatex -interaction=nonstopmode -halt-on-error \
  -file-line-error -output-directory="$tex_build_dir" "$tex_name.tex"
pdflatex -interaction=nonstopmode -halt-on-error \
  -file-line-error -output-directory="$tex_build_dir" "$tex_name.tex"
```

Inspect the final log, save the PDF if needed, and remove `$tex_build_dir`.
Documents without a bibliography database do not need the BibTeX step.
No generated output is required to live in the source folder.
