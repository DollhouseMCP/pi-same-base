#!/usr/bin/env python3
"""
Phase 1 check of HANDOFF.md section 3.4 (Lemma E and the bookkeeping in the proof
of Theorem A) with explicit numbers, written independently by the local session.

For each exponent nu > 1 it
  1. builds delta, theta, C, B, A exactly as Lemma E prescribes and checks every
     stated inequality in exact rational arithmetic;
  2. picks eta, epsilon_0 and F_0 as the proof says;
  3. finds the smallest dimension m for which all three dimension conditions hold
     (K = floor(C^m), w0 = B^-m, v0 = 2*K*theta^m*w0 are astronomically large, so
     this part is done with logarithms);
  4. computes how large the smallest weight w_* must be, and checks the final
     inequalities  E < 3*eps0/4,  gap > E,  c*L > 1 + E.

It also runs a random search for a "contradiction" at nu <= 1, where the theorem is
false.  Finding one would mean a lemma is wrong.

Run:  python3 parameter_arithmetic.py
"""
import math
import random
from fractions import Fraction as Fr

LAMBDA = 4 * math.log(2)          # lcm constant of the paper
c_coll = math.log(2) / 4          # collision constant of the paper


def lemma_e(nu):
    nu = Fr(nu)
    bound = min(Fr(1, 4), (nu - 1) / (2 * (2 * nu + 1)))
    delta = bound / 2                                   # any rational below the bound
    theta = 1 - delta
    C = 1 + delta / 2
    B = 1 - delta / 2 - delta ** 2
    A = 1 - delta / 2 - 2 * delta ** 2
    checks = {
        "0 < theta < A < B < 1": 0 < theta < A < B < 1,
        "C > 1": C > 1,
        "B < 1/C": B < 1 / C,
        "B < C*theta < 1": B < C * theta < 1,
        "A^2 < theta (so A/theta < C < 1/A is possible)": A * A < theta,
        "nu(A-theta)-(1-B) = (nu-1)d/2-(2nu+1)d^2": nu * (A - theta) - (1 - B)
        == (nu - 1) * delta / 2 - (2 * nu + 1) * delta ** 2,
        "nu(A-theta)-(1-B) > 0": nu * (A - theta) - (1 - B) > 0,
    }
    return nu, delta, theta, A, B, C, checks


def run(nu_in):
    nu, delta, theta, A, B, C, checks = lemma_e(nu_in)
    print(f"\n=== nu = {float(nu):.4g}   delta = {delta} = {float(delta):.6g}")
    for k, v in checks.items():
        print(f"   {'ok ' if v else 'FAIL'} {k}")
    ok = all(checks.values())

    g_at0 = nu * (A - theta) - (1 - B)                  # gap at eta = 0, A' = B
    eta = min(Fr(1, 2), g_at0 / (2 * nu * A))           # same recipe as OpenAI's Lean file
    g0 = nu * (A * (1 - eta) - theta) - (1 - B)
    eps0 = min(g0 / 2, Fr(1, 2))
    F0 = max(2 / theta, 4 * nu / eps0) * Fr(101, 100)   # F0 > 2/theta and nu/F0 < eps0/4
    ok &= g0 > 0 and F0 > 2 / theta and nu / F0 < eps0 / 4
    print(f"   eta = {float(eta):.4g}, g0 = {float(g0):.4g}, eps0 = {float(eps0):.4g}, F0 = {float(F0):.6g}")

    lC, lB, lA, lth = (math.log(x) for x in (C, B, A, theta))
    e4 = float(eps0) / 4

    def conditions(m):
        # log K = m log C up to an error below 1/K, negligible once C^m is large
        log_v0 = math.log(2) + m * (lC + lth - lB)
        dim = (LAMBDA * float(F0) * m + 2 * math.log(2)) * math.exp(-log_v0) \
            + 100 * math.exp(min(m * (lC + lB), 0.0))
        logL = 2 * math.log(float(eta)) + m * (lB - lA) - math.log(2 * (m + 1))
        log_etap = math.log(2 * (m + 1)) + m * (lC + lB)
        return dim < e4, math.log(c_coll) + logL > math.log(2), log_etap < math.log(e4), \
            dim, logL, log_etap, log_v0

    m = 1
    while not all(conditions(m)[:3]):
        m *= 2
    lo, hi = m // 2, m
    while hi - lo > 1:                                   # conditions are monotone past the peak
        mid = (lo + hi) // 2
        if all(conditions(mid)[:3]) and all(conditions(2 * mid)[:3]):
            hi = mid
        else:
            lo = mid
    m = hi
    c1, c2, c3, dim, logL, log_etap, log_v0 = conditions(m)
    etap = math.exp(log_etap)
    logK = m * lC
    print(f"   smallest admissible dimension m = {m:,}")
    print(f"   K = floor(C^m) ~ 10^{logK / math.log(10):,.0f},  w0 = B^-m ~ 10^{-m * lB / math.log(10):,.0f},"
          f"  v0 ~ 10^{log_v0 / math.log(10):,.0f}")
    print(f"   dimension margin {dim:.3g} < eps0/4 = {e4:.3g}: {c1};   c*L = 10^{(math.log(c_coll) + logL) / math.log(10):,.1f} > 2: {c2};"
          f"   eta' = {etap:.3g} < eps0/4: {c3}")

    # weights: Lambda*sum(1/w_i) <= Lambda*m/w_*, so one lower bound on w_* suffices
    coef = LAMBDA * m + 1 + float(theta) + math.log(4) + (math.log(2) + logK) + float(nu) \
        + (math.log(200) + logK)
    wstar = math.ceil(coef / e4) + 1
    weight = coef / wstar
    E = float(nu / F0) + dim + weight
    gap = float(g0) - float(B) * etap
    cL = math.exp(min(math.log(c_coll) + logL, 700))
    fin = (E < 3 * float(eps0) / 4, gap > E, cL > 1 + E)
    print(f"   need w_* >= {wstar:,}  (denominators g^n with n*log g beyond that, i.e. more than"
          f" {wstar / math.log(10):,.0f} decimal digits)")
    print(f"   E = {E:.4g} < 3*eps0/4 = {3 * float(eps0) / 4:.4g}: {fin[0]};   gap = {gap:.4g} > E: {fin[1]};"
          f"   c*L > 1 + E: {fin[2]}")
    return ok and c1 and c2 and c3 and all(fin)


