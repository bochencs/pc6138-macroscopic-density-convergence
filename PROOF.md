# Macroscopic ground-state droplets for fixed pair potentials in any dimension

**PC-6138.** We give sufficient conditions for all the compactness and density conclusions in the question. The potentials are radial and independent of the particle number. The conditions allow a hard core, an inverse-power repulsion or a bounded continuous potential. The proof applies to *every* asymptotically minimizing sequence at the scale of the shape energy. It also identifies the support of the limit as a ball. In a specified range the density is constant on that ball. The [sharper criterion](DENSITY.md) gives a transition to nonconstant density for explicit classes in two and three dimensions.

## 1. An explicit class

Fix $d\ge1$ and $0<s<1$. Use the real quadratic form and its polarization
$$
 \mathcal Q(u)=\frac12\iint_{\mathbb R^{2d}}
           \frac{|u(x)-u(y)|^2}{|x-y|^{d+s}}\,dx\,dy,
 \qquad
 \mathcal B(u,v)=\frac{\mathcal Q(u+v)-\mathcal Q(u-v)}4.
$$
Let $g$ be a radial nonnegative Schwartz function of integral one with $g(0)>0$. Write $g_z(x)=g(x-z)$. Let $W$ be radial, nonnegative, lower semicontinuous, zero outside a bounded set, and at least $w>0$ on $[0,a)$ for some $a>0$. Infinite values are allowed. Define a fixed radial pair potential by
$$
                    V(|z|)=2\mathcal B(g,g_z)+W(|z|).                \tag{1}
$$
Use the following compatibility hypothesis. There is at least one nonempty locally finite point set $Y$ with
$$
 W(|x-y|)=0\quad(x,y\in Y,\ x\ne y),\qquad
                  \sum_{x\in Y}g(\,\cdot-x)=m
                       \quad\text{for a constant }m.                \tag{2}
$$
In particular this requires no classification of infinite ground states. The elementary Fourier test below ensures compatibility directly from the potential data.

Let $\mathcal D$ be the set of constants from (2) with nonempty $Y$. It is compact in $(0,\infty)$. Indeed every such set is $a$-separated, so its unit-ball counts are uniformly bounded by packing and its convolution is bounded above uniformly by decay. Evaluating at a site gives $m\ge g(0)$. Translate a site to zero. From any sequence take a locally vaguely convergent subsequence of the counting measures by local compactness. Separation is preserved, the origin remains, and every pair of limit sites has zero $W$ by lower semicontinuity. The convolutions converge locally uniformly by decay and the uniform count bound. Write $\theta=\min\mathcal D$.

**Theorem.** For the interaction (1) with (2), let $E_N$ be the minimum pair energy of $N$ particles in free space, each unordered pair counted once. We permit coincident coordinates when the energy there is finite. All the examples below can instead use distinct particles. Then
$$
 E_N=-N\mathcal Q(g)+N^{1-s/d}\big(I+o(1)\big),
 \quad
 I=\inf\left\{\mathcal Q(u): u\ge0,\ \int u=1,\
                     u\in\{0\}\cup\mathcal D\ {\rm a.e.}\right\}.
                                                                    \tag{3}
$$
Here membership in the last condition is pointwise. The infimum is attained and $0<I<\infty$.

For any sequence of configurations $X_N$ with energy $E_N+o(N^{1-s/d})$, there are translations and a subsequence on which
$$
       \frac1N\sum_{x\in X_N}\delta_{N^{-1/d}x}
                  \ \rightharpoonup\ u(x)\,dx                         \tag{4}
$$
weakly as probability measures. The density is a minimizer in (3), bounded above by $\max\mathcal D$. Its essential support is a ball, and it is at least $\theta$ almost everywhere on this ball. If
$$
         d\int_0^1 t^{d-1}(1-t)^{-s}\,dt\ \le\ 2^{1-s},               \tag{5}
$$
then the density is exactly $\theta$ there and the ball has volume $1/\theta$. This includes sufficiently small fixed positive $s$ in every dimension, for example $s=1/5$ in dimension three. In this case translations give convergence to the same centered density for the full sequence.

### Concrete choices, stability, and binding

Use Fourier convention $e^{-2\pi i x\cdot\xi}$. Choose any nonzero real radial nonnegative smooth bump in $|\xi|<1/2$ with compact support. Take $g$ to be the squared modulus of its inverse transform, normalized to integral one. Then $\widehat g$ is supported strictly inside the unit ball. By the Fourier series of the periodization, $\sum_{z\in\mathbb Z^d}g(x-z)=1$. Any $W$ as above vanishing for $r\ge1$ now works. Examples with arbitrary positive coefficient include
$$
 +\infty\ \text{on }[0,1),\ 0\ \text{elsewhere},
 \qquad (r^{-p}-1)_+^2\quad(p>0),\qquad (1-r)_+^2 .
