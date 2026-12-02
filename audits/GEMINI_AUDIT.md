# Independent Adversarial Audit: `pi-same-base`

**Audit Date:** 2026-12-02  
**Auditor:** Independent second-model review (Gemini)  
**Target Repository:** `mickdarling/math` (branch `same-base` at commit `62252c6d5`, tree `95822deb95d1649532c53a0d729d7fed889b01d7`, based on OpenAI commit `3344da599`)

---

## Top-Line Verdict: **PASS**

The Lean 4 formalization of `OAI.PiExponent.SameBase.main` and `OAI.PiExponent.SameBase.not_eventually_inv_pow_lt` is **sound, non-circular, axiom-clean, and free of semantic loopholes**. The proved theorem matches `ComparatorChallenges/PiSameBase.lean` identically, uses strictly standard Mathlib definitions, depends only on `[propext, Classical.choice, Quot.sound]`, preserves `OAI.PiExponent.main` unchanged, and its mathematical argument in the 12 new `SameBase/` files and 5 modified `Approximation/` files holds up under line-by-line inspection.

**Scope Note:** This audit independently verified all top-level statements, all 12 new `SameBase/` Lean files, the full diff of the 5 modified OpenAI files, all `PiExponent` references to modified parameters/statements, fresh `lake env lean` kernel checks, and the build/Comparator logs. It did **not** perform a line-by-line mathematical audit of OpenAI's 869 untouched `PiExponent` files (nor has OpenAI's underlying September 2026 preprint been human-refereed), and it did **not** independently re-run the Docker Comparator container or the external literature search.

---

## 1. Top-Level Statement & Definition Audit

### Inspected Files
- `openai-math/lean/OAI/NumberTheory/PiExponent/SameBase/Statement.lean`
- `openai-math/lean/OAI/NumberTheory/PiExponent/SameBase/Main.lean`
- `openai-math/lean/OAI/NumberTheory/PiExponent/SameBase/Digits.lean`
- `openai-math/lean/OAI/NumberTheory/PiExponent/SameBase/Baseline.lean`
- `openai-math/lean/ComparatorChallenges/PiSameBase.lean` (and `PiSameBase.json`)
- `openai-math/lean/OAI/NumberTheory/PiExponent/Main.lean` and `Statement.lean`

### Findings
1. **Exact Match with Challenge File:**
   - `OAI.PiExponent.SameBase.main` in `SameBase/Main.lean` (lines 222–228) is textually identical to `OAI.PiExponent.SameBase.main` in `ComparatorChallenges/PiSameBase.lean` (lines 18–24).
   - Because `ComparatorChallenges/PiSameBase.lean` imports **only** `Mathlib` (line 1) and Comparator accepted `PiSameBase.json`, and because `Main.lean` writes out both conjuncts without custom `OAI` definitions (`PowerBaseLowerBound` and `DigitRunBound` from `SameBase/Statement.lean` lines 32–42 are unfolded explicitly in `Main.lean:222–228`), the proved theorem cannot smuggle in shadowed names or weakened custom definitions.
   - Independently confirmed via `set_option pp.all true in #check @OAI.PiExponent.SameBase.main`: every constant and typeclass instance (`Real.pi`, `Real.instPow`, `Real.instNatCast`, `Real.instIntCast`, `Real.instDivInvMonoid`, `Real.lattice`, `Real.instFloorRing`, `Nat.ceil`, `Nat.floor`, `Nat.instMod`, `Nat.instSubNat`) resolves strictly to standard Mathlib declarations.

