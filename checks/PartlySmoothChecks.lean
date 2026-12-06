import OAI.NumberTheory.PiExponent.Main
import OAI.NumberTheory.PiExponent.SameBase.Main
import OAI.NumberTheory.PiExponent.SameBase.PartlySmoothMain

-- Gate for the partly smooth theorem: it compiles with no sorry and only the three standard
-- axioms, and Theorem A's `main` and OpenAI's `main` are untouched.
-- Run from openai-math/lean:  lake env lean ../../checks/PartlySmoothChecks.lean

#check @OAI.PiExponent.SameBase.partly_smooth_main
#print axioms OAI.PiExponent.SameBase.partly_smooth_main
#print axioms OAI.PiExponent.SameBase.pi_partly_smooth_lower_bound
#print axioms OAI.PiExponent.SameBase.eventually_partlySmooth_lower_bound
#print axioms OAI.PiExponent.SameBase.partlySmooth_determinant_bounds_inconsistent
#print axioms OAI.PiExponent.SameBase.exists_partlySmooth_parameters
#print axioms OAI.PiExponent.SameBase.selectedMinor_partlySmooth_arithmetic_lower_bound
#print axioms OAI.PiExponent.SameBase.selectedMinor_partlySmooth_clearing_bound
#print axioms OAI.PiExponent.SameBase.cleared_selectedMinor_expansion_of_factor
#print axioms OAI.PiExponent.SameBase.shift_log_cost_lower_of_share
#print axioms OAI.PiExponent.SameBase.powerBaseLowerBound_of_partlySmooth
#print axioms OAI.PiExponent.SameBase.allDenominators_of_partlySmooth
#print axioms OAI.PiExponent.SameBase.main
#print axioms OAI.PiExponent.main

-- The statement, written out in Mathlib terms only, is proved by the new module.
example :
  ∀ g : ℕ, 2 ≤ g → ∀ δ ν : ℝ, 0 ≤ δ → δ ≤ 1 → 1 + δ < ν → ∃ Q : ℕ, ∀ c n : ℕ, 1 ≤ c →
    Q ≤ c * g ^ n → (c : ℝ) ≤ ((c : ℝ) * (g : ℝ) ^ n) ^ δ → ∀ p : ℤ,
      ((c : ℝ) * (g : ℝ) ^ n) ^ (-ν) < |Real.pi - (p : ℝ) / ((c : ℝ) * (g : ℝ) ^ n)| :=
  OAI.PiExponent.SameBase.partly_smooth_main

-- δ = 0: the new theorem gives Theorem A's statement for π again (the cofactor is 1).
example :
  ∀ g : ℕ, 2 ≤ g → ∀ ν : ℝ, 1 < ν → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → ∀ p : ℤ,
    ((g : ℝ) ^ n) ^ (-ν) < |Real.pi - (p : ℝ) / (g : ℝ) ^ n| :=
  OAI.PiExponent.SameBase.powerBaseLowerBound_of_partlySmooth Real.pi
    OAI.PiExponent.SameBase.pi_partly_smooth_lower_bound

-- δ = 1: the new theorem covers every denominator, for exponents above 2 (take n = 0). This is
-- the bound of OpenAI's `OAI.PiExponent.main`, first part, with natural denominators.
example :
  ∀ ν : ℝ, 2 < ν → ∃ Q : ℕ, ∀ q : ℕ, Q ≤ q → ∀ p : ℤ,
    (q : ℝ) ^ (-ν) < |Real.pi - (p : ℝ) / (q : ℝ)| :=
  OAI.PiExponent.SameBase.allDenominators_of_partlySmooth Real.pi
    OAI.PiExponent.SameBase.pi_partly_smooth_lower_bound

-- A case strictly between the two: base 10, δ = 1/2, exponent 8/5. Denominators c * 10 ^ n
-- whose cofactor c is at most the square root of the denominator.
example : ∃ Q : ℕ, ∀ c n : ℕ, 1 ≤ c → Q ≤ c * 10 ^ n →
    (c : ℝ) ≤ ((c : ℝ) * (10 : ℝ) ^ n) ^ (1 / 2 : ℝ) → ∀ p : ℤ,
      ((c : ℝ) * (10 : ℝ) ^ n) ^ (-(8 / 5) : ℝ) <
        |Real.pi - (p : ℝ) / ((c : ℝ) * (10 : ℝ) ^ n)| := by
  obtain ⟨Q, hQ⟩ := OAI.PiExponent.SameBase.partly_smooth_main 10 (by norm_num) (1 / 2) (8 / 5)
    (by norm_num) (by norm_num) (by norm_num)
  refine ⟨Q, fun c n hc hQc hcδ p => ?_⟩
  have h := hQ c n hc hQc (by exact_mod_cast hcδ) p
  exact_mod_cast h
