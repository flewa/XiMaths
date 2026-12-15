"""Vérifie les calculs de backend/courses/notes/demonstrations/petit-theoreme-de-fermat.md."""

from math import gcd

from sympy import binomial, factorial, primerange, totient

for p in primerange(2, 60):
    for k in range(1, p):
        assert k * binomial(p, k) == p * binomial(p - 1, k - 1)
        assert binomial(p, k) % p == 0
    for a in range(-30, 31):
        assert pow(a, p, p) == a % p
        if a % p:
            assert pow(a, p - 1, p) == 1
            # Multiplier par a permute les restes non nuls.
            assert sorted(i * a % p for i in range(1, p)) == list(range(1, p))
    assert gcd(int(factorial(p - 1)), p) == 1

# 3^100 modulo 7.
assert 100 == 6 * 16 + 4 and pow(3, 6, 7) == 1 and 3**4 == 81 and 81 % 7 == 4 == pow(3, 100, 7)

# Euler : a^φ(n) ≡ 1 [n] si pgcd(a, n) = 1.
for n in range(2, 60):
    for a in range(1, n):
        if gcd(a, n) == 1:
            assert pow(a, int(totient(n)), n) == 1

# 341 = 11 × 31, pseudo-premier en base 2.
assert 341 == 11 * 31 and pow(2, 340, 341) == 1

# RSA sur un petit exemple : n = pq, ed ≡ 1 [(p - 1)(q - 1)].
p, q, e = 61, 53, 17
d = pow(e, -1, (p - 1) * (q - 1))
assert e * d % ((p - 1) * (q - 1)) == 1
assert all(pow(pow(m, e, p * q), d, p * q) == m for m in range(0, 300))

print("Fermat : p | C(p, k), a^p ≡ a pour p < 60, 3^100 ≡ 4 [7], Euler, 341, RSA.")
