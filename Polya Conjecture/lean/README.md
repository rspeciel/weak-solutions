# Lean library

This library holds the formal statement of planar Dirichlet Pólya and 129 supporting theorems. The conjecture is defined as a proposition. No theorem proves it and no axiom asserts it. For current assignments see [active questions](../research/frontier/active-questions.tex).

- `Polya/Statement.lean` defines `Polya.PlanarDirichletPolya`: λ_k(Ω) ≥ 4πk/|Ω| for every nonempty bounded open Ω ⊂ ℝ² and k ≥ 1. Eigenvalues are defined by min–max over real smooth functions compactly supported in Ω. The file also defines the equivalent `Polya.PlanarDirichletPolyaVariational`, stated with finite-dimensional test spaces only. Its comments explain the conventions.
- The statement uses every finite differentiability order on purpose: in this mathlib, `ContDiff ℝ ⊤` means analytic, which would trivialize the compactly supported test class.
- The [September 11 audit](../research/early-investigations/2026-09-11-formal-closure.tex) covers the two definitions and 129 theorems, including trial-space existence and equivalence of the statements. The identification with the Friedrichs operator spectrum is an informal argument in the source comments, outside the scope of Lean's checks.

| File | Contents |
|---|---|
| [Statement](Polya/Statement.lean) | Definitions, the two conjecture statements, annotations |
| [Foundations](Polya/Foundations.lean) | Integrability, positivity, variational comparisons |
| [Localization](Polya/Localization.lean) | Common-support localization and full-family reduction |
| [ScalarWitness](Polya/ScalarWitness.lean) | Obstruction for the scalar relaxation only |
| [Mechanisms](Polya/Mechanisms.lean) | Finite transport budget, density energy, Schur positivity, canonical occupation |
| [Elimination](Polya/Elimination.lean) | Matrix Schur density identity, finite weighted averaged variational principle |
| [CrossingDensity](Polya/CrossingDensity.lean) | Skew-matrix cancellation, zero-safe radial energy estimates |
| [IntegratedAVP](Polya/IntegratedAVP.lean) | Integral AVP, regularized density derivatives, Schwartz Fourier frame estimates |
| [TrialSpace](Polya/TrialSpace.lean) | Trial spaces, finite Rayleigh bounds, attained maxima, equivalence of the statements |
| [Polya](Polya.lean) | Imports all nine modules |

## Checking the core library

The toolchain is Lean 4.29.1 (`lean-toolchain`), with mathlib pinned to `5e932f97dd25535344f80f9dd8da3aab83df0fe6`, release v4.29.1 (`lakefile.toml`, `lake-manifest.json`).

Make a temporary copy of the `lean/` folder outside the project, excluding any existing `.lake/` directory. Run the three commands below in that copy. The first downloads dependencies into `.lake/` (about 650 MB in the recorded build). The second builds the library and the third checks the statement file separately.

```sh
lake exe cache get
lake build
lake env lean Polya/Statement.lean
```

Check for successful completion with no errors or `sorry` warnings. Discard the temporary copy after recording the results.

## Separate checks and formalizations

- The [September 11 investigations](../research/README.md#early-investigations) keep their additional Lean modules and axiom audits in the matching data directories. The [reproduction guide](../research/overview/reproduction-guide.tex) gives the commands and scope of each check.
- The [September 12 multishift formalization](../research/all-domains/2026-09-12-multishift-verification.tex) has [eight separate modules](../research/all-domains/2026-09-12-multishift-verification/lean/) with 116 supporting theorems. Its formal argument stops before the full eigenvalue bound.

Keep the counts of 129 and 116 separate. Neither development proves the [improved all-domain coefficient](../research/all-domains/2026-12-15-multiple-translations.tex).
