import OAI.NumberTheory.PiExponent.Main
import OAI.NumberTheory.PiExponent.SameBase.Main

-- Final gate: Theorem A and Corollary B compile with no sorry and only the three standard
-- axioms; OpenAI's theorem is untouched.
-- Run from openai-math/lean:  lake env lean ../../checks/FinalChecks.lean

#check @OAI.PiExponent.SameBase.main
#print axioms OAI.PiExponent.SameBase.main
#print axioms OAI.PiExponent.SameBase.pi_power_base_lower_bound
#print axioms OAI.PiExponent.SameBase.pi_digit_run_bound
#print axioms OAI.PiExponent.main

-- The statement of the Comparator challenge, copied verbatim from
-- ComparatorChallenges/PiSameBase.lean, is proved by the solution module.
example :
  (∀ g : ℕ, 2 ≤ g → ∀ ν : ℝ, 1 < ν → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → ∀ p : ℤ,
    ((g : ℝ) ^ n) ^ (-ν) < |Real.pi - (p : ℝ) / (g : ℝ) ^ n|) ∧
  (∀ g : ℕ, 2 ≤ g → ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
    (∃ k : ℕ, n < k ∧ k ≤ n + ⌈ε * n⌉₊ ∧ ⌊Real.pi * (g : ℝ) ^ k⌋₊ % g ≠ 0) ∧
    (∃ k : ℕ, n < k ∧ k ≤ n + ⌈ε * n⌉₊ ∧ ⌊Real.pi * (g : ℝ) ^ k⌋₊ % g ≠ g - 1)) :=
  OAI.PiExponent.SameBase.main

-- Base 10, exponent 1.01, as a plain special case.
example : ∃ N : ℕ, ∀ n : ℕ, N ≤ n → ∀ p : ℤ,
    ((10 : ℝ) ^ n) ^ (-(1.01 : ℝ)) < |Real.pi - (p : ℝ) / (10 : ℝ) ^ n| := by
  have h := OAI.PiExponent.SameBase.main.1 10 (by norm_num) 1.01 (by norm_num)
  simpa using h

-- The exponent 1 itself is impossible, for every real number: the statement is sharp.
#check @OAI.PiExponent.SameBase.not_eventually_inv_pow_lt
