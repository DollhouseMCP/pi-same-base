# What can be proved next, and what cannot

Written 5 December 2026, after the finite S-unit corollary was formalized. Revised the same
day after a second-model audit of this note, again after item 2.3 was formalized and
item 3.1 was checked on paper, and again after item 3.1 was formalized.

This is a planning note, not a result. Section 1 lists what Lean has checked. Everything in
sections 2 to 4 is unproved, except the items marked formalized (2.3 and 3.1). Each item carries a confidence label:

- **Hand-checked**: I derived it from the proved statements and checked the arithmetic.
  It is not formalized.
- **Heuristic**: a back-of-envelope computation or a reading of the code. It could be wrong.
- **Barrier**: I see no route with the present method.

## 1. Proved in Lean so far

Every row holds for all sufficiently large n (or q). The thresholds are not explicit.

| Statement | Lean theorem | Branch |
|---|---|---|
| Theorem A: for every base g ≥ 2 and ν > 1, `\|π − p/gⁿ\| > g^(−νn)` for all sufficiently large n and all integers p | `SameBase.main` | `same-base` |
| Runs of 0 or g−1 starting after position n are o(n) | `SameBase.main` | `same-base` |
| Denominators c·gⁿ, fixed c ≥ 1, all sufficiently large n | `periodic_blocks_main` | `feat/periodic-digit-blocks` |
| No long k-periodic stretch or repeated block after position n, k ≤ K, all sufficiently large n | `periodic_blocks_main` | `feat/periodic-digit-blocks` |
| Denominators with prime factors in a fixed finite set S, all sufficiently large q | `s_units_main` | `feat/s-units-extension` |
| Denominators gᵃ·hᵇ, independent exponents, all sufficiently large gᵃ·hᵇ | `s_units_main` | `feat/s-units-extension` |
| Mixed-radix expansions with bases 2 ≤ bᵢ ≤ B: runs of 0 or of the top digit starting after position n are o(n), uniformly in the sequence of bases | `mixed_radix_main` | `feat/mixed-radix-and-partly-smooth` |
| Partly smooth denominators c·gⁿ with 1 ≤ c ≤ q^δ, 0 ≤ δ ≤ 1: for every ν > 1 + δ, `\|π − p/q\| > q^(−ν)` for all sufficiently large q (item 3.1) | `partly_smooth_main` | `feat/partly-smooth-lean` |

Which real numbers the corollaries cover:

- **Denominator corollaries** (c·gⁿ, S-units, gᵃ·hᵇ): proved for any real x that satisfies
  Theorem A's conclusion.
- **Digit corollaries** (runs, periodic stretches, blocks): proved for such x with x ≥ 0.
  Lean's digits use `Nat.floor`, which sends every negative number to 0. For x < 0 all the
  Lean digits are 0 and the digit conclusions fail. Example: x = −π satisfies Theorem A's
  conclusion.

A future Theorem A for another nonnegative constant would inherit all of them with no new
work. For a negative constant, apply the digit corollaries to |x|.

## 2. Follows from the proved statements alone

No new mathematics and no determinant work. Each is a short Lean file in the style of
`Digits.lean`. All are **hand-checked**. The 5 December audit read the routes and agreed,
subject to the scope corrections now made in items 2.1 and 2.3.

