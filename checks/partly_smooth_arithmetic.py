#!/usr/bin/env python3
"""Exact-arithmetic sanity checks for docs/partly-smooth-proof-check.md.

This is not a proof. It tests, with exact rational numbers, three selected calculations from
the memo, listed below. The memo's new shift-cost inequality (section 3) is not tested here.

1. the parameter lemma (section 4 of the memo);
2. the comparison of the lower and upper bounds (section 5);
3. the claim that the method cannot go below the exponent 1 + delta (section 7).

Run:  python3 checks/partly_smooth_arithmetic.py
"""

from fractions import Fraction as Fr
import random

random.seed(20261205)


def rand_fr(lo, hi, den=10**6):
    lo, hi = Fr(lo), Fr(hi)
    return lo + (hi - lo) * Fr(random.randint(1, den - 1), den)


def check_parameter_lemma(trials=20000):
    """Section 4: for nu > 1 + delta and small t, all constraints hold and the gap is positive."""
    for _ in range(trials):
        delta = rand_fr(0, 1)
        if random.random() < 0.05:
            delta = Fr(random.choice([0, 1]))
        nu = 1 + delta + rand_fr(0, 3)
        U = 1 - delta
        bound = min(Fr(1, 4), (nu - 1 - delta) / (2 * (2 * nu + 1 - delta)))
        t = bound * rand_fr(0, 1)
        theta = 1 - t
        C = 1 + t / 2
        B = 1 - t / 2 - t * t
        A = 1 - t / 2 - 2 * t * t
        assert 0 < theta < A < B < 1
        assert C > 1 and B * C < 1 and B < C * theta < 1
        target = 1 - U * B - (1 - U) * theta
        # closed forms used in the memo
        assert A - theta == t / 2 - 2 * t * t
        assert target == t * (1 + delta) / 2 + (1 - delta) * t * t
        g0 = nu * (A - theta) - target
        assert g0 == t * ((nu - 1 - delta) / 2 - (2 * nu + 1 - delta) * t)
        assert g0 > 0
        eta = min(Fr(1, 2), g0 / (2 * nu * A))
        gU = nu * (A * (1 - eta) - theta) - target
        assert 0 < eta < 1 and gU >= g0 / 2 > 0
        gamma = min(gU, Fr(1, 2))
        tau = U * B + (1 - U) * theta - gamma / 2
        # the two inequalities that the structure `Parameters nu` asks of tau
        assert 1 - tau < nu * (A - theta)
        assert nu * (A * (1 - eta) - theta) - (1 - tau) >= gamma / 2 > 0
    return trials


def check_comparison(trials=400000):
    """Section 5: the lower and upper bounds cannot both hold under the two margin conditions."""
    tested = 0
    for _ in range(trials):
        nu = rand_fr(1, 4)
        theta = rand_fr(0, 1)
        x = rand_fr(0, 1)          # stands for A * (1 - eta)
        b = theta * rand_fr(0, 1)  # mean row weight, 0 <= b <= theta
        U = rand_fr(0, 1)
        if random.random() < 0.05:
            U = Fr(random.choice([0, 1]))
        s = rand_fr(0, 1)          # stands for B * (1 - label ratio), s >= 0
        ear = rand_fr(0, 1)        # arithmetic error, including U / w_*
        ean = rand_fr(0, 1)
        err = rand_fr(-Fr(1, 10), Fr(1, 10))
        coll = rand_fr(0, 6)
        gap_ok = ear + ean + err < nu * (x - theta) - (1 - U * s - (1 - U) * theta)
        coll_ok = 1 + ear + ean + err < coll
        if not (gap_ok and coll_ok):
            continue
        tested += 1
        lower = -1 + U * s + (1 - U) * b - ear
        upper = ean + err + max(-coll, -nu * (x - b))
        # a determinant value d with lower <= d <= upper would need lower <= upper
        assert lower > upper, (nu, theta, x, b, U, s, ear, ean, err, coll)
    return tested


def check_method_limit(trials=200000):
    """Section 7: over all admissible (theta, A, B, C), the needed exponent exceeds 1/B + delta."""
    tested = 0
    for _ in range(trials):
        B = rand_fr(0, 1)
        C = 1 + (1 / B - 1) * rand_fr(0, 1)      # 1 < C < 1/B
        lo = B / C                                # B < C * theta
        hi = min(B, 1 / C)                        # theta < A < B and C * theta < 1
        if lo >= hi:
            continue
        theta = lo + (hi - lo) * rand_fr(0, 1)
        A = theta + (B - theta) * rand_fr(0, 1)
        if not (0 < theta < A < B < 1 and B * C < 1 and B < C * theta < 1):
            continue
        delta = rand_fr(0, 1)
        U = 1 - delta
        needed = (1 - U * B - (1 - U) * theta) / (A - theta)
        assert needed > 1 / B + delta > 1 + delta
        tested += 1
    return tested


if __name__ == "__main__":
    print("parameter lemma: %d samples, all constraints hold" % check_parameter_lemma())
    print("comparison: %d samples satisfying the margins, no overlap of the bounds"
          % check_comparison())
    print("method limit: %d admissible samples, needed exponent > 1/B + delta > 1 + delta"
          % check_method_limit())
