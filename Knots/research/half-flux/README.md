# Spectral geometry of round double branched covers

[Open Notebook](../../../README.md) · [Knots](../../README.md)

## Start here

At half flux ($\theta=\pi$), the Aharonov–Bohm operator on the complement of a knot is
the odd Laplacian on its round double branched cover. The even spectrum
is the ordinary round spectrum of $S^3$. The manuscripts here study the
odd spectrum in one metric, its variation over the Möbius orbit, and
the additional information carried by eigenfunctions.
[Current Aharonov–Bohm program](../variable-flux/aharonov-bohm-knot-research-program.tex)

## Reading map

### Möbius optimization

For the definitions of $\Lambda_j(K)$ and $L_j(K)$, see the
[Knots overview](../../README.md).

- [Section 7 of the branched-cover manuscript](branched-cover-spectral-geometry.tex) computes the unknot benchmark at every index by mixed-boundary comparison. It also treats two-strand limits, flattenings, thin $(2,q)$ knots and the shifted relative zeta determinant. Whether round circles are extremal for this determinant remains open.
- [Uniform Möbius gap](conformal-spectrum/uniform-mobius-gap.tex) proves the first-entry gap for nontrivial knots via a spanning disk. The [knot group argument](conformal-spectrum/knot-group-argument.tex) gives a different proof of the geometric step and an alternative justification of the frequency bound.
- [Gap for links](conformal-spectrum/uniform-mobius-gap-links.tex) treats every non-unlink with a constant independent of the number of components. Its last section relates the spectral gap to Möbius energy.
- Separated local surgeries give the connected-sum upper bound. Thin ribbons about trivalent spines give a common limiting sequence of competitors for every knot type. Whether these competitors minimize is open. [Connected sums and screening](conformal-spectrum/conformal-spectra-connected-sums.tex)
- Planar sections give a Crofton formula for total curvature. Recovering Fáry–Milnor from the original spectral multiplicity locus remains open. [Fáry–Milnor manuscript](conformal-spectrum/fary-milnor-spectral.tex)

### The inverse problem for one spectrum

See also the [inverse problems guide](../../../Inverse%20Problems/README.md) for the distinction between eigenvalues and additional eigenfunction data.

Can a knotted and an unknotted embedding have the same full scalar spectrum? The synthesis treats local heat invariants, great-circle linking, Brownian loops and reconstruction from conformal data. The handoff gives the spanning-disk obstruction and isolates the missing odd wave-trace calculation for a binormal chord. [Synthesis](branched-cover-spectral-geometry.tex) · [Unknot and diffraction handoff](spectral-unknot-criterion-handoff.tex)

| Manuscripts | Contribution |
|---|---|
| [Heat trace and bending energy](scalar-spectrum/bending-energy-heat-trace.tex) | The length and bending energy yield a sufficient unknot test. |
| [Spectral density](scalar-spectrum/spectral-density-knot-types.tex) · [Finite prescription](scalar-spectrum/finite-spectral-prescription-for-knots.tex) | Every type approximates any realized spectrum coordinatewise. For each fixed $N$, all types also realize a common open set of first $N$ odd eigenvalues. |
| [Spectral obstructions](scalar-spectrum/branched-cover-spectral-obstructions.tex) · [Isospectral pairs](scalar-spectrum/hearing-the-unknot-isospectral-pairs.tex) | Examples match short-time wave traces across knot types. The pairs manuscript gives a mixed-boundary transplantation criterion for full isospectrality. |
| [Spectral compactness](scalar-spectrum/spectral-compactness.tex) | Each exact isospectral class contains finitely many knot types. The proof uses resolvent estimates and curvature interpolation. The note also gives a finite reduction for a fixed target spectrum. |

### Eigenfunctions and spanning surfaces

- Indexed triple products recover the topology of the completed cover. Marked spherical data yield stronger reconstruction results. [Triple products](eigenfunction-data/triple-products-branched-covers.tex)
- The first odd eigenvalue minimizes Dirichlet ground energy over trivializing cuts. Every Seifert-surface isotopy class occurs as a regular first odd cut for some embedding of its boundary. Even an unknot can have a positive-genus minimizing cut. [Spectral Plateau principle](eigenfunction-data/spectral-plateau-regularity.tex) · [Seifert-surface realization](eigenfunction-data/seifert-surface-realization.tex)
- The nodal program treats higher partitions and open books. The Smith manuscript studies nodal spheres for smooth invariant metrics. [Nodal cuts and open books](eigenfunction-data/spectral-knot-program.tex) · [Smith rigidity](eigenfunction-data/spectral-smith-rigidity.tex)

## Adding a note

Choose the topic by whether the data are optimized spectra, a single spectrum or eigenfunctions. Link the source above. Update the [Knots guide](../../README.md) if the result changes a half-flux benchmark.

## Building

Compile each source from its own directory using the [TeX instructions](../../../BUILD.md). The companion references use paths relative to that directory.
