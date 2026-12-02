# Prior-Work & Novelty Audit: `PowerBaseLowerBound(pi)` and `DigitRunBound(pi)`

**Date:** 2026-12-02  
**Status:** `OAI.PiExponent.SameBase.main` passed a full zero-cache macOS rebuild (`CHECK_EXIT=0`, `0 sorry`, `[propext, Classical.choice, Quot.sound]`), OpenAI's Linux `landrun` Comparator 3-for-3 (`PiExponent=0`, `PiSameBase=0`, `NegativeControl=1`), an independent second-model Gemini audit (`GEMINI_AUDIT.md`: `PASS`), and a specialist referee audit (`REFEREE_AUDIT.md`: `SOUND WITH MINOR CAVEATS`). See `../RESULT.md`, `GEMINI_AUDIT.md`, and `REFEREE_AUDIT.md`.

---

## 1. Bottom-Line Novelty Verdict

- **Verdict:** **Genuinely novel (high confidence, ~85–90%)**, conditional on the validity of OpenAI's unrefereed September 2026 `PiExponent` Lean proof and human audit of the top-level Lean definitions.
- **Exact status:**
  - **No classical or pre-2026 theorem** proves $|\pi - p/g^n| > g^{-\nu n}$ for any $\nu < 2$ (let alone every $\nu > 1$) in any integer base $g \ge 2$, nor does any classical theorem rule out runs of $0$ or $g-1$ of length $> \varepsilon n$ (i.e. $o(n)$) in the base-$g$ expansion of $\pi$.
  - **No post-September 2026 follow-up** to OpenAI's `PiExponent` preprint (across arXiv `2609.*`–`2612.*`, `openai/math`, `formal-conjectures`, blogs, and tracking sites) was found that proves or states a Ridout-type / restricted-denominator ($p/g^n$ or $S$-unit) exponent $\nu > 1$ for $\pi$ or the resulting $o(n)$ digit-run bound. Every follow-up found generalizes the *number* being approximated (rational/algebraic logarithms, CM elliptic periods, linear forms in logarithms) while staying in the unrestricted-denominator regime ($\mu = 2$ or generic Minkowski exponent $n$).
  - **In standard Diophantine notation ($v_g(\xi)$ of Amou–Bugeaud 2010 / Bugeaud 2012):** this appears to be the **first arithmetically unconditional Ridout-type theorem ($v_g(\pi) = 0$ for every base $g \ge 2$) for any classical transcendental constant** (free of unproven transcendence/normality conjectures such as Schanuel or Hypothesis A, and kernel-checked in Lean 4 on top of OpenAI's unrefereed `PiExponent` formalization; even for $e$, only $\mu(e) = 2$ is classically known, not $v_g(e) = 0$).
  - **Relation to Bugeaud–Kim (2017 / 2026) and extensibility:** Bugeaud & Kim (*Ann. Sc. Norm. Super. Pisa* 2017, `arXiv:1510.00282`; *Math. Scand.* 2026, `arXiv:2510.02059`) deduce lower bounds on base-$b$ subword complexity $p(n, \xi, b)$ from $\mu(\xi) = 2$, which is logically distinct from `DigitRunBound` (high subword complexity does not rule out sparse linear-length runs of zeros). As noted in `REFEREE_AUDIT.md`, Lemma C also extends directly to $q = c \cdot g^n$ (all digits and fixed-period blocks) and fixed finite $S$-unit denominators.
- **Remaining blind spots (~10–15%):**
  1. Unindexed / very recent work from late Nov – Dec 2, 2026 (brand-new arXiv submissions, Lean Zulip threads, private forks/PRs).
  2. The Nov 28, 2026 GitHub issue cited in `PHASE1.md` (not directly retrievable via web index; `PHASE1.md` notes it only proposed the weaker exponent-2 digit corollary).
  3. Full PDF remarks inside Chudnovsky's Nov 2026 preprints (`2611.30820`, `2611.35134`, `2611.39117`), though their abstracts/summaries all treat unrestricted denominators and linear forms in logarithms.
  4. Specialist confirmation from a named Diophantine-approximation mathematician.

---

## 2. Post-September 2026 Follow-Ups to OpenAI's `PiExponent` Paper

None of the follow-ups to OpenAI's September 24, 2026 `PiExponent` preprint (`github.com/openai/math`, Family 017) address restricted denominators $p/g^n$, Ridout-type exponents $\nu > 1$, or $o(n)$ digit runs:

| Work | Authors / Venue | Main Result | Overlap with `PowerBaseLowerBound`? |
|---|---|---|---|
| **arXiv:2610.10192** (*Irrationality exponents of logarithms of positive rational numbers*, Oct/Nov 2026) | Jingwen Liu, Kai Jiang, Pingwen Zhang | $\mu(\log r) = 2$ for all $r \in \mathbb{Q}_{>0} \setminus \{1\}$ (Lean verified). | None — unrestricted denominators ($\mu = 2$) for $\log r$. |
| **arXiv:2610.26539** (*The irrationality exponent of the lemniscate period*, Oct 2026) | Gregory V. Chudnovsky | $\mu(\Omega) = 2$ (lemniscate period, Lean 4). | None — unrestricted denominators. |
| **arXiv:2610.28079** (*Irrationality exponents of logarithmic numbers*, Oct 2026) | Gregory V. Chudnovsky | Degree-dependent bounds for algebraic logarithms, ratios of logs, graded Padé bounds (Lean 4). | None — unrestricted denominators. |
| **arXiv:2610.31112** (*Irrationality Exponents of Real CM Elliptic Periods*, Oct 2026) | Gregory V. & David V. Chudnovsky | $\mu = 2$ for real CM elliptic periods over $\mathbb{Q}$, $\mu(\Omega^n) = O(n \log 2n)$. | None — unrestricted denominators. |
| **arXiv:2611.30820** (*Linear forms in logarithms of rational numbers*, Nov 2026) | Gregory V. Chudnovsky (Lean 4) | Ineffective lower bound $\|h_0 + \sum_{i=1}^n h_i \log a_i\| > C H^{-n-\varepsilon}$. | None — for $n=1$ this is unrestricted $\mu(\log a_1)=2$, not $p/g^n$. |
| **arXiv:2611.35134** (*Logarithms of algebraic numbers*, Nov 2026) | Gregory V. Chudnovsky | Irrationality exponents of algebraic logarithms. | None — unrestricted denominators. |
| **arXiv:2611.39117** (*Linear forms in logarithms of algebraic numbers*, Nov 2026) | Gregory V. & David V. Chudnovsky (Lean 4) | Linear forms in logarithms of algebraic numbers. | None — unrestricted denominators. |
| **arXiv:2609.13626** (Oct 2026 update) | Cites $\mu(\pi)=2$ | Pointwise ergodic theorems along oscillating sequences. | None. |
| **Concurrent classical-method papers:** **arXiv:2609.11276** (Yufei Bai, $\mu(\pi) \le 7.101862832357$); **arXiv:2610.02912** (David Niedbala Giraudin, $\mu(\zeta(2)) < 5.0193784$); **arXiv:2610.06838** (Li Lai) | Classical hypergeometric/integral methods | Incremental improvements to unrestricted irrationality measures. | None. |

---

## 3. Classical & Pre-2026 Literature on $|\pi - p/g^n|$ and Base-$g$ Digit Runs

In the notation of **Amou & Bugeaud (2010)** and **Bugeaud (2012)** (*Distribution Modulo One and Diophantine Approximation*, Cambridge Tracts in Math. 193, Ch. 7):
$$v_b(\xi) := \sup\left\{v \ge 0 : \|b^n \xi\| \le (b^n)^{-v} \text{ for infinitely many } n \in \mathbb{N}\right\}.$$
`PowerBaseLowerBound(pi)` is exactly equivalent to **$v_g(\pi) = 0$ for every integer $g \ge 2$** (equivalently $\lim_{n\to\infty} \|g^n \pi\|^{1/n} = 1$).

- **General irrationality measure of $\pi$:** Mahler (1953, $\le 42$) → Hata (1993, $\le 8.0161$) → Salikhov (2008/2010, $\le 7.6063$) → Zeilberger–Zudilin (2020, $\le 7.1032$) → Bai (Sept 2026, $\le 7.1019$). Pre-2026 best bound on $|\pi - p/g^n|$ was simply $v_g(\pi) \le \mu(\pi) - 1 \le 6.1019$. OpenAI's $\mu(\pi) = 2$ alone only implies $v_g(\pi) \le 1$ (runs $\le (1+\varepsilon)n$).
- **Tanguy Rivoal (2007), *Rev. Mat. Iberoam.* 23(3), 931–952:** Applies only to $\log(1 - a/b)$ (not $\pi$; note correction to `PHASE1.md`: Rivoal 2007 does not mention $\pi$, only noting weaker results for $\exp$), with exponent $\Lambda(ac,bc) > 1$ strictly for any fixed argument (approaching $1$ only as $b \to \infty$) and bases tied to $b$.
- **Ridout (1957), Corvaja–Zannier, Bennett–Bugeaud (2012):** Prove $v_g(\alpha) = 0$ (and effective versions for quadratic irrationals) for **algebraic** irrationals only.
- **Amou–Bugeaud (2010), Bugeaud (2012), Adamczewski (2010), Waldschmidt:** Confirm $v_b(\xi)$ is unknown for every classical transcendental constant ($\pi, e, \log 2$) in every base $b \ge 2$.
- **Mahler (1973), Rhin (1987), Baker's theorem, BBP / Bailey–Crandall (2001/2002):** None yields $v_g(\pi) < 1$ or unconditional $o(n)$ digit runs ($p$-adic linear forms fail because $\log_p(-1) = 0$ in $\mathbb{Q}_p$; BBP normality rests on unproven Hypothesis A).
- **MathOverflow (#23547, #90170, #420790):** Confirm the only unconditional bounds preventing early runs of zeros in $\pi$ come from its general irrationality measure.

---

## 4. Comparison Table: What Is New vs. Previously Known

| Property / Result | Algebraic irrationals ($\sqrt{2}$, etc.) | $\log(1 - a/b)$ ($b$ large) | $e$ | $\pi$ (pre-Sept 2026) | $\pi$ (OpenAI $\mu(\pi)=2$ alone) | $\pi$ (This Lean Proof) |
|---|---|---|---|---|---|---|
| Unrestricted $\mu(\xi)$ | $= 2$ (Roth 1955) | $= 2$ (Liu–Jiang–Zhang, Oct 2026) | $= 2$ (Euler / Davis 1978) | $\le 7.1019$ (Bai Sept 2026) | $= 2$ (OpenAI Sept 2026, unrefereed) | $= 2$ (unchanged) |
| Restricted $|\xi - p/g^n| > g^{-\nu n}$ for **all** $g \ge 2$ | Every $\nu > 1$ ($v_g = 0$, Ridout 1957) | Only $\Lambda(ac,bc) > 1$ for bases $bc$ (Rivoal 2007) | Only $\nu > 2$ ($v_g \le 1$) | Only $\nu > 7.1019$ | Only $\nu > 2$ ($v_g \le 1$) | **Every $\nu > 1$ ($v_g(\pi) = 0$) for all $g \ge 2$ — NEW** |
| Max run length of $0$s or $(g-1)$s starting at digit $n$ | $o(n)$ (Ridout 1957) | $(\Lambda - 1 + o(1))n$ | $(1 + o(1))n$ | $\le 6.102\,n$ | $(1 + o(1))n$ | **$o(n)$ in every base $g \ge 2$ — NEW** |

---

## 5. Recommended Next Steps for Expert Sanity Check

1. Wait for the local `lake clean` from-scratch rebuild (`logs/final-clean-rebuild.log`) to complete cleanly.
2. Manually check the Nov 28, 2026 GitHub issue on `openai/math` and spot-check Chudnovsky's Nov 2026 PDFs (`2611.30820`, `2611.35134`, `2611.39117`) for any remarks mentioning `Ridout`, `base`, `digit`, or `S-unit`.
3. Best specialists to consult for a quick sanity check:
   - **Yann Bugeaud** (Strasbourg) — world authority on $v_b(\xi)$, base-$b$ expansions, and Ridout-type bounds.
   - **Tanguy Rivoal** (Grenoble) or **Stéphane Fischler** (Paris-Saclay) — closest prior work on restricted-denominator measures.
   - **Wadim Zudilin** (Radboud) — leading authority on irrationality measures of $\pi$.
   - **Lean Zulip** (`#mathematics` / `#FormalConjectures`) — fast community check on whether anyone has formalized a same-base extension of `OAI.PiExponent`.
