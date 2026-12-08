# Same-Base Diophantine Approximation of π (`v_g(π) = 0`)

**Author:** Mick Darling (Dollhouse Research / DollhouseMCP)  
**Lean 4 Proof Branch:** [`mickdarling/math` (`same-base`)](https://github.com/mickdarling/math/tree/same-base) — 4 commits ahead of [`openai/math@3344da599`](https://github.com/openai/math/tree/3344da599) ([full diff](https://github.com/mickdarling/math/compare/main...same-base))  
**Lean Version:** Lean 4.34.1 · **Axioms:** `[propext, Classical.choice, Quot.sound]` · **Sorry count:** `0`

---

## Companion paper: partly smooth denominators for logarithms

[Working draft](paper/partly-smooth-logarithms.tex). This is a separate paper: it combines the partly smooth argument for π in this repository with the moving-centre logarithmic setup from [Shawn Krisman’s preprint](https://hexagonmath.org/2612.00426v1), which treats fully smooth denominators. The draft gives a written argument for the sharp threshold `1 + δ` when the cofactor outside a fixed prime set is at most `q^δ`. The extension has not been independently reviewed or verified in Lean. The verification claims below concern the π results only.

[Lean starter patch](partly-smooth-logarithms-lean.patch), based on Krisman’s repository at `7c531763a45e8d40ad13b902afd3579614e035c6`. Lean 4.34.1 checked four standalone cofactor and determinant-comparison lemmas; the patch includes build and axiom-audit instructions. These lemmas are not yet integrated into a formal proof of the new theorem.

## Theorem Statement

This repository accompanies the Lean 4 formalization of `OAI.PiExponent.SameBase.main`, establishing a Ridout-type restricted-denominator lower bound for π in every integer base $g \ge 2$ together with an asymptotic bound on runs of `0` or `g - 1` in the base-$g$ expansion of π.

```lean
theorem OAI.PiExponent.SameBase.main :
  (∀ g : ℕ, 2 ≤ g → ∀ ν : ℝ, 1 < ν → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → ∀ p : ℤ,
    ((g : ℝ) ^ n) ^ (-ν) < |Real.pi - (p : ℝ) / (g : ℝ) ^ n|) ∧
  (∀ g : ℕ, 2 ≤ g → ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
    (∃ k : ℕ, n < k ∧ k ≤ n + ⌈ε * n⌉₊ ∧ ⌊Real.pi * (g : ℝ) ^ k⌋₊ % g ≠ 0) ∧
    (∃ k : ℕ, n < k ∧ k ≤ n + ⌈ε * n⌉₊ ∧ ⌊Real.pi * (g : ℝ) ^ k⌋₊ % g ≠ g - 1))
```

In standard Diophantine approximation notation (Amou–Bugeaud 2010; Bugeaud 2012, Ch. 7), where
$$v_g(\xi) := \sup\left\{ \mu \ge 0 : \|g^n \xi\| < (g^n)^{-\mu} \text{ for infinitely many } n \in \mathbb{N} \right\},$$
Part 1 is equivalent to **$v_g(\pi) = 0$ for every integer base $g \ge 2$** (under the exponent dictionary $\nu = 1 + \mu$, where $\mu$ is the nearest-integer exponent and $v_g(\pi)$ is its supremum), and sharpness (`OAI.PiExponent.SameBase.not_eventually_inv_pow_lt`) confirms that the exponent $\nu = 1$ cannot be reached for any real number.

Part 2 (`DigitRunBound`) shows that for every integer base $g \ge 2$ and every $\varepsilon > 0$, all sufficiently large $n$ have no run of `0` or `g - 1` of length $\ge \lceil \varepsilon n \rceil$ starting at digit position $n + 1$ (i.e. $o(n)$ maximum run length for `0` and `g - 1`). This is logically distinct from subword-complexity bounds deduced from $\mu(\pi) = 2$ alone (Bugeaud–Kim 2017/2026), which do not exclude sparse linear-length runs of zeros.

### Follow-up (5 December 2026): denominators `c · gⁿ` and periodic digit blocks

A further Lean theorem, `OAI.PiExponent.SameBase.periodic_blocks_main`, is deduced from the statement of Part 1 alone. It uses no further determinant work and changes no existing file.

```lean
theorem OAI.PiExponent.SameBase.periodic_blocks_main :
  (∀ g : ℕ, 2 ≤ g → ∀ c : ℕ, 1 ≤ c → ∀ ν : ℝ, 1 < ν → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → ∀ p : ℤ,
    ((g : ℝ) ^ n) ^ (-ν) < |Real.pi - (p : ℝ) / ((c : ℝ) * (g : ℝ) ^ n)|) ∧
  (∀ g : ℕ, 2 ≤ g → ∀ K : ℕ, ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
    ∀ k : ℕ, 1 ≤ k → k ≤ K →
      ∃ j : ℕ, n < j ∧ j + k ≤ n + ⌈ε * n⌉₊ ∧
        ⌊Real.pi * (g : ℝ) ^ (j + k)⌋₊ % g ≠ ⌊Real.pi * (g : ℝ) ^ j⌋₊ % g) ∧
  (∀ g : ℕ, 2 ≤ g → ∀ K : ℕ, ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
    ∀ k : ℕ, 1 ≤ k → k ≤ K → ∀ w : ℕ → ℕ,
      ∃ i : ℕ, n < i ∧ i ≤ n + ⌈ε * n⌉₊ ∧
        ⌊Real.pi * (g : ℝ) ^ i⌋₊ % g ≠ w ((i - (n + 1)) % k))
```

- **Conjunct 1:** the lower bound of Part 1 holds for denominators $c \cdot g^n$ with any fixed integer $c \ge 1$.
- **Conjunct 2:** for all large $n$, the digits in positions $n+1, \dots, n + \lceil \varepsilon n \rceil$ are not $k$-periodic, for any period $k \le K$.
- **Conjunct 3:** the same in block form. Those digits are not the repetition of any block `w 0, …, w (k-1)` of length $k \le K$.

So repetitions of any fixed digit (the case $k = 1$, covering `1` … `g-2` as well as `0` and `g-1`) and of any fixed block such as `1212…` or `12341234…`, at any phase, have length $o(n)$. The threshold depends on the bound $K$ but not on the block.

**Not covered:** block lengths that grow with $n$, and digit patterns that are not periodic (for example a Champernowne-like stretch `123456789101112…`).

**How it is proved:** a fraction $p / (c \cdot g^n)$ has denominator $G^N$ for the base $G = g^a \cdot c$, and $G^N$ exceeds $g^n$ by a factor that is negligible once $a$ is large. So Part 1 in the base $G$ gives the bound. A $k$-periodic stretch of digits gives a fraction with denominator $(g^k - 1) \cdot g^n$.

**Verification status of the follow-up (lighter than for `main`):** `lake build OAI.NumberTheory.PiExponent.SameBase.PeriodicBlocksMain` succeeded on macOS, and `checks/PeriodicBlocksChecks.lean` reports only `[propext, Classical.choice, Quot.sound]` with zero `sorry`. It has **not** been run through Comparator and was not part of the zero-cache rebuild. It is supplied as `periodic-blocks.patch`, one commit (`07459f2f0`) on top of `62252c6d5`.

### Second follow-up (5 December 2026): finite S-unit denominators

A further Lean theorem, `OAI.PiExponent.SameBase.s_units_main`, is also deduced from the statement of Part 1 alone. It changes no existing file.

```lean
theorem OAI.PiExponent.SameBase.s_units_main :
  (∀ S : Finset ℕ, ∀ ν : ℝ, 1 < ν → ∃ Q : ℕ, ∀ q : ℕ, Q ≤ q →
    (∀ r : ℕ, r.Prime → r ∣ q → r ∈ S) → ∀ p : ℤ,
      (q : ℝ) ^ (-ν) < |Real.pi - (p : ℝ) / (q : ℝ)|) ∧
  (∀ g h : ℕ, 2 ≤ g → 2 ≤ h → ∀ ν : ℝ, 1 < ν → ∃ Q : ℕ, ∀ a b : ℕ, Q ≤ g ^ a * h ^ b →
    ∀ p : ℤ, ((g : ℝ) ^ a * (h : ℝ) ^ b) ^ (-ν) <
      |Real.pi - (p : ℝ) / ((g : ℝ) ^ a * (h : ℝ) ^ b)|)
```

- **Conjunct 1:** for a fixed finite set $S$, every fraction $p/q$ whose denominator is large and has all its prime factors in $S$ satisfies $|\pi - p/q| > q^{-\nu}$, for every $\nu > 1$.
- **Conjunct 2:** the special case $q = g^a h^b$, where the two exponents vary independently.

**Not covered:** prime sets that grow with $q$, and exponents $\nu \le 1$.

**How it is proved:** round each exponent of $q$ up to a multiple of a common integer $N$. That gives a base $G$ with $q \mid G^N$, and only finitely many such $G$ occur. Part 1 in those bases gives the bound.

**Verification status (same as the first follow-up):** `lake build OAI.NumberTheory.PiExponent.SameBase.SUnitsMain` succeeded on macOS, and `checks/SUnitsChecks.lean` reports only `[propext, Classical.choice, Quot.sound]` with zero `sorry`. It has **not** been run through Comparator and was not part of the zero-cache rebuild. It is supplied as `s-units.patch`, one commit (`b3455fba6`) on top of `07459f2f0`.

### Third follow-up (5 December 2026): mixed-radix digit runs

A further Lean theorem, `OAI.PiExponent.SameBase.mixed_radix_main`, is deduced from the first conjunct of `s_units_main` alone. It changes no existing file.

```lean
theorem OAI.PiExponent.SameBase.mixed_radix_main :
  ∀ B : ℕ, ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ b : ℕ → ℕ, (∀ i : ℕ, 1 ≤ i → 2 ≤ b i ∧ b i ≤ B) →
    ∀ n : ℕ, N ≤ n →
      (∃ k : ℕ, n < k ∧ k ≤ n + ⌈ε * n⌉₊ ∧
        ⌊Real.pi * ((∏ i ∈ Finset.range k, b (i + 1) : ℕ) : ℝ)⌋₊ % b k ≠ 0) ∧
      (∃ k : ℕ, n < k ∧ k ≤ n + ⌈ε * n⌉₊ ∧
        ⌊Real.pi * ((∏ i ∈ Finset.range k, b (i + 1) : ℕ) : ℝ)⌋₊ % b k ≠ b k - 1)
```

- **Setting:** bases $b_1, b_2, \dots$ with $2 \le b_i \le B$, denominators $q_k = b_1 \cdots b_k$, and digits $d_k = \lfloor \pi q_k \rfloor \bmod b_k$ (a mixed-radix, or Cantor-series, expansion).
- **Statement:** for every $\varepsilon > 0$ and all large $n$, the digits in positions $n+1, \dots, n + \lceil \varepsilon n \rceil$ are not all $0$ and not all equal to the top digit $b_k - 1$. So such runs have length $o(n)$.
- **Uniformity:** the threshold $N$ depends on $B$ and $\varepsilon$ only. The sequence of bases is chosen after $N$.
- **Special case:** $b_i = g$ for all $i$ gives Part 2 of the main theorem.

**Not covered:** unbounded bases, such as the factorial expansion.

**How it is proved:** the denominators $q_n$ have all their prime factors at most $B$, so a long run would give a fraction $p/q_n$ too close to $\pi$ for the S-unit bound.

**Verification status (same as the earlier follow-ups):** `lake build OAI.NumberTheory.PiExponent.SameBase.MixedRadixMain` succeeded on macOS, and `checks/MixedRadixChecks.lean` reports only `[propext, Classical.choice, Quot.sound]` with zero `sorry`. It has **not** been run through Comparator and was not part of the zero-cache rebuild. It is supplied as `mixed-radix.patch`, one commit (`eebcb4444`) on top of `b3455fba6`.

### Fourth follow-up (5 December 2026): partly smooth denominators, threshold $1 + \delta$

A further Lean theorem, `OAI.PiExponent.SameBase.partly_smooth_main`. Unlike the first three follow-ups it is **not** deduced from the main theorem's statement: it goes back into the determinant argument. It changes no existing file.

```lean
theorem OAI.PiExponent.SameBase.partly_smooth_main :
  ∀ g : ℕ, 2 ≤ g → ∀ δ ν : ℝ, 0 ≤ δ → δ ≤ 1 → 1 + δ < ν → ∃ Q : ℕ, ∀ c n : ℕ, 1 ≤ c →
    Q ≤ c * g ^ n → (c : ℝ) ≤ ((c : ℝ) * (g : ℝ) ^ n) ^ δ → ∀ p : ℤ,
      ((c : ℝ) * (g : ℝ) ^ n) ^ (-ν) < |Real.pi - (p : ℝ) / ((c : ℝ) * (g : ℝ) ^ n)|
```

- **Setting:** a base $g \ge 2$, a number $0 \le \delta \le 1$, and denominators $q = c \cdot g^n$ whose cofactor satisfies $1 \le c \le q^\delta$. The cofactor may grow with $q$.
- **Statement:** for every $\nu > 1 + \delta$ and all large such $q$, $|\pi - p/q| > q^{-\nu}$ for every integer $p$.
- **$\delta = 0$:** forces $c = 1$. This is Part 1 of the main theorem (checked in Lean: `powerBaseLowerBound_of_partlySmooth`).
- **$\delta = 1$:** allows every denominator. This is OpenAI's bound for exponents above 2 (checked in Lean: `allDenominators_of_partlySmooth`).
- **Sharpness:** the exponent $1 + \delta$ cannot be lowered, by Dirichlet's theorem. That part is in the paper (Proposition 1.8) and is not formalized.

**How it is proved:** the hypothesis $c \le q^\delta$ says that $g$ carries at least the share $1 - \delta$ of $\log q$. The divisibility bound of Lemma C is used with that share, and the leftover multiple of the mean row weight is kept through the comparison with OpenAI's analytic upper bound. The paper's Section 4.4 has the proof; [`docs/partly-smooth-proof-check.md`](docs/partly-smooth-proof-check.md) is the earlier hand check that the Lean proof follows.

**Verification status (same as the earlier follow-ups, and it matters more here):** `lake build OAI.NumberTheory.PiExponent.SameBase.PartlySmoothMain` succeeded on macOS, and `checks/PartlySmoothChecks.lean` reports only `[propext, Classical.choice, Quot.sound]` with zero `sorry`. It has **not** been run through Comparator and was not part of the zero-cache rebuild. No mathematician has reviewed it. It rests on OpenAI's unrefereed proof in the same way the main theorem does. It is supplied as `partly-smooth.patch`, one commit (`2aa21de7a`) on top of `eebcb4444`.

What might be proved next, and what cannot, is mapped in [`docs/next-provable-extensions.md`](docs/next-provable-extensions.md).

---

## Method & Dependency Surface

The proof builds on OpenAI's September 2026 Lean 4 proof of $\mu(\pi) = 2$ (`openai/math`, commit `3344da599`). OpenAI's proof constructs an interpolation matrix from successive good rational approximations and contradicts an arithmetic lower bound against an analytic upper bound.

This extension changes only the **arithmetic lower bound** when all denominators share a common base $q_i = g^{n_i}$:

1. **Row-expansion divisibility (`Lemma C`):** Expanding the cleared determinant row-by-row via OpenAI's `MatrixTranslation.det_dependent_row_sum` (without Cauchy–Binet) shows that every choice of shifted pure rows with nonzero determinant carries a large power of $g$ in $\mathbb{Z}[i]$, cancelling the mean row weight $\bar{b}$ and improving the arithmetic lower bound from $-(1 - \theta)$ to $-(1 - B)$.
2. **Parameter regime (`Lemma E`):** Allowing $\tau = B - \gamma/2$ separates the arithmetic gap from $\theta$ and yields valid parameters for every $\nu > 1$ as $\delta \to 0^+$.
3. **Minimal upstream diff:** Exactly **5 files** under `Approximation/` are modified (`+76 / -29` lines) to generalize the parameter layer from `2 < ν` to `1 < ν`. OpenAI's `OAI.PiExponent.main`, `Statement.lean`, `ComparatorChallenges/PiExponent.lean`, and all downstream algebraic-geometry and analytic modules are untouched.

**Extensibility note:** The bound for denominators $q = c \cdot g^n$, and with it the $o(n)$ bound for *all* digits $0, \dots, g-1$ and fixed-period blocks, is now a formalized corollary (see the follow-up above and Corollary 1.4 / Section 5.1 of [`paper/pi-same-base.tex`](paper/pi-same-base.tex)). The bound for fixed finite $S$-unit denominators $q = \prod_{p \in S} p^{e_p}$ is likewise a formalized corollary (second follow-up above; Corollary 1.5 / Section 5.2 of the paper). Two-sided $S$-unit approximations below $\nu = 1$, unbounded prime sets, periods growing with $n$, and non-periodic digit patterns lie outside the present argument (Section 6.3 of the paper).

---

## Scope, Caveats & Transparency

- **Formal truth vs. peer review:** In Lean 4.34.1, the complete transitive proof dependencies of `OAI.PiExponent.SameBase.main` are kernel-checked down to `[propext, Classical.choice, Quot.sound]` with zero `sorry`s, zero `admit`s, and zero `native_decide`s. It is *arithmetically unconditional* (no Schanuel conjecture or Hypothesis A assumptions). However, it mathematically invokes OpenAI's unrefereed `PiExponent` interpolation/analytic machinery in the `1 < ν ≤ 2` regime and has **not yet undergone human specialist peer review**.
- **Ineffective:** Like Roth's theorem, Ridout's theorem, and OpenAI's $\mu(\pi) = 2$ theorem, the proof proceeds by contradiction and supplies no effective threshold $N(g, \nu)$ or $N(g, \varepsilon)$.
- **Comparator configuration:** Lean's Linux `Comparator` (`leanprover/comparator`, commit `d03acab15`, with `landrun` `573aa723a`) accepted both `PiExponent.json` (positive control) and `PiSameBase.json`, and rejected the weakened negative control (`1 ≤ ν` with statement-mismatch diagnostic). Matching OpenAI's `PiExponent.json`, `PiSameBase.json` uses `"enable_nanoda": false` (Lean's built-in C++ kernel via `lean4export`). The container run enforced Landlock ABI v8 filesystem confinement and `--network none` without `systemd-run`'s `AF_UNIX` restriction, and was run by the same author—independent third-party replay is welcomed.
- **AI-assisted formalization & verification:** The Lean formalization, independent second-model verification, and AI-assisted reviews were produced and orchestrated using multi-model workflows built with DollhouseMCP elements. All formal statements and proofs are self-contained Lean 4 code verifiable independently of the tooling used to produce them.

---

## Verification & Reproduction

### 1. Apply the standalone patch to `openai/math`

`same-base.patch` (`115,209` bytes, SHA-256 `b6ce2bdee1c66933d082f8da73e0b9216a5b754eac0c3caf45871ef1696608bc`) reproduces commit `62252c6d5` (tree `95822deb95d1649532c53a0d729d7fed889b01d7`) identically on top of `openai/math@3344da599`:

```sh
git clone https://github.com/openai/math openai-math
cd openai-math
git checkout 3344da599
git apply ../same-base.patch
cd lean
lake exe cache get
lake build OAI.NumberTheory.PiExponent.SameBase.Main
lake env lean ../../checks/FinalChecks.lean
```

To also build the periodic-block follow-up, apply the second patch (`periodic-blocks.patch`, `21,801` bytes, SHA-256 `1d7229f1095f3601875abae0e4c2cee861bb4f6626bc2b35f0bb29c6d7d0c40e`) on top. It reproduces commit `07459f2f0` (tree `4199b832dceb641b775a3f988e7a1130b9387e76`):

```sh
cd ..                       # back to the openai-math root
git apply ../periodic-blocks.patch
cd lean
lake build OAI.NumberTheory.PiExponent.SameBase.PeriodicBlocksMain
lake env lean ../../checks/PeriodicBlocksChecks.lean
```

To also build the S-unit follow-up, apply the third patch (`s-units.patch`, `18,929` bytes, SHA-256 `a28411c6c240b793c0938716a28bc716877797288c5fca19a8ffba95edd34f2c`) on top of the second. It reproduces commit `b3455fba6` (tree `aedd735c8d1b306ea5ee6d64e367716969db7095`):

```sh
cd ..                       # back to the openai-math root
git apply ../s-units.patch
cd lean
lake build OAI.NumberTheory.PiExponent.SameBase.SUnitsMain
lake env lean ../../checks/SUnitsChecks.lean
```

To also build the mixed-radix follow-up, apply the fourth patch (`mixed-radix.patch`, `18,269` bytes, SHA-256 `b511ae213f11d6bc6c51bc4a10affb0cf5fbd4b411b81ba5f85f61d2d5932861`) on top of the third. It reproduces commit `eebcb4444` (tree `0b86714ab26f78b87881e7aa241ce8af474eb858`):

```sh
cd ..                       # back to the openai-math root
git apply ../mixed-radix.patch
cd lean
lake build OAI.NumberTheory.PiExponent.SameBase.MixedRadixMain
lake env lean ../../checks/MixedRadixChecks.lean
```

To also build the partly smooth follow-up, apply the fifth patch (`partly-smooth.patch`, `44,803` bytes, SHA-256 `de0b8101246d797df9e300d8ab32e9f5abd05f4b26463dfee0a666831a0636ec`) on top of the fourth. It reproduces commit `2aa21de7a` (tree `83575067cdb462a7464433e1dbfacff2c27d1bae`):

```sh
cd ..                       # back to the openai-math root
git apply ../partly-smooth.patch
cd lean
lake build OAI.NumberTheory.PiExponent.SameBase.PartlySmoothMain
lake env lean ../../checks/PartlySmoothChecks.lean
```

### 2. Replay OpenAI's Linux Comparator (with positive & negative controls)

This replay covers `same-base.patch` only. The four follow-ups have no Comparator challenge yet.

From the root of this repository (~40 minutes total, including Docker image build and Mathlib cache fetch):

```sh
docker build -t pi-same-base-comparator comparator/
docker volume create pi-same-base-comparator-work
docker run --rm -v pi-same-base-comparator-work:/work \
  -v "$PWD/same-base.patch:/in/same-base.patch:ro" \
  -v "$PWD/comparator:/scripts:ro" \
  pi-same-base-comparator bash /scripts/prepare.sh
docker run --rm --network none -v pi-same-base-comparator-work:/work \
  -v "$PWD/comparator:/scripts:ro" pi-same-base-comparator \
  bash -c 'bash /scripts/run.sh PiExponent PiSameBase && bash /scripts/negative-control.sh'
```

Expected outcomes:
- `PiExponent` (control): accepted by Comparator, exit `0`
- `PiSameBase` (target): accepted by Comparator, exit `0`
- `PiSameBaseNegativeControl` (`1 ≤ ν`): rejected by Comparator with exit `1` (`Challenge and solution theorem statement do not match`), causing the wrapper `negative-control.sh` to exit `0` on observed mismatch

---

## Repository Contents

| Path | Description |
|---|---|
| [`RESULT.md`](RESULT.md) | Complete technical report: statement, file-by-file proof architecture, upstream diff, zero-cache rebuild log summary, and Comparator verification details |
| [`same-base.patch`](same-base.patch) | Standalone 4-commit git patch over `openai/math@3344da599` (12 new `SameBase/*.lean` files totaling 1,711 lines + 1 challenge file `PiSameBase.lean` of 30 lines = 13 new `.lean` files totaling 1,741 lines, `PiSameBase.json`, and 5 modified `Approximation/` files) |
| [`periodic-blocks.patch`](periodic-blocks.patch) | Follow-up 1-commit git patch over `62252c6d5`: 2 new files, `SameBase/PeriodicBlocks.lean` (311 lines) and `SameBase/PeriodicBlocksMain.lean` (53 lines); no existing file modified |
| [`s-units.patch`](s-units.patch) | Second follow-up 1-commit git patch over `07459f2f0`: 2 new files, `SameBase/SUnits.lean` (298 lines) and `SameBase/SUnitsMain.lean` (46 lines); no existing file modified |
| [`mixed-radix.patch`](mixed-radix.patch) | Third follow-up 1-commit git patch over `b3455fba6`: 2 new files, `SameBase/MixedRadix.lean` (286 lines) and `SameBase/MixedRadixMain.lean` (42 lines); no existing file modified |
| [`partly-smooth.patch`](partly-smooth.patch) | Fourth follow-up 1-commit git patch over `eebcb4444`: 3 new files, `SameBase/PartlySmoothArithmetic.lean` (360 lines), `SameBase/PartlySmoothParameters.lean` (124 lines) and `SameBase/PartlySmoothMain.lean` (305 lines); no existing file modified |
| [`evidence/`](evidence/) | Verbatim axiom-check and Linux Comparator replay logs (`final-checks.log`, `phase3-checks.log`, `comparator-sandbox-test.log`, `comparator-prepare.log`, `comparator-run.log`), plus the follow-ups' macOS build and axiom-check logs (`periodic-blocks-build.log`, `periodic-blocks-checks.log`, `s-units-build.log`, `s-units-checks.log`, `mixed-radix-build.log`, `mixed-radix-checks.log`, `partly-smooth-build.log`, `partly-smooth-checks.log`) |
| [`checks/`](checks/) | Lean axiom/statement checks (`FinalChecks.lean`, `Phase3Checks.lean`, `Phase4Checks.lean`, `PrintAxioms.lean`, `PeriodicBlocksChecks.lean`, `SUnitsChecks.lean`, `MixedRadixChecks.lean`, `PartlySmoothChecks.lean`) and Python numerical/parameter checks, including `partly_smooth_arithmetic.py` for the proof-check memo |
| [`docs/next-provable-extensions.md`](docs/next-provable-extensions.md) | Planning note: which further extensions look provable, which are heuristic candidates, and which are barriers. Not a result |
| [`docs/partly-smooth-proof-check.md`](docs/partly-smooth-proof-check.md) | Paper-and-pencil proof check of the threshold $1 + \delta$ for denominators $c \cdot g^n$ with $c \le q^\delta$. The lower bound it checks is now formalized (`partly_smooth_main`, fourth follow-up). Its other contents are not: the sharpness of $1 + \delta$ and the consequences for repeated digit blocks |
| [`comparator/`](comparator/) | Reproducible Docker + `landrun` Comparator harness and negative control (`PiSameBaseNegativeControl.{lean,json}`) |
| [`audits/PRIOR_WORK_AUDIT.md`](audits/PRIOR_WORK_AUDIT.md) | Prior-work & novelty literature survey (classical Ridout/Bugeaud/Rivoal literature + post-Sept 2026 `PiExponent` follow-ups) |
| [`audits/GEMINI_AUDIT.md`](audits/GEMINI_AUDIT.md) | Independent second-model AI-assisted review of the Lean formalization (verdict: `PASS`) |
| [`audits/REFEREE_AUDIT.md`](audits/REFEREE_AUDIT.md) | Additional AI-assisted mathematical & formalization review (historical pre-paper review; not human peer review) |
| [`paper/`](paper/) | AMS LaTeX preprint (`pi-same-base.tex`, `references.bib`, compiled `pi-same-base.pdf`) |
| [`same_base_divisibility_test.py`](same_base_divisibility_test.py) | Early numerical divisibility exploration script |
| [`CITATION.cff`](CITATION.cff) | Machine-readable citation metadata |
| [`LICENSE`](LICENSE) | Apache License 2.0 (matching `openai/math`) |
