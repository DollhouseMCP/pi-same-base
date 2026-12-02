import OAI.NumberTheory.PiExponent.Main
import OAI.NumberTheory.PiExponent.SameBase.ArithmeticBound

-- Phase 4 gate: Lemma C (finite form) compiles with no sorry and only the three standard
-- axioms, and OpenAI's theorem is untouched.
-- Run from openai-math/lean:  lake env lean ../../checks/Phase4Checks.lean

open OAI.PiExponent

#check @SameBase.selectedMinor_sameBase_arithmetic_lower_bound
#check @MatrixArithmetic.selectedMinor_arithmetic_lower_bound

#print axioms SameBase.det_row_expansion
#print axioms SameBase.le_log_norm_det_of_row_expansion
#print axioms SameBase.sum_weight_ge_of_injective_labels
#print axioms SameBase.cleared_entry_expansion
#print axioms SameBase.cleared_selectedMinor_expansion
#print axioms SameBase.selectedMinor_sameBase_clearing_bound
#print axioms SameBase.selectedMinor_sameBase_arithmetic_lower_bound
#print axioms OAI.PiExponent.main
