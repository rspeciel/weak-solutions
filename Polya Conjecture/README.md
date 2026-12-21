# Planar Dirichlet Pólya

[Open Notebook](../README.md) · [Results index](../README.md#results-index) · [Research](research/) · [Naming and updates](../README.md#notebook-conventions)

## Start here

The goal is to prove or disprove $\lambda_k(\Omega)\ge 4\pi k/|\Omega|$ for every $k\ge1$ and every nonempty bounded open $\Omega\subset\mathbb R^2$, with Friedrichs Dirichlet eigenvalues counted with multiplicity. This includes disconnected domains and arbitrary boundaries. The conjecture remains open.

The [active questions](research/frontier/active-questions.tex) ask whether a single family of [perforated squares](research/counterexample-searches/2026-12-16-degenerate-square-equivalence.tex) can yield a proof or a counterexample. A uniform error of smaller order than the enclosing area would suffice for a proof. A single strict surplus in the actual Dirichlet count would disprove the conjecture.

- **Upper bounds.** The [screen estimate](research/circular-holes/2026-12-16-dirichlet-screen-chain.tex) covers openings close to constant on long blocks. The [interface bound](research/counterexample-searches/2026-12-16-square-interface-bound.tex) still permits frequent changes on short scales.
- **Counterexamples.** The [passage cuts](research/counterexample-searches/2026-12-16-resonant-grid-masks.tex) exclude clusters reaching the outer wall under the simply connected theorem. The joint loss from detached clusters is open. A large [interaction between holes](research/counterexample-searches/2026-12-16-resonant-rings.tex) can coexist with a substantial deficit.
- **Unrestricted estimates.** [Multiple translations](research/all-domains/2026-12-15-multiple-translations.tex) gives a coefficient above $0.94816$ with a recorded certificate replay. [Blanchi’s reported $0.9522395$](research/all-domains/2026-12-21-transverse-multipliers.tex) uses a different certificate, unreplayed here. The [periodic obstruction](research/all-domains/2026-12-21-periodic-multiplier-obstruction.tex) puts the common nonnegative multiplier method below $0.98855$ with its stated trace payment. The separate [one-percent computation](research/almost-polya/README.md) remains open.
- **One hole and many holes.** The [circular reduction](research/circular-holes/2026-10-14-circular-counterexample-reduction.tex) preserves the rank of any violation. The [square reduction](research/counterexample-searches/2026-12-16-degenerate-square-equivalence.tex) fixes the energy and allows the rank to change. With just one strictly interior hole, see the strict all-rank bounds for [eccentric annuli](research/eccentric-annuli/README.md) and [parallel square frames](research/counterexample-searches/2026-12-16-collective-masks.tex). [Perforations and stretching](research/general-routes/2026-12-21-perforated-domains.tex) compares small total hole width with a threshold depending on the original domain.

## Reading map

The [research index](research/README.md) links the [problem and methods](research/README.md#frontier), [topic catalogues](research/README.md#topics) and [November benchmarks](research/README.md#handoffs). Use the [research map](research/overview/research-map.tex) to find an argument and its corrections. The [audit ledger](research/overview/argument-audit.tex) records which steps were checked. The [literature guide](research/overview/literature.tex) identifies external inputs.

### Reproducing checks in this edition

Historical inventories identify the inputs used in each run. Where several reports have since been combined, follow the links in the [research map](research/overview/research-map.tex) and use the part headings to locate the argument. The receipts retain their original dates and scope.

For the [Filonov–Levitin–Polterovich–Sher annulus replay](research/eccentric-annuli/2026-10-12-annular-proof-extension.tex),
obtain [allcolumns.txt](https://github.com/michaellevitin/Polya/blob/31425ba077d0b6e0eb88aee9e81f220cf40e600f/allcolumns.txt)
and [columnsummary.txt](https://github.com/michaellevitin/Polya/blob/31425ba077d0b6e0eb88aee9e81f220cf40e600f/columnsummary.txt)
from the authors. Check the SHA-256 values against the [source record](research/eccentric-annuli/2026-10-12-annular-proof-extension/literature/computations/source_provenance.json)
and place both files beside a temporary copy of the replay script.

### Using older investigations

The dated investigations record what was known at the time. Later arguments may cover a larger class or correct an earlier step. In the September campaign, use the cycle number. In a combined note, search for the original filename in the part markers. Each part uses its own hypotheses and numbering.

The numbered notes retain their original identifiers. For the exact counterexample test use [Note 10](research/counterexample-searches/2026-09-08-note-10-counterexample-search-plan.tex). For the nearest-level contradiction and the surviving leakage estimate use [Note 24](research/all-domains/2026-09-11-note-24-coordinate-tails-and-local-model-obstruction.tex). For an earlier coefficient, finite rank range or negative search, check the current status before continuing the investigation.

## Adding a note

1. Choose a topic in the [research index](research/README.md). Use `YYYY-MM-DD-short-title.tex` for a new investigation and the same stem for its evidence folder, if needed. Keep the creation date when revising a note.
2. Link the note and any evidence folder in the topic README. Add the note to the [research map](research/overview/research-map.tex) with the appropriate status. Link a new topic or overview document in the [research index](research/README.md).
3. For new computations, update the [reproduction guide](research/overview/reproduction-guide.tex). Record checks in the [audit ledger](research/overview/argument-audit.tex). Revise affected frontier and overview entries, including links to corrections.
4. Run the navigation check below. A new topic also needs an entry in the topic list in [the checker](tools/check-navigation.py).

- **File log.** Every `.tex` file directly in a topic folder starts with comment lines `% Created:` and `% Edited:`. Files made by combining several originals also have `% Merged from:`, and files in `research/overview/` have a one-line `% Purpose:`.
- **Combined files.** Each part starts with `% ==== Part k: <original file> ====`. Older converted reports start at `% ==== Run report (converted from Markdown) ====`. Original filenames in source comments identify provenance. The texts have been condensed.

## Building

The [Lean guide](lean/README.md) covers the formal statements and their dependencies. The [verification tools](tools/) include a separate navigation check.

- **Building.** This notebook distributes TeX sources. Compile each standalone run twice with pdfLaTeX in the same temporary output directory outside the notebook. Repeat if the log requests another pass to settle references.
- **Computations.** Check the [reproduction guide](research/overview/reproduction-guide.tex) before running a script. It gives working directories, dependencies, and historical checks with missing inputs. Run scripts marked `W` or `cwd` in a disposable copy outside the project. Some overwrite the original receipts. Preserve the layout for cross-run imports.
- **Frozen inputs.** The [one-hole verification files](research/eccentric-annuli/2026-10-18-eccentric-proof-simplification/) include 71 files listed in the manifest under `verification/` and a separate `eccentric_annuli_simplified.tex` checked by the October 19 summarizer. The [proof with the 19 October correction](research/eccentric-annuli/2026-10-18-eccentric-proof-simplification.tex) loads this source directly. Compile it from the eccentric-annuli folder.
- **Navigation.** Run `PYTHONDONTWRITEBYTECODE=1 python3 tools/check-navigation.py` from the project root. This read-only check covers the topic catalogues, research map and local links in guides and standalone investigations. It skips literal historical paths and the contents of evidence folders. Mathematical verification is separate.
