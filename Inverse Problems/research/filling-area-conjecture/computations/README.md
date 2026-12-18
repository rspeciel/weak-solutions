# Finite models and tests

[Filling Area Conjecture](../README.md) · [Benchmarks and failure examples](../09-computational-models-audit.tex)

The [visual and wall tests](finite_models/README.md) check Fourier normalization, search for order inversions on finite grids and evaluate an integer inequality on synthetic wall summaries. They do not test geometric realizability.

The [modulus model](modulus/README.md) minimizes a lumped area under sampled graph-distance constraints. The tests rescale the square fan, check a quadratic problem with known optimum and verify that a path deficit beyond tolerance prevents a success report. [Note 09](../09-computational-models-audit.tex) derives both benchmarks and explains the original failures.

## Verification

Run the suites separately from the `filling-area-conjecture/` folder.

```sh
python3 -B -m unittest discover -s computations/finite_models/tests -v
python3 -B -m unittest discover -s computations/modulus/tests -v
```

These are 11 finite-model tests and 20 modulus tests. To check the analytic square-fan example separately, run

```sh
python3 -B computations/modulus/modulus_cli.py self-test
```

At unit scale the expected center density is $1$ and the lumped area is
$\sqrt{3}$, up to floating-point error.
