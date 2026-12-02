import Mathlib

/-!
Negative control for the Comparator run. NOT part of the same-base branch.

This is `ComparatorChallenges/PiSameBase.lean` with one change: the first hypothesis `1 < ν`
is weakened to `1 ≤ ν`. The solution module does not prove this statement (and it is false:
the exponent 1 cannot be reached for any real number). Comparator must reject it. If Comparator
accepted this file, its "accept" on the real challenge would mean nothing.
-/

namespace OAI

namespace PiExponent

namespace SameBase

theorem main :
  (∀ g : ℕ, 2 ≤ g → ∀ ν : ℝ, 1 ≤ ν → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → ∀ p : ℤ,
    ((g : ℝ) ^ n) ^ (-ν) < |Real.pi - (p : ℝ) / (g : ℝ) ^ n|) ∧
  (∀ g : ℕ, 2 ≤ g → ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
    (∃ k : ℕ, n < k ∧ k ≤ n + ⌈ε * n⌉₊ ∧ ⌊Real.pi * (g : ℝ) ^ k⌋₊ % g ≠ 0) ∧
    (∃ k : ℕ, n < k ∧ k ≤ n + ⌈ε * n⌉₊ ∧ ⌊Real.pi * (g : ℝ) ^ k⌋₊ % g ≠ g - 1)) := by
  sorry

end SameBase

end PiExponent

end OAI
