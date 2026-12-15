"""Vérifie les calculs de backend/courses/notes/demonstrations/theoreme-des-restes-chinois.md."""

from math import gcd, prod

from sympy import primefactors, totient

# Problème de Sunzi : x ≡ 2 [3], x ≡ 3 [5], x ≡ 2 [7] ⟺ x ≡ 23 [105].
assert [x for x in range(15) if x % 3 == 2 and x % 5 == 3] == [8]
assert 15 % 7 == 1
assert [j for j in range(7) if (8 + j) % 7 == 2] == [1]
assert [x for x in range(105) if x % 3 == 2 and x % 5 == 3 and x % 7 == 2] == [23]


def bezout(m, n):
    """(u, v) avec u m + v n = 1, pour m et n premiers entre eux."""
    if n == 0:
        return 1, 0
    q, r = divmod(m, n)
    u, v = bezout(n, r)
    return v, u - q * v


for m in range(1, 25):
    for n in range(1, 25):
        theta = {(k % m, k % n) for k in range(m * n)}
        if gcd(m, n) == 1:
            # θ est bijective, et x0 = a v n + b u m résout le système.
            assert len(theta) == m * n
            u, v = bezout(m, n)
            assert u * m + v * n == 1
            for a in range(m):
                for b in range(n):
                    x0 = a * v * n + b * u * m
                    assert x0 % m == a and x0 % n == b
            # φ(mn) = φ(m) φ(n).
            assert totient(m * n) == totient(m) * totient(n)
        else:
            assert len(theta) < m * n

# φ(p^k) = p^k - p^{k-1} et φ(n) = n Π (1 - 1/p).
for p in (2, 3, 5, 7):
    for k in range(1, 6):
        assert totient(p**k) == p**k - p ** (k - 1)
for n in range(1, 1000):
    primes = primefactors(n)
    assert totient(n) * prod(primes) == n * prod(p - 1 for p in primes)

# Sans l'hypothèse : x ≡ 0 [2] et x ≡ 1 [4] sont incompatibles.
assert not [x for x in range(4) if x % 2 == 0 and x % 4 == 1]

print("Restes chinois : Sunzi (23 [105]), formule de Bézout, θ bijective, φ multiplicative, contre-exemple.")
