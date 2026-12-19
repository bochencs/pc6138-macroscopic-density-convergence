# Ground-state density from fixed pair interactions in any dimension

**PC-6138.** Two independent sets of sufficient conditions answer the compactness question in [Blanc and Lewin, §1.4](https://arxiv.org/pdf/1504.01153#page=7). The common conclusion includes bounded density, compact support and full mass up to translations. All laws are fixed before sending the number of particles to infinity.

## Main theorem and direct examples

Read [the reflected-box proof](TAIL.md) first. It gives the full limiting ball, uniform density and the next-order energy for a hard core with an attractive tail $-r^{-d-s}$ and arbitrary short-range modifications obeying (1), with $s$ sufficiently small and positive. It only uses minimal assumptions on the wells. [Two inverse powers](POWERS.md) removes the imposed core for $A r^{-p}-B r^{-d-s}$, any $p>d$ and all sufficiently small positive $s$ depending on $p,d$. The usual three-dimensional 12–6 exponents are outside this theorem. The least bulk density is defined by a limit in (8). Evaluation of this number for general potentials can require separate microscopic information.

[The earlier planar result](https://github.com/OpenRSI-Foundation/physics-commons/issues/3140) and [its review](https://github.com/OpenRSI-Foundation/physics-commons/issues/3333) treat a different family of wells and control even the extreme particle positions. [Kubin and Ponsiglione, Eq. (1.3)](https://cvgmt.sns.it/media/doc/paper/4643/gammaconvergenzaFINAL.pdf#page=3) derive round aggregates and a fractional perimeter in a related singular scaling. At exponent $d+s$, $0<s<1$, they separate the microscopic hard sphere scale from the onset of the power attraction by a growing ratio. Our argument allows both scales to coincide, including the bare hard core followed immediately by attraction. The reflection estimate retains the true bulk energy and identifies the lowest admissible bulk density. We infer no microscopic optimal packing result.

The two [first](AUDIT_TAIL_FOUNDATIONS.md) and [second](AUDIT_TAIL_PDE.md) independent local audits include the removal of the auxiliary hard core. [The reflected image checks](check_6138_tail.py) exercise padding, inverse images and bounds on the Neumann multiplier. [An independent test](check_tail.py) uses the one-dimensional case, where consecutively spaced particles minimize the hard-core inverse-power law. Indeed each distance between ordered particles with index gap $j$ is at least $j$, with all equalities simultaneously feasible. In that case the excess above $-N\zeta(1+s)$ is
$$
 N\sum_{j\ge N} j^{-1-s}+\sum_{j=1}^{N-1} j^{-s}
   =N^{1-s}/[s(1-s)]+O_s(1),
$$
exactly the coefficient in (2) for an interval of length one. This independent one-dimensional check holds for all $0<s<1$.

## Additional theorem, including bounded continuous interactions

The [quadratic-form construction](PROOF.md) gives a second class. It permits bounded continuous interactions and proves round support for all $0<s<1$. The [full profile](DENSITY.md) gives a sharp transition to nonuniform density for explicit examples. This part uses different hypotheses, and its density transition does not follow from the hard-core tail theorem. See the [companion guide](README.md) for these hypotheses, its two pairs of independent reviews and checks. The two families are bundled for one question.

## Replay

Use **bash REPLAY.sh**. This checks file digests and runs the four supplied Python programs with NumPy, SciPy and python-flint. Auxiliary logs are [here](CHECK_6138_TAIL.log) and [here](check_tail.log). The numerical and algebraic tests check individual steps, in addition to the analytical proofs and their local AI reviews. There is no external evaluation or platform grade for this package.
