import OAI.NumberTheory.PiExponent.SameBase.Main
import OAI.NumberTheory.PiExponent.SameBase.SUnitsMain

-- Gate for the finite S-unit corollary: it compiles with no sorry and only the three standard
-- axioms, and Theorem A's `main` is untouched.
-- Run from openai-math/lean:  lake env lean ../../checks/SUnitsChecks.lean

#check @OAI.PiExponent.SameBase.s_units_main
#print axioms OAI.PiExponent.SameBase.s_units_main
#print axioms OAI.PiExponent.SameBase.pi_sUnit_lower_bound
#print axioms OAI.PiExponent.SameBase.pi_mixed_power_lower_bound
#print axioms OAI.PiExponent.SameBase.exists_base_of_prime_factors
#print axioms OAI.PiExponent.SameBase.primeFactorLowerBound_of_powerBaseLowerBound
#print axioms OAI.PiExponent.SameBase.sUnitLowerBound_of_powerBaseLowerBound
#print axioms OAI.PiExponent.SameBase.mixedPowerLowerBound_of_powerBaseLowerBound
#print axioms OAI.PiExponent.SameBase.main

-- The statement, written out in Mathlib terms only, is proved by the new module.
example :
  (∀ S : Finset ℕ, ∀ ν : ℝ, 1 < ν → ∃ Q : ℕ, ∀ q : ℕ, Q ≤ q →
    (∀ r : ℕ, r.Prime → r ∣ q → r ∈ S) → ∀ p : ℤ,
      (q : ℝ) ^ (-ν) < |Real.pi - (p : ℝ) / (q : ℝ)|) ∧
  (∀ g h : ℕ, 2 ≤ g → 2 ≤ h → ∀ ν : ℝ, 1 < ν → ∃ Q : ℕ, ∀ a b : ℕ, Q ≤ g ^ a * h ^ b →
    ∀ p : ℤ, ((g : ℝ) ^ a * (h : ℝ) ^ b) ^ (-ν) <
      |Real.pi - (p : ℝ) / ((g : ℝ) ^ a * (h : ℝ) ^ b)|) :=
  OAI.PiExponent.SameBase.s_units_main

-- Denominators 2^a * 3^b, exponent 1.01, as a plain special case.
example : ∃ Q : ℕ, ∀ a b : ℕ, Q ≤ 2 ^ a * 3 ^ b → ∀ p : ℤ,
    ((2 : ℝ) ^ a * (3 : ℝ) ^ b) ^ (-(1.01 : ℝ)) <
      |Real.pi - (p : ℝ) / ((2 : ℝ) ^ a * (3 : ℝ) ^ b)| := by
  have h := OAI.PiExponent.SameBase.pi_mixed_power_lower_bound 2 3 (by norm_num) (by norm_num)
    1.01 (by norm_num)
  simpa using h

-- Denominators with prime factors in {2, 3, 5}, exponent 1.01.
example : ∃ Q : ℕ, ∀ q : ℕ, Q ≤ q →
    (∀ r : ℕ, r.Prime → r ∣ q → r ∈ ({2, 3, 5} : Finset ℕ)) → ∀ p : ℤ,
      (q : ℝ) ^ (-(1.01 : ℝ)) < |Real.pi - (p : ℝ) / (q : ℝ)| :=
  OAI.PiExponent.SameBase.pi_sUnit_lower_bound {2, 3, 5} 1.01 (by norm_num)
