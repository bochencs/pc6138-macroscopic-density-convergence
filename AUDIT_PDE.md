# Independent mathematical review of PC-6138

19 December 2026, 13:00 UTC. I checked PROOF.md §§1–6 including the references and found no substantive gap. There is an optional sharp criterion and a nonconstant example below. These additions are independent of the validity of the stated sufficient condition (5).

## Energy, binding and recovery

For $z\in\mathbb R^d$, expanding both products in the polarized difference form gives $2\mathcal B(g,g_z)=\int[2C(z)-C(z+y)-C(z-y)]|y|^{-d-s}dy$. The integral near $y=0$ is absolutely convergent by the second difference. On $|y|<|z|/2$ the derivative bound is a Schwartz tail times $O(|y|^2)$, whose integrated growth costs only $O(|z|^{2-s})$. On the complement each translated term, after the stated change of variables and multiplication by $|z|^{d+s}$, is dominated by an integrable multiple of $C$ and converges pointwise to $C$. This checks both the tail sign and the factor two. In (6) the diagonal term is precisely $N\mathcal Q(g)$. Thus the examples are stable, bind strictly under every finite split and have fixed-size minimizers. The collision argument for the bounded example is valid even for a larger coincident cluster by moving just one member. The abstract class allows coincident particles under its stated convention.

The compatibility test by Fourier periodization is valid. Uniform separation gives all needed local count and convolution bounds including after vague limits. The lower semicontinuity direction of $W$ is the correct one. For a microscopic dilation $x=Ry$ the mass factor is $R^d=N$ and the energy factor is $R^{d-s}$. The discrepancy bound (8) follows by summing the Schwartz error against the packed boundary layers, including $d=1$. Each interface uses a strip of fixed width. For a profile fixed before taking $N$ large, every retained annulus of positive thickness has width proportional to $R$. The outer-shell correction by a fixed-width interval and arbitrary subset at a tie works for both signs of discrepancy, even for hard cores. The interface energy error has squared seminorm $O(R^{d-1})$ by integrating $|z|+|z|^2$ against the radial weight $|z|^{-1-s}$ at zero and the constant bound at infinity. Triangle inequality for the seminorm proves the upper bound with the correct coefficient.

## Rearrangement, exclusion of dust and rigidity

Identity (10) follows by writing the kernel as the integral of $(d+s)t^{-d-s-1}\mathbf1_{\{|x-y|<t\}}$ and applying Tonelli to the full nonnegative square. No cancellation between individually divergent integrals is required. The Riesz inequality gives $J_t(v^*)\ge J_t(v)$ for each $t$ since the ball kernel is already symmetrically decreasing. The mesh approximation can equivalently use the largest member below the value in a finite lower net of $\{0\}\cup\mathcal D$. Its uniform shift estimate follows by layer cake and the area bound on all balls with bounded radii, also for zero-radius levels. Dominated convergence and the final spatial dilation preserve membership and yield (11).

Small global energy alone would allow many diffuse components, but (12) is a mass-weighted estimate. The total squared cell count is $O(N)$ even with violations of the core preference because their total cost is $o(N)$. At a uniform particle the expected radius-$r$ count is therefore $O((1+r)^d)$. The dyadic Markov bounds for (13) are summable. The local energy test fails on $o(N)$ cubes for each fixed window and fixed tolerance, hence at $o(N)$ particles by Cauchy–Schwarz. If (14) failed, one common polynomial growth constant and a diagonal choice of window and tolerance yield a limiting point set through the selected particle. The growth bound controls the convolution tails uniformly on compacts. Local vanishing energy forces its continuous convolution constant, giving the contradiction. Sampling an independent shift with law $g$ is then exactly the right coupling to deduce (12).

For the rearrangements, the lower density cutoff gives vanishing $L^1$ tail outside one fixed ball. The uniform radial bound gives uniform $L^2$ tail control. Averages on small cubes give squared $L^2$ errors $O(\delta^s)$ from the unscaled quadratic form. Thus the limit has mass one and the energy squeeze is valid on every chosen subsequence after extraction. The nonnegative rearrangement deficits then vanish almost everywhere in the radius variable on a common further subsequence. For a radius larger than the limiting diameter this selects a ball containing $1-o(1)$ of the **unrearranged** mass. Its center may depend on $N$, which is permitted. The translated strong $L^1$ convergence preserves every bounded truncation integral. Monotone convergence of $\min(u,t)/t$ as $t\downarrow0$ gives equality of positivity volumes. The diameter statement follows from the product probability of pairs of neighborhoods of two support points. Taking the closed convex hull preserves the diameter. Equality in Brunn–Minkowski for a positive-volume compact convex body and its negative implies central symmetry up to translation, and the difference body must be the entire closed ball since it is closed, has full volume there and is contained in it. The support and empirical conclusions follow.

Condition (5) is sufficient as written. The cross term is counted twice in the expansion of the form, with $\mathcal B(\mathbf1_{B_r},w)=\int_{B_r} wK_r$. For $d=3$, $s=1/5$ the left side is $6/[(1-s)(2-s)(3-s)]<1.49<2^{4/5}$.

## Source comparison

