# Filling Area Conjecture

[Open Notebook](../../../README.md) · [Inverse Problems](../../README.md) · [Computations](computations/README.md)

## Start here

Suppose the boundary of a compact connected orientable Riemannian surface is parametrized by the unit circle. If distances through the surface are at least the corresponding circular distances, must the area be at least $2\pi$? The round hemisphere attains this value. The [project guide](00-project-guide.tex) leads to the disk proof and the constraints on a least-genus counterexample. For arbitrary topology, Note 03 gives the lower bound $14\zeta(3)/\pi$. [Note 25](25-signed-coarea-filling-area.tex) treats Elliott’s stronger 96-pair bound $(2395288871/3855931392)\pi^2$ and the extra computation it needs. The sharp bound remains open.

## Reading map

| Question | Notes |
|---|---|
| What follows from normalization, the quotient and surgery? | [00](00-project-guide.tex), [01](01-normalization-variation-and-surgery.tex), [02](02-antipodal-quotient-and-relative-systole.tex), [10](10-topology-replacement-and-surgery-profile.tex), [15](15-strict-collar-and-interface-metric-replacement.tex) |
| Which calibration and retraction estimates are sharp? | [03](03-fourier-and-hilbert-calibrations.tex), [04](04-abel-visual-identity-and-multiplicity.tex), [05](05-visual-order-handle-detection-and-least-genus.tex), [06](06-antipodal-projection-and-slack.tex), [07](07-radial-abel-functional-calculus.tex), [12](12-radial-certificate-convex-separation.tex), [13](13-harmonic-retraction-moment-corrections-and-slack-cores.tex), [16](16-zuest-form-and-realizable-jets.tex) |
| How does the Crofton approach fail for a fixed lift? | [11](11-relative-pu-occupation-and-monodromy.tex), [14](14-equivariant-crofton-selection-wave-trace-and-crosscap-pde.tex), [17](17-fractional-crofton-compactness-and-canonical-map.tex), [18](18-conformal-compactness-extremal-webs-and-wall-intersection.tex), [19](19-cross-route-synthesis-and-breakthrough-ledger.tex), [20](20-sharp-graph-crofton-attempt-and-fixed-lift-obstruction.tex) |
| Which open approaches and computations have been tested? | [08](08-open-routes-obstructions-and-stress-tests.tex), [09](09-computational-models-audit.tex) |
| What can heat traces, boundary markings or distance profiles detect? | [21](21-equivariant-heat-trace-filling-area-handoff.tex), [22](22-uniform-heat-trace-extremal-length.tex), [23](23-marked-fillings-finsler-variation.tex), [24](24-distance-profiles-lorentz-schur.tex) |
| How much do finitely many antipodal distances force? | [25 · Signed coarea](25-signed-coarea-filling-area.tex) separates the 24-pair Lean theorem from the 96-pair computation and extends the boundary profiles by infima. |

### Which estimates survive?

- **Slack and surgery.** Notes 13 and 15 give smooth levels carrying the topology after a strict collar perturbation. Their depth can shrink with the perturbation.
- **Crofton selection.** Note 17 proves duality and attainment for each fixed smooth equivariant degree-one map. Note 20 rules out its fixed radial lift even on the hemisphere. A square-root graph restores equality on that model. The sharp bound for its essential arcs remains open under the positive-deficit hypothesis.
- **Wall mergers.** Note 20 constructs a hull of positive symplectic rank. Its boundary cost is still uncontrolled. The [cut-gluing and cancellation example](2026-10-06-cut-gluing-and-cancellation.md) shows why two local area budgets can fail after gluing.
- **Heat traces.** Note 22 controls concentration within each fixed conformal class. A sharp higher-genus extremal-length inequality is still missing.
- **Marked fillings and profiles.** Note 23 gives a conditional Finsler minimality result. Note 24 gives a third-harmonic obstruction to a global area estimate for the Lorentzian retraction.

The [corrections](argument-audit.md) explain which hypotheses matter when using the earlier arguments.

## Adding a note

Link the note above and update the [project guide](00-project-guide.tex) for a new numbered entry. Record corrections in the [argument audit](argument-audit.md) and changes to the numerical models in the [computations guide](computations/README.md).

## Building

Each numbered file in this directory is a standalone TeX document. See the [TeX instructions](../../../BUILD.md).

The [computations guide](computations/README.md) gives the test commands. [Note 09](09-computational-models-audit.tex) explains how two stopping rules failed under rescaling and how the corrected solver checks feasibility and optimality. The estimates concern the finite graph only.
