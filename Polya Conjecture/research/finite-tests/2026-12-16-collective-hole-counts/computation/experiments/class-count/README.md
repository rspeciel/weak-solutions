# Counting holes in the finite Pólya test

[Counting many holes at once](../../../../2026-12-16-collective-hole-counts.tex) · [Finite tests](../../../../README.md) · [Parameters](../../../theory/paper/parameters.toml) · [Requirements](../requirements.txt)

Note numbers refer to `99-polya`, version 0.1. This folder includes the [code notice](../../../LICENSE) and the [notice for the mathematical material](../../../theory/LICENSE) from that project. The linked TeX note combines Notes 0006–0011 and describes the mathematical status of the experiments.

These experiments give heuristic lower estimates for the number of
classes, hence of branches, that a cover of the finite family must
separate. Sections 1–4 of [the combined note](../../../../2026-12-16-collective-hole-counts.tex)
explain the cost model and the role of port credit.
Lengths are at eigenvalue 1,
where a wavelength is 2π. Everything here is floating point, and the
two-term Weyl estimate 4πN(1) ≈ area − perimeter is the one heuristic
step of the class counts.

`bumps.py` and `cut.py` need only the standard library, and so does
`localization.py` without `--holes`; `cuts.py` needs numpy, and the
others numpy and scipy (`../requirements.txt`). Run them from this
folder.

| Script | What it computes | Time |
| --- | --- | --- |
| `bumps.py [DELTA ...]` | The pairwise estimate for bumps on a disk | 20 s |
| `intervals.py` | The interval bound for bumps and for holes, a sweep of targets, and the credit schemes | 15 s |
| `cuts.py [--staircase f] [DELTA ...]` | The bump estimate when a certificate may also cut at the bases of the bumps (note 0007), in two models | a few minutes per slack |
| `localization.py [--credit c] [--mask eta] [--holes] [L ...]` | The bump estimate, or with `--holes` the hole bound, in smaller squares (note 0008) | a few minutes per L; seconds with `--holes` |
| `spectra.py kill`, `contexts`, `supermodular` | Finite-difference checks of what a hole does to the spectrum | 1 min each |
| `cut.py [L ...]` | The exact cost of a Neumann cut through a square | instant |
| `concentric.py [r Rmin Rmax step]`, `concentric.py check r R ...` | The exact kill of a hole centred in a disk, and an independent check | 1 min |
| `ports.py identity`, `certificate`, `worst`, `setwise`, `sharpen`, `variants`, `fills`, `counts` | The port credit for many holes at once (notes 0009 to 0011): its identity, the certificate with round-robin and collective directions, the true worst subset, the correction of each set, three attempts on the shared correction, filling holes back, and the class counts with the measured losses | 1 to 2 min each on the default disk, up to 40 min on a disk of radius 110; `counts` about 10 min |

## The pairwise estimate (`bumps.py`)

For each slack δ, it scans the disks of radius R carrying n bumps of
height h that fit in the localization square and under the area cap
(both read from [the parameters](../../../theory/paper/parameters.toml)), and prints the family
with the largest estimate. Two shapes in one class give a union the class
also covers, which bounds the Hamming distance between their bump
patterns by H_max, so a class holds at most 2^(n H₂(H_max/n)) patterns.

Result (2026-10-23):

| Slack | δ | R | n | Bump width | Bump height | H_max | Classes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| version 0.1, 1/θ − 1 | 4.6·10⁻⁴ | 3030 | 381 | 50.0 | 384 | 61.6 | 2^137.8 ≈ 10^41.5 |
| raster-free, 1/c₀ − 1 | 3.0·10⁻³ | 2610 | 340 | 48.2 | 804 | 58.6 | 2^114.5 ≈ 10^34.5 |
| `python3 bumps.py 3.8e-4` | 3.8·10⁻⁴ | 3100 | 386 | 50.5 | 314 | 62.5 | 2^139.3 ≈ 10^41.9 |

The first row is the slack of the mask target itself, the most any
certificate can use. A certificate that overcounts the bulk, as the
coarse matrix does, has 1/(θρ_bulk) − 1 ≈ 3.8·10⁻⁴ (the last row). The
bumps are about eight wavelengths wide.

## The interval bound (`intervals.py`)

