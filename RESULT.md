# Result: the same-base theorem for π is proved in Lean

Run on 2 December 2026 by the local Claude Code session. This Phase 9 report covers
Phases 5 to 8 and the state of the project. The brief that requested it, `HANDOFF.md`, is
an unarchived local working record outside this repository.

The Lean work for the main theorem is on the `same-base` branch of [`mickdarling/math`](https://github.com/mickdarling/math/tree/same-base) (4 commits over `openai/math@3344da599`). The four follow-ups added later are one commit each on top of it, on local branches named in their sections below, and are supplied here as patches.

## What is proved

Lean accepts a complete proof of the following statement, with no `sorry`, depending only
on the axioms `propext`, `Classical.choice` and `Quot.sound`.

```lean
theorem OAI.PiExponent.SameBase.main :
  (∀ g : ℕ, 2 ≤ g → ∀ ν : ℝ, 1 < ν → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → ∀ p : ℤ,
    ((g : ℝ) ^ n) ^ (-ν) < |Real.pi - (p : ℝ) / (g : ℝ) ^ n|) ∧
  (∀ g : ℕ, 2 ≤ g → ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
    (∃ k : ℕ, n < k ∧ k ≤ n + ⌈ε * n⌉₊ ∧ ⌊Real.pi * (g : ℝ) ^ k⌋₊ % g ≠ 0) ∧
    (∃ k : ℕ, n < k ∧ k ≤ n + ⌈ε * n⌉₊ ∧ ⌊Real.pi * (g : ℝ) ^ k⌋₊ % g ≠ g - 1))
```

In words:

1. **Theorem A.** For every base g ≥ 2 and every exponent ν > 1, every fraction p/gⁿ with
   n large enough is further from π than g^(−νn).
2. **Corollary B.** For every base g ≥ 2 and every ε > 0, for all large n, the base-g
   digits of π in positions n+1 to n+⌈εn⌉ are not all 0 and not all g−1.

The statement uses Mathlib definitions only. It is textually identical to the statement
in `ComparatorChallenges/PiSameBase.lean`.

Also proved: the exponent 1 cannot be reached for any real number
(`not_eventually_inv_pow_lt`), so the hypothesis ν > 1 is the best possible.

For comparison, OpenAI's theorem gives conclusion 1 only for ν > 2
(`pi_power_base_lower_bound_of_two_lt`).

## What this rests on

| Layer | Status |
|---|---|
| Lean 4.34.1 kernel and the three standard axioms | trusted |
| Mathlib at the revision OpenAI pinned | taken from Mathlib's prebuilt cache during the work; recompiled from source here in the final rebuild (8,530 modules) |
| OpenAI's 869-file proof that the irrationality exponent of π is 2 | compiled here; five files modified as listed below |
| 12 new files under `SameBase/` (1,711 lines: `SameBase.Main` + 9 transitive `SameBase` imports = 1,628 lines, plus 2 standalone modules = 83 lines) + `ComparatorChallenges/PiSameBase.lean` (30 lines) = 13 new `.lean` files (1,741 lines) + `PiSameBase.json` (14 lines) | compiled here |

The theorem is a statement in Lean about `Real.pi`. Its truth as mathematics depends on
Lean's kernel being sound and on the statement meaning what it appears to mean. It does
not depend on the unrefereed text of OpenAI's preprint, and it does not depend on the
hand derivations in the unarchived local brief `HANDOFF.md`.

## What has not been done

- **No independent replay.** Nobody else has built this branch. OpenAI's Comparator check
  has been run and accepts the result, but by the same author, in a Linux container on the
  same Mac. See "Comparator check" at the end.
- **No human review.** No mathematician has read the statement or the proof. A Lean
  statement can be correct and still say something subtly different from what was meant;
  the statement above is short enough to check by eye, and that check should be done by
  someone qualified.
- **Novelty is not confirmed.** A web search by a separate agent on 2 December 2026 found
  no prior statement of this result. That is not a specialist's confirmation.
- **The result is ineffective.** It gives no value for N.

## How the proof goes

OpenAI's proof assumes infinitely many very good approximations, builds a matrix from
several of them, and bounds one nonzero determinant from below (arithmetic) and from
above (analysis). The new work changes only the arithmetic side.

| Step | File under `SameBase/` | Content |
|---|---|---|
| Lemma C, abstract | `DetDivisibility.lean` | A determinant whose rows are sums of `g^e × (Gaussian integer) × (pure row)` is `g^E` times a Gaussian integer |
| Lemma C, expansion | `EntryExpansion.lean` | Each cleared matrix entry is such a sum, with pure rows labelled `(j, σ, β + k)` |
| Lemma C, counting | `LabelCounting.lean` | Distinct labels, few of low weight, have large total weight |
| Lemma C, finite form | `ArithmeticBound.lean` | The improved lower bound for one degree `H` |
| Counting limit | `CountingLimit.lean` | `lowLabelCount / rows → (m+1)·v0·A^m / (w0·θ^m)` |
| Parameters (Lemma E) | `SameBaseParameters.lean` | Base parameters for every ν > 1, with `tau = B − γ/2` |
| Selection | `RestrictedSelection.lean` | OpenAI's selection lemmas with a predicate on denominators; one more dimension condition |
| Theorem A | `Main.lean` | The comparison and the contradiction |
| Corollary B | `Digits.lean` | Digit runs, for any real x ≥ 0 |

OpenAI's interpolation theorem and analytic bound are used exactly as OpenAI proved them.

## What was changed in OpenAI's files

Five files, 76 lines added and 29 removed. `Main.lean`, `Statement.lean` and OpenAI's
challenge file are untouched, and `OAI.PiExponent.main` has the same statement and axioms.

| File under `Approximation/` | Change |
|---|---|
| `Parameters.lean` | New real field `tau`; the two gap conditions use `1 − tau`. OpenAI's case is `tau = theta`. |
| `AdmissibleParameters.lean` | Gap lemmas use `tau`. The existence proof is generalized to any base parameters, any positive exponent, a predicate on the chosen denominators, and one extra dimension margin. OpenAI's statement is a corollary. |
| `DeterminantContradiction.lean` | The two intermediate statements are quantified over ν > 1 instead of ν > 2. OpenAI's final contradiction takes `tau = theta` as a hypothesis. |
| `AdmissibleMatrixInterpolation.lean`, `AdmissibleMatrixGeometry.lean` | One hypothesis each: `2 < ν` became `1 < ν`. |

## What the brief got wrong or left out

The mathematics in the unarchived local brief `HANDOFF.md` held up. The differences are in route and in estimates.

1. **Cauchy–Binet was not needed.** The Lean proof expands the determinant row by row
   with OpenAI's own `det_dependent_row_sum`. This also removes the bijection argument.
2. **Build time** was about 32 minutes, not hours.
3. **Testing base 10** at small sizes is uninformative (recorded in `PHASE1.md`, an unarchived local working record outside this repository).
4. **The margins** are organized differently: the Lean proof takes `tau = B − γ/2` and
   requires `1/wstar ≤ γ/8` and the label ratio below `γ/8`, instead of the brief's
   ε₀/4 splits. The smallness of `1/wstar` is obtained by asking the chosen denominators
   to be large, through the same predicate that makes them powers of g.
5. **My own estimates** were too pessimistic twice: Phase 4 and Phases 5 to 8 each took
   one working session, not several.

## Checks run

| Check | Outcome |
|---|---|
| `lake build OAI.NumberTheory.PiExponent.SameBase.Main` | Succeeded |
| `#print axioms` on `SameBase.main`, `pi_power_base_lower_bound`, `pi_digit_run_bound` | `propext`, `Classical.choice`, `Quot.sound` |
| `#print axioms OAI.PiExponent.main` | Same three; statement unchanged |
| Search of the whole `PiExponent` tree for `sorry`, `admit`, `native_decide`, new axioms | None |
| Challenge statement against solution statement | Textually identical; also type-checks as an `example` |
| Special case: base 10, exponent 1.01 | Type-checks |
| From-scratch rebuild after `lake clean`, with Mathlib compiled from source | Succeeded: 9,811 jobs, no errors; all checks above repeated with the same outcome |
| Comparator on `PiSameBase.json`, Linux container, fresh clone plus patch | Accepted |
| Comparator on OpenAI's own `PiExponent.json`, same checkout (control) | Accepted |
| Comparator on an altered statement, `1 ≤ ν` (negative control) | Rejected: statements do not match |

Check files: `checks/FinalChecks.lean`, `checks/Phase3Checks.lean`. Archived verification logs in this repository: `evidence/final-checks.log`, `evidence/phase3-checks.log`, `evidence/comparator-sandbox-test.log`, `evidence/comparator-prepare.log`, `evidence/comparator-run.log` (historical Comparator run transcript; the macOS zero-cache rebuild transcript and Docker image-build log are local author-reported records not archived here).

## Commits on `same-base`

- `81a6bb1cf` Add same-base target statements for the pi exponent (candidate, unproved)
- `8a52961ea` Generalize the pi-exponent parameter layer to exponents above 1
- `3e69b9352` Prove the same-base arithmetic lower bound (Lemma C, finite form)
- `62252c6d5` Prove the same-base lower bound for pi (Theorem A) and the digit corollary

## For a reviewer

- `same-base.patch` holds the four commits (115,209 bytes, SHA-256
  `b6ce2bdee1c66933d082f8da73e0b9216a5b754eac0c3caf45871ef1696608bc`). Applied with
  `git apply` to OpenAI's commit `3344da599`, it reproduces the branch exactly (same tree
  hash, checked). The file carries the committer's git name and noreply email.
