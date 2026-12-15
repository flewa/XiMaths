"""Vérifie les calculs de backend/courses/notes/demonstrations/nombres-premiers-infinite-et-decomposition.md."""

from math import prod

from sympy import I, expand, factorint, isprime, primerange, sqrt

# Le plus petit diviseur ≥ 2 d'un entier est premier.
for n in range(2, 3000):
    d = next(k for k in range(2, n + 1) if n % k == 0)
    assert isprime(d)

# p_1 ⋯ p_k + 1 n'est divisible par aucun p_i, mais n'est pas toujours premier.
for k in range(1, 10):
    ps = list(primerange(2, 100))[:k]
    N = prod(ps) + 1
    assert all(N % p == 1 for p in ps)
assert 2 * 3 * 5 * 7 * 11 * 13 + 1 == 30031 == 59 * 509 and isprime(59) and isprime(509)

# 4 p_1 ⋯ p_k - 1 a un facteur premier ≡ 3 [4] hors de la liste.
ps = [3, 7, 11]
M = 4 * prod(ps) - 1
assert M % 4 == 3 and any(q % 4 == 3 and q not in ps for q in factorint(M))

# Unicité : la décomposition de n redonne n (et factorint la renvoie triée et unique).
for n in range(2, 2000):
    f = factorint(n)
    assert prod(p**a for p, a in f.items()) == n and all(isprime(p) for p in f)

# Dans ℤ[i√5] : 6 = 2 × 3 = (1 + i√5)(1 - i√5).
assert expand((1 + I * sqrt(5)) * (1 - I * sqrt(5))) == 6 == 2 * 3

print("Nombres premiers : plus petit diviseur, Euclide, 30031 = 59 × 509, 4N - 1, ℤ[i√5].")
