#!/usr/bin/env python3
"""
Independent check of Lemma C in HANDOFF.md (same-base divisibility), written for
Phase 1 by the local session.  It shares no code with same_base_divisibility_test.py
and differs from it on purpose:

  * the matrix is the paper's own: Gaussian centres 2*I*p_i with p_i = round(pi*q_i),
    weights w_i = ceil(log q_i), truncations T_i = ceil(F0*w_i/v0), and the paper's
    clearing factor D_H = prod_i lcm(1..T_i-1)^floor(H/w_i);
  * bases include the composite bases 10 and 143, and m = 1, 2 and 3 coordinates;
  * it tests the PROOF, not only its conclusion.

A trap found while writing it: Lemma C only claims v_g(N) >= e_0, and N carries the
factor D_H^M.  When g shares a prime with D_H (bases 2, 3, 6, 10 with the paper's
usual truncations), D_H^M alone supplies far more than e_0 at toy sizes and the check
passes trivially.  Test B therefore uses parameters with gcd(g, D_H) = 1, and keeps
one masked case (B7) to show the effect.  The proof itself needs no such coprimality.

Three tests.

  A. Factorization (Steps 1-4).  The scaled matrix S, computed directly from the
     paper's definition of the entries by power-series arithmetic, must equal
     diag(q^-beta) * u * diag(q^b) * Phi entry by entry, with u and Phi built from
     their definitions in HANDOFF.md.  Also checks that D_H * S is a Gaussian-integer
     matrix and that D_H * u is an integer matrix.

  B. Divisibility of real minors (Steps 5-6).  For random full-row minors, the exact
     Gaussian-integer determinant N of D_H * S must satisfy  v_g(N) >= e_count, where
     e_count = (sum of the M smallest values of n.b over admissible index triples)
               - sum over rows of n.beta
     is the finite form of the counting argument.  A sharper assignment bound is
     reported for comparison.  The literal inequality of Lemma C,
     log|N| >= M*H*(A'(1-eta'_H) - bbar - 1/w_*), is checked on a grid of A'.

  C. Brute-force Cauchy-Binet on a tiny case (Step 4).  Every M-subset T of index
     triples is enumerated; the sum of the T-terms must equal N exactly; each
     D_H^M * det(u_T) must be an integer; each nonzero term must have a
     coordinatewise nonnegative exponent vector; and v_g(N) >= min_T e(T).

Requires scipy and numpy (assignment bound only).
Run:  python3 independent_lemma_c_test.py
"""
import itertools
import math
import random
import sys
import time
from fractions import Fraction as Fr
from math import comb

import numpy as np
from scipy.optimize import linear_sum_assignment

PI = Fr(314159265358979323846264338327950288419716939937510582097494459, 10 ** 62)


# ---------------------------------------------------------------- Gaussian numbers
def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def gsub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def gscale(a, c):
    return (a[0] * c, a[1] * c)


