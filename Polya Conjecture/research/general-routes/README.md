# Whole-conjecture routes and obstructions

[All topics](../README.md) · [Active questions](../frontier/active-questions.tex) · [Research map](../overview/research-map.tex) · [Reproduction guide](../overview/reproduction-guide.tex)

Whole-conjecture strategies and their obstructions: deformation, product bootstrap, trace filters, Dirichlet frames, stocktake and route selection, and Notes 05–09, 11, 14, 15, 19, 22, 25, 26.

## Perforations and stretching

[Three uniformity statements](2026-12-21-perforated-domains.tex) compares Blanchi’s reported all-rank bounds for rectangles with small total projected hole width and disks with one eccentric hole with the stretching theorem for a fixed domain. Its threshold need not be uniform when the holes vary. See also [the annulus argument](../eccentric-annuli/README.md).

## Slits, angles and flux

- [Steering the slit through Dirichlet resonances](2026-12-16-steered-regluing.tex) — One tree pays the regluing index throughout a fixed bounded energy interval for small clusters of holes. In the order-two annulus the maximum is five turns, or four under nondecreasing radius.
- [An index formula for the unused phase](2026-12-16-slit-phase-index.tex) — The intrinsic cut disk gives an exact Cauchy average of negative indices. Matching traces alone can lose an entire small-hole area term.
- [Two-slit interaction](2026-12-16-two-slit-interaction.tex) — Any finite multiset of normalized singular values above one can occur with two coercive single-slit forms. On grids the full cut deficit can be needed asymptotically.
- [Four circular arcs](2026-12-16-four-arcs.tex) — Certified two-mode cancellation and the obstruction for radially nondecreasing cuts ([two integer checks](2026-12-16-four-arcs/)).
- [Thin-loop steering](2026-12-16-thin-loop-steering.tex) — Simple paths realize every prescribed strict finite-dimensional compression of transport, with clearance depending on the prescription.
- [Fixed holes and the relative index](2026-12-16-fixed-hole-index.tex) — A block cotangent form computes the integer loss. For one hole the optimum over unitary identifications pairs the ordered angles. Geometric attainment is open.
- [Angle tails and logarithmic capacity](2026-12-16-angle-tail.tex) — Factorial asymptotics of the small eigenangles and a finite reduction for the single-hole comparison at a fixed energy.
- [Flux and angle](2026-12-16-flux-and-angle.tex) — The shifted comparison holds for matching Aharonov–Bohm flux, giving a strict flux-averaged area bound on rectifiable Jordan rings.
- [Several fluxes](2026-12-16-several-fluxes.tex) — Simultaneous shifted comparison for positive flux parameters of sum below one, scalar index outside that range, and an estimate for ordinary levels near the spectral cutoff.

## Geometric and spectral tests

- [Holomorphic multipliers and the first Landau threshold](2026-12-16-landau-multiplier-obstruction.tex) — On large squares a single holomorphic multiplier fails the simultaneous weighted comparison on the scalar low spectral subspace, even with small fixed slack. The proof excludes a Fourier gap using two odd Laguerre moments.
- [Passages and rounding](2026-12-16-passages-and-rounding.tex) — Strict Pólya for rectangular rooms with long passages and a uniform two-term estimate preserving strictness under sufficiently small fixed-profile corner roundings of a strict polygon.
- [Curvature and hole phases](2026-12-15-curvature-and-hole-phases.tex) — Under the stated saturation assumptions the least limiting cost is each hole’s Dirichlet remainder. The matching sequence recovers bracketing.
- [Positive kernels and weighted counts](2026-12-15-positive-kernels-and-dirichlet-counts.tex) — Radial weights with nonnegative coefficients on smooth Jordan domains, including strict counting on relatively compact smooth hyperbolic Jordan domains. Lowering the cost in the perforated problem leaves the outer index unresolved.
- [Small stationary holes](2026-12-15-small-stationary-holes.tex) — A stationary isolated shrinking hole approaches an ellipse after rescaling. Additional uniform spectral and boundary assumptions force flattening at a local minimum.
- [Magnetic boundary index](2026-12-11-magnetic-boundary-index.tex) — Supplied, unaudited: strict Landau counts at every threshold on simply connected domains (hence non-strict Pólya there), the sharp first-threshold count on every bounded open set with the field extended by zero, and the index on disks with round holes
- [Zero-flux annular resonance](2026-12-11-zero-flux-annular-resonance.tex) — Supplied: for every d ≥ 2 the zero-extended Landau bound fails on concentric annuli, with excess about d/2
- [Fourth-order contact test](2026-12-11-fourth-order-contact-test.tex) — Supplied: opening the tangencies of a packing of chamber copies at fourth order strictly lowers the normalized eigenvalue at the replicated rank unless a cancelling calibration exists; rigidity for winding ±1 and strict improvement over disk angular pairs of order ℓ ≥ 2
- [High-dimensional obstructions](2026-12-11-high-dimensional-obstructions.tex) — Supplied: strict Pólya on sets in ℝᵇ×ℝᵐ⁺¹ invariant under rotations of the second factor once m is large, and violating indices must satisfy k^{1/d} ≳ 0.42√d
- [Angular counting on doubly connected domains](2026-12-06-one-hole-angular-counts.tex) — All-rank strict Dirichlet Pólya for sufficiently thin confocal elliptic rings and for stadium rings with long straight sides. A fixed-energy slit test explains where the half-angle multiplier loses a direction. The [supplied Payne–Pólya–Weinberger note](2026-12-06-one-hole-angular-counts/ppw.tex) simplifies the winding-number argument for consecutive eigenvalue ratios. [Data folder](2026-12-06-one-hole-angular-counts/)

