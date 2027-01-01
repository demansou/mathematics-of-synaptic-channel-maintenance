import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

/-! Conditional two-compartment and recurrence mathematics.
    None of the definitions assert a measured biological mechanism. -/

namespace Spectrin

/-- Local abundance inferred from a ratio under explicit denominator calibration. -/
def localAmount (ratio denominator : ℝ) : ℝ := ratio * denominator

/-- Non-junctional abundance inferred under calibrated conservation. -/
def otherAmount (total ratio denominator : ℝ) : ℝ :=
  total - localAmount ratio denominator

theorem local_loss_iff
    (r0 r1 a0 a1 : ℝ) (hr1 : 0 < r1) :
    localAmount r1 a1 < localAmount r0 a0 ↔
      a1 < r0 * a0 / r1 := by
  unfold localAmount
  rw [lt_div_iff₀ hr1]
  rw [mul_comm a1 r1]

theorem gain_under_constant_total
    (t r0 r1 a0 a1 : ℝ) :
    otherAmount t r1 a1 - otherAmount t r0 a0 =
      localAmount r0 a0 - localAmount r1 a1 := by
  unfold otherAmount localAmount
  ring

theorem other_gain_lower_bound (t0 t1 r0 r1 a0 a1 ε : ℝ)
    (h : t0 - ε ≤ t1) :
    localAmount r0 a0 - localAmount r1 a1 - ε ≤
      otherAmount t1 r1 a1 - otherAmount t0 r0 a0 := by
  unfold otherAmount
  linarith

/-- Same observed ratios and total, different localization histories. -/
theorem normalization_counterexample :
    localAmount 1 1 = 1 ∧ localAmount (1/2) 1 = 1/2 ∧
    otherAmount 2 1 1 = 1 ∧ otherAmount 2 (1/2) 1 = 3/2 ∧
    localAmount 1 1 = localAmount (1/2) 2 ∧
    otherAmount 2 1 1 = otherAmount 2 (1/2) 2 := by
  norm_num [localAmount, otherAmount]

/-- Ratio of a four-month decline following a one-month decline, under a constant
    per-month retention recurrence. -/
def declineRatio (q : ℝ) : ℝ := q + q^2 + q^3 + q^4

theorem decline_ratio_identity (q L x : ℝ) :
    (L + (x-L)*q) - (L + (x-L)*q^5) =
      ((L + (x-L)) - (L + (x-L)*q)) * declineRatio q := by
  unfold declineRatio
  ring

theorem declineRatio_strict (p q : ℝ) (hp : 0 ≤ p) (hpq : p < q) :
    declineRatio p < declineRatio q := by
  have hq : 0 ≤ q := le_trans hp (le_of_lt hpq)
  have hfactor : 0 < 1 + q + p + q^2 + q*p + p^2 +
      q^3 + q^2*p + q*p^2 + p^3 := by positivity
  have hm := mul_pos (sub_pos.mpr hpq) hfactor
  have hdiff : declineRatio q - declineRatio p =
      (q-p) * (1 + q + p + q^2 + q*p + p^2 +
       q^3 + q^2*p + q*p^2 + p^3) := by unfold declineRatio; ring
  rw [← hdiff] at hm
  linarith

theorem retention_unique (p q : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q)
    (heq : declineRatio p = declineRatio q) : p = q := by
  rcases lt_trichotomy p q with h | h | h
  · exact False.elim ((ne_of_lt (declineRatio_strict p q hp h)) heq)
  · exact h
  · exact False.elim ((ne_of_gt (declineRatio_strict q p hq h)) heq)

theorem decline_ratio_range (q : ℝ) (hq0 : 0 < q) (hq1 : q < 1) :
    0 < declineRatio q ∧ declineRatio q < 4 := by
  constructor
  · have h := declineRatio_strict 0 q (by norm_num) hq0
    norm_num [declineRatio] at h ⊢
    exact h
  · have h := declineRatio_strict q 1 (le_of_lt hq0) hq1
    norm_num [declineRatio] at h ⊢
    exact h

/-- An idealized fully preserved threshold endpoint does not identify
    the local channel pool; both hypothetical abundances pass. -/
theorem reserve_counterexample :
    (1/2 : ℝ) ≤ 1 ∧ (1/2 : ℝ) ≤ 3/5 ∧
      (3/5 : ℝ) < 1 := by norm_num

end Spectrin
