#!/usr/bin/env bash
# Negative control: a challenge whose statement differs from the solution's. Comparator must
# exit nonzero. Run only AFTER the real runs, because it adds two files to the checkout.
set -euo pipefail
cd /work/openai-math/lean
cleanup() {
  rm -f ComparatorChallenges/PiSameBaseNegativeControl.lean ComparatorChallenges/PiSameBaseNegativeControl.json
}
trap cleanup EXIT
cp /scripts/negative-control/PiSameBaseNegativeControl.lean ComparatorChallenges/
cp /scripts/negative-control/PiSameBaseNegativeControl.json ComparatorChallenges/
echo "===== negative control  start $(date -u +%FT%TZ)"
tmpout=$(mktemp)
set +e
lake env comparator ComparatorChallenges/PiSameBaseNegativeControl.json >"$tmpout" 2>&1
code=$?
set -e
cat "$tmpout"
echo "COMPARATOR_EXIT[PiSameBaseNegativeControl]=$code"
echo "===== negative control  end $(date -u +%FT%TZ)"
if [ "$code" -ne 0 ] && grep -q "Challenge and solution theorem statement do not match" "$tmpout"; then
  rm -f "$tmpout"
  echo "NEGATIVE_CONTROL=rejected with expected statement mismatch"
  exit 0
else
  rm -f "$tmpout"
  echo "NEGATIVE_CONTROL=FAILED (exit=$code; expected nonzero exit with statement mismatch diagnostic)"
  exit 1
fi