The members of a feature family that one envelope leaf covers form an
interval [I, U] of the Boolean lattice, and the leaf can succeed only if
u·a − i·b ≤ B, with u = |U|, i = |I| and numbers a, b, B of the family. An
interval holds at most C(u − i, j − i) of the C(m, j) members with j
features, which bounds the leaves from below with exact combinatorics.
The holes sit on a square lattice in a disk of radius 3400, which fits in
the localization square and under the area cap.

Result (2026-10-23), log10 of the number of leaves:

| Family | v0.1 | Raster-free | θ = 1 | θ = 0.99 | θ = 0.95 | θ = 0.9 |
| --- | --- | --- | --- | --- | --- | --- |
| The bumps of the first row above | 108.9 | 106.6 | 109.4 | 100.1 | 61.0 | 9.8 |
| Holes r = 5, spacing 15, 160,001 sites | 40,406 | 40,173 | 40,461 | 39,499 | 35,551 | 30,380 |
| Holes r = 10, spacing 30, 39,653 sites | 10,850 | 10,785 | 10,864 | 10,601 | 9,525 | 8,118 |
| Holes r = 20, spacing 60, 9,737 sites | 2,785 | 2,768 | 2,788 | 2,719 | 2,436 | 2,067 |
| Holes r = 40, spacing 120, 2,361 sites | 691 | 686 | 692 | 674 | 601 | 506 |

The targets other than v0.1 carry no perimeter weight. For holes of
radius 10, in bits per site and with no perimeter weight in any column,
the bound persists far below 99%:

| Hole area fraction | v0.1 | θ = 0.95 | θ = 0.9 | θ = 0.8 | θ = 0.7 | θ = 0.6 |
| --- | --- | --- | --- | --- | --- | --- |
| 0.50 (spacing 25) | 0.91 | 0.84 | 0.77 | 0.61 | 0.43 | 0.22 |
| 0.35 (spacing 30) | 0.91 | 0.80 | 0.68 | 0.42 | 0.14 | 0 |
| 0.20 (spacing 40) | 0.91 | 0.69 | 0.46 | 0 | 0 | 0 |
| 0.09 (spacing 60) | 0.90 | 0.37 | 0 | 0 | 0 | 0 |

At v0.1, for holes of radius 10 at spacing 30, a leaf that credits
forced holes exactly and undecided ones with their own Dirichlet count
still needs 10^8,165 leaves (0.68 bits per site). A rule that lets each
undecided hole lose c eigenvalues gives 10^3,993 for c = 1, 10^2,469 for
0.5, 10^1,296 for 0.25, 10^230 for 0.1, and one leaf for 0.03.

## With cuts (`cuts.py`)

    python3 cuts.py [--staircase f] [DELTA ...]

The same families when a certificate may also cut bumps off at their
bases, with free conditions on the cut
(Note 0007, discussed in Section 5 of the combined note). A class fixes a set P of
bumps present, left uncut in the core, and a set T of bumps not
forbidden, and cuts the bases of T − P. It counts in two models of what
one class covers. In the *box* model, the search as it stands, the class
covers every pattern between P and T once the cost of the cuts is at most
the margin of the bare disk and of the bumps of P. In the *member*
model, a stronger certificate that the search cannot produce yet, every
cut bump present in a member also earns its margin. A cover needs, at
each level k, C(n, k) classes over the most patterns of size k one class
covers; the estimate is the largest of these over k. For each slack and
model it prints the family whose better strategy, cuts or monotone
classes, needs the most classes, and the estimates for the family of the
pairwise estimate. Cuts are staircases on a square grid, 4/π longer than
the bases on average (`--staircase f` sets the ratio). The plain estimate
it compares with is the pairwise one of `bumps.py`; the interval bound
above is larger (10^108.9 against 10^41.5 for that family), so the worst
cases with cuts are lower estimates that it could raise. It needs numpy
and runs in a few minutes per slack.

Result (2026-10-23), staircase cuts:

