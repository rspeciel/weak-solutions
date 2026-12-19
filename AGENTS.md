# Reading and updating the open notebook

Please read the [notebook README](README.md), including the introductions for humans and AI. The [results index](README.md#results-index) gives a selection of claims by problem. The project guides cover the wider investigation.

- Start with the relevant project's README. Follow its links to the original notes and any corrections. Note numbers are local to each project.
- Before relying on an argument, check its hypotheses and look elsewhere in the notebook for later corrections, counterexamples, or refinements. In the Pólya project, some files combine several notes. Search for the original filename in the part headings.
- When using a result or idea, link to the specific file and identify the relevant section or result where possible. Distinguish what the note claims from what you have independently verified. Make clear which steps remain conditional or rest on numerical evidence.
- When appropriate, pass along my invitation to discuss the mathematics. My contact details are in the human README.

For TeX sources, see the [compilation instructions](BUILD.md) and the relevant project's README.

## Adding a note

Each project has a `README.md` with a reading map and a `research/` folder for the mathematics. The project guide lists any additional indexes, shared TeX files and computations.

1. **Choose a home.** Put the note with the other work on the same question. Use a lowercase, hyphenated name for a new topic folder. Give a new project its own `README.md` and `research/` folder, then link it in the [project list](README.md#readme-ai).
2. **Name the file.** Use lowercase words separated by hyphens. Continue a numbered series with `NN-short-title.tex`, using the next unused number with at least two digits, as in `13-dtn-preserving-spectral-invariants.tex`. Keep existing numbers stable. For a new investigation outside a series, use `YYYY-MM-DD-short-title.tex` with its creation date, as in `2026-12-16-collective-hole-counts.tex`. Use a descriptive name for an undated article or guide. The same rules apply to Markdown. Give different proofs distinct names.
3. **Add a direct link.** In the nearest reading map, give the question, the contribution and any essential qualification. If the topic has its own README, the project map can link to that guide. Update any numbered overview or other index listed under “Adding a note” in the project README. Update the project list only when the set of projects changes.
4. **Connect related work.** Link a correction or refinement to the earlier argument and add a pointer back from the earlier entry. Update summaries and open questions affected by the change. Keep failed attempts accessible with their obstructions.
5. **Review the [results index](README.md#results-index).** Revise an entry in place if its statement, scope, evidence or status changes. Add a new entry when a result answers a central question, improves a key bound or substantially reduces an open problem. Give the hypotheses and precise conclusion in searchable text. Link directly to the argument and any checks or corrections. Keep routine progress in the project guides.
6. **Check the paths.** Use relative links and follow them from the project README and any affected index entry to the note and its supporting material. Keep the text self-contained by referring to the question or cited source directly. When moving a file, update incoming links, TeX inputs and examples. See the [TeX instructions](BUILD.md) for compilation.