- AI-assisted verification and review notes (not human peer review) are included under
  [`audits/GEMINI_AUDIT.md`](audits/GEMINI_AUDIT.md),
  [`audits/REFEREE_AUDIT.md`](audits/REFEREE_AUDIT.md), and
  [`audits/PRIOR_WORK_AUDIT.md`](audits/PRIOR_WORK_AUDIT.md).

## From-scratch rebuild

**Passed.** After the last commit, `lake clean` was run and everything was rebuilt from
nothing, followed by `checks/FinalChecks.lean`. `lake clean` also removed Mathlib's
prebuilt files, which was not intended, so this run compiled Mathlib from source as well.

| Item | Value |
|---|---|
| Started / finished | 11:43 / 13:00 EST, 2 December 2026 |
| Build time | 76 minutes (4,564 s) |
| Jobs | 9,811, all built here; none replayed from a cache; no errors |
| Modules compiled | Mathlib 8,530; OpenAI `PiExponent` plus 10 imported `SameBase` modules = 879, plus 2 standalone `SameBase` modules (`Baseline.lean`, `ParametersNonempty.lean`) = 881 total; Batteries 192; Aesop 132; other libraries 54 |
| Build exit code / check exit code | 0 / 0 |
| Axioms of `SameBase.main`, `pi_power_base_lower_bound`, `pi_digit_run_bound`, `OAI.PiExponent.main` | `propext`, `Classical.choice`, `Quot.sound` |
| Branch after the run | unchanged: commit `62252c6d5`, tree `95822deb9…`, no uncommitted files |

