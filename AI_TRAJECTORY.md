# AI Trajectory — PC-6138

- **Problem**: PC-6138 — *Conditions on pair potentials for macroscopic density convergence of ground-state configurations*
- **Contributor**: Bo Chen (University of Hong Kong, `@bochencs`)
- **Primary Model**: GPT-6 series (`xhigh`)
- **Harness**: Codex CLI (local analytical derivation, NumPy/SciPy + Arb ball-arithmetic verification, and independent adversarial reviews)
- **Trace file**: [`trace/session_trace.jsonl`](trace/session_trace.jsonl)
- **Sessions recorded**: 3 (`session_1_derivation`: 54 events; `session_2_review_pde`: 21 events; `session_3_review_foundations`: 7 events)
- **Total events**: 82 (`assistant_message`: 6, `reasoning_summary`: 3, `tool_call`: 47, `tool_output`: 26)
- **UTC time span**: `2026-12-19T12:50:39.418Z` to `2026-12-19T13:24:12.068Z`

## Summary of Sessions

1. **Primary derivation & verification (`session_1_derivation`, 54 events)**:
   - Proved two independent families of explicit sufficient hypotheses in arbitrary dimension $d \ge 1$ answering the macroscopic compactness question of Blanc–Lewin §1.4: (i) reflected-box compactness, ball limit, uniform density, and next-order energy for bare hard-core + $-r^{-d-s}$ tails (`TAIL.md`) and non-hard-core inverse-power potentials $Ar^{-p} - Br^{-d-s}$ ($p > d$, small $s > 0$) (`POWERS.md`); (ii) quadratic-form compactness for bounded continuous/singular/hard-core radial potentials (`PROOF.md`) and complete density profile + exact sharp nonuniform-density transition at $2^{1+s}(1-s)=1$ ($s \approx 0.69009307$ in $d=3$) (`DENSITY.md`).
   - Built and ran four verification scripts (`check.py`, `check_tail.py`, `check_6138_density.py`, `check_6138_tail.py`) covering 50-digit Arb ball-arithmetic intervals, chord integrals, reflected distances, and Neumann cutoff lower sums.
2. **Independent mathematical audits (28 events across review sessions)**:
   - Completed six independent mathematical review passes (`AUDIT_FOUNDATIONS.md`, `AUDIT_PDE.md`, `AUDIT_PROFILE_FOUNDATIONS.md`, `AUDIT_PROFILE_PDE.md`, `AUDIT_TAIL_FOUNDATIONS.md`, `AUDIT_TAIL_PDE.md`) auditing all estimates, boundary terms, non-hard-core removal, and fractional torsion obstacle inequalities.

## Privacy & Hygiene

The exported trace in `trace/session_trace.jsonl` contains only sanitized problem-specific derivation, verification, and audit events for PC-6138, with all local machine paths, credentials, unrelated tasks, and user/system wrapper prompts removed.
