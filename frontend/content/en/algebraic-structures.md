---
title: Algebraic structures: groups, rings and fields
kind: sheet
french: structures-algebriques
levels: First year of university (L1, MPSI)
description: First-year summary on algebraic structures: binary operations, groups and subgroups, homomorphisms, kernel and image, rings, units, integral domains, fields, subrings and ring homomorphisms.
---

## Setting and notation

A **binary operation** on a set $E$ is a map $E \times E \to E$, written $(x, y) \mapsto x * y$. It is **associative** if $(x * y) * z = x * (y * z)$, **commutative** if $x * y = y * x$. An element $e$ is an **identity** if $e * x = x * e = x$ for every $x$; it is then unique. An element $x$ is **invertible** if there is $y$ with $x * y = y * x = e$; for an associative operation, this inverse is unique, and if $x$ and $y$ are invertible, so is $x * y$, with inverse $y^{-1} * x^{-1}$. A subset $A$ is **closed** if $x * y \in A$ for all $x, y \in A$.

## Groups

> **Definition.** A **group** is a set $G$ with an associative operation, an identity element, and in which every element is invertible. It is **abelian** if its operation is commutative.

In multiplicative notation, we write $x^n$ ($n \in \Z$); in additive notation, $nx$. Examples: $(\Z, +)$, $(\Q, +)$, $(\R, +)$, $(\C, +)$; $(\Q^*, \times)$, $(\R^*, \times)$, $(\R_+^*, \times)$, $(\C^*, \times)$, $(\mathbb{U}, \times)$, $(\mathbb{U}_n, \times)$; the group $\mathfrak{S}_X$ of bijections of a set $X$, under composition, which is not abelian as soon as $X$ has at least three elements. The product $G_1 \times G_2$ of two groups, with the componentwise operation, is a group.

> **Proposition (subgroup test).** A subset $H$ of a group $G$ is a **subgroup** (a group for the induced operation) if and only if $H$ contains the identity and $x y^{-1} \in H$ for all $x, y \in H$.

Example: the subgroups of $(\Z, +)$ are the $n\Z$, $n \in \N$ (see [additive subgroups of the reals](/en/additive-subgroups-of-the-reals)).

> **Definition.** Let $G$ and $G'$ be two groups. A map $f : G \to G'$ is a **homomorphism** if $f(xy) = f(x) f(y)$ for all $x, y \in G$. Then $f(e) = e'$ and $f(x^{-1}) = f(x)^{-1}$. An **isomorphism** is a bijective homomorphism; its inverse is a homomorphism.

> **Proposition.** Let $f : G \to G'$ be a group homomorphism.
>
> 1. The image of a subgroup of $G$ and the preimage of a subgroup of $G'$ are subgroups.
> 2. The **kernel** $\ker f = \{ x \in G : f(x) = e' \}$ and the **image** $\operatorname{Im} f = f(G)$ are subgroups of $G$ and of $G'$.
> 3. $f$ is injective if and only if $\ker f = \{ e \}$.

Examples: $\exp : (\R, +) \to (\R_+^*, \times)$ is an isomorphism; $\theta \mapsto e^{i\theta}$ is a homomorphism from $(\R, +)$ onto $(\mathbb{U}, \times)$, with kernel $2\pi\Z$.

## Rings and fields

> **Definition.** A **ring** is a set $A$ with two operations $+$ and $\times$ such that $(A, +)$ is an abelian group, $\times$ is associative, distributive over $+$, and has an identity element $1_A$. The ring is **commutative** if $\times$ is.

Examples: $\Z$, $\Q$, $\R$, $\C$, the ring $\K[X]$ of polynomials, the ring $\mathcal{M}_n(\K)$ of square matrices, which is not commutative if $n \geq 2$. In a ring, $0_A \times x = 0_A$ for every $x$.

> **Proposition.** Let $A$ be a ring, $a, b \in A$ with $ab = ba$, and $n \in \N$. Then
>
> $$
> (a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^k b^{n-k} \qquad \text{and} \qquad a^n - b^n = (a - b) \sum_{k=0}^{n-1} a^k b^{n-1-k}.
> $$

The elements invertible for $\times$ form a group, the **group of units** of $A$: for instance $\{ -1, 1 \}$ for $\Z$, and $GL_n(\K)$ for $\mathcal{M}_n(\K)$.

A commutative ring $A$ is an **integral domain** if it is not $\{0\}$ and $ab = 0 \implies a = 0$ or $b = 0$. A **field** is a commutative ring, not $\{0\}$, in which every nonzero element is invertible: $\Q$, $\R$, $\C$. A field is an integral domain.

A subset $B$ of a ring $A$ is a **subring** if it contains $1_A$ and $x - y \in B$ and $xy \in B$ for all $x, y \in B$. A **ring homomorphism** $f : A \to A'$ satisfies $f(x + y) = f(x) + f(y)$, $f(xy) = f(x) f(y)$ and $f(1_A) = 1_{A'}$; a ring isomorphism is a bijective homomorphism. Example: complex conjugation is an isomorphism from the ring $\C$ to itself.

## Common mistakes

- Forgetting to check that a subset contains the identity before calling it a subgroup.
- Expanding $(a + b)^2$ as $a^2 + 2ab + b^2$ in a noncommutative ring without knowing that $ab = ba$.
- Writing "$ab = 0$ so $a = 0$ or $b = 0$" in $\mathcal{M}_n(\K)$, which has zero divisors.
- Believing that a group homomorphism $f$ satisfies $f(x + y) = f(x) + f(y)$ when the operations are multiplicative: the relation follows the operations of the two groups.
