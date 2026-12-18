# Eccentric annuli (one round hole)

[All topics](../README.md) · [Active questions](../frontier/active-questions.tex) · [Research map](../overview/research-map.tex) · [Reproduction guide](../overview/reproduction-guide.tex)

For one strictly contained round hole, start with the October 18 proof and October 19 verification below. The verification includes the correction to the low phase lift. The earlier partial rank and radius ranges are subsumed by the all-rank theorem (H15). A computer-free proof remains open.

## All ranks and subsequent comparisons

- [Annular phase counting and boundary ODEs](2026-11-24-annular-phase-counting.tex) — A finite-rank path with the exact area lift and inclusive count domination on concentric annuli, with obstructions to extending the phase construction.
- [2026-10-21-li-shell-action.tex](2026-10-21-li-shell-action.tex) — Li shell action estimates and their relevance to planar Pólya ([data folder](2026-10-21-li-shell-action/))
- [2026-10-19-eccentric-verification.tex](2026-10-19-eccentric-verification.tex) — Complete verification of the eccentric-annulus theorem ([data folder](2026-10-19-eccentric-verification/))
- [2026-10-19-annuli-conceptual.tex](2026-10-19-annuli-conceptual.tex) — Annuli: conceptual Jacobi proof and exact eccentric reductions ([data folder](2026-10-19-annuli-conceptual/))
- [2026-10-18-eccentric-proof-simplification.tex](2026-10-18-eccentric-proof-simplification.tex) — Simplified all-rank proof. Use the 19 October low-phase correction with the frozen certificates. ([data folder](2026-10-18-eccentric-proof-simplification/))

<details>
<summary>Original proof sources and supporting notes</summary>

Start with the [corrected edition](2026-10-18-eccentric-proof-simplification.tex). It places the [October 19 correction](2026-10-19-eccentric-verification.tex) before the original argument. The following sources keep the filenames used by the [verification record](2026-10-18-eccentric-proof-simplification/verification/README.txt).

| Material | Sources |
|---|---|
| Original manuscripts | [Simplified proof](2026-10-18-eccentric-proof-simplification/eccentric_annuli_simplified.tex) · [Proof in one file](2026-10-18-eccentric-proof-simplification/verification/eccentric_annuli_proof.tex) · [Proof with separate sections](2026-10-18-eccentric-proof-simplification/verification/proof_main.tex) |
| Supporting papers | [Phase derivative](2026-10-18-eccentric-proof-simplification/verification/weighted_bprime_tail_proof.tex) · [Mixed correlations on large shells](2026-10-18-eccentric-proof-simplification/verification/weighted_mixed_macro_proof.tex) · [Reflection shifts](2026-10-18-eccentric-proof-simplification/verification/weighted_reflection_proof.tex) |
| Supporting notes | [Centered correlation](2026-10-18-eccentric-proof-simplification/verification/sharp_centered_correlation_proof.md) · [Moderate frequencies](2026-10-18-eccentric-proof-simplification/verification/sharp_centered_low_frequency_proof.md) · [Disk remainder](2026-10-18-eccentric-proof-simplification/verification/sharp_disk_remainder_proof.md) · [Nonzero shifts](2026-10-18-eccentric-proof-simplification/verification/sharp_nonzero_correlation_proof.md) |
| Included sections | [Foundations](2026-10-18-eccentric-proof-simplification/verification/proof_foundations.tex) · [Finite certificates](2026-10-18-eccentric-proof-simplification/verification/proof_finite_certificates.tex) · [Disk](2026-10-18-eccentric-proof-simplification/verification/proof_parts/disk.tex) · [Centered bound](2026-10-18-eccentric-proof-simplification/verification/proof_parts/centered_base.tex) · [Improvement](2026-10-18-eccentric-proof-simplification/verification/proof_parts/centered_improved.tex) · [Nonzero shifts](2026-10-18-eccentric-proof-simplification/verification/proof_parts/nonzero.tex) |
| Further sections | [Large shells](2026-10-18-eccentric-proof-simplification/verification/proof_parts/macro.tex) · [Phase derivative](2026-10-18-eccentric-proof-simplification/verification/proof_parts/phase_derivative.tex) · [Finite phase interval](2026-10-18-eccentric-proof-simplification/verification/proof_parts/phase_finite.tex) · [Reflection](2026-10-18-eccentric-proof-simplification/verification/proof_parts/reflection.tex) |

</details>

## Earlier one-hole methods, partial ranges, searches and obstructions

