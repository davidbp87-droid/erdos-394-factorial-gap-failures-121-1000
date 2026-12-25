#!/usr/bin/env python3
"""Independent verifier for Erdős #394 factorial-gap failure certificates.

Certificate (n, j, S) claims S_{j-1}(n) = S_j(n) = S, where
S_j(n) = least s >= 0 such that (j+s)! divides (n+1)(n+2)...(n+s).
This is recomputed from prime exponents.  The verifier also checks the
corresponding t-values directly: with k = n-j+1,
t_k(n!) = j+S and t_{k-1}(n!) = j+1+S, so t_k = t_{k-1}-1 and the
factorial-gap inequality t_k < t_{k-1}-1 fails at k.
"""
import sys

MAXV = 2100000
spf = [0]*(MAXV+1)
primes = []
for i in range(2, MAXV+1):
    if spf[i] == 0:
        spf[i] = i; primes.append(i)
    for p in primes:
        if p > spf[i] or i*p > MAXV: break
        spf[i*p] = p
spf[1] = 1

def vp_fact(p, m):
    e = 0
    while m:
        m //= p; e += m
    return e

def S_value(n, j, cap):
    """Least s<=cap with (j+s)! | (n+1)...(n+s), or None."""
    deficit = {}
    bad = 0
    for p in primes:
        if p > j: break
        e = vp_fact(p, j)
        if e:
            deficit[p] = e; bad += 1
    if bad == 0:
        return 0
    for s in range(1, cap+1):
        for m, sign in ((j+s, 1), (n+s, -1)):
            x = m
            while x > 1:
                p = spf[x]; e = 0
                while x % p == 0:
                    x //= p; e += 1
                before = deficit.get(p, 0) > 0
                deficit[p] = deficit.get(p, 0) + sign*e
                bad += (deficit[p] > 0) - before
        if bad == 0:
            return s
    return None

def divides_factorial(n, m, length):
    """True iff n! divides m(m+1)...(m+length-1), by prime exponents."""
    for p in primes:
        if p > n: break
        need = vp_fact(p, n)
        have = 0
        x = m
        # count multiples of p^e in interval
        pe = p
        while pe <= m+length-1:
            have += (m+length-1)//pe - (m-1)//pe
            if pe > (m+length-1)//p: break
            pe *= p
        if have < need:
            return False
    return True

def check_cert(n, j, S):
    if S_value(n, j-1, S) != S: return False
    if S_value(n, j, S) != S: return False
    k = n-j+1
    if not (2 <= k < n): return False
    # t_k = j+S: works, and no smaller m works
    if not divides_factorial(n, j+S, k): return False
    for m in range(1, j):
        if divides_factorial(n, m, k): return False
    # m in [j, j+S) correspond to s=m-j < S for S_{j-1}; already excluded
    # t_{k-1} = j+1+S: works, and no smaller m works
    if not divides_factorial(n, j+1+S, k-1): return False
    for m in range(1, j+1):
        if divides_factorial(n, m, k-1): return False
    # m in [j+1, j+1+S) correspond to s=m-j-1 < S for S_j; already excluded
    return True

def main():
    certs = []
    for line in open('certificates.txt'):
        if line.startswith('#') or not line.strip(): continue
        certs.append(tuple(map(int, line.split())))
    unresolved = []
    for line in open('unresolved.txt'):
        if line.startswith('#') or not line.strip(): continue
        unresolved.append(tuple(map(int, line.split())))
    assert len(certs) == 835, len(certs)
    assert len(unresolved) == 45, len(unresolved)
    ns = sorted([c[0] for c in certs] + [u[0] for u in unresolved])
    assert ns == list(range(121, 1001)), "range coverage"
    # negative controls: tampered certificates must be rejected
    for n, j, S in certs[:5]:
        assert not check_cert(n, j, S+1), ("tamper S accepted", n)
        assert not check_cert(n+1, j, S) or (n+1, j, S) in certs
    print("negative controls: OK", flush=True)
    for i, (n, j, S) in enumerate(certs):
        assert check_cert(n, j, S), f"certificate failed n={n} j={j} S={S}"
        if (i+1) % 100 == 0:
            print(f"verified {i+1}/{len(certs)}", flush=True)
    print(f"RESULT: ALL {len(certs)} CERTIFICATES VERIFIED; {len(unresolved)} unresolved")
if __name__ == '__main__':
    main()
