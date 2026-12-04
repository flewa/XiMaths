---
title: Bézout's identity and Euclid's lemma (Gauss's lemma): proofs
kind: proof
french: theoreme-de-bezout-et-lemme-de-gauss
levels: First year of university (L1, MPSI)
description: Proof of Bézout's identity with the subgroup of integer combinations, the characterization of coprime integers and Euclid's (Gauss's) lemma, with the extended Euclidean algorithm and all solutions.
---

## Statement

> **Theorem (Bézout).** Let $a, b \in \Z$, not both zero, and $d = \gcd(a, b)$.
>
> 1. There exist $u, v \in \Z$ such that $au + bv = d$ (**Bézout's identity**).
> 2. $a$ and $b$ are coprime if and only if there exist $u, v \in \Z$ such that $au + bv = 1$.

> **Euclid's lemma (Gauss's lemma in France).** If $a$ divides $bc$ and $a$ is coprime to $b$, then $a$ divides $c$.

## Idea

The set of integer combinations $au + bv$ is a subgroup of $\Z$, hence of the form $d\Z$; its least positive element is the gcd. The lemma follows by multiplying a Bézout relation by $c$.

## Proof

**Bézout's identity.** Let $H = \{au + bv : u, v \in \Z\}$. It is a subgroup of $(\Z, +)$: it contains $0$, and the difference of two combinations is a combination. It contains $a$ and $b$, at least one of which is nonzero, so it contains positive elements. Let $d$ be the least positive element of $H$, and $d = au_0 + bv_0$.

*$H = d\Z$.* We have $d\Z \subset H$ since $H$ is a subgroup. Conversely, let $h \in H$; Euclidean division gives $h = dq + r$ with $0 \leq r < d$. Then $r = h - dq \in H$, and $r \geq 0$ is smaller than $d$: by minimality of $d$, $r = 0$, so $d$ divides $h$.

*$d$ is the gcd.* Since $a, b \in H = d\Z$, $d$ is a common divisor of $a$ and $b$. If $k$ divides $a$ and $b$, then $k$ divides $au_0 + bv_0 = d$, so $|k| \leq d$. Hence $d = \gcd(a, b)$, and $au_0 + bv_0 = d$.

**Coprime integers.** If $\gcd(a, b) = 1$, the above provides $u, v$. Conversely, if $au + bv = 1$, every common divisor of $a$ and $b$ divides $1$: the gcd is $1$.

**Euclid's lemma.** Let $a$ be coprime to $b$ and divide $bc$. By Bézout, $au + bv = 1$ for some integers $u, v$. Multiplying by $c$:

$$
c = a(uc) + (bc)v.
$$

$a$ divides $a(uc)$ and $bc$, so it divides $c$.

## Remarks

- **Computing the coefficients.** The extended Euclidean algorithm gives $u$ and $v$ by working back through the successive divisions. For $120$ and $84$: $120 = 84 + 36$, $84 = 2 \times 36 + 12$, $36 = 3 \times 12$, hence $12 = 84 - 2 \times 36 = 84 - 2(120 - 84) = 3 \times 84 - 2 \times 120$.
- **The coefficients are not unique**: if $au + bv = d$, then $a\left(u + k\dfrac{b}{d}\right) + b\left(v - k\dfrac{a}{d}\right) = d$ for every $k \in \Z$, and these are all the solutions.
- **Consequences.** If $a$ and $b$ are coprime and both divide $n$, then $ab$ divides $n$. The case where $a$ is prime (a prime dividing a product divides one of the factors) gives uniqueness of prime factorization. The equation $ax + by = c$ has integer solutions if and only if $\gcd(a, b)$ divides $c$.
- The same proof works in $\K[X]$, with the degree in place of the absolute value: two coprime polynomials satisfy a relation $AU + BV = 1$, used in the [kernel decomposition lemma](/en/kernel-decomposition-lemma-proof) and in partial fraction decomposition.