| Slack δ | Without cuts (pairwise) | With cuts, box model | Its family (R, n, width, height) | With cuts, member model |
| --- | --- | --- | --- | --- |
| 4.6·10⁻⁴ (version 0.1) | 10^41.5 | 10^25.2 | 3220, 581, 35, 72 | 10^16.6 |
| 10⁻³ | 10^39.3 | 10^11.7 | 1460, 263, 35, 72 | 10^7.7 |
| 2·10⁻³ | 10^36.5 | 10^5.9 | 740, 130, 36, 67 | 10^3.8 |
| 3·10⁻³ | 10^34.4 | 10^4.0 | 490, 98, 31, 83 | 10^2.5 |
| 3.59·10⁻³ | 10^33.4 | 10^3.3 | 430, 87, 31, 81 | 10^2.1 |
| 5·10⁻³ | 10^31.4 | 10^2.4 | 290, 57, 32, 76 | 10^1.5 |

In every row the worst family sits where the estimates with and without
cuts nearly coincide. The bump family of the pairwise estimate (R 3030,
n 381, height 384) needs about 10^9.2 classes with cuts at the slack of
version 0.1 in the box model and 10^0.5 in the member model, and a
single class in both from δ = 10⁻³ on. At the slack of version 0.1,
straight cuts (`--staircase 1`) give 10^18.7 (box) and 10^10.4
(member), and cuts at half the staircase cost (`--staircase 0.6366`)
10^10.4 and 10^3.0, and the bump family of the pairwise estimate 10^5.1
and a single class in the box model. The remaining count depends strongly on
the assumed cost of a cut.

## Smaller squares (`localization.py`)

    python3 localization.py [--credit c] [--mask eta] [--holes] [L ...]

The comparison uses families that fit in a square of side L. It first
assumes that the localization loss in version 0.1 stays fixed as L
decreases. It then uses the conditional Neumann localization in Note
0008, discussed in Section 5 of [the combined note](../../../../2026-12-16-collective-hole-counts.tex).
Without a raster, the Neumann slack is 1/(β(1 + 4c/L)) − 1 for a credit c
per unit of free boundary (default 1). With `--mask eta`, the slack also
pays (1 + eta)² and the perimeter weight of version 0.1 stays.
The R and h grids scale with L, and n runs from 4 to 800. It takes a
few minutes per L.

Result (2026-10-23):

| L | Ranks ≈ L²/4π | Classes at the slack of version 0.1 | Neumann slack | Classes, Neumann |
| --- | --- | --- | --- | --- |
| 500 | 2.0·10⁴ | 10^2.5 (below the 4/L floor) | 2.1·10⁻³ | 10^2.4 |
| 700 | 3.9·10⁴ | 10^3.7 | 4.4·10⁻³ | 10^3.1 |
| 1000 | 8.0·10⁴ | 10^5.6 | 6.1·10⁻³ | 10^4.3 |
| 1500 | 1.8·10⁵ | 10^8.7 | 7.4·10⁻³ | 10^6.2 |
| 2000 | 3.2·10⁵ | 10^11.8 | 8.1·10⁻³ | 10^8.2 |
| 3000 | 7.2·10⁵ | 10^17.9 | 8.8·10⁻³ | 10^12.0 |
| 4000 | 1.3·10⁶ | 10^24.1 | 9.1·10⁻³ | 10^15.9 |
| 6830 | 3.7·10⁶ | 10^41.5 | 9.5·10⁻³ | 10^26.8 |

The count is driven by the size of the square far more than by the
slack: at a fixed slack it grows roughly linearly in L in the exponent.
Keeping the slack of version 0.1 at side L needs a localization loss of
6.5·10⁻³, equivalently a Dirichlet localization loss c/L with c = 6.5·10⁻³ L.
This c is distinct from the credit above. Below L ≈ 620 the loss is
smaller than the heuristic floor 4/L for Dirichlet pieces, so the row
at L = 500 is not a target.

With `--credit 2`, if the mixed hypothesis needs twice the credit that
two-term asymptotics suggest:

| L | Neumann slack, c = 2 | Classes |
| --- | --- | --- |
| 1000 | 2.1·10⁻³ | 10^5.1 |
| 1500 | 4.7·10⁻³ | 10^6.9 |
| 2000 | 6.1·10⁻³ | 10^8.8 |
| 3000 | 7.4·10⁻³ | 10^12.6 |
| 6830 | 8.9·10⁻³ | 10^27.3 |

Below L = 800 there is no slack left at c = 2.

With `--holes`, the holes of radius 10 at spacing 30 of the interval
bound, in a disk of radius L/2 − 15, at the Neumann slack (2026-10-23):

