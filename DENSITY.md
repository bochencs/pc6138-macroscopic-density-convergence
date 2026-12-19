# The full density profile and a transition inside the ball

This strengthens the ball and bounded-density theorem in [the main proof](PROOF.md). We solve its continuum problem explicitly under a range condition on the allowed densities, and prove a sharp criterion for constancy under a weaker hypothesis. We also specify potentials for which both regimes occur.

## 1. Result

Use the notation of (1)–(4) there. Put $p=s/2$, $q=s/d$, $V=|B_1|$, $\sigma=dV$, $k=\sigma/s$, and $b=1/[p\,\mathrm B(p,1-p)]$, with $\mathrm B$ the beta function. In this note $V$ denotes a volume. Write
$$
 H(d,s)=\frac{2^{1+s}\sqrt\pi\,\Gamma((d-s)/2)}
                 {\Gamma(d/2)\Gamma((1-s)/2)} .                      \tag{15}
$$

* If $H\ge1$, the limit is the uniform ball at the least possible density $\theta$. This conclusion holds for every admissible $\mathcal D$.
* If $H<1$ and $\theta$ is a right accumulation point of $\mathcal D$, no limiting density is constant on its support.
* For a range of allowed densities specified below, the following profile gives the **unique** limit up to translation in either regime. Write $z=|x|^2$. For $0\le t<1$ let
$$
 U_t(x)=\mathbf1_{\{z<1\}}+
       bp\int_0^t (v-z)_+^p (1-v)^{-p-1}\,dv,\qquad
 M_t=\int U_t,\quad E_t=\mathcal Q(U_t),\quad c_t=k(1-t)^{-p}.         \tag{16}
$$
Take $t_*=0$ for $H\ge1$. Otherwise let $t_*$ be the unique root in $(0,1)$ of
$$
                        2 c_t M_t=(1-q)E_t .                         \tag{17}
$$
If $[\theta,\theta U_{t_*}(0)]\subset\mathcal D$, every sequence in the main theorem admits translations such that the **full sequence** converges weakly to
$$
 u(x)\,dx=\theta U_{t_*}(x/r_*)\,dx,\qquad
 r_*=(\theta M_{t_*})^{-1/d},\qquad
 I=\theta^{1+q}\frac{E_{t_*}}{M_{t_*}^{1-q}} .                       \tag{18}
$$
When $t_*>0$ the density decreases strictly from the center out to radius $r_*\sqrt{t_*}$. From there to the boundary it is constant at $\theta$. The formulas below evaluate (17) by scalar integrals only.

In dimension one $H=2^{1+s}$. For each $d\ge2$ there is one transition value $s_c\in(0,1)$ where $H=1$. Indeed $H$ goes from 2 to 0. The logarithmic derivative is $\log 2+[\psi((1-s)/2)-\psi((d-s)/2)]/2$ with $\psi$ the logarithmic derivative of $\Gamma$. It is strictly decreasing in $s$, since $\psi'(x)=\sum_{j\ge0}(x+j)^{-2}$ is strictly decreasing in $x>0$. The initial derivative of $\log H$ is zero for $d=2$ by the duplication formula and is negative for $d>2$. In three dimensions $H=2^{1+s}(1-s)$. Thus $s=1/2$ gives a uniform droplet, whereas $s=3/4$ gives a nonconstant one for the examples below.

## 2. An elementary ball identity

Let
$$
 Lf(x)=\int_{\mathbb R^d}\frac{f(x)-f(y)}{|x-y|^{d+s}}\,dy,\qquad
 T_v(x)=(v-|x|^2)_+^p .