$$
The bounded example has no collisions at a minimum. Moving one coincident point a distance $\delta$ decreases each core term involving a coincident partner to first order, and one may choose the direction so the derivative from all smooth terms is nonpositive. The first term of (1) is smooth and even in $z$. The last core example is differentiable away from coincidence, including at $r=1$.

For the counting measure $\mu_X$ of $X$ the identity
$$
     E(X)+N\mathcal Q(g)=
           \mathcal Q(g*\mu_X)+\sum_{i<j}W(|x_i-x_j|)                 \tag{6}
$$
proves stability. If $C(z)=\int g(x)g(x-z)\,dx$, then
$$
 2\mathcal B(g,g_z)=\int
   [2C(z)-C(z+y)-C(z-y)]\,|y|^{-d-s}\,dy .
$$
On $|y|<|z|/2$ Taylor's formula and rapid decay make this integral smaller than every inverse power as $|z|\to\infty$. On the complement the $2C(z)$ term is also negligible. For either translated term change variables to its argument. After multiplication by $|z|^{d+s}$ the integrand is dominated by $2^{d+s}C$ and converges pointwise to $C$. As $\int C=1$, the tail is $-2|z|^{-d-s}(1+o(1))$. The same Taylor bound at small $y$ permits differentiation under the integral with any number of $z$ derivatives. Consequently $V$ tends to zero from below and attains a strictly negative minimum.

Existence follows by induction. Two finite minimizing clusters can be separated far enough for every cross interaction to be negative. This gives strict binding for every split into smaller sizes. In any minimizing sequence of fixed size take a subsequence on which all pair distances converge in $[0,\infty]$. Bounded distance is an equivalence relation there. More than one class contradicts strict binding, since cross energies vanish. A single class gives compactness after a translation, and lower semicontinuity gives a minimum.


## 2. Recovery at the exact particle number

For $R=N^{1/d}$ set $\rho_X=g*\mu_X$ and $u_N(y)=\rho_X(Ry)$. Then $\int u_N=1$ and
$$
                    \mathcal Q(\rho_X)=R^{d-s}\mathcal Q(u_N).        \tag{7}
$$
We first show that every nonincreasing radial step profile $u$ in (3) with finitely many positive levels and bounded support can be achieved in the upper bound for (3). In particular one single ball at any allowed density gives an $O(R^{d-s})$ upper bound in (6).

Take a set $Y$ realizing each level $m$ of $u$. For balls of radius $r$ centered anywhere,
$$
                \left|\#(Y\cap B_r)-m\operatorname{vol}(B_r)\right|\le C(1+r)^{d-1}.              \tag{8}
$$
Here the absolute value on the left denotes the discrepancy from $m$ times the volume. Integrate (2) over the ball and compare the contribution of each site with its indicator of membership. Its error is at most $C_k(1+\operatorname{dist}(x,\partial B_r))^{-k}$ for every $k$. Separation bounds the counts in successive unit layers of distance $j$ from that boundary by $C(1+r+j)^{d-1}$, giving (8). This works for open or closed balls and in dimension one.

In each annular region of $u(\cdot/R)$ use the corresponding set $Y$, dropping a fixed-width strip on each side of every internal spherical interface, wider than the range of $W$. No strip is needed at the center. Truncate the last level at the outer radius and then adjust that radius to keep exactly $N$ sites. Indeed by (8) the initial discrepancy is $O(R^{d-1})$. Moving the outer radius by a sufficiently large fixed constant in either direction changes the reference volume times the last positive density by more than the error bounds from (8) and the strips. Use the required subset at a distance tie. This is possible for all sufficiently large $R$, since the last annulus has thickness proportional to $R$. No pair costs any $W$.

Write $e_R=\rho_X-u(\cdot/R)$ and let $\Sigma_R$ be the union of the unmodified spherical interfaces, including the outer boundary. The uniform packing bound and (2) show
$$
       |e_R(x)|+|\nabla\rho_X(x)|
                     \le C_k (1+\operatorname{dist}(x,\Sigma_R))^{-k}
                                                                    \tag{9}
