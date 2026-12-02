#!/usr/bin/env bash
# Does landrun really restrict a process in this container?
# Comparator calls landrun with --best-effort, which silently runs unsandboxed when the kernel
# lacks Landlock, so this has to be checked separately.
set -u
echo "kernel: $(uname -r)  arch: $(uname -m)"
echo "user: $(id -un) uid=$(id -u)"
echo "landrun source revision: $(cat /opt/landrun.rev)"
mkdir -p /tmp/lltest

# 1. Strict mode (no --best-effort): landrun refuses to start if Landlock is unavailable.
if landrun --ro / --rw /dev -ldd -add-exec -- /usr/bin/true; then
  echo "STRICT_RUN=ok"
else
  echo "STRICT_RUN=failed"
fi

# 2. With Comparator's own flags, a write outside the allowed paths must be refused.
if landrun --best-effort --ro / --rw /dev -ldd -add-exec -- /usr/bin/touch /tmp/lltest/denied 2>/dev/null; then
  echo "WRITE_OUTSIDE=allowed"
else
  echo "WRITE_OUTSIDE=refused"
fi

# 3. A write inside an allowed path must succeed.
if landrun --best-effort --ro / --rw /dev --rwx /tmp/lltest -ldd -add-exec -- /usr/bin/touch /tmp/lltest/allowed; then
  echo "WRITE_INSIDE=allowed"
else
  echo "WRITE_INSIDE=refused"
fi

# 4. The same write with no sandbox at all, to show the test file is otherwise writable.
if /usr/bin/touch /tmp/lltest/unsandboxed; then
  echo "WRITE_UNSANDBOXED=allowed"
else
  echo "WRITE_UNSANDBOXED=refused"
fi
ls /tmp/lltest
