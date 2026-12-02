# Independent Referee & Formalization Audit: `OAI.PiExponent.SameBase`

**Target repository:** `mickdarling/math` (branch `same-base`, commit `62252c6d5` over base `3344da599`)  
**Audit scope:** Semantic fidelity of the Lean 4 statement, proof architecture and upstream diff audit, mathematical novelty/literature cross-check, structural extensibility, and specialist referee objections. (Compilation was **not** re-run; build, axiom, and Comparator verification claims are audited against `logs/final-clean-rebuild.log`, `logs/final-checks.log`, `logs/comparator-run.log`, and `checks/FinalChecks.lean`.)

---

## Top-Line Referee Verdict: **SOUND WITH MINOR CAVEATS**

The new mathematical argument (**Lemma C** and its parameter/counting assembly) and its Lean 4 formalization (`OAI.PiExponent.SameBase.main`) are **mathematically sound and faithfully formalized**. There are no vacuity bugs, coercion traps, edge-case loopholes, axiom escapes, or silent weakenings of OpenAI's baseline `OAI.PiExponent.main`. In standard Diophantine approximation notation (Amou–Bugeaud 2010; Bugeaud 2012), the theorem genuinely establishes **$v_g(\pi) = 0$ for every integer base $g \ge 2$** and the resulting $o(n)$ bound on runs of $0$ or $g-1$ in the base-$g$ expansion of $\pi$.

