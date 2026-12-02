#!/usr/bin/env bash
# Negative control: a challenge whose statement differs from the solution's. Comparator must
# exit nonzero. Run only AFTER the real runs, because it adds two files to the checkout.
set -uo pipefail
cd /work/openai-math/lean
cp /scripts/negative-control/PiSameBaseNegativeControl.lean ComparatorChallenges/
cp /scripts/negative-control/PiSameBaseNegativeControl.json ComparatorChallenges/
echo "===== negative control  start $(date -u +%FT%TZ)"
lake env comparator ComparatorChallenges/PiSameBaseNegativeControl.json
code=$?
echo "COMPARATOR_EXIT[PiSameBaseNegativeControl]=$code"
echo "===== negative control  end $(date -u +%FT%TZ)"
rm ComparatorChallenges/PiSameBaseNegativeControl.lean ComparatorChallenges/PiSameBaseNegativeControl.json
if [ "$code" -ne 0 ]; then
  echo "NEGATIVE_CONTROL=rejected, as it should be"
else
  echo "NEGATIVE_CONTROL=ACCEPTED, which means the tool is not checking the statement"
fi