| # | Statement | Source | Size |
|---|---|---|---|
| 2.1 | **Rational affine images.** For rational α ≠ 0 and β, `απ + β` satisfies Theorem A's conclusion and every denominator corollary. So `v_g(π/4) = 0`, `v_g(π − 3) = 0`, and so on. The digit corollaries apply when `απ + β ≥ 0`. When it is negative, state them for `\|απ + β\| = (−α)π + (−β)`, which is again a rational affine image | c·gⁿ bound: `απ + β − p/gⁿ` is a multiple of `π − P/(c·gⁿ)`. A slightly smaller exponent absorbs the constant | Small |
| 2.2 | **Digits of hᵇ·π, uniformly in b.** A run of 0 or g−1 in the base-g digits of hᵇ·π after position a has length at most ε·(a + b·log_g h), once a + b is large | gᵃ·hᵇ bound | Small |
| 2.3 | **Done: formalized as `mixed_radix_main`.** **Mixed-radix expansions.** Take integer bases b₁, b₂, … with 2 ≤ bᵢ ≤ B for a fixed B. Put qₙ = b₁⋯bₙ and let the n-th digit of x ≥ 0 be ⌊x·qₙ⌋ mod bₙ. For x = π, a run of the digit 0, or of the top digit bᵢ − 1, starting after position n has length o(n) | S-unit bound: every prime factor of qₙ is at most B, and 2ⁿ ≤ qₙ ≤ Bⁿ. A run of length L gains a factor of at least 2^L | Medium |
| 2.4 | **Agreement with a fixed rational.** For each fixed rational number ρ and each ε > 0, and for all sufficiently large n, the digits of π in positions n+1 … n+⌈εn⌉ do not copy any stretch of the digits of ρ | Block bound, after deleting the fixed preperiod of ρ | Small |
| 2.5 | **Comparator challenges** for the four follow-ups (`periodic_blocks_main`, `s_units_main`, `mixed_radix_main`, `partly_smooth_main`), a from-scratch rebuild, and an independent Comparator replay. (The second-model audit of 6 December 2026 replayed the five patches to the final commit's tree and type-checked the fourth follow-up against the existing build cache; that is a different check and is done) | Verification work, not mathematics | Medium |

Item 2.3 is now formalized (section 1). Of the rest, item 2.5 matters most: none of the
four follow-ups has a Comparator run.

## 3. Candidates that need new work inside the determinant argument

Item 3.1 is now formalized (section 1). None of the others is proved. The 5 December audit
read them. Its corrections are folded in
below and marked as the audit's where I have not redone them.

### 3.1 Partly smooth denominators: threshold 1 + δ (**formalized**, see section 1)

**Update.** A full paper-and-pencil check is in `docs/partly-smooth-proof-check.md`. Its
verdict: the argument closes. The share bound U ≥ 1 − δ is exact for every denominator in
the family, so no compactness step is needed. Status, in four separate parts: a paper proof
exists (the memo); two model reviews read it and reported no error in the argument; it is
now formalized in Lean as `partly_smooth_main` (a local build with no Comparator run; a
second model type-checked the three files and read them on 6 December 2026); no
mathematician has reviewed it. Unlike the rows above it in
section 1, it is not deduced from Theorem A's statement: it uses the determinant argument
again. The bullets below are the earlier sketch.

**Statement (now `partly_smooth_main`).** Fix g ≥ 2 and δ in [0, 1]. For denominators
`q = c·gⁿ` with `1 ≤ c ≤ q^δ`, and every ν > 1 + δ, `|π − p/q| > q^(−ν)` for all large q.

- At δ = 0 this is Theorem A. At δ = 1 it is the lower bound for every exponent ν > 2
  and all denominators, that is, the half μ(π) ≤ 2 of OpenAI's result
  (`allDenominators_of_partlySmooth`). It is not the equality μ(π) = 2, whose other half
  is Dirichlet's theorem.
- **Formalized:** the statement and the two end cases. **Not formalized:** the sharpness
  in the next two bullets, and the consequence for repeated blocks at the end of this
  item.
- **Sharpness for 0 ≤ δ < 1, for each n separately.** Put X = gⁿ and Y = X^(δ/(1−δ)). The
  condition `c ≤ (cX)^δ` is the same as `c ≤ Y`. Dirichlet's theorem with M = ⌊Y⌋ gives
  some 1 ≤ c ≤ M with `‖cXπ‖ ≤ 1/(M+1) < 1/Y ≤ (cX)^(−δ)`. That is
  `|π − p/q| < q^(−(1+δ))` with q = c·gⁿ.
- **Sharpness at δ = 1, for the family only.** For a fixed n, Dirichlet gives
  `‖cXπ‖ < 1/c`, not the needed `1/(cX)`. The audit gives a number other than π for which
  the per-n claim fails. Across the family the exponent 2 is still sharp: take n = 0 and
  apply Dirichlet to π, which gives infinitely many q with `|π − p/q| < q^(−2)`.
- **Why the method might reach it.** Section 6.2 of the paper has the weighted estimate,
  with a factor U for the share of log q carried by the fixed primes. The primes of g
  carry at least a share 1 − δ, because gⁿ ≥ q^(1−δ). They can carry more: for g = 2 and
  c = 2ⁿ they carry all of it. So U ≥ 1 − δ. (The first version of this note said
  U = 1 − δ, which was wrong.) Keeping the term `(1 − U)·b̄`, which the present proof
  throws away, the comparison needs `ν > (1 − U·B − (1 − U)·θ) / (A − θ)`. The right side
  decreases as U grows, so the worst case is U = 1 − δ, with numerator
  `1 − B + δ(B − θ)`. Letting θ → B², A → B, B → 1 gives 1 + δ.
- **What the audit added.** It re-derived the limit along the explicit Lemma E path and
  got 1 + δ. It notes that the compactness step gives only U ≥ 1 − δ − o(1), and that the
  profile, label and rounding losses must fit inside a margin reserved in advance. I have
  not redone that computation.
- **What was missing, and what still is.** A comparison lemma that keeps `(1 − U)·b̄`, a
  parameter lemma, and the comparison with all error terms are now written out in the
  memo, and the statement is formalized. What is still missing is a Comparator run, a
  from-scratch rebuild, and review by a mathematician.
- **Consequence (hand-checked, not formalized).** A block w of length k proportional to n,
  repeated 2 + η times, is excluded, given the sharper form of the periodic-stretch lemma.
  For two copies `ww`, when the fraction does not cancel, the asymptotic exponent
  1 + k/(n+k) equals the threshold 1 + δ of their own family, so they stay open. The match is in the exponent only: for finite k the multiplier
  is g^k − 1, while the repetition gives the factor g^k. When the fraction cancels, the
  reduced denominator is smaller and μ(π) = 2 may already exclude the block (see
  item 4.5).

This is the item with the most mathematical content. It joins Theorem A and the lower
bound for exponents ν > 2 into one family.

### 3.2 A gap principle (**heuristic**)

The first version of this item was empty as stated. It asked for some m, D and N₁ with no
m separated bad exponents above N₁. Theorem A already gives that for every m and D: take
N₁ = N(g, ν), above which there are no bad exponents at all. The item has content only if
the constants do not come from Theorem A's threshold.

**What the proof uses.** The selector (`exists_normalized_successive_approximations_of_pred`)
produces bad approximations pᵢ/qᵢ with weights xᵢ = ⌈log qᵢ⌉ such that

- every weight exceeds a constant X, and
- each weight exceeds D times the product of the earlier ones (`SeparatedWeightGrowth`).

It gets them from the hypothesis that bad approximations exist at arbitrarily large
denominators.

**Candidate statement.** For each g and ν > 1 there are an integer m ≥ 1 and real
constants X ≥ 1 and D ≥ 1, obtained from the parameter inequalities alone and not from
N(g, ν), such that no m bad exponents
n₁ < … < nₘ have weights xᵢ = ⌈nᵢ·log g⌉ with x₁ > max(X, D) and
xᵢ > max(X, D·x₁⋯xᵢ₋₁) for i ≥ 2.

**Clusters, defined.** Build a chain greedily.

1. Let e₁ be the first bad exponent with weight above max(X, D).
2. Given e₁, …, eⱼ, let eⱼ₊₁ be the first bad exponent with weight above
   D·x(e₁)⋯x(eⱼ), if there is one. Since D ≥ 1 and every weight is at least 1, this
   bound is at least x(eⱼ), so eⱼ₊₁ > eⱼ and no exponent is chosen twice.

The candidate says the chain has at most m − 1 members. Cluster j is the set of bad
exponents with weight in the closed interval [x(eⱼ), D·x(e₁)⋯x(eⱼ)]. Every bad exponent
with weight above max(X, D) lies in one of these at most m − 1 intervals.

**What it would not say.**

- It does not bound the number of bad exponents inside one interval. Many weights can sit
  in a range [R, 2R) with no separated pair.
- It does not bound e₁, so it does not locate the intervals.

**What is needed.** A version of the selector and of
`exists_admissible_parameters_of_base_of_pred` whose hypothesis is a finite tuple: m
approximations with the predicate `Good`, the bound `|π − pᵢ/qᵢ| ≤ qᵢ^(−ν)`, weights above
X, and separation with factor D. I have not checked that the construction uses only the
first m terms of the sequence, nor every field of the admissible data.

**Effectiveness is a separate question.** Even explicit m, X and D would bound only the
length of the chain. They would give no N(g, ν). Whether m, X and D can be made explicit
is itself unchecked. In Lean they come from existence statements about limits.

### 3.3 Other constants (**heuristic**)

I have not read these preprints in full. The statements below are what the paper cites and
what the 5 December audit reports.

| Constant | State |
|---|---|
| log(a/b), a/b a positive rational other than 1 | The preprint of Liu, Jiang and Zhang (arXiv:2610.10192v3) states μ(log(a/b)) = 2, using a moving-centre determinant. Its Lemma 7 gives a clearing factor that depends on the row label j as well as on the column index. Pure rows with equal labels therefore have matching factors column by column, as Lemma C needs. The paper notes this and the audit confirmed it. The restricted-denominator comparison itself has not been done in this repository |
| Lemniscate and CM periods | Chudnovsky's preprints (arXiv:2610.26539, arXiv:2610.31112) use determinant frameworks. I have not read how the approximations enter |
| e | μ(e) = 2 is known, from the continued fraction of e. What is missing is a determinant proof of the kind this argument builds on. The literature surveyed for the paper has none |
| ζ(3) | Whether μ(ζ(3)) = 2 is open. Only upper bounds are known (Rhin and Viola, 2001: 5.513891; the audit points to a 2026 preprint, arXiv:2609.26980, which I have not read). There is no μ = 2 proof of any kind to build on |

Only Theorem A needs redoing for a new constant. The corollaries come free, with the
sign condition from section 1 for the digit corollaries.

## 4. Barriers

| # | Target | Why it is out of reach |
|---|---|---|
| 4.1 | An effective N(g, ν) | The Lean proof assumes bad approximations at arbitrarily large denominators and derives a contradiction. It gives no bound on the last exception. Item 3.2 would not give one either. I have not examined whether a different argument could |
| 4.2 | The scale ν = 1 for denominators gⁿ: liminf ‖gⁿπ‖, runs of length log n or √n | The bound `\|π − p/q\| > q^(−1)` itself is false for every q, by rounding to the nearest fraction. The open questions are the finer ones named here. The parameter constraints force ν > 1/B > 1, so the method does not reach them |
| 4.3 | Two-sided S-units below ν = 1 (numerator restricted too) | The row expansion gains from denominators only |
| 4.4 | Unbounded prime sets at every exponent ν > 1 | False for unrestricted q. Dirichlet gives infinitely many q with `\|π − p/q\| < q^(−2)`, so the bound fails for every ν < 2. Item 3.1 is one way to ask which restrictions keep a threshold below 2 |
| 4.5 | One long square `ww`, period proportional to n | When the fraction does not cancel, its asymptotic exponent equals the Dirichlet threshold of its own family, even granting 3.1. When it cancels, the reduced denominator is smaller and μ(π) = 2 can already exclude the block for large n. The paper's example is w = 0ⁿ(g−1)ⁿ |
| 4.6 | Non-periodic patterns, digit frequencies, normality | Agreement with a non-periodic word gives, in general, no approximation with a bounded multiplier c that beats the trivial one. A long window of bounded period inside such a word is still covered, as in the paper's 0^(L−1)1 example |

## 5. One point of context

Furstenberg's theorem says: if g and h are multiplicatively independent, the numbers
gᵃ·hᵇ·α are dense modulo 1 for every irrational α. So ‖gᵃhᵇπ‖ comes arbitrarily close
to 0. The gᵃ·hᵇ corollary says it cannot do so faster than any fixed negative power of
gᵃhᵇ. The two statements are compatible.

Reference: H. Furstenberg, "Disjointness in ergodic theory, minimal sets, and a problem in
Diophantine approximation", Mathematical Systems Theory 1 (1967), 1–49, Theorem IV.1. The
audit confirmed that this theorem applies here.

## 6. Suggested order

1. Item 2.5, so the four follow-ups have the same standing as `main`. It matters most for
   item 3.1, which enters the determinant argument.
2. Item 3.2, which uses the same parameter layer as item 3.1.
3. The consequence of item 3.1 for repeated blocks, which needs the sharper form of the
   periodic-stretch lemma.

Done since the first version: item 2.3 (formalized), and item 3.1 (paper check, second-model
audit of the paper check, formalized, second-model audit of the Lean files).
