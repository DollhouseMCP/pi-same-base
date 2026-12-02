# Same-Base Diophantine Approximation of π (`v_g(π) = 0`)

**Author:** Mick Darling (Dollhouse Research / DollhouseMCP)  
**Lean 4 Proof Branch:** [`mickdarling/math` (`same-base`)](https://github.com/mickdarling/math/tree/same-base) — 4 commits ahead of [`openai/math@3344da599`](https://github.com/openai/math/tree/3344da599) ([full diff](https://github.com/mickdarling/math/compare/main...same-base))  
**Lean Version:** Lean 4.34.1 · **Axioms:** `[propext, Classical.choice, Quot.sound]` · **Sorry count:** `0`

---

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

---

## Method & Dependency Surface

The proof builds on OpenAI's September 2026 Lean 4 proof of $\mu(\pi) = 2$ (`openai/math`, commit `3344da599`). OpenAI's proof constructs an interpolation matrix from successive good rational approximations and contradicts an arithmetic lower bound against an analytic upper bound.

This extension changes only the **arithmetic lower bound** when all denominators share a common base $q_i = g^{n_i}$:

1. **Row-expansion divisibility (`Lemma C`):** Expanding the cleared determinant row-by-row via OpenAI's `MatrixTranslation.det_dependent_row_sum` (without Cauchy–Binet) shows that every choice of shifted pure rows with nonzero determinant carries a large power of $g$ in $\mathbb{Z}[i]$, cancelling the mean row weight $\bar{b}$ and improving the arithmetic lower bound from $-(1 - \theta)$ to $-(1 - B)$.
2. **Parameter regime (`Lemma E`):** Allowing $\tau = B - \gamma/2$ separates the arithmetic gap from $\theta$ and yields valid parameters for every $\nu > 1$ as $\delta \to 0^+$.
3. **Minimal upstream diff:** Exactly **5 files** under `Approximation/` are modified (`+76 / -29` lines) to generalize the parameter layer from `2 < ν` to `1 < ν`. OpenAI's `OAI.PiExponent.main`, `Statement.lean`, `ComparatorChallenges/PiExponent.lean`, and all downstream algebraic-geometry and analytic modules are untouched.

**Extensibility note:** As documented in [`paper/pi-same-base.tex`](paper/pi-same-base.tex) (Section 6), the same divisibility mechanism extends directly to denominators $q = c \cdot g^n$ (yielding maximum run length $o(n)$ for *all* digits $0, \dots, g-1$ and fixed-period blocks) and to fixed finite $S$-unit denominators $q = \prod_{p \in S} p^{e_p}$, whereas two-sided $S$-unit approximations below $\nu = 1$ and unbounded prime sets lie outside the finite-$S$ compactness mechanism.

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

### 2. Replay OpenAI's Linux Comparator (with positive & negative controls)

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
| [`evidence/`](evidence/) | Verbatim axiom-check and Linux Comparator replay logs (`final-checks.log`, `phase3-checks.log`, `comparator-sandbox-test.log`, `comparator-prepare.log`, `comparator-run.log`) |
| [`checks/`](checks/) | Lean axiom/statement checks (`FinalChecks.lean`, `Phase3Checks.lean`, `Phase4Checks.lean`, `PrintAxioms.lean`) and Python numerical/parameter checks |
| [`comparator/`](comparator/) | Reproducible Docker + `landrun` Comparator harness and negative control (`PiSameBaseNegativeControl.{lean,json}`) |
| [`audits/PRIOR_WORK_AUDIT.md`](audits/PRIOR_WORK_AUDIT.md) | Prior-work & novelty literature survey (classical Ridout/Bugeaud/Rivoal literature + post-Sept 2026 `PiExponent` follow-ups) |
| [`audits/GEMINI_AUDIT.md`](audits/GEMINI_AUDIT.md) | Independent second-model AI-assisted review of the Lean formalization (verdict: `PASS`) |
| [`audits/REFEREE_AUDIT.md`](audits/REFEREE_AUDIT.md) | Additional AI-assisted mathematical & formalization review (historical pre-paper review; not human peer review) |
| [`paper/`](paper/) | AMS LaTeX preprint (`pi-same-base.tex`, `references.bib`, compiled `pi-same-base.pdf`) |
| [`same_base_divisibility_test.py`](same_base_divisibility_test.py) | Early numerical divisibility exploration script |
| [`CITATION.cff`](CITATION.cff) | Machine-readable citation metadata |
| [`LICENSE`](LICENSE) | Apache License 2.0 (matching `openai/math`) |
