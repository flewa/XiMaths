"""Vérifie les calculs de backend/courses/notes/demonstrations/theoreme-de-lagrange-groupes.md."""

from itertools import combinations, permutations
from math import gcd

from sympy import totient


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(q)))


def is_even(p):
    inversions = sum(1 for i in range(len(p)) for j in range(i + 1, len(p)) if p[i] > p[j])
    return inversions % 2 == 0


S4 = list(permutations(range(4)))
A4 = [p for p in S4 if is_even(p)]
identity = tuple(range(4))
assert len(S4) == 24 and len(A4) == 12


def order(p):
    k, q = 1, p
    while q != identity:
        q, k = compose(q, p), k + 1
    return k


# L'ordre de chaque élément divise l'ordre du groupe.
assert all(24 % order(p) == 0 for p in S4)

# Les classes à gauche xH d'un sous-groupe forment une partition en parts de |H| éléments.
H = A4
cosets = {frozenset(compose(x, h) for h in H) for x in S4}
assert len(cosets) == 24 // len(H) and all(len(c) == len(H) for c in cosets)
assert set().union(*cosets) == set(S4)

# 𝔄4, d'ordre 12, n'a aucun sous-groupe d'ordre 6 (la réciproque est fausse).
others = [p for p in A4 if p != identity]
for chosen in combinations(others, 5):
    part = set(chosen) | {identity}
    assert not all(compose(a, b) in part for a in part for b in part)

# Fermat et Euler : a^φ(n) ≡ 1 [n] pour a premier avec n.
for n in range(2, 300):
    phi = int(totient(n))
    for a in range(1, n):
        if gcd(a, n) == 1:
            assert pow(a, phi, n) == 1

print("Lagrange : ordres dans 𝔖4, partition en classes, 𝔄4 sans sous-groupe d'ordre 6, Euler.")