What this adds: the result no longer depends on Mathlib's downloaded compiled files being
honest. What it does not add: it is the same machine, the same Lean 4.34.1 toolchain
(whose own core library ships prebuilt) and the same person running it. It is not an
independent replay.

Note for later sessions: in `openai-math/lean`, `lake clean` wipes Mathlib's build too.
`lake exe cache get` restores it in minutes; without that, the rebuild takes 76 minutes.

The raw transcript, `logs/final-clean-rebuild.log`, is an unarchived local working record outside this repository.

## Comparator check

**Accepted.** Comparator is the checker OpenAI's repository names for its challenge files.
It was run on 2 December 2026 in a Linux container on the same Mac.

| Run | Verdict | Time |
|---|---|---|
| OpenAI's `PiExponent.json` against the patched code (control) | Accepted, exit 0 | 14.5 min |
| `PiSameBase.json` | Accepted, exit 0 | 8 min |
| Negative control: the challenge with `1 < ν` weakened to `1 ≤ ν` | Rejected, exit 1: "Challenge and solution theorem statement do not match" | 1.6 min |

"Accepted" means three things, checked by Comparator and not by me:

1. The solution's theorem has the same statement as the challenge file's, compared as
   kernel terms, including every definition the statement uses.
2. The proof uses no axioms beyond `propext`, `Quot.sound` and `Classical.choice`.
3. Lean's kernel accepts the solution when it is exported and replayed from scratch.

The control shows the five edits to OpenAI's files did not change what OpenAI's theorem
proves. The negative control shows the tool does compare statements.

### How it was run

| Item | Value |
|---|---|
| Checkout | fresh clone of `github.com/openai/math`, commit `3344da599`, plus `same-base.patch` (SHA-256 as above); resulting tree `95822deb9…`, identical to the branch; unchanged after the runs |
| System | Docker Desktop on the Mac, Linux kernel 7.0.14, arm64, Ubuntu 24.04, unprivileged user |
| Lean | 4.34.1 |
| Comparator | tag `v4.34.0` (commit `d03acab15`), compiled with Lean 4.34.1 |
| lean4export | commit `076e8e577`, as Comparator's manifest pins it |
| landrun | built from its main branch, commit `573aa723a` |
| Mathlib | prebuilt cache (`lake exe cache get`), not compiled |
| Compiled inside the sandbox | OpenAI's 869 files and the 10 new files the theorem depends on |
| Network | off for the whole Comparator run |

Recipe: `comparator/Dockerfile`, `comparator/prepare.sh`, `comparator/run.sh`,
`comparator/negative-control.sh` (revised wrappers hardened with exit propagation and exact mismatch check; statically inspected). Archived historical run transcripts: `evidence/comparator-sandbox-test.log`, `evidence/comparator-prepare.log`, `evidence/comparator-run.log` (Docker image-build log is local author-reported).

### Where this run falls short of Comparator's instructions

- **Default Lean C++ kernel (`enable_nanoda: false`).** Matching OpenAI's `PiExponent.json`,
  `PiSameBase.json` sets `"enable_nanoda": false`, so Comparator verified the `lean4export`
  output with Lean 4.34.1's default C++ kernel rather than the independent Rust `nanoda`
  checker.
