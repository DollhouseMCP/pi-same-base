import OAI.NumberTheory.PiExponent.Main

-- Phase 0 gate: OpenAI's theorem should depend only on the three standard axioms
-- (propext, Quot.sound, Classical.choice).
-- Run from openai-math/lean:  lake env lean ../../checks/PrintAxioms.lean
#check @OAI.PiExponent.main
#print axioms OAI.PiExponent.main
#print axioms OAI.PiExponent.pi_eventual_lower_bound
#print axioms OAI.PiExponent.pi_irrationalityExponent_eq_two