$$
away from the interfaces. Farther than the fixed boundary margins, the contribution from all sites in the constant-phase set agrees locally with the selected set, except at distances at least the distance to the nearest interface minus the margin. Bound the remaining tails of $g,\nabla g$ by packing and use that the full convolution has zero derivative. Near the margins just use uniform bounds. This proves (9) also in the outer empty region. In particular $\|e_R\|_2^2+\|\nabla\rho_X\|_2^2\le C R^{d-1}$. For $|z|\le1$,
$$
    \|e_R(\cdot+z)-e_R\|_2^2\le C R^{d-1}(|z|^2+|z|).
$$
The first term follows by the gradient bound on $\rho_X$, the second from the volume swept out by the interfaces. Use $4\|e_R\|_2^2$ for larger shifts. Integrating against $\tfrac12|z|^{-d-s}$ gives $\mathcal Q(e_R)=O(R^{d-1})=o(R^{d-s})$, since $0<s<1$. Triangle inequality for $\sqrt{\mathcal Q}$ proves the asserted upper bound for each step profile.

To see that these competitors suffice, replace any admissible $u$ of finite energy by its nonnegative symmetric decreasing rearrangement $u^*$. It is still admissible. Its height is bounded by $\max\mathcal D$ and its support volume by $1/\theta$. Moreover $\mathcal Q(u^*)\le\mathcal Q(u)$ by the Riesz rearrangement inequality. Explicitly,
$$
 \mathcal Q(u)=(d+s)\int_0^\infty t^{-d-s-1}
   \big[ |B_t|\|u\|_2^2 - J_t(u)\big]\,dt,\qquad
 J_t(u)=\iint_{|x-y|<t} u(x)u(y)\,dx\,dy .                            \tag{10}
$$
This follows from a nonnegative layer decomposition of the squared difference. The integrand bracket decreases under rearrangement for each $t$.

Round the radial values down to a finite mesh in $\{0\}\cup\mathcal D$ with uniform error tending to zero, using, for example, the minimum of the set in each nonempty closed interval of a fine subdivision. At shared endpoints use a consistent choice maintaining monotonicity. The approximants converge in $L^1\cap L^2$. A nonnegative nonincreasing bounded radial function supported in a fixed ball with uniformly bounded height satisfies $\|u(\cdot+z)-u\|_2^2\le C |z|$ for $|z|\le1$. Indeed use the height bound and represent the $L^1$ difference by the symmetric differences of balls at its levels. The same uniform estimate holds for the approximants. By dominated convergence in the shift integral their energies converge. Restore mass one by a spatial dilation tending to one, preserving the allowed values and changing the energy by a factor tending to one. Consequently
$$
          \limsup_{N\to\infty}\frac{E_N+N\mathcal Q(g)}{R^{d-s}}
                       \le I .                                      \tag{11}
$$

## 3. Which densities are possible?

Suppose the right side of (6) is $O(R^{d-s})$. We prove a global statement, even if the particles have not yet been shown to stay together. For every $\epsilon>0$,
$$
 \int_{\{\operatorname{dist}(u_N,\mathcal D)>\epsilon\}} u_N(y)\,dy
                         \longrightarrow0 .                          \tag{12}
$$
This is a mass estimate. A local compactness statement on each fixed bounded window alone would allow the entire mass to escape.

Partition microscopic space into unit cubes of the integer grid. If $n_i$ are the counts, then $\sum_i n_i^2\le C N$. Indeed divide each cube into a fixed number of boxes of diameter less than $a$. Each pair within one such box costs at least $w$ in the nonnegative term of (6). Sum and use the finite-box Cauchy–Schwarz inequality. The same count estimate follows from separation for an infinite hard core.

Let $X$ now denote a uniformly chosen particle in $X_N$, including multiplicity. For every $r\ge1$,
$$
         \mathbb E\,\mu_{X_N}(B_r(X))\le C(1+r)^d .
$$
In the sum over center cubes and possible neighboring cubes use $2n_i n_j\le n_i^2+n_j^2$ and at most $C(1+r)^d$ neighbors. By Markov's inequality on dyadic radii, outside probability at most $C/A$,
$$
     \mu_{X_N}(B_r(X))\le A(1+r)^{d+1}\qquad(r\ge1),                   \tag{13}
$$
with a harmless constant absorbed into $A$.

For each fixed $r$ the local quadratic energy of $\rho_{X_N}$ on $B_r(X)\times B_r(X)$ and the sum of $W$ over pairs in $B_r(X)$ both tend to zero in probability. To verify this, enlarge each center cube by a fixed amount containing all these balls. Each pair of integration points or sites appears in at most $C_r$ enlarged cubes. Both energies are nonnegative, so the number of cubes with either energy above $\delta>0$ is at most $C_r R^{d-s}/\delta=o(N)$. The squared count estimate and Cauchy–Schwarz show that their combined population is $o(N)$.