- **No `systemd-run` guard.** Comparator's README wraps the run in
  `systemd-run --property=RestrictAddressFamilies=~AF_UNIX`, to cover a gap in the sandbox
  that Linux 7.1 closes. A container has no `systemd`, and this kernel is 7.0. The run had
  networking off instead, which is not the same guard. The gap matters when the solution
  might be hostile to the checker; here the same author wrote both.
- **`lake update` was not run.** OpenAI's README lists it. The manifest already pins every
  dependency, and the project brief says not to run it.
- **Two new files were not compiled by Comparator**: `Baseline.lean` and
  `ParametersNonempty.lean`. The theorem does not import them. They compile in the macOS
  builds.
- **The sandbox was tested separately**, because Comparator calls it in a mode that runs
  unsandboxed without complaint if the kernel lacks support. In this container a write
  outside the allowed folder was refused and one inside it succeeded.

### What it does and does not add

It adds a second operating system and an independent tool that checks the statement
match, the axioms and the kernel replay. It does not add a second person or a second
machine: the challenge file, the solution and the run all come from the same author. It
says nothing about whether the statement is the right one or whether the result is new.

The Docker image, its build layers and the work volume (about 30 GB together) were removed
after the run, on 2 December 2026. The logs and the recipe remain. To run it again, from
this folder:

```sh
docker build -t pi-same-base-comparator comparator/
docker volume create pi-same-base-comparator-work
docker run --rm -v pi-same-base-comparator-work:/work \
  -v "$PWD/same-base.patch:/in/same-base.patch:ro" -v "$PWD/comparator:/scripts:ro" \
  pi-same-base-comparator bash /scripts/prepare.sh
docker run --rm --network none -v pi-same-base-comparator-work:/work \
  -v "$PWD/comparator:/scripts:ro" pi-same-base-comparator \
  bash -c 'bash /scripts/run.sh PiExponent PiSameBase && bash /scripts/negative-control.sh'
```

That takes about 40 minutes: 2 to build the image, 13 to clone and fetch the cache, 25 to
run Comparator.

## Follow-up, 5 December 2026: denominators c·gⁿ and periodic digit blocks

Added after the report above. Nothing above is changed by it.

### What is proved

Lean accepts a proof of `OAI.PiExponent.SameBase.periodic_blocks_main`, with no `sorry`,
depending only on `propext`, `Classical.choice` and `Quot.sound`.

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

In words:

1. **Denominators c·gⁿ.** For every base g ≥ 2, every fixed integer c ≥ 1 and every ν > 1,
   every fraction p/(c·gⁿ) with n large is further from π than g^(−νn).
2. **No long periodic stretches.** For every bound K and every ε > 0, for all large n, the
   base-g digits of π in positions n+1 to n+⌈εn⌉ are not k-periodic for any period k ≤ K.
3. **No long repeated blocks.** The same in block form: those digits are not the repetition
   of any block of length k ≤ K. The threshold does not depend on the block.

The case k = 1 covers runs of every digit, not only 0 and g−1. Blocks such as `1212…` or
`12341234…` are covered at any phase.

Not covered: block lengths that grow with n, and patterns that are not periodic.

### How the proof goes

Both steps are deduced from the statement of Theorem A, for any real number that satisfies
it. The determinant argument is not used again.

| Step | Theorem in `SameBase/PeriodicBlocks.lean` | Content |
|---|---|---|
| Base inflation | `scaledPowerBaseLowerBound_of_powerBaseLowerBound` | p/(c·gⁿ) has denominator G^N for the base G = g^a·c, N = ⌊n/a⌋+1. Theorem A in the base G, with a large, gives the bound |
| Floor recurrence | `shift_sub_of_periodic` | Along a k-periodic stretch, ⌊x g^(j+k)⌋ − ⌊x g^j⌋ is multiplied by g at each step |
| Periodic stretch | `abs_sub_lt_of_periodic_digits` | A k-periodic stretch of digits puts x within g^−(n+t) of a fraction with denominator (g^k − 1)·gⁿ |
| Periodic form | `periodicRunBound_of_scaled` | Conjunct 2, uniformly over periods up to K |
| Block form | `blockRunBound_of_periodicRunBound` | Conjunct 3 |

`SameBase/PeriodicBlocksMain.lean` applies these to π and writes the statement out in
Mathlib terms only.

Theorem A in the single base g is not enough for this. The proof needs it in the larger
composite bases g^a·c.

### Files and commit

| Item | Value |
|---|---|
| New files | `SameBase/PeriodicBlocks.lean` (311 lines), `SameBase/PeriodicBlocksMain.lean` (53 lines) |
| Existing files modified | none; `OAI.PiExponent.SameBase.main` and its challenge file are unchanged |
| Commit | `07459f2f0a5ba29c0d1f3b127c53001f856f5540`, one commit on `62252c6d5`, local branch `feat/periodic-digit-blocks`, not pushed as of this report |
| Tree | `4199b832dceb641b775a3f988e7a1130b9387e76` |
| Patch | `periodic-blocks.patch`, 21,801 bytes, SHA-256 `1d7229f1095f3601875abae0e4c2cee861bb4f6626bc2b35f0bb29c6d7d0c40e`. Applied with `git apply` to `62252c6d5`, it reproduces the tree above (checked) |

