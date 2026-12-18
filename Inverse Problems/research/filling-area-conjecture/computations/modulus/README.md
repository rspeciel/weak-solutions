# Finite Modulus Discovery Model

[Finite models and tests](../README.md) · [Benchmarks and corrections](../../09-computational-models-audit.tex)

This solver checks a finite graph with lumped area. The caller supplies the
complex, its boundary interpretation and the sampled antipodal pairs.
The solver does not verify topology, distances through triangle interiors
or the existence of a boundary-preserving smoothing.

## Finite problem

Each vertex has a nonnegative conformal density $\rho_v$. For a baseline edge
$uv$ of length $\ell_{uv}$, the finite conformal length is

$$
\ell_{uv}(\rho_u+\rho_v)/2.
$$

Triangle areas are computed from the baseline edge lengths by Heron's formula
and distributed equally to their vertices. The objective is

$$
\sum_v w_v\rho_v^2.
$$

The solver fixes each density specified by `trace_density` and eliminates
that variable from the quadratic program. In `exact` mode every commodity
endpoint needs a trace value. In `relaxed` mode endpoints can be free,
which changes the finite problem. Neither mode prescribes a continuous
boundary trace.

For each sampled pair (a *commodity*), the shortest path must have length
at least its target $L$. The solver alternates between a diagonal quadratic
program on the paths collected so far and shortest-path searches using
Dijkstra's algorithm. It adds paths for which the relative shortfall
$\max(0,L-d)/L$ exceeds `--separation-tol` (default $10^{-9}$), where $d$
is the computed distance. Each pair uses its own target.

The quadratic program uses dual coordinate ascent. The relative tolerance
`--dual-tol` (default $10^{-11}$) applies to primal feasibility, projected
gradient, stationarity, complementarity and the primal-dual residual.
The objective comparison excludes the constant area of the fixed trace.
[Note 09](../../09-computational-models-audit.tex) gives the formulas.

## Usage

Run these commands from the `filling-area-conjecture/` folder using Python 3.
They use the standard library and leave the results in the terminal.

```sh
python3 -B computations/modulus/modulus_cli.py self-test
python3 -B computations/modulus/modulus_cli.py solve \
  computations/modulus/example_square_fan.json
python3 -B -m unittest discover -s computations/modulus/tests -v
```

The square-fan benchmark has four fixed boundary densities and one free center
density. Its two sampled path constraints force the center density to be at
least $1$. Minimization selects $1$ and gives lumped area $\sqrt{3}$.

## Input schema

[`schema.json`](schema.json) is a machine-readable JSON Schema, and
[`example_square_fan.json`](example_square_fan.json) is a complete analytic
benchmark.

The parser rejects unknown properties, a missing `name`, an explicit
`null` density and Boolean schema versions. It also checks the geometric
conditions below.

| Field | Meaning |
|---|---|
| `schema_version` | The number `1` |
| `name` | Nonempty model label |
| `trace_mode` | `exact` (default) or `relaxed` |
| `density_floor` | Nonnegative lower bound for each free density |
| `vertices` | Unique `id` and optional `trace_density` |
| `edges` | Unique `id`, endpoints `u` and `v`, positive baseline `length` |
| `triangles` | Triples of vertex IDs with all three edges present |
| `commodities` | Unique `id`, `source`, `target` and positive `minimum_length` |

All triangle inequalities must be strict. The parser excludes parallel edges.
Choose units in which the triangle area weights and nonzero objectives fit
in the normal floating-point range. At extremely small scales, rounding
the weights alone can corrupt the normalized area before iteration begins.

## Reading the output

`converged` and `valid_constrained_optimum` mean that the master tests and
a fresh shortest-path check for **every** commodity passed within the stated
tolerances. Inspect `slack` and `relative_shortfall` for each path, along with
`solver.max_relative_path_shortfall`. A small negative slack within tolerance
remains visible. The results are floating-point estimates.

- `round_limit` and `master_not_converged` identify a limit on path generation
  or coordinate sweeps.
- `path_tolerance_not_met` means a collected or final path still fails the
  requested relative tolerance. A tighter master tolerance may help.
- `duality_gap` is withheld when any computed master or final path constraint
  is violated, or when the signed residual is negative. The signed residual
  and normalized master diagnostics remain available.
- `unit_path_modulus_surrogate` is the lumped area divided by $L^2$. It is
  reported only on convergence with a common target $L$.
- `dual_path_measure` and `edge_flow` give the path multipliers and their
  aggregation over edges. The output also includes the trace equations and
  the total dual occupation at free vertices.
