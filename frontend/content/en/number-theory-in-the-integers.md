---
title: Number theory in the integers
kind: sheet
french: arithmetique
levels: First year of university (L1, MPSI)
description: First-year summary on elementary number theory in Z: Euclidean division, gcd and Euclid's algorithm, Bézout's identity, Gauss's lemma, lcm, prime numbers and factorization, p-adic valuations, congruences, inverses modulo n and Fermat's little theorem.
---

## Setting and notation

Throughout this sheet, the letters $a, b, c, n, m$ denote integers. We say that $a$ **divides** $b$, written $a \mid b$, if there is $k \in \Z$ with $b = ka$. We have $a \mid b$ and $b \mid a$ if and only if $a = \pm b$ ($a$ and $b$ are **associated**).

## Euclidean division

> **Theorem.** For all $a \in \Z$ and $b \in \N^*$, there is a unique pair $(q, r) \in \Z^2$ such that
>
> $$
> a = bq + r \qquad \text{and} \qquad 0 \leq r < b.
> $$

## Gcd and Bézout's identity

> **Definition.** For $(a, b) \neq (0, 0)$, the **gcd** (greatest common divisor) of $a$ and $b$, written $a \wedge b$ or $\gcd(a, b)$, is the largest natural number that divides both $a$ and $b$. We set $0 \wedge 0 = 0$. The integers $a$ and $b$ are **coprime** if $a \wedge b = 1$.

> **Proposition.** For all $a, b \in \Z$: $a\Z + b\Z = (a \wedge b)\Z$. The common divisors of $a$ and $b$ are exactly the divisors of $a \wedge b$. If $b \neq 0$ and $r$ is the remainder of the division of $a$ by $|b|$, then $a \wedge b = b \wedge r$: this is **Euclid's algorithm**.

> **Theorem (Bézout).**
>
> 1. For all $a, b \in \Z$, there are $u, v \in \Z$ with $au + bv = a \wedge b$.
> 2. The integers $a$ and $b$ are coprime if and only if there are $u, v \in \Z$ with $au + bv = 1$.

> **Gauss's lemma.** If $a \mid bc$ and $a \wedge b = 1$, then $a \mid c$.

> **Proposition.**
>
> 1. If $a \mid n$, $b \mid n$ and $a \wedge b = 1$, then $ab \mid n$.
> 2. If $a \wedge n = 1$ and $b \wedge n = 1$, then $ab \wedge n = 1$.
> 3. For $k \in \N^*$, $(ka) \wedge (kb) = k (a \wedge b)$.

A Bézout pair is obtained with the **extended Euclidean algorithm**, by going back up the successive divisions. Every rational number can be written uniquely as $\frac{p}{q}$ with $p \in \Z$, $q \in \N^*$ and $p \wedge q = 1$: this is its **reduced form**.

**Several integers.** The gcd of $a_1, \dots, a_r$ is the largest positive common divisor (if they are not all zero), and there are $u_1, \dots, u_r \in \Z$ with $a_1 u_1 + \dots + a_r u_r = a_1 \wedge \dots \wedge a_r$. The $a_i$ are **coprime as a whole** if this gcd is $1$, and **pairwise coprime** if $a_i \wedge a_j = 1$ for all $i \neq j$. The second condition is stronger: $6$, $10$ and $15$ are coprime as a whole, but not pairwise.

The **lcm** (least common multiple) of $a$ and $b$, written $a \vee b$, is the smallest natural number that is a common multiple of $a$ and $b$ ($0$ if $a$ or $b$ is zero). For all $a, b \in \N$: $(a \wedge b)(a \vee b) = ab$.

## Prime numbers

An integer $p \geq 2$ is **prime** if its only positive divisors are $1$ and $p$. There are infinitely many prime numbers. The **sieve of Eratosthenes** gives the primes up to $N$: cross out the proper multiples of each integer not yet crossed out, up to $\sqrt{N}$.

> **Proposition.** If $p$ is prime and $p \mid ab$, then $p \mid a$ or $p \mid b$.

> **Fundamental theorem of arithmetic.** Every integer $n \geq 2$ can be written uniquely, up to the order of the factors, as a product of prime numbers:
>
> $$
> n = \prod_{p \text{ prime}} p^{v_p(n)},
> $$
>
> where the **valuations** $v_p(n) \in \N$ are zero except for finitely many $p$. For $a, b \geq 1$: $a \mid b$ if and only if $v_p(a) \leq v_p(b)$ for every prime $p$; $v_p(a \wedge b) = \min\big( v_p(a), v_p(b) \big)$ and $v_p(a \vee b) = \max\big( v_p(a), v_p(b) \big)$.

## Congruences

In this section, $n \in \N^*$. We write $a \equiv b \pmod{n}$ if $n \mid a - b$.

> **Proposition.** Congruence modulo $n$ is an equivalence relation, compatible with addition and multiplication: if $a \equiv b \pmod{n}$ and $c \equiv d \pmod{n}$, then $a + c \equiv b + d \pmod{n}$ and $ac \equiv bd \pmod{n}$.

> **Proposition (inverse modulo $n$).** There is $u \in \Z$ with $au \equiv 1 \pmod{n}$ if and only if $a \wedge n = 1$. Such a $u$ is obtained from a Bézout identity.

> **Fermat's little theorem.** Let $p$ be prime. For every $a \in \Z$, $a^p \equiv a \pmod{p}$; if moreover $p \nmid a$, then $a^{p-1} \equiv 1 \pmod{p}$.

The same arithmetic, with polynomials instead of integers: [polynomials and rational functions](/en/polynomials-and-rational-functions).

## Common mistakes

- Deducing $a \mid b$ or $a \mid c$ from $a \mid bc$: this is false if $a$ is not prime ($6 \mid 3 \times 4$).
- Cancelling a factor in a congruence when it is not coprime to the modulus: $2 \times 3 \equiv 2 \times 1 \pmod{4}$, but $3 \not\equiv 1 \pmod{4}$.
- Forgetting that the Bézout coefficients $u$ and $v$ are not unique.