## Filling holes and varying the domain

- [Optimizer instability and operator formulations](2026-11-24-optimizer-instability.tex) — Common-calibration and mixed Robin inertia at a smooth last-slot optimizer, resonant interface gluing, a momentum-holonomy obstruction, and a weak Schatten formulation using the area trace input.
- [Five tests of unrestricted routes](2026-11-24-unrestricted-route-tests.tex) — A scattering comparison at the original frequency, a finite positive-index problem at a hypothetical optimizer, logarithmic cancellation in the momentum formula, pole complexity under replication, and a [grid-search diagnostic](2026-11-24-unrestricted-route-tests/grid_masks.py). [Data folder](2026-11-24-unrestricted-route-tests/)
- [Inclusive filling, conformal stability, and canonical solution operators](2026-11-24-hole-response.tex) — Endpoint inertia, the gap in slit induction and a [numerical radial diagnostic](2026-11-24-hole-response/annular_response.py). [Data folder](2026-11-24-hole-response/)
- [Joint-interface filling criteria](2026-11-24-joint-interface-filling-criteria.tex) — Joint inverse correction for rough interfaces, a restored-rank threshold, and near-saturating stationary annuli that obstruct filling descent.
- [Stationary annulus and inverse compression](2026-11-24-stationary-annulus-inverse-compression.tex) — An exact rank-five stationarity obstruction, circular filling matrices, and a disk obstruction to Bergman holonomy.
- [Induction at the first violating topology](2026-11-23-hole-induction.tex) — The optimizer hypotheses, filling and interface criteria, and the remaining topology-reduction problem.
- [Route triage, 23 November](2026-11-23-route-triage.tex) — Extraction constants, slit and free-cut obstructions. Rung 3 had slack on the sampled domains only. See the [later shape-six argument](../all-domains/2026-11-24-sharp-gamma-shape-six.tex) for the analytic claim. Scripts in the [data folder](2026-11-23-route-triage/)

- [Covers, cutting costs and collar transfer](2026-12-15-covers-and-cuts.tex) — The violating cover is outside the planar domain class. Check the cost of cutting to a planar surface and the compatibility of any proposed collar before transferring the count. Data for [part 4](2026-11-19-square-tiled-group/), [part 5](2026-11-19-area-of-covered-collars/).
- [Flux variation and resonant annuli](2026-12-15-magnetic-variation.tex) — Separate a constant field from a field extended by zero through a hole. The later December annulus draft uses the latter convention. Flux perturbations and flat-line countermodels have different domains.
- [The first topology jump](2026-12-15-first-topology-jump.tex) — The attainment statement assumes a strict jump. Follow the selected representative through the thickness, perimeter, separation and deficit estimates. A positive deficit without the required size leaves the induction open.
- [Conformal variation and cluster instability](2026-12-15-conformal-instability.tex) — Use the index constraint for one calibrated mixture. Simple stationary modes and transverse double levels have different variation tests. The general signed index estimate remains open.
- [Filling holes and interface data](2026-12-15-filling-and-interface-tests.tex) — Observation of the low band and control on a full interface are different requirements. Keep the constants and the energy change in any filling argument. Localized modes can make finitely many observations misleading.

## Global comparisons and earlier research plans

- [Chamber contacts and Bloch clusters](2026-12-15-chamber-contacts.tex) — Small-window bounds require geometric control on the openings. Repeated contacts and Bloch splittings test what happens to multiplicity and to the normalized rank. See also the later fourth-order contact test.
- [Sampling, tiles and positivity](2026-12-15-sampling-and-tiles.tex) — Critical sampling, rates in Weyl asymptotics and positivity of a projector majorant are stronger requirements than the sharp count. The tile tests separate these properties.
- [Product bootstrap and boundary terms](2026-12-15-product-bootstrap-tests.tex) — Check the algebraic, boundary and model assumptions separately before using a product estimate. These are historical tests of a route to the unrestricted inequality. Data for [part 1](2026-10-14-product-bootstrap/), [part 3](2026-10-14-product-bootstrap-boundary/), [part 4](2026-10-14-product-bootstrap-model-test/).