def gdiv_exact(x, d):
    den = d[0] * d[0] + d[1] * d[1]
    re = x[0] * d[0] + x[1] * d[1]
    im = x[1] * d[0] - x[0] * d[1]
    assert re % den == 0 and im % den == 0, "inexact Gaussian division"
    return (re // den, im // den)


def gpow_int(c, e):
    """c**e for a Gaussian integer c, with 0**0 = 1."""
    out = (1, 0)
    for _ in range(e):
        out = gmul(out, c)
    return out


def gdet_bareiss(A):
    """Exact determinant of a square matrix of Gaussian integers (int pairs)."""
    n = len(A)
    A = [row[:] for row in A]
    sign, prev = 1, (1, 0)
    for k in range(n - 1):
        if A[k][k] == (0, 0):
            for i in range(k + 1, n):
                if A[i][k] != (0, 0):
                    A[k], A[i] = A[i], A[k]
                    sign = -sign
                    break
            else:
                return (0, 0)
        akk = A[k][k]
        rowk = A[k]
        for i in range(k + 1, n):
            rowi = A[i]
            aik = rowi[k]
            for j in range(k + 1, n):
                rowi[j] = gdiv_exact(gsub(gmul(rowi[j], akk), gmul(aik, rowk[j])), prev)
        prev = akk
    d = A[n - 1][n - 1]
    return (sign * d[0], sign * d[1])


def fdet(A):
    """Exact determinant of a square matrix of Fractions."""
    n = len(A)
    A = [row[:] for row in A]
    det = Fr(1)
    for k in range(n):
        piv = next((i for i in range(k, n) if A[i][k] != 0), None)
        if piv is None:
            return Fr(0)
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            det = -det
        det *= A[k][k]
        inv = 1 / A[k][k]
        for i in range(k + 1, n):
            if A[i][k] != 0:
                f = A[i][k] * inv
                A[i] = [x - f * y for x, y in zip(A[i], A[k])]
    return det


def val_base(z, g):
    """Largest e with g^e dividing the Gaussian integer z in Z[i]."""
    re, im = abs(z[0]), abs(z[1])
    assert (re, im) != (0, 0)
    e = 0
    while re % g == 0 and im % g == 0:
        re //= g
        im //= g
        e += 1
    return e


def dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def mbinom(a, b):
    out = 1
    for x, y in zip(a, b):
        out *= comb(x, y)
    return out


# ---------------------------------------------------------------- one parameter set
class Case:
    def __init__(self, name, bases, n, K, w0, v0, theta, F0, H):
        self.name, self.bases, self.n = name, bases, n
        self.m = m = len(n)
        self.K = K
        self.w0, self.v0, self.theta, self.F0, self.H = Fr(w0), Fr(v0), Fr(theta), Fr(F0), Fr(H)
        self.q = [bases[i] ** n[i] for i in range(m)]
        self.p = [round(PI * qi) for qi in self.q]
        self.w = [math.ceil(math.log(qi)) for qi in self.q]
        self.wstar = min(self.w)
        H = self.H
        self.hmax = math.floor(H / self.w0)
        self.amax = [math.floor(H / wi) for wi in self.w]
        boxes = list(itertools.product(*[range(x + 1) for x in self.amax]))
        self.cols = [(h, a) for h in range(self.hmax + 1) for a in boxes
                     if self.w0 * h + dot(self.w, a) <= H]
        self.rows = [(j, s, b) for j in range(K) for s in range(math.floor(H / self.v0) + 1)
                     for b in boxes if self.v0 * s + Fr(dot(self.w, b)) / self.theta < H]
        self.M = len(self.rows)
        self.smax = max(r[1] for r in self.rows)
        self.T = [math.ceil(self.F0 * wi / self.v0) for wi in self.w]
        self.L = [math.lcm(*range(1, Ti)) for Ti in self.T]
        self.DH = math.prod(Li ** ai for Li, ai in zip(self.L, self.amax))
        # the index set of Step 4 and its admissible part (fact (b))
        self.triples = [(j, sg, b) for j in range(K) for sg in range(self.hmax + 1) for b in boxes]
        self.admissible = [t for t in self.triples if self.w0 * t[1] + dot(self.w, t[2]) <= H]
        self.c = [(0, 2 * pi_) for pi_ in self.p]          # c_i = 2*I*p_i
        self._build_series()

    # truncated power series in t, coefficients Gaussian rationals as (Fr, Fr) pairs
    def _smul(self, a, b):
        d = self.smax
        out = [(Fr(0), Fr(0))] * (d + 1)
        for i, x in enumerate(a):
            if x == (0, 0):
                continue
            for k in range(0, d - i + 1):
                y = b[k]
                if y != (0, 0):
                    out[i + k] = gadd(out[i + k], gmul(x, y))
        return out

    def _build_series(self):
        d = self.smax
        one = [(Fr(1), Fr(0))] + [(Fr(0), Fr(0))] * d
        self.G = []
        for i in range(self.m):
            g = [(Fr(0), Fr(0))] * (d + 1)
            for k in range(1, min(self.T[i], d + 1)):
                g[k] = (Fr((-1) ** (k + 1), k), Fr(0))
            self.G.append(g)
        # (j*r_i + G_i(t))^e with r_i = 2*I*p_i/q_i   (paper's substitution)
        self.pw = {}
        for i in range(self.m):
            for j in range(self.K):
                base = self.G[i][:]
                base[0] = (Fr(0), Fr(2 * j * self.p[i], self.q[i]))
                cur = one
                for e in range(self.amax[i] + 1):
                    self.pw[(i, j, e)] = cur
                    cur = self._smul(cur, base)
        # gamma_k(t) = prod_i G_i(t)^{k_i}
        gp = {}
        for i in range(self.m):
            cur = one
            for e in range(self.amax[i] + 1):
                gp[(i, e)] = cur
                cur = self._smul(cur, self.G[i])
        self.gamma = {}
        for k in itertools.product(*[range(x + 1) for x in self.amax]):
            cur = one
            for i in range(self.m):
                cur = self._smul(cur, gp[(i, k[i])])
            self.gamma[k] = [x[0] for x in cur]             # real rationals
        self._ser_cache = {}

    def _entry_series(self, j, h, e):
        key = (j, h, e)
        if key not in self._ser_cache:
            cur = [(Fr(comb(h, k)), Fr(0)) for k in range(self.smax + 1)]   # (1+t)^h
            for i in range(self.m):
                cur = self._smul(cur, self.pw[(i, j, e[i])])
            self._ser_cache[key] = cur
        return self._ser_cache[key]

    def qpow(self, a):
        return math.prod(qi ** ai for qi, ai in zip(self.q, a))

    def scaled_entry(self, row, col):
        """q^alpha * q^-beta * [t^s u^beta] P(1+t, j r + G(t) + u), straight from the paper."""
        j, s, beta = row
        h, alpha = col
        if any(x < y for x, y in zip(alpha, beta)):
            return (Fr(0), Fr(0))
        e = tuple(x - y for x, y in zip(alpha, beta))
        coef = self._entry_series(j, h, e)[s]
        return gscale(coef, Fr(self.qpow(alpha), self.qpow(beta)) * mbinom(alpha, beta))

    def scaled_matrix(self):
        return [[self.scaled_entry(r, c) for c in self.cols] for r in self.rows]

    # definitions from HANDOFF.md, Step 2 and Step 4
    def phi(self, t, col):
        j, sg, b = t
        h, alpha = col
        if sg > h or any(x > y for x, y in zip(b, alpha)):
            return (0, 0)
        out = (comb(h, sg) * mbinom(alpha, b), 0)
        for i in range(self.m):
            out = gmul(out, gpow_int(gscale(self.c[i], j), alpha[i] - b[i]))
        return out

    def u(self, row, t):
        j, s, beta = row
        jt, sg, b = t
        if jt != j or sg > s or any(x < y for x, y in zip(b, beta)):
            return Fr(0)
        k = tuple(x - y for x, y in zip(b, beta))
        return mbinom(b, beta) * self.gamma[k][s - sg]


# ---------------------------------------------------------------- Test A
def test_factorization(C):
    S = C.scaled_matrix()
    # sparse u and Phi
    urows = []
    for r in C.rows:
        urows.append([(ti, C.u(r, t)) for ti, t in enumerate(C.triples) if C.u(r, t) != 0])
    phirows = []
    for t in C.triples:
        phirows.append([(ci, C.phi(t, c)) for ci, c in enumerate(C.cols) if C.phi(t, c) != (0, 0)])
    ok_identity = True
    for ri, r in enumerate(C.rows):
        acc = [(Fr(0), Fr(0))] * len(C.cols)
        qb = C.qpow(r[2])
        for ti, uval in urows[ri]:
            scal = uval * Fr(C.qpow(C.triples[ti][2]), qb)
            for ci, pv in phirows[ti]:
                acc[ci] = gadd(acc[ci], gscale(pv, scal))
        if acc != S[ri]:
            ok_identity = False
            break
    # integrality claims
    ok_int_S = all((x[0] * C.DH).denominator == 1 and (x[1] * C.DH).denominator == 1
                   for row in S for x in row)
    ok_int_u = all((uval * C.DH).denominator == 1 for row in urows for _, uval in row)
    # fact (b): Phi rows of inadmissible triples vanish identically
    adm = set(C.admissible)
    ok_fact_b = all(len(phirows[ti]) == 0 for ti, t in enumerate(C.triples) if t not in adm)
    N = [[(int(x[0] * C.DH), int(x[1] * C.DH)) for x in row] for row in S]
    return S, N, ok_identity, ok_int_S, ok_int_u, ok_fact_b


# ---------------------------------------------------------------- bounds
def e_count(C):
    costs = sorted(dot(C.n, t[2]) for t in C.admissible)
    if len(costs) < C.M:
        return None
    return sum(costs[:C.M]) - sum(dot(C.n, r[2]) for r in C.rows)


def e_assign(C):
    BIG = 10 ** 9
    cost = np.full((C.M, len(C.admissible)), BIG, dtype=np.int64)
    for ri, r in enumerate(C.rows):
        for ti, t in enumerate(C.admissible):
            if C.u(r, t) != 0:
                cost[ri, ti] = dot(C.n, t[2]) - dot(C.n, r[2])
    rr, cc = linear_sum_assignment(cost)
    tot = int(cost[rr, cc].sum())
    return tot if tot < BIG else None


def lemma_c_literal_rhs(C):
    """max over a grid of A' of  M*H*(A'(1-eta'_H) - bbar - 1/w_*)  (natural-log units)."""
    M, H = C.M, C.H
    bbar = Fr(sum(dot(C.w, r[2]) for r in C.rows)) / (M * H)
    boxes = [t[2] for t in C.triples if t[0] == 0 and t[1] == 0]
    best = None
    for num in range(1, 200):
        Ap = Fr(num, 200)
        cnt = C.K * (C.hmax + 1) * sum(1 for b in boxes if dot(C.w, b) <= Ap * H)
        rhs = float(M * H * (Ap * (1 - Fr(cnt, M)) - bbar - Fr(1, C.wstar)))
        best = rhs if best is None else max(best, rhs)
    return best


# ---------------------------------------------------------------- Test B
def test_minors(C, N, nsamples, rng, same_base):
    ncols = len(C.cols)
    g = C.bases[0]
    vals, logs, tries = [], [], 0
    while len(vals) < nsamples and tries < 6 * nsamples:
        tries += 1
        sel = sorted(rng.sample(range(ncols), C.M))
        det = gdet_bareiss([[row[c] for c in sel] for row in N])
        if det == (0, 0):
            continue
        if same_base:
            vals.append(val_base(det, g))
        else:
            vals.append(tuple(val_base(det, b) for b in sorted(set(C.bases))))
        logs.append(0.5 * math.log(det[0] * det[0] + det[1] * det[1]))
    return vals, logs, tries


# ---------------------------------------------------------------- Test C
def test_cauchy_binet(C, N, rng, max_minors=9):
    g = C.bases[0]
    adm = C.admissible
    U = [[C.u(r, t) for t in adm] for r in C.rows]
    P = [[C.phi(t, c) for c in C.cols] for t in adm]
    sumbeta = [sum(r[2][i] for r in C.rows) for i in range(C.m)]
    results = []
    # det(u restricted to T) does not depend on the minor: compute it once per T
    zero_col = [all(U[ri][ti] == 0 for ri in range(C.M)) for ti in range(len(adm))]
    live = []
    for T in itertools.combinations(range(len(adm)), C.M):
        if any(zero_col[ti] for ti in T):
            continue
        du = fdet([[U[ri][ti] for ti in T] for ri in range(C.M)])
        if du != 0:
            live.append((T, du * C.DH ** C.M))
    selections = list(itertools.combinations(range(len(C.cols)), C.M))
    if len(selections) > max_minors:
        selections = rng.sample(selections, max_minors)
    for sel in selections:
        target = gdet_bareiss([[row[c] for c in sel] for row in N])
        total = (0, 0)
        min_e, nonzero, all_int, all_nonneg = None, 0, True, True
        for T, cleared in live:
            if cleared.denominator != 1:
                all_int = False
            dphi = gdet_bareiss([[P[ti][c] for c in sel] for ti in T])
            if dphi == (0, 0):
                continue
            nonzero += 1
            expo = [sum(adm[ti][2][i] for ti in T) - sumbeta[i] for i in range(C.m)]
            if min(expo) < 0:
                all_nonneg = False
            qfac = math.prod(C.q[i] ** expo[i] for i in range(C.m))
            total = gadd(total, gscale(dphi, int(cleared) * qfac))
            e = dot(C.n, expo)
            min_e = e if min_e is None else min(min_e, e)
        v = val_base(target, g) if target != (0, 0) else None
        results.append((total == target, target != (0, 0), v, min_e, nonzero, all_int, all_nonneg))
    return results


# ---------------------------------------------------------------- driver
def main():
    rng = random.Random(20261202)
    all_ok = True
    t0 = time.time()

    # The lemma only claims v_g(N) >= e_0.  If g shares a prime with the clearing factor
    # D_H, then D_H^M alone supplies a large power of g and the claim holds trivially,
    # so a toy test says nothing.  B1-B6 therefore use parameters with gcd(g, D_H) = 1:
    # bases whose primes exceed every T_i, or (for base 10) truncations T_i <= 2, where
    # D_H = 1.  B7 is kept to show the masking effect.
    same = [
        Case("B1 base 11, m=2", (11, 11), (1, 2), K=2, w0=12, v0=4, theta=Fr(1, 3), F0=7, H=28),
        Case("B2 base 13, m=3", (13, 13, 13), (1, 2, 3), K=2, w0=12, v0=4, theta=Fr(1, 2), F0=5, H=24),
        Case("B3 base 143, m=2", (143, 143), (1, 2), K=2, w0=12, v0=8, theta=Fr(1, 2), F0=5, H=40),
        Case("B4 base 23, m=1", (23,), (2,), K=2, w0=6, v0=4, theta=Fr(1, 4), F0=9, H=60),
        Case("B5 base 221, m=2", (221, 221), (1, 2), K=2, w0=12, v0=8, theta=Fr(1, 2), F0=5, H=40),
        Case("B6 base 221, m=2", (221, 221), (1, 2), K=2, w0=12, v0=8, theta=Fr(1, 2), F0=5, H=48),
        Case("B7 base 10 MASKED", (10, 10), (1, 2), K=2, w0=2, v0=3, theta=Fr(1, 2), F0=5, H=20),
    ]
    # Base 10 with D_H = 1 needs T_i <= 2, i.e. G_i(t) = t.  Every such parameter set
    # tried (several hundred) gave a matrix without full row rank, so there is no
    # nonzero minor and nothing to test.  Base 10, 2 and 6 are therefore covered by
    # Test A (the factorization, which is base-independent algebra) and Test C only.
    a_only = [
        Case("A1 base 10, m=3", (10, 10, 10), (1, 2, 3), K=2, w0=3, v0=2, theta=Fr(1, 2), F0=5, H=18),
        Case("A2 base 10, m=1", (10,), (2,), K=2, w0=1, v0=2, theta=Fr(2, 5), F0=6, H=30),
        Case("A3 base 2,  m=3", (2, 2, 2), (3, 5, 8), K=2, w0=2, v0=3, theta=Fr(1, 2), F0=5, H=14),
        Case("A4 base 6,  m=2", (6, 6), (1, 3), K=3, w0=3, v0=2, theta=Fr(1, 3), F0=7, H=16),
        Case("A5 base 10, G=t", (10, 10), (1, 2), K=2, w0=60, v0=20, theta=Fr(1, 3), F0=7, H=60),
    ]
    mixed = [
        Case("X1 bases 11,13", (11, 13), (1, 2), K=2, w0=12, v0=4, theta=Fr(1, 3), F0=7, H=28),
        Case("X2 bases 13,17,19", (13, 17, 19), (1, 2, 3), K=2, w0=12, v0=4, theta=Fr(1, 2), F0=5, H=24),
    ]

    print("TEST A  factorization S = diag(q^-beta) u diag(q^b) Phi, and integrality")
    print("TEST B  v_g(N) for random full-row minors against the counting bound\n")
    hdr = (f"{'case':<18}{'q':<15}{'w':<10}{'rows':>5}{'cols':>5}{'|T|':>6}"
           f"  {'A:ident':<8}{'DH*S int':<9}{'DH*u int':<9}{'fact b':<7}"
           f"{'minors':>7}{'min v_g':>8}{'max v_g':>8}{'e_count':>8}{'e_assign':>9}  ok")
    print(hdr)
    for C in same:
        S, N, okid, okS, oku, okb = test_factorization(C)
        vals, logs, tries = test_minors(C, N, 10, rng, True)
        ec, ea = e_count(C), e_assign(C)
        rhs = lemma_c_literal_rhs(C)
        masked = math.gcd(C.bases[0], C.DH) != 1
        if not vals:
            all_ok = False
            print(f"{C.name:<18}no nonzero full-row minor found in {tries} tries: nothing tested")
            continue
        ok = okid and okS and oku and okb and min(vals) >= ec
        ok_literal = all(l >= rhs for l in logs)
        ok = ok and ok_literal and (ea is None or min(vals) >= ea)
        all_ok &= ok
        vDH = 0
        if masked:
            d = C.DH ** C.M
            while d % C.bases[0] == 0:
                d //= C.bases[0]
                vDH += 1
        print(f"{C.name:<18}{str(tuple(C.q)):<15}{str(tuple(C.w)):<10}{C.M:>5}{len(C.cols):>5}"
              f"{len(C.triples):>6}  {str(okid):<8}{str(okS):<9}{str(oku):<9}{str(okb):<7}"
              f"{len(vals):>7}{min(vals):>8}{max(vals):>8}"
              f"{ec:>8}{str(ea):>9}  {ok}")
        print(f"{'':<18}literal Lemma C: min log|N| = {min(logs):.1f} >= best RHS over A' = {rhs:.1f} : {ok_literal};"
              f"  T_i = {tuple(C.T)};  v_g(D_H^M) = {vDH}"
              + ("   <-- masked: D_H^M alone supplies this, the check is trivial here" if masked else ""))
    print("\nTEST A only (bases sharing primes with D_H, where Test B would be trivial)")
    for C in a_only:
        S, N, okid, okS, oku, okb = test_factorization(C)
        all_ok &= okid and okS and oku and okb
        print(f"{C.name:<18}{str(tuple(C.q)):<15}{str(tuple(C.w)):<10}{C.M:>5}{len(C.cols):>5}"
              f"{len(C.triples):>6}  {str(okid):<8}{str(okS):<9}{str(oku):<9}{str(okb):<7}")

    print("\nCONTROL  a different base in each coordinate (all coprime to D_H): the same-base"
          "\n         bound does not apply, and no comparable common power should appear")
    for C in mixed:
        S, N, okid, okS, oku, okb = test_factorization(C)
        vals, logs, tries = test_minors(C, N, 6, rng, False)
        all_ok &= okid and okS and oku and okb and len(vals) > 0
        bases = sorted(set(C.bases))
        mins = [min(v[i] for v in vals) for i in range(len(bases))] if vals else []
        print(f"{C.name:<18}{str(tuple(C.q)):<18}rows {C.M}, cols {len(C.cols)}; identity {okid}; "
              f"{len(vals)} minors; min valuations at bases {bases}: {mins}; "
              f"a single base with these exponents would force {e_count(C)}")

    print("\nTEST C  brute-force Cauchy-Binet on tiny cases (every index set T enumerated)")
    tiny = [
        Case("C1 base 3 tiny", (3, 3), (1, 2), K=2, w0=2, v0=2, theta=Fr(1, 2), F0=5, H=5),
        Case("C2 base 2 tiny", (2, 2), (2, 3), K=2, w0=2, v0=2, theta=Fr(1, 2), F0=5, H=5),
        Case("C3 base 10 tiny", (10,), (1,), K=2, w0=1, v0=2, theta=Fr(1, 2), F0=5, H=5),
        # bases coprime to D_H, so that v_g(N) can be compared with min_T e(T) exactly
        Case("C4 base 11 tiny", (11, 11), (1, 2), K=2, w0=6, v0=3, theta=Fr(1, 2), F0=5, H=9),
        Case("C5 base 13 tiny", (13,), (2,), K=2, w0=12, v0=6, theta=Fr(1, 3), F0=7, H=18),
        Case("C6 base 7 tiny", (7, 7), (1, 2), K=2, w0=8, v0=3, theta=Fr(1, 2), F0=5, H=6),
        Case("C7 base 13 tiny", (13,), (1,), K=2, w0=8, v0=6, theta=Fr(1, 3), F0=7, H=14),
    ]
    for C in tiny:
        S, N, okid, okS, oku, okb = test_factorization(C)
        res = test_cauchy_binet(C, N, rng)
        nz = [r for r in res if r[1]]
        sums_ok = all(r[0] for r in res)
        ints_ok = all(r[5] for r in res)
        nonneg_ok = all(r[6] for r in res)
        div_ok = all(r[2] >= r[3] for r in nz)
        tight = sum(1 for r in nz if r[2] == r[3])
        ok = okid and sums_ok and ints_ok and nonneg_ok and div_ok and len(nz) > 0
        all_ok &= ok
        print(f"{C.name:<17}q={tuple(C.q)} w={tuple(C.w)} rows {C.M}, cols {len(C.cols)}, "
              f"admissible triples {len(C.admissible)}; minors {len(res)} ({len(nz)} nonzero)")
        print(f"{'':<17}sum over T equals N: {sums_ok}; D_H^M det(u_T) integral: {ints_ok}; "
              f"exponents >= 0: {nonneg_ok}; v_g(N) >= min_T e(T): {div_ok} "
              f"(equal in {tight} of {len(nz)}); (v_g, min e) = {[(r[2], r[3]) for r in nz][:9]}")

    print(f"\n{'ALL CHECKS PASSED' if all_ok else 'A CHECK FAILED'}   ({time.time() - t0:.0f} s)")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