### Checks run

| Check | Outcome |
|---|---|
| `lake build OAI.NumberTheory.PiExponent.SameBase.PeriodicBlocksMain` (macOS, background priority) | Succeeded: 9,803 jobs, the 2 new modules compiled, the rest up to date |
| `#print axioms` on `periodic_blocks_main`, its three components and the two general deductions | `propext`, `Classical.choice`, `Quot.sound` |
| `#print axioms OAI.PiExponent.SameBase.main` | Same three, as before |
| Search of the two new files for `sorry`, `admit`, `native_decide`, new axioms | None |
| The statement above as an `example` | Type-checks |
| Special cases: base 10, digit 7; base 10, block 12 | Type-check |

Check file: `checks/PeriodicBlocksChecks.lean`. Logs: `evidence/periodic-blocks-build.log`,
`evidence/periodic-blocks-checks.log`.

### What has not been done for the follow-up

- **No Comparator run.** There is no challenge file for `periodic_blocks_main` yet.
- **No from-scratch rebuild.** The two modules were compiled against the existing build.
- **No independent replay and no human review**, as for the main theorem.
- **The paper's remark on a single base not sufficing** (Remark 5.4 of the preprint) is a
  hand argument. It is not formalized. The remark on finite S-units has since been
  formalized; see the second follow-up below.

## Second follow-up, 5 December 2026: finite S-unit denominators

Added after the first follow-up. Nothing above is changed by it.

### What is proved

Lean accepts a proof of `OAI.PiExponent.SameBase.s_units_main`, with no `sorry`, depending
only on `propext`, `Classical.choice` and `Quot.sound`.

```lean
theorem OAI.PiExponent.SameBase.s_units_main :
  (∀ S : Finset ℕ, ∀ ν : ℝ, 1 < ν → ∃ Q : ℕ, ∀ q : ℕ, Q ≤ q →
    (∀ r : ℕ, r.Prime → r ∣ q → r ∈ S) → ∀ p : ℤ,
      (q : ℝ) ^ (-ν) < |Real.pi - (p : ℝ) / (q : ℝ)|) ∧
  (∀ g h : ℕ, 2 ≤ g → 2 ≤ h → ∀ ν : ℝ, 1 < ν → ∃ Q : ℕ, ∀ a b : ℕ, Q ≤ g ^ a * h ^ b →
    ∀ p : ℤ, ((g : ℝ) ^ a * (h : ℝ) ^ b) ^ (-ν) <
      |Real.pi - (p : ℝ) / ((g : ℝ) ^ a * (h : ℝ) ^ b)|)
```

In words:

1. **Finite S-unit denominators.** Fix a finite set S and ν > 1. Every fraction p/q whose
   denominator q is large and has all its prime factors in S is further from π than q^(−ν).
2. **Denominators gᵃ·hᵇ.** The special case of two bases with independent exponents.

Not covered: prime sets that grow with q, and exponents ν ≤ 1.

### How the proof goes

Deduced from the statement of Theorem A, for any real number that satisfies it. The
determinant argument is not used again.

| Step | Theorem in `SameBase/SUnits.lean` | Content |
|---|---|---|
| Rounded base | `exists_base_of_prime_factors` | Let m ≥ 1, T ≥ 1 and q ≥ 2 be natural numbers. If every prime factor of q divides m, then for N = ⌊log₂ q / T⌋ + 1 there is a base 2 ≤ G ≤ m^T with q ∣ G^N and G^N ≤ q·m^N. G rounds each exponent of q up to a multiple of N |
| Rounded base inflation | `primeFactorLowerBound_of_powerBaseLowerBound` | For every natural number m ≥ 1 and every ν > 1: Theorem A in the finitely many bases 2 ≤ G ≤ m^T, with T large, gives the bound for all large q whose prime factors divide m. For m = 1 there is no such q ≥ 2 and the statement is empty |
| S-unit form | `sUnitLowerBound_of_powerBaseLowerBound` | Conjunct 1, with m the product of the primes in S |
| Two bases | `mixedPowerLowerBound_of_powerBaseLowerBound` | Conjunct 2, with m = g·h |

`SameBase/SUnitsMain.lean` applies these to π and writes the statement out in Mathlib
terms only.

### Files and commit

| Item | Value |
|---|---|
| New files | `SameBase/SUnits.lean` (298 lines), `SameBase/SUnitsMain.lean` (46 lines) |
| Existing files modified | none |
| Commit | `b3455fba6a967ae9f4960a6878b07bc7efc3af19`, one commit on `07459f2f0`, local branch `feat/s-units-extension`, not pushed as of this report |
| Tree | `aedd735c8d1b306ea5ee6d64e367716969db7095` |
| Patch | `s-units.patch`, 18,929 bytes, SHA-256 `a28411c6c240b793c0938716a28bc716877797288c5fca19a8ffba95edd34f2c`. Applied with `git apply` after `periodic-blocks.patch` on `62252c6d5`, it reproduces the tree above (checked) |

