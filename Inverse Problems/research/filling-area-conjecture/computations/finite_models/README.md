# Finite visual and wall-system tests

These standard-library-only tools support the proof program in the TeX notes.
They are falsification and certificate-discovery aids, not proof engines.
See [the computation guide](../README.md) for the tests and
[Note 09](../../09-computational-models-audit.tex) for the detailed benchmarks.

## Visual inversion diagnostic

Run the commands below from the `filling-area-conjecture/` root. The `-B`
option prevents Python from leaving bytecode caches in the source tree.

`visual_inversion.py` samples four circle maps:

- the monotone fan $q(\alpha)=e^{i\alpha}$;
- the three-interval exchange recorded under “Exact negative tests for
  calibration searches” in the exploratory TeX notes;
- the degree-three map $q(\alpha)=e^{3i\alpha}$;
- the noninjective nine-block map $q(\alpha)=h(3\alpha)$, which shows why
  visual injectivity is needed in the local-inversion lemma.

It computes

$$
W_{r,N}=\sum_n n r^{2|n|}|\widehat q_N(n)|^2,
$$

reconstructs the Poisson-smoothed curve for a second, polygonal-area
normalization check, and exhaustively searches a bounded sample for inverted
triples. The polygonal calculation uses the same discrete Fourier data, so it
is not independent continuum evidence. The reported smallest gap is
grid-dependent, limited by the explicitly reported search subsampling, and
has no rigorous error bound. When the sample and search counts are not
divisible, `searched_grid_spacing_radians` is the average spacing rather than
the exact value of every subsample gap.

```sh
python3 -B computations/finite_models/visual_inversion.py all \
  --samples 2048 --radii 0.9,0.99,0.999
```

## Exact wall arithmetic

For an already enumerated even cellular wall-system record, the harness checks

$$
D=\binom n2-\#\{\text{wall crossings}\},\qquad k(k-1)<D.
$$

Each JSONL record contains `id`, `n`, `k`, and exactly one of:
`crossing_count`, `crossing_pairs`, or a lexicographic-pair `crossing_mask`.
The harness assumes that an unordered pair of the $n$ walls contributes at
most one counted crossing. It therefore models only a simple arrangement with
exactly $n$ boundary-to-boundary walls; closed walls, wall self-crossings,
and repeated crossings of one wall pair are outside the schema.

```sh
python3 -B computations/finite_models/wall_criterion.py \
  computations/finite_models/example_walls.jsonl --indent 2
```

The input is JSONL; the output is always one JSON array. `--indent` changes
only whitespace.

This arithmetic check does **not** verify even cellularity, orientability,
genus, the number of boundary components, boundary-distance domination,
geometric area, or smoothability.

The supplied wall records are synthetic examples.

## Tests

```sh
python3 -B -m unittest discover \
  -s computations/finite_models/tests -v
```
