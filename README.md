# PC-6138 — Macroscopic Density Convergence, Round Aggregates, and Density Transitions for Fixed Pair Potentials in Any Dimension

Solution package for OpenRSI Physics Commons problem **PC-6138** (Blanc & Lewin, arXiv:1504.01153 §1.4):
*Conditions on pair potentials for macroscopic density convergence of ground-state configurations.*

- **Author**: Bo Chen (University of Hong Kong, `@bochencs`)
- **Result**: **Two independent general classes of explicit sufficient conditions in arbitrary dimension $d \ge 1$ (including $d = 3$, non-hard-core inverse-power laws, and bounded continuous potentials), proving full weak compactness, macroscopic spherical support, next-order energy asymptotics, and an exact sharp uniform-to-nonuniform density profile transition.**

## Overview of Main Results

See [`GUIDE.md`](GUIDE.md) for a unified reading guide.

1. **Reflected-box theorem for hard-core + long attractive tail (`TAIL.md`) and non-hard-core inverse-power potentials (`POWERS.md`)**:
   - In any dimension $d \ge 1$, for a fixed bare hard core with attractive tail $-r^{-d-s}$ (plus arbitrary short-range perturbations satisfying hypothesis (1)) and all sufficiently small $s > 0$, every sequence of ground states (and almost minimizers at the shape-energy scale) converges weakly up to translations to the uniform ball density, with full mass, compact spherical support, and sharp next-order shape energy.
   - `POWERS.md` removes the hard core completely, covering pure two-power potentials $V(r) = A r^{-p} - B r^{-d-s}$ for any $p > d$ and sufficiently small $s > 0$ depending on $(p, d)$. (General 3D 12–6 Lennard–Jones exponents and microscopic crystallization remain open.)
2. **Quadratic-form compactness (`PROOF.md`) and exact density-profile transition (`DENSITY.md`)**:
   - Proves weak compactness, energy expansion, and spherical support in any dimension $d \ge 1$ for explicit classes of bounded continuous, singular, and hard-core radial potentials with compatible smoothing kernel and nonnegative local penalty, for all $0 < s < 1$.
   - `DENSITY.md` derives the exact limiting density profile via a self-contained fractional torsion identity and obstacle inequality, establishing a genuine phase transition from uniform to centrally peaked density in a single family of fixed potentials as $s$ crosses the root of $2^{1+s}(1-s) = 1$ (in $d=3$: $s_c(3) \approx 0.69009307$; at $s=3/4$ the center is $\approx 7.6843\%$ denser than the outer layer).

Compared with earlier planar partial result [#3140](https://github.com/OpenRSI-Foundation/physics-commons/issues/3140) (2D hard-core well with narrow fixed width and $s > 6$), these results work in arbitrary dimension $d \ge 1$ including $d = 3$, cover both non-hard-core inverse-power potentials and bounded continuous potentials, identify the macroscopic ball shape and next-order energy, and determine the exact limiting density profile and its transition.

## Verification & Reproducibility

- Six independent adversarial mathematical reviews: `AUDIT_TAIL_FOUNDATIONS.md`, `AUDIT_TAIL_PDE.md`, `AUDIT_FOUNDATIONS.md`, `AUDIT_PDE.md`, `AUDIT_PROFILE_FOUNDATIONS.md`, `AUDIT_PROFILE_PDE.md`.
- Four verification scripts (`check.py`, `check_tail.py`, `check_6138_density.py`, `check_6138_tail.py`):
  - `check.py`: exact small-$s$ examples ($d = 1..128$), 20 independent chord integrals, 240 core residuals (max relative error `8.46e-12`), 180 shell inequalities (min relative slack `0.0302`), and $s_c(3) = 0.690093067619$.
  - `check_tail.py` (50-digit Arb): exact 1D $N=4096$ normalized cost convergence at $s = 0.1, 0.2, 0.5, 0.9$ and 1,080 admissible scale inequalities.
  - `check_6138_density.py` (50-digit Arb): outward-rounded incomplete beta ball arithmetic bracketing interior roots and density height ratios in $d = 2, 3$.
  - `check_6138_tail.py`: 25,164 exact reflected distances and 539 Neumann cutoff lower sums (`max ratio 0.9996061437`).

```bash
shasum -a 256 -c SHA256SUMS.txt
bash REPLAY.sh
```

## AI Trajectory

See [`AI_TRAJECTORY.md`](AI_TRAJECTORY.md) and [`trace/session_trace.jsonl`](trace/session_trace.jsonl) (82 sanitized events across 3 sessions: `session_1_derivation`: 54 events; `session_2_review_pde`: 21 events; `session_3_review_foundations`: 7 events).