2. **No Vacuous Quantifiers or Edge-Case Loopholes in Part 1 (`PowerBaseLowerBound Real.pi`):**
   - Statement:
     ```lean
     ∀ g : ℕ, 2 ≤ g → ∀ ν : ℝ, 1 < ν → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → ∀ p : ℤ,
       ((g : ℝ) ^ n) ^ (-ν) < |Real.pi - (p : ℝ) / (g : ℝ) ^ n|
     ```
   - **Base `g = 2`:** Fully covered (`2 ≤ g`). In `SameBase/Main.lean` (lines 131–134, 170), `max Q Q0 ≤ n ≤ 2 ^ n ≤ g ^ n` and `1 ≤ g` hold for all `g ≥ 2`.
   - **`ν` near `1`:** Works for every real `ν > 1`. In `SameBaseParameters.lean` (lines 31–33), `0 < min (1 / 4) ((ν - 1) / (2 * (2 * ν + 1)))` is strictly positive whenever `1 < ν`, producing valid rational parameters `(theta, A, B, C)` and `tau = B - γ / 2`.
   - **Negative `p` and `p = 0`:** `∀ p : ℤ` covers all integers. `RestrictedSelection.lean:40–48` establishes `p ≠ 0` from `|π - p/q| ≤ q^(-ν) ≤ 1 < 3 < π`; negative `p` works transparently in `pureEntry` (`⟨0, 2 * j * p⟩ : GaussianInt`).
   - **Real power `((g : ℝ) ^ n) ^ (-ν)`:** Because `g ≥ 2`, `(g : ℝ) ^ n ≥ 1 > 0` for all `n : ℕ`, avoiding `0 ^ x` or negative-base branch ambiguities in `Real.rpow`.
   - **Strict `<` vs `≤`:** `SameBase.main` proves strict `<`, which is pointwise stronger than `≤` (`OAI.PiExponent.main` and `Baseline.lean:23` use `≤`). Since `ν > 1` is universally quantified, `∀ ν > 1, eventually <` and `∀ ν > 1, eventually ≤` are mathematically equivalent.
   - **Sharpness (`not_eventually_inv_pow_lt`):** Verified in `Statement.lean:47–67` using `p = ⌊x * (g : ℝ) ^ n⌋` for arbitrary `x : ℝ`, `g ≥ 2`, `n : ℕ` (`pp.all true` confirms `(-(1 : ℝ))` is `Real.rpow` at `-1 : ℝ`). Thus exponent `1` cannot be reached for any real number, confirming `1 < ν` is best possible.

3. **No Vacuous Quantifiers or Edge-Case Loopholes in Part 2 (`DigitRunBound Real.pi`):**
   - Statement:
     ```lean
     ∀ g : ℕ, 2 ≤ g → ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
       (∃ k : ℕ, n < k ∧ k ≤ n + ⌈ε * n⌉₊ ∧ ⌊Real.pi * (g : ℝ) ^ k⌋₊ % g ≠ 0) ∧
       (∃ k : ℕ, n < k ∧ k ≤ n + ⌈ε * n⌉₊ ∧ ⌊Real.pi * (g : ℝ) ^ k⌋₊ % g ≠ g - 1)
     ```
   - **Digit extraction formula `⌊Real.pi * (g : ℝ) ^ k⌋₊ % g`:** Because `Real.pi > 0` and `Real.pi` is irrational (never a `g`-adic rational), `0 < {π * g^k} < 1` for all `k`, so `⌊π * g^k⌋₊ % g` equals the `k`-th base-`g` digit after the radix point unambiguously (`Digits.lean:25–62`).
   - **Edge case `n = 0`:** At `n = 0`, `⌈ε * 0⌉₊ = 0`, making `0 < k ∧ k ≤ 0` impossible; this simply constrains any valid witness `N` to satisfy `N ≥ 1` (indeed, `Digits.lean:82` obtains `N` from `PowerBaseLowerBound Real.pi` at `1 + ε`, which cannot hold at `n = 0` since `|π - 3| < 1 = (g^0)^(-(1+ε))`). For all `n ≥ 1` and `ε > 0`, `⌈ε * n⌉₊ ≥ 1`, so `n + 1 ≤ k ≤ n + ⌈ε * n⌉₊` is a nonempty block of length `⌈ε * n⌉₊ = (ε + o(1))n`.
   - **Edge case `g = 2`:** `g - 1 = 1` in `ℕ`, with no underflow since `2 ≤ g`.