### Checks run

| Check | Outcome |
|---|---|
| `lake build OAI.NumberTheory.PiExponent.SameBase.SUnitsMain` (macOS, background priority) | Succeeded: 9,803 jobs, the 2 new modules compiled, the rest up to date |
| `#print axioms` on `s_units_main`, its two components and the four general deductions | `propext`, `Classical.choice`, `Quot.sound` |
| `#print axioms OAI.PiExponent.SameBase.main` | Same three, as before |
| Search of the two new files for `sorry`, `admit`, `native_decide`, new axioms | None |
| The statement above as an `example` | Type-checks |
| Special cases at exponent 1.01: denominators 2ᵃ·3ᵇ; S = {2, 3, 5} | Type-check |

Check file: `checks/SUnitsChecks.lean`. Logs: `evidence/s-units-build.log`,
`evidence/s-units-checks.log`.

### What has not been done for the second follow-up

- **No Comparator run**, no from-scratch rebuild, no independent replay and no human
  review, as for the first follow-up.
- **One static audit, no replay.** A second model read the two new modules, the check logs
  and the patch on 5 December 2026. It found no problem in the Lean and asked for
  corrections to the paper's proof of the rounded base inflation lemma (the case m = 1) and
  to the prose, which are applied. It ran no build.

What might be proved next is mapped in `docs/next-provable-extensions.md`. That note is a
plan, not a result.

## Third follow-up, 5 December 2026: mixed-radix digit runs

Added after the second follow-up. Nothing above is changed by it.

### What is proved

Lean accepts a proof of `OAI.PiExponent.SameBase.mixed_radix_main`, with no `sorry`,
depending only on `propext`, `Classical.choice` and `Quot.sound`.

```lean
theorem OAI.PiExponent.SameBase.mixed_radix_main :
  ∀ B : ℕ, ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ b : ℕ → ℕ, (∀ i : ℕ, 1 ≤ i → 2 ≤ b i ∧ b i ≤ B) →
    ∀ n : ℕ, N ≤ n →
      (∃ k : ℕ, n < k ∧ k ≤ n + ⌈ε * n⌉₊ ∧
        ⌊Real.pi * ((∏ i ∈ Finset.range k, b (i + 1) : ℕ) : ℝ)⌋₊ % b k ≠ 0) ∧
      (∃ k : ℕ, n < k ∧ k ≤ n + ⌈ε * n⌉₊ ∧
        ⌊Real.pi * ((∏ i ∈ Finset.range k, b (i + 1) : ℕ) : ℝ)⌋₊ % b k ≠ b k - 1)
```

In words:

- **Setting.** Bases b₁, b₂, … with 2 ≤ bᵢ ≤ B. Denominators q_k = b₁⋯b_k. The k-th
  mixed-radix digit of π is ⌊π·q_k⌋ mod b_k.
- **Statement.** For every ε > 0 and all large n, the digits in positions n+1 … n+⌈εn⌉
  are not all 0, and are not all equal to the top digit b_k − 1.
- **Uniformity.** N depends on B and ε only. The sequence of bases is chosen after N.
- **Special case.** bᵢ = g for all i gives Corollary B.

Not covered: unbounded bases, such as the factorial expansion.

### How the proof goes

Deduced from the first conjunct of `s_units_main`, for any real x ≥ 0 that satisfies it.
The determinant argument is not used again.

| Step | Theorem in `SameBase/MixedRadix.lean` | Content |
|---|---|---|
| One digit | `floor_mixedRadix_succ` | ⌊x·q_(k+1)⌋ = b_(k+1)·⌊x·q_k⌋ + d_(k+1) |
| Run of zeros | `floor_mixedRadix_add_of_digits_zero` | If the digits in positions n+1 … n+L are 0, then ⌊x·q_(n+L)⌋·q_n = ⌊x·q_n⌋·q_(n+L) |
| Run of top digits | `floor_mixedRadix_add_of_digits_top` | The same with both floors increased by 1 |
| Prime factors | `prime_le_of_dvd_mixedRadixDenom` | Every prime factor of q_n is at most B |
| Size | `mixedRadixDenom_mul_two_pow_le`, `mixedRadixDenom_le_pow` | q_n·2^L ≤ q_(n+L) and q_n ≤ Bⁿ |
| Exponents | `inv_mixedRadixDenom_add_le_rpow` | If B ≤ 2^c and εn ≤ L, then 1/q_(n+L) ≤ q_n^(−(1 + ε/c)) |
| Conclusion | `mixedRadixRunBound_of_sUnitLowerBound` | A long run would contradict the S-unit bound for the set {0, …, B} at exponent 1 + ε/(B+1) |

