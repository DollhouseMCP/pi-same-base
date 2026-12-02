import OAI.NumberTheory.PiExponent.Main
import OAI.NumberTheory.PiExponent.SameBase.Baseline
import OAI.NumberTheory.PiExponent.SameBase.ParametersNonempty

-- Phase 3 gate: after generalizing the parameter layer, OpenAI's theorem must still compile
-- with the same statement and the same three axioms, and the two big intermediate
-- statements must hold for every exponent above 1.
-- Run from openai-math/lean:  lake env lean ../../checks/Phase3Checks.lean

open OAI.PiExponent

#check @OAI.PiExponent.main
#print axioms OAI.PiExponent.main

-- The generalized statements (now `1 < nu`) and their proofs.
#print DeterminantContradiction.GlobalInterpolationStatement
#print DeterminantContradiction.AnalyticAggregateStatement
#print axioms AdmissibleMatrixInterpolation.globalInterpolation
#print axioms LiteralAnalytic.analyticAggregate

-- New files on the branch.
#print axioms SameBase.exists_within_inv_pow
#print axioms SameBase.not_eventually_inv_pow_lt
#print axioms SameBase.pi_power_base_lower_bound_of_two_lt
#print axioms SameBase.nonempty_parameters_of_pos
#print axioms exists_admissible_parameters_of_base

-- Direct use below exponent 2: the interpolation statement and the analytic bound, applied to
-- arbitrary admissible data at the exponent 3/2.
example (d : DeterminantContradiction.FixedData (3 / 2)) (L : ℝ) :
    ∃ H : ℝ, L ≤ H ∧ Function.Surjective (DeterminantContradiction.actualMatrix d H).mulVecLin :=
  AdmissibleMatrixInterpolation.globalInterpolation (3 / 2) (by norm_num) d L

example : Nonempty (Parameters (3 / 2)) := SameBase.nonempty_parameters_of_pos _ (by norm_num)
