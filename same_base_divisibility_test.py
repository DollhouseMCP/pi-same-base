#!/usr/bin/env python3
"""
Exact small-case test of the "same-base divisibility" lemma (Lemma C of the note
"Approximating pi by fractions p/10^n: candidate theorem and proof").

Requires:  pip install python-flint scipy numpy
Run:       python3 same_base_divisibility_test.py

WHAT IS TESTED
--------------
Setting (m = 2 coordinates, following Section 3 of OpenAI's preprint
"The irrationality exponent of pi is 2", 24 Sep 2026):

  columns  P = Y^h X1^a1 X2^a2          with  w0*h + w.a <= H
  rows     rho = (j, s, b)              with  0 <= j < K,  v0*s + (w.b)/theta < H
  cleared, scaled entry (an integer):

      binom(a, b) * [t^s] (1+t)^h * prod_i ( j*c_i*L + q_i * L*G(t) )^(a_i - b_i)

  where G(t) = sum_{1<=k<T} (-1)^(k+1) t^k / k,  L = lcm(1..T-1),
  q_i are the denominators and c_i are integer "centres"
  (ordinary integers stand in for 2*I*p_i; the lemma is purely algebraic).

Claim (Lemma C, finite form).  If q_i = g^(n_i) for ONE base g, then every
M x M minor N that uses all M rows satisfies  v_g(N) >= LB, where

  LB = min over admissible choices of M index triples (j, sigma, beta')  of
       sum_rows  n . (beta'_row - beta_row).

Two computable lower bounds for that minimum are used and the larger is reported:
  * assignment bound : the triples must be pairwise DISTINCT (min-cost matching,
                       with the order constraints coming from G(t) = t - t^2/2 + ...)
  * rank bound       : the triples must be LINEARLY INDEPENDENT as functionals
                       (greedy minimum-weight basis in a linear matroid)

The exact minimum of v_p over ALL full-row minors is read off the Smith normal
form of the whole (rows x columns) integer matrix: it equals the p-adic valuation
of the product of the invariant factors.

Expected output: with a common base the exact minimum equals the bound (or
exceeds it by one); with two different prime bases it is 0 or very small.
"""
import math
import random
from fractions import Fraction
from math import comb

import flint
import numpy as np
from scipy.optimize import linear_sum_assignment


