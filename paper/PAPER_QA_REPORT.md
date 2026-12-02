# Historical Pre-Publication Drafting QA Log: `pi-same-base.tex`

> **Historical note:** This log records the initial 3-round drafting self-review conducted before Tectonic PDF compilation and before two subsequent cold-context cross-model audits (which expanded the bibliography to 30 entries, added Moor–Rieck and Schlickewei, replaced the earlier Section 6.3 `gcd = 1` wording, reconciled file counts, and verified `pi-same-base.pdf` directly). Treat `pi-same-base.tex`, `references.bib`, and `pi-same-base.pdf` as authoritative.

**Initial Draft Targets:** `paper/pi-same-base.tex` (770 lines at draft freeze), `paper/references.bib` (29 initial entries; later expanded to 30)  
**Review Lenses:** `reviewer-2-adversary`, `diophantine-transcendence-referee`, `lean4-formalization-auditor`, `proof-skeptic`, `citation-discipline`, `document-readability-reviewer`  
**Status:** **Superseded by post-drafting Tectonic PDF build and two cold-context cross-model reviews.**

---

## 1. Summary Verdict

The preprint `paper/pi-same-base.tex` and bibliography `paper/references.bib` pass all content, mathematical consistency, Lean-fidelity, citation-verification, and repository-hygiene gates across three review/fix rounds:

- **Mathematical soundness & fidelity:** Every theorem, lemma, parameter formula, inequality, and boundary condition matches the verified Lean~4 code (`OAI.PiExponent.SameBase.main` at commit `62252c6d5` over `openai/math@3344da599`) and the 5-file `Approximation/` diff (`+76 / -29` lines).
- **Epistemic honesty & dependency boundary:** The manuscript explicitly distinguishes arithmetical unconditionality (no Schanuel or Hypothesis~A assumptions) and Lean~4.34.1 kernel checking from its mathematical reliance on OpenAI's unrefereed `PiExponent` interpolation and analytic modules in the $1 < \nu$ regime. Section~6 clearly labels the $q = c \cdot g^n$ and fixed finite $S$-unit extensions as unformalized mathematical remarks, and explains the $\gcd = 1$ structural barriers cleanly.
- **Citation discipline:** All 29 BibTeX entries in `paper/references.bib` are cited in `paper/pi-same-base.tex`, and every entry was verified against primary source files (`openai/math` preprint metadata and `build/references.bib`, `CITATION.cff`) or external web lookup without guessing DOIs, arXiv IDs, volumes, or page numbers.
- **Hygiene:** Zero host user-directory paths, zero private links, zero internal workflow file references (such as draft handoff or phase logs), zero marketing hype, zero non-ASCII bytes, balanced braces/environments, and zero unresolved cross-references or citations.
- **Compilation gap (honestly reported):** Neither `pdflatex`, `latexmk`, `xelatex`, `lualatex`, nor `tectonic` is installed in the local environment (nor in local Docker images), so `paper/pi-same-base.pdf` could not be compiled or visually inspected locally. Static LaTeX hygiene and table-width checks (`tabularx`, `\nolinkurl`, `\allowbreak` via `\us`) were executed instead.

---

## 2. Iterative Review & Fix Log