| L | c | Neumann slack | Sites | Leaves | With the context-free credit |
| --- | --- | --- | --- | --- | --- |
| 700 | 1 | 4.4·10⁻³ | 325 | 10^86 | 10^57 |
| 1000 | 1 | 6.1·10⁻³ | 725 | 10^193 | 10^129 |
| 2000 | 1 | 8.1·10⁻³ | 3,181 | 10^849 | 10^579 |
| 6830 | 1 | 9.5·10⁻³ | 39,653 | 10^10,616 | 10^7,307 |
| 1000 | 2 | 2.1·10⁻³ | 725 | 10^195 | 10^137 |
| 1500 | 2 | 4.7·10⁻³ | 1,741 | 10^468 | 10^327 |

A smaller square shrinks the bulk families with its area, but at no side
that fits the budget does it make them small.

With `--mask 1.6e-3`, masks at η₁ = η₂ = 1.6·10⁻³ with the perimeter
weight of version 0.1 (2026-10-23):

| L | c | Slack | Classes |
| --- | --- | --- | --- |
| 1000 | 1 | 2.9·10⁻³ | 10^4.9 |
| 1500 | 2 | 1.5·10⁻³ | 10^8.0 |

## Spectral checks

**`spectra.py`.** Five-point Dirichlet Laplacian on a square grid; N(E)
is the number of negative pivots of a sparse symmetric LU factorization
of A − E I (Sylvester's law of inertia). The method is first checked
against the exact five-point spectrum of the square. Result (2026-10-23):

- `kill` (side 44, step 0.125): a centred hole of radius 3, 5, 8, 12
  removes 3.95, 8.76, 20.00, 41.81 eigenvalues, averaged over energies in
  [0.9, 1.1], against the two-term 3.75, 8.75, 20, 42, the |h|/4π = 2.25,
  6.25, 16, 36 a weight needs, and the hole's own Dirichlet count 0.75,
  3.75, 12, 30.
- `contexts` (side 48, step 0.2, radius 5, collars 3 and 8, 60 random
  contexts each, seeds 7 and 8): the kill stays between 1.8 below and 2.6
  above the two-term value; kill(h; K) − kill(h; H_w) ranges from −4 to 3.
- `supermodular` (side 24, step 0.2, 200 pairs, seed 1): the defect
  N(A ∪ B) + N(A ∩ B) − N(A) − N(B) is −2 three times, −1 fifty times, 0
  84 times, 1 48 times and 2 fifteen times.

**`cut.py`.** By separation of variables: a Dirichlet square of side 50,
100, 200, 400 against its two halves with a Neumann condition on the cut
costs 2.004, 1.937, 1.968, 1.979 per unit length of cut, in units of 4πN.

**`concentric.py`.** Exact counts from the zeros of J_n and of
J_n(ρ) − (J_n(r)/Y_n(r)) Y_n(ρ), refined by Brent's method. Over disk
radii from 3r to 220 in steps of 0.193 (2026-10-23):

| Hole radius r | \|h\|/4π | Two-term | Smallest kill | Largest kill | Radii below \|h\|/4π |
| --- | --- | --- | --- | --- | --- |
| 3 | 2.25 | 3.75 | 1 | 8 | 8.0% |
| 5 | 6.25 | 8.75 | 5 | 12 | 11.8% |
| 8 | 16 | 20 | 16 | 27 | 0% |
| 10 | 25 | 30 | 25 | 35 | 0% |
| 12 | 36 | 42 | 36 | 51 | 0% |
| 20 | 100 | 110 | 102 | 119 | 0% |

`python3 concentric.py check 5 22.03 140.45` and `check 10 77.092` recount
the worst cases by radial finite differences at 4,000 and 8,000 points and
agree: kill 6 and 5 for r = 5, and 25 for r = 10.

## The port credit (`ports.py`)

    python3 ports.py identity    [R h r d E trials]
    python3 ports.py certificate [R h r d E]
    python3 ports.py worst       [R h r d E starts]
    python3 ports.py setwise     [R h r d E runs]
    python3 ports.py sharpen     [R h r d E]
    python3 ports.py variants    [R h r d E]
    python3 ports.py fills       [R h r d E trials]
    python3 ports.py counts

A disk of radius R carries round holes of radius r on a square lattice
of spacing d, on the five-point grid of step h of `spectra.py`, at
energy E. The ports of a hole are its grid nodes next to the outside,
and Z is the inverse of A = L − E I on the envelope, the disk with every
hole filled. Removing a set S of holes kills the counts k_i of their
interiors plus the negative index of Z on their ports
(Note 0009, discussed in Section 2 of [the combined note](../../../../2026-12-16-collective-hole-counts.tex)).

- `identity` checks that against a direct count on random subsets.
- `certificate` chooses port directions per hole in two ways and prints,
  for each, the most by which any set of removed holes falls short of
  need = E|h|/4π (θ = 1), which the margin of the envelope must pay. The
  round-robin directions of note 0009 keep WᵀZW negative definite. The
  collective directions of note 0010 come from the negative eigenspace
  of Z and accept p > 0; two such checks are combined by a linear
  program.
- `worst` looks for the true least kill(S) − need(S) by local search.
- `setwise`, `sharpen`, `variants` and `fills` are the checks of note
  0011, described with their results below.

Result (2026-10-23). The first row uses the defaults of `certificate`
and `worst`.

| R, h, r, d, E | Holes | k | ν alone | Need | Directions found / needed | Shortfall per hole | Envelope margin | True least kill − need | All holes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 50, 0.25, 5, 15, 1 | 25 | 3.00 | 5.64 | 6.25 | 74 / 100 | 0.35 | 18.7 | 0, no hole removed | 73.7 |
| 75, 0.3, 10, 30, 1 | 13 | 19.00 | 12.23 | 25.10 | 82 / 91 | 0.07 | 23.8 | — | — |
| 75, 0.3, 10, 30, 1.03 | 13 | 21.00 | 10.77 | 25.86 | 61 / 65 | 0.26 | 23.0 | — | — |
| 36, 0.2, 3, 9, 1 | 45 | 1.00 | 1.91 | 2.24 | 16 / 90 | 0.91 | 16.9 | −0.24, one hole | 54.0 |

In every row p = 0. `identity 40 0.25 5 15 1 4` agrees with the direct
count in all four trials. On these small disks, from radius 5 up, the
round-robin credit stays within 0.35 eigenvalue per hole of the need. It
fails for small dense holes, although their true counts are benign.

On larger disks (note 0010, 2026-10-23) the round-robin loss grows, and
the collective directions hold the loss per hole roughly constant:

| R, h, r, d | Holes | Round-robin loss per hole | Collective p / directions | Collective loss per hole | Envelope margin |
| --- | --- | --- | --- | --- | --- |
| 24, 0.1, 1, 4 | 101 | — | 63 / 101 | 0.16 | 13.0 |
| 50, 0.2, 2, 8 | 109 | — | 15 / 113 | 0.14 | 18.8 |
| 36, 0.2, 3, 9 | 45 | 0.91 | 20 / 90 | 0.28 | 16.9 |
| 64, 0.2, 3, 9 | 145 | — | 77 / 290 | 0.33 | 27.8 |
| 60, 0.2, 3, 18 | 29 | 0.59 | — | — | 26.8 |
| 84, 0.2, 3, 27 | 25 | 0.36 | — | — | 30.8 |
| 75, 0.25, 5, 15 | 69 | — | 47 / 276 | 0.48 | 29.9 |
| 75, 0.3, 10, 30 | 13 | 0.07 | 10 / 91 | 0.63 | 23.8 |
| 110, 0.3, 10, 30 | 37 | 1.32 | 43 / 259 | 0.75 | 32.0 |

`counts` takes about ten minutes. It feeds the collective losses on the
largest disks into the interval bound of `intervals.py` as its lossy
rule. Result, in log10 of the leaves:

| Holes | Version 0.1, envelope | Version 0.1, port credit | L = 1000, envelope | L = 1000, port credit |
| --- | --- | --- | --- | --- |
| r = 10, d = 30 | 10,850 | 3,319 (loss 0.75) | 193 | 0 |
| r = 5, d = 15 | 40,406 | 16,388 (loss 0.48) | 761 | 198 |
| r = 3, d = 9 | 102,620 | 49,996 (loss 0.33) | 1,972 | 801 |

The columns for L = 1000 use the Neumann slack of `localization.py` with
credit 1, in a disk of radius 485. In version 0.1 a family collapses
only below a loss of about 0.05 per hole for radius 10 and 0.01 for
radius 5.

In version 0.1, dense small holes need more leaves than the holes of
radius 10. The bits per site depend only on the radius: 0.91 for r = 10,
0.76 for r = 3 and 0.69 for r = 2. Small holes have more sites, so they
give more: 10^170,048 for radius 3 at spacing 7 and 10^209,341 for
radius 2 at spacing 6. At those spacings, though, the two-term estimate
is no longer safe.

`counts` also takes a perimeter of at most κ times that of the disk of
the same area, and prints for each radius the largest κ for which the
root leaf's shortfall stays below the margin of the disk of radius 3400,
3,032 eigenvalues:

| Holes | No credit | Collective credit |
| --- | --- | --- |
| r = 1 | 4.6 | 6.6 |
| r = 2 | 2.8 | 13.7 |
| r = 3 | 2.2 | 9.1 |
| r = 5 | 1.7 | 10.3 |
| r = 10 | 1.4 | 12.9 |

So κ ≤ 5 or so makes every family of round holes a single leaf; holes
of radius about 1 are the binding case.

`counts` also prints, for both disks, the loss per undecided hole below
which the interval bound leaves a single leaf, and for version 0.1 the
leaves forced layer by layer (note 0011):

| Holes | Version 0.1 | L = 1000 |
| --- | --- | --- |
| r = 3, d = 9 | 0.0068 | 0.0685 |
| r = 5, d = 15 | 0.0190 | 0.195 |
| r = 10, d = 30 | 0.0765 | 0.839 |

For r = 3, d = 9 at the loss 0.33, the layer that removes a share f of
the sites forces 10^7,472 leaves at f = 0.01, 10^38,692 at 0.1,
10^49,431 at 0.2, 10^27,392 at 0.5 and 10^3,986 at 0.9: the leaves come
from sparse removals.

**The correction of each set** (note 0011, 2026-10-23). By the proof of
Lemma 3 of note 0009, each set S of holes may use its own correction
n_{≥0}(M[S]), with M = WᵀZW, instead of the global p. `setwise` searches
for the set with the least slack Σ_{i∈S}(k_i + d_i − need_i) − n_{≥0}(M[S])
by greedy growth from every single hole and four annealing runs (a
heuristic search, so the true least may be lower), and tests the bound
that submodularity of the correction would give:

| R, h, r, d | Holes | p / directions | Shortfall with p | Least set-wise slack found | Holes in that set | Envelope margin |
| --- | --- | --- | --- | --- | --- | --- |
| 36, 0.2, 3, 9 | 45 | 20 / 90 | 12.5 | −1.49 | 2 | 16.9 |
| 50, 0.2, 3, 9 | 89 | 38 / 178 | 23.7 | −1.72 | 3 | 18.8 |
| 64, 0.2, 3, 9 | 145 | 77 / 290 | 48.0 | −2.94 | 12 | 27.8 |
| 75, 0.25, 5, 15 | 69 | 47 / 276 | 38.2 | −5.53 | 14 | 29.9 |
| 110, 0.3, 10, 30 | 37 | 43 / 259 | 37.5 | −10.59 | 35 | 32.0 |

Per hole, the worst set found is short by about 1% of the need at every
radius. The submodular bound fails on 96 of 100 random sets on the disk
of radius 36, and on 89 of 100 for holes of radius 10. The other three checks, on the same disk (r = 3, d = 9):

- `sharpen` optimizes each hole's directions for a smooth count of the
  nonnegative eigenvalues of WᵀZW: p falls from 20 to 15 and the
  shortfall from 12.5 to 9.4 (0.21 per hole). About 1 min.
- `variants`: with one to five directions per hole, p = 12, 20, 56, 95
  and 129, and the linear program over all of them stays at 12.5. The
  round-robin finds 15 directions for 45 holes at one per hole, and four
  split certificates, each giving a second direction to one parity class
  of holes, also leave 12.5. The part of WᵀZW between holes more than
  1.5 spacings apart has 46 positive eigenvalues of 90 and norm 15.0;
  beyond 5.5 spacings, 31 and 6.2.
- `fills`: in random sets of removed holes, filling one back adds fewer
  eigenvalues than its need in 30 of 458 cases (6.6%), at every density
  from 20% to 80% removed.
