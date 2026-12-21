# PDE

[Open Notebook](../README.md) · [Results index](../README.md#results-index) · [Research](research/) · [Naming and updates](../README.md#notebook-conventions)

## Reading map

Both notes isolate a mechanism in a proposed singularity construction and specify what remains to be checked in the full equation.

- [Inviscid surface quasi-geostrophic equation](research/2026-12-21-sqg-shear-cascade.tex) · The proposed loss of regularity on the two-torus involves a divergent time integral of the gradient norm while the transported scalar stays bounded. The note separates shear growth from the nonlinear estimates and states the scope of the Lean development.
- [Three-dimensional Euler](research/2026-12-21-euler-velocity-pulses.tex) · The preprint claims unbounded velocity near the origin from smooth compactly supported initial data. The two-layer calculation leaves the pressure, localization and iteration estimates as inputs.

## Adding a note

Link each source under its question and state the hypotheses and limitations. Follow the [notebook conventions](../AGENTS.md#adding-a-note).

## Building

Each note is self-contained. Compile from its own directory using the [TeX instructions](../BUILD.md).