`SameBase/MixedRadixMain.lean` applies this to π and writes the statement out in Mathlib
terms only.

### Files and commit

| Item | Value |
|---|---|
| New files | `SameBase/MixedRadix.lean` (286 lines), `SameBase/MixedRadixMain.lean` (42 lines) |
| Existing files modified | none |
| Commit | `eebcb4444eda4e0695a0c4cca79b423a6ae0425b`, one commit on `b3455fba6`, local branch `feat/mixed-radix-and-partly-smooth`, not pushed as of this report |
| Tree | `0b86714ab26f78b87881e7aa241ce8af474eb858` |
| Patch | `mixed-radix.patch`, 18,269 bytes, SHA-256 `b511ae213f11d6bc6c51bc4a10affb0cf5fbd4b411b81ba5f85f61d2d5932861`. Applied with `git apply` after `s-units.patch`, it reproduces the tree above (checked) |

### Checks run

| Check | Outcome |
|---|---|
| `lake build OAI.NumberTheory.PiExponent.SameBase.MixedRadixMain` (macOS, background priority) | Succeeded: 9,805 jobs, the 2 new modules compiled, the rest up to date |
| `#print axioms` on `mixed_radix_main`, `pi_mixed_radix_run_bound`, the general deduction and its supporting lemmas | `propext`, `Classical.choice`, `Quot.sound` |
| `#print axioms` on `s_units_main` and `OAI.PiExponent.SameBase.main` | Same three, as before |
| Search of the two new files for `sorry`, `admit`, `native_decide`, new axioms | None |
| The statement above as an `example` | Type-checks |
| Special cases at ε = 1/100: bases alternating 2 and 3; constant base 10 | Type-check |

Check file: `checks/MixedRadixChecks.lean`. Logs: `evidence/mixed-radix-build.log`,
`evidence/mixed-radix-checks.log`.

### What has not been done for the third follow-up

- **No Comparator run**, no from-scratch rebuild, no independent replay and no human
  review, as for the earlier follow-ups.
- **One static audit, no replay.** A second model read the two new modules, the check logs,
  the patch and the paper on 5 December 2026. It found no problem in the Lean and asked for
  wording and layout corrections to the paper and the notes, which are applied. It ran no
  build.

## Proof check, 5 December 2026: partly smooth denominators (paper proof)

`docs/partly-smooth-proof-check.md` checks on paper the candidate that for denominators
q = c·gⁿ with c ≤ q^δ and every ν > 1 + δ, |π − p/q| > q^(−ν) for all large q.

- **Verdict of the hand check:** the argument closes. It needs three pieces of elementary
  arithmetic beyond Theorem A's proof and no compactness step.
- **Status of the memo:** a paper proof. Two model reviews read it and reported no error
  in the argument: one by another instance of the authoring model, one by a second model
  on 5 December 2026. The statement is now formalized (next section).
- **Sanity script:** `checks/partly_smooth_arithmetic.py` tests the arithmetic of the memo
  with exact rational samples. It is not a proof.

## Fourth follow-up, 5 December 2026: partly smooth denominators in Lean

Added after the third follow-up. Nothing above is changed by it.

### What is proved

Lean accepts a proof of `OAI.PiExponent.SameBase.partly_smooth_main`, with no `sorry`,
depending only on `propext`, `Classical.choice` and `Quot.sound`.

```lean
theorem OAI.PiExponent.SameBase.partly_smooth_main :
  ∀ g : ℕ, 2 ≤ g → ∀ δ ν : ℝ, 0 ≤ δ → δ ≤ 1 → 1 + δ < ν → ∃ Q : ℕ, ∀ c n : ℕ, 1 ≤ c →
    Q ≤ c * g ^ n → (c : ℝ) ≤ ((c : ℝ) * (g : ℝ) ^ n) ^ δ → ∀ p : ℤ,
      ((c : ℝ) * (g : ℝ) ^ n) ^ (-ν) < |Real.pi - (p : ℝ) / ((c : ℝ) * (g : ℝ) ^ n)|
```

In words:

- **Setting.** A base g ≥ 2, a number 0 ≤ δ ≤ 1, and denominators q = c·gⁿ with
  1 ≤ c ≤ q^δ. The cofactor c may grow with q.
- **Statement.** For every ν > 1 + δ and all large such q, |π − p/q| > q^(−ν) for every
  integer p.
- **δ = 0.** Forces c = 1. The statement is Theorem A.
- **δ = 1.** Allows every denominator. The statement is OpenAI's bound for ν > 2.

Not formalized: that 1 + δ cannot be lowered. The paper proves it by Dirichlet's theorem
(Proposition 1.8).

### How the proof goes

This is not a deduction from Theorem A's statement. It repeats the determinant argument of
Theorem A with a weaker divisibility input. It uses OpenAI's interpolation statement and
analytic upper bound exactly as Theorem A does.

