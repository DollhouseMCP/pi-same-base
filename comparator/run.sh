#!/usr/bin/env bash
# Run Comparator on each named challenge (the file name under lean/ComparatorChallenges, without
# .json). Meant to run in a container started with --network none.
set -uo pipefail
cd /work/openai-math/lean
echo "kernel: $(uname -r)  arch: $(uname -m)  user: $(id -un)"
lean --version
echo "comparator: $(command -v comparator)"
echo "lean4export: $(command -v lean4export)"
echo "landrun: $(command -v landrun) (source revision $(cat /opt/landrun.rev))"
status=0
for cfg in "$@"; do
  echo
  echo "===== $cfg  start $(date -u +%FT%TZ)"
  cat "ComparatorChallenges/$cfg.json"
  lake env comparator "ComparatorChallenges/$cfg.json"
  rc=$?
  echo "COMPARATOR_EXIT[$cfg]=$rc"
  echo "===== $cfg  end $(date -u +%FT%TZ)"
  if [ "$rc" -ne 0 ]; then
    status=$rc
  fi
done
exit "$status"