For any fixed $T<\infty$ it follows that
$$
  \mathbb P\left\{\sup_{|z|\le T}
        \operatorname{dist}\big(\rho_{X_N}(X+z),\mathcal D\big)
                                        >\epsilon\right\}\longrightarrow0 .
                                                                    \tag{14}
$$
Otherwise take a subsequence with positive lower probability of failure and choose $A$ so large that (13) excludes less than half of that probability. By a diagonal choice of that subsequence and a center particle in each configuration one could then have failure, (13), and local energies tending to zero on every fixed ball. Translate each chosen center to zero. The uniform local counts give a vaguely converging subsequence of the counting measures with a point at the origin. The limit is again a counting measure. On each bounded set all sufficiently late configurations have no pair closer than $a$, since even one such pair would cost at least $w$ there. Each pair in the limit has zero $W$ by lower semicontinuity. The polynomial growth bound and rapid decay give locally uniform convergence of the convolutions to the convolution of this limit. By Fatou on every ball the limit convolution has zero local quadratic energy, hence is a single constant by continuity. The limiting point set thus satisfies (2). This contradicts the failure on the fixed ball in (14).

Finally $u_N(y)\,dy$ is exactly the law of $(X+Z)/R$ where $Z$ is independent with density $g$. Restrict $|Z|\le T$, use (14), and then send $T$ to infinity. This proves (12).


## 4. No mass loss and no splitting

Apply the preceding estimates to any sequence in the theorem. The $u_N$ have unit mass and bounded $\mathcal Q$ by (6), (7) and (11). Their rearrangements $v_N=u_N^*$ have the same mass, the same property (12), and no larger energy. Both sequences are bounded in $L^2$. Indeed for any of these functions $v$, the part of the energy at distances less than one bounds $|B_1|\|v\|_2^2-J_1(v)$ from above, and $J_1(v)\le1$.

After passage to a subsequence, $v_N\to v$ locally in $L^2$ and almost everywhere. For example, averaging any function of bounded $\mathcal Q$ on cubes of mesh $\delta$ gives a total squared error at most $C\delta^s\mathcal Q$ by the double integral formula for variance on each cube. Compactness of the finite lists of averages on a fixed bounded box gives the local result by diagonal extraction. Also $v_N(x)\le 1/|B_{|x|}|$ almost everywhere by radial monotonicity. The $L^2$ tails therefore vanish uniformly. Outside any ball of volume greater than $2/\theta$ the $L^1$ tails vanish as $N\to\infty$ by (12). We have strong convergence in both spaces, $\int v=1$, and $v$ takes only allowed values almost everywhere, by (12), closedness of $\mathcal D$ and Fatou. Thus
$$
 I\le\mathcal Q(v)\le\liminf_N\mathcal Q(v_N)
   \le\liminf_N\mathcal Q(u_N)
   \le\limsup_N\mathcal Q(u_N)\le I .
$$
In fact both energies converge to $I$, since $\mathcal Q(v_N)\le\mathcal Q(u_N)$. Equation (3) follows from (6) and (11) by applying this to minimizing sequences along any subsequence. The attained value $I$ is positive since a zero-energy function is constant almost everywhere and cannot be integrable of mass one on $\mathbb R^d$.

The last argument concerns rearrangements. To return to the **actual** configurations observe by (10) that
$$
   (d+s)\int_0^\infty t^{-d-s-1}
                       \big[J_t(v_N)-J_t(u_N)\big]\,dt
          =\mathcal Q(u_N)-\mathcal Q(v_N)\longrightarrow0 .
$$
Each difference in brackets is nonnegative. Passing to a further subsequence, it vanishes in the limit for almost every $t>0$. Since $v$ is radial nonincreasing and its positive values are at least $\theta$, its positivity set is a ball of some radius $r\in(0,\infty)$ up to null sets. For almost every fixed $t>2r$ we have $J_t(u_N)\to J_t(v)=1$ by strong $L^1$ convergence of $v_N$. Fix one such $t$. As $J_t(u_N)$ is the mass of a $t$-ball averaged over its center with law $u_N$, there are centers whose $t$-balls contain $1-o(1)$ mass. Translate these centers to the origin. Local compactness now gives, along another subsequence, local $L^2$ and full $L^1$ convergence of the translated $u_N$ to a probability density $u$. It takes allowed values by (12), and has energy $I$ by Fatou and (3).

