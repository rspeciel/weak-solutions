# All bounded open sets

[All topics](../README.md) · [Active questions](../frontier/active-questions.tex) · [Research map](../overview/research-map.tex) · [Reproduction guide](../overview/reproduction-guide.tex)

The unrestricted bounds apply to every nonempty bounded open set, including disconnected sets. The sharp coefficient would be 1 in the normalization λₖ|Ω| ≥ γ·4πk. Earlier runs sometimes use c = 4γ. This topic includes Notes 02–04, 12, 13, 16, 20, 21 and 24.

[Universal coefficients](#all-universal-coefficients) · [Individual ranks](#all-individual-ranks) · [Heat flow](#all-heat-flow) · [Fourier tests](#all-fourier-tests) · [Localization](#all-localization) · [Domain geometry](#all-domain-geometry) · [Packing and area profiles](#all-packing-and-area-profiles)

<a id="all-universal-coefficients"></a>

## Universal coefficients and endpoint estimates

- [Transverse multipliers](2026-12-21-transverse-multipliers.tex) — Blanchi reports $0.9522395$ for open sets of finite positive area. The large matrix certificate has not been replayed here. Section 3 gives a separate two-interval obstruction.
- [Periodic obstruction](2026-12-21-periodic-multiplier-obstruction.tex) — Varying the period with the twist forces $J>\pi/4+0.0091$ for one common nonnegative symbol satisfying the stated restriction inequality. The resulting coefficient is below $0.98855$. Section 3 contains the integer check.
- [Multiple translations](2026-12-15-multiple-translations.tex) — The recorded bound gives λₖ|Ω| > 0.94816·4πk. The run records independent checks of the conditional sweep and both theorems, including a certificate replay. The original ceiling of 0.9983 is sharpened by the [periodic test](2026-12-21-periodic-multiplier-obstruction.tex). [Data folder](2026-12-15-multiple-translations/)
- [Reachable Riccati data](2026-12-15-reachable-riccati-data.tex) — Genuine cut data approximate smooth finite-rank tests. The pointwise rate bound still requires the full transverse inequality. A complete hole can have positive phase excess.
- [One-sided phase reserve](2026-12-15-one-sided-phase-reserve.tex) — Strict gain for a nested initial region with positive mixed form, preserved under the specified transverse inequality on the continuation.
- [One-sided square roots](2026-12-15-one-sided-square-roots.tex) — Strict counting under the bounded-width and separation conditions. A fixed gap alone fails on sufficiently long intervals.
- [Cylindrical sections](2026-12-15-cylindrical-sections.tex) — Cylinder and torus bounds when one period is at most $3\pi/2$ at energy one, with the sharp torus estimate after averaging both twists.

The supplied drafts below precede the multiple-translations result. Its review of the shared sweep has a narrower scope than an audit of each complete draft.

- [Transverse Riccati bound](2026-12-11-transverse-riccati-bound.tex) — Supplied. The original estimate is λₖ|Ω| ≥ 0.93098·4πk on every bounded planar open set, from a one-direction sweep whose matrix Riccati phase uses compressions of one Fourier multiplier
- [Transverse translation bound](2026-12-11-transverse-translation-bound.tex) — Supplied. A better multiplier, controlled off its support by one translation, raises the coefficient to 0.93439·4πk (uses the Riccati run's phase argument)
- [Transverse diameter](2026-12-12-transverse-diameter.tex) — Supplied, unaudited. Sharp inclusive count when almost every section in one direction has diameter at most $3\pi/\sqrt E$. [Box checker](2026-12-12-transverse-diameter/verify_transverse.py). [Data folder](2026-12-12-transverse-diameter/)
- [Besicovitch transverse obstruction](2026-12-11-besicovitch-transverse-obstruction.tex) — Supplied: no common positive transverse operator, even chosen per domain, reaches the sharp constant; small holes placed in every direction through a null Besicovitch set
- [2026-10-12-doppler-coefficient-improvement.tex](2026-10-12-doppler-coefficient-improvement.tex) — Computer-assisted all-domain bound of 3.0674π, with its [gradient computations](2026-10-12-doppler-coefficient-improvement/) and [final 43-shift witness](2026-10-12-doppler-optimization/).
- [2026-10-12-doppler-optimization.tex](2026-10-12-doppler-optimization.tex) — Positive Doppler family optimization: the 43-shift witness and its verification ([data folder](2026-10-12-doppler-optimization/))
- [2026-10-02-doppler-frames.tex](2026-10-02-doppler-frames.tex) — Doppler-shifted modulation frames: unrestricted coefficient raised to 3.066742656π ([data folder](2026-10-02-doppler-frames/))

### Earlier coefficients, multishift proofs and supporting checks

- [2026-09-26-coefficient-improvement.tex](2026-09-26-coefficient-improvement.tex) — A certified improvement to 3.011904759596654 pi ([data folder](2026-09-26-coefficient-improvement/))
- [2026-09-12-multishift-verification.tex](2026-09-12-multishift-verification.tex) — Multishift audit, interval enclosure logic, 116 supporting Lean theorems and the remaining formal steps ([data folder](2026-09-12-multishift-verification/))
- [2026-09-11-note-12-three-halves-polya-bound.tex](2026-09-11-note-12-three-halves-polya-bound.tex) — Note 12: The universal factor-3/2 Pólya bound
- [2026-09-11-note-02-complex-gradient-bound.tex](2026-09-11-note-02-complex-gradient-bound.tex) — Note 02: A Short Complex-Gradient Proof of the Planar 4pi/L* Bound: with an explicit strict remainder
- [2026-09-11-proof-synthesis.tex](2026-09-11-proof-synthesis.tex) — Multishift proof and exact spline data, disk Hessian, exterior comparison, junctions and frame obstructions ([data folder](2026-09-11-proof-synthesis/))

### Other endpoint arguments and obstructions

- [2026-10-06-openai-release.tex](2026-10-06-openai-release.tex) — OpenAI release: signed Doppler certificates
- [2026-10-06-full-spectrum-doppler.tex](2026-10-06-full-spectrum-doppler.tex) — Full-spectrum Doppler certificates: three supplied attempts
- [2026-10-02-dyadic-window-reduction.tex](2026-10-02-dyadic-window-reduction.tex) — Past 3.5: reduction to one dyadic-window Faber–Krahn inequality ([data folder](2026-10-02-dyadic-window-reduction/))
- [2026-09-26-new-endpoint-ingredients.tex](2026-09-26-new-endpoint-ingredients.tex) — New ingredients tested for the coefficient 4 ([data folder](2026-09-26-new-endpoint-ingredients/))
- [2026-09-11-note-13-oscillator-transport-extensions.tex](2026-09-11-note-13-oscillator-transport-extensions.tex) — Note 13: Extensions of the Factor-3/2 Oscillator Transport Bound: Refined spectral averages, sharp scalar obstructions, and holomorphic weights ([data folder](2026-09-11-note-13-oscillator-transport-extensions/))
- [2026-09-08-note-16-flat-matrix-tensorization-attempt.tex](2026-09-08-note-16-flat-matrix-tensorization-attempt.tex) — Note 16. Polarized matrix identities, tensor amplification and Hodge tests. Note 24 rules out the nearest-level model
- [2026-09-11-note-24-coordinate-tails-and-local-model-obstruction.tex](2026-09-11-note-24-coordinate-tails-and-local-model-obstruction.tex) — Note 24: Coordinate Tails and the Empty Local Matrix Model: A correction to Note 16 and quantitative domain estimates ([data folder](2026-09-11-note-24-coordinate-tails-and-local-model-obstruction/))
- [2026-09-11-note-03-04-fourier-and-riesz-obstructions.tex](2026-09-11-note-03-04-fourier-and-riesz-obstructions.tex) — Note 03–04: Fourier and Riesz Endpoint Obstructions: Exact reductions, optimal losses, and abstract countermodels
- [2026-09-10-shifted-cap-obstruction.tex](2026-09-10-shifted-cap-obstruction.tex) — The flat shifted-cap optimum and the joint-frame constraint ([data folder](2026-09-10-shifted-cap-obstruction/))
- [2026-09-08-note-20-wavelength-unsmoothing-attempt.tex](2026-09-08-note-20-wavelength-unsmoothing-attempt.tex) — Note 20. Sharp Tauberian threshold, collapsed-block countermodel and the missing increment bound

<a id="all-individual-ranks"></a>

## Individual ranks, multiplicity and nodal geometry

- [Song's rank-three preprint, source review](2026-11-20-song-third-eigenvalue-review.tex) — An unrefereed external preprint (L. Song, 22 October 2026) claims |Ω|λ₃ > 12π for every planar open set of finite area, using an area-bisecting cut, reflection and two profile certificates. Its analytic reductions were checked here and no error was found. Its four certificates were not replayed. If correct, it supersedes the rank-three bounds below
- [The third eigenvalue and angular tests](2026-12-15-rank-three-estimates.tex) — The balanced nodal estimate gives the internal lower bound $37.3701$. Consult the separate Song review for the stronger external claim. The abstract six-sector obstruction does not produce a domain. The angular tests require extra information about the doublet. Data for [part 1](2026-11-20-balanced-nodal-gaps/), [part 2](2026-11-20-yang-heat-window/), [part 3](2026-11-20-pentagonal-eigenvalue/), [part 4](2026-11-19-six-sector-eigenvalue/), [part 5](2026-11-19-six-sector-obstruction/), [part 6](2026-11-20-angular-doublet-test/), [part 7](2026-11-20-odd-angular-moment/).
- [Excess across energy scales](2026-12-15-weyl-excess.tex) — Integrated and sampled estimates restrict how often excess can occur. A single unresolved energy is enough for a violation. Keep the width of each averaging window in the conclusion. Data for [part 4](2026-11-20-detection-of-a-single-energy-excess/).

<a id="all-heat-flow"></a>

## Heat flow and averaged counts

- [Sharp gamma averages through shape six](2026-11-24-sharp-gamma-shape-six.tex) — Supplied commutator proof for arbitrary bounded open planar sets and an obstruction to the two-moment scalar method at unbounded shapes.
- [Brownian bridges and gamma bounds](2026-12-15-bridge-gamma-bounds.tex) — The shape $19/7$ estimate is the endpoint here. The lower shapes and overlap calculations supply its development and checks. The separate supplied shape-six argument still needs audit. Data for [part 1](2026-11-20-gaussian-return-and-gamma/), [part 2](2026-11-20-heat-loss-and-gamma-counts/), [part 3](2026-11-20-resolved-exit-times/).
- [What heat survival observations recover](2026-12-15-survival-observations.tex) — Common-time observations can miss weakly bound states. Keep the distinction between recovering a limiting density and controlling a finite-domain count at one energy.
- [Heat deficits and obstructions](2026-11-24-gamma-heat-deficit-obstructions.tex) — Convex-domain bridge concavity, an abstract obstruction to finite gamma bootstraps, and an exact dyadic refinement identity.

<a id="all-fourier-tests"></a>

## Fourier tests, momentum and translations

- [Scalar Fourier countermodel](2026-12-11-scalar-fourier-countermodel.tex) — Supplied: radial spectral weights with both Fourier moments, all nonnegative-shift resolvent caps, the full Doppler identity and finite wave speed still exceed the sharp count at energy two
- [Angular momentum tests and signed crossings](2026-12-15-angular-crossings.tex) — Simultaneous excess on prescribed rays can coexist with a total deficit. The sector and strip results specify what survives when the directions or the energy vary. Data for [part 2](2026-11-20-signed-momentum-crossings-in-a-sector/).
- [Translation frames and their obstructions](2026-12-15-translation-frames.tex) — Track whether the internal motions commute, whether the support is prescribed, and whether the estimate uses actual Dirichlet modes. Relaxing any of these changes the comparison.
- [Translations, diffraction and occupied density](2026-12-15-translations-and-diffraction.tex) — A surplus forces several kinds of translation loss. Compare the tests on the material with those on the occupied projector before using a condition on geometry alone.
- [Polynomial recovery obstruction and wavelength-scale probes](2026-11-24-polynomial-recovery-obstruction.tex) — A rank-proportional annular obstruction, including thin-passage dilution at fixed small Weyl surplus. Winding and four fixed plane waves recover the circular family.
- [Sign-line countermodel and scalar Bergman tail](2026-11-24-sign-line-and-scalar-tail.tex) — A replayed [cell certificate](2026-11-24-sign-line-and-scalar-tail/signline_certificate.py) for nontrivial sign holonomy, the conditional bounded-domain transfer and a separate scalar strip estimate. [Data folder](2026-11-24-sign-line-and-scalar-tail/)
- [2026-09-27-bergman-shadow-and-first-open-rank.tex](2026-09-27-bergman-shadow-and-first-open-rank.tex) — Bergman shadow law, an area-free sufficient criterion, and the first open rank ([data folder](2026-09-27-bergman-shadow-and-first-open-rank/))
- [2026-10-04-shadow-perforation-convex.tex](2026-10-04-shadow-perforation-convex.tex) — Square-plus-disks obstruction, convex tests and mass shifts ([data folder](2026-10-04-shadow-perforation-convex/))

<a id="all-localization"></a>

## Localization, projector density and spectral transport

- [Directions of the first eigenfunctions](2026-12-16-spectral-directions.tex) — Strict Pólya if the mean of the first k eigenvalues is at least 0.99999 λₖ, with a uniform fourth-root estimate as the relative gap tends to zero. [Data folder](2026-12-16-spectral-directions/)

- [Cutting a tree of slits](2026-12-16-cutting-a-tree.tex) — Using Tang–Wang, the upper counting error is O(k√(mA)) for m bounded complementary components at frequency k. Includes strict Pólya for concentrated clusters, an independent audit and a grid obstruction to charging the full trace dimension.
- [Localization and translated cuts](2026-12-15-cuts-and-localization.tex) — Use the rank truncation and localization bounds with their energy shifts. The tube and chord tests distinguish an actual cutting cost from a sufficient condition for a sharp count.
- [Transport of the occupied projector](2026-12-15-projector-transport.tex) — The sharp cap on model tiles gives a benchmark. In perforated domains, transport through a fixed distance can conceal the original counting problem. Data for [part 6](2026-11-20-renyi-effective-area/).
- [Green functions and exterior information](2026-12-15-green-function-tests.tex) — Compare recovery by exterior corrections and by missing-cell coordinates. Dropping the low modes in a signed resolvent can incur a logarithmic loss. Data for [part 1](2026-11-19-exterior-conditioning/).

<a id="all-domain-geometry"></a>

## Domain geometry, perforations and lattice models

- [Grids, corridors and small windows](2026-12-15-grids-and-assemblies.tex) — The isotropic grid proof uses the lattice tail in the next part. The corridor and window estimates have separate geometric hypotheses. Data for [part 1](2026-11-19-isotropic-square-grid/), [part 2](2026-11-19-isotropic-grid-lattice-tail/), [part 3](2026-11-19-four-way-square-networks/).
- [Drilling, pivotal sites and lattice limits](2026-12-15-drilling-and-lattice-counts.tex) — Separate the convergence of lattice counts from the cost of deleting material. Cluster endpoints, dilution and the scale of the deletion affect different estimates.
- [Limits of geometric data](2026-12-15-incomplete-geometric-data.tex) — Matching geometric observations can leave very different spectra. The fixed-domain constructions encode a problem over many energies. None of the comparisons alone gives a violating domain.
- [2026-09-04-note-21-wavelength-geometry-attempt.tex](2026-09-04-note-21-wavelength-geometry-attempt.tex) — Note 21. Outer-neighborhood counting and the exact near-minimizer criterion at wavelength scale

<a id="all-packing-and-area-profiles"></a>

## Spectral packing, overlaps and area profiles

- [Packing and overlap costs](2026-12-15-packing-and-overlap.tex) — Start with the linear overlap estimate. The earlier logarithmic bound supplies the odd-map construction, and the intersection bound uses a different spectral input. A linear error with a nonsharp coefficient still leaves the area conjecture open.
- [Area profiles and near extremizers](2026-12-15-area-profiles.tex) — The concave profile connects sharpness at a single material fraction to the unrestricted problem. The later tests constrain witnesses and limiting ensembles. They do not establish the sharp profile.