def boundary_search(nu, trials, rng):
    """Random search for parameters that satisfy every hypothesis of the lemmas and still
    give a contradiction (gap > E and c*L > 1 + E), in the limit of large weights."""
    hits = 0
    for _ in range(trials):
        m = rng.choice([1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 400, 1000])
        theta = rng.uniform(0.01, 0.999)
        A = rng.uniform(theta, 1.0)
        Ap = rng.uniform(0.01, 0.9999)
        eta = 10 ** rng.uniform(-4, 0) * 0.999
        logK = rng.uniform(0, min(-m * math.log(theta), 600))         # K*theta^m < 1
        log_w0 = rng.uniform(-10, 700)
        # K*(w0/v0)*theta^m < 1  <=>  log v0 > log K + log w0 + m log theta
        log_v0 = logK + log_w0 + m * math.log(theta) + 10 ** rng.uniform(-6, 2)
        F0 = 2 / theta * (1 + 10 ** rng.uniform(-3, 4))
        try:
            E = nu / F0 + (LAMBDA * F0 * m + 2 * math.log(2)) * math.exp(-log_v0) \
                + 100 * math.exp(logK - log_w0)
            etap = (m + 1) * math.exp(log_v0 + m * math.log(Ap) - log_w0 - m * math.log(theta))
            L = eta ** 2 * math.exp(logK + m * math.log(theta) - log_v0 - m * math.log(A)) / (m + 1)
        except OverflowError:
            continue
        if etap >= 1:
            continue
        gap = nu * (A * (1 - eta) - theta) - (1 - Ap * (1 - etap))
        if gap > E and c_coll * L > 1 + E:
            hits += 1
    return hits


def main():
    all_ok = True
    for nu in (Fr(101, 100), Fr(11, 10), Fr(3, 2), Fr(2), Fr(3)):
        all_ok &= run(nu)
    rng = random.Random(7)
    print("\n=== boundary: random search for a contradiction where the theorem is false")
    for nu in (1.0, 0.9, 0.5):
        hits = boundary_search(nu, 400_000, rng)
        print(f"   nu = {nu}: {hits} hits in 400,000 random admissible parameter sets")
        all_ok &= hits == 0
    print("\nALL CHECKS PASSED" if all_ok else "\nA CHECK FAILED")


if __name__ == "__main__":
    main()
