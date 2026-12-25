---
title: Fermat's little theorem: two proofs
kind: proof
french: petit-theoreme-de-fermat
levels: First and second year of university (L1, L2, MPSI)
description: Two proofs of Fermat's little theorem, with the binomial theorem and by permuting residues, plus Euler's theorem, a worked example and RSA.
updated: 2026-12-15
---

## Statement

> **Fermat's little theorem.** Let $p$ be a prime number.
>
> 1. For every integer $a$, $a^p \equiv a \pmod{p}$.
> 2. If $p$ does not divide $a$, then $a^{p-1} \equiv 1 \pmod{p}$.

## Idea

Two classic proofs. The first, by induction, relies on the fact that $p$ divides the binomial coefficients $\dbinom{p}{k}$ for $1 \leq k \leq p - 1$, so that $(a + 1)^p \equiv a^p + 1$ modulo $p$. The second notices that multiplying by $a$ permutes the nonzero residues modulo $p$.

## Proof

**Lemma.** For $1 \leq k \leq p - 1$, $p$ divides $\dbinom{p}{k}$. Indeed, $k \dbinom{p}{k} = p \dbinom{p - 1}{k - 1}$, so $p$ divides $k \dbinom{p}{k}$. Since $1 \leq k < p$ and $p$ is prime, $p$ is coprime to $k$, and Euclid's lemma gives $p \mid \dbinom{p}{k}$.

**First proof: induction on $a \in \N$.** For $a = 0$, $0^p = 0$. If $a^p \equiv a \pmod{p}$, the binomial theorem and the lemma give

$$
(a + 1)^p = a^p + \sum_{k=1}^{p-1} \binom{p}{k} a^k + 1 \equiv a^p + 1 \equiv a + 1 \pmod{p}.
$$

So $a^p \equiv a \pmod{p}$ for every $a \in \N$. For $a < 0$, choose $a' \geq 0$ congruent to $a$ modulo $p$: $a^p \equiv a'^p \equiv a' \equiv a \pmod{p}$.

*Part 2.* If $p \nmid a$, then $p$ is coprime to $a$, and $p$ divides $a^p - a = a(a^{p-1} - 1)$. By Euclid's lemma, $p$ divides $a^{p-1} - 1$.

**Second proof of part 2: a permutation of the residues.** Let $a$ be an integer not divisible by $p$. The integers $a, 2a, \dots, (p - 1)a$ are not divisible by $p$, and they are pairwise incongruent modulo $p$: if $ia \equiv ja \pmod{p}$, then $p$ divides $(i - j)a$, hence $i - j$, so $i = j$ since $|i - j| < p$. Their residues are therefore exactly $1, 2, \dots, p - 1$, in some order, and

$$
a \cdot 2a \cdots (p - 1)a \equiv 1 \cdot 2 \cdots (p - 1) \pmod{p}, \qquad \text{that is} \qquad a^{p-1} (p - 1)! \equiv (p - 1)! \pmod{p}.
$$

Since $(p - 1)!$ is coprime to $p$, it can be cancelled: $a^{p-1} \equiv 1 \pmod{p}$.

## Remarks

- **Computing remainders.** $3^{100}$ modulo $7$: $3^6 \equiv 1$, and $100 = 6 \times 16 + 4$, so $3^{100} \equiv 3^4 = 81 \equiv 4 \pmod{7}$.
- **Euler's theorem.** In group-theoretic terms, $(\Z/p\Z)^\times$ has $p - 1$ elements and Lagrange's theorem gives part 2. More generally, if $\gcd(a, n) = 1$, then $a^{\varphi(n)} \equiv 1 \pmod{n}$, where $\varphi(n)$ is the number of integers in $\{1, \dots, n\}$ coprime to $n$.
- **The converse is false.** $341 = 11 \times 31$ is not prime, and yet $2^{340} \equiv 1 \pmod{341}$: it is a base-$2$ pseudoprime. The Fermat test does not prove primality, but it is a fast first filter.
- **Cryptography.** RSA encryption relies on Euler's theorem for $n = pq$: if $ed \equiv 1$ modulo $(p - 1)(q - 1)$, then $(m^e)^d \equiv m \pmod{n}$.

See also: [Wilson's theorem: proof that (p − 1)! ≡ −1 mod p](/en/wilson-theorem-proof) and [Lagrange's theorem in group theory: proof](/en/lagrange-theorem-group-theory-proof).
