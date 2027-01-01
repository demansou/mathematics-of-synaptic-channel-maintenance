# Lean 4 mathematical model

Formal statements in `Spectrin.lean` are exact implications of explicitly defined scalar models, not claims that the empirical assays meet their assumptions. See [the mathematical analysis](../docs/math.md).

Install Elan, Git, and a working network connection for initial dependencies. Run:

```sh
cd lean
lake update
lake exe cache get Mathlib.Data.Real.Basic Mathlib.Algebra.Order.Field.Basic Mathlib.Tactic.Ring Mathlib.Tactic.Linarith Mathlib.Tactic.Positivity Mathlib.Tactic.NormNum
lake build
lake env lean Audit.lean
```

The toolchain is Lean 4.19.0 and Mathlib is pinned to the matching v4.19.0 commit. Audit.lean lists axiom dependencies for all nine results.

Verified locally using the pinned dependencies in a clean temporary project with cached Mathlib artifacts. See [verification.txt](verification.txt); all nine results compiled with only standard Lean foundations.
