---
title: Infinitely many primes: Euclid's proof and factorization
kind: proof
french: nombres-premiers-infinite-et-decomposition
levels: First year of university (L1, MPSI)
description: Euclid's proof that there are infinitely many primes, with the existence of a prime divisor and the fundamental theorem of arithmetic.
updated: 2026-12-15
---

## Statement

> **Theorem.**
>
> 1. Every integer $n \geq 2$ has at least one prime divisor.
> 2. (**Euclid**) There are infinitely many prime numbers.
> 3. (**Fundamental theorem of arithmetic**) Every integer $n \geq 2$ is a product of primes, $n = p_1^{\alpha_1} \cdots p_r^{\alpha_r}$ with $p_1 < \dots < p_r$ prime and $\alpha_i \geq 1$, and this factorization is unique.

A prime number is an integer $p \geq 2$ whose only positive divisors are $1$ and $p$.

## Idea

The smallest divisor of an integer, other than $1$, is necessarily prime. For infinitely many primes, build from a finite list of primes an integer that none of them divides. For uniqueness of the factorization, Euclid's lemma lets us "cancel" a prime common to both factorizations.

## Proof

**1. Existence of a prime divisor.** Let $n \geq 2$. The set of divisors $d \geq 2$ of $n$ is a nonempty subset of $\N$ (it contains $n$); it has a least element $p$. If $p$ were not prime, it would have a divisor $d$ with $2 \leq d < p$, which would also divide $n$: this contradicts the minimality of $p$. So $p$ is prime.

**2. Infinitely many primes.** Suppose there are only finitely many, $p_1, \dots, p_k$, and let $N = p_1 p_2 \cdots p_k + 1 \geq 2$. By part 1, $N$ has a prime divisor, which is one of the $p_i$. This $p_i$ divides $N$ and $p_1 \cdots p_k$, so it divides their difference $1$: impossible.

**3. Existence of the factorization.** By strong induction on $n \geq 2$. If $n$ is prime, it is its own factorization. Otherwise $n = ab$ with $2 \leq a, b < n$, and the induction hypothesis gives factorizations of $a$ and $b$; their product is one of $n$.

**3. Uniqueness.** We use **Euclid's lemma**: if a prime $p$ divides a product $ab$, then $p$ divides $a$ or $b$. Indeed, if $p$ does not divide $a$, then $\gcd(p, a) = 1$ (the only divisors of $p$ are $1$ and $p$); Bézout's identity gives integers $u, v$ with $pu + av = 1$, so $b = pub + abv$ is divisible by $p$. By induction, if $p$ divides a product of several factors, it divides one of them.

Now suppose $n = p_1 p_2 \cdots p_s = q_1 q_2 \cdots q_t$, two products of primes (not necessarily distinct), and argue by strong induction on $n$. The prime $p_1$ divides $q_1 \cdots q_t$, so it divides some $q_j$; since $q_j$ is prime, $p_1 = q_j$. Cancel $p_1$: $\dfrac{n}{p_1} = p_2 \cdots p_s = \prod_{i \neq j} q_i$. If $\dfrac{n}{p_1} = 1$, both products reduce to $p_1$; otherwise the induction hypothesis applied to $\dfrac{n}{p_1} < n$ shows that the two remaining lists are the same up to order. So the two factorizations coincide.

## Remarks

- Euclid's proof does not say that $p_1 \cdots p_k + 1$ is prime: $2 \cdot 3 \cdot 5 \cdot 7 \cdot 11 \cdot 13 + 1 = 30031 = 59 \times 509$.
- The same idea shows that there are infinitely many primes congruent to $3$ modulo $4$, using $4 p_1 \cdots p_k - 1$.
- Much more is true: the sum of the reciprocals of the primes, $\sum \dfrac{1}{p}$, diverges.
- Uniqueness of factorization is not obvious: in the ring $\Z[i\sqrt{5}]$, $6 = 2 \times 3 = (1 + i\sqrt{5})(1 - i\sqrt{5})$ gives two different factorizations into irreducibles.

See also: [Number theory in the integers](/en/number-theory-in-the-integers) and [Sum of reciprocals of primes diverges: Erdős's proof](/en/sum-of-reciprocals-of-primes-diverges).
