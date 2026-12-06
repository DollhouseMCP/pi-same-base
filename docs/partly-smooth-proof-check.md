# Partly smooth denominators: proof check for the threshold 1 + δ

Written 5 December 2026. This is item 3.1 of `docs/next-provable-extensions.md`.

## Verdict

**The argument closes on paper.** Every inequality below was checked by hand against the
Lean sources of Theorem A. No step needed a new idea, and no obstacle appeared.

What that verdict does and does not cover:

- **It is a paper proof.** No mathematician has reviewed it. Two model reviews have read it
  (below).
- **The statement is now formalized.** After this memo was written, Lean accepted a proof
  of `OAI.PiExponent.SameBase.partly_smooth_main` that follows sections 3 to 5 (see
  `RESULT.md`, fourth follow-up). The plan in section 9 is kept as written; the files that
  exist are `PartlySmoothArithmetic.lean`, `PartlySmoothParameters.lean` and
  `PartlySmoothMain.lean`. Section 10 is still not formalized.
- **It adds three pieces of elementary arithmetic** to the proof of Theorem A: a weaker
  shift-cost bound, a parameter lemma, and a comparison of two linear bounds. Sections 3
  to 5 give them in full.
- **Everything else is reused.** Some of it is a standalone Lean theorem that applies as
  it stands. Some of it is a step inside a Lean proof whose statement assumes qᵢ = g^(nᵢ),
  and would have to be copied into a new proof. Section 2 says which is which. The result
  rests on OpenAI's unrefereed proof exactly as Theorem A does.
- **A second reader found no flaw in sections 1, 3, 4 and 5.** An independent read-only
  review by another model instance re-derived them against the Lean sources. Its
  corrections to sections 2, 6, 7, 8 and 10 are applied. It ran no Lean.
- **A second-model audit judged the argument valid.** On 5 December 2026 a different model
  audited this memo against the Lean sources and re-ran the arithmetic script. It reported
  no error in the argument and one wording correction to section 4, which is applied. It
  ran no Lean.
- **One correction to the earlier plan.** The compactness step (U ≥ 1 − δ − o(1)) is not
  needed. The hypothesis gives the share bound exactly, with no limit. Section 6 explains.

## 1. Statement

Fix an integer g ≥ 2 and real numbers 0 ≤ δ ≤ 1 and ν > 1 + δ.

**Claim.** There is Q such that for all integers c ≥ 1 and n ≥ 0 with q = c·gⁿ ≥ Q and
c ≤ q^δ, and every integer p:

```
|π − p/q| > q^(−ν)
```

- δ = 0 forces c = 1. This is Theorem A.
- δ = 1 allows every q (take n = 0). This is the lower bound for every exponent ν > 2,
  that is, the half μ(π) ≤ 2 of OpenAI's result. The equality μ(π) = 2 also needs
  μ(π) ≥ 2, which is Dirichlet's theorem and is not part of this claim.
- The multiplier c is not fixed. It may grow with q, up to q^δ. That is what is new
  compared with Corollary 1.4, where c is fixed.

Write U = 1 − δ. The hypothesis c ≤ q^δ says the same as

```
n·log g ≥ U·log q                                    (share)
```

because n·log g = log q − log c and log c ≤ δ·log q.

## 2. What is reused

Notation as in the paper, section 2.1. For admissible data d and degree H, write M for the
number of rows, b̄ for the mean row weight, and

```
X = log|Δ_H(sel)| / (M·H)
```

for a nonzero full-row minor.

| Ingredient | Lean name | What it needs | Reuse |
|---|---|---|---|
| Row-expansion divisibility | `cleared_det_log_bound_with_power` | Any base g ≥ 1, any Gaussian-integer coefficients | Applies as it stands |
| Cleared entry expansion | `cleared_entry_expansion` | Any denominators qᵢ ≥ 1 | Applies as it stands |
| Pigeonhole bound | `sum_weight_ge_of_injective_labels` | Nothing about qᵢ | Applies as it stands |
| Label injectivity, weight containment, assembly of the clearing bound | steps inside `selectedMinor_sameBase_clearing_bound` and `selectedMinor_sameBase_arithmetic_lower_bound` | The steps do not use qᵢ = g^(nᵢ), but the two theorems assume it | Must be copied into new proofs |
| Clearing estimates (lcm, column cost, row cost) | `log_denominator_le`, `selected_column_log_cost_le`, `row_log_cost_lower`, `normalized_arithmetic_bound` | qᵢ ≥ 2 | Apply as they stand |
| Label ratio limit | `tendsto_lowLabel_ratio` | Nothing about the form of qᵢ | Applies as it stands |
| Selection of the approximations | `exists_admissible_parameters_of_base_of_pred` | Any predicate on denominators, any base parameters | Applies as it stands |
| Analytic upper bound | `LiteralAnalytic.analyticAggregate` | ν > 1 | Applies as it stands |
| Global interpolation | `AdmissibleMatrixInterpolation.globalInterpolation` | ν > 1 | Applies as it stands |