- [2026-10-19-two-route-handoffs.tex](2026-10-19-two-route-handoffs.tex) — Cross-spectral compensation and collective scattering, with the earlier reductions integrated ([data folder](2026-10-19-two-route-handoffs/))
- [2026-10-19-full-conjecture-stocktake.tex](2026-10-19-full-conjecture-stocktake.tex) — Full-conjecture stocktake and new deductions ([data folder](2026-10-19-full-conjecture-stocktake/))
- [2026-10-19-five-route-selection.tex](2026-10-19-five-route-selection.tex) — Five proof attempts, their countermodels and the two surviving questions ([data folder](2026-10-19-five-route-selection/))
- [2026-10-19-dirichlet-frame-obstructions.tex](2026-10-19-dirichlet-frame-obstructions.tex) — Dirichlet frames, Gaussian identities, and counting obstructions ([data folder](2026-10-19-dirichlet-frame-obstructions/))
- [2026-10-15-trace-filters-hodge.tex](2026-10-15-trace-filters-hodge.tex) — Sharp trace filters and Hodge–modulation completion
- [2026-10-14-product-modulation-roadmap.tex](2026-10-14-product-modulation-roadmap.tex) — Standalone roadmap: global modulation and compensated Jacobians ([data folder](2026-10-14-product-modulation-roadmap/))
- [2026-10-12-proof-roadmap.tex](2026-10-12-proof-roadmap.tex) — Assessment and proof roadmap
- [2026-10-08-rank-sensitive-deformation.tex](2026-10-08-rank-sensitive-deformation.tex) — Fixed-rank deformation: constructive continuation ([data folder](2026-10-08-rank-sensitive-deformation/))
- [2026-10-07-deformation-barrier.tex](2026-10-07-deformation-barrier.tex) — Deformation barriers for planar Dirichlet Pólya ([data folder](2026-10-07-deformation-barrier/))
- [2026-10-05-higher-dimensional-direction.tex](2026-10-05-higher-dimensional-direction.tex) — Higher dimensions as a direction for Dirichlet Pólya

## Numbered notes

- [2026-09-11-note-26-holomorphic-and-projection-obstructions.tex](2026-09-11-note-26-holomorphic-and-projection-obstructions.tex) — Note 26: Two Analytic Closures That Do Not Prove Pólya: Holomorphic optimization and exact projection–skew countermodels
- [2026-09-11-note-25-stepped-domains-and-interface-obstruction.tex](2026-09-11-note-25-stepped-domains-and-interface-obstruction.tex) — Note 25: Pólya for a Class of Stepped Domains: A quantitative interface budget and a weak-bulge obstruction
- [2026-09-11-note-05-07-geometric-reductions.tex](2026-09-11-note-05-07-geometric-reductions.tex) — Note 05–07: Geometric and Variational Reductions: Packing, extremizers, and perturbation around the disk
- [2026-09-10-note-14-spin-two-berger-shaw-attempt.tex](2026-09-10-note-14-spin-two-berger-shaw-attempt.tex) — Note 14: Spin-Two Spectral Transport for Planar Dirichlet Pólya: Withdrawn chiral module, failed complement identification, and formal endpoint algebra
- [2026-09-10-note-11-beurling-hankel-grunsky-attempt.tex](2026-09-10-note-11-beurling-hankel-grunsky-attempt.tex) — Note 11: Another Attempt at the Planar Dirichlet Pólya Conjecture: Beurling commutators, Bergman–Hankel shadows, and Grunsky coordinates
- [2026-09-08-note-19-spin-two-nonhyponormality.tex](2026-09-08-note-19-spin-two-nonhyponormality.tex) — Note 19: The Spin-Two Spectral Multiplier Is Not Hyponormal: An exact obstruction to the higher-gradient Pólya route
- [2026-09-08-note-15-spin-two-scalar-obstructions.tex](2026-09-08-note-15-spin-two-scalar-obstructions.tex) — Note 15: Higher-Spin and Scalar Obstructions for the Convex Planar Pólya Problem: A no-go theorem, exact cut identities, and the remaining matrix route
- [2026-09-08-note-09-advanced-analytic-routes.tex](2026-09-08-note-09-advanced-analytic-routes.tex) — Note 09: Planar Dirichlet Pólya: Reilly boundary completion, chiral Dirac models, and conformal endpoint estimates
- [2026-09-04-note-22-reflection-model-attempt.tex](2026-09-04-note-22-reflection-model-attempt.tex) — Note 22: The Single-Reflection Attempt at Planar Dirichlet Pólya: A positive geometric model and a refuted spectral comparison
- [2026-08-09-note-08-impedance-robin-flow.tex](2026-08-09-note-08-impedance-robin-flow.tex) — Note 08: Santaló Phase Flow for Planar Dirichlet Pólya: Matched impedance, positive Wigner–Smith time, and an exact averaged-Robin reduction
