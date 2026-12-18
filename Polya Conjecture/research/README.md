# Research index

Each topic catalogue links its investigations and supporting data. Use the [research map](overview/research-map.tex) to find a claim and its corrections. The [project guide](../README.md) explains how to read the dated notes and reproduce the checks.

<a id="frontier"></a>

## Research frontier — [`research/frontier/`](frontier/)

| Need | Start here |
|---|---|
| Compare upper bounds with counterexample tests on the same squares | [Active questions](frontier/active-questions.tex) |
| Establish the conventions and scope | [Problem](frontier/problem.tex) |
| Understand the priorities | [Strategy](frontier/strategy.tex) |
| Find an implication that would settle the conjecture | [Decisive lemmas](frontier/decisive-lemmas.tex) |
| Check which assumptions have already failed | [Obstructions](frontier/obstructions.tex) |

<a id="topics"></a>

## Research by topic

| Catalogue | Contents |
|---|---|
| <a id="all-domains"></a>[All bounded open sets](all-domains/README.md) | Universal constants, Riccati sweeps, ranks, heat averages and localization |
| <a id="general-routes"></a>[General approaches](general-routes/README.md) | Boundary angles, slit indices, flux, filling holes and deformation |
| <a id="counterexample-searches"></a>[Counterexample searches](counterexample-searches/README.md) | Actual trial spaces, collective effects, multiple levels and periodic cells |
| <a id="circular-holes"></a>[Circular holes and periodic obstacles](circular-holes/README.md) | Parallel screens, scattering phases, disk arrays and circular reductions |
| <a id="simply-connected"></a>[Simply connected domains](simply-connected/README.md) | Imported results, local versions and proof review |
| <a id="eccentric-annuli"></a>[Eccentric annuli](eccentric-annuli/README.md) | One round hole, all-rank proof, correction and verification |
| <a id="matrix-area"></a>[Matrix area](matrix-area/README.md) | Disk subspaces, matrix relaxations, momentum sites and exact verifiers |
| <a id="almost-polya"></a>[99% Pólya](almost-polya/README.md) | Finite decision theorem, square localization, periodic counts, masks and cuts |
| <a id="finite-tests"></a>[Other finite tests](finite-tests/README.md) | Simultaneous hole counts, October reductions, trace tests and certificates |
| <a id="early-investigations"></a>[September investigations](early-investigations/README.md) | Early attempts, Lean investigations and the September campaign |

The [core Lean library](../lean/README.md) and the [multishift formalization](all-domains/2026-09-12-multishift-verification.tex) have separate statements, dependencies and audits.

<a id="overview"></a>

## Overview — [`research/overview/`](overview/)

These longer guides supply background, details and provenance for the frontier.

- [Cross-topic survey](overview/model-handoff.tex) — Main results and proof ideas, with the strength of the evidence for each
- [strategy.tex](overview/strategy.tex) — Reference guide to the other proof and counterexample routes, including prior tests and remaining gaps
- [failed-approaches.tex](overview/failed-approaches.tex) — Failed mechanisms, each with its exact obstruction and the assumption a new attempt must change
- [argument-audit.tex](overview/argument-audit.tex) — Verification status of each argument: what was audited or checked, when, and the limits of each check
- [research-map.tex](overview/research-map.tex) — Where each result lives: the canonical file for each note and result, corrections, and per-topic result summaries
- [literature.tex](overview/literature.tex) — Dated source reviews, theorems used and scope of verification
- [reproduction-guide.tex](overview/reproduction-guide.tex) — How the computations in the data folders were run and what each check establishes
- [note-01-state-of-the-art.tex](overview/note-01-state-of-the-art.tex) — Note 01: Historical survey with later updates on rank three and simple polygons, plus the separate polygonal Faber–Krahn problem

<a id="handoffs"></a>

## November 28 benchmarks

The table pairs each original test with its subsequent results and the remaining gaps.

| Original specification | Sources and subsequent results |
|---|---|
| [Collective scattering](circular-holes/2026-11-28-collective-scattering-handoff.tex) | [Repeated four-disk motif and large arrays](circular-holes/README.md#collective-scattering) |
| [Joint inertia in a side-128 square](almost-polya/2026-11-28-square-inertia-handoff.tex) | [Near-pole tests and the intervening interval](almost-polya/README.md#square-inertia) |
| [Block moves](counterexample-searches/2026-11-28-block-move-search-handoff.tex) | [Affine mask threshold and collective exchanges](counterexample-searches/README.md#block-moves) |
