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
for cfg in "$@"; do
  echo
  echo "===== $cfg  start $(date -u +%FT%TZ)"
  cat "ComparatorChallenges/$cfg.json"
  lake env comparator "ComparatorChallenges/$cfg.json"
  echo "COMPARATOR_EXIT[$cfg]=$?"
  echo "===== $cfg  end $(date -u +%FT%TZ)"
done
