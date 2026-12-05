import OAI.NumberTheory.PiExponent.SameBase.Main
import OAI.NumberTheory.PiExponent.SameBase.PeriodicBlocksMain

-- Gate for the periodic-block corollary: it compiles with no sorry and only the three standard
-- axioms, and Theorem A's `main` is untouched.
-- Run from openai-math/lean:  lake env lean ../../checks/PeriodicBlocksChecks.lean

#check @OAI.PiExponent.SameBase.periodic_blocks_main
#print axioms OAI.PiExponent.SameBase.periodic_blocks_main
#print axioms OAI.PiExponent.SameBase.pi_scaled_power_base_lower_bound
#print axioms OAI.PiExponent.SameBase.pi_periodic_run_bound
#print axioms OAI.PiExponent.SameBase.pi_block_run_bound
#print axioms OAI.PiExponent.SameBase.scaledPowerBaseLowerBound_of_powerBaseLowerBound
#print axioms OAI.PiExponent.SameBase.periodicRunBound_of_scaled
#print axioms OAI.PiExponent.SameBase.main

-- The statement, written out in Mathlib terms only, is proved by the new module.
example :
  (∀ g : ℕ, 2 ≤ g → ∀ c : ℕ, 1 ≤ c → ∀ ν : ℝ, 1 < ν → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → ∀ p : ℤ,
    ((g : ℝ) ^ n) ^ (-ν) < |Real.pi - (p : ℝ) / ((c : ℝ) * (g : ℝ) ^ n)|) ∧
  (∀ g : ℕ, 2 ≤ g → ∀ K : ℕ, ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
    ∀ k : ℕ, 1 ≤ k → k ≤ K →
      ∃ j : ℕ, n < j ∧ j + k ≤ n + ⌈ε * n⌉₊ ∧
        ⌊Real.pi * (g : ℝ) ^ (j + k)⌋₊ % g ≠ ⌊Real.pi * (g : ℝ) ^ j⌋₊ % g) ∧
  (∀ g : ℕ, 2 ≤ g → ∀ K : ℕ, ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
    ∀ k : ℕ, 1 ≤ k → k ≤ K → ∀ w : ℕ → ℕ,
      ∃ i : ℕ, n < i ∧ i ≤ n + ⌈ε * n⌉₊ ∧
        ⌊Real.pi * (g : ℝ) ^ i⌋₊ % g ≠ w ((i - (n + 1)) % k)) :=
  OAI.PiExponent.SameBase.periodic_blocks_main

-- Base 10, the single digit 7: positions n + 1, …, n + ⌈n / 100⌉ are not all 7.
example : ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
    ∃ i : ℕ, n < i ∧ i ≤ n + ⌈(1 / 100 : ℝ) * n⌉₊ ∧ ⌊Real.pi * (10 : ℝ) ^ i⌋₊ % 10 ≠ 7 := by
  obtain ⟨N, hN⟩ := OAI.PiExponent.SameBase.pi_block_run_bound 10 (by norm_num) 1
    (1 / 100) (by norm_num)
  refine ⟨N, fun n hn => ?_⟩
  obtain ⟨i, h1, h2, h3⟩ := hN n hn 1 le_rfl le_rfl (fun _ => 7)
  exact ⟨i, h1, h2, by simpa using h3⟩

-- Base 10, the block 12: positions n + 1, …, n + ⌈n / 100⌉ are not 1212…
example : ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
    ∃ i : ℕ, n < i ∧ i ≤ n + ⌈(1 / 100 : ℝ) * n⌉₊ ∧
      ⌊Real.pi * (10 : ℝ) ^ i⌋₊ % 10 ≠ if (i - (n + 1)) % 2 = 0 then 1 else 2 := by
  obtain ⟨N, hN⟩ := OAI.PiExponent.SameBase.pi_block_run_bound 10 (by norm_num) 2
    (1 / 100) (by norm_num)
  refine ⟨N, fun n hn => ?_⟩
  obtain ⟨i, h1, h2, h3⟩ := hN n hn 2 (by norm_num) le_rfl (fun t => if t = 0 then 1 else 2)
  exact ⟨i, h1, h2, by simpa using h3⟩
