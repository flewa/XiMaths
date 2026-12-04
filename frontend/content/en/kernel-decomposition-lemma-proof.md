---
title: Kernel decomposition lemma (primary decomposition): proof
kind: proof
french: lemme-des-noyaux
levels: Second year of university (L2, MP)
description: Proof of the kernel decomposition lemma: for pairwise coprime polynomials, the kernel of P(u) is the direct sum of the kernels of the factors, with projections that are polynomials in u.
---

## Statement

> **Theorem (kernel decomposition lemma).** Let $E$ be a vector space over $\K$, $u \in \mathcal{L}(E)$, and $P_1, \dots, P_r \in \K[X]$ pairwise coprime, with product $P = P_1 \cdots P_r$. Then
>
> $$
> \ker P(u) = \bigoplus_{i=1}^{r} \ker P_i(u).
> $$
>
> Moreover, the projections associated with this decomposition are polynomials in $u$.

No assumption on the dimension is needed. This is the key step of the primary decomposition theorem.

## Idea

A Bézout relation $U_1 P_1 + U_2 P_2 = 1$, evaluated at $u$, directly builds the decomposition of each vector: $x = U_2(u) P_2(u)(x) + U_1(u) P_1(u)(x)$. Treat two factors, then conclude by induction.

## Proof

We use two facts: $Q \mapsto Q(u)$ is a ring homomorphism from $\K[X]$ to $\mathcal{L}(E)$, so $(AB)(u) = A(u) \circ B(u)$; and two polynomials in $u$ commute, since $A(u) \circ B(u) = (AB)(u) = (BA)(u) = B(u) \circ A(u)$.

**Two factors.** Let $P_1$ and $P_2$ be coprime and $P = P_1 P_2$. By [Bézout's identity](/en/bezout-identity-and-euclid-lemma-proof), there are $U_1, U_2 \in \K[X]$ with $U_1 P_1 + U_2 P_2 = 1$, hence

$$
U_1(u) \circ P_1(u) + U_2(u) \circ P_2(u) = \mathrm{id}_E. \qquad (\ast)
$$

*Inclusion.* If $x \in \ker P_1(u)$, then $P(u)(x) = P_2(u)\big( P_1(u)(x) \big) = 0$. So $\ker P_1(u) \subset \ker P(u)$, and likewise for $P_2$.

*The sum is direct.* If $x \in \ker P_1(u) \cap \ker P_2(u)$, applying $(\ast)$ to $x$ gives $x = U_1(u)\big( P_1(u)(x) \big) + U_2(u)\big( P_2(u)(x) \big) = 0$.

*The sum is the whole of $\ker P(u)$.* Let $x \in \ker P(u)$. Let $x_1 = U_2(u) P_2(u)(x)$ and $x_2 = U_1(u) P_1(u)(x)$, so that $x = x_1 + x_2$ by $(\ast)$. Then

$$
P_1(u)(x_1) = U_2(u)\big( P_1(u) P_2(u)(x) \big) = U_2(u)\big( P(u)(x) \big) = 0,
$$

so $x_1 \in \ker P_1(u)$; likewise $x_2 \in \ker P_2(u)$. Hence $\ker P(u) = \ker P_1(u) \oplus \ker P_2(u)$, and the projection onto $\ker P_1(u)$ along $\ker P_2(u)$ is the restriction of $U_2(u) P_2(u)$: a polynomial in $u$.

**Induction on $r$.** The case $r = 1$ is obvious and the case $r = 2$ has just been treated. Assume the result for $r - 1 \geq 2$ factors, and let $P_1, \dots, P_r$ be pairwise coprime. The polynomial $P_1$ is coprime to $Q = P_2 \cdots P_r$: a product of polynomials coprime to $P_1$ is coprime to $P_1$ (a consequence of Euclid's lemma). The case $r = 2$ gives

$$
\ker P(u) = \ker P_1(u) \oplus \ker Q(u),
$$

and the induction hypothesis, applied to $P_2, \dots, P_r$, gives $\ker Q(u) = \bigoplus_{i=2}^{r} \ker P_i(u)$. By associativity of direct sums, $\ker P(u) = \bigoplus_{i=1}^{r} \ker P_i(u)$. The projections are compositions of polynomials in $u$, hence polynomials in $u$.

## Remarks

- If $P$ annihilates $u$, then $\ker P(u) = E$: we get a decomposition of the whole space into subspaces invariant under $u$. This is the starting point of the characterization of diagonalizable endomorphisms and of generalized eigenspaces.
- The hypothesis "pairwise coprime" is essential: for $u = 0$ and $P_1 = P_2 = X$, $\ker P_1(u) = \ker P_2(u) = E$, and the sum is not direct as soon as $E \neq \{0\}$.