[Blanc and Lewin §1.4](https://arxiv.org/pdf/1504.01153) explicitly ask for (14), a translated subsequential compactly supported bounded density of full mass. This is exactly obtained. [Sütő's first abstract](https://arxiv.org/abs/math-ph/0508004) and [second abstract](https://arxiv.org/abs/math-ph/0608041) support the stated comparisons. [Kubin and Ponsiglione (1.3)](https://cvgmt.sns.it/media/doc/paper/4643/gammaconvergenzaFINAL.pdf) uses the two separate radii $2\epsilon$ and $r_\epsilon$ and a zero interaction interval in between in that singular scaling regime. The phase-set recovery at a fixed microscopic law addresses a different limit. [Issue 3140](https://github.com/OpenRSI-Foundation/physics-commons/issues/3140) and [review 3333](https://github.com/OpenRSI-Foundation/physics-commons/issues/3333) already treat a planar class and stronger extreme-position control. There is no conflict with the current scope.

## Optional strengthening. An exact transition when the density set accumulates at its minimum

The criterion
$$
 \boxed{\qquad
  H(d,s)=\frac{2^{1+s}\sqrt\pi\,\Gamma((d-s)/2)}
                  {\Gamma(d/2)\Gamma((1-s)/2)}\ \ge 1
 \qquad}                                                       \tag{A}
$$
suffices in place of (5). If $\theta$ is a right accumulation point of $\mathcal D$, then (A) is also necessary for the uniform ball to minimize. For $d=1$ it always holds. In every $d\ge2$ it fails for $s$ sufficiently close to one. There are fixed admissible hard-core, singular and bounded examples satisfying this right accumulation hypothesis, at least in dimensions two and three.

To prove the formula, the minimum of $K_r$ is its center value $k_r=(\sigma/s)r^{-s}$. One proof uses the radial layer decomposition of the kernel and $|B_t(x)\cap B_r|\le|B_t(0)\cap B_r|$ for each $t$. From polar coordinates about a point $x$ in the ball, $K_r(x)/k_r$ is the directional mean of the inverse $s$ power of the distance to the boundary in that direction in units of $r$. To average in $x$, take $r=1$, fix the last direction and integrate along its chords. With $V_d=|B_1|$ this gives
$$
 D:=\frac{\overline K_r}{k_r}
 =\frac{2^{1-s}}{(1-s)V_d}
       \int_{B_1^{d-1}}(1-|z|^2)^{(1-s)/2}\,dz
 =\frac{2^{-s}\Gamma(d/2+1)\Gamma((1-s)/2)}
          {\sqrt\pi\,\Gamma((d-s)/2+1)} .
$$
Use the convention that the integral over the singleton in dimension zero is one. Put $q=s/d$ and $b=\theta|B_r|$. Relative to the energy of the unit-mass uniform ball at height $\theta$, the lower bound of §5 is
$$
 b^{-q}\,[b+(2/D)(1-b)] .
$$
Condition (A) is precisely $2/D\ge1-q$, so the bracket is at least $1+q(b-1)\ge b^q$ by concavity. The final inequality is strict if $b<1$.

If (A) fails, choose the ball $B_R$ of volume $1/\theta$ and a small fixed concentric ball $A_0\subset B_R$ with
$$
             \frac{2}{|A_0|}\int_{A_0} K_R < (1-q)\overline K_R .
$$
Continuity at zero permits this choice. Take $h\downarrow0$ along values with $\theta+h\in\mathcal D$. Use $w_h=\theta\mathbf1_{B_R}+h\mathbf1_{A_0}$ and dilate space by $(1+h|A_0|)^{-1/d}$ to restore mass one. The resulting energy is
$$
 (1+h|A_0|)^{-(1-q)}
 [\theta\overline K_R+2h\theta\int_{A_0}K_R+h^2\mathcal Q(\mathbf1_{A_0})] .
$$
Its right derivative at zero is strictly negative. Moreover any constant profile at a larger allowed height has strictly higher optimized energy, proportional to the height to power $1+q$ by spatial scaling and rearrangement. Thus every limit in the failure regime has genuinely nonconstant density.

For concrete examples take the Fourier bump in §1 strictly positive on $|\xi|<b_0<1/2$ and zero outside that ball, with $\widehat g>0$ on $|\xi|<2b_0$. Approximation of the indicator of $B_{1/2}$ from inside by these bumps makes $g(0)=(\int f)^2/\int f^2$ arbitrarily close to $|B_{1/2}|>1/2$ for $d=2,3$. Fix $g(0)>1/2$ and $\delta>0$ so $2g(z)>1$ for $|z|\le\delta$. Choose the core range strictly smaller than $\min(1,\delta)$. As the unit lattice is admissible, $\theta\le1$. Evaluating at the midpoint of a pair in a realizing $Y$ shows it has no pair at distance at most $2\delta$. Thus there is slack in the core constraint. As a tempered distribution $\widehat{\mu_Y}$ equals $\theta\delta_0$ in the open ball of radius $2b_0$ by dividing the convolution identity there. For each $\lambda<1$ sufficiently near one, the counting measure of $\lambda Y$ has transform equal to $\lambda^{-d}\theta\delta_0$ in the larger open ball of radius $2b_0/\lambda$. This now contains the entire support of $\widehat g$, and all pair distances still exceed the core range. Hence $[\theta,\theta+\delta']\subset\mathcal D$ for some $\delta'>0$, as required.