---

## 2. Kernel, Axiom & Anti-Cheat Integrity Audit

### Source Grep
Ran `rg` across `openai-math/lean/OAI/NumberTheory/PiExponent/` and `openai-math/lean/ComparatorChallenges/PiSameBase.lean`:
- **Pattern 1 (`sorry|admit|axiom|opaque|native_decide|unsafe|implemented_by|extern|partial|set_option|local_instance|add_decl`):** Only hit was `ComparatorChallenges/PiSameBase.lean:24` (`sorry`, the intentional challenge file). Zero hits anywhere under `OAI/NumberTheory/PiExponent/`.
- **Pattern 2 (`Lean.|Meta|Elab|macro|elab|syntax|unsafe|implemented_by|extern`):** Only `import Lean.Elab.Tactic.Omega` in three untouched OpenAI files (`HilbertPolynomialBase.lean`, `IsolatedIntersectionSteps.lean`, `ColonHilbertStep.lean`) and `private` helpers in two untouched `Geometry/` files. Zero suspicious metaprogramming or environment hacks anywhere.
- **Imports of `SameBase/`:** All 12 files import only `Mathlib`, `OAI.NumberTheory.PiExponent.*`, or `SameBase.*`.

### Independent `lake env lean` Execution
Executed two independent checks from `openai-math/lean`:
1. `lake env lean ../../checks/FinalChecks.lean` — **Exit 0**. Printed:
   - `'OAI.PiExponent.SameBase.main' depends on axioms: [propext, Classical.choice, Quot.sound]`
   - `'OAI.PiExponent.SameBase.pi_power_base_lower_bound' depends on axioms: [propext, Classical.choice, Quot.sound]`
   - `'OAI.PiExponent.SameBase.pi_digit_run_bound' depends on axioms: [propext, Classical.choice, Quot.sound]`
   - `'OAI.PiExponent.main' depends on axioms: [propext, Classical.choice, Quot.sound]`
   - Both `example` checks (verbatim challenge match and base `10`, exponent `1.01`) type-checked cleanly.
2. Fresh scratch check (`audit_check.lean` in artifact scratch dir) with `pp.all true` — **Exit 0**. Confirmed:
   - `OAI.PiExponent.SameBase.not_eventually_inv_pow_lt`, `exists_within_inv_pow`, `pi_power_base_lower_bound_of_two_lt`, and `nonempty_parameters_of_pos` all depend only on `[propext, Classical.choice, Quot.sound]`.
   - `OAI.PiExponent.SameBase.main` proves `PowerBaseLowerBound Real.pi ∧ DigitRunBound Real.pi` directly and instantiates base `2`, `ν = 1.0001` and base `2`, `ε = 0.001`.
   - `OAI.PiExponent.main` has the exact unmodified type from OpenAI's commit `3344da599`.

---

## 3. Diff Audit of OpenAI's Modified Files

Verified via `git status`, `git diff --stat 3344da599..HEAD`, `git format-patch` comparison against `same-base.patch` (`b6ce2bdee1c66933d082f8da73e0b9216a5b754eac0c3caf45871ef1696608bc`, exact byte-for-byte match), and full diff inspection:
- Working tree is clean (`nothing to commit`); tree hash is `95822deb95d1649532c53a0d729d7fed889b01d7`.
- Only 19 files changed vs `3344da599`: 2 challenge files (`ComparatorChallenges/PiSameBase.{lean,json}`), 12 new `SameBase/` files (1,711 lines), and exactly **5 modified OpenAI files** under `Approximation/` (+76 / -29 lines).
- `OAI/NumberTheory/PiExponent/Main.lean`, `OAI/NumberTheory/PiExponent/Statement.lean`, and `ComparatorChallenges/PiExponent.{lean,json}` have **zero diff** against `3344da599`.

