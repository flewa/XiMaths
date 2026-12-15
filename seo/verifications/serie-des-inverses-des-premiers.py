"""Vérifie les calculs de backend/courses/notes/demonstrations/serie-des-inverses-des-premiers.md."""

from math import isqrt, log

from sympy import factorint, primerange

# n = r s² avec s² le plus grand carré qui divise n et r sans facteur carré.
for n in range(1, 5000):
    s = max(d for d in range(1, isqrt(n) + 1) if n % (d * d) == 0)
    r = n // (s * s)
    assert all(a == 1 for a in factorint(r).values())

# Le dénombrement d'Erdős : |P| ≤ 2^K √N et |G| ≤ Σ_{k>K} N/p_k.
primes = list(primerange(2, 10**4))
for K in (1, 2, 3, 4):
    small = primes[:K]
    for N in (100, 1000, 5000):
        P = [n for n in range(1, N + 1) if all(p in small for p in factorint(n))]
        G = [n for n in range(1, N + 1) if any(p not in small for p in factorint(n))]
        assert len(P) + len(G) == N
        assert len(P) <= 2**K * isqrt(N)
        assert len(G) <= sum(N / p for p in primes[K:] if p <= N)
    # Pour N = 2^{2K+2}, √N = 2^{K+1} : l'inégalité √N < 2^{K+1} est fausse.
    assert isqrt(2 ** (2 * K + 2)) == 2 ** (K + 1)

# Ordre de grandeur : Σ_{p ≤ x} 1/p ≈ ln ln x + 0,2615.
x = 10**6
S = sum(1 / p for p in primerange(2, x + 1))
assert abs(S - (log(log(x)) + 0.2615)) < 0.01

print("Erdős : écriture r s², |P| ≤ 2^K √N, |G| ≤ Σ N/p, constante de Meissel-Mertens.")
