---
title: Chinese remainder theorem: proof and worked example
kind: proof
french: theoreme-des-restes-chinois
levels: Second year of university (L2, MP)
description: Proof of the Chinese remainder theorem for coprime moduli, as congruences and as a ring isomorphism, with the explicit solution from Bézout.
updated: 2026-12-15
---

## Statement

> **Theorem (Chinese remainder theorem).** Let $m, n \geq 1$ be two **coprime** integers.
>
> 1. For all $a, b \in \Z$, the system $x \equiv a \pmod{m}$, $x \equiv b \pmod{n}$ has solutions, and they form a single class modulo $mn$. If $um + vn = 1$ is a Bézout identity, $x_0 = a v n + b u m$ is a solution.
> 2. The map $\theta : \Z/mn\Z \to \Z/m\Z \times \Z/n\Z$, $\overline{k} \mapsto (\overline{k}, \overline{k})$, is a ring isomorphism.

## Idea

Solving the system amounts to showing that $\theta$ is surjective. It is injective thanks to Gauss's lemma, and both rings have the same number of elements, $mn$: so it is bijective. Bézout's identity also gives the solution explicitly.

## Proof

**$\theta$ is a well-defined ring homomorphism.** If $k \equiv k' \pmod{mn}$, then $k \equiv k' \pmod{m}$ and $k \equiv k' \pmod{n}$, since $m$ and $n$ divide $mn$: the image does not depend on the chosen representative. It preserves sums, products and the unit, because reduction modulo $m$ and reduction modulo $n$ do.

**$\theta$ is injective.** If $\theta(\overline{k}) = (\overline{0}, \overline{0})$, then $m \mid k$ and $n \mid k$. Write $k = mq$; since $n$ divides $mq$ and is coprime to $m$, Gauss's lemma gives $n \mid q$, so $mn \mid k$ and $\overline{k} = \overline{0}$ in $\Z/mn\Z$. The kernel of the additive group homomorphism $\theta$ is zero.

**$\theta$ is bijective.** Both sets have $mn$ elements, and an injective map between two finite sets of the same size is bijective. Part 2 is proved.

**The system.** Part 1 restates part 2: there is a unique class $\overline{x} \in \Z/mn\Z$ with $\theta(\overline{x}) = (\overline{a}, \overline{b})$, that is, the solutions of the system exist and are exactly the integers of one class modulo $mn$. Let us check the explicit solution: from $um + vn = 1$, we get $vn \equiv 1 \pmod{m}$ and $um \equiv 1 \pmod{n}$. Therefore

$$
x_0 = a \, vn + b \, um \equiv a \times 1 + b \times 0 = a \pmod{m}, \qquad x_0 \equiv a \times 0 + b \times 1 = b \pmod{n}.
$$

## Remarks

- **Example.** Find $x$ with $x \equiv 2 \pmod{3}$, $x \equiv 3 \pmod{5}$ and $x \equiv 2 \pmod{7}$ (Sunzi's problem, 3rd century). The first two conditions give $x \equiv 8 \pmod{15}$; since $15 \equiv 1 \pmod{7}$, look for $x = 8 + 15j$ with $8 + j \equiv 2 \pmod{7}$, that is $j \equiv 1 \pmod{7}$. The solutions are the $x \equiv 23 \pmod{105}$.
- **Several moduli.** By induction, the theorem extends to integers $n_1, \dots, n_r$ that are **pairwise** coprime: $\Z/n_1 \cdots n_r\Z \simeq \Z/n_1\Z \times \dots \times \Z/n_r\Z$.
- **Euler's totient.** A ring isomorphism maps units onto units, so $(\Z/mn\Z)^\times$ is in bijection with $(\Z/m\Z)^\times \times (\Z/n\Z)^\times$, and Euler's totient satisfies $\varphi(mn) = \varphi(m) \varphi(n)$ for coprime $m$ and $n$. With $\varphi(p^k) = p^k - p^{k-1}$, this gives $\varphi(n) = n \prod_{p \mid n} \left( 1 - \frac{1}{p} \right)$.
- **The assumption matters.** Without it, the system may have no solution: $x \equiv 0 \pmod{2}$ and $x \equiv 1 \pmod{4}$ are incompatible.

See also: [Bézout's identity and Euclid's lemma: proofs](/en/bezout-identity-and-euclid-lemma-proof) and [Number theory in the integers](/en/number-theory-in-the-integers).
