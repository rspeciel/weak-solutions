# OpenAI release connections to the filling area problem

6 October 2026. The release supplies useful cut bookkeeping and a scalar cancellation identity, but no identified theorem gives the sharp area budget missing from this project. The most concrete new conclusion of this review is negative: exact gluing of dominated cut metrics does not imply the required quadratic boundary-cap estimate, even for two elementary planar packets. A continuation should target the additional Riemannian incidence information, rather than import the graph embedding theorem wholesale.

The primary sources below are the OpenAI manuscripts at [release snapshot adc7f124](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a), whose repository records varying verification stages. Their headline results are treated as manuscript claims. The elementary gluing obstruction and the scalar cancellation calculation discussed here were checked directly; the full headline proofs were not audited. This note does not change the status of the filling area conjecture.

## The estimate an imported method must prove

Under the normalization of [Note 20](20-sharp-graph-crofton-attempt-and-fixed-lift-obstruction.tex), the boundary is the circle of length $2\pi$, its distances agree with intrinsic distances in the filling, and the desired area is $2\pi$. For a hypothetical least-genus counterexample with area $2\pi-\delta$, the committed route requires a single topology-carrying hull. Its annular data must satisfy

$$
\sum_i\frac{D_iV_i}{T_i^2}
 \le 2\pi\bigl(\operatorname{Area}(K)+\delta\bigr),
 \qquad
 \int_K(W-1)\,dA\ge \delta/2.
$$

These are the area-tracking single-hull criterion, labels `cond:area-tracking-hull` and `eq:area-tracking-budget`. Here the signed net excess matters: its positive part can have much larger mass. Qualitative positive symplectic rank and a connected carrier are already available in the local argument. Neither is the missing estimate.

For packet mergers, define

$$
\operatorname{cap}(H)=\frac1{2\pi}\sum_{\gamma\subset\partial H}
 \operatorname{Length}(\gamma)^2,
 \qquad S(H)=\operatorname{cap}(H)-\operatorname{Area}(H).
$$

The local route asks for neutral packets with $S(H_j)\le2e_j$, preservation of $\sum e_j=\delta/2$, and enough cap saving when they are combined. This is a quadratic length estimate, not merely a Lipschitz extension problem.

## Exact cut gluing and its sharp limitation

Family 089, [Planar Graph Metrics Embed into L1 with Constant Distortion](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Planar-Graph-Metrics-Embed-into-L1-with-Constant-Distortion-September-23-2026/paper.pdf), contains a more relevant local mechanism than its headline theorem. In **Lemmas 3.1 and 3.2 and Section 3.2**, every point receives a measurable set in one common label space. Sets grow along vertical columns and agree exactly at switches. Within a common chart,

$$
\mu(A_v\mathbin\triangle A_w)
 =\max\{|h(v)-h(w)|,\kappa|P(v)-P(w)|\}.
$$

The identity follows by averaging $|\Delta h\pm\kappa\Delta P|$. If $\kappa\operatorname{Lip}_{\rm vert}P<1$, nesting preserves the exact vertical cost. Splitting each active label into connected components can increase separation while keeping the resulting $L_1$ pseudometric dominated by path distance with constant one. The proof works because a vertical segment changes activity at most once and an active switch never changes its component coordinate.

This suggests preserving common labels through Maxwell junctions and postponing component refinement until all local updates are finished. It could prevent artificial losses caused by relabeling the same wall independently on adjacent patches. It does not itself preserve the signed Abel charge: the fair sign in the chart formula is an auxiliary label variable, not the sign of $W-1$.

**Checked two-packet obstruction.** Take two Euclidean isosceles triangles on opposite sides of a common base of length $s$, with the two other sides of each triangle having total length one. Thus each of those sides has length $1/2$, and $0<s<1$. They are planar, topologically neutral packets. The separate boundary lengths are $1+s$; after gluing, the exterior boundary has length two. Areas add, so

$$
S(H_1)+S(H_2)-S(H_1\cup H_2)
 =\frac{2(1+s)^2-4}{2\pi}
 =\frac{s(2+s)-1}{\pi}.
$$

For $s<\sqrt2-1$, the merger **increases** the surplus. At $s=1/10$, the increase is $79/(100\pi)$. Each triangle has area $s\sqrt{1-s^2}/4$; at this value of $s$, its surplus is positive. Choosing abstract packet charges $e_j=S(H_j)/2$ saturates both local packet bounds, yet the merged packet violates $S(H_1\cup H_2)\le2(e_1+e_2)$. Small rounding of the corners preserves the strict failure.

The interface graph is planar. Existence of the dominated cut construction therefore cannot impose the missing shared-corridor inequality

$$
s(a+b+s)\ge ab
$$

from Note 20: it already fails for $a=b=1$ above. These assigned charges need not arise from a Riemannian minimizing fan. The example refutes the abstract implication from local surplus bounds and exact cut gluing to the sharp budget; it is not a filling counterexample or a refutation of the intended Maxwell theorem.

**Decision.** Retain common-label gluing as an implementation device. Before developing a multiscale construction, prove that actual distance fans exclude the short-shared-corridor configuration, or supply compensating charge or cap savings elsewhere. Constant distortion, planarity and exact agreement at switches cannot replace that extra assertion. Moreover, a wall graph on the original positive-genus surface need not be planar before surgery.

## Jacobi cancellation and the missing endpoint structure