| Step | Theorem | Content |
|---|---|---|
| Share | no separate theorem; a step inside `pi_partly_smooth_lower_bound` | c ≤ q^δ gives n·log g ≥ (1 − δ)·log q |
| Shift cost | `shift_log_cost_lower_of_share` | The power of g attached to a shift is at least U times the shifted weight, up to rounding |
| Expansion | `cleared_selectedMinor_expansion_of_factor` | With q = c·gⁿ, the cofactor ∏ cᵢ^kᵢ goes into the Gaussian-integer coefficient |
| Clearing bound | `selectedMinor_partlySmooth_clearing_bound` | Lemma C's counting term, multiplied by U |
| Finite form | `selectedMinor_partlySmooth_arithmetic_lower_bound` | −(1 − U·A′(1 − C/M)) + (1 − U)·b̄ − E_ar − U/w_* ≤ log‖det‖/(M·H) |
| Parameters | `exists_partlySmooth_parameters` | For ν > 1 + δ: base parameters with τ = (1 − δ)·B + δ·θ − γ/2 |
| Eventual form | `eventually_partlySmooth_lower_bound` | The finite form for all large H, with the label ratio replaced by its limit |
| Comparison | `partlySmooth_determinant_bounds_inconsistent` | The lower bound, with (1 − U)·b̄ kept, contradicts the analytic upper bound |
| Theorem | `pi_partly_smooth_lower_bound` | The contradiction argument |
| δ = 0 and δ = 1 | `powerBaseLowerBound_of_partlySmooth`, `allDenominators_of_partlySmooth` | The two end cases |

Here U = 1 − δ, b̄ is the mean row weight, and M is the number of rows. Where the
declarations are:

- `SameBase/PartlySmoothArithmetic.lean`: the four rows from "Shift cost" to "Finite
  form".
- `SameBase/PartlySmoothParameters.lean`: the row "Parameters".
- `SameBase/PartlySmoothMain.lean`: the rows from "Eventual form" to the end. The first
  row, "Share", is a step inside the proof of `pi_partly_smooth_lower_bound` in this file.

### Files and commit

| Item | Value |
|---|---|
| New files | `SameBase/PartlySmoothArithmetic.lean` (360 lines), `SameBase/PartlySmoothParameters.lean` (124 lines), `SameBase/PartlySmoothMain.lean` (305 lines) |
| Existing files modified | none |
| Commit | `2aa21de7ac8086bd85d0c9f1cbcfa95000ce8a73`, one commit on `eebcb4444`, local branch `feat/partly-smooth-lean`, not pushed as of this report |
| Tree | `83575067cdb462a7464433e1dbfacff2c27d1bae` |
| Patch | `partly-smooth.patch`, 44,803 bytes, SHA-256 `de0b8101246d797df9e300d8ab32e9f5abd05f4b26463dfee0a666831a0636ec`. Applied with `git apply` after `mixed-radix.patch`, it reproduces the tree above (checked) |

### Checks run

| Check | Outcome |
|---|---|
| `lake build OAI.NumberTheory.PiExponent.SameBase.PartlySmoothMain` (macOS, background priority) | Succeeded: 9,804 jobs, the 3 new modules compiled, the rest up to date |
| `#print axioms` on `partly_smooth_main`, `pi_partly_smooth_lower_bound`, and the nine supporting theorems in the table above | `propext`, `Classical.choice`, `Quot.sound` |
| `#print axioms` on `OAI.PiExponent.SameBase.main` and `OAI.PiExponent.main` | Same three, as before |
| Search of the three new files for `sorry`, `admit`, `native_decide`, new axioms | None |
| The statement above as an `example` | Type-checks |
| δ = 0 gives the first conjunct of `SameBase.main`; δ = 1 gives all denominators for ν > 2 | Type-check |
| A case in between: base 10, δ = 1/2, ν = 8/5 | Type-checks |

Check file: `checks/PartlySmoothChecks.lean`. Logs: `evidence/partly-smooth-build.log`,
`evidence/partly-smooth-checks.log`.

### What has not been done for the fourth follow-up

- **No Comparator run**, no from-scratch rebuild, no independent rebuild of the Lean from
  a clean cache, and no human review. This follow-up is the only one that enters the
  determinant argument, so these gaps matter more here than for the first three. What
  was replayed independently is the patch chain (next item), which checks the files, not
  the proofs.
- **One audit, no Comparator.** On 6 December 2026 a second model type-checked the three
  files and the check file from source against the existing build cache, compared the
  axiom output with the archived log, replayed the five patches to the commit's tree, and
  read the paper's proof against the Lean. It found no error in the Lean or the
  mathematics and asked for corrections to the citation pin, the CI script and the notes,
  which are applied. It ran no Comparator and no from-scratch build.
- **Not formalized:** the sharpness of 1 + δ, and any statement about digits. The memo's
  section 10 lists consequences for long repeated blocks; none of them is a Lean result.