- [2026-10-18-eccentric-instability-execution.tex](2026-10-18-eccentric-instability-execution.tex) — Threshold-sensitive eccentric-annulus instability: execution successor ([data folder](2026-10-18-eccentric-instability-execution/))
- [2026-10-18-eccentric-global-continuations.tex](2026-10-18-eccentric-global-continuations.tex) — Eccentric annuli: supplied global reductions and full proof claim ([data folder](2026-10-18-eccentric-global-continuations/))
- [2026-10-18-eccentric-correlations-instability-roadmap.tex](2026-10-18-eccentric-correlations-instability-roadmap.tex) — Historical reductions by shifted correlations and shape instability. Both methods have open steps.
- [2026-10-16-eccentric-route-stress-tests.tex](2026-10-16-eccentric-route-stress-tests.tex) — Stress test and revision of three eccentric-annulus routes ([data folder](2026-10-16-eccentric-route-stress-tests/))
- [2026-10-16-eccentric-retained-phases.tex](2026-10-16-eccentric-retained-phases.tex) — Eccentric annuli: retained Cayley phases and compact-core checks ([data folder](2026-10-16-eccentric-retained-phases/))
- [Disk screens and numerical searches](2026-12-15-disk-screens-and-searches.tex) — The all-rank proof and its corrected verification supersede these rank ranges. Use the first three parts for rigorous disk screens and the others for numerical methods, validation and failures of monotonicity. Data for [part 1](2026-10-14-eccentric-creative-synthesis/), [part 2](2026-10-14-eccentric-spectral-investigation/), [part 3](2026-10-14-eccentric-annuli-baseline/), [part 4](2026-10-14-eccentric-annuli-fem-search/), [part 5](2026-10-14-eccentric-annuli-search/), [part 6](2026-10-14-eccentric-annuli-validation/), [part 7](2026-10-14-eccentric-annulus-proof-attempt/).
- [Thin shells and geometric comparisons](2026-12-15-thin-annulus-geometry.tex) — The all-rank theorem is settled here by computer assistance. The sector windows and curved blocks remain useful for analytic proofs and for testing more general collars. Data for [part 4](2026-10-15-eccentric-effective-strips/).
- [Phase transport, averaging and thresholds](2026-12-15-one-hole-phase-estimates.tex) — These analytic estimates and their audits predate the all-rank verification. An eventual bound without an evaluated threshold does not certify the compact region. Data for [part 1](2026-10-15-eccentric-glancing-threshold-audit/), [part 3](2026-10-15-eccentric-translation-index/), [part 4](2026-10-15-eccentric-uniform-audit/), [part 5](2026-10-15-eccentric-large-rank-phase/), [part 7](2026-10-15-eccentric-phase-critical/).
- [Limits of phase weights and transport](2026-12-15-phase-weight-limits.tex) — Check the obstruction for the proposed weight, commutant or transport before trying to extend the one-hole theorem. An obstruction to one comparison is compatible with the all-rank result. Data for [part 1](2026-10-15-eccentric-signed-phase-audit/), [part 2](2026-10-15-eccentric-convolution-optimization/), [part 4](2026-10-15-eccentric-short-proof-mobius/), [part 5](2026-10-15-eccentric-short-proof-phase/).
- [Earlier rank certificates and moment methods](2026-12-15-partial-rank-certificates.tex) — The rank-limited checks are historical. The earlier moment arguments explain why concentric comparisons cannot simply be transported to an eccentric hole. Data for [part 1](2026-10-15-eccentric-phase-global/), [part 2](2026-10-15-eccentric-annuli-continuation/).
- [2026-10-15-eccentric-phase-comparison.tex](2026-10-15-eccentric-phase-comparison.tex) — Eccentric annuli: common-phase comparison and the third rank ([data folder](2026-10-15-eccentric-phase-comparison/))
- [2026-10-15-eccentric-global-record.tex](2026-10-15-eccentric-global-record.tex) — Hardy, Bergman and phase comparisons, shape derivatives and relative wave traces
- [2026-10-15-eccentric-compact-core-roadmap.tex](2026-10-15-eccentric-compact-core-roadmap.tex) — Parameter boxes, inclusive obstacle counts and a cylinder Schur bound
- [2026-10-15-annular-short-proof.tex](2026-10-15-annular-short-proof.tex) — A short proof of Dirichlet Pólya for circular annuli
- [2026-10-14-eccentric-annuli-roadmap.tex](2026-10-14-eccentric-annuli-roadmap.tex) — Alternative one-hole proofs and obstructions to sector and phase estimates
- [2026-10-12-annular-proof-extension.tex](2026-10-12-annular-proof-extension.tex) — Circular annuli: the failed holonomy comparison and an exact seam correction ([data folder](2026-10-12-annular-proof-extension/))
