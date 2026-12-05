import OAI.NumberTheory.PiExponent.SameBase.Main
import OAI.NumberTheory.PiExponent.SameBase.MixedRadixMain

-- Gate for the mixed-radix corollary: it compiles with no sorry and only the three standard
-- axioms, and `s_units_main` and Theorem A's `main` are untouched.
-- Run from openai-math/lean:  lake env lean ../../checks/MixedRadixChecks.lean

#check @OAI.PiExponent.SameBase.mixed_radix_main
#print axioms OAI.PiExponent.SameBase.mixed_radix_main
#print axioms OAI.PiExponent.SameBase.pi_mixed_radix_run_bound
#print axioms OAI.PiExponent.SameBase.mixedRadixRunBound_of_sUnitLowerBound
#print axioms OAI.PiExponent.SameBase.inv_mixedRadixDenom_add_le_rpow
#print axioms OAI.PiExponent.SameBase.floor_mixedRadix_succ
#print axioms OAI.PiExponent.SameBase.floor_mixedRadix_add_of_digits_zero
#print axioms OAI.PiExponent.SameBase.floor_mixedRadix_add_of_digits_top
#print axioms OAI.PiExponent.SameBase.prime_le_of_dvd_mixedRadixDenom
#print axioms OAI.PiExponent.SameBase.mixedRadixDenom_mul_two_pow_le
#print axioms OAI.PiExponent.SameBase.mixedRadixDenom_le_pow
#print axioms OAI.PiExponent.SameBase.s_units_main
#print axioms OAI.PiExponent.SameBase.main

-- The statement, written out in Mathlib terms only, is proved by the new module.
example :
  ∀ B : ℕ, ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ b : ℕ → ℕ, (∀ i : ℕ, 1 ≤ i → 2 ≤ b i ∧ b i ≤ B) →
    ∀ n : ℕ, N ≤ n →
      (∃ k : ℕ, n < k ∧ k ≤ n + ⌈ε * n⌉₊ ∧
        ⌊Real.pi * ((∏ i ∈ Finset.range k, b (i + 1) : ℕ) : ℝ)⌋₊ % b k ≠ 0) ∧
      (∃ k : ℕ, n < k ∧ k ≤ n + ⌈ε * n⌉₊ ∧
        ⌊Real.pi * ((∏ i ∈ Finset.range k, b (i + 1) : ℕ) : ℝ)⌋₊ % b k ≠ b k - 1) :=
  OAI.PiExponent.SameBase.mixed_radix_main

-- Bases alternating 2, 3, 2, 3, … (b i = 3 for even i, 2 for odd i), with ε = 1/100:
-- no run of zeros of length ⌈n/100⌉ after position n, for large n.
example : ∃ N : ℕ, ∀ n : ℕ, N ≤ n → ∃ k : ℕ, n < k ∧ k ≤ n + ⌈(1 / 100 : ℝ) * n⌉₊ ∧
    ⌊Real.pi * ((∏ i ∈ Finset.range k, (if (i + 1) % 2 = 0 then 3 else 2 : ℕ) : ℕ) : ℝ)⌋₊ %
      (if k % 2 = 0 then 3 else 2) ≠ 0 := by
  obtain ⟨N, hN⟩ := OAI.PiExponent.SameBase.mixed_radix_main 3 (1 / 100) (by norm_num)
  refine ⟨N, fun n hn => ?_⟩
  exact (hN (fun i => if i % 2 = 0 then 3 else 2) (fun i _ => by
    show 2 ≤ (if i % 2 = 0 then 3 else 2) ∧ (if i % 2 = 0 then 3 else 2) ≤ 3
    split_ifs <;> omega) n hn).1

-- Constant base 10, with ε = 1/100: the decimal digits of π have no run of nines of length
-- ⌈n/100⌉ after position n, for large n. This is a case of Corollary B.
example : ∃ N : ℕ, ∀ n : ℕ, N ≤ n → ∃ k : ℕ, n < k ∧ k ≤ n + ⌈(1 / 100 : ℝ) * n⌉₊ ∧
    ⌊Real.pi * (10 : ℝ) ^ k⌋₊ % 10 ≠ 9 := by
  obtain ⟨N, hN⟩ := OAI.PiExponent.SameBase.mixed_radix_main 10 (1 / 100) (by norm_num)
  refine ⟨N, fun n hn => ?_⟩
  obtain ⟨k, hk1, hk2, hk3⟩ := (hN (fun _ => 10) (fun _ _ => by norm_num) n hn).2
  refine ⟨k, hk1, hk2, ?_⟩
  simpa using hk3