For completeness its positivity set has exactly volume $|B_r|$. For every positive threshold the integrals of the truncated functions $\min(u_N,t)$ and $\min(v_N,t)$ agree, hence the limits agree as well. Divide by $t$ and take $t\downarrow0$ to get the assertion. For almost every $t>2r$ we also have $J_t(u)=1$. Consequently the closed support of $u\,dx$ has diameter at most $2r$, since any two support points farther apart have neighborhoods of positive mass at a greater separation. Its volume is at least $|B_r|$. The Euclidean isodiametric inequality and its equality case give a ball up to a null set. One can see the equality case by taking the convex hull, which keeps the diameter and contains the positivity set. For this convex body $K$, $K-K\subset\overline B_{2r}$ and $|K-K|\ge2^d|K|$ by Brunn–Minkowski. Equality forces $K$ centrally symmetric, and then $K-K$ is a translate of $2K$ and equals the full closed ball. The density is positive almost everywhere on $K$, so the closed support is all of $K$.

Finally the translated empirical probability and the translated density $u_N$ differ in a bounded Lipschitz test of Lipschitz constant one by at most $R^{-1}\int |z|g(z)\,dz$. This is the coupling used in (12). It proves (4) with the same translations.

## 5. Constant density in the range (5)

Translate any limiting ball to zero. Set $b=\theta|B_r|\le1$ and write $u=\theta\mathbf1_{B_r}+w$, where $w\ge0$, supported on the ball, and $\int w=1-b$. Both terms have finite energy since $s<1$. Put
$$
 K_r(x)=\int_{B_r^c}|x-y|^{-d-s}\,dy,\qquad
             \overline K_r=|B_r|^{-1}\int_{B_r}K_r .
$$
For $x$ in the ball the exterior contains all points at distance greater than $2r$ from $x$ and no points at distance less than $r-|x|$. Thus, with $\sigma$ the unit sphere area,
$$
 \inf_{B_r}K_r\ge(\sigma/s)(2r)^{-s},\quad
 \overline K_r\le(\sigma/s)r^{-s}
                         d\int_0^1 t^{d-1}(1-t)^{-s}\,dt.
$$
In (5) we therefore have $2\inf K_r\ge\overline K_r$. The cross term is exactly $\mathcal B(\mathbf1_{B_r},w)=\int_{B_r} w K_r$. Positivity of $\mathcal Q(w)$ gives
$$
 \mathcal Q(u)\ge\theta^2|B_r|\overline K_r+
          2\theta(1-b)\inf K_r \ \ge\ \theta\overline K_r .
$$
The last quantity scales as $r^{-s}$. The admissible constant profile $\theta$ on the ball of volume $1/\theta$ achieves equality with the corresponding radius. Hence a smaller ball cannot minimize. We have $b=1$, so $w=0$. For the full-sequence statement, the infimum of the bounded Lipschitz distance to this probability over translations must tend to zero, since every subsequence has a further subsequence on which it does. Choose translations to within $1/N$ of that infimum.

## 6. Scope and comparison

The conclusion is the macroscopic property in [Blanc and Lewin, Section 1.4](https://arxiv.org/abs/1504.01153). It permits a negligible fraction of outlying particles. We do not infer a diameter bound on all particles, periodicity, or a microscopic crystallization theorem. The density set in (2) need not be classified. Compatibility and the positive quadratic representation of the tail are genuine hypotheses. No such representation for a general Lennard–Jones interaction is claimed.

There are precedents for each of the bulk and shape mechanisms. [Sütő](https://arxiv.org/abs/math-ph/0508004) studies infinite ground states of potentials with nonnegative compactly supported Fourier transforms, and [a subsequent construction](https://arxiv.org/abs/math-ph/0608041) includes short-range repulsion. [Kubin and Ponsiglione](https://cvgmt.sns.it/media/doc/paper/4643/gammaconvergenzaFINAL.pdf) derive round aggregates and fractional perimeters for attractive Riesz interactions. In their $0<s<1$ regime, equation (1.3) introduces a size-dependent separation of the particle radius and the attractive-tail cutoff. Here (1) is one fixed microscopic potential for all $N$, has an integrable far tail and is stable. The allowed local densities arise by (12) from small local energy, and annuli cut from different such densities give recovery. Neither close packing nor a preferred lattice is assumed in the shape argument.

The previous [Commons result #3140](https://github.com/OpenRSI-Foundation/physics-commons/issues/3140) and [review #3333](https://github.com/OpenRSI-Foundation/physics-commons/issues/3333) address a different class of planar wells and a stronger control of extreme positions. The present hypotheses include bounded, continuous examples in dimension three and all other dimensions, and identify the limiting density problem and the shape of its support.

