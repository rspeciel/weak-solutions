# Quantum Unique Ergodicity

[Open Notebook](../README.md) · [Results index](../README.md#results-index) · [Research](research/) · [Naming and updates](../README.md#notebook-conventions)

## Start here

The question is intrinsic QUE on a fixed closed hyperbolic surface. Every normalized sequence of exact eigenfunctions with frequencies tending to infinity, including arbitrary choices in multiple eigenspaces, should have Liouville measure as its only quantum limit. **QUE remains unproved.**

1. Start with [Guide 09](guides/09-research-program-and-dependency-map.tex). It states the common scalar target, then groups the routes by their missing estimate.
2. Read the [uniform-projection proof](research/scalar-methods/uniform-projection-rigidity.tex) and the opening sections of [Note 06](research/scalar-methods/06-scalar-to-phase-and-certificates.tex). These give the classical reduction, equivalent scalar quantum criteria, and finite certificates.
3. Choose a route below. [Guide 00](guides/00-scope-and-reading-guide.tex) gives the definitions, normalization conventions, and an annotated inventory of every numbered note.

## Reading map

| Route | Main notes |
|---|---|
| Scalar criteria, tensor constraints, and moments | [01](research/scalar-methods/01-scalar-tensor-and-stress.tex), [06](research/scalar-methods/06-scalar-to-phase-and-certificates.tex), [07](research/scalar-methods/07-fourth-moments.tex), [08](research/scalar-methods/08-cubic-estimates-and-bootstrap.tex) |
| Classical marginal regularity and sharpness | [16](research/scalar-methods/16-half-derivative-rigidity.tex), [17](research/models-and-obstructions/17-subcritical-sobolev-marginals.tex), [18](research/scalar-methods/18-classical-regularity-and-pressure.tex) |
| Frequency gaps, multiplication graphs, and spectral amplification | [02](research/spectral-methods/02-spectral-spreading-and-loops.tex), [11](research/spectral-methods/11-spectral-multiplication-graph.tex), [19](research/spectral-methods/19-exact-spectral-amplification.tex) |
| Representation theory, magnetic comparison, and positive-lift overlap | [03](research/representation-and-horocycles/03-representation-and-regularity.tex), [04](research/representation-and-horocycles/04-magnetic-ascension.tex), [10](research/representation-and-horocycles/10-horocycle-affinity.tex) |
| Entropy and analytic observability | [12](research/entropy-and-observability/12-entropy-distribution.tex) and its [conditional refinement](research/entropy-and-observability/2026-12-21-entropy-distribution.tex), [13](research/entropy-and-observability/13-analytic-observability.tex) |
| Boundary reconstruction, information, and positive operators | [20](research/representation-and-horocycles/20-forward-quantization-and-magnetic-reconstruction.tex), [21](research/entropy-and-observability/21-boundary-uncertainty-and-information.tex), [22](research/representation-and-horocycles/22-positive-boundary-operators.tex) |
| Countermodels and exact-state construction obstructions | [05](research/models-and-obstructions/05-dynamical-obstructions.tex), [14](research/models-and-obstructions/14-exact-ward-models.tex), [23](research/models-and-obstructions/23-invariant-lifts-in-dimension-three.tex) |
| Geometry encoded by eigenfunction triple products | [15](research/spectral-methods/15-triple-product-geometry.tex) |

The [quantum estimates](guides/que-from-uniform-projection-handoff.tex) specify the order of limits and the estimates needed for arbitrary exact eigenfunctions. The [counterexample search](guides/que-counterexample-search-brief.tex) asks what would turn a localized quasimode into an exceptional exact eigenfunction. Both questions remain open.

For the geometry of product expansions, see [Eigenalgebras](../Eigenalgebras/README.md). Note 15 distinguishes the draft used for the original calculations from the [public preprint](https://arxiv.org/abs/2611.03619v1).

### Geodesic restrictions

Two notes prove the same restriction theorem by different methods. If a finite sum of eigenfunctions with distinct eigenvalues vanishes on a geodesic segment, each summand vanishes there. This question is separate from the high-energy limit in QUE.

- The [horocycle proof](research/spectral-methods/geodesic-restrictions-horocycles.tex) propagates a trace relation and separates the eigenvalues.
- The [semicircle proof](research/spectral-methods/geodesic-restrictions-semicircles.tex) uses a reflection principle for lifts of smooth functions.

### Marginal rigidity

| Argument | What it supplies |
|---|---|
| [Uniform projection](research/scalar-methods/uniform-projection-rigidity.tex) | On a closed connected oriented surface with Liouville-ergodic geodesic flow, Liouville probability is the unique invariant lift of normalized area. The proof uses a finite reciprocal identity. Note 06 uses the Cayley transform. |
| [Almost half a derivative](research/scalar-methods/almost-half-derivative-marginal-rigidity.tex) | An entropy bound on almost every ergodic component, rigidity for a single marginal in every $H^s$ with $s<1/2$, and counterexamples for each fixed such $s$. The one-sided estimate applies to finite complex measures. |
| [Regular projections](research/scalar-methods/measures-downstairs.tex) | A shorter argument using holomorphic cutoffs for positive boundary measures. |

On the flat torus, invariant lifts of area need not be unique. In [dimension three](research/models-and-obstructions/23-invariant-lifts-in-dimension-three.tex), even a Bernoulli geodesic flow can admit a singular invariant lift of volume. The example has flat regions and leaves open whether this lift is a quantum limit.

Note 16 gives a separate endpoint argument using variance. Note 17 develops the local projection and Gibbs estimates. Note 18 uses the entropy argument in the second article and develops finite boundary tests, pressure and sharp Gibbs thresholds.

### Quantum limits and billiards

- [Positive curvature on the sphere](research/scalar-methods/2026-12-21-bernoulli-positive-curvature.tex) separates the proposed Bernoulli construction from a genus-zero argument. For real eigenfunctions, position equidistribution implies phase-space equidistribution on any smooth two-sphere.
- [Entropy distribution](research/entropy-and-observability/2026-12-21-entropy-distribution.tex) revisits [Note 12](research/entropy-and-observability/12-entropy-distribution.tex) with the revised Cohen–Dyatlov exponent. On a closed connected oriented surface of curvature $-1$, the stated long-time estimates imply that at least $1/20$ of the ergodic decomposition of a quantum limit has time-one entropy strictly above $1/2$. For an ergodic limit the conditional lower bound rises from $14/27$ to $8/15$.
- [Effective modular QUE](research/representation-and-horocycles/2026-12-21-modular-effective-que.tex) distinguishes compactly supported scalar tests for level-one Hecke–Maass forms from uniformity on the full representation. The latter retains analytic hypotheses.
- [Periodic billiards and Weyl remainders](research/billiards/2026-12-21-ivrii-and-weyl.tex) isolates the proposed nonflatness of regular return germs. The implication for a fixed smooth Euclidean table gives no uniform onset for degenerating domains.
- [Weak mixing and reflection groups](research/billiards/2026-12-21-billiard-mixing.tex) distinguishes the algebraic obstruction from the estimates near singular trajectories in the proposed polygon and polytope results.

## Adding a note

Link the note under its method above and in the inventory in [Guide 00](guides/00-scope-and-reading-guide.tex). Update [Guide 09](guides/09-research-program-and-dependency-map.tex) if a dependency or open estimate changes. Keep shared preambles and the bibliography in [support/](support/).

## Building

See the [TeX instructions](../BUILD.md). The example below covers notes that share a bibliography.

<details>
<summary>Compilation and shared TeX files</summary>

The two guides and Notes 01–08, 12–14, and 18–22 select their references from the same [BibTeX bibliography](support/references.bib). The guides and Notes 01–08 use the [research preamble](support/research_preamble.tex). Notes 12–14 use the [QUE preamble](support/que_preamble.tex), and Notes 18–22 use the [continuation preamble](support/continuation_preamble.tex). These preambles preserve each group's notation and theorem conventions. The other numbered notes, the articles, and the two problem briefs keep their references and setup in their own source files.

Run TeX from the source's own folder and keep output in temporary storage. Standard packages include enumitem, cleveref, needspace, and the rsfs fonts, alongside AMS, geometry, and hyperref packages.

This example builds Note 12, including its shared bibliography. Start from the [QUE folder](./).

```sh
que_build_dir=$(mktemp -d "${TMPDIR:-/tmp}/que-tex.XXXXXX")
que_support_dir="$PWD/support"
(
  cd research/entropy-and-observability
  pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$que_build_dir" 12-entropy-distribution.tex
)
(
  cd "$que_build_dir"
  BIBINPUTS="$que_support_dir:" bibtex 12-entropy-distribution
)
(
  cd research/entropy-and-observability
  pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$que_build_dir" 12-entropy-distribution.tex
  pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$que_build_dir" 12-entropy-distribution.tex
)
```

For any other guide or note that uses the shared bibliography, substitute its own folder and filename throughout. For a source with an embedded bibliography, omit the BibTeX step. Run pdfLaTeX until references stabilize (typically three passes).

Check the final log for errors and unresolved references; rerun pdfLaTeX if requested. The PDF is in the temporary output folder. After using it, remove that folder:

```sh
rm -r "$que_build_dir"
```

</details>
