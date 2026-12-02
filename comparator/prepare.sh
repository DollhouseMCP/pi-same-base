#!/usr/bin/env bash
# Fresh checkout for the Comparator run: OpenAI's commit from GitHub, plus the patch, plus
# Mathlib's prebuilt cache. Nothing from the proof is compiled here. Comparator asks that the
# solution has never been compiled outside its sandbox, so the build is left to Comparator.
# `lake update` is deliberately not run: lake-manifest.json already pins every dependency.
set -euo pipefail

BASE=3344da59991ed94f9ba711217b29c1d760badfa6
EXPECTED_TREE=95822deb95d1649532c53a0d729d7fed889b01d7

cd /work
if [ -e openai-math ]; then
  echo "/work/openai-math already exists; start from an empty volume" >&2
  exit 2
fi

echo "== clone $(date -u +%FT%TZ)"
git clone https://github.com/openai/math openai-math
cd openai-math
git checkout -q "$BASE"
echo "BASE_COMMIT=$(git rev-parse HEAD)"

echo "== patch"
sha256sum /in/same-base.patch
git apply /in/same-base.patch
git add -A
TREE=$(git write-tree)
echo "TREE=$TREE"
if [ "$TREE" != "$EXPECTED_TREE" ]; then
  echo "tree differs from the same-base branch ($EXPECTED_TREE)" >&2
  exit 3
fi
echo "TREE_MATCHES_BRANCH=yes"

echo "== mathlib cache $(date -u +%FT%TZ)"
cd lean
cat lean-toolchain
lake exe cache get
echo "== prepared $(date -u +%FT%TZ)"
du -sh /work/openai-math