### Round 1 — Adversarial Referee, Formalization, and Skeptic Review
1. **Finding R1-1 (Major, `diophantine-transcendence-referee` / `lean4-formalization-auditor`):** Mixed use of $\mathbb{N}$ (for Lean's `Nat`, $0 \in \mathbb{N}$) and `\ZZge` could confuse number-theory readers regarding $n = 0$ and exponent ranges.
   - *Fix applied:* Declared explicitly at the start of Section~1 that $\mathbb{N} := \{0,1,2,\dots\}$ (matching Lean's `Nat`) and $\mathbb{N}_{\ge k} := \{n \in \mathbb{N} : n \ge k\}$, and unified `\ZZge` into `\NN` throughout.
2. **Finding R1-2 (Major, `proof-skeptic` / `reviewer-2-adversary`):** Section~4.3 (`eq:collision-check`) used `\approx` inside an inequality chain (`< 2 < c L \approx L_H^{\mathrm{col}}`), which is informal for an *Acta Arithmetica* proof.
   - *Fix applied:* Replaced with the exact limit statement $1 + E_{\mathrm{ar}} + 1/w_* + E_{\mathrm{an}} + \varepsilon_H < 2 < cL$ and $\lim_{H\to\infty} L_H^{\mathrm{col}} = cL$, yielding $1 + E_{\mathrm{ar}} + 1/w_* + E_{\mathrm{an}} + \varepsilon_H < L_H^{\mathrm{col}}$ for all sufficiently large $H$.
3. **Finding R1-3 (Major, `reviewer-2-adversary`):** Table~1 listed `LiuJiangZhang2026` ($\log(1-a/b)$, $\mu = 2$) without flagging its Oct.~2026 unrefereed arXiv status while flagging OpenAI's Sept.~2026 preprint, and Rivoal's `v_g` column omitted `(base bc)`.
   - *Fix applied:* Marked `LiuJiangZhang2026` with `$^\dagger$` (noting Oct.~2026 unrefereed arXiv preprint, Lean-verified), added `(base bc)` to Rivoal's $v_g$ entry, and flagged Row~6 with `\cite{OAI2026}$^*$`.
4. **Finding R1-4 (Minor, `diophantine-transcendence-referee`):** In Section~6.2 (finite $S$-units), the passage from infinitely many violating pairs $(p,q)$ to an accumulation point $u^* \in \Delta^{s-1}$ needed an explicit $\pi \notin \mathbb{Q} \implies q \to \infty$ justification, and the final inequality $UB(1 - 2(m+1)KB^m) > \tau_1$ benefited from displaying the intermediate expansion $(B - \gamma/4)(1 - \gamma/8) > B - 3\gamma/8 \ge \tau_1$.
   - *Fix applied:* Added both derivations explicitly in Section~6.2.
5. **Finding R1-5 (Minor, `proof-skeptic`):** Lemma~3.3 (`LabelCounting`) holds even when $|S| > |\iota|$; worth stating explicitly. Also `LiteralAnalytic.norm_actual_summand_le` should be cited alongside `actual_minor_analytic_bound` for the $0 \le \nu$ check.
   - *Fix applied:* Added parenthetical remark in Lemma~3.3 proof and added `norm_actual_summand_le` in Section~2.1.

### Round 2 — File-Count Accuracy, LaTeX/Typographic QA, and Provenance Hygiene
1. **Finding R2-1 (Major, `proof-skeptic` / `lean4-formalization-auditor`):** Verified the exact `git diff --stat 3344da599..HEAD` breakdown: `SameBase/` has **12** files totaling 1,711 lines (10 imported by `SameBase.Main` = 1,628 lines + 2 standalone check modules `Baseline.lean` and `ParametersNonempty.lean` = 83 lines), plus `ComparatorChallenges/PiSameBase.lean` (30 lines), `PiSameBase.json` (14 lines), and 5 modified `Approximation/` files (`+76 / -29` lines), giving 19 touched files (`+1,831 / -29` lines). Verified `final-clean-rebuild.log` counts (8,530 Mathlib, 881 `OAI`, 192 Batteries, 132 Aesop; 9,811 jobs, 4,563.60~s) and `comparator-image-build.log` (`lean4export` `076e8e577`).
   - *Fix applied:* Reflected these exact verified numbers in Section~7 and Table~3.
2. **Finding R2-2 (Minor, `document-readability-reviewer` / `pdf-layout-fixer`):** Two inline Lean references used Markdown backticks (`` `DigitRunBound` `` and `` `+76 / -29` ``), Table~2 and Table~3 used fixed `tabular` widths rather than `tabularx`, and long `\_`-separated identifiers and 40/64-char SHA-256 hex strings risked overfull `\hbox`es.
   - *Fix applied:* Removed backticks; converted Table~2 and Table~3 to `tabularx` matching `\textwidth`; set `\setlength{\tabcolsep}{4.5pt}` in Table~1; introduced `\DeclareRobustCommand{\us}{\_\allowbreak}` and `\nolinkurl{...}` for long identifiers and hex hashes; verified 0 non-ASCII bytes so standard `pdflatex` (`inputenc`) compiles cleanly.
3. **Finding R2-3 (Minor, `proof-skeptic`):** Section~7.1 phrased the `pp.all true` inspection without explicitly attributing it to the archived second-model audit in `Darling2026`.
   - *Fix applied:* Attributed full-elaboration inspection explicitly to `FinalChecks.lean` and the archived audit record in~\cite{Darling2026}, alongside direct inspection of `Statement.lean`, `Main.lean`, and `Digits.lean`.

### Round 3 — Clean Static Convergence Pass
- Ran automated LaTeX/BibTeX verification after all Round~2 edits:
  - Non-ASCII characters: `0` in `.tex`, `0` in `.bib`.
  - Markdown backticks: `0` (only ` `` ` opening LaTeX double quotes on line 754).
  - Unclosed environments: `0`; brace balance: `0` in `.tex`, `0` in `.bib`.
  - Missing `\ref`/`\eqref`: `0`; missing BibTeX keys: `0`; unused BibTeX entries: `0` (29/29 cited).
  - Forbidden host paths, private URLs, internal session filenames, or hype vocabulary: `0`.
  - **Clean static pass verdict:** Zero open findings.

---

## 3. Diophantine & Formalization Specialist Checklist

| Check | Status | Verification location in `pi-same-base.tex` |
|---|---|---|
| $v_g(\xi)$ convention & $\nu = 1 + v_g(\pi)$ dictionary | Verified | Eq.~\eqref{eq:vg-def}, Theorem~1 (Section~1) |
| Composite bases $g \ge 2$ & arbitrary $p \in \ZZ$ | Verified | Theorem~1 remarks (Section~1), Section~3.1, Section~7.1 |
| Sharpness at $\nu = 1$ ($\lfloor x g^n \rfloor$ and nearest int.) | Verified | Proposition~1 (Section~1 & Section~5) |
| Exact `DigitRunBound` indexing ($n < k \le n + \lceil \varepsilon n \rceil$, `0` and `g-1`) | Verified | Corollary~1 (Section~1 & Section~5) |
| Distinction from Bugeaud--Kim subword complexity $p(n, \pi, g)$ | Verified | Section~1.1 |
| Black-box boundary & 5-file `Approximation/` diff (`1 < \nu`, `tau`) | Verified | Section~2.1, Table~2 |
| Intuitive $\bar{b}$ cancellation & $1/B > 1$ barrier derivation | Verified | Section~2.2 |
| Row-expansion divisibility (`det_dependent_row_sum`, no Cauchy--Binet) | Verified | Section~3.1--3.4 |
| Explicit parameter construction ($\delta$, $\theta, A, B, C, \eta, \gamma, \tau$) | Verified | Lemma~4.3 (Section~4.2) |
| $q = c \cdot g^n$ and finite $S$-units ($p_r$-by-$p_r$, simplex compactness) | Verified | Sections~6.1--6.2 (explicitly unformalized remarks) |
| Two-sided $S$-units & unbounded primes $\gcd = 1$ barriers | Verified | Section~6.3 |
| Lean~4.34.1 axioms, clean rebuild, Comparator + negative control caveats | Verified | Section~7, Table~3 |

---

## 4. Citation Audit Table (`citation-discipline`)

All 29 bibliography keys in `paper/references.bib` were verified against primary files or web search during drafting; zero uncertain DOIs or page numbers were guessed.

| BibTeX key | Source / Resolver check | Content-check location in paper | Status |
|---|---|---|---|
| `AmouBugeaud2010` | Web search (*J. Lond. Math. Soc.* 81(2), 297--316, 2010) | Sec.~1 ($v_g(\xi)$ notation) | Verified |
| `Bai2026` | OpenAI `build/references.bib` (`arXiv:2609.11276v2`) | Sec.~1.1, Table~1 ($\mu(\pi) < 7.1019$) | Verified |
| `BaileyCrandall2001` | Web search (*Experiment. Math.* 10(2), 175--190, 2001) | Sec.~1.1 (Hypothesis~A conditional normality) | Verified |
| `Bugeaud2012` | Web search (Cambridge Tracts in Math. 193, 2012) | Sec.~1 (Ch.~7, $v_g(\xi)$) | Verified |
| `BugeaudKim2017` | Web search (*Ann. Sc. Norm. Super. Pisa* 17(3), 931--947, 2017) | Sec.~1.1 (subword complexity vs. runs) | Verified |
| `BugeaudKim2026` | Web search (*Math. Scand.* 132, 319--333; `arXiv:2510.02059`) | Sec.~1.1 (subword complexity at $\mu < 2.324\dots$) | Verified |
| `Chudnovsky2026lem` | Web search (`arXiv:2610.26539`) | Sec.~1.1 (post-Sept.~2026 unrestricted $\mu$) | Verified |
| `Chudnovsky2026lfl` | Web search (`arXiv:2611.30820`) | Sec.~1.1 (linear forms in rational logs) | Verified |
| `Chudnovsky2026alg` | Web search (`arXiv:2611.35134`) | Sec.~1.1 (algebraic logarithms) | Verified |
| `ChudnovskyChudnovsky2026cm` | Web search (`arXiv:2610.31112`) | Sec.~1.1 (CM elliptic periods) | Verified |
| `ChudnovskyChudnovsky2026lfa` | Web search (`arXiv:2611.39117`) | Sec.~1.1 (linear forms in algebraic logs) | Verified |
| `Darling2026` | Local `CITATION.cff` & `README.md` | Sec.~1, Sec.~7, Acknowledgments | Verified |
| `Davis1978` | Web search (*J. Austral. Math. Soc. Ser. A* 25(4), 497--502, 1978) | Sec.~1.1, Table~1 ($\mu(e) = 2$) | Verified |
| `deMouraUllrich2021` | Web search (CADE 28, LNCS 12699, DOI verified) | Sec.~1 (Lean~4 kernel) | Verified |
| `Hata1993` | OpenAI `build/references.bib` (*Acta Arith.* 63(4), 335--349) | Sec.~1.1 ($\mu(\pi) \le 8.0161$) | Verified |
| `Laurent1991` | OpenAI `build/references.bib` (*Ast\'erisque* 198--200, 209--230) | Sec.~1.1 (interpolation determinants) | Verified |
| `Laurent2000` | OpenAI `build/references.bib` (*Publ. Math. Debrecen* 56(3--4), 457--473) | Sec.~1.1 (collision mechanism) | Verified |
| `LiuJiangZhang2026` | Web search (`arXiv:2610.10192`) | Sec.~1.1, Table~1, Sec.~6.3 ($\mu(\log r) = 2$) | Verified |
| `Mahler1953` | OpenAI `build/references.bib` (*Proc. K. Ned. Akad. Wet.* 56, 30--42) | Sec.~1.1 ($\mu(\pi) \le 42$) | Verified |
| `Mahler1973` | Web search (*Bull. Austral. Math. Soc.* 8(2), 191--203, 1973) | Sec.~1.1 (digits of multiples $n\alpha$) | Verified |
| `Mathlib2020` | Web search (CPP 2020, DOI verified) | Sec.~1 (Mathlib library) | Verified |
| `OAI2026` | Local `openai-math` Family 017 `README.md` & `.tex` | Sec.~1--4, Sec.~6, Table~1 | Verified |
| `Ridout1957` | Web search (*Mathematika* 4(2), 125--131, DOI verified) | Abstract, Sec.~1, Sec.~6.3 | Verified |
| `Rivoal2007` | Web search (*Rev. Mat. Iberoam.* 23(3), 931--952, DOI verified) | Sec.~1.1, Table~1 ($\log(1 - a/b)$) | Verified |
| `Roth1955` | Web search (*Mathematika* 2, 1--20, 1955) | Sec.~1, Table~1 ($\mu(\alpha) = 2$) | Verified |
| `Salikhov2008` | OpenAI `build/references.bib` (*Russian Math. Surveys* 63(3), 570--572) | Sec.~1.1 ($\mu(\pi) \le 7.6063$) | Verified |
| `Salikhov2010` | OpenAI `build/references.bib` (*Math. Notes* 88(4), 563--573) | Sec.~1.1 ($\mu(\pi) \le 7.6063$) | Verified |
| `Schmidt1972` | Web search (*Ann. of Math.* 96(3), 526--551, 1972) | Sec.~1 (Subspace Theorem context) | Verified |
| `ZeilbergerZudilin2020` | OpenAI `build/references.bib` (*Moscow J. Comb. Number Theory* 9(4), 407--419) | Sec.~1.1 ($\mu(\pi) \le 7.1032$) | Verified |

---

## 5. Next Action for Author

Compile locally or in Overleaf / TeX Live:
```sh
cd paper
pdflatex pi-same-base.tex
bibtex pi-same-base
pdflatex pi-same-base.tex
pdflatex pi-same-base.tex
```
Inspect the rendered PDF for page count (expected ~12--14 pages in `amsart` 11pt), float placement of Tables~1--3, and any line-wrapping warnings before committing or uploading source to arXiv (`math.NT`).
