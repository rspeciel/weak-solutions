# Eigenalgebras

[Open Notebook](../README.md) · [Results index](../README.md#results-index) · [Research](research/) · [Naming and updates](../README.md#notebook-conventions)

## Start here

When do products of Laplace eigenfunctions have finite spectral support? The [overview](research/foundations/00-overview.tex) gives the flatness argument under a uniform bound. The [surface rigidity draft](research/product-complexity/eigenfunction-algebras-and-surface-rigidity.tex) treats the question without that bound. The other two topics concern [linear independence](#linear-independence-of-eigenfunction-products) and [bounded eigenfunctions](#bounded-eigenfunctions-and-strips).

## Reading map

### Eigenfunction products and geometry

Start with [Note 01](research/foundations/01-definitions.tex) for the definitions.
The notes use three different bounds on the number of terms in the
eigenbasis expansion of a product.

- In Notes 01–11, the flatness argument assumes **one bound for all pairs**.
  [Note 11](research/flatness/11-surfaces-independent-route.tex) gives an independent
  argument away from the spherical topologies. Its full surface corollary
  uses Note 08. See also
  [Greilhuber and Speciel, Theorem 2.2](https://arxiv.org/html/2611.03619v1).
- In [Note 16](research/product-complexity/16-row-finite-product-bases.tex), the bound may depend on the first factor.
  By Theorem 16.6 every orbit closure of the geodesic flow is a torus
  carrying a linear flow. The Berger spheres in Theorem 16.7 show that this
  product bound allows negative sectional curvature in some planes.
- In Notes 12–13, each product has a finite expansion, with no uniformity
  in either factor. These notes include conjectures and counterexamples.
  Under this hypothesis, Theorem D of the [research draft](research/product-complexity/eigenfunction-algebras-and-surface-rigidity.tex) claims that a closed connected surface has this property exactly when its Gaussian curvature is constant and nonnegative.

| Topic | Notes |
|---|---|
| Definitions, geodesic restrictions, sup bounds, analyticity and orbit closures | [01](research/foundations/01-definitions.tex), [02](research/foundations/02-geodesic-finite-rank.tex), [03](research/foundations/03-uniform-sup-bounds.tex), [04](research/foundations/04-analyticity-and-embeddings.tex), [05](research/foundations/05-toral-orbit-closures.tex) |
| The phase torus, two approaches to descent and the Killing frame | [06](research/flatness/06-phase-torus.tex), [07](research/flatness/07-descent.tex), [07W](research/flatness/07w-wavefront-descent.tex), [08](research/flatness/08-killing-frame-and-flatness.tex) |
| Flat examples, obstructions and the surface argument | [09](research/flatness/09-flat-manifolds.tex), [10](research/flatness/10-obstructions.tex), [11](research/flatness/11-surfaces-independent-route.tex) |
| Finite and row-finite products | [12](research/product-complexity/12-fpp-conjectures.tex), [13](research/product-complexity/13-fpp-counterexamples.tex), [16](research/product-complexity/16-row-finite-product-bases.tex) |
| Quantum ergodicity and product complexity | [14](research/product-complexity/14-quantum-ergodicity-and-product-complexity.tex), [15](research/product-complexity/15-directions.tex) |
| Geodesic orbits, balanced eigenspaces and analyticity | [17](research/spectral-characterizations/17-local-go-triple-products.tex), [18](research/spectral-characterizations/18-balanced-eigenspaces-homogeneity.tex), [19](research/spectral-characterizations/19-analytic-triple-products.tex) |

[From finite geodesic spectra to flatness](research/flatness/finite-geodesic-spectra.tex)
starts from a uniform bound on the number of frequencies along every
geodesic for a Laplace eigenbasis. This also covers uniform eigenspace width
in [Note 15](research/product-complexity/15-directions.tex). It remains open here
whether flatness follows when functions of uniformly bounded geodesic rank
merely span a dense subspace of $C(M)$. A separate
[assessment](research/foundations/2026-10-06-eigenfunction-preserving-deformations.md) studies metric
changes that preserve selected eigenfunctions.

For the application to quantum limits, see the [quantum unique ergodicity project](../QUE/README.md). Its [Note 15](../QUE/research/spectral-methods/15-triple-product-geometry.tex) summarizes geometric inputs. The two projects number their notes independently.

### Linear independence of eigenfunction products

The [construction problem and obstructions](research/linear-independence/eigenfunction-product-obstructions.tex)
concern linear independence of the unordered products of a complete real
eigenbasis, including products with the constant. The problem remains
open here for triaxial ellipsoids.

### Bounded eigenfunctions and strips

- [Gaussian beams on the round sphere](research/bounded-eigenfunctions/spherical-harmonics.tex)
  relates a construction of bounded spherical harmonics to strip occupancy.
- [Bourgain’s strip problem](research/bounded-eigenfunctions/bourgain-strips.tex)
  compares minimum width and maximal occupancy, and examines what second moments miss.
- [Counting sets with bounded strip occupancy](research/bounded-eigenfunctions/2026-12-18-counting-sets-with-bounded-strip-occupancy.tex)
  develops the angular exclusions in the strip problem above. For fixed $K$,
  the note gives an exponential upper bound on the number of subsets of the
  $N\times N$ grid with at most $K$ points in each strip of width $1/N$.
  Subexponential growth for every fixed $K$ would be equivalent to $B(N)\to\infty$.
- [The Motzkin–Schmidt strip conjecture](research/bounded-eigenfunctions/motzkin-schmidt.tex)
  has a proposed proof for three points. Even if verified, this would leave
  the cases of four or more points and the general occupancy question open.

## Adding a note

Link the source under its topic above. For the numbered series, update the table or companion discussion in [Overview 00](research/foundations/00-overview.tex). Specify whether the bound is uniform, depends on one factor or concerns a single product.

## Building

Compile each source from its own directory using the [TeX instructions](../BUILD.md). The overview covers Notes 01–19, including both approaches to descent. The notes on linear independence and bounded eigenfunctions are independent of that sequence.