The analytic upper bound, for all large H:

```
X ≤ E_an + ε_H + max( −L_col ,  −ν·(A(1−η) − b̄) )                    (upper)
```

with ε_H → 0, L_col → cL, and 0 ≤ b̄ ≤ θ. The mean b̄ here is the same quantity as in the
lower bound below (`actualMean` is `meanRowWeight`, which is `rowWeightedSum / (M·H)`).

I read each of these statements in the Lean files. Two places in the existing proofs use
qᵢ = g^(nᵢ): the last step of `cleared_selectedMinor_expansion` and the first step of
`shift_log_cost_lower`. Section 3 replaces exactly those two steps.

## 3. Step 1: the lower bound with a share U

**Setting.** Admissible data d whose denominators are qᵢ = cᵢ·g^(nᵢ) with integers
cᵢ ≥ 1, and a number 0 ≤ U ≤ 1 with nᵢ·log g ≥ U·log qᵢ for every i.

**Lower bound.** For H > 0, a cutoff A′ ≥ 0, and every nonzero full-row minor:

```
X ≥ −1 + U·A′·(1 − C_A′(H)/M) + (1 − U)·b̄ − E_ar − U/w_*            (lower)
```

Here C_A′(H) is the low-label count and w_* the smallest weight, as in Proposition 3.5.

