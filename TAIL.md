# Round aggregates for a hard core with a slowly decaying attraction

## 1. Statement

We prove the compactness property in [Blanc and Lewin, §1.4, equation (14)](https://arxiv.org/pdf/1504.01153#page=7) for an entire class of radial interactions in any dimension. The hypothesis below places **no compatibility condition** on the short-range wells or on any infinite packing. In particular it includes just a hard core and an inverse power attraction. The law is fixed while the number of particles goes to infinity.

Fix $d\ge1$, $a\ge2$, $A\ge1$ and $\eta>0$. Let $V$ be lower semicontinuous on $[0,\infty)$, with
$$
 \begin{split}
 V(r)&=+\infty\quad(0\le r<1),\qquad V(r)\ge-A\quad(r\ge1),\\
 |V(r)+r^{-d-s}|&\le A r^{-d-1-\eta}\qquad(r\ge a).
 \end{split}                                                       \tag{1}
$$
Units of length and energy can of course be changed. There is $s_0=s_0(d,a,A,\eta)>0$ such that the following holds whenever $0<s<s_0$. For a finite configuration $X$ with counting measure $\mu_X$ write
$$
 E(X)=\sum_{i<j}V(|x_i-x_j|),\qquad E_N=\min_{|X|=N} E(X),
 \qquad e=\inf_{N\ge1} E_N/N .
$$
Define
$$
 Q(u)=\frac12\int_{\mathbb R^d}\int_{\mathbb R^d}
       |u(x)-u(y)|^2 |x-y|^{-d-s}\,dx\,dy .
$$

**Theorem.** The minima exist, $-\infty<e<0$, and there is a number $\theta>0$ depending on the potential such that, for the ball $B$ about zero of volume $1/\theta$,
$$
 E_N=eN+\frac12 Q(\theta\mathbf1_B)\,N^{1-s/d}
                               +o(N^{1-s/d}).                       \tag{2}
$$
For **every** sequence with $E(X_N)=E_N+o(N^{1-s/d})$, the empirical probabilities on the $N^{1/d}$ length scale converge weakly, after translation, to $\theta\mathbf1_B\,dx$. This is full-sequence convergence. In particular, every limit has bounded density, compact support, and full mass. No crystallization or bound on the position of the most distant outlier is asserted.

For example, one may take $V(r)=-r^{-d-s}$ on $[1,\infty)$ with the hard core below one. On $[1,a)$ one can even insert arbitrary additional positive barriers including infinite ones, or additional wells satisfying the lower bound. On $[a,\infty)$ the term added to the inverse power can change sign and need not be monotone. The theorem is asymptotic in the following order. After selecting any one sufficiently small *fixed* $s$, send $N$ to infinity.

### Outline

Cut space into cubes, reflect the content of each cube periodically, and allow a fixed padding so that the copies cannot incur any uncontrolled core energy. These are competitors for the bulk energy per particle. The leading cost of cutting and reflecting is the difference of two quadratic forms, one on all of space and one with Neumann reflection on cubes. Averaging the offset of the grid gives a nonnegative Fourier multiplier, sharp at wavelengths long compared with the cubes. This controls macroscopic energy and bounds how much a smoothed density can vary between different large scales.

At small $s$, long-range attraction forces every configuration with nearly optimal bulk energy per particle to have a nonvanishing second moment of the density at a fixed large scale. The comparison transfers this to all intermediate scales. A localization by cubes turns a lower bound on the second moment into a pointwise lower bound on the positive densities, with negligible mass lost. The *least* such density can then be sampled by cutting balls out of large configurations with nearly optimal bulk energy. This gives the matching upper bound, without identifying any preferred lattice.

### Preliminaries

Constants $C$ can change, and are uniform for $0<s\le1/2$ unless indexed by $s$. Put $\sigma=|\mathbb S^{d-1}|$. Every finite-energy set is 1-separated, so a ball of radius $r$ contains at most $C(1+r)^d$ sites. Summing negative parts by dyadic shells gives stability with bound $-CN/s$. The tail tends to zero from below. Two finite minimizing clusters can always be placed far enough apart to obtain strictly negative cross energy. Inducting on particle number thus gives strict binding and existence. Indeed in a minimizing sequence of fixed size take limits of all distances in $[0,\infty]$ along one subsequence. Bounded distance gives equivalence classes. Several classes contradict strict binding, and one gives compactness after a translation. Lower semicontinuity gives attainment. In particular $E_{m+n}\le E_m+E_n$ and $E_N/N\to e$ by subadditivity.

Write $\Delta(X)=E(X)-e|X|\ge0$. Use Fourier convention $\widehat f(\xi)=\int e^{-ix\cdot\xi} f(x)\,dx$ and $d\lambda(\xi)=(2\pi)^{-d}d\xi$. Fix an even nonnegative smooth probability density $g$ supported on the ball of radius $1/8$, and let $f=g*\mu_X$. Also fix a nonnegative even Schwartz probability density $\phi$ with Fourier support in the closed unit ball, obtained by squaring a real band-limited Schwartz function and normalizing. Put $\phi_r(x)=r^{-d}\phi(x/r)$ and $m_r=\phi_r*\mu_X$. For $r\ge1$ these densities have mass $M=|X|$ and are bounded uniformly by packing. All limits of configurations below are deterministic.


## 2. Comparing an arbitrary configuration with reflected boxes

Here is the main energy estimate. For every $L\ge2a+2$,
$$
 2\Delta(X)+\frac{C M}{s L}
 \ \ge\ c_{d,s}\int
 \left[|\xi|^s-(L/\pi)^{2-s}|\xi|^2\right]_+
                       |\widehat f(\xi)|^2\,d\lambda(\xi),           \tag{3}
$$
where $c_{d,s}=\int (1-\cos x_1)|x|^{-d-s}\,dx$ satisfies $c/s\le c_{d,s}\le C/s$. For the lower bound integrate over $|x_1|\ge1$ with $|x'|\le |x_1|$ on successive periods of the cosine. The upper bound follows by splitting at one. This normalization gives $Q(f)=c_{d,s}\int|\xi|^s|\widehat f|^2\,d\lambda$.

### 2.1. An averaged form inequality

Tile by cubes $C$ of side $L$, with a single uniform random shift in $[0,L)^d$. For a function on $C$ let $f_C^{\rm ext}$ be its even reflection at the faces, repeated with period $2L$ in every coordinate. Use
$$
 Q_C(f)=\tfrac12\int_C\int_{\mathbb R^d}
       |f(x)-f_C^{\rm ext}(y)|^2 |x-y|^{-d-s}\,dy\,dx .
$$
This is $c_{d,s}$ times the spectral Neumann form of order $s$ on $C$. Indeed the form is $2^{-d}$ times the integral over a full period in the first variable by reflection symmetry. Expanding the periodic function by its Fourier series and integrating the squared increments gives the Neumann cosine expansion on $C$ with weights $c_{d,s}|\pi j/L|^s$ for $j\in\mathbb N_0^d$. This argument also applies to complex functions with the modulus squared.

Let $q_L(\xi)=L^{-d} Q_{[0,L]^d}(e^{i x\cdot\xi})$. Then
$$
      \mathbb E\sum_C Q_C(f)
                   =\int q_L(\xi)|\widehat f(\xi)|^2\,d\lambda(\xi).
$$
In fact averaging the cube sum integrates over all translations of one cube with factor $L^{-d}$. Plancherel in the translation variable for the difference between the values at $x$ and the folded point of $y$, followed by Tonelli, gives the identity. For the plane wave the squared cosine coefficients divided by $L^d$ are probability weights. The average of $|\pi j/L|^2$ under these weights equals $|\xi|^2$ by the ordinary Neumann gradient form. This last identity also follows by periodic Parseval on the continuous piecewise smooth reflected wave. Concavity of $x^{s/2}$ gives $q_L(\xi)\le c_{d,s}|\xi|^s$. Since every nonzero frequency is at least $\pi/L$, we also have $q_L(\xi)\le c_{d,s}(L/\pi)^{2-s}|\xi|^2$. Consequently
$$
 \mathbb E\left[Q(f)-\sum_C Q_C(f)\right]
       \ \ge\ \text{right side of (3)}.                              \tag{4}
$$

### 2.2. Reflected competitors and the error at faces

Put $K(z)=|z|^{-d-s}$, $J(z)=(1\vee |z|)^{-d-s}$. Let $h_C$ range over the reflected image maps taking $C$ to the tiles in its own reflected tiling, indexed by $h\in\mathbb Z^d$ with $h=0$ the identity. In coordinates based at the lower corner, the $i$th coordinate of $h_C y$ equals $h_iL+y_i$ for even $h_i$ and $(h_i+1)L-y_i$ for odd $h_i$. Define
$$
 \begin{split}
 A_K(f)&=\sum_C\int_C\int_{C^c} f(x)f(y)K(x-y)\,dy\,dx,\\
 B_K(f)&=\sum_C\sum_{h\ne0}\int_C\int_C
                  f(x)f(y)K(x-h_Cy)\,dy\,dx .
 \end{split}
$$
Then
$$
                  Q(f)-\sum_C Q_C(f)= B_K(f)-A_K(f).                 \tag{5}
$$
Indeed inside-cell terms agree. In the outside integrals the squares without mixed products cancel because the kernel in $B_K$ summed over $h\ne0$ is symmetric in $x,y$ by inversion of image maps. The same symmetry after summation holds for $A_K$. All outside-square integrals are finite because $s<1$, by integration in the distance to the faces.

Now reflect each finite set $X_C=X\cap C$ separately in the faces of the cube obtained by padding $C$ by $a$ on every side. The resulting infinite configuration is periodic and has intertile distances at least $2a$. Write the padded maps as $h_C^+$. For $h\ne0$,
$$
 h_C^+y=h_C y+2a h,\qquad
 |x-h_C^+y|\ge |x-h_Cy|,\qquad
 |h|\le C(1+|x-h_Cy|/L).
$$
Each tile has identical specific energy by symmetry. Its energy counting all internal pairs once and every external interaction with weight $1/2$ is at least $e|X_C|$. To see this, restrict the repeated configuration to larger and larger whole blocks of tiles and divide by their number. Absolute summability of the external interactions gives the claimed limit, and each restriction satisfies the defining lower bound for $e$. Empty tiles contribute zero.


Write $A_V(X)$ for the ordered sum of the actual interactions across different cubes. Write $B_V^+(X)$ for the sum of $V(|x-h_C^+y|)$ over $C$, $x,y\in X_C$, $h\ne0$, including $x=y$. Subtract the sum of the periodic lower bounds from $E(X)$ to obtain
$$
                  2\Delta(X)\ge A_V(X)-B_V^+(X).                    \tag{6}
$$
We verify the error estimate
$$
 \mathbb E\!\left[B_K(f)-A_K(f)-A_V(X)+B_V^+(X)\right]
                                             \le C M/(sL).          \tag{7}
$$
Only a one-sided bound is required for the original pairs. This matters if they have large positive energies.

Here are details of all replacements in (7).

* First replace $K$ by $J$ in (5). At a point $x$ with $b(x)=\operatorname{dist}(x,\partial C)$, the integral of $K-J$ over $C^c$ is bounded by $\sigma\int_{b(x)}^1 r^{-1-s}\,dr$ with the integral taken as zero for $b(x)\ge1$. Both $f$ and the reflected functions are uniformly bounded. Since $\mathbb P\{b(x)\le r\}\le C r/L$ for $r\le1$, averaging and integrating against $f$ costs at most $CM/L$.
* In each cube smooth only its own particle measures by $g$, folding all escaping mass back by reflection. The resulting function $f'$ on $C$ is bounded by a uniform constant, since each site spreads by at most $1/8$ and only boundedly many reflected images meet any such small ball. Each site still has mass one entirely within its own cube. The total $L^1$ difference between $f'$ and $f$ is at most twice the number of sites within $1/8$ of a face. Its expectation is $O(M/L)$. The two symmetric kernels defining $A_J,B_J$ have row integrals bounded by $\int J\le C/s$. The expected error here is therefore $O(M/(sL))$.
* Replace each smeared site in $A_J(f')$ and $B_J(f')$ by its center. Each pair error is bounded by $C(1+r)^{-d-s-1}$ for unpadded center distance $r$, by the derivative bound on $J$. Replacing the negative of the original interaction by $J$ at that distance in the required upper bound on $-A_V(X)$ costs at most $C(1+r)^{-d-1-\eta}$ per pair by (1), increasing $C$ at bounded distances. For the padded interaction, its tail error has the same bound. The additional difference between $J$ at the padded and unpadded distances is bounded by
$$
                       C(1+r/L)(1+r)^{-d-s-1}
$$
  by the displayed bounds on $h_C^+$.
* To sum all these pair errors, consider a fixed center $x$ and a distance shell $r\in[R,2R)$ for dyadic $R\ge1$, including distances below one in the first shell. There are $O(R^d)$ potential partners, both for the actual pairs and for the reflected pairs. For the latter count, at radii up to $L$ a bounded number of image cubes meets the ball, each with separated sites. Above $L$ there are $O((R/L)^d)$ cubes with $O(L^d)$ sites each. A cross interaction in either sum requires $x$ to lie within $2R$ of a face, of probability at most $C\min(1,R/L)$. Thus the expected error per center is bounded by
$$
 C\sum_{R=1,2,4,\ldots}
       \min(1,R/L)\big[R^{-1-\eta}+(1+R/L)R^{-1-s}\big]
        \ \le\ C/(sL).
$$
This proves (7). The power of $L$ improves on $L^{-s}$. Combining (4)–(7) proves (3).

## 3. The least bulk density

We now define $\theta$ without choosing or classifying any infinite optimal states. Use only nonempty finite configurations of finite energy, denote $\tau_X=\Delta(X)/|X|$, and put
$$
 \theta=\lim_{\epsilon\downarrow0}\ 
  \inf_{\substack{r\ge1/\epsilon,\ X\\ r^s\tau_X\le\epsilon}}
                   \frac{\|m_r\|_2^2}{|X|}.                          \tag{8}
$$
The sets are nested and nonempty by subadditivity. Uniform boundedness of $m_r$ and $\int m_r=M$ give finiteness. We call a sequence $(X,r)$ satisfying $r\to\infty,\ r^s\tau_X\to0$ a bulk sequence at scale $r$. Along every such sequence the liminf of the ratio is at least $\theta$, and some such sequence attains $\theta$ in the limit.

### 3.1. Comparing smoothing lengths

There is a fixed $t_0$ such that for $t\ge t_0$,
$$
 \int_{1/(2t)\le|\xi|\le1/t}|\widehat\mu_X|^2\,d\lambda
                  \le C\left[s\,t^s\Delta(X)+M t^{s-1}\right].        \tag{9}
$$
Use (3) with $L=t$ and $|\widehat g|\ge1/2$ in that frequency range. The positive-part weight there is at least $c t^{-s}$. Dyadic summation for $t_0\le t\le T$ gives
$$
 \frac1M\int_{1/T\le|\xi|\le1/t}|\widehat\mu_X|^2\,d\lambda
                   \le C\left[T^s\tau_X+t^{s-1}\right].              \tag{10}
$$
Here $s/(1-2^{-s})$ is bounded. Also $M^{-1}\int_{|\xi|\le1/t_0}|\widehat\mu_X|^2\,d\lambda\le C$ by Plancherel on $f$ and packing.

In particular for any bulk sequence at scale $T$, if $r\to\infty$ and $r\le T$, then
$$
                       \|m_r-m_T\|_2^2=o(M).                       \tag{11}
$$
For fixed $b>1$ use (10) with $bT$ as upper length and $r$ as lower length. On $|\xi|\le1/(bT)$ both multipliers are within $O(1/b)$ of one, and on $|\xi|>1/r$ they both vanish. Finally let $b\to\infty$.


### 3.2. Positivity for sufficiently small $s$

The lattice of spacing $a$, restricted to growing cubes, gives
$$
                       e\le -\frac{\sigma}{2s}a^{-d}+C.             \tag{12}
$$
Indeed its infinite pair sum is absolutely convergent for fixed $s>0$, with the error in (1) summable uniformly. The sum of $|j|^{-d-s}$ over nonzero integer sites is $\sigma/s+O(1)$ by comparing to unit cubes outside a fixed ball, since the first derivative bound is summable uniformly. Also $a^{-s}=1+O(s)$.

Fix $t\ge t_0$ large but independent of $s$. For every configuration,
$$
 -2 E(X)\ \le\
           \big(\sigma/s+\sigma/d\big)\|m_t\|_2^2+C_t M .           \tag{13}
$$
Here $C_t$ is uniform in $s$. To verify it, use $-V\le J+C(1+r)^{-d-1-\eta}$ on allowed separations. The last term is summable per site by packing. The total $J$ sum, now including the diagonal, changes by at most $C_t M$ upon replacing the two measures by $m_t$. Indeed for a displacement $z$ the derivative estimate bounds the difference for initial distances $r>2+2|z|$ by $C|z|r^{-d-s-1}$. For smaller distances use the bound one and the number of sites $C(1+|z|)^d$. Integrate these bounds against the law of the difference of two independent displacements of density $\phi_t$. Finally $\int J=\sigma/s+\sigma/d$, so Young's inequality proves (13).

Equations (12)–(13) imply
$$
  \liminf \|m_t\|_2^2/M\ \ge\ a^{-d}-C'_t s
$$
on any bulk sequence, for fixed $s$. To pass to its scale $T\to\infty$, choose $0<\gamma<1$ so that $|\widehat\phi|\ge1/2$ on $B_\gamma$. The integral of $|\widehat\mu_X|^2$ over $|\xi|\le1/t$ bounds $\|m_t\|_2^2$ from above. Outside $B_{\gamma/T}$ its normalized contribution is at most $C[(T/\gamma)^s\tau_X+t^{s-1}]$ by (10). Thus
$$
              \liminf\|m_T\|_2^2/M
                 \ge \tfrac14(a^{-d}-C'_t s-C t^{-1/2}).
$$
Choose $t$ first and then $s_0$ small enough. This proves $\theta>0$. The universal test functions $g,\phi$ can be fixed once for each $d$, so the choice of $s_0$ is uniform over (1).

### 3.3. Localization turns a second moment into a pointwise floor

For every bulk sequence at scale $r$ and every $\delta>0$ we claim
$$
              \int_{\{m_r<\theta-\delta\}}m_r=o(M).                  \tag{14}
$$
Choose $\ell,T$ with $r\ll\ell\ll T$ and $T^s\tau_X\to0$, where $\ll$ here means that the ratio tends to zero. This is possible by taking both increasing factors sufficiently slowly. Tile by $\ell$-cubes with random offset. Let $v$ equal $\mu_X(C)/\ell^d$ on each cell $C$.

We may choose one offset such that simultaneously
$$
 \begin{split}
 \sum_C\left|\mu_X(C)-\int_C m_r\right|&=o(M),\\
 \|v-m_r\|_2^2&=o(M),\\
 \sum_{\text{ordered pairs across cells}} V_-(|x_i-x_j|)
                                       &\le C_s M\ell^{-s}.
 \end{split}                                                       \tag{15}
$$
In fact the expected total mass spread into *other* cells by the smoothing is $O(Mr/\ell)$ by the boundary crossing probability for each displacement. This bounds the first error up to a factor two, and we require this stronger spread bound too. The last expectation follows by dyadic summation of $\min(1,R/\ell)R^{-s}$ and the bounded negative part at short distances. Here $V_-=\max(-V,0)$. Markov gives an offset with both estimates up to a constant. The first estimate yields a squared $L^2$ error $o(M)$ between $v$ and the cell averages of $m_r$ by uniform boundedness. For the error from cell averaging itself, use (11) and replace $m_r$ by $m_T$. The squared error for $m_T$ is $O((\ell/T)^2 M)$ by the cube Poincaré inequality and its Fourier support. This proves (15).

Fix $0<\delta<\theta$. Let $D$ be the union of cells with $v<\theta-\delta/2$ and $Y$ the sites in them. By the last estimate, $\Delta(Y)+\Delta(X\setminus Y)\le\Delta(X)+C_s M\ell^{-s}$. If $|Y|$ were a positive fraction of $M$ on some subsequence, $(Y,r)$ would be a bulk sequence there. Yet its smoothed density $m_r^Y$ satisfies
$$
 \|m_r^Y\|_2^2
       \le \int_D m_r^2+o(M)
       \le \int_D v^2+o(M)
       \le (\theta-\delta/2)|Y|+o(M).
$$
The first bound uses nonnegative smoothing and the small mass spread from $D$ to its complement. The second uses (15) and Cauchy–Schwarz. This contradicts (8). Thus $|Y|=o(M)$, hence $\int_D m_r=o(M)$. Outside $D$ the region in (14) has volume $o(M)$ by (15), so (14) follows.

Along any bulk sequence with $\|m_r\|_2^2/M\to\theta$ we consequently have
$$
                    \int m_r |m_r-\theta|=o(M).                    \tag{16}
$$
Indeed the signed integral with $m_r-\theta$ in place of its absolute value is $o(M)$, and its negative part is $o(M)$ by (14) and then $\delta\downarrow0$.


## 4. Sampling a ball from nearly optimal bulk matter

Take a sequence realizing the limit in (8) at scales $T\to\infty$. Given **any** sequence of radii $R\to\infty$, we may choose its members far enough out that $T/R\to\infty$. In what follows $M$ always denotes the number of sites in this large source configuration, which can greatly exceed the desired particle number. Put $r=\sqrt R$. By (11), (16) holds for $m_r$ as well. Define
$$
 v_R(x)=\frac{\mu_X(B_R(x))}{|B_R|},\qquad
 h(z)=1-\frac{|B_1\cap(B_1+z)|}{|B_1|}.
$$
We have $\|v_R-m_r\|_2^2=o(M)$. Indeed replacing the counting measure in $v_R$ by $m_r$ costs $O(Mr/R)$ in $L^1$ by the symmetric difference bound for translated balls, and both functions are bounded. After that replacement, compare $m_r$ with $m_T$ by (11). Averaging $m_T$ on $R$-balls changes it in $L^2$ by at most $C(R/T)\sqrt M$ by the gradient estimate. This proves the assertion. In fact for every fixed $\delta>0$,
$$
                  \int_{\{|v_R-\theta|>\delta\}} v_R=o(M).           \tag{17}
$$
For clarity, small squared error alone need not give control of low-density mass. On $F=\{|m_r-\theta|\le \delta/2\}$ with $\delta<\theta$, the volume is $O_\delta(M)$, hence $\int_F|v_R-m_r|=o(M)$. Equation (16) gives $\int_F m_r=M-o(M)$. The equal total masses show that $\int_{F^c}v_R=o(M)$, and within $F$ use the squared error and boundedness. This proves (17).

A second consequence is the pair average
$$
 \frac{1}{MR^d}\sum_{i\ne j}
         w((x_i-x_j)/R)\ \longrightarrow\ \theta\int w,\qquad
 w(z)=h(z)|z|^{-d-s}.                                              \tag{18}
$$
Here is a detailed justification. For a compactly supported Lipschitz kernel $w_0$, include the diagonal at cost $O(R^{-d})$. Replacing both measures by $m_r$ gives error $O_{w_0}(r/R)$ in the normalized sum. For a fixed displacement difference $z$ of the two smoothing variables, each original site has at most $C_{w_0} R^d$ partners in the union of the original and displaced support balls by packing, and the kernel change is at most $C_{w_0}|z|/R$. Now use (11) to replace both factors by $m_T$, with error $o(1)$ by Young and Cauchy–Schwarz. Translating $m_T$ by any vector in the scaled support changes it by $O_{w_0}((R/T)\sqrt M)$ in $L^2$. Thus the result equals $(\|m_T\|_2^2/M)\int w_0+o(1)$. For $w$ in (18) we have $h(z)\le C\min(1,|z|)$ and $h$ Lipschitz. Discarding scaled distances below $\epsilon$ and above $1/\epsilon$ costs at most $C_s(\epsilon^{1-s}+\epsilon^s)$ in both the integral and the discrete sum by dyadic shells, packing and minimum separation. Using Lipschitz cutoffs between these regions proves (18).

For $X_x=X\cap B_R(x)$, integration over the center gives
$$
 \frac{\int\Delta(X_x)\,dx}{M|B_R|}
 =\tau_X-\frac1{2M}\sum_{i\ne j}V(|x_i-x_j|)h((x_i-x_j)/R)
 \le \frac{\theta}{2}R^{-s}\int w +o(R^{-s}).                        \tag{19}
$$
In the inequality we used $\tau_X=o(R^{-s})$ and (18). The signed error from (1) in this upper bound costs only $O(1/R)$ by the summable first moment of the tail error, and by the bounded negative part on $[1,a]$. Large positive interactions can only improve this bound. By Fubini
$$
                         \int w=\frac{Q(\mathbf1_{B_1})}{|B_1|}.
$$

Choose radii with $\theta|B_R|=(1-\epsilon)N$ for fixed $0<\epsilon<1/4$. Use the probability measure $v_R(x)\,dx/M$ on possible centers. By (17) a set of probability tending to one has $(1-2\epsilon)N\le |X_x|\le N$. Since $\Delta\ge0$, (19) bounds the mean excess **per particle** on that set by its right side times $1+o(1)$. Hence there are integers $m\in[(1-2\epsilon)N,N]$ with
$$
 E_m-em\le (1-\epsilon)^{-s/d}
        \left[\tfrac12Q(\theta\mathbf1_B)+o(1)\right] N^{1-s/d}.       \tag{20}
$$
Here we used $m\le N$ and the scaling of $Q$.

To make up the missing particles apply subadditivity to the remainder. First use one fixed $\epsilon$ in (20). Since $N-m\le2\epsilon N$, induction gives $0\le E_N-eN\le C_s' N^{1-s/d}$ for all $N$, increasing the constant for the finite starting range and putting $E_0=0$. The coefficient $C_s'$ now stays fixed. Use (20) again with arbitrary $\epsilon$ and charge at most $C_s'(2\epsilon N)^{1-s/d}$ for the remainder. Sending $\epsilon\downarrow0$ gives the upper bound in (2).


## 5. Lower bound and compactness of the actual aggregates

Consider any sequence as in the theorem. Now $M=N$ and write $R=N^{1/d}$. From §4, $\Delta(X_N)=O(R^{d-s})$. Choose $R^s\ll L\ll r\ll R$, using fixed powers of $R$. On $|\xi|\le1/r$ the weight in (3) is at least $(1-o(1))|\xi|^s$, and $|\widehat g|=1-o(1)$ uniformly there. The multiplier of $m_r$ vanishes outside this region and has absolute value at most one. Thus, with $u_N(x)=m_r(Rx)$,
$$
 \frac{2\Delta(X_N)}{R^{d-s}}+o(1)
          \ge (1-o(1))\frac{Q(m_r)}{R^{d-s}}
          =(1-o(1))Q(u_N).                                        \tag{21}
$$
Also $(X_N,r)$ is a bulk sequence. Consequently $u_N$ is bounded in $L^\infty$, has mass one, and satisfies for every $\delta>0$
$$
                    \int_{\{u_N<\theta-\delta\}}u_N\to0 .            \tag{22}
$$

We give the compactness argument to include configurations with arbitrarily far outliers. Let $v_N$ be the symmetric nonincreasing rearrangement of $u_N$. For nonnegative functions of finite energy and mass set $J_t(u)=\iint_{|x-y|<t}u(x)u(y)\,dx\,dy$. By layer integration of the nonnegative squared difference,
$$
 Q(u)=(d+s)\int_0^\infty t^{-d-s-1}
             \big[|B_t|\|u\|_2^2-J_t(u)\big]\,dt .
$$
The Riesz rearrangement inequality gives $J_t(v_N)\ge J_t(u_N)$ for every $t$, hence $Q(v_N)\le Q(u_N)$. Both sequences are compact locally in $L^2$ upon extraction. Indeed the total squared error of averaging on cubes of mesh $b$ is bounded by $C b^s Q$ by the variance identity, and finitely many averages suffice on each bounded set.

The rearranged functions still satisfy (22). Outside a fixed ball of volume greater than $2/\theta$ they are at most $\theta/2$ by monotonicity and mass one, so their tail mass tends to zero. Along a subsequence they converge in $L^1\cap L^2$ and a.e. to a function $v$ of mass one, whose positive values are at least $\theta$ a.e. by (22) and Fatou. Its positivity set is therefore a ball $B_\rho$ up to null sets.

For $s$ small enough depending only on $d$, among all such functions supported and at least $\theta$ on a ball of their own volume, the unique minimizer up to translation is $\theta\mathbf1_B$. Indeed put $K_\rho(x)=\int_{B_\rho^c} |x-y|^{-d-s}\,dy$ and denote its mean on the ball by $\overline K_\rho$. For $x\in B_\rho$ the distances beyond $2\rho$ are all counted, and none below $\rho-|x|$ are counted. Hence
$$
 \inf K_\rho\ge(\sigma/s)(2\rho)^{-s},\qquad
 \overline K_\rho\le(\sigma/s)\rho^{-s}
                          d\int_0^1 y^{d-1}(1-y)^{-s}dy .
$$
Decrease $s_0$ to have $2\inf K_\rho\ge\overline K_\rho$, possible by continuity at zero. Writing $v=\theta\mathbf1_{B_\rho}+z$ with $z\ge0$, the mixed term gives
$$
 Q(v)\ge\theta^2|B_\rho|\overline K_\rho+
                 2\theta(1-\theta|B_\rho|)\inf K_\rho
        \ge\theta\overline K_\rho\ge Q(\theta\mathbf1_B).
$$
The last inequality uses the strict scaling $\overline K_\rho\propto\rho^{-s}$ and $|B_\rho|\le1/\theta$. Equality requires the full possible volume and then $z=0$.

From (21), Fatou and the upper bound, both energies $Q(u_N),Q(v_N)$ converge to $Q(\theta\mathbf1_B)$ and $v=\theta\mathbf1_B$. This proves (2) upon taking exact minimizers. The nonnegative differences $J_t(v_N)-J_t(u_N)$ have weighted integral tending to zero, hence converge to zero for almost every $t>0$ on a further subsequence. For almost every $t$ greater than the diameter of $B$, it follows that $J_t(u_N)\to1$. For one such $t$, since $J_t$ averages the mass of $t$-balls centered under $u_N$, some such balls contain mass $1-o(1)$. Translate their centers to zero. Local compactness then yields, on a further subsequence, strong $L^1$ and $L^2$ convergence to a probability density $u$.

This $u$ has the same value distribution as $\theta\mathbf1_B$. For instance the integrals of $(u_N-c)_+$ and $(v_N-c)_+$ agree for all $c>0$ and pass to the limit. Thus $u=\theta\mathbf1_D$ for a set $D$ of volume $|B|$. Moreover $J_t(u)=1$ for almost every $t$ greater than the diameter of $B$, so the closed support has diameter at most that of $B$. Two more distant support points would have neighborhoods of positive mass contradicting that property. By the isodiametric inequality with its equality case, $D$ agrees with a ball up to null sets. Equivalently, take the closed convex hull $K$ of the support. Then $K-K$ is inside the ball of twice the radius of $B$ while $|K-K|\ge2^d|K|\ge2^d|B|$. Equality in Brunn–Minkowski forces central symmetry, and then $K-K$ is a translate of $2K$ and is the full larger ball.

Finally, against a Lipschitz test function of constant one the scaled empirical probability differs from $u_N\,dx$ by at most $(r/R)\int |x|\phi(x)\,dx=o(1)$. Along every subsequence the proof gives a further subsequence approaching the centered ball after translations. The infimum of bounded Lipschitz distance to the centered ball over translations must therefore tend to zero for the full sequence. Choosing translations within $1/N$ of this infimum proves the theorem.

