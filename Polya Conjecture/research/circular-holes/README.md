# Circular holes and periodic obstacles

[All topics](../README.md) · [Active questions](../frontier/active-questions.tex) · [Research map](../overview/research-map.tex) · [Reproduction guide](../overview/reproduction-guide.tex) · [November benchmark](#collective-scattering)

The [circular reduction](2026-10-14-circular-counterexample-reduction.tex) explains why disks with finitely many round holes suffice. Distinguish averages over Bloch twists, Dirichlet counts on finite arrays and the lifted exterior phase. For the separated-disks and fine-perforations drafts of December 12, the supplied finite checks passed and the analytic arguments await audit.

## Screens, periodic cells and disks

- [Dirichlet screen chains](2026-12-16-dirichlet-screen-chain.tex) — Keeping horizontal energy through transverse frequency three gives the required estimate on masks close to constant rows on long blocks. Keeping only propagating modes fails even after sampling and averaging. Includes the height-four comparison and tests in heights five and six. ([rational checker](2026-12-16-dirichlet-screen-chain/))
- [Parallel Dirichlet screens](2026-12-16-parallel-screens.tex) — A lower bound on the mean loss of states for fixed screens as their vertical spacing diverges. The sufficient test at unit spacing remains open.
- [Lattice interstices](2026-12-15-lattice-interstices.tex) — Strict finite-array count and positive phase surplus for sufficiently large repeated patches of nearly touching square-grid disks in the given window, $2499/5000\le r_i/a<1/2$, $0<sa\le64$. [Data folder](2026-12-15-lattice-interstices/)
- [Separated disks](2026-12-12-separated-disks.tex) — All energies under an absolute enlargement condition including periodic images. The factor is unspecified. [Disk checker](2026-12-12-separated-disks/verify_disk_loss.py). [Data folder](2026-12-12-separated-disks/)
- [Fine perforations](2026-12-12-fine-perforations.tex) — Fractional area loss for arbitrary closed obstacles, sharp under a local density condition. Factor 4.2 requires sufficiently fine disks. [Constant checker](2026-12-12-fine-perforations/verify_fine_perforations.py). [Data folder](2026-12-12-fine-perforations/)

- [Vanishing flux corrections](2026-12-11-vanishing-flux-corrections.tex) — Supplied: away from disk resonances, small flux corrections in the circular magnetic index never beat Dirichlet bracketing; zero hole flux makes it diverge on a fixed annulus
- [Periodic Fourier moments in the matrix area return](../matrix-area/2026-11-24-matrix-area-and-periodic-obstacles.tex) — A convergent upper-count hierarchy with a counterexample at the initial cutoff.
- [Triangular-hole resolvent certificate](2026-11-24-triangular-hole-resolvent-certificate.tex) — Disk test and replayed exact phase-energy coverage exclude the fixed periodic candidate through E = 120. Also records the exact off-resonance loss identity and a bounded-window small-hole estimate. [Data folder](2026-11-24-triangular-hole-resolvent-certificate/)
- [Dyadic resolvent inertia](2026-11-24-dyadic-resolvent-inertia.tex) — Square-source replay independently excludes the same window. Gives the nested square-average matrix limit and the reduction to congruent square holes. The note records the source digest and distinguishes the square test from the earlier disk test. [Data folder](2026-11-24-dyadic-resolvent-inertia/)

## Boundary operators and obstacle interactions

- [Relative zeros and global operator comparisons](2026-11-24-relative-zero-obstruction.tex) — An eccentric two-input obstruction to the proposed finite relative zero budget, a pole and global operator identities. Includes a [numerical boundary diagnostic](2026-11-24-relative-zero-obstruction/chiral_diagnostic.py). [Data folder](2026-11-24-relative-zero-obstruction/)
- [Coupled boundary determinants](2026-11-24-coupled-boundary-determinants.tex) — Finite coupled estimates and a relative determinant with the exact area coefficient. The relative-zero return above resolves the proposed two-input budget adversely.
- [Boundary transport on circular domains](2026-11-23-boundary-transport.tex) — Dilation identities, the annular crossing obstruction and the disk-host circle-charge approach.
- [Periodic arrays, radius classes and universal tests](2026-12-15-periodic-disk-tests.tex) — Use the packing and radius restrictions to test witnesses. A margin controlled by the inverse gap in wavelengths need not be small on a degenerating array. Compare the separate December drafts for large separation and fine perforations. Data for [part 4](2026-11-20-six-radii-at-one-energy/).
- [Hard counts and relaxed tests at Bragg energies](2026-12-15-bragg-counts.tex) — The hard count reaches the square corner $2\pi^2$ for unit period. The earlier crossing estimates describe how this threshold is reached. The screened charge tests have different cutoffs and fraction restrictions. Data for [part 1](2026-11-20-hard-count-through-the-square-corner/), [part 2](2026-11-19-bragg-overlap-count/), [part 7](2026-11-20-adaptive-count-at-the-zone-corner/), [part 8](2026-11-20-paired-charge-moments-at-the-corner/).
- [Screened charges and finite source lists](2026-12-15-screened-charge-tests.tex) — Exact recovery can depend on the obstacle and the twist. A fixed list can overcount even on a slab. The strip and sampling tests identify which restrictions matter. Data for [part 6](2026-11-20-adaptive-slab-overcount/).
- [Capacity, localization and collective charges](2026-12-15-capacity-and-charge-localization.tex) — Begin with the positive fraction of cells criterion. The shell and diffraction tests measure the information lost by finite charges. Individual or small subfamily tests need not see the joint negative index.
- [Hole variation and spectral repair](2026-12-15-hole-variation.tex) — The interior and boundary costs involve different local data. At a nodal grid a surviving eigenmode can change rank. Keep track of that rank in any proposed drilling construction.
- [Random obstacles and periodic intensities](2026-12-15-random-obstacles.tex) — The homogeneous Poisson law gives an interval comparison. The periodic and clustered variants specify the surviving hypotheses. Averaging over random placements does not exclude exceptional deterministic masks. Data for [part 5](2026-11-19-bernoulli-square-count/).
- [Interactions of separated obstacles](2026-12-15-obstacle-interactions.tex) — The wave support edge and finitely many heat derivatives leave a pointwise sign question. Cyclic doublets give a separate test of arguments based only on a symmetry sector.

## Frequency tests, two holes and scattering

- [2026-11-17-signed-frequency-tests.tex](2026-11-17-signed-frequency-tests.tex) — Pólya, the counting cost of a periodic obstacle, and finite momentum compressions
- [2026-11-17-critical-hole-concentration.tex](2026-11-17-critical-hole-concentration.tex) — Circular holes at the boundary-term scale
- [2026-10-26-mobius-path-concavity.tex](2026-10-26-mobius-path-concavity.tex) — Two-sided Möbius paths: proof attempt and exact obstructions ([data folder](2026-10-26-mobius-path-concavity/))
- [2026-10-25-collective-phase-and-variational-advances.tex](2026-10-25-collective-phase-and-variational-advances.tex) — Selected collective phase and variational advances ([data folder](2026-10-25-collective-phase-and-variational-advances/))
- [2026-10-20-two-hole-screen.tex](2026-10-20-two-hole-screen.tex) — A uniform low-energy theorem for the two-hole deficit comparison ([data folder](2026-10-20-two-hole-screen/))
- [2026-10-20-necklace-certificate.tex](2026-10-20-necklace-certificate.tex) — Continuing collective holes: certified counts and mixed-annulus asymptotics ([data folder](2026-10-20-necklace-certificate/))
- [2026-10-20-moving-mixed-annulus.tex](2026-10-20-moving-mixed-annulus.tex) — Moving mixed annuli and the growing-necklace reserve ([data folder](2026-10-20-moving-mixed-annulus/))
- [2026-10-19-uniform-hole-cap.tex](2026-10-19-uniform-hole-cap.tex) — Universal hole bounds for circular Pólya
- [2026-10-19-two-hole-deficit-handoff.tex](2026-10-19-two-hole-deficit-handoff.tex) — Two-hole deficit comparison and the remaining uniform estimate ([data folder](2026-10-19-two-hole-deficit-handoff/))
- [2026-10-19-torsion-topology-handoff.tex](2026-10-19-torsion-topology-handoff.tex) — Torsion level sets and spectral descent under a genuine deficit ([data folder](2026-10-19-torsion-topology-handoff/))
- [2026-10-19-scattering-growing-rings.tex](2026-10-19-scattering-growing-rings.tex) — Scattering through exterior geometry: growing necklaces ([data folder](2026-10-19-scattering-growing-rings/))
- [2026-10-19-collective-scattering-transmission.tex](2026-10-19-collective-scattering-transmission.tex) — Collective scattering, circular holonomy and transmission counting ([data folder](2026-10-19-collective-scattering-transmission/))

## Variations and reductions

- [2026-10-19-circular-proof-roadmaps.tex](2026-10-19-circular-proof-roadmaps.tex) — Scattering and gluing, Möbius response, multiscale cuts and grids ([data folder](2026-10-19-circular-proof-roadmaps/))
- [2026-10-14-surgery-roadmap.tex](2026-10-14-surgery-roadmap.tex) — Global optimizer surgery roadmap
- [2026-10-14-robin-topology-roadmap.tex](2026-10-14-robin-topology-roadmap.tex) — Curvature–Robin instability transfer roadmap
- [2026-10-14-radius-free-circular.tex](2026-10-14-radius-free-circular.tex) — Local surgery and compact circular reductions
- [2026-10-14-proof-synthesis.tex](2026-10-14-proof-synthesis.tex) — Proof synthesis: thin circular degeneration, spectral surgery, and collective holes ([data folder](2026-10-14-proof-synthesis/))
- [2026-10-14-optimizer-topology-roadmap.tex](2026-10-14-optimizer-topology-roadmap.tex) — Optimizer-topology roadmap
- [2026-10-14-optimizer-execution.tex](2026-10-14-optimizer-execution.tex) — Capacity, Robin response, and spectral-window surgery
- [2026-10-14-hole-count-reduction.tex](2026-10-14-hole-count-reduction.tex) — Quantitative hole-count reduction
- [2026-10-14-hole-continuations.tex](2026-10-14-hole-continuations.tex) — Doubly connected domains, directional stretching and the cost of holes

## Searches, topology and the circular reduction

- [2026-10-14-high-perimeter-circular-search.tex](2026-10-14-high-perimeter-circular-search.tex) — Executed high-perimeter counterexample search ([data folder](2026-10-14-high-perimeter-circular-search/))
- [2026-10-14-circular-search-screen.tex](2026-10-14-circular-search-screen.tex) — High-perimeter circular configurations: Bessel screening and adaptive FEM ([data folder](2026-10-14-circular-search-screen/))
- [2026-10-14-circular-search-independent.tex](2026-10-14-circular-search-independent.tex) — Independent circular-domain counterexample search ([data folder](2026-10-14-circular-search-independent/))
- [2026-10-14-circular-search-audit.tex](2026-10-14-circular-search-audit.tex) — Circular-domain search audit ([data folder](2026-10-14-circular-search-audit/))
- [2026-10-14-circular-polya.tex](2026-10-14-circular-polya.tex) — Perforated disks and circular contact limits
- [2026-10-14-circular-counterexample-reduction.tex](2026-10-14-circular-counterexample-reduction.tex) — Circular domains and penalized hole shrinking
- [2026-10-14-capacity-optimizer-roadmap.tex](2026-10-14-capacity-optimizer-roadmap.tex) — Capacity and optimizer roadmap
- [2026-10-12-holonomy-extensions.tex](2026-10-12-holonomy-extensions.tex) — Holonomy extensions, obstacle certificates, and geometric exclusions
- [2026-10-09-holes-boundary-transport.tex](2026-10-09-holes-boundary-transport.tex) — Holes, boundary transport, and exact phase counts ([data folder](2026-10-09-holes-boundary-transport/))
- [2026-09-11-note-30-dilute-hole-ids-obstruction.tex](2026-09-11-note-30-dilute-hole-ids-obstruction.tex) — Note 30: The full counting cost of dilute planar Dirichlet holes: A fixed-energy obstruction for periodic counterexample searches

<a id="collective-scattering"></a>

## November benchmark · Collective scattering at a sharp frequency

[Original handoff of 28 November 2026](2026-11-28-collective-scattering-handoff.tex) · collective-scattering-2026-11-28-01

The [lattice-interstice proof](2026-12-15-lattice-interstices.tex) supplies an extensive lifted phase surplus for the assigned repeated four-disk motif at both parameter values. The [periodic comparison](../counterexample-searches/2026-12-16-collective-bands.tex) relates fixed disk motifs to the two-twist mean with separate endpoint bounds. The general fixed-frequency phase test for arbitrary finite disk collections remains open.

### Original inputs

- [Fixed-frequency converse and heat average](../general-routes/2026-11-24-unrestricted-route-tests.tex)
- [Promotion of a strict phase deficit to a bounded counterexample](../counterexample-searches/2026-09-11-counterexample-synthesis.tex)
- [Disk phase, collective determinant and packing argument](2026-10-25-collective-phase-and-variational-advances.tex)
- [Bounded square trace benchmark and its evidence](../almost-polya/2026-11-28-four-hole-trace-return.tex)

### Related periodic estimates

The [separated-disk argument](2026-12-12-separated-disks.tex) splits the characteristic circle and controls the regular resolvent remainder using large separation. The [fine-perforation argument](2026-12-12-fine-perforations.tex) combines tests for sparse and dense regions. Its factor 4.2 requires sufficiently small scaled radii. Both drafts concern the mean over Bloch twists. Their finite checks passed, while the analytic arguments await audit. Neither supplies the lifted outgoing phase for the near-tangent motif.
