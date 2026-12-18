# Other finite tests and the 0.99 program

[All topics](../README.md) · [Active questions](../frontier/active-questions.tex) · [Research map](../overview/research-map.tex) · [Reproduction guide](../overview/reproduction-guide.tex)

The [finite decision theorem](../almost-polya/2026-11-17-finite-polya-test.tex) and [99% guide](../almost-polya/README.md) give the current formulation and open computation. The October constructions below document earlier reductions and their checks.

## Counting holes simultaneously

[Counting many holes at once](2026-12-16-collective-hole-counts.tex) studies how many modes are lost when a subset of holes is removed. The remaining maximization over subsets is open. The [evidence folder](2026-12-16-collective-hole-counts/) includes [parameters](2026-12-16-collective-hole-counts/theory/paper/parameters.toml) and [experimental tables and commands](2026-12-16-collective-hole-counts/computation/experiments/class-count/README.md). The numerical examples do not establish the one-percent bound.

## October finite tests and certificates

- [Earlier trace and filter tests](2026-12-15-trace-and-filter-tests.tex) — The October reductions do not evaluate the one-percent test. Keep the difference between a shifted trace certificate and the failure of a fixed scalar filter. Data for [part 4](2026-10-20-filter-relaxation/).
- [2026-10-20-shifted-trace-certificate.tex](2026-10-20-shifted-trace-certificate.tex) — Shifted-trace SDP and assembly checks. The dual bound is open. ([data folder](2026-10-20-shifted-trace-certificate/))
- [2026-10-20-polya-099-reduction.tex](2026-10-20-polya-099-reduction.tex) — Fixed filters and their unpaid compensation term, mask entropy and cut costs ([data folder](2026-10-20-polya-099-reduction/))
- [2026-10-20-polya-099-program.tex](2026-10-20-polya-099-program.tex) — Weighted masks, moment tests, the small dual search and finite fallback ([data folder](2026-10-20-polya-099-program/))
- [2026-10-19-finite-epsilon-check.tex](2026-10-19-finite-epsilon-check.tex) — Finite certificates for approximate planar Pólya ([data folder](2026-10-19-finite-epsilon-check/))