Family 344, [The metric Blaschke theorem](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-metric-Blaschke-theorem-September-23-2026/paper.pdf), **Lemma 4.1**, presents a useful logarithmic form of Kazdan's scalar cancellation. Let

$$
p_0(t)=\frac{(\pi/b)^2}{\sin^2(\pi t/b)},\qquad
 g=\log(p/p_0),\qquad
 d\nu_{xy}=\frac{p_0(t)\,dt}{\int_x^y p_0}.
$$

For continuous positive $p$, bounded $g$, and nonnegative measurable $W$ with $W(b-z)=W(z)$ and $W(z)/\sin(\pi z/b)$ essentially bounded, the identity is

$$
\begin{aligned}
 &\int_{x<y}W(y-x)
 \left[\log\frac{\int_x^y p}{\int_x^y p_0}
       -\frac{g(x)+g(y)}2\right]dx\,dy\\
 &=\int_{x<y}W(y-x)
 \left[\log\int e^g\,d\nu_{xy}-\int g\,d\nu_{xy}\right]dx\,dy\ge0.
\end{aligned}
$$

Fubini and the reflection symmetry give equal coefficients for the linear interval-average and endpoint terms; Jensen gives the sign. This short calculation checks independently of the claimed Blaschke classification. The source explicitly attributes the underlying mechanism to Kazdan, so it should not be described as a new surface rigidity theorem.

The conceptual connection is to Note 20's endpoint–Jacobi and Maxwell identities, label `prop:endpoint-Jacobi`. On a regular minimizing branch, with boundary-distance profile $A(\alpha)$, fan angle $\theta$, and radial Jacobi solution $j$,

$$
A''=\theta'^2j(A)j'(A),\qquad
 \int_C A''_{\rm ac}\,d\alpha=-(D^2A)_{\rm s}(C).
$$

An integrated endpoint cancellation could retain precisely the information lost in the refuted pointwise Züst estimates. But the Blaschke application uses a common geodesic period, controlled conjugate endpoints and sine-profile comparability. Generic minimizing branches terminate at variable cut times. If $p=j^{-2}$ and a branch ends at $b$ before conjugacy, then $j(b)>0$, whereas $p_0\to\infty$; consequently $g\to-\infty$. Even the bounded-log-ratio hypothesis fails. At switches, additional endpoint terms must be retained rather than silently discarded.

**Decision.** A worthwhile small problem is to derive the corresponding interval identity with the actual cut-endpoint terms, then determine whether the Maxwell slope-drop measure gives them the needed sign and sharp weight. Neither relative systole $\pi$ nor the boundary normalization supplies the Blaschke hypothesis $\operatorname{inj}=\operatorname{diam}$. The classification itself cannot be applied to the antipodal quotient.

## Additional candidates and why they do not close the budget

Family 374, [Sharp One-Third Stability of Brenier Maps](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Sharp-One-Third-Stability-of-Brenier-Maps-September-25-2026/article.pdf), **Theorem 1.1**, gives $\|T_\mu-T_\nu\|_{L^2}\le C W_2(\mu,\nu)^{1/3}$ for a fixed uniform convex Euclidean source and arbitrary targets in a fixed compact set. It controls map values, not derivatives, wall perimeter or signed charge. Even if two probability measures on a set of diameter $D$ differ by total variation $\varepsilon$, coupling their common mass gives only $W_2\le D\sqrt\varepsilon$, hence a squared map estimate of order $\varepsilon^{1/3}$. This is not the linear deficit budget required here. The original signed measure is not a probability measure, so introducing a transport problem already requires additional choices.

Family 100's [Finite cylinder approximation of ruled sets](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Finite-cylinder-approximation-of-ruled-sets-September-27-2026/main.pdf), **Theorem 1.2**, approximates a Euclidean ruled family at its integral perpendicular-projection cost plus arbitrary error, assuming $\operatorname{tr}DV=0$ and $-L^{-2}<\det DV\le0$. Our branchwise Jacobi equations do not furnish that divergence-free velocity structure. More fundamentally, extrinsic cylinder-base area is not intrinsic boundary length squared, and finite covering does not retain the signed wall incidences. It supplies neither the sharp integral inequality nor its geometric hypotheses.

Family 246's [modulus proof of Cannon's conjecture](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-Modulus-Proof-of-Cannons-Conjecture-September-23-2026/paper.pdf) uses quantitative self-similarity of a hyperbolic group boundary to bound combinatorial modulus. Its scale-independent constants and probability-flow bookkeeping are not a sharp area-tracking constant on a fixed filling. Family 260's [boundary graph deformations](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Boundary-graph-deformations-for-the-spacetime-Penrose-inequality-September-27-2026/paper.pdf), introduction and deformation statements, protect all enclosing areas through quadratic-form domination. That elementary protection is already present in [Note 10](10-topology-replacement-and-surgery-profile.tex); the new PDE constructions assume three- or four-dimensional trapped initial data and do not reduce a two-dimensional filling's area while protecting its complete interface metric.

Finally, family 337's [Sharp integral fillings in CAT(0) spaces](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Sharp-integral-fillings-in-CAT%280%29-spaces-September-23-2026/paper.pdf), **Theorem 1.1**, concerns upper mass bounds for cycles of dimension at least two in nonpositively curved ambient spaces. It has the wrong inequality direction and hypotheses for our one-dimensional boundary. None of these candidates removes Note 20's need for an intrinsically Riemannian, signed, quantitative merger theorem.
