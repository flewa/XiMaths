---
title: Wilson's theorem: proof that (p − 1)! ≡ −1 mod p
kind: proof
french: theoreme-de-wilson
levels: First and second year of university (L1, L2, MPSI, MP)
description: Proof of Wilson's theorem, an integer p ≥ 2 is prime if and only if (p − 1)! ≡ −1 mod p, by pairing each residue with its inverse, with the converse, a proof with polynomials and why it is not a practical primality test.
---

## Statement

> **Theorem (Wilson).** An integer $p \geq 2$ is prime if and only if
>
> $$
> (p - 1)! \equiv -1 \pmod{p}.
> $$

Example: for $p = 7$, $6! = 720$ and $720 + 1 = 721 = 7 \times 103$.

## Idea

Modulo a prime $p$, every integer from $1$ to $p - 1$ has an inverse. In the product $(p - 1)!$, pair each factor with its inverse: these pairs equal $1$, and only the factors that are their own inverse remain, $1$ and $p - 1$. For the converse, a proper divisor of $p$ would divide both $(p - 1)!$ and $(p - 1)! + 1$.

## Proof

**If $p$ is prime.** For $p = 2$, $1! = 1 \equiv -1 \pmod{2}$. Assume $p \geq 3$ and let $A = \{ 1, 2, \dots, p - 1 \}$.

*Inverses.* For $a \in A$, $a$ is coprime to $p$; a Bézout identity $au + pv = 1$ shows that there is $a' \in A$ with $a a' \equiv 1 \pmod{p}$ (the remainder of $u$ modulo $p$, which is not zero). This $a'$ is unique in $A$: if $a a' \equiv a a'' \pmod{p}$, then $p$ divides $a(a' - a'')$, hence $a' - a''$ by Euclid's lemma, and $a' = a''$ since $|a' - a''| < p$. Moreover $(a')' = a$.

*Elements equal to their inverse.* We have $a' = a$ if and only if $a^2 \equiv 1 \pmod{p}$, that is, if $p$ divides $(a - 1)(a + 1)$, hence divides $a - 1$ or $a + 1$. In $A$, this gives $a = 1$ or $a = p - 1$.

*Pairing.* The elements of $\{ 2, \dots, p - 2 \}$ therefore split into pairs $\{ a, a' \}$ with $a \neq a'$, and the product of each pair is congruent to $1$. So $2 \times 3 \times \cdots \times (p - 2) \equiv 1 \pmod{p}$, and

$$
(p - 1)! \equiv 1 \times 1 \times (p - 1) \equiv -1 \pmod{p}.
$$

**If $p$ is not prime.** Write $p = ab$ with $1 < a < p$. Since $a \leq p - 1$, $a$ divides $(p - 1)!$. If we had $(p - 1)! \equiv -1 \pmod{p}$, then $p$, hence $a$, would divide $(p - 1)! + 1$, and $a$ would divide the difference $1$: this is impossible since $a > 1$.

## Remarks

- **With polynomials.** In the field $\Z/p\Z$, [Fermat's little theorem](/en/fermats-little-theorem-proof) says that $\overline{1}, \dots, \overline{p - 1}$ are the $p - 1$ roots of $X^{p-1} - \overline{1}$, so $X^{p-1} - \overline{1} = \prod_{a=1}^{p-1} (X - \overline{a})$. Comparing constant coefficients: $-\overline{1} = (-1)^{p-1} \, \overline{(p - 1)!}$, which gives the theorem again for odd $p$.
- **A useless primality test.** The criterion characterizes primes exactly, but computing $(p - 1)!$ modulo $p$ takes $p - 2$ multiplications: much slower than trying divisors up to $\sqrt{p}$.
- **Composite numbers.** If $n > 4$ is not prime, we even have $(n - 1)! \equiv 0 \pmod{n}$. For $n = 4$, $3! = 6 \equiv 2 \pmod{4}$.