### Review of the 5 Modified Files
1. `Approximation/Parameters.lean` (+13/-7): Adds `tau : ℝ` to `Parameters ν` and replaces `1 - theta` with `1 - tau` in `approximation_gap` (line 107) and `gap_pos` (line 114). Keeps all geometric/analytic parameter fields (`theta_pos`, `theta_lt_A`, `A_lt_B`, `B_lt_one`, `one_lt_C`, `B_lt_inv_C`, `B_lt_C_theta`, `C_theta_lt_one`, `eta_pos`, `eta_lt_one`) intact. Recovers OpenAI's original witness via `exists_parameters_tau_eq_theta` (`p.tau = p.theta`).
2. `Approximation/AdmissibleParameters.lean` (+46/-14): Imports `SameBase.RestrictedSelection` (line 9); replaces `1 - base.theta` with `1 - base.tau` in `epsilon_lt_gap` (line 66), `total_error_lt_gap` (line 301), and `error_sum_lt_gap` (line 348); generalizes `exists_admissible_parameters` to `exists_admissible_parameters_of_base_of_pred` (lines 110–225) taking arbitrary `P : Parameters nu`, `Good : ℕ → Prop`, `δ > 0`, and `nu > 0`; and preserves `exists_admissible_parameters` (`2 < nu`, returning `d.base.tau = d.base.theta`, lines 240–248).
3. `Approximation/DeterminantContradiction.lean` (+15/-6): Generalizes `GlobalInterpolationStatement` (lines 97–99) and `AnalyticAggregateStatement` (lines 101–109) from `2 < nu` to `1 < nu`. Restricts `no_fixed_data_of_interpolation_and_analytic_aggregate` (lines 128–190) by adding `(htau : d.base.tau = d.base.theta)` and rewriting `d.error_sum_lt_gap` with `htau`. `piEventualLowerBound_of_interpolation_and_analytic_aggregate` passes `htau` and `by linarith` (`2 < nu → 1 < nu`).
4. `Approximation/AdmissibleMatrixInterpolation.lean` (+1/-1): Relaxes `2 < ν` to `1 < ν` in `globalInterpolation_of_eventual_packets` (line 141).
5. `Approximation/AdmissibleMatrixGeometry.lean` (+1/-1): Relaxes `2 < ν` to `1 < ν` in `globalInterpolation_of_eventual_jetRestriction` (line 33).

**Non-vacuity & Soundness of Generalization:** Grepping the entire `PiExponent/` tree for `.tau`, `approximation_gap`, `gap_pos`, and `epsilon_lt_gap` confirms that **zero** geometry, jet-surjectivity, or analytic-bound modules read any of those fields. Indeed, `AdmissibleMatrixGeometry.globalInterpolation` (line 43) ignores `hν` (`intro ν _ d`) and `LiteralAnalytic.analyticAggregate` (`AnalyticAggregate.lean:101`) only needs `0 ≤ nu`, while `Comparison.determinant_bounds_inconsistent` (`Comparison.lean:12`) already only required `1 < nu`. Furthermore, `SameBase/ParametersNonempty.lean:23–40` proves `Nonempty (Parameters ν)` for every `ν > 0`. Thus OpenAI's interpolation and analytic bounds genuinely hold for all `1 < ν`, and `OAI.PiExponent.main` retains 100% of its mathematical strength.

---

## 4. Mathematical & Structural Audit of the 12 New `SameBase/` Files

Every file in `SameBase/` was read and verified line by line against `RESULT.md`:

