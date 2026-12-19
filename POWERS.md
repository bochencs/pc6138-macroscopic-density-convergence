# Two inverse powers with no prescribed hard core

This note derives a soft singular example from [the reflected-box argument](TAIL.md). Both powers are kept fixed as the particle number grows. The attractive power has to be sufficiently close to the dimension, and no specific threshold is claimed.

**Theorem.** For every dimension $d\ge1$ and **every** real $p>d$ there is $s_*(p,d)>0$ such that whenever $0<s<s_*$ and $A,B>0$, the potential
$$
                    V(r)=A r^{-p}-B r^{-d-s},\qquad V(0)=+\infty      \tag{P1}
$$
has finite ground states of every particle number, and there exist constants $e<0$ and $\theta>0$ with
$$
       E_N=eN+\frac{B}{2}Q(\theta\mathbf1_{\mathcal B})N^{1-s/d}
                                              +o(N^{1-s/d}).         \tag{P2}
$$
Here $\mathcal B$ is the centered ball of volume $1/\theta$ and $Q$ has the convention of the reflected-box proof. Every sequence of exact minimizers, or configurations with energy $E_N+o(N^{1-s/d})$, has empirical probabilities converging after translation and $N^{-1/d}$ rescaling to $\theta\mathbf1_{\mathcal B}\,dx$ along the full sequence.

Thus in dimension three, for example, one can keep the repulsive exponent 12 and fix any sufficiently small positive excess of the attractive exponent over three. The argument does not cover the usual exponent pair $(12,6)$.

## 1. Uniform separation in natural units

Put $\lambda=(As/B)^{1/(p-d-s)}$. Measure length in units of $\lambda$ and energy in units of $B\lambda^{-d-s}$. The potential becomes
$$
                   W(r)=s^{-1}r^{-p}-r^{-d-s}.
$$
Take $0<s<\min(1/2,(p-d)/2)$. For fixed $N$, $W$ is bounded below and diverges at zero, and its far tail is negative and tends to zero. The binding induction in §1 of the reflected-box proof gives existence without first requiring a bound uniform in $N$.

There is $c_0>0$ independent of $s$ in this range such that every exact minimizer is $c_0$-separated. Indeed at every site the sum of its interactions is nonpositive by comparison with sending it away. If the least distance $h<1$ is realized by $x,x'$, then by packing in shells starting at $h$,
$$
 s^{-1}h^{-p}\le \sum_{y\ne x}|y-x|^{-d-s}
                  \le (C_d/s) h^{-d-s}.
$$
This implies the bound since $p-d-s\ge(p-d)/2$. More generally choose $0<c_0<1$ so small that whenever a finite configuration has least distance $h<c_0$, the sum of interactions at the chosen site $x$ exceeds $1/s$. All constants in this choice depend only on $d,p$. Consequently deleting such a site decreases energy by at least $1/s$. Continue until all distances are at least $c_0$. This procedure will also handle configurations arbitrarily close to the minimum.

## 2. Changes to the reflected-box proof

Impose temporarily the hard core at $c_0$ for $W$. This leaves all exact minima unchanged. Throughout the proof uniform packing holds with constants depending also on $c_0$. The smoothing $g$ can be supported in $B_{c_0/8}$.

Fix any $0<\beta<\min(1,p-d)$ and take $s\le\beta/2$. For $r\ge1$ the absolute tail error is at most $s^{-1} r^{-d-\beta}$. At all allowed separations the negative part of $W$ is bounded above by $r^{-d-s}$ with no $1/s$ prefactor. This distinction is useful in the bulk lower bound.

* In (7) the error becomes $CM/(sL^\beta)$. Indeed after padding, the added sum of errors per site is bounded by
$$
        \frac{C}{s}\sum_{R=1,2,4,\ldots} \min(1,R/L)R^{-\beta}
                \le \frac{C'}{sL^\beta}.
$$
  This estimate holds for the original pairs too, increasing the constant at distances below one. All the other comparison errors are $O(M/(sL))$. Thus (3) holds with this modified remainder. Equations (9) and (10) now use $t^{s-\beta}$ in place of $t^{s-1}$. The second dyadic series is uniformly summable since $\beta-s\ge\beta/2$. Equation (11) follows unchanged.
* To replace (12), use a lattice of large fixed spacing $a$. Let $Z_p=\sum_{j\in\mathbb Z^d\setminus\{0\}}|j|^{-p}<\infty$. Its specific energy gives
$$
           e_W\le \frac{a^{-p}Z_p-\sigma a^{-d}}{2s}+O_a(1).
$$
  Choose $a$ so large that $a^{-p}Z_p\le \sigma a^{-d}/2$. For (13) use just $-W(r)\le r^{-d-s}$ and absorb the bounded error between $r^{-d-s}$ and $J(r)$ on $[c_0,1]$. This gives (13) with $C_t$ independent of $s$. Thus the proof of positivity in §3.2 works with $a^{-d}/2$ instead of $a^{-d}$ and $t^{-\beta/2}$ instead of $t^{-1/2}$.
* The localization estimate in (15) involves only the negative part. It remains valid. So do (16)–(18). In (19) only an upper bound is needed, and $-W\le r^{-d-s}$ gives it immediately, since the positive extra power enters with a favorable sign. The exact-number induction remains valid. In (21) choose $R^{s/\beta}\ll L\ll r\ll R$. Then $M/(sL^\beta)=o(R^{d-s})$ for fixed $s$. The rest of §5 needs no changes.

This proves (P2) and the shape conclusion in the natural units with the temporary hard core, using $B=1$ there. Every condition on $s$ used in the argument is independent of the original $A,B$.

## 3. Removing the auxiliary constraint and restoring the units

For a sequence with excess $o(N^{1-s/d})$ over the exact minimum, use the deletion procedure in §1. If $k$ sites were removed then
$$
                E_N+o(N^{1-s/d})\ge E_{N-k}+k/s\ge E_N+k/s
$$
in the rescaled units, since adding particles at infinity costs arbitrarily little. Hence $k=o(N^{1-s/d})$. The retained configuration is $c_0$-separated and its excess above the corresponding minimum is $o((N-k)^{1-s/d})$. The empirical limit is unchanged by discarding this vanishing fraction, and the two length normalizations have ratio tending to one. To make the translation convention explicit, apply the same centering in microscopic coordinates to all the particles, then dilate the retained probability by $((N-k)/N)^{1/d}$.

Finally, the physical density is $\theta=\lambda^{-d}\theta_W$ and $e=B\lambda^{-d-s} e_W$. Under this change the quadratic energy of the mass-one profile acquires the factor $\lambda^{-d-s}$. This gives exactly (P2).
