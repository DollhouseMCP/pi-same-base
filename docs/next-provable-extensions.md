# What can be proved next, and what cannot

Written 5 December 2026, after the finite S-unit corollary was formalized.

This is a planning note, not a result. Section 1 lists what Lean has checked. Everything in
sections 2 to 4 is unproved. Each item carries a confidence label:

- **Hand-checked**: I derived it from the proved statements and checked the arithmetic.
  It is not formalized.
- **Heuristic**: a back-of-envelope computation or a reading of the code. It could be wrong.
- **Barrier**: I see no route with the present method.

## 1. Proved in Lean so far

| Statement | Lean theorem | Branch |
|---|---|---|
| Theorem A: `|π − p/gⁿ| > g^(−νn)` for every base g ≥ 2, ν > 1 | `SameBase.main` | `same-base` |
| Runs of 0 or g−1 are o(n) | `SameBase.main` | `same-base` |
| Denominators c·gⁿ, fixed c | `periodic_blocks_main` | `feat/periodic-digit-blocks` |
| No long k-periodic stretch or repeated block, k ≤ K | `periodic_blocks_main` | `feat/periodic-digit-blocks` |
| Denominators with prime factors in a fixed finite set S | `s_units_main` | `feat/s-units-extension` |
| Denominators gᵃ·hᵇ, independent exponents | `s_units_main` | `feat/s-units-extension` |

All the corollaries are proved for any real x that satisfies Theorem A's conclusion. A
future Theorem A for another constant would inherit every one of them with no new work.

## 2. Follows from the proved statements alone

No new mathematics and no determinant work. Each is a short Lean file in the style of
`Digits.lean`. All are **hand-checked**.

| # | Statement | Source | Size |
|---|---|---|---|
| 2.1 | **Rational affine images.** `απ + β` satisfies Theorem A for rational α ≠ 0 and β. So `v_g(π/4) = 0`, `v_g(π − 3) = 0`, and so on, with all digit corollaries | c·gⁿ bound: `απ + β − p/gⁿ` is a multiple of `π − P/(c·gⁿ)` | Small |
| 2.2 | **Digits of hᵇ·π, uniformly in b.** A run of 0 or g−1 in the base-g digits of hᵇ·π after position a has length at most ε·(a + b·log_g h), once a + b is large | gᵃ·hᵇ bound | Small |
| 2.3 | **Mixed-radix expansions.** In a Cantor-series expansion whose bases come from a fixed finite set, runs of 0 or of the top digit after position n are o(n) | S-unit bound: the denominators b₁⋯bₙ are S-units | Medium |
| 2.4 | **Agreement with a fixed rational.** For a fixed rational number ρ, the digits of π in positions n+1 … n+⌈εn⌉ do not copy any stretch of the digits of ρ | Block bound, plus a fixed preperiod | Small |
| 2.5 | **Comparator challenges** for `periodic_blocks_main` and `s_units_main`, a from-scratch rebuild, and an independent replay | Verification work, not mathematics | Medium |

Item 2.3 is the one I would do first. It is a new kind of statement, it is the natural use
of the S-unit bound, and it needs only floor recurrences.

## 3. Candidates that need new work inside the determinant argument

None of these is proved. None has been checked by anyone.

### 3.1 Partly smooth denominators: threshold 1 + δ (**heuristic**)

**Candidate statement.** Fix g and δ in [0, 1]. For denominators `q = c·gⁿ` with
`c ≤ q^δ`, and every ν > 1 + δ, `|π − p/q| > q^(−ν)` for all large q.

- At δ = 0 this is Theorem A. At δ = 1 it is OpenAI's μ(π) = 2.
- The exponent 1 + δ cannot be improved. Dirichlet's theorem gives, for each n, some
  `c ≤ q^δ` with `|π − p/(c·gⁿ)| < q^(−(1+δ))`.
- **Why the method might reach it.** Section 6.2 of the paper already has the weighted
  estimate, with a factor U for the share of log q carried by the fixed primes. Here
  U = 1 − δ. Keeping the term `(1 − U)·b̄`, which the present proof throws away, the
  comparison needs `ν > (1 − U·B − (1 − U)·θ) / (A − θ)`. Letting θ → B², A → B, B → 1
  gives 1 + δ.
- **What is missing.** A new comparison lemma that keeps `(1 − U)·b̄`, a new parameter
  lemma, and a careful check of my limit. I have not checked the margins.
- **Consequence if true.** A block w of length k proportional to n, repeated 2 + η times,
  would be excluded. Two copies `ww` sit exactly on the threshold and would stay open.

This is the item with the most mathematical content. It would join Theorem A and
μ(π) = 2 into one family.

### 3.2 A gap principle in place of an effective threshold (**heuristic**)

The contradiction in the proof needs only m bad approximations whose weights satisfy an
explicit growth condition (`SeparatedWeightGrowth`: each weight exceeds an explicit
constant times the product of the earlier ones) and explicit margin inequalities.

**Candidate statement.** For each g and ν > 1 there are m, D and N₁ such that no m bad
exponents n₁ < … < nₘ above N₁ are D-separated in that sense. So the bad exponents above
N₁ lie in at most m − 1 clusters.

- This bounds the number of separated exceptions. It does not locate them.
- It needs a version of `exists_admissible_parameters_of_base_of_pred` that takes an
  explicit tuple. I read the definitions but did not check every field of `FixedData`.
- Making m, D and N₁ explicit numbers is a further step. In Lean they come from limits.

### 3.3 Other constants (**heuristic**)

| Constant | State |
|---|---|
| log(a/b) | Liu, Jiang and Zhang prove μ = 2 with a moving-centre determinant. The paper notes the clearing factor looks compatible with Lemma C. Nobody has checked the comparison |
| Lemniscate and CM periods | Chudnovsky's preprints use a determinant framework. I have not read how the approximations enter |
| e, ζ(3) | No determinant proof of μ = 2 exists to build on |

Only Theorem A needs redoing for a new constant. The corollaries come free.

## 4. Barriers

| # | Target | Why it is out of reach |
|---|---|---|
| 4.1 | An effective N(g, ν) | The proof is by contradiction from infinitely many exceptions, as in Roth and Ridout. Item 3.2 is the most one can expect |
| 4.2 | The scale ν = 1: liminf ‖gⁿπ‖, runs of length log n or √n | The parameter constraints force ν > 1/B > 1 |
| 4.3 | Two-sided S-units below ν = 1 (numerator restricted too) | The row expansion gains from denominators only |
| 4.4 | Unbounded prime sets at exponent 1 | False in general by Dirichlet. Item 3.1 is the right replacement |
| 4.5 | One long square `ww`, period proportional to n | On the Dirichlet threshold of its own family, even granting 3.1 |
| 4.6 | Non-periodic patterns, digit frequencies, normality | Such patterns give no rational approximation to work with |

## 5. One point of context

For multiplicatively independent g and h, Furstenberg's ×2 ×3 theorem says the numbers
gᵃ·hᵇ·π are dense modulo 1, so ‖gᵃhᵇπ‖ comes arbitrarily close to 0. The gᵃ·hᵇ corollary
says it cannot do so faster than any fixed negative power of gᵃhᵇ. I quote Furstenberg
from memory. Check the citation before it goes in the paper.

## 6. Suggested order

1. Item 2.5, so the two follow-ups have the same standing as `main`.
2. Item 2.3, the mixed-radix corollary.
3. A paper-and-pencil check of item 3.1 before any Lean.
4. Item 3.2 if 3.1 holds up, since both need the same parameter layer opened.