- **`DetDivisibility.lean` (136 lines):** Uses OpenAI's `MatrixTranslation.det_dependent_row_sum` to expand `N.det` row-by-row over choice functions `f : ∀ i, δ i` (`det_row_expansion`, lines 31–48). If every `f` with `det (pureMatrix f) ≠ 0` satisfies `E ≤ ∑ i, e i (f i)`, factors out `(g : ℂ) ^ E * (W : ℂ)` with `W : GaussianInt` (`det_eq_pow_mul_gaussian`, lines 62–83). Taking `E = min_{det ≠ 0} ∑ i, e i (f i)` and applying `Arithmetic.gaussian_norm_one_le` yields `B ≤ Real.log ‖N.det‖` whenever `N.det ≠ 0` and `1 ≤ g` (`le_log_norm_det_of_row_expansion`, lines 103–130). *Matches `RESULT.md` line 101 ("Cauchy–Binet was not needed").*
- **`EntryExpansion.lean` (223 lines):** Proves `cleared_entry_expansion` (lines 162–217): multiplying OpenAI's `InterpolationMatrix.entry` by `∏ (lcmUpto (T i))^(e i) * ∏ q_i^(α_i) / ∏ q_i^(β_i)` expands it as a sum over `σ : Fin (s + 1)` and `k : ∀ i, Fin (e i + 1)` of `(∏ i, q_i^(k_i)) * expansionScalar * pureEntry`. Verified binomial identity `choose_mul_choose_sub` (lines 57–61), `¬ ∀ i, β i ≤ α i` zero-case (lines 172–187), and `expansionScalar_mem` integrality (lines 87–101). Note `pureEntry p j σ (β + k) h α` depends on the row only via `(j, σ, β + k)`, and `expansionScalar` depends only on `(T, e, s, β, σ, k)`, independent of the column `(h, α)`.
- **`LabelCounting.lean` (54 lines):** Clean pigeonhole bound (`sum_weight_ge_of_injective_labels`, lines 23–48) showing `τ * (|ι| - S.card) ≤ ∑ i, W (label i)` when `label` is injective, `0 ≤ W`, `0 ≤ τ`, and low-weight labels fall in `S`. Holds even if `S.card > |ι|`.
- **`ArithmeticBound.lean` (396 lines):** Combines the three files above into `selectedMinor_sameBase_arithmetic_lower_bound` (lines 332–390). Key non-degeneracy checks verified:
  - Injectivity of `label ρ := (ρ.1.val, ((f ρ).1 : ℕ), b ρ)` when `det(pureEntry) ≠ 0`: equal labels give equal pure rows (`Matrix.det_zero_of_row_eq`, lines 267–278).
  - Row bounds (`hrow`, lines 279–303): `det ≠ 0` implies each row has some column `σ` with `pureEntry ≠ 0`, forcing `((f ρ).1 : ℕ) ≤ (selection σ).1 0 ≤ ⌊H / w0⌋₊` and `∑ w_i (b ρ i) ≤ ∑ w_i ((selection σ).1 i.succ) ≤ H` (`pureEntry_ne_zero_imp` + `column_weight_le`).
  - Exponent cost (`shift_log_cost_lower`, lines 112–155): using `w_i - 1 ≤ log(q_i) = n_i * log g` and `∑ k_i ≤ H / wmin`, obtains `(∑ w_i (β_i + k_i)) - (∑ w_i β_i) - H / wmin ≤ (∑ n_i k_i) * log g`.
  - Combined with OpenAI's `row_log_cost_lower`, `log_denominator_le`, `selected_column_log_cost_le`, and `normalized_arithmetic_bound`, `rowWeightedSum` cancels cleanly, producing main term `-(1 - A' * (1 - lowLabelCount / M))` and one extra `1 / wmin` error term.
- **`CountingLimit.lean` (65 lines):** Proves `tendsto_lowLabel_ratio` (lines 23–59) from Mathlib's `tendsto_nat_floor_mul_div_atTop` and OpenAI's `MatrixCounting.tendsto_row_lowIndex_ratio`. Algebra checked: `K` cancels, yielding limit `(m + 1) * v0 * A^m / (w0 * θ^m)`.
- **`SameBaseParameters.lean` (99 lines):** Proves Lemma E (`exists_sameBase_parameters`, lines 28–93). All 12 `Parameters ν` inequalities verified analytically for `0 < δ < min (1/4) ((ν - 1) / (2 * (2 * ν + 1)))` with `tau = B - γ / 2`.
- **`RestrictedSelection.lean` (189 lines):** Threads predicate `Good : ℕ → Prop` through OpenAI's approximation selection (`exists_normalized_successive_approximations_of_pred`, lines 101–133) and adds `2 * (m + 1) * (dimensionK C m) * B^m < δ` to `exists_dimension_margin` (`exists_dimension_margin_with_label_ratio`, lines 148–185).
- **`Main.lean` (234 lines):** Ties everything together in `pi_power_base_lower_bound` (lines 117–214): picks `P, γ` (`tau = B - γ / 2`), `Q0 > exp(8 / γ)`, applies `exists_admissible_parameters_of_base_of_pred` with `Good q := (∃ k, q = g^k) ∧ Q0 ≤ q` and `δ = γ / 8` (valid since `n ≥ max Q Q0 ⇒ max Q Q0 ≤ g^n` for `g ≥ 2`). Then `1 / wstar ≤ γ / 8` (lines 146–158), `tau + 1 / wstar < B * (1 - 2 * (m + 1) * K * B^m)` (lines 162–165), `1 + ear + 1/wstar + ean < 1 + 1/2 + 1/8 < 2 < collisionLimit` (lines 182–196), and `1 / wstar` cancels on both sides of `hsmall` (lines 177–181). Contradicts `AdmissibleMatrixInterpolation.globalInterpolation` via `sameBase_determinant_bounds_inconsistent` and `LiteralAnalytic.analyticAggregate`.
- **`Digits.lean` (159 lines):** Proves `digitRunBound_of_powerBaseLowerBound` (lines 79–153) cleanly for any `x ≥ 0` by taking `ν = 1 + ε` and `p = ⌊x * g^n⌋₊` (all-`0` run) or `p = ⌊x * g^n⌋₊ + 1` (all-`(g-1)` run).

Every structural and mathematical claim in `RESULT.md` matches the Lean source accurately.

---

## 5. Verification Logs & Prior-Work Audit

### Logs Checked
- **`logs/final-clean-rebuild.log`** (9,864 lines): Confirms `CLEAN_EXIT=0`, full from-scratch compilation (`Build completed successfully (9811 jobs)` in `4563.60 real` seconds, `BUILD_EXIT=0`), followed by `FinalChecks.lean` (`CHECK_EXIT=0`), covering 869 original `PiExponent` files + 12 `SameBase/` files + Mathlib/dependencies.
- **`logs/final-checks.log`** (17 lines): Matches our independent execution of `FinalChecks.lean` verbatim.
- **`logs/comparator-prepare.log`** (196 lines): Confirms fresh clone of `openai/math` at `3344da5991ed94f9ba711217b29c1d760badfa6`, `same-base.patch` SHA-256 `b6ce2bdee1c66933d082f8da73e0b9216a5b754eac0c3caf45871ef1696608bc`, resulting tree `95822deb95d1649532c53a0d729d7fed889b01d7` (`TREE_MATCHES_BRANCH=yes`), `lake exe cache get`, `PREPARE_EXIT=0`.
- **`logs/comparator-sandbox-test.log`** (11 lines) & **`logs/comparator-run.log`** (1,087 lines):
  - `COMPARATOR_EXIT[PiExponent]=0` (control: OpenAI's challenge still accepted).
  - `COMPARATOR_EXIT[PiSameBase]=0` (target: `OAI.PiExponent.SameBase.main` exported and accepted by Lean's default kernel).
  - `COMPARATOR_EXIT[PiSameBaseNegativeControl]=1` (`uncaught exception: Challenge and solution theorem statement do not match: 'OAI.PiExponent.SameBase.main'`, when `1 < ν` was weakened to `1 ≤ ν`).
  - `RUN_EXIT=0`.
  - **Landlock warning inspection:** `[landrun:warn] kernel supports Landlock ABI v8, so these default restrictions are not enforced: pathname UNIX socket connections (ABI v9), UDP bind/connect/send (ABI v10)`. In `comparator-sandbox-test.log`, Landlock filesystem confinement was directly verified (`WRITE_OUTSIDE=refused`, `WRITE_INSIDE=allowed`), and `docker run --network none` blocked external networking, while `systemd-run --property=RestrictAddressFamilies=~AF_UNIX` was unavailable inside the container. `RESULT.md` (lines 215–227) accurately discloses this limitation.

### Prior-Work Audit (`PRIOR_WORK_AUDIT.md`)
- Correctly translates `PowerBaseLowerBound Real.pi` into Amou–Bugeaud / Bugeaud notation as $v_g(\pi) = 0$ for all $g \ge 2$ (equivalently $\lim_{n\to\infty} \|g^n \pi\|^{1/n} = 1$).
- Appropriately qualifies its novelty verdict (~85–90% confidence) as conditional on OpenAI's unrefereed `PiExponent` proof and pending specialist review (e.g., Bugeaud, Rivoal, Fischler, Zudilin) and late-2026 unindexed preprints.
- **Minor wording observation:** `PRIOR_WORK_AUDIT.md` line 4 still carries the stale pre-completion note `"from-scratch lake clean verification rebuild running"`, whereas `RESULT.md` reflects the completed rebuild and Comparator runs.

---

## 6. Subtle Caveats, Wording Refinements & Disclosures for a Mathematician

When sharing this work with a number theorist, the author should explicitly note:

1. **Dependence on OpenAI's September 2026 `PiExponent` Proof:**
   - The new work adds the same-base divisibility bound (Lemma C), counting limit, restricted selection, and parameter construction (Lemma E), while relying on OpenAI's `AdmissibleMatrixInterpolation.globalInterpolation` and `LiteralAnalytic.analyticAggregate` as proved in `openai/math`.
   - **Clarification of "conditional":** Formally in Lean 4, the *entire* theorem (including OpenAI's 869 files, rebuilt from scratch) is machine-checked down to the three standard axioms and Mathlib's `Real.pi`—there is no unproved assumption or reliance on OpenAI's prose PDF. Mathematically, however, OpenAI's underlying algebraic-geometry and analytic machinery has not yet undergone human peer review.
2. **Ineffectiveness:**
   - Like Roth's theorem, Ridout's theorem, and OpenAI's $\mu(\pi)=2$ theorem, the proof is ineffective: it provides no explicit computable bound $N(g, \nu)$ or $N(g, \varepsilon)$ (and uses `Classical.choice` / proof by contradiction).
3. **Comparator Configuration Details:**
   - `ComparatorChallenges/PiSameBase.json` sets `"enable_nanoda": false` (matching OpenAI's own `PiExponent.json`), meaning Comparator verified the `lean4export` output with Lean 4.34.1's default C++ kernel rather than the independent Rust `nanoda` checker.
   - The Docker Comparator run on macOS (`linuxkit 7.0.14`) enforced Landlock filesystem sandboxing (ABI v8) and `--network none`, without `systemd-run`'s `AF_UNIX` restriction, and was executed by the same author on the same machine—no independent third-party replay has been performed yet.
4. **Generic `DigitRunBound` Definition vs `Real.pi` Statement:**
   - `SameBase.main` applies `DigitRunBound` exclusively to `Real.pi` (`> 0`, irrational), where `⌊Real.pi * (g : ℝ) ^ k⌋₊ % g` is unambiguously the `k`-th base-`g` digit after the decimal point. In `Statement.lean:39–42`, the helper predicate `DigitRunBound (x : ℝ)` does not embed `0 ≤ x` (and for `x < 0`, `Nat.floor` clamps to `0`), which is why `Digits.lean:79` requires `(hx : 0 ≤ x)`. This does not affect `SameBase.main`.
5. **Artifact Consistency Minor Point:**
   - `Approximation/AdmissibleParameters.lean` imports `SameBase/RestrictedSelection.lean`, so `OAI.PiExponent.Main` transitively imports `RestrictedSelection.lean` (while leaving `OAI.PiExponent.main`'s statement, proof dependencies, and axioms unchanged).
   - `PRIOR_WORK_AUDIT.md:4` still says the clean rebuild is `"running"`; `RESULT.md` is up to date.
