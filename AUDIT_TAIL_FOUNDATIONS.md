# Independent adversarial reading of the slowly decaying tail theorem

Read 2026-12-19 13:21 UTC. File [TAIL.md](TAIL.md) through §5, SHA-256
`62772c2c7e10d9ffc240aadc7dbe933cd87d947e987bf31b1ccdef927c86acf8`.

**Verdict.** No blocking mathematical problem found. This proves a sufficient class for the precise quantifiers in the [card](problem.json), with a full-sequence shape conclusion and a larger class of near-minimizers. The proof does require a fixed sufficiently small positive exponent increment above dimension. I checked the analytical argument, independent of numerical experiments.

## Scale transfer and the floor

* The reflected kernel in (5) is symmetric after summation. In each coordinate the inverse reflected isometry fixes the odd image index and negates the even one. Padding by $a$ shifts its image by $2ah$, in the direction increasing each absolute coordinate distance. Thus the sign in (6) and the one-sided comparison (7) are correct even when some allowed close pairs carry arbitrarily large positive energies. Packing and the random face event need no independence. Conditional on the entire shift, a dyadic shell still has $O(R^d)$ partners, and it contributes only on the face event. Above $L$ the padding term costs $O(L^{-1}\sum_{R>L}R^{-s})$, with $R$ dyadic, as required.
* The Neumann gradient identity holds in the form domain, without imposing pointwise normal derivatives of the plane wave. The two bounds for its averaged fractional energy give the positive part in (3). In (9)–(10) the factor $s$ in front of the first dyadic sum cancels the small exponent denominator. The second sum stays uniformly geometric for $s\le1/2$. This uniformity allows $t$ to be fixed before making $s$ small in §3.2. The lattice spacing $a$ bypasses all uncontrolled positive barriers.
* In (15) the total escaped mass, a stronger statement than cell mass differences, is explicitly included. The same offset controls it and the negative cross energy. Since $r^s\tau_X\to0$ one can enlarge the scale twice with diverging ratios while preserving the bulk condition. Cell averaging is an $L^2$ contraction, so Poincaré at scale $T$ suffices for arbitrary offsets. If the union of the low cells carries a fixed positive mass fraction $\alpha$, then
  $$
  r^s\tau_Y\le\alpha^{-1}\left(r^s\tau_X+C_s(r/\ell)^s\right)\to0.
  $$
  Thus (8) applies to $Y$ with the *same* smoothing radius, although $Y$ may be disconnected. The escaped-mass bound and uniform supremum bound control $\int_{D^c}(m_r^Y)^2$. This rules out every such $\alpha$ without an unjustified implication from small squared error to small global mass. The pointwise floor is in the weighted sense of (14), which is all that is used.

## Recovery and compactness

* For each target size, the minimizing source sequence can be taken as far out as needed with $T/R\to\infty$. The intermediate scale $\sqrt R$ inherits both near-minimal ratio and bulk condition. The good set $F$ of finite volume of order $M$ in (17) is essential. It converts squared error into the needed global mass statement. For (18), shifting both measures by the smoothing displacements leaves a fixed pair kernel supported on the union of two translated balls, with a uniform packing count independent of the displacement. The singularity at the origin contributes $O_s(\epsilon^{1-s})$ after leaving out the diagonal, and the far tail contributes $O_s(\epsilon^s)$.
* Integrating over the center counts a single site with weight $|B_R|$ and a pair with weight $|B_R|(1-h)$. Thus (19) uses the correct ordered-pair factor $1/2$. Under center law $v_R\,dx/M$ the random variable is excess *per particle*, with empty windows having zero probability. The scale conversion with $b=|B_1|$ is
  $$
      \theta N R^{-s}\frac{Q(\mathbf1_{B_1})}{b}
      =(1-\epsilon)^{-s/d}N^{1-s/d}Q(\theta\mathbf1_B).
  $$
  A first fixed $\epsilon$ gives a finite induction constant because $(2\epsilon)^{1-s/d}<1$. Using that same constant while sending $\epsilon\downarrow0$ in the second pass avoids requiring an error estimate uniform in $\epsilon$.
* At the macroscopic scale one may use powers $s<\alpha<\beta<1$ for $L,r$. This kills $N/(sL)$ after rescaling and preserves $r^s\tau_X\to0$. The factor $2$ in (21) agrees with the definition of $Q$. Rearrangement preserves (22), which gives tightness for the decreasing densities including any small diffuse part. In the ball comparison the mixed term is $2\theta\int zK_\rho$, with the stated sign. The bound on the mean exterior kernel has dimensionless factor tending to one at $s=0$. Strict scaling for $s>0$ forces the full volume.
* The nonnegative weighted rearrangement deficits tend to zero in integral, yielding almost-everywhere convergence along a further subsequence. One fixed good radius above the limiting diameter supplies tightness modulo translations. A countable sequence of such radii decreasing to that diameter bounds the diameter of the closed support of any strong limit. The isodiametric equality step and the final infimum over translations justify full-sequence convergence even if individual microscopic outliers escape.


## Addendum on the two inverse powers

Read [POWERS.md](POWERS.md) 13:26 UTC, SHA-256
`e9ba2c4c2ecf072d53c509b20ea6b04453c9b9531f4a1a9b54c9b71508ce214f`.

No gap found. The scaling gives $(A/B)\lambda^{-(p-d-s)}=1/s$. With $\delta=p-d>0$, the energy incident to an endpoint of a closest pair at distance $h<1$ is bounded below by
$$
    s^{-1} h^{-d-s}(h^{-\delta/2}-C_d).
$$
Choosing $c_0^{-\delta/2}>C_d+1$ therefore suffices for the strict deletion estimate uniformly at $s\le\delta/2$. The binding argument for fixed size uses only the pairwise lower bound, divergence at zero, and strict negativity sufficiently far out for the fixed potential. It does not require a uniformly negative tail radius. After imposing the auxiliary core, $s^{-1}$ multiplying the positive power enters the reflected comparison error, but disappears in the upper estimate on negative interactions, which is crucial for (13), (15), and (19). The modified dyadic power loss $L^{-\beta}$ suffices for (21) as soon as $s<\beta$. In the lattice test the factor $a^{-s}$ changes only the bounded error for fixed $a$. The inequality for $k$ deleted sites uses the right monotonicity $E_{N-k}\ge E_N$. At fixed $s$ it gives a vanishing deleted fraction, with both empirical scales asymptotically equal after the common centering. The density dilation multiplies $Q$ by $\lambda^{-d-s}$, giving coefficient $B/2$ in physical units. This analysis makes no inference at $(p,d+s)=(12,6)$ in three dimensions.
