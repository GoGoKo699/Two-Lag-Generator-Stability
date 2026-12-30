"""Arithmetic and support checks for the fixed-window theorem, standard library only.

All tests use integers or rational bounds. Only the summary uses floating point.
"""
from fractions import Fraction as F
from math import factorial, isqrt


T = F(5, 3)
R = 210
N = 2 * R + 1


def balanced_word():
    """Bracket each prefix a*phi-b, including every post-step inverse input."""
    q, p = 0, 1
    for _ in range(24):
        q, p = p, p + q
    m = q + p
    assert (q, p, m) == (46368, 75025, 121393)
    scale = 10**30
    denom = 2 * scale
    low = scale + isqrt(5 * scale**2)
    high = low + 1
    assert F(high, denom) < T
    a = b = 0
    for _ in range(m):
        # No ambiguous sign is accepted, even near the last cancellation.
        assert a * high <= b * denom or a * low > b * denom
        if a < q and (a * high <= b * denom or b == p):
            a += 1
        else:
            b += 1
        assert a * low - b * denom >= -denom
        assert (a - 1) * high <= b * denom  # a*phi-b <= phi
    assert (a, b) == (q, p)
    # Even index, so the residual q*phi-p is negative.
    lower = p - q * F(high, denom)
    upper = p - q * F(low, denom)
    assert 0 < lower < upper < F(1, 100000)
    return m, lower, upper


def check_restrictions():
    """Test the ball restrictions with all possible terms and clipped ends."""
    for n in range(1, 13):
        terms = [({j}, 3) for j in range(n)]
        terms.extend(({j, j + 1}, 9) for j in range(n - 1))
        for center in range(n):
            older = old = set()
            for r in range(n + 1):
                ball = {j for j in range(n) if abs(j - center) <= r}
                inside = sum(w for s, w in terms if s <= ball)
                assert 2 * T * inside <= 40 * (2 * r + 1)
                crossing = 0
                for s, w in terms:
                    if s <= ball and not s <= old and s & old:
                        assert len(s) == 2 and s.isdisjoint(older)
                        crossing += w
                assert 2 * crossing <= 36
                older, old = old, ball


def tail_majorants(radius):
    # For either positive affine weight w, w(r+1)/w(r) <= (r+1)/r.
    # Thus every weighted b-ratio from index k on is at most 60/k.
    k = radius + 1
    assert 36 * T == 60 < k
    b = F(60**k, factorial(k))
    tail = b / (1 - F(60, k))
    return (k + 40 * (2 * k + 1)) * tail, (2 * k + 1) * tail


def main():
    check_restrictions()
    m, lower, upper = balanced_word()
    u, v = tail_majorants(R)
    assert u < F(2, 10**21) and v < F(5, 10**23)
    x = 42 * upper
    assert 0 < x < 1
    remainder = x**2 * (2 - x) / (1 - x)**2
    # Project the difference of the two candidate evolutions at radius R.
    # For the outer shells, use the global single-site bound 40*N+u.
    loss = F(3, 2) * m * (N * u + (40 * N + u) * v)
    q = (remainder + loss) / (2 * lower)
    assert q < F(1, 16)
    print(f"{m} balanced steps, |tau| ~ {float(upper):.9g}")
    print(f"R = {R}, U < 2e-21, V < 5e-23, q < 1/16 (bound ~ {float(q):.8g})")


if __name__ == "__main__":
    main()
