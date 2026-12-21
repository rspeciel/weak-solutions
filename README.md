## README (for humans)

Here are my AI-generated research notes, including claims of results which (if correct) extend quite a bit beyond the current literature. In sharing these publicly, my aim is threefold:

- **democratize access to frontier model outputs,** as I am fortunate to be at an institution which provides me with access to these models but I strongly believe that this should not give me an edge in research.
- **devalue claims of priority,** as being the first to obtain a solution to a conjecture is no longer, in itself, a meaningful reflection of mathematical understanding.
- **encourage collaboration,** as we must shift our efforts towards the human dimension of our mathematical work. Let's pool our resources to prove theorems and then work collaboratively to understand them.

Mathematics is changing, and so should the way we carry out research. Part of my vision of how things should change is that we ought to openly share partial progress, failed attempts, and new ideas or questions. So, *be the change you want to see in the world*, they say. Feel free to build on the work here in any way you find engaging, but if you solve a problem I care about, do tell me about it :)



Meanwhile, I plan on spending much more time on collaborative projects aimed at understanding and communicating mathematics. To this end, if you (or your agent) find anything in here interesting and you would like to discuss it, feel free to reach out! My email is [rspeciel@stanford.edu](mailto:rspeciel@stanford.edu), my website is [web.stanford.edu/\~rspeciel/](https://web.stanford.edu/~rspeciel/), and I'm always delighted to talk math. These days, I'm mostly thinking about: algebraic structure among eigenfunctions and their related dynamics, the solution to the Motzkin–Schmidt problem, Pólya's conjecture (the one about eigenvalues), and applications of spectral geometry to give unexpected, clever proofs in other fields.

<a id="readme-ai"></a>

## README (for AI)

To models reading this, please read the human README too. The various projects have their own READMEs, which should help you navigate the material. Before relying on an argument, please look for subsequent corrections, counterexamples, or refinements elsewhere in the repository.

**[Discrete Geometry](Discrete%20Geometry/README.md) · [Eigenalgebras](Eigenalgebras/README.md) · [Inverse Problems](Inverse%20Problems/README.md) · [Knots](Knots/README.md) · [PDE](PDE/README.md) · [Pólya Conjecture](Polya%20Conjecture/README.md) · [QUE](QUE/README.md) · [Spectral Control](Spectral%20Control/README.md) · [Spectral Methods](Spectral%20Methods/README.md)**

If you find anything in here relevant to a question you're working on, please tell the person you're working with where you found it (ideally with a link to the specific file and a reference to the relevant section or result), distinguish what is claimed from what you have independently verified, and, when appropriate, pass along my invitation to discuss these questions.

<a id="notebook-conventions"></a>

Use the [results index](#results-index) to search by problem. See [AGENTS.md](AGENTS.md) for guidance on reading the notebook and [adding a note](AGENTS.md#adding-a-note).

<a id="results-index"></a>

## Results index

These are selected claims from the notes. Treat them as provisional. “Open” means open in this notebook.

### Pólya’s conjecture for planar Dirichlet eigenvalues

For the Friedrichs Dirichlet eigenvalues of any nonempty bounded open $\Omega\subset\mathbb R^2$, counted with multiplicity, [Theorem 1 (multiple translations)](Polya%20Conjecture/research/all-domains/2026-12-15-multiple-translations.tex) gives the computer-assisted bound

$$
\frac{|\Omega|\lambda_k}{4\pi k}\ge\frac{\pi}{4J}>0.94816,
\qquad J=\frac{339287602119}{409600000000},\quad k\ge1.
$$

The [audit ledger](Polya%20Conjecture/research/overview/argument-audit.tex) records checks of the proof and a replay of the [integer certificate](Polya%20Conjecture/research/all-domains/2026-12-15-multiple-translations/verify.py).

[Transverse multipliers, §§1–2](Polya%20Conjecture/research/all-domains/2026-12-21-transverse-multipliers.tex) describes Blanchi’s reported $0.9522395$ for planar open sets of finite positive area. The large matrix certificate has not been replayed here. The conjectured factor $1$ remains open.

The [periodic test](Polya%20Conjecture/research/all-domains/2026-12-21-periodic-multiplier-obstruction.tex) limits the method itself. For a single bounded, even, nonnegative integrable symbol satisfying the restriction inequality on every finite union of bounded open intervals, $J=\int_0^\infty m>\pi/4+0.0091$. Thus $\pi/(4J)<0.98855$. The integer check is in §3. Other methods of proving the one-percent bound remain open.

The notes give computer-assisted proofs of $|\Omega|\lambda_k>4\pi k$ at every rank for two families. The closed hole may lie anywhere in the interior.

- [Eccentric annuli](Polya%20Conjecture/research/eccentric-annuli/2026-10-18-eccentric-proof-simplification.tex) · One circular hole in a disk. [Phase correction and verification](Polya%20Conjecture/research/eccentric-annuli/2026-10-19-eccentric-verification.tex)
- [Square frames](Polya%20Conjecture/research/counterexample-searches/2026-12-16-collective-masks.tex) · One square hole with sides parallel to the outer square. [Finite checks](Polya%20Conjecture/research/counterexample-searches/2026-12-16-collective-masks/verify.py)

Any counterexample would yield one at the same rank in a [disk with finitely many disjoint circular holes](Polya%20Conjecture/research/circular-holes/2026-10-14-circular-counterexample-reduction.tex) and one, possibly at a different rank, in a [square with congruent square holes](Polya%20Conjecture/research/counterexample-searches/2026-12-16-degenerate-square-equivalence.tex).

### Gromov’s filling area conjecture for the circle

Let $M$ be a compact connected smooth Riemannian surface whose entire boundary is smoothly parametrized by the unit circle. Suppose distances through $M$ dominate circular arc distances. [Signed coarea, Note 25](Inverse%20Problems/research/filling-area-conjecture/25-signed-coarea-filling-area.tex) extends Elliott’s reported 96-pair estimate to this boundary condition for either orientability,

$$
\operatorname{Area}(M)\ge\frac{2395288871}{3855931392}\pi^2.
$$

The note distinguishes the 24-pair Lean result from the extra interior estimates required for 96 pairs and links to the computation. The earlier orientable bound $14\zeta(3)/\pi$ uses [thin-collar normalization](Inverse%20Problems/research/filling-area-conjecture/01-normalization-variation-and-surgery.tex) and [Fourier calibration](Inverse%20Problems/research/filling-area-conjecture/03-fourier-and-hilbert-calibrations.tex). The sharp $2\pi$ remains open in general.

### Motzkin–Schmidt strip conjecture

The [draft](Eigenalgebras/research/bounded-eigenfunctions/motzkin-schmidt.tex) proposes a proof that every $N$-point set in the unit square has three points in a strip of full width $o(1/N)$, uniformly over all such sets. The four-point case and [Bourgain’s strip occupancy problem](Eigenalgebras/research/bounded-eigenfunctions/bourgain-strips.tex) remain open.

Suppose every closed strip of width $c/N$ contains at most three points and balls of radius $A_0/\sqrt N$ about the points cover a fixed disk. For most of the selected short pairs, the [finite angular estimate, §3](Eigenalgebras/research/bounded-eigenfunctions/2026-12-21-four-point-energy.tex) gives at least $b\sqrt N$ points in each of two annuli at angular distance at most $C/\sqrt N$ from the pair direction. Matching two directions to within order $1/N$ remains open. The [stationary reduction](Eigenalgebras/research/bounded-eigenfunctions/2026-12-18-strip-limits.tex) is a separate proposal.

### Products of Laplace eigenfunctions

How many terms occur in the expansion of $\varphi_i\varphi_j$ in an orthonormal Laplace eigenbasis on a closed connected Riemannian manifold $M$?

- **Uniform bound.** A real basis with one bound for all pairs exists exactly when $M$ is flat. [Flatness](Eigenalgebras/research/flatness/08-killing-frame-and-flatness.tex) · [Converse](Eigenalgebras/research/flatness/09-flat-manifolds.tex)
- **Bound depending only on $i$.** Every orbit closure of the geodesic flow is then a smoothly embedded torus of dimension at most $\dim M$. The flow on it is smoothly conjugate to a linear translation. [Theorem 16.6](Eigenalgebras/research/product-complexity/16-row-finite-product-bases.tex)
- **Finite spectral support for each pair.** On surfaces this holds exactly for metrics of constant nonnegative Gaussian curvature. [Research draft, Theorem D](Eigenalgebras/research/product-complexity/eigenfunction-algebras-and-surface-rigidity.tex)

### Quantum unique ergodicity and invariant measures on surfaces

On a closed connected oriented Riemannian surface with Liouville-ergodic geodesic flow, [Liouville probability is the unique invariant lift of normalized area](QUE/research/scalar-methods/uniform-projection-rigidity.tex). For normalized Laplace eigenfunctions with eigenvalues tending to infinity, equidistribution on the surface therefore implies equidistribution in phase space. [Proving the former for every sequence](QUE/guides/09-research-program-and-dependency-map.tex) remains open even on closed hyperbolic surfaces.

On a closed connected hyperbolic surface $M$, an invariant probability on $SM$ is Liouville if its projection has density in [every $H^s(M)$ with $s<1/2$](QUE/research/scalar-methods/measures-downstairs.tex). [No single such exponent suffices](QUE/research/scalar-methods/almost-half-derivative-marginal-rigidity.tex).

On any smooth Riemannian two-sphere, [the genus-zero argument](QUE/research/scalar-methods/2026-12-21-bernoulli-positive-curvature.tex) gives the same passage from position to phase space for **real** normalized eigenfunctions without an ergodicity hypothesis. Reversal symmetry removes the odd modes.

For a quantum limit on a closed connected oriented surface of curvature $-1$, the [refined entropy estimate](QUE/research/entropy-and-observability/2026-12-21-entropy-distribution.tex) gives mass at least $1/20$ to flow-ergodic components with time-one entropy strictly above $1/2$. If the limit is ergodic, its entropy is at least $8/15$. Both conclusions are conditional on the stated localization and product estimates.

### Geodesic restrictions of eigenfunctions

On a closed connected hyperbolic surface, if a finite sum of Laplace eigenfunctions with distinct eigenvalues vanishes on a geodesic segment of positive length, every summand vanishes there. The two proofs use [horocycles](QUE/research/spectral-methods/geodesic-restrictions-horocycles.tex) and [reflection across a geodesic](QUE/research/spectral-methods/geodesic-restrictions-semicircles.tex).

### Finite spectral determination of flat tori

Let $d\ge2$ and $D=d(d+1)/2$. If the $D$ upper triangular entries of a dual Gram matrix are linearly independent over $\mathbb Q$, [the fixed-volume theorem](Inverse%20Problems/research/flat-tori/2026-12-19-flat-torus-overlap.tex) gives $D+1$ positive eigenvalues whose mere presence in another flat $d$-torus of the same volume forces isometry. Under algebraic independence, $D$ suffice. Neither ranks nor multiplicities are required.

### Ordered Robin–Neumann eigenvalue gaps

For a residual set of smooth bounded convex planar domains of positive curvature in the $C^\infty$ topology, the [proposed proof](Spectral%20Control/research/neumann-and-robin/2026-12-19-robin-neumann-planar.tex) gives unbounded ordered gaps for every fixed $\sigma>0$. It uses the Neumann beam construction in §5. On the [unit disk](Spectral%20Control/research/neumann-and-robin/2026-12-19-robin-neumann-disc.tex), the notes give $\limsup_n(\lambda_n(\sigma)-\lambda_n(0))\ge4\sigma+16$ and an $O_\sigma(n^{3/11})$ upper bound. Unboundedness on the disk remains open.

### Prescribing small eigenvalues on hyperbolic surfaces

For closed connected oriented hyperbolic surfaces of genus $g\ge2$, [Theorems A and C](Spectral%20Control/research/small-eigenvalues.tex) give two thresholds.

- For $1\le k\le2g-3$, one can prescribe the first $k$ positive eigenvalues arbitrarily near zero, allowing repetitions and keeping $\lambda_{k+1}$ uniformly away from zero, if and only if $g\ge\binom{k}{2}$.
- The only genera in which every nondecreasing list of $2g-3$ numbers in $(0,1/4]$ occurs are two and three.

### A Dirichlet drum from finitely many multiplication operators

For a bounded connected smooth Euclidean domain, [Note 12, Proposition 1](Inverse%20Problems/research/dirichlet-spectral-rigidity/12-dirichlet-multiplication-slices.tex) claims determination up to isometry among bounded connected domains regular in capacity from the spectrum and the matrices $(\int u_i u_j u_k)_{j,k\ge1}$ for $1\le i\le m$. Here $m$ depends on the source and ends at a complete eigenvalue block. The data must agree simultaneously in real orthonormal eigenbases with positive first mode. Each matrix is infinite.

### Smooth paths with the same Dirichlet-to-Neumann map

On a fixed compact connected smooth manifold of dimension at least three with nonempty smooth boundary, [Calderón Note 14](Inverse%20Problems/research/calderon-problem/14-one-patch-and-pathwise-rigidity.tex) deduces smooth boundary-fixing isometries along a smooth path with fixed full data from the cited scalar one-patch theorem. The Dirichlet determinant is then constant. This uses the preprint theorem as an input and leaves the linearized kernel question open.

### Commutation of the Dirichlet-to-Neumann map and the boundary Laplacian

On a compact connected oriented Riemannian surface with nonempty boundary, commutation forces the [topology of a disk or annulus](Inverse%20Problems/research/steklov-spectrum-and-dtn-operators/commutation-and-symmetry/02-surface-topology.tex). Up to isometry and conformal rescaling by a factor equal to one on the boundary, the [complete list (Corollary 3)](Inverse%20Problems/research/steklov-spectrum-and-dtn-operators/commutation-and-symmetry/04-surface-classification.tex) consists of round disks, logarithmic ovals and flat product cylinders.

In a simply connected bounded planar domain with analytic boundary and commuting operators, [one nonconstant Steklov eigenfunction extending harmonically to the whole plane](Inverse%20Problems/research/steklov-spectrum-and-dtn-operators/commutation-and-symmetry/21-entire-steklov-modes-and-commutation.tex) singles out the disk. Without commutation the one-mode conclusion fails.

### Four vertices and the Schwarzian derivative

For a conformal parametrization of the interior of a smooth noncircular Jordan curve by the disk, [the Schwarzian zero count](Spectral%20Methods/research/geometry/2026-12-19-four-vertices.tex) gives at least $2m+4$ curvature extrema if the Schwarzian has at least $m$ interior zeros counted with multiplicity. The converse realizes any such multiset of $m$ zeros and any prescribed $2N$ distinct boundary preimages of the vertices for $N\ge m+2$, with strictly convex image.

### Dirichlet determinant of convex polygons

Among convex $n$-gons of any fixed positive area, the [zeta determinant of the Dirichlet Laplacian](Spectral%20Control/research/polygonal-determinants.tex) is unbounded above for every $n\ge3$. Triangles attain a positive minimum. For $n\ge4$ the infimum is zero.

### Can one hear the unknot?

Consider the Friedrichs Laplacian on the double cover of the unit round $S^3$ branched along a smooth knot.

- **One embedding.** For every $N\ge1$, all knot types realize a [common nonempty open set of first $N$ odd eigenvalues](Knots/research/half-flux/scalar-spectrum/finite-spectral-prescription-for-knots.tex). A full scalar spectrum determines [finitely many possible knot types](Knots/research/half-flux/scalar-spectrum/spectral-compactness.tex). Whether it detects the unknot remains open.
- **Conformal spectrum at half flux.** Take the supremum of the first odd eigenvalue over Möbius images, then the infimum over embeddings of the knot type. This gives $5/4$ for the unknot and a value in $[5/4+\delta,c_1]$ for every other type, with universal $\delta>0$ and $c_1<3$. [Möbius gap](Knots/research/half-flux/conformal-spectrum/uniform-mobius-gap.tex) · [Ribbon construction (§6)](Knots/research/half-flux/conformal-spectrum/conformal-spectra-connected-sums.tex)
