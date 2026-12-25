# Erdős Problem #394 (factorial-gap variant) — failure certificates for 835 values of n in [121, 1000]

**Author:** David Balsa <davidbp87@gmail.com> · **Date:** 2026-12-25
**Outcome class:** PARTIAL (finite advance). This does not solve Erdős
Problem #394 or its factorial-gap variant. No prize is attached to this
variant as far as we found, and nothing here would be prize-eligible:
whether the property below holds for infinitely many n remains open,
and 45 values in the range are left unresolved.

## Problem

For positive integers k, N let t_k(N) be the least m ≥ 1 such that
N divides m(m+1)…(m+k−1). Erdős and Hall (1978) asked whether there
are infinitely many n such that

  t_k(n!) < t_{k−1}(n!) − 1   for every 2 ≤ k < n.        (*)

Call such n *good* and all other n *failures*.

## Exact result

For **835 of the 880 integers n with 121 ≤ n ≤ 1000**, n is a failure,
certified explicitly in `certificates.txt`. The remaining **45 values**
(listed in `unresolved.txt`) are **not decided here**: for each of them
the search below reached j ≤ 17 with S_j(n) > 5,000,000 (notation
below) without finding a failure, and we do not claim they are good.

Together with the previously published complete list for n ≤ 120
(good exactly for n = 3, 4, 5, 7, 9, 10, 11, 12, 13, 43), this gives
certified failure data to n ≤ 1000, with the 45 exceptions above.
**Correction (25 Dec 2026, reviewer):** Zenodo record 25603221 already
gives failures for n ≤ 3000 apart from 15 values, so this package
does **not** extend the known certified failure data; it is subsumed
by that record and stands only as an independent set of certificates
for 121 ≤ n ≤ 1000.

## Method and certificates

For j ≥ 1 define S_j(n) = least s ≥ 0 such that
(j+s)! divides (n+1)(n+2)…(n+s).  A certificate is a triple (n, j, S)
with S_{j−1}(n) = S_j(n) = S.  Then, with k = n−j+1,

  t_k(n!) = j+S,   t_{k−1}(n!) = j+1+S,

so t_k(n!) = t_{k−1}(n!) − 1 and (*) fails at k.  Indeed, for
m = j+s′ the length-k product is (j+s′)…(n+s′) = (n+s′)!/(j+s′−1)!,
which is divisible by n! iff (j−1+s′)! divides (n+1)…(n+s′); hence the least
such m ≥ j is j+S_{j−1}(n) = j+S, and the verifier checks m < j
directly.  Similarly m = j+1+s′ gives a length-(k−1) product
divisible by n! iff (j+s′)! divides (n+1)…(n+s′), so the least
such m ≥ j+1 is j+1+S_j(n) = j+1+S, and m ≤ j is checked directly.

`search394.c` computes S_j(n) for j = 1, 2, … by tracking, for each
prime p, the deficit v_p((j+s)!) − Σ_{i≤s} v_p(n+i) as s increases,
stopping at the first s with no positive deficit, with cap
s ≤ 200,000 in the first pass (`search-121-1000.log`) and
s ≤ 5,000,000 for the initially unresolved values
(`search-unresolved-5e6.log`, which resolved n = 495 and n = 693).
It reports a failure at the first j with S_j(n) ≤ S_{j−1}(n)
(in every case found, equality holds).

## Novelty check (2026-12-25)

Checked before computing, and again before packaging:
Erdős Problem a Day submission aazetw (verified, reviewed
2026-12-24) and Zenodo/OpenAlex record for Bitmatico (2026-12-23,
DOI 10.5281/zenodo.25569131) give the complete list for n ≤ 120 and
no values beyond; Martini's Lean work (Palomar
PALOMAR-2026-12-23-000084, 2026-12-23) covers n ≤ 17, the tail
formula and failure density ≥ 29/240; Strach (Zenodo 25571709,
2026-12-23) gives failure density > 0.4922 by residue counting and
recomputes n = 43.  No extension of the explicit list beyond n = 120
was found in these sources or in web search on 2026-12-25.  This is a
bounded search, not a proof of absence. **Correction:** that search
missed Zenodo record 25603221, which already gives failures for
n ≤ 3000 apart from 15 values; the novelty/extension claim is
withdrawn.  The main #394 average-order
questions are separate; a claimed proof of those (Star Fleet Math,
December 2026) does not address the factorial-gap variant, which
remains open in all sources checked.

## Verification

`verify394.py` (Python 3, standard library only) is an independent
implementation: it recomputes S_{j−1}(n) and S_j(n) from prime
exponents for every certificate, checks the two t-values directly
(divisibility and minimality, including m < j by direct exponent
checks), checks that certificates plus unresolved list cover
121..1000 exactly, and runs negative controls (tampered S and n are
rejected).  See `verification.log`.

Clean-copy test: copy this directory elsewhere, run
`python3 verify394.py` (a few minutes), and optionally rebuild the
search with `gcc -O2 -o search394 search394.c` and rerun
`./search394 121 1000 200000` to reproduce `search-121-1000.log`
(the 5,000,000 cap rerun needs MAXV raised to 6000000 in the source,
as noted in the log header of the batch record).

## Caveats

- 45 values in [121, 1000] are unresolved; no claim is made about them.
- No new good n is found; the largest known good n remains 43.
- Finite data only; nothing about infinitude or density beyond the
  cited prior work.
