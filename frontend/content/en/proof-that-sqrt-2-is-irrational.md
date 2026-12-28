---
title: Proof that √2 is irrational
kind: proof
french: irrationalite-de-racine-de-2
levels: First year of university (L1, MPSI)
description: Proof that √2 is irrational by contradiction with a fraction in lowest terms, then the general case √n and a second proof by infinite descent.
updated: 2026-12-15
---

## Statement

> **Theorem.** The number $\sqrt{2}$ is irrational: there are no integers $p$ and $q$, with $q \neq 0$, such that $\sqrt{2} = \dfrac{p}{q}$.

More generally, for $n \in \N$, $\sqrt{n}$ is rational if and only if $n$ is a perfect square.

## Idea

Assume $\sqrt{2} = \dfrac{p}{q}$ **in lowest terms**. The equality $p^2 = 2q^2$ forces $p$ to be even, then $q$ as well: the fraction was not in lowest terms.

## Proof

Assume for contradiction that $\sqrt{2} = \dfrac{p}{q}$ with $p, q$ integers and $q \geq 1$. After simplifying the fraction, we may assume that $p$ and $q$ have no common divisor other than $1$; and $p \geq 1$ since $\sqrt{2} > 0$. Squaring:

$$
p^2 = 2 q^2.
$$

*$p$ is even.* The square of an odd integer $2k + 1$ is $4k^2 + 4k + 1$, which is odd. Since $p^2 = 2q^2$ is even, $p$ cannot be odd: $p = 2m$ for some integer $m$.

*$q$ is even.* Substituting, $4m^2 = 2q^2$, so $q^2 = 2m^2$ is even, and by the same argument $q$ is even.

Hence $2$ divides both $p$ and $q$, which contradicts the fact that $\dfrac{p}{q}$ is in lowest terms. So $\sqrt{2}$ is irrational.

**General case.** Let $n \in \N$ and suppose $\sqrt{n} = \dfrac{p}{q}$ with $p, q \geq 1$ coprime. Then $p^2 = n q^2$, so $q^2$ divides $p^2$. Since $\gcd(p, q) = 1$, also $\gcd(p^2, q^2) = 1$ (a prime factor common to $p^2$ and $q^2$ would divide $p$ and $q$). Hence $q^2 = 1$, $q = 1$, and $n = p^2$ is a perfect square. Conversely, if $n = p^2$, then $\sqrt{n} = p$ is rational.

## Remarks

- **Another proof, by infinite descent.** If $\sqrt{2} = \dfrac{p}{q}$ with $q \geq 1$ as small as possible, then $\sqrt{2} = \dfrac{2q - p}{p - q}$, and $1 < \sqrt{2} < 2$ gives $0 < p - q < q$: a smaller denominator, a contradiction.
- The same method shows that $\sqrt[3]{2}$, $\sqrt{3}$ or $\log_{10} 2$ are irrational; for $\log_{10} 2 = \dfrac{p}{q}$ we would get $10^p = 2^q$, which is impossible since $5$ divides the left-hand side and not the right-hand side.
- There are "many more" irrational numbers than rational ones: $\Q$ is countable, $\R \setminus \Q$ is not, and both are dense in $\R$.

See also: [e and π are irrational: proofs](/en/irrationality-of-e-and-pi-proof), [Bézout's identity and Euclid's lemma: proofs](/en/bezout-identity-and-euclid-lemma-proof) and [Eisenstein's criterion](/en/eisenstein-criterion-proof), which proves that $\sqrt[n]{p}$ is irrational for every prime $p$ and every $n \geq 2$.
