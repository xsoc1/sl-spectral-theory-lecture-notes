"""Certify the Gram condition numbers in §18.4 of the second edition.

Run with Python 3.10+ (standard library).  Integrals, Schur complements,
bisection endpoints and the condition-number bounds are all rational.
Only the displayed endpoints are converted to decimal, rounding outwards.
"""

from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction as Q
from math import comb


def polynomial(j, integrated):
    """Column j, zero-based, before scaling; also return its scale squared."""
    if j < 2:
        return {j: Q(1)}, Q(1)
    if not integrated:
        n = j + 2
        m = n // 2
        return {n: Q(1), n-2: -Q(m, m-1)}, Q(1)

    # Rodrigues' formula for P_j, followed by two primitives zero at -1.
    p = {}
    for k in range(j // 2 + 1):
        a = Q((-1)**k * comb(j, k) * comb(2*j - 2*k, j), 2**j)
        n = j - 2*k + 2
        p[n] = a / (n * (n-1))
    p[1] = -sum(n*a*(-1)**(n-1) for n, a in p.items())
    p[0] = -sum(a*(-1)**n for n, a in p.items())
    assert sum(p.values()) == sum(n*a for n, a in p.items()) == 0
    return p, Q(2*j + 1, 2)


def image(p):
    """The shifted Krein operator at c=1, applied to a compatible polynomial."""
    r = p.copy()
    for n, a in p.items():
        if n >= 2:
            r[n-2] = r.get(n-2, 0) - n*(n-1)*a
    return r


def integral(f, g):
    return sum(x*y*Q(2, i+j+1) for i, x in f.items() for j, y in g.items()
               if (i+j) % 2 == 0)


def blocks(size, integrated, unit):
    """G = D H D. Return each parity block of H and the diagonal of D^(-2)."""
    for parity in (0, 1):
        cols = [polynomial(j, integrated) for j in range(parity, size, 2)]
        cols = [(image(p), scale) for p, scale in cols]
        h = [[integral(f, g) for g, _ in cols] for f, _ in cols]
        inv = [h[i][i] if unit else 1/scale for i, (_, scale) in enumerate(cols)]
        yield h, inv


def positive(h, inv, t, sign):
    """Strict positivity of sign * (H - t D^(-2)) by exact symmetric elimination."""
    a = [[sign*x for x in row] for row in h]
    n = len(a)
    for i in range(n):
        a[i][i] -= sign*t*inv[i]
    for k in range(n):
        pivot = a[k][k]
        if pivot <= 0:
            return False
        for i in range(k+1, n):
            if a[k][i]:
                factor = a[k][i] / pivot
                for j in range(i, n):
                    a[i][j] -= factor * a[k][j]
    return True


def enclose(parts, smallest):
    parts = tuple(parts)
    # The columns have distinct leading degrees. Thus 0 < min <= max <= trace.
    lo = Q(0)
    hi = sum(h[i][i]/den for h, inv in parts for i, den in enumerate(inv))
    sign = 1 if smallest else -1
    while (hi - lo) * 10**10 > lo:
        mid = (lo + hi) / 2
        pos = all(positive(h, inv, mid, sign) for h, inv in parts)
        if pos == smallest:
            lo = mid
        else:
            hi = mid
    return lo, hi


def decimal(x, upward):
    with localcontext() as ctx:
        ctx.prec = 10
        ctx.rounding = ROUND_CEILING if upward else ROUND_FLOOR
        return Decimal(x.numerator) / Decimal(x.denominator)


def bounds(size, integrated, unit):
    parts = tuple(blocks(size, integrated, unit))
    a, b = enclose(parts, True)
    u, v = enclose(parts, False)
    return decimal(u/b, False), decimal(v/a, True)


if __name__ == "__main__":
    for size in (10, 20, 40):
        for integrated in (False, True):
            for unit in (False, True):
                lo, hi = bounds(size, integrated, unit)
                print(size, "integrated" if integrated else "original",
                      "unit" if unit else "book", f"[{lo}, {hi}]", flush=True)