- U = 1 gives Proposition 3.5 (Theorem A's bound).
- U = 0 gives OpenAI's bound −(1 − b̄) − E_ar.

**Proof.** Five steps. Steps (b) and (e) are copied from Proposition 3.5.

(a) *Expansion.* By the cleared entry expansion, each cleared entry is a sum over shifts
(σ′, k) of

```
(∏ qᵢ^kᵢ) · expansionScalar · pureEntry .
```

Write ∏ qᵢ^kᵢ = g^(Σ nᵢkᵢ) · ∏ cᵢ^kᵢ. The factor ∏ cᵢ^kᵢ is a positive integer. Put it
with the expansion scalar. The coefficient is still a Gaussian integer, so the divisibility
lemma applies with base g and exponent Σ nᵢkᵢ.

(b) *Labels.* For any row choice with nonzero pure determinant, the labels (j, σ′, β + k)
are distinct and their weights are at most H. By the pigeonhole bound,

```
Σ_ρ w·(β_ρ + k_ρ) ≥ A′·H·(M − C_A′(H)) .
```

(c) *Shift cost with a share.* For one row, with w·(β + k) ≤ H:

```
(Σ nᵢkᵢ)·log g ≥ U·Σ kᵢ·log qᵢ            by (share), since kᵢ ≥ 0
               ≥ U·Σ kᵢ·(wᵢ − 1)          since log qᵢ ≥ wᵢ − 1 and U ≥ 0
               = U·( w·(β+k) − w·β − Σ kᵢ )
               ≥ U·( w·(β+k) − w·β − H/w_* )      since Σ kᵢ ≤ H/w_* .
```

(d) *Sum over rows.* Adding (c) over all rows and using (b), with U ≥ 0:

```
(total exponent)·log g ≥ U·( A′·H·(M − C_A′(H)) − M·H·b̄ − M·H/w_* ) .
```

This holds for every row choice with nonzero pure determinant. So the divisibility lemma
gives log|det N| at least the right side, where N is the cleared minor.

(e) *Clearing.* As in Proposition 3.5,

```
log|Δ| ≥ log|det N| − M·log D_H − (column cost) + (row cost),
M·log D_H ≤ M·H·(Λ·F₀·m/v₀ + Λ·Σ 1/wᵢ),
column cost ≤ M·H,
row cost ≥ M·H·b̄ − M·H·θ/w_* .
```

Dividing by M·H gives (lower). The term +b̄ from the row cost and the term −U·b̄ from (d)
combine to (1 − U)·b̄. ∎

**The one point to watch.** In Theorem A the two b̄ terms cancel, and the lower bound is a
constant. Here (1 − U)·b̄ survives. It must not be dropped, and it cannot be replaced by
(1 − U)·θ, which would be the wrong direction. The comparison in section 5 keeps it.

## 4. Step 2: the parameter lemma

**Lemma.** Let 0 ≤ δ ≤ 1, U = 1 − δ and ν > 1 + δ. There are base parameters
(θ, A, B, C, η, τ) in `Parameters ν` and a real γ with 0 < γ ≤ 1/2 and

```
τ = U·B + (1 − U)·θ − γ/2 .
```

**Proof.** Choose a rational t with

```
0 < t < min( 1/4 ,  (ν − 1 − δ) / (2·(2ν + 1 − δ)) )
```

and take Lemma E's values: θ = 1 − t, C = 1 + t/2, B = 1 − t/2 − t², A = 1 − t/2 − 2t².
The geometric constraints hold as in Lemma E, since they do not involve ν or τ.

Direct expansion:

```
A − θ                     = t/2 − 2t²
1 − U·B − (1 − U)·θ       = (1 + δ)·t/2 + (1 − δ)·t²
ν(A − θ) − (1 − U·B − (1 − U)·θ) = t·( (ν − 1 − δ)/2 − (2ν + 1 − δ)·t )  > 0 .
```

Call the last quantity g₀. Put η = min(1/2, g₀/(2νA)). Then 0 < η < 1 and

```
g_U := ν(A(1 − η) − θ) − (1 − U·B − (1 − U)·θ) ≥ g₀/2 > 0 .
```

Put γ = min(g_U, 1/2) and τ = U·B + (1 − U)·θ − γ/2. Then

```
ν(A(1 − η) − θ) − (1 − τ) = g_U − γ/2 ≥ γ/2 > 0 ,
```

and so also 1 − τ < ν(A − θ). These are the only two conditions `Parameters ν` puts on τ. ∎

At δ = 0 this follows the same parameter path as Lemma E and gives the same comparison form
and the same threshold ν > 1, with τ = B − γ/2. The value of γ can differ: here γ is capped
at 1/2, while the Lean proof of Lemma E caps it at B.

## 5. Step 3: the contradiction

Suppose the claim fails: for every Q there is a bad pair (p, q) with q ≥ Q in the family.

**Choices, in order.**

1. Parameters P and γ from section 4.
2. Q₀ > exp(8/γ).
3. Predicate Good(q): q = c·gⁿ for some c ≥ 1 and n with c ≤ q^δ, and q ≥ Q₀.
4. Admissible data d from `exists_admissible_parameters_of_base_of_pred` with base P,
   predicate Good, and label bound γ/8. So

   ```
   ρ_m := 2(m+1)·K·B^m < γ/8     and     1/w_* ≤ γ/8 .
   ```

5. For each i, a decomposition qᵢ = cᵢ·g^(nᵢ) from Good. It satisfies (share) with U.

**Facts available.**

- (lower) with A′ = B. The label ratio η′_H = C_B(H)/M tends to ρ_m, so η′_H < γ/8 for
  large H.
- (upper).
- From the admissible data: E_ar + E_an < ν(A(1 − η) − θ) − (1 − τ). Call the difference
  κ. It is a fixed positive number. Also E_ar + E_an < 1/2 and cL > 2.

**Approximation branch.** Subtract the second option of (upper) from (lower) and regroup:

```
lower − upper = [ ν(A(1−η) − θ) − (1 − τ) − E_ar − E_an ]          = κ
              + [ U·B·(1 − η′_H) + (1 − U)·θ − τ − U/w_* ]
              + (ν − 1 + U)·(θ − b̄)
              − ε_H .
```

- The second bracket equals γ/2 − U·B·η′_H − U/w_*. Since U ≤ 1 and B < 1, it is more
  than γ/2 − γ/8 − γ/8 = γ/4.
- The third term is nonnegative, because ν > 1, U ≥ 0 and b̄ ≤ θ.
- ε_H → 0.

So lower − upper > κ + γ/4 − ε_H > 0 for large H. The bounds cannot both hold.

**Collision branch.** For large H the label ratio η′_H is below γ/8 < 1, so U·B·(1 − η′_H)
is nonnegative. So is (1 − U)·b̄. Drop both from (lower):

```
lower − upper ≥ L_col − 1 − E_ar − E_an − U/w_* − ε_H
              > L_col − 1 − 1/2 − 1/16 − ε_H .
```

Since L_col → cL > 2, this is positive for large H.

**Conclusion.** Global interpolation gives arbitrarily large H with a nonzero full-row
minor. For such H both branches are contradictory. So the claim holds. ∎

## 6. Every error term

| # | Source | Size | Where it goes |
|---|---|---|---|
| 1 | Clearing the truncated logarithms (lcm) | Λ·F₀·m/v₀ + Λ·Σ 1/wᵢ | Part of E_ar |
| 2 | Row cost: log qᵢ against wᵢ on the rows | θ/w_* | Part of E_ar |
| 3 | Column cost | at most 1 | The leading −1 |
| 4 | Shift rounding: log qᵢ ≥ wᵢ − 1 on the shifts | U/w_* ≤ γ/8 | Second bracket |
| 5 | Label loss: labels of weight below B·H | U·B·η′_H < γ/8 for large H | Second bracket |
| 6 | Share of the base-g part | none: (share) is exact | — |
| 7 | Analytic errors | E_an + ε_H | κ absorbs ε_H |
| 8 | Collision | needs cL > 2 | Collision branch |

The margin γ/2 built into τ pays for items 4 and 5 and leaves γ/4. The strict inequality
E_ar + E_an < gap pays for item 7.

**Why no compactness step.** In the S-unit argument of the paper (section 6.2) several
primes share log q, and the split varies with q. A limit point of the split is needed,
which costs a small loss. Here there is one base g and one number, the share of g. The
hypothesis c ≤ q^δ bounds it below by 1 − δ for every q in the family. No limit is taken
and there is no loss. The decomposition q = c·gⁿ need not be unique. Any one that
satisfies c ≤ q^δ will do.

Compactness would return if the smooth part were an S-unit with two or more primes
(q = c·u with u ≥ q^(1−δ) supported on a set S of r primes). Then U ≥ (1 − δ)(1 − r·ε_S)
by the paper's argument, and ε_S can be taken small first. I expect the same threshold 1 + δ. I have not
checked that case in the same detail.

## 7. Why 1 + δ, and why not lower

**The method.** The comparison needs

```
ν > (1 − U·B − (1 − U)·θ) / (A − θ) .
```

The parameter constraints force B² < θ < A < B < 1. Under them the right side exceeds

```
1/B + δ  >  1 + δ ,
```

and tends to 1 + δ along the path of section 4. So 1 + δ is exactly what the method gives.

**Dirichlet.** For 0 ≤ δ < 1 and each n, some c ≤ q^δ has |π − p/(c·gⁿ)| < q^(−(1+δ)).
So the exponent 1 + δ itself fails for the family, and so does every smaller one.

- Put Y = g^(nδ/(1−δ)). For q = c·gⁿ, the condition c ≤ q^δ is the same as c ≤ Y, and
  then q^δ ≤ Y.
- Use Dirichlet's theorem in the form: for M = ⌊Y⌋ there is 1 ≤ c ≤ M with
  ‖c·gⁿ·π‖ ≤ 1/(M + 1). Then the error is below 1/(q·Y) ≤ q^(−(1+δ)).
- The weaker form with error below 1/M would lose a constant factor when Y is not an
  integer. The method's limit and the true
barrier coincide. I take this agreement as the strongest sign that the bookkeeping is
right: an error in the accounting would most likely break it in one direction or the
other.

## 8. Adversarial checks

What I tried in order to break the argument:

| Check | Result |
|---|---|
| Does the divisibility lemma need qᵢ to be an exact power of g? | No. It takes any Gaussian-integer coefficient. The cofactor ∏ cᵢ^kᵢ is an integer |
| Do the cofactors cᵢ need to be equal, or fixed? | No. They enter only as integers |
| Is the share bound used with the right sign? | Yes. It is multiplied by kᵢ ≥ 0. Then log qᵢ ≥ wᵢ − 1 is multiplied by U·kᵢ ≥ 0 |
| Can (1 − U)·b̄ be mishandled? | It is kept. Its worst case b̄ = θ is on the upper-bound side, where the coefficient ν − 1 + U ≥ 0 makes θ the extreme |
| Is b̄ the same quantity in both bounds? | Yes, by the Lean definitions |
| Does `Parameters ν` constrain τ beyond the two gap conditions? | No. I read the structure and Lemma E's constructor call |
| Does the selection accept the new predicate? | Yes. It is stated for an arbitrary predicate |
| Is the collision branch harmed by the smaller τ? | No. It uses only U·B·(1 − η′) ≥ 0 and (1 − U)·b̄ ≥ 0 |
| Does the method undercut Dirichlet anywhere? | No. Needed exponent > 1/B + δ for all admissible parameters |
| Endpoints δ = 0 and δ = 1 | Recover Lemma E and OpenAI's comparison |
| Exact-arithmetic sampling of sections 4, 5 and 7 | `checks/partly_smooth_arithmetic.py`: no failures |

**What could still be wrong.**

- A misreading of a Lean statement in section 2. I read them. I did not run them against
  new code.
- A slip in section 3 (a): that the regrouped coefficient really matches the Lean
  definition of the expansion. The algebra is one line, but it is not machine-checked.
- Anything wrong upstream, in OpenAI's proof or in Theorem A, carries over.

## 9. Lean plan

All new files. No existing file would change.

| File | Content | Rough size |
|---|---|---|
| `SameBase/PartlySmoothArithmetic.lean` | Shift cost with a share U. Expansion with cofactors. Clearing bound and finite lower bound keeping (1 − U)·b̄. Adapted from `ArithmeticBound.lean` | 350 lines |
| `SameBase/PartlySmoothParameters.lean` | Section 4. Adapted from `SameBaseParameters.lean` | 110 lines |
| `SameBase/PartlySmoothMain.lean` | The comparison of section 5. Eventual lower bound. The theorem for π, written out in Mathlib terms | 280 lines |
| `SameBase/PartlySmoothBlocks.lean` | Only if section 10 is wanted: the periodic-stretch lemma with the factor g^k − 1 kept, and the block statement | 200 lines |
| `ComparatorChallenges/PiPartlySmooth.lean` | Optional challenge statement | 30 lines |

Proposed statement:

```lean
theorem partly_smooth_main :
  ∀ g : ℕ, 2 ≤ g → ∀ δ ν : ℝ, 0 ≤ δ → δ ≤ 1 → 1 + δ < ν → ∃ Q : ℕ, ∀ c n : ℕ, 1 ≤ c →
    Q ≤ c * g ^ n → (c : ℝ) ≤ ((c : ℝ) * (g : ℝ) ^ n) ^ δ → ∀ p : ℤ,
      ((c : ℝ) * (g : ℝ) ^ n) ^ (-ν) < |Real.pi - (p : ℝ) / ((c : ℝ) * (g : ℝ) ^ n)|
```

The main cost is the first file. `cleared_det_log_bound_with_power`, the label counting
and the limit lemmas can be reused as they are. This is the first follow-up that touches
the determinant argument, so it deserves a Comparator run and a second-model audit before
it is described as proved.

## 10. What it would give

Stated here as consequences of the claim. They are hand-checked, not formalized.

- **Growing multipliers.** Corollary 1.4 handles a fixed c. The claim handles every
  c ≤ q^δ at once, at the price of the exponent 1 + δ.
- **Long repeated blocks.** Fix Λ > 0 and ε > 0. For all large n and every period
  1 ≤ k ≤ Λ·n, the digits after position n are not k-periodic over a stretch of length
  2k + ε·n. So a block of length proportional to n cannot repeat 2 + ε times.
  - Notation: the stretch has length t + k, meaning d_(j+k) = d_j for n < j ≤ n + t.
  - Route: a fraction with denominator q = (g^k − 1)·gⁿ and error below 1/(q·g^t). Here
    c = g^k − 1 ≤ q^δ with δ = k/(n + k).
  - **This needs a sharper lemma than the formalized one.** `abs_sub_lt_of_periodic_digits`
    (the paper's Lemma 5.3) gives only g^(−(n+t)), because its last step discards the
    factor g^k − 1. The sharper bound is true, by the same proof with that factor kept, and
    the paper uses it in section 6.3. It is not yet a Lean lemma. With the formalized lemma
    alone the route gives 3k + ε·n in place of 2k + ε·n.
  - Uniformity in k comes from covering the range of δ by finitely many values.
- **Still open.** Exactly two copies `ww` with k proportional to n. Their exponent equals
  the threshold in the limit.