**Why "with minor caveats" rather than unqualified "SOUND":**
1. **Upstream dependence on an unrefereed AI preprint:** While Lean's kernel certifies `OAI.PiExponent.SameBase.main` cleanly against Mathlib's `Real.pi` using only the three standard axioms `[propext, Classical.choice, Quot.sound]` (so the formal truth of the theorem does not depend on OpenAI's TeX prose), the proof invokes OpenAI's ~869-file `globalInterpolation` and `analyticAggregate` machinery in a **broader parameter regime (`1 < ν ≤ 2`, `tau ≠ theta`)** that has not yet undergone human specialist peer review.
2. **Comparator replay nuances:** Comparator checked `PiSameBase` via `lean4export` and Lean's default C++ kernel (`enable_nanoda: false` in `PiSameBase.json`), and the Linux container lacked `systemd-run`'s `AF_UNIX` guard (`landrun` ABI v8 warning, mitigated by `--network none` and single-author provenance).
3. **Framing and extension oversights in the project notes:** `PRIOR_WORK_AUDIT.md` uses the unqualified label "unconditional" despite relying on the unrefereed `PiExponent` formalization, omits Bugeaud–Kim (2017/2026) on subword complexity at $\mu(\xi)=2$, and misses that Lemma C extends almost immediately to $q = c\cdot g^n$ (ruling out $o(n)$ runs of **all** digits) and to **fixed finite $S$-unit denominators** $q = \prod_{p\in S} p^{e_p}$, whereas the real structural barrier lies at **two-sided** $S$-unit approximations and unbounded prime sets.

---

## 1. Semantic & Definition Audit (Lean Statement vs. Mathematical Claim)

**Inspected files:**
- `openai-math/lean/OAI/NumberTheory/PiExponent/SameBase/Statement.lean` (lines 1–73)
- `openai-math/lean/OAI/NumberTheory/PiExponent/SameBase/Main.lean` (lines 216–234)
- `openai-math/lean/OAI/NumberTheory/PiExponent/SameBase/Digits.lean` (lines 1–159)
- `openai-math/lean/OAI/NumberTheory/PiExponent/SameBase/Baseline.lean` (lines 1–37)
- `openai-math/lean/ComparatorChallenges/PiSameBase.lean` (lines 1–30) and `PiSameBase.json` (lines 1–14)
- `comparator/negative-control/PiSameBaseNegativeControl.lean` (lines 1–30)

### 1.1 Exact Statement Verified by Comparator

`ComparatorChallenges/PiSameBase.lean` (lines 18–24) imports **only `Mathlib`** (`PiSameBase.json` has `"definition_names": []`) and states:

```lean
theorem main :
  (∀ g : ℕ, 2 ≤ g → ∀ ν : ℝ, 1 < ν → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → ∀ p : ℤ,
    ((g : ℝ) ^ n) ^ (-ν) < |Real.pi - (p : ℝ) / (g : ℝ) ^ n|) ∧
  (∀ g : ℕ, 2 ≤ g → ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
    (∃ k : ℕ, n < k ∧ k ≤ n + ⌈ε * n⌉₊ ∧ ⌊Real.pi * (g : ℝ) ^ k⌋₊ % g ≠ 0) ∧
    (∃ k : ℕ, n < k ∧ k ≤ n + ⌈ε * n⌉₊ ∧ ⌊Real.pi * (g : ℝ) ^ k⌋₊ % g ≠ g - 1))
```

In `SameBase/Main.lean` (lines 222–228), `OAI.PiExponent.SameBase.main` proves the identical term `⟨pi_power_base_lower_bound, pi_digit_run_bound⟩`. By inspection of `logs/comparator-run.log` (lines 944–1067) and `logs/final-checks.log` (lines 1–17), Comparator exited `0` on `PiSameBase`, exited `1` on `PiSameBaseNegativeControl` (which weakens `1 < ν` to `1 ≤ ν` at line 19), and `#print axioms` reports only `[propext, Classical.choice, Quot.sound]`.

### 1.2 Line-by-Line Quantifier, Coercion, and Boundary Audit

1. **Base `g` (`∀ g : ℕ, 2 ≤ g`):** Covers every integer base $g \ge 2$, including composite bases ($g = 6, 10, \dots$) as well as prime powers. No primality or squarefree hypothesis is present or needed in the proof (`DetDivisibility.lean:62-99` works directly in the ring $\mathbb{Z}[i]$ for arbitrary $g \in \mathbb{N}$).
2. **Real power `((g : ℝ) ^ n) ^ (-ν)`:**
   - Inner `(g : ℝ) ^ n` is `Monoid.pow` (`Nat` exponent). Since `2 ≤ g`, `(g : ℝ) ≥ 2 > 0`, so `(g : ℝ) ^ n ≥ 1 > 0` for all `n : ℕ`.
   - Outer `(...) ^ (-ν)` is `Real.rpow`. Because the base is strictly positive, `Real.rpow` coincides exactly with $\exp(-ν n \log g) = g^{-ν n}$, avoiding `0 ^ x` and negative-base `Real.rpow` pitfalls.
   - `(p : ℝ) / (g : ℝ) ^ n` never encounters Lean's `x / 0 = 0` convention because `(g : ℝ) ^ n ≠ 0`.
3. **Numerator quantifier (`∀ p : ℤ`) and sign/zero boundaries (`p ≤ 0`):**
   - `p` ranges over all integers `ℤ` (including `p ≤ 0` and unreduced fractions where `g ∣ p`). For `p ≤ 0`, `|Real.pi - p / g^n| ≥ Real.pi > 1 ≥ g^{-ν n}`, so negative/zero `p` cannot create vacuity or loopholes.
   - At `n = 0`, `(g^0)^{-ν} = 1`, while `|π - 3| < 1`, so any valid witness `N` in part 1 is automatically forced to satisfy `N ≥ 1`.
4. **Equivalence with $v_g(\pi) = 0$ (`1 < ν`):**
   - In Amou–Bugeaud (2010) and Bugeaud (2012, Ch. 7),
     $$v_g(\xi) := \sup\left\{ \mu \ge 0 : \|g^n \xi\| < (g^n)^{-\mu} \text{ for infinitely many } n \in \mathbb{N} \right\}.$$
   - Since $\|g^n \pi\| = g^n \inf_{p \in \mathbb{Z}} |\pi - p/g^n|$, the bound $|\pi - p/g^n| > (g^n)^{-\nu}$ for all $n \ge N$ and $p \in \mathbb{Z}$ is literally $\|g^n \pi\| > (g^n)^{-(\nu - 1)}$ for all $n \ge N$. Quantifying over all $\nu > 1$ is equivalent to $v_g(\pi) \le 0$, and since $v_g(\pi) \ge 0$ holds unconditionally (`exists_within_inv_pow` at `Statement.lean:47-59`), part 1 is **exact** equivalence to $v_g(\pi) = 0$ for all $g \ge 2$.
   - Note that the strict `<` vs. `≤` distinction is immaterial for $\nu > 1$ (varying $\nu$) and immediately rules out $\pi = p/g^n$.
5. **Sharpness lemma `not_eventually_inv_pow_lt` (`Statement.lean:62-67`):**
   - Proves `¬ ∃ N : ℕ, ∀ n ≥ N, ∀ p : ℤ, ((g : ℝ) ^ n) ^ (-(1 : ℝ)) < |x - (p : ℝ) / (g : ℝ) ^ n|` for every `x : ℝ` and `2 ≤ g`, via `p = ⌊x * g^N⌋` (`exists_within_inv_pow`, lines 47–59).
   - **Minor mathematical note:** Rounding to the *nearest* integer actually achieves `≤ (1/2) * g^{-n} < g^{-n}`, so even `((g : ℝ) ^ n) ^ (-1) ≤ |x - p / g^n|` fails at `ν = 1`. Nevertheless, `not_eventually_inv_pow_lt` cleanly justifies why `1 < ν` cannot be relaxed to `1 ≤ ν` (matching the negative control). What remains open (and is *not* ruled out by $v_g(\pi) = 0$) is whether $\liminf_{n \to \infty} \|g^n \pi\| > 0$ or $= 0$ (i.e., whether runs of $0$ or $g-1$ of unbounded sublinear length, such as $\log n$, occur).
6. **Floor/modulo digit extraction and `⌈ε * n⌉₊` (`DigitRunBound` & `Digits.lean`):**
   - **`Nat.floor` safety:** `Real.pi > 0` and `(g : ℝ) ^ k > 0`, so `Real.pi * (g : ℝ) ^ k > 0`; `⌊...⌋₊` (`Nat.floor`) never triggers the negative-input truncation `⌊y⌋₊ = 0` (`y < 0`), and agrees identically with `Int.floor`.
   - **Uniqueness of base-$g$ digits:** Because `PowerBaseLowerBound Real.pi` implies $\pi \neq p / g^k$ for all $p \in \mathbb{Z}, k \in \mathbb{N}$, $\pi g^k$ is never an integer. Thus $\pi$ has a unique base-$g$ expansion (no $0.999\dots = 1.000\dots$ ambiguity), and for $k \ge 1$, `⌊Real.pi * (g : ℝ) ^ k⌋₊ % g` is literally the $k$-th digit $d_k \in \{0, \dots, g-1\}$ after the radix point (`floor_mul_pow_succ` at `Digits.lean:25-35`).
   - **Boundary `n = 0` and `⌈ε * n⌉₊`:** Since `0 < ε`, at `n = 0` one has `⌈ε * 0⌉₊ = 0`, making `0 < k ∧ k ≤ 0` unsatisfiable; hence any witness `N` is forced to satisfy `N ≥ 1` (not vacuously true at `n = 0`). For `n ≥ 1`, `ε * n > 0` guarantees `1 ≤ ⌈ε * n⌉₊`, so `{k : ℕ | n < k ∧ k ≤ n + ⌈ε * n⌉₊}` is a nonempty block of `⌈ε * n⌉₊` consecutive digits starting at position `n + 1`.
   - **Slight precision gap vs. informal English (`"no runs of length > ε n"`):**
     - Literally, `DigitRunBound` rules out any run of `0` or `g - 1` of length **$\ge \lceil \varepsilon n \rceil$ starting at digit $n + 1$** for $n \ge N$. Any run of length $L > \varepsilon n$ starting at $n+1$ satisfies $L \ge \lceil \varepsilon n \rceil$, so it is excluded; if a run starts at digit $n$ (or $n - O(1)$) instead of $n + 1$, replacing $\varepsilon$ by $\varepsilon / 2$ excludes it for large $n$. Thus, up to $O(1)$ index shifts absorbed by arbitrary $\varepsilon > 0$, the Lean statement is **logically equivalent** to having no runs of $0$ or $g-1$ of length $> \varepsilon n$ (i.e., $o(n)$) starting near position $n$.
     - Note also that `DigitRunBound` applies **only** to digits `0` and `g - 1`, not to arbitrary digits $d \in \{1, \dots, g-2\}$ (see Section 3.3).

**Semantic verdict:** There is **no** hidden semantic drift or formalization flaw between `OAI.PiExponent.SameBase.main` and the stated mathematical theorem.

---

## 2. Proof Architecture & Delta Audit

### 2.1 Upstream Delta (`git diff 3344da599..HEAD -- lean/OAI/NumberTheory/PiExponent/Approximation/`)

Exactly **5 upstream files** were edited (`+76 / -29` lines), all inside `Approximation/`:

| File | Exact Delta | Impact on `OAI.PiExponent.main` & Vacuity Check |
|---|---|---|
| `Approximation/Parameters.lean` | Adds `tau : ℝ` (L102); replaces `theta` with `tau` in `approximation_gap` (L107) and `gap_pos` (L114). Splits `exists_parameters_tau_eq_theta` (L117–124) and keeps `exists_parameters` (L126–128) unchanged in signature. | `OAI.PiExponent.main` unaffected. `SameBase/ParametersNonempty.lean:23-40` shows `Parameters ν` is nonempty for `0 < ν` (via `tau = 1`); more decisively, `SameBase/SameBaseParameters.lean:28-93` constructs `Parameters ν` with `tau = B - γ/2` for all `1 < ν`. |
| `Approximation/AdmissibleParameters.lean` | Imports `SameBase.RestrictedSelection` (L9). Replaces `base.theta` with `base.tau` in `epsilon_lt_gap` (L66), `total_error_lt_gap` (L301), `error_sum_lt_gap` (L348). Generalizes `exists_admissible_parameters` to `exists_admissible_parameters_of_base_of_pred` (L110–225) accepting arbitrary `P : Parameters nu`, `Good : ℕ → Prop`, label-ratio bound `δ`, and `0 < nu`; recovers `exists_admissible_parameters` (L240–248) with `d.base.tau = d.base.theta`. | Preserves OpenAI's construction as a specialization; adds no assumptions to `AdmissibleParameters`. |
| `Approximation/DeterminantContradiction.lean` | Changes `2 < nu` → `1 < nu` in `GlobalInterpolationStatement` (L98) and `AnalyticAggregateStatement` (L102). Adds `(htau : d.base.tau = d.base.theta)` to `no_fixed_data_of_interpolation_and_analytic_aggregate` (L130), supplied from `exists_admissible_parameters` in `piEventualLowerBound_of_interpolation_and_analytic_aggregate` (L186–189). | `OAI.PiExponent.pi_eventual_lower_bound` untouched in statement and axioms. |
| `Approximation/AdmissibleMatrixInterpolation.lean` | Changes `2 < ν` → `1 < ν` in `globalInterpolation_of_eventual_packets` (L141). | `AdmissibleMatrixInterpolation.globalInterpolation` compiles cleanly over `1 < ν`. |
| `Approximation/AdmissibleMatrixGeometry.lean` | Changes `2 < ν` → `1 < ν` in `globalInterpolation_of_eventual_jetRestriction` (L33). | `AdmissibleMatrixGeometry` and all downstream geometry/ampleness/cohomology modules compile unmodified. |

**Key audit check — why OpenAI's geometry and analysis validly generalize to `1 < ν` without edits:**
- `AdmissibleMatrixGeometry.globalInterpolation` (`AdmissibleMatrixGeometry.lean:41-44`) introduces `ν` and discards the `1 < ν` hypothesis (`intro ν _ d`); `AdmissibleJetSurjectivity.eventually_jetRestriction_surjective` uses only the rational volume inequalities (`K θ^m < 1`, `K (w0/v0) θ^m = 1/2`), `SeparatedWeightGrowth`, `F0 > 2/θ`, `σ` margins, and distinctness of centers (`p_i ≠ 0`, `q_i ≥ 2`). It never inspects `ν` or the gap fields `approximation_gap`, `gap_pos`, or `epsilon_lt_gap`.
- `LiteralAnalytic.analyticAggregate` (`Analysis/AnalyticAggregate.lean:96-101`) calls `actual_minor_analytic_bound` (lines 53–72), which explicitly takes only `0 ≤ nu` (using `|π - p_i/q_i| ≤ q_i^(-ν)` in `norm_actual_summand_le` / `norm_choiceScalar_le` and `0 ≤ nu` in `DeterminantAnalyticBound.two_alternative_exponent`).
- `OAI.NumberTheory.PiExponent.Main`, `Statement.lean`, and `ComparatorChallenges/PiExponent.lean` are completely untouched (`git diff --name-status 3344da599..HEAD`), and `logs/comparator-run.log` confirms `COMPARATOR_EXIT[PiExponent]=0`.

### 2.2 Audit of the 12 New Lean Files (`SameBase/*.lean` + `PiSameBase.lean`)

Note a minor factual discrepancy in `RESULT.md` (line 45): it reports `"12 new files, 1,711 lines"`, whereas `SameBase/*.lean` contains **11 files totaling 1,711 lines**, and `ComparatorChallenges/PiSameBase.lean` is the 12th Lean file (**30 lines**, total **1,741 lines**, plus 14 lines in `PiSameBase.json`). Two of the 11 `SameBase` files (`Baseline.lean` and `ParametersNonempty.lean`, 83 lines) are auxiliary checks not imported by `SameBase.Main` (and therefore not built during the Comparator run, though built in `logs/final-clean-rebuild.log`).

The core new mathematical chain in `SameBase/` (**Lemma C**, counting limit, parameters, and contradiction) is clean and completely rigorous:

1. **Elimination of Cauchy–Binet via `det_dependent_row_sum` (`DetDivisibility.lean`, `EntryExpansion.lean`, `ArithmeticBound.lean`):**
   - `EntryExpansion.cleared_entry_expansion` (`EntryExpansion.lean:162-217`) proves the exact identity for OpenAI's cleared matrix entry $N_{\rho,\sigma}$ in row $\rho = (j, s, \beta)$ and column $\sigma = (h, \alpha)$:
     $$N_{\rho,\sigma} = \sum_{\sigma'=0}^s \sum_{k \le e} \Bigl(\prod_{i=1}^m q_i^{k_i}\Bigr) \cdot \text{expansionScalar}(T, e, s, \beta, \sigma', k) \cdot \text{pureEntry}(p, j, \sigma', \beta + k, h, \alpha),$$
     using `choose_mul_choose_sub` ($\binom{\alpha_i}{\beta_i}\binom{\alpha_i-\beta_i}{k_i} = \binom{\alpha_i}{\beta_i+k_i}\binom{\beta_i+k_i}{k_i}$), padding binomial sums to $e_i = \lfloor H/w_i\rfloor \ge \alpha_i$, and checking `expansionScalar ∈ ℤ[i]` (`expansionScalar_mem`, L87–101) and `pureEntry ∈ ℤ[i]` (`pureEntry`, L67–70). Crucially, `expansionScalar` depends only on $(\rho, \sigma', k)$ and never on the column $\sigma$, while `pureEntry` depends on the row only through the label $(j, \sigma', \beta + k)$.
   - `DetDivisibility.det_row_expansion` (`DetDivisibility.lean:31-48`) applies OpenAI's row-multilinearity lemma `MatrixTranslation.det_dependent_row_sum` (`Approximation/MatrixTranslation.lean:195-212`). Expanding $\det(N)$ row-by-row over choice functions $f(\rho) = (\sigma'_\rho, k_\rho)$ completely eliminates Cauchy–Binet and the bijection lemma `Rows → T`: because each row chooses its own shift $k_\rho \in \mathbb{N}^m$, the base-$g$ exponent $\sum_\rho \sum_i n_i k_{\rho, i}$ is **automatically nonnegative**.
   - In `ArithmeticBound.selectedMinor_sameBase_clearing_bound` (`ArithmeticBound.lean:219-327`), any choice $f$ whose pure determinant $\det_{\rho,\sigma}(\text{pureEntry}(p, j_\rho, \sigma'_\rho, b_\rho, h_\sigma, \alpha_\sigma)) \neq 0$ (where $b_\rho = \beta_\rho + k_\rho$) must satisfy:
     - **Label injectivity (`hinj`, L267–278):** Two rows with equal $(j_\rho, \sigma'_\rho, b_\rho)$ produce two identical rows in the pure matrix, forcing `det = 0` (`Matrix.det_zero_of_row_eq`).
     - **Row support containment (`hrow`, L279–303):** Every row of a matrix with `det ≠ 0` has at least one nonzero entry (`Matrix.det_eq_zero_of_row_eq_zero`), so `pureEntry_ne_zero_imp` (L74–95) forces $\sigma'_\rho \le h_\sigma \le \lfloor H/w_0\rfloor$ and $\sum_i w_i b_{\rho,i} \le \sum_i w_i \alpha_{\sigma,i} \le H$.
   - `LabelCounting.sum_weight_ge_of_injective_labels` (`LabelCounting.lean:23-48`) counts at most `lowLabelCount = K * (⌊H/w0⌋₊ + 1) * |realWeightedSimplex (logWeights q) (A' * H)|` distinct labels of weight $\le A'H$, yielding $\sum_\rho w\cdot b_\rho \ge A'H(M - \text{lowLabelCount})$.
   - `ArithmeticBound.shift_log_cost_lower` (`ArithmeticBound.lean:112-155`) converts $w\cdot (b_\rho - \beta_\rho)$ to $\sum_i n_i k_{\rho,i}\log g$ using $w_i - 1 \le \log q_i = n_i\log g$ and $\sum_i k_{\rho,i} \le \sum_i b_{\rho,i} \le H/w_*$, adding only a `1 / wmin` error term.
   - `DetDivisibility.le_log_norm_det_of_row_expansion` (`DetDivisibility.lean:103-130`) takes $E_0 = \min_{f : \det C(f)\neq 0} \sum_\rho \sum_i n_i k_{\rho,i}$, factors out $g^{E_0}$ in $\mathbb{Z}[i]$ (`det_eq_pow_mul_gaussian`, L62–83), and bounds $\|W\| \ge 1$.
2. **Why `meanRowWeight` ($\bar{b}$) disappears and `1 < ν` works (`Main.lean` & `SameBaseParameters.lean`):**
   - Adding $+ \sum_\rho w\cdot \beta_\rho$ from `rowCost` cancels $- \sum_\rho w\cdot \beta_\rho$ from Lemma C, replacing OpenAI's arithmetic lower bound $-(1 - \bar{b}) - E_{\rm ar}$ with $-(1 - A'(1 - \eta'_H)) - E_{\rm ar} - 1/w_*$ (`selectedMinor_sameBase_arithmetic_lower_bound`, L332–390).
   - `CountingLimit.tendsto_lowLabel_ratio` (`CountingLimit.lean:23-59`) and `Main.labelRatioLimit_eq` (L55–67) establish $\eta'_H \to 2(m+1) K B^m$ when $A' = B$. Because $v_0 = 2K\theta^m w_0$ and $CB < 1$, $\eta' \le 2(m+1)(CB)^m \to 0$ as $m \to \infty$.
   - In `SameBaseParameters.exists_sameBase_parameters` (`SameBaseParameters.lean:28-93`), setting $\theta = 1-\delta$, $C = 1 + \delta/2$, $B = 1 - \delta/2 - \delta^2$, $A = 1 - \delta/2 - 2\delta^2$ satisfies all `Parameters` constraints ($CB < 1$, $B < C\theta < 1$, $A < B$) while making $\frac{1-B}{A-\theta} = \frac{\delta/2 + \delta^2}{\delta/2 - 2\delta^2} \to 1$ as $\delta \to 0^+$. Thus $\nu(A(1-\eta) - \theta) > 1 - B$ holds for every $\nu > 1$.
   - Notice `RestrictedSelection.exists_normalized_successive_approximations_of_pred` (`RestrictedSelection.lean:101-133`) and `Main.pi_power_base_lower_bound` (L124–158) enforce $q_i \ge Q_0 > \exp(8/\gamma)$ via the same `Good` predicate, simultaneously forcing $1/w_* \le \gamma/8$ and $q_i = g^{n_i}$.
   - Finally, `Main.sameBase_determinant_bounds_inconsistent` (`Main.lean:39-52`) compares the arithmetic lower bound $-(1 - \tau_1) - E_{\rm ar} - 1/w_*$ with OpenAI's analytic upper bound $E_{\rm an} + \varepsilon_H + \max(-{\rm collisionRate}, -\nu(A(1-\eta) - \bar{b}))$ using $\bar{b} \le \theta$ (`actualMean_bounds`) and $0 \le \nu$, reaching a contradiction on the cofinal surjective `H` supplied by `AdmissibleMatrixInterpolation.globalInterpolation`.

---

## 3. Novelty, Literature Cross-Check, Extensibility & Specialist Objections

### 3.1 Verification of `RESULT.md` and `PRIOR_WORK_AUDIT.md`

The literature checks in `PRIOR_WORK_AUDIT.md` are **largely accurate and careful**, with three specific corrections/additions needed:

1. **Confirmed accurate:**
   - **Pre-2026 & OpenAI baseline:** Pre-2026 bounds on $|\pi - p/g^n|$ came only from general irrationality measures ($\mu(\pi) \le 7.1032$ Zeilberger–Zudilin 2020; $\le 7.1019$ Bai Sept 2026), giving $v_g(\pi) \le \mu(\pi) - 1 \le 6.1019$. OpenAI's $\mu(\pi) = 2$ alone gives only $v_g(\pi) \le 1$ (runs $\le (1+o(1))n$).
   - **Ridout (1957) & Subspace Theorem:** Restrict to algebraic irrationals; transcendental constants ($\pi, e, \log r, \zeta(3)$) lie outside Ridout/Schmidt.
   - **Rivoal (2007, *Rev. Mat. Iberoam.* 23(3), 931–952):** Properly corrected from `PHASE1.md`—applies to $\log(1 - a/b)$ (not $\pi$), gives restricted-denominator measures $\Lambda(ac, bc) > 1$ in bases $bc$ (approaching $1$ only as $b \to \infty$), never $v_g = 0$ for a fixed constant across all bases $g \ge 2$.
   - **Post-Sept 2026 follow-ups:** Web checks confirm Liu–Jiang–Zhang (`arXiv:2610.10192`, $\mu(\log r) = 2$) and Chudnovsky's Oct–Nov 2026 preprints (`2610.26539`, `2610.28079`, `2610.31112`, `2611.30820`, `2611.35134`, `2611.39117`) all treat unrestricted irrationality exponents or linear forms in logarithms rather than base-$g$ / $S$-unit bounds or digit runs.
2. **Corrections / omissions identified:**
   - **Overclaim of `"unconditional"` (`PRIOR_WORK_AUDIT.md:14`):** Describing $v_g(\pi) = 0$ as `"the first unconditional Ridout-type theorem ... for any classical transcendental constant"` will trigger immediate pushback because the proof relies on OpenAI's **unrefereed** `PiExponent` formalization. Better phrasing: *"unconditional relative to unproven transcendence/normality conjectures (e.g., Schanuel or Hypothesis A), formalized in Lean 4 on top of OpenAI's `PiExponent` proof."*
   - **Omission of Bugeaud–Kim (2017 / 2026):** Yann Bugeaud and Dong Han Kim (*Ann. Sc. Norm. Super. Pisa*, 2017, `arXiv:1510.00282`; *Math. Scand.*, 2026, `arXiv:2510.02059`) proved that if $\mu(\xi) = 2$ (or $< 2.324\dots$), the $b$-ary subword complexity $p(n, \xi, b)$ cannot be too small (e.g., $p(n) - n \to \infty$). A referee will ask whether Bugeaud–Kim already covers `DigitRunBound` (it does **not**: high subword complexity is compatible with sparse runs of zeros of length $\varepsilon n$, and conversely $v_b(\pi) = 0$ does not constrain global factor complexity).
   - **Status of $v_g(e) = 0$:** Confirmed accurate that continued fractions give $\mu(e) = 2$ (Davis 1978), hence only $v_g(e) \le 1$, and Bugeaud–Kim bounds subword complexity rather than $v_g(e) = 0$.

### 3.2 Top 5 Objections a Senior Specialist Will Raise in the First 5 Minutes

1. **"This depends on an unrefereed 869-file AI proof of $\mu(\pi)=2$—and you didn't just use `OAI.PiExponent.main`, you modified `Parameters` and invoked its internal geometry/analysis in a new regime `1 < ν ≤ 2`."** *(Zudilin, Rivoal, Bugeaud, Schultz)*
   - *Current coverage:* `RESULT.md` is candid that `PiExponent` is unrefereed, but a mathematician reading a standalone note will want to see the **exact interface**: why `AdmissibleJetSurjectivity` (`interpolation.tex`) and `analyticAggregate` (`determinant.tex`) are genuinely independent of $\nu > 2$ and $\tau = \theta$, and that Lean verified this dependency boundary mechanically across all 869 files.
2. **"Why stop at $g^n$? Doesn't your exact divisibility argument give $c\cdot g^n$ (ruling out $o(n)$ runs of *all* digits $d$ and fixed-period blocks), and even fixed finite $S$-unit denominators $q = \prod_{p\in S} p^{e_p}$?"** *(Bugeaud, Rivoal)*
   - *Current coverage:* **Not answered—actually misstated in `HANDOFF.md:166` / `PHASE1.md:67-68`.** Those notes test *coprime* $q_i$ across an unbounded/distinct prime list (`[11, 13]`, `[13, 17, 19]`), where $\gcd = 1$, and prematurely conclude the method needs a single base $g$. See Section 3.3 below for why finite $S$-units **do** work.
3. **"Intuitively, why does $\bar{b}$ drop out and allow $\nu \to 1$, whereas OpenAI stalls at $\nu > 2$? And why can't you break the Dirichlet threshold $\nu = 1$?"** *(Zudilin, Schultz)*
   - *Current coverage:* Well answered technically in `HANDOFF.md` and `PHASE1.md`, but missing from `RESULT.md` in crisp mathematical form. In one paragraph: OpenAI's column weights reach $H$ while row weights are bounded by $\bar{b}H \le \theta H$, and geometric/collision constraints force $A < B < \sqrt{\theta}$, so $\frac{1-\theta}{A-\theta} > 2$. In `SameBase`, row expansion puts the shifted weights $w\cdot b_\rho \approx B H$ inside the column simplex, contributing $g$-adic divisibility $\approx (B - \bar{b})H$ that cancels $\bar{b}$ and replaces $1 - \theta$ with $1 - B$, giving $\frac{1-B}{A-\theta} \to 1$. Meanwhile, $\eta' \to 0$ requires $CA' < 1$, while $C\theta > A$ gives $A' < \theta/A$, enforcing $\nu > 1/A > 1$.
4. **"How does `DigitRunBound` compare to Bugeaud–Kim (2017/2026) and Mahler (1973), and why only digits $0$ and $g-1$?"** *(Bugeaud)*
   - *Current coverage:* Incomplete. Needs explicit distinction between subword complexity $p(n)$ (Bugeaud–Kim) vs. $o(n)$ run bounds (here), and explanation that `0` and `g-1` correspond to $p/g^n$ while arbitrary digit $d$ corresponds to $((g-1)a + d)/((g-1)g^n)$, which requires $c\cdot g^n$ denominators.
5. **"Are your Lean statements genuinely free of Mathlib/definition pitfalls (coercions, `Real.rpow`, `Nat.floor`, `Nat.ceil`, `0.999...` expansions, `n = 0`), and did Comparator check everything cleanly?"** *(Lean / Formal Verification Referee)*
   - *Current coverage:* `RESULT.md` claims semantic soundness without documenting the audit of `Nat.floor`/`Nat.ceil`/`Real.rpow`/`n = 0` or the `1,711` vs `1,741` line count and `enable_nanoda: false` details.

### 3.3 Extensibility Analysis: What Extends vs. Where Structural Barriers Hit

1. **Multiples $q = c \cdot g^n$ (Fixed $c \ge 1$) — EXTENDS DIRECTLY:**
   - Writing $q_i = c\cdot g^{n_i}$ puts $c^{\sum k_{\rho,i}}$ inside the Gaussian integer `z` of `DetDivisibility`, while $n_i \log g = \log q_i - \log c \ge w_i - 1 - \log c$. The error $1/w_*$ becomes $(1 + \log c)/w_* \to 0$ as $q_i \to \infty$.
   - *Consequence:* For fixed $c = g^r - 1$, this rules out $o(n)$ repetitions of **any fixed digit $d \in \{0, \dots, g-1\}$** ($r=1$) and any fixed-period block of length $r$ starting near position $n$.
2. **Fixed Finite $S$-Unit Denominators $q = \prod_{r=1}^s p_r^{e_r}$ — EXTENDS WITH COMPACTNESS + PRIME-BY-PRIME DIVISIBILITY:**
   - Contrary to the impression in `HANDOFF.md:166`, Lemma C **does** extend to a fixed finite set of primes $S = \{p_1, \dots, p_s\}$ for every $\nu > 1$.
   - *Mechanism:* Map each $S$-unit $q$ to $\mathbf{u}(q) = (e_r \log p_r / \log q)_{r=1}^s$ in the compact $(s-1)$-simplex $\Delta^{s-1}$. Covering $\Delta^{s-1}$ by $\varepsilon$-cubes and taking an infinite sequence in one cube gives $e_{i,r} \log p_r \ge (u_r^{\min} - \varepsilon)\log q_i$ with $\sum_r u_r^{\min} \ge 1 - s\varepsilon$. Applying `DetDivisibility` **prime-by-prime** for each $p_r \in S$ shows $p_r^{E_{r,0}} \mid \det(N_H)$ in $\mathbb{Z}[i]$ with $E_{r,0}\log p_r \ge \max(0, u_r^{\min}) \cdot MH(B - \bar{b} - o(1))$. Since $p_1, \dots, p_s$ are pairwise coprime in $\mathbb{Z}$, $\prod_{r=1}^s p_r^{E_{r,0}} \mid \det(N_H)$ in $\mathbb{Z}[i]$ (checking divisibility separately on real and imaginary parts avoids Gaussian prime splitting). Summing gives $\log|N_H| \ge (1 - s\varepsilon)MH(B - \bar{b} - o(1))$, and since $1 - s\varepsilon \le 1$ and $\bar{b} \ge 0$, the remaining $(s\varepsilon)\bar{b} \ge 0$ term helps the lower bound!
3. **Genuine Structural Barriers:**
   - **Two-sided $S$-units ($p = g_1^a$, $q = g_2^b$ with $\gcd(g_1, g_2) = 1$, Ridout exponent $\nu > 0$):** **HITS A HARD BARRIER.** Although `pureEntry` contains $(2 I j p_i)^{\alpha_i - b_i}$ with $\sum_\sigma \alpha_{\sigma,i} \ge \sum_\rho b_{\rho,i}$ on every nonzero permutation term, $b_\rho$ varies freely between $\beta_\rho$ and $\alpha_{\pi(\rho)}$ across different row-expansion choices $f$: terms with $b_\rho \approx \beta_\rho$ carry $g_1^{MH} g_2^0$, while terms with $b_\rho \approx \alpha_{\pi(\rho)}$ carry $g_1^0 g_2^{MH}$. Thus $\gcd_f = 1$, and `DetDivisibility` extracts no common power when $g_1$ and $g_2$ are coprime.
   - **Unbounded prime sets $S$ (e.g., all smooth or arbitrary denominators):** **HITS A HARD BARRIER.** $\Delta^{|S|-1}$ is no longer compact; distinct coordinates $q_i$ can carry disjoint primes so $\gcd_f \prod_i q_i^{k_{\rho,i}} = 1$, collapsing back to OpenAI's $|N_H| \ge 1$ bound ($\mu(\pi) = 2$).
   - **Extension to $\log r$ via Liu–Jiang–Zhang (`arXiv:2610.10192`):** *Conditional / unverified without inspecting their full matrix.* From the published abstract (moving-centre interpolation on $z \mapsto (e^z, z)$), if their $Y$-coordinate is $r^j(1+t)$ with $r = a/b$ fixed and the approximation $p_i/q_i$ enters only as an additive shift $j p_i/q_i$ in $X_i$ (analogous to $j r_i$), then clearing $(ab)^{K h}$ costs only $O(K/w_0) \le O((CB)^m) \to 0$ and Lemma C could plausibly transfer. However, whether their moving-centre height bounds (`r^j` growth in $\mathcal{D}_H$) and geometric/analytic error terms survive unchanged for `1 < ν ≤ 2` cannot be certified without reading `arXiv:2610.10192` directly.
   - **Constants without an interpolation-determinant $\mu = 2$ proof (e.g., $e$, $\zeta(3)$):** **HITS A HARD BARRIER.** For $e = \exp(1)$, $p_i/q_i$ approximates $Y = e^1$ rather than $X = \log e = 1$, forcing $q_i^{j h}$ denominator blowup across $j < K$; for $\zeta(3)$, no weighted-interpolation $\mu = 2$ proof exists at all.

---

## 4. Concrete Recommendations Before Sharing with Mathematicians

1. **Reframe "unconditional" and highlight the exact dependency surface:** State explicitly in the summary note that `SameBase.main` is *arithmetically* unconditional (no Schanuel or Hypothesis A assumptions) and kernel-checked from `Mathlib`, while **mathematically conditional on the validity of OpenAI's unrefereed `PiExponent` interpolation/analytic machinery** in the `1 < ν` regime (pointing directly to the 5-file diff in `Approximation/`).
2. **Add the 5-line $v_g(\pi)$ / $\nu$ dictionary and exact digit-indexing precision:** Explicitly write $\nu_{\text{Lean}} = 1 + v_g^{\text{Bugeaud}}(\pi)$, note that `DigitRunBound` rules out length $\ge \lceil \varepsilon n \rceil$ blocks of `0` and `g-1` starting at position `n+1`, and explicitly cite **Bugeaud–Kim (2017/2026)** explaining why subword complexity from $\mu(\pi)=2$ does not imply `DigitRunBound`.
3. **Include the intuitive "why $\bar{b}$ cancels and $\nu \to 1$" derivation:** Summarize the two-line contrast $-(1 - \theta)$ vs. $-(1 - B)$ and why $CA' < 1$, $C\theta > A$ keeps $\nu > 1/A > 1$ consistent with Dirichlet/nearest-integer rounding.
4. **Correct the $S$-unit / coprime-denominator discussion (and optionally formalize $c\cdot g^n$ or $S$-units):** Replace the blanket claim in `HANDOFF.md` / `PRIOR_WORK_AUDIT.md` with the sharp distinction: $q = c\cdot g^n$ (giving *all* digits $d$ and periodic blocks) and fixed finite $S$-units $q = \prod_{p\in S} p^{e_p}$ **do** follow from Lemma C, whereas two-sided $S$-units and unbounded prime sets hit genuine $\gcd = 1$ barriers.
5. **Fix minor factual/audit nits in `RESULT.md`:** Clarify `11` files (`1,711` lines) under `SameBase/` plus `ComparatorChallenges/PiSameBase.lean` (`30` lines) = `12` new `.lean` files (`1,741` lines), and mention `enable_nanoda: false` explicitly in the Comparator summary alongside the `systemd-run` note.