$$
The integrals here are ordinary integrals at locally Lipschitz points, since $s<1$. We use the classical fractional torsion identity, a special case of [Dyda, Theorem 1](https://arxiv.org/abs/1103.3387). Here is a derivation with the constants for our operator.
$$
                     L T_v(x)=k/b\qquad (|x|^2<v).                   \tag{19}
$$

First take $d=1$, $v=1$ and $-1<x<1$. Integrating by parts on both sides of $x$ gives
$$
 \int_{-1}^1 y(1-y^2)^{p-1}\operatorname{sgn}(y-x)|y-x|^{-2p}\,dy .
$$
There is no contribution at $x$ because $2p<1$, and the power at the endpoints has an integrable derivative. The same integral with the factor $y$ replaced by 1 vanishes. In fact $y=(x+h)/(1+xh)$ makes that integrand times $dy$ a constant multiple of the odd function $(1-h^2)^{p-1}\operatorname{sgn}(h)|h|^{-2p}$ times $dh$ on $(-1,1)$. We may therefore replace $y$ by $y-x$ in the displayed formula. The result
$$
                  \int_{-1}^1 (1-y^2)^{p-1}|y-x|^{1-2p}\,dy
$$
is constant, since its derivative is the vanishing integral times $-(1-2p)$. Differentiation follows by local integrability of the derivative of the power kernel, splitting off the two endpoints where the kernel is smooth locally in $x$. Evaluation at $x=0$ gives $\mathrm B(1-p,p)$.

In dimension $d$ integrate over the unoriented lines through $x$ by taking half the full angular integral over the sphere and both signs of the radial coordinate. On each line $T_v$ is a translated and rescaled copy of the one-dimensional power with factor equal to the chord half-length to power $2p$. The kernel cancels this factor by scaling. The answer is $(\sigma/2)\mathrm B(1-p,p)=k/b$.

## 3. Obstacle inequality without an unknown contact constant

We claim that, within the open unit ball,
$$
   LU_t=c_t\quad\text{on } z<t,\qquad
   LU_t\ge c_t\quad\text{on } t\le z<1 .                            \tag{20}
$$
For fixed $t<1$ the excess over the indicator in (16) is globally Lipschitz. In the variable $z$, the integral of the absolute derivative is controlled by $C_t\int_z^t(v-z)^{p-1}dv$ for $z<t$.

Fix $x$ with $z<1$. For $z<t_1<t_2<1$, (19) implies
$$
             L(U_{t_2}-U_{t_1})(x)=c_{t_2}-c_{t_1}.
$$
Indeed the powers are uniformly smooth on some neighborhood of $x$ for $v\in[t_1,t_2]$, so the integrals can be exchanged. It follows that $LU_t(x)-c_t$ is independent of $t$ for $t>z$. To determine it, integrate (16) by parts. For $z<t$,
$$
 U_t(x)-b(1-t)^{-p}T_t(x)
  =1-bp\int_0^{(t-z)/(1-z)}
                h^{p-1}(1-h)^{-p}\,dh .                              \tag{21}
$$
This difference is 1 for $t\le z<1$ and zero for $z\ge1$. It lies between zero and one everywhere, tends to zero almost everywhere as $t\uparrow1$, and converges to zero in $C^1$ on each compact subset of the open unit ball. For the derivative use $1-(t-z)/(1-z)=(1-t)/(1-z)$, giving a bound $O((1-t)^{1-p})$ on compacts. By dominated convergence near and away from $x$, applying $L$ to the difference gives a quantity tending to zero. By (19) this is the very constant $LU_t(x)-c_t$ for $t>z$. Thus it is zero.

For $0\le t<z$ the value $U_t(x)=1$ stays fixed while all other values increase weakly with $t$. Hence $LU_t(x)-c_t$ decreases. At $t=z$ it is zero by continuity in $t$ from above, using the uniform local Lipschitz bound on compact parameter intervals in $[0,1)$. This proves (20), including $t=0$.

## 4. Optimizing on one ball and over its radius

For bounded functions $f\ge1$ a.e. on $B_1$ and zero outside it, of finite energy, (20) gives
$$
 \mathcal Q(f)\ \ge\
     E_t+2c_t\left(\int f-M_t\right)+\mathcal Q(f-U_t).              \tag{22}
$$
Indeed the mixed form is $\int_{B_1}(f-U_t)LU_t$. Absolute integrability for this integration by parts follows from the interior Lipschitz estimate, boundedness and the finite cross-boundary integral for $s<1$. Where $LU_t>c_t$ we have $U_t=1$, so the excess contribution is nonnegative. Thus $U_t$ uniquely minimizes at mass $M_t$, since a zero-energy integrable difference vanishes.

With $A=\int_{B_1}(1-|x|^2)^p\,dx=(\sigma/2)\mathrm B(d/2,p+1)$,
$$
 M_0=V,\qquad
 M'_t=bpA\,t^{p+d/2}(1-t)^{-1-p},\qquad
 E_t=E_0+2\int_0^t c_v M'_v\,dv.                                    \tag{23}
$$
The mass formula follows from (16) by scaling. It gives a continuous, strictly increasing bijection from $[0,1)$ onto $[V,\infty)$. For the energy formula apply (22) in both directions to $U_t,U_{t+h}$ for $h>0$. The slope of energy versus mass between these two points is between $2c_t$ and $2c_{t+h}$. This proves the formula, including continuity at zero.

For any limiting density in the main proof the support is a ball and the density there is between $\theta$ and a finite constant. Center and rescale its ball to the unit ball, dividing heights by $\theta$, to obtain a competitor $f$ in (22) with some mass $M$. Its previous radius was $(\theta M)^{-1/d}$. Its previous energy was $\theta^{1+q}\mathcal Q(f) M^{-(1-q)}$. Dropping the other restrictions on the heights bounds this from below by the minimum over $t$ in (18). For $t>0$ the sign of the derivative of $E_t M_t^{-(1-q)}$ is the sign of
$$
 G(t)=2c_t M_t-(1-q)E_t,\qquad
 G'(t)=2c'_t M_t+2q c_t M'_t>0.
$$
Moreover $G(t)\to+\infty$ by integrating $G'\ge2Vc'_t$. If $G(0)\ge0$ the unique optimum is $t=0$. Otherwise it is the single root (17). Whenever the proposed range of heights is allowed, equality is attained and (22) gives uniqueness up to translation. As at the end of §5 of the main proof, subsequential uniqueness gives the translated full-sequence conclusion.

It remains to compute $E_0$. At $x$ in the ball $L\mathbf1_{B_1}(x)=K_1(x)$ in the notation of §5, and $K_1(0)=k$. In polar coordinates centered at $x$, $K_1(x)/k$ is the directional average of the inverse $s$ power of the distance to the boundary. To integrate this over $x$ choose one fixed direction by rotational symmetry and integrate along parallel chords. With the singleton integral equal to one for $d=1$, this yields
$$
 D:=\frac{E_0}{Vk}
   =\frac{2^{1-s}}{(1-s)V}\int_{B_1^{d-1}}
                     (1-|y|^2)^{(1-s)/2}\,dy
   =\frac{2^{-s}\Gamma(1+d/2)\Gamma((1-s)/2)}
            {\sqrt\pi\,\Gamma(1+(d-s)/2)} .                          \tag{24}
$$
Hence $G(0)\ge0$ exactly when $2/[(1-q)D]=H\ge1$.

For $H<1$, just the right accumulation hypothesis excludes every constant-density limit. Choose a small ball $A_0$ about zero in $B_1$ with $2\int_{A_0}K_1<(1-q)|A_0|E_0/V$ by continuity at zero. Put $f=U_0+h\mathbf1_{A_0}$ along a sequence of positive $h\to0$ with $\theta(1+h)\in\mathcal D$. The quotient
$$
       \frac{E_0+2h\int_{A_0}K_1+h^2\mathcal Q(\mathbf1_{A_0})}
            {(V+h|A_0|)^{1-q}}
$$
has strictly negative derivative at zero. After spatial scaling it beats the uniform ball at height $\theta$. All larger constant heights have strictly higher ball energies, proportional to height to power $1+q$. This proves the claim.

## 5. Explicit potentials with the required density range

In dimensions two and three choose any smooth radial Fourier bump $F$, equal to 1 on $B_{0.495}$, positive in $B_{0.499}$, zero outside, and between 0 and 1 throughout. For example one can join the plateaus using the smooth step $h(x)/(h(x)+h(1-x))$ with $h(x)=\exp(-1/x)$ for $x>0$ and zero otherwise. Use $g=|\check F|^2/\int F^2$ as in §1. Then $\widehat g$ is strictly positive on $B_{0.998}$ with support in the closed ball of that radius. With $\delta=1/50$, for $|x|\le\delta$,
$$
       g(x)\ge \cos^2(\pi\delta)\frac{(\int F)^2}{\int F^2}
                    \ge\cos^2(\pi\delta)|B_{0.495}|>\tfrac12 .
$$
The first bound uses the cosine transform, the second uses $F^2\le F$. Take **any** core as in the main proof with $W=0$ for
$$
                    r\ge 2\delta\, U_{t_*}(0)^{-1/d} .
$$
This prescription depends only on $s,d$ and (16)–(17). The unit lattice satisfies (2), so $\theta\le1$. A configuration $Y$ realizing $\theta$ cannot have two points at distance at most $2\delta$, since they alone would contribute more than one to its convolution at their midpoint.

As a tempered distribution the Fourier transform of its counting measure agrees with $\theta\delta_0$ on $B_{0.998}$, by dividing the Fourier transform of (2) on that open ball. For $U_{t_*}(0)^{-1/d}\le\lambda<1$, the transform of the counting measure of $\lambda Y$ agrees with $\lambda^{-d}\theta\delta_0$ on the larger open ball $B_{0.998/\lambda}$. This contains the entire support of $\widehat g$, so the compressed set has constant convolution $\lambda^{-d}\theta$. Its pair distances still cost zero core energy. The endpoint $\lambda=1$ is the original set. Thus the entire interval required by (18) is allowed. In particular the examples can have a hard core, an inverse-power core or a bounded continuous core. One can use the same $g,W$ at two specified values of $s$ by choosing the smaller of their two permissible core ranges.