class Setup:
    def __init__(self, K, w0, v0, theta, w, H):
        self.K, self.w0, self.v0, self.theta, self.w, self.H = K, w0, v0, theta, w, H
        R = range(H + 1)
        self.cols = [(h, a1, a2) for h in R for a1 in R for a2 in R
                     if w0 * h + w[0] * a1 + w[1] * a2 <= H]
        self.rows = [(j, s, b1, b2) for j in range(K) for s in R for b1 in R for b2 in R
                     if v0 * s + Fraction(w[0] * b1 + w[1] * b2) / theta < H]
        self.M = len(self.rows)
        self.SMAX = max(r[1] for r in self.rows)
        self.T = self.SMAX + 2                      # G keeps every power of t that can occur
        self.L = math.lcm(*range(1, self.T))
        self.LG = [0] + [(-1) ** (k + 1) * (self.L // k) for k in range(1, self.T)]
        # index triples (j, sigma, b) of "pure" functionals that are not identically zero
        self.funcs = [(j, sp, b1, b2) for j in range(K) for sp in R for b1 in R for b2 in R
                      if w0 * sp + w[0] * b1 + w[1] * b2 <= H]

    # ---- exact matrix -------------------------------------------------------
    def _pmul(self, a, b):
        deg = self.SMAX
        out = [0] * (deg + 1)
        for i, x in enumerate(a):
            if x:
                for j2, y in enumerate(b):
                    if i + j2 > deg:
                        break
                    out[i + j2] += x * y
        return out

    def build(self, q, c):
        A = [[0] * len(self.cols) for _ in self.rows]
        cache = {}
        for ri, (j, s, b1, b2) in enumerate(self.rows):
            for ci, (h, a1, a2) in enumerate(self.cols):
                if a1 < b1 or a2 < b2:
                    continue
                key = (j, h, a1 - b1, a2 - b2)
                if key not in cache:
                    poly = [comb(h, k) for k in range(self.SMAX + 1)]
                    for i, e in enumerate((a1 - b1, a2 - b2)):
                        base = [j * c[i] * self.L] + [q[i] * x for x in self.LG[1:self.SMAX + 1]]
                        for _ in range(e):
                            poly = self._pmul(poly, base)
                    cache[key] = poly
                A[ri][ci] = comb(a1, b1) * comb(a2, b2) * cache[key][s]
        return A

    # ---- lower bounds -------------------------------------------------------
    def lb_assignment(self, n):
        BIG = 10 ** 7
        C = np.full((self.M, len(self.funcs)), BIG, dtype=np.int64)
        for ri, (j, s, b1, b2) in enumerate(self.rows):
            for fi, (j2, sp, c1, c2) in enumerate(self.funcs):
                if j2 != j or c1 < b1 or c2 < b2:
                    continue
                k = (c1 - b1) + (c2 - b2)
                # G^k has t-order >= |k| and t-degree <= |k|*(T-1)
                if sp > s - k or s - sp > k * (self.T - 1):
                    continue
                C[ri, fi] = n[0] * (c1 - b1) + n[1] * (c2 - b2)
        r, f = linear_sum_assignment(C)
        tot = int(C[r, f].sum())
        return tot if tot < BIG else None

    def lb_rank(self, n, c):
        def vec(f):
            j, sp, b1, b2 = f
            out = []
            for (h, a1, a2) in self.cols:
                if h < sp or a1 < b1 or a2 < b2:
                    out.append(0)
                else:
                    x = comb(h, sp) * comb(a1, b1) * comb(a2, b2)
                    x *= (j * c[0] * self.L) ** (a1 - b1) if (a1 - b1) else 1
                    x *= (j * c[1] * self.L) ** (a2 - b2) if (a2 - b2) else 1
                    out.append(x)
            return out
        order = sorted(self.funcs, key=lambda f: n[0] * f[2] + n[1] * f[3])
        P = (1 << 61) - 1          # rank computed modulo a large prime
        basis, tot, cnt = {}, 0, 0
        for f in order:
            v = [x % P for x in vec(f)]
            for piv, bv in basis.items():
                if v[piv]:
                    fac = v[piv]
                    v = [(x - fac * y) % P for x, y in zip(v, bv)]
            piv = next((i for i, x in enumerate(v) if x), None)
            if piv is None:
                continue
            inv = pow(v[piv], P - 2, P)
            v = [(x * inv) % P for x in v]
            for k2 in list(basis):
                if basis[k2][piv]:
                    fac = basis[k2][piv]
                    basis[k2] = [(x - fac * y) % P for x, y in zip(basis[k2], v)]
            basis[piv] = v
            tot += n[0] * f[2] + n[1] * f[3]
            cnt += 1
            if cnt == self.M:
                break
        if cnt < self.M:
            return None
        return tot - sum(n[0] * r[2] + n[1] * r[3] for r in self.rows)

    def bound(self, n, c):
        return max(x for x in (self.lb_assignment(n), self.lb_rank(n, c), 0) if x is not None)


def val(N, p):
    N, v = abs(int(N)), 0
    while N % p == 0:
        N //= p
        v += 1
    return v


def exact_min_valuations(S, q, c, primes):
    """min over all full-row minors of v_p, via Smith normal form."""
    D = flint.fmpz_mat(S.build(q, c)).snf()
    diag = [int(D[i, i]) for i in range(S.M)]
    assert all(d != 0 for d in diag), "matrix is rank deficient"
    return {p: sum(val(d, p) for d in diag) for p in primes}


def centres(S, avoid, rng):
    ok = [x for x in range(100, 999) if all(x % b for b in avoid) and math.gcd(x, S.L) == 1]
    return [rng.choice(ok), rng.choice(ok)]


def main():
    g, g2 = 11, 13
    setups = [
        ("1", Setup(K=2, w0=2, v0=1, theta=Fraction(1, 3), w=(1, 2), H=8), [(1, 2), (2, 4), (3, 5)], 5),
        ("2", Setup(K=3, w0=3, v0=1, theta=Fraction(1, 4), w=(1, 2), H=9), [(1, 2), (2, 4)], 1),
    ]
    all_ok = True
    for name, S, nvecs, nseeds in setups:
        assert S.L % g and S.L % g2
        print(f"\nSetup {name}: K={S.K}, w0={S.w0}, v0={S.v0}, theta={S.theta}, w={S.w}, H={S.H}"
              f"  ->  {S.M} rows, {len(S.cols)} columns, L={S.L}")
        print("  seed  (n1,n2)   same base 11: exact min v_11 | bound | ok    mixed 11,13: min v_11, v_13")
        for seed in range(nseeds):
            rng = random.Random(100 + seed)
            for n in nvecs:
                c = centres(S, (g, g2), rng)
                same = exact_min_valuations(S, [g ** n[0], g ** n[1]], c, (g,))[g]
                mixed = exact_min_valuations(S, [g ** n[0], g2 ** n[1]], c, (g, g2))
                lb = S.bound(n, c)
                ok = same >= lb
                all_ok = all_ok and ok  # line reconstructed: unreadable through the browser tool
                print(f"  {seed:>4}  {str(n):<8}  {same:>28} | {lb:>5} | {str(ok):<5} "
                      f"{mixed[g]:>22}, {mixed[g2]}")
    print("\nALL BOUNDS HOLD" if all_ok else "\nA BOUND FAILED  <-- this would refute the lemma as stated")


if __name__ == "__main__":
    main()
