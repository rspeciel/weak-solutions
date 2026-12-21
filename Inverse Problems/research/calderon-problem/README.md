# Calderón Problem

[Open Notebook](../../../README.md) · [Inverse Problems](../../README.md)

## Start here

Start with [foundations](01-foundations.tex) for the weak Dirichlet-to-Neumann map and the gauge freedom. The [research priorities](08-research-priorities.tex) set out what would advance the smooth anisotropic and conformal problems. The status in Notes 02–13 is historical. [Note 14](14-one-patch-and-pathwise-rigidity.tex) uses a later same-patch theorem on a fixed smooth manifold. Its analytic proof is an external input.

## Reading map

| Note | Subject | Status |
|---|---|---|
| [01 · Foundations](01-foundations.tex) | Direct problem, weak DN map, Alessandrini identity, Liouville reduction, anisotropic gauge | Background and established identities |
| [02 · Known results](02-known-results.tex) | Full and partial data, stability, and open cases | August 2026 survey. See [14](14-one-patch-and-pathwise-rigidity.tex) for the withdrawals and the separate smooth metric theorem. |
| [03 · Smooth anisotropic case](03-smooth-anisotropic-proof-program.tex) | Positive smooth anisotropic program: DN flow, collar recovery, interface transfer, Poisson globalization | Historical proof program. See Note 14 for the fixed-manifold result. |
| [04 · Conformal uniqueness](04-conformal-uniqueness-program.tex) | Exact conformal reduction, sign identity, monotonicity results, product-span and Runge routes, virtual measurements | Direct arguments for subclasses. See Note 14 for the smooth metric route. |
| [05 · Counterexamples](05-counterexample-program.tex) | Invisible-potential, nonlinear compatibility, frequency-lift, and cloak-correction routes | Counterexample program; no counterexample claimed |
| [06 · Ball rigidity](06-ball-rigidity-program.tex) | Exact ball DN problem, Euclidean reduction, Poisson and harmonic-polynomial routes, Ricci-nonnegative theorem | Main ball program |
| [07 · Dynamics](07-egorov-and-dynamics.tex) | Phase rigidity, static versus hyperbolic DN, return symbols, neighboring dynamical applications | Microlocal side program |
| [08 · Research priorities](08-research-priorities.tex) | Open estimates and tests across Notes 03–13 | Guide to the proof and counterexample approaches |
| [09 · Hodge argument](09-hodge-ball-dn-rigidity-attempt.tex) | Three-dimensional Hodge/cofactor reduction on a ball with a Euclidean collar; obstruction to positive first-order harmonic-polynomial calibration | Conditional rigidity; reverse cofactor-energy inequality unresolved |
| [10 · Positive defects](10-conformal-calderon-positive-defects.tex) | Finite harmonic-frame defect, missing interior moment, and strict harmonic-compression positivity | Positive-defect identities and obstructions; unrestricted conformal uniqueness unresolved |
| [11 · Non-CTA routes](11-noncta-research-routes.tex) | Generic-background finite-dimensional recovery, balanced Hermitian harmonic products, and a localized logarithmic-moment estimate | AI-assisted deductions with distinct scope restrictions; independent human verification and priority unconfirmed |
| [12 · Nilmanifold search](12-nilmanifold-counterexample-search.tex) | Exact full-DN search on a fixed punctured Heisenberg nilmanifold, conformal conversion, harmonic-product and Green-kernel equations, and nonlinear compatibility | Note 14 excludes the proposed potential under its external input. The linearized question remains open. |
| [13 · DtN-preserving deformations](13-dtn-preserving-spectral-invariants.tex) | Smooth paths of metrics with fixed DN map and stationarity of the Dirichlet determinant | Both follow under the hypotheses of Note 14. |
| [14 · One patch and paths](14-one-patch-and-pathwise-rigidity.tex) | Smooth scalar metrics on a fixed manifold in dimension at least three | Deductions for Notes 12 and 13. The bundle extension has separate hypotheses and verification limits. |
| [15 · Noncritical solutions](15-noncritical-p-calderon.tex) | Nonlinear data on bordered surfaces and positive scalar weights in Euclidean domains | Finitely many response germs still entail infinitely many measurements. |
| [16 · Half-Hölder conductivities](16-half-holder-conductivity.tex) | Scalar full data in three dimensions | The reported supremum-norm stability exponent at the endpoint is strictly below $1/4$. |

### Which hypotheses matter?

- **Ball rigidity.** Note 06 proves rigidity with nonnegative Ricci curvature. Note 09 takes a different approach in dimension three with a Euclidean collar. Vanishing of its co-closed defects would imply rigidity. The needed reverse cofactor-energy estimate is open. The [Steklov ball results](../steklov-spectrum-and-dtn-operators/README.md) concern Euclidean domains, while the DN problem here allows Riemannian fillings.
- **Conformal factors.** Read Notes 04 and 10 together. The selected finite probes in Note 10 do not determine the required interior moment. On the normalized full-DN fiber the proposed moment bound is equivalent to uniqueness. Note 11 treats a finite-dimensional prior, special complex geometry and an extra logarithmic-moment condition in separate arguments.
- **Nonuniqueness.** Notes 05 and 12 distinguish a linearized kernel from an exact example. The nilmanifold search requires a smooth real nonzero potential supported in the interior, a coercive Dirichlet operator and equality of the full zero-frequency DN maps under the fixed boundary identification.
- **Deformations.** Read Note 13 with Notes 03 and 14. The deformation question asks for boundary-fixing diffeomorphisms varying smoothly along the path and starting at the identity.

## Adding a note

Add a row above with the measurements, hypotheses and status. Update [Note 08](08-research-priorities.tex) if the new argument changes a research priority.

## Building

The numbered files compile independently. Compile from this directory following the [TeX instructions](../../../BUILD.md).
