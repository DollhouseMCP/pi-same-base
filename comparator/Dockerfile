# Linux environment for running Comparator on the same-base branch.
#
# Versions:
#   Lean 4.34.1          the project's own toolchain (lean/lean-toolchain)
#   Comparator           tag v4.34.0 (commit d03acab15), with lean4export as its manifest pins it;
#                        both compiled here with Lean 4.34.1 so they match the project's toolchain
#   landrun              built from its main branch, as Comparator's README asks
#
# Comparator must not run as a privileged user, so everything after the package install runs as
# the unprivileged user "checker".

FROM golang:1 AS landrun
RUN git clone https://github.com/Zouuup/landrun /src/landrun \
 && cd /src/landrun \
 && git checkout -q 573aa723afb16bb1da2dbe24fc00df46cd0ad13b \
 && git rev-parse HEAD > /landrun.rev \
 && CGO_ENABLED=0 go build -o /landrun ./cmd/landrun

FROM ubuntu:24.04
RUN apt-get update \
 && apt-get install -y --no-install-recommends git curl ca-certificates \
 && rm -rf /var/lib/apt/lists/*
COPY --from=landrun /landrun /usr/local/bin/landrun
COPY --from=landrun /landrun.rev /opt/landrun.rev
RUN useradd --create-home --uid 1001 checker && mkdir /work && chown checker:checker /work
USER checker
WORKDIR /home/checker
ENV PATH=/home/checker/.elan/bin:/home/checker/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
RUN curl -sSf https://elan.lean-lang.org/elan-init.sh \
    | sh -s -- -y --default-toolchain leanprover/lean4:v4.34.1 \
 && lean --version
RUN git clone https://github.com/leanprover/comparator \
 && cd comparator \
 && git checkout -q d03acab154d269c06e60e4de7e4cc85deebff94b \
 && echo "leanprover/lean4:v4.34.1" > lean-toolchain \
 && lake build lean4export comparator \
 && mkdir -p /home/checker/bin \
 && cp .lake/build/bin/comparator /home/checker/bin/ \
 && cp .lake/packages/lean4export/.lake/build/bin/lean4export /home/checker/bin/
WORKDIR /work
