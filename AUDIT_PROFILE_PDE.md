# Independent review of the obstacle profile

19 December 2026, 13:08 UTC. I checked DENSITY.md §§2–5, including the singular contact and the optimization across support sizes. I found no substantive gap. The assumptions on the range of heights are used at the attainment step. The lower bound and the exclusion of constant profiles use the weaker hypotheses exactly as stated.

## Torsion identity and contact region

With $s=2p$, integration by parts on the two half-lines gives the stated sign and coefficient, because $T'_1(y)=-2py(1-y^2)^{p-1}$ inside the interval and $T_1$ vanishes continuously at its endpoints. At the integration singularity the boundary cost is $O(|x-y|^{1-2p})$. Under $y=(x+h)/(1+xh)$ the factor without $y$ becomes
$$
  (1-x^2)^{-p}(1-h^2)^{p-1}\operatorname{sgn}(h)|h|^{-2p}\,dh,
$$
hence has integral zero. The remaining integral after replacing $y$ by $y-x$ is constant in $x$ by local differentiation, and its value at zero is $\mathrm B(1-p,p)$. The dimensional lift has the factor $\sigma/2$ since one line parametrization already counts the two opposite directions. This also agrees with [Dyda's Theorem 1](https://arxiv.org/pdf/1103.3387) after changing the sign of the operator and removing that paper's normalization. The hypergeometric factor has second parameter zero and $\mathrm B(-p,p+1)=-\mathrm B(1-p,p)$ in the continued beta notation there.

I get exactly (21) by integrating $\partial_v(1-v)^{-p}$ against $(v-z)^p$ and substituting $h=(v-z)/(1-z)$. The right side is between zero and one since $bp\mathrm B(p,1-p)=1$. The difference there is not required to be uniformly Lipschitz at the moving contact edge. Its gradient tends uniformly to zero on a fixed neighborhood of any observation point strictly inside the unit ball when $t\uparrow1$. This suffices to apply dominated convergence to $L$ since $s<1$. Away from the neighborhood bounded convergence with an integrable kernel applies. For $t>z$, (19) makes the image of that difference under $L$ constant in $t$, so the limit fixes its value. For $t\le z$, $U_t(x)$ stays fixed and all other values increase, so $LU_t(x)-c_t$ decreases toward zero. Continuity across $t=z$ follows directly from the uniform Lipschitz bound on $U_t-\mathbf1_{B_1}$ for $t$ on compact parameter intervals. This also covers $t=z=0$. There is no hidden boundary contribution at $|x|^2=t$.

## Minimizer and change of radius

For a bounded test $f$ in §4, absolute convergence of the mixed integral with one difference on $U_t$ follows from the interior Lipschitz bound and the finite cross integral of the indicator. Thus integration by parts against $f-U_t$ requires no derivative of $f$. In the contact annulus $f-U_t\ge0$. In the inactive center $LU_t-c_t=0$. This proves the variational inequality with its exact nonnegative remainder $\mathcal Q(f-U_t)$. At equal mass only equality of the two functions attains the minimum.

The slope sandwich for $E$ as a function of $M$ proves the right derivative even at $t=0$ in the mass variable. The derivative of $M_t$ vanishes at $t=0$ but this does not affect the argument. Its integral diverges at $t=1$, exhausting all masses above $V$. Scaling the unit ball to radius $(\theta M)^{-1/d}$ gives the factor $\theta^{1+q}M^{q-1}$. The sign of the scalar derivative for $t>0$ is the sign of $G(t)$, whose derivative is strictly positive. At $G(0)=0$ this leaves the unique minimizer at zero. The constant criterion follows independently from the chord moment (24), as in AUDIT_PDE.md. When $G(0)<0$ the small central step has strictly negative first variation of the quotient. It is enough to take a sequence of allowed heights approaching $\theta$ from above. With the full range available, the profile itself attains the lower bound, so both the radius and density are unique modulo translations and null sets. The compactness theorem for every subsequence gives the indicated full-sequence conclusion after translations.

## Concrete examples and numerical check

The transform of $g$ is a positive scalar multiple of $F*F$, strictly positive on the open ball and zero outside its closure. Dividing the distributional Fourier identity on the open ball is legitimate. Compressing the set strictly enlarges this ball in reciprocal space, removing the possible problem of distributions supported on the old spectral boundary. At compression factor one the original identity suffices. The midpoint estimate excludes distances at most $2\delta$ before compression, so all core energies remain zero throughout the interval. The example applies without a uniform gap in the Fourier transform up to its zero boundary.

I independently evaluated (23) by lower incomplete beta functions
$$
 M_t=V+bpA\mathrm B_t(1+p+d/2,-p),\qquad
 E_t=E_0+2kbpA\mathrm B_t(1+p+d/2,-2p).
$$
The integrals at $t<1$ are finite despite the negative second parameters. The Arb checks in [check_6138_density.py](check_6138_density.py) and [CHECK_6138.log](CHECK_6138.log) verified the displayed height lower bound in dimensions two and three, checked $2/[(1-q)D]=H$ at the sampled parameters, and bracketed each interior root by 55 dyadic bisections. In dimension three at $s=3/4$, $0.3671972118813019<t_*<0.3671972118813021$ and $1.0768426770153021<U_{t_*}(0)<1.0768426770153022$. The numerical calculations are auxiliary checks.
