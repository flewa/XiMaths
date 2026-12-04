---
title: Vector spaces and linear maps
kind: sheet
french: applications-lineaires
levels: First year of university (L1, MPSI, PCSI)
description: First-year summary on linear algebra: subspaces, direct sums, linearly independent and spanning families, bases, dimension, Grassmann formula, linear maps, kernel and image, rank-nullity theorem, projections, linear forms, hyperplanes and affine subspaces.
---

## Setting and notation

Throughout this sheet, $\K = \R$ or $\C$, and $E$, $F$ are $\K$-vector spaces. We write $\mathcal{L}(E, F)$ for the set of linear maps from $E$ to $F$, and $\mathcal{L}(E) = \mathcal{L}(E, E)$.

## Subspaces

> **Definition.** A subset $G$ of $E$ is a **vector subspace** of $E$ if $0_E \in G$ and $\lambda x + \mu y \in G$ for all $x, y \in G$ and $\lambda, \mu \in \K$.

The intersection of a family of subspaces is a subspace; the union of two subspaces, in general, is not. The **span** of a subset $A$, written $\operatorname{span}(A)$, is the set of (finite) linear combinations of elements of $A$: it is the smallest subspace containing $A$. Examples of spaces: $\K^n$, $\K[X]$, $\mathcal{M}_{n,p}(\K)$, the space $\K^\Omega$ of functions from a set $\Omega$ to $\K$ (including $\K^\N$, the sequences), and the product $E \times F$ of two spaces.

> **Definition.** Let $G$ and $H$ be two subspaces of $E$. Their **sum** is $G + H = \{ x + y : x \in G, \ y \in H \}$. It is **direct**, written $G \oplus H$, if every vector of $G + H$ can be written uniquely as $x + y$ with $x \in G$ and $y \in H$; this holds if and only if $G \cap H = \{0_E\}$. The subspaces $G$ and $H$ are **complementary** in $E$ if $E = G \oplus H$.

## Families of vectors

A family $(x_1, \dots, x_p)$ of vectors of $E$ is **linearly independent** if $\sum_{i=1}^{p} \lambda_i x_i = 0$ implies $\lambda_1 = \dots = \lambda_p = 0$; **spanning** if every vector of $E$ is a linear combination of the $x_i$; it is a **basis** if it is linearly independent and spanning, that is, if every vector of $E$ can be written uniquely as a linear combination of the $x_i$. A family of nonzero polynomials with pairwise distinct degrees is linearly independent; $(1, X, \dots, X^n)$ is the standard basis of $\K_n[X]$.

## Finite dimension

A space $E$ is **finite-dimensional** if it has a finite spanning family.

> **Theorem (incomplete basis).** Let $E$ be finite-dimensional. Every linearly independent family of $E$ can be extended to a basis of $E$ with vectors taken from a given spanning family. In particular, $E$ has a basis, and all its bases have the same number of elements: the **dimension** of $E$, written $\dim E$.

> **Proposition.** Let $E$ have dimension $n$.
>
> 1. A linearly independent family of $E$ has at most $n$ elements; a spanning family has at least $n$.
> 2. A family of $n$ vectors is a basis if and only if it is linearly independent, if and only if it is spanning.
> 3. Every subspace $G$ of $E$ is finite-dimensional, $\dim G \leq n$, and $\dim G = n$ if and only if $G = E$.
> 4. Every subspace of $E$ has a complementary subspace.

Standard dimensions: $\dim \K^n = n$, $\dim \K_n[X] = n + 1$, $\dim \mathcal{M}_{n,p}(\K) = np$, $\dim(E \times F) = \dim E + \dim F$. The **rank** of a finite family $(x_1, \dots, x_p)$ is $\operatorname{rank}(x_1, \dots, x_p) = \dim \operatorname{span}(x_1, \dots, x_p)$. A basis **adapted** to a decomposition $E = G \oplus H$ is obtained by joining a basis of $G$ and a basis of $H$.

> **Grassmann formula.** If $G$ and $H$ are two finite-dimensional subspaces of $E$:
>
> $$
> \dim(G + H) = \dim G + \dim H - \dim(G \cap H).
> $$
>
> If $E$ is finite-dimensional: $E = G \oplus H$ if and only if $G \cap H = \{0_E\}$ and $\dim G + \dim H = \dim E$.

## Linear maps

> **Definition.** A map $u : E \to F$ is **linear** if $u(\lambda x + \mu y) = \lambda u(x) + \mu u(y)$ for all $x, y \in E$ and $\lambda, \mu \in \K$. Its **kernel** is $\ker u = \{ x \in E : u(x) = 0_F \}$ and its **image** is $\operatorname{Im} u = u(E)$; these are subspaces of $E$ and of $F$.

> **Proposition.** Let $u \in \mathcal{L}(E, F)$.
>
> 1. $u$ is injective if and only if $\ker u = \{0_E\}$.
> 2. If $(e_1, \dots, e_n)$ spans $E$, then $\big( u(e_1), \dots, u(e_n) \big)$ spans $\operatorname{Im} u$.
> 3. If $(e_1, \dots, e_n)$ is a basis of $E$, a linear map from $E$ to $F$ is entirely determined by the images of the $e_i$, which can be chosen arbitrarily in $F$.

When $\operatorname{Im} u$ is finite-dimensional, the **rank** of $u$ is $\operatorname{rank} u = \dim \operatorname{Im} u$. We have $\operatorname{rank}(v \circ u) \leq \min(\operatorname{rank} u, \operatorname{rank} v)$, and composing with an isomorphism does not change the rank. The image and the preimage of a subspace under $u$ are subspaces.

> **Proposition.** Let $E$ and $F$ be finite-dimensional.
>
> 1. $E$ and $F$ are **isomorphic** (there is a bijective linear map from $E$ onto $F$) if and only if $\dim E = \dim F$.
> 2. $\dim \mathcal{L}(E, F) = \dim E \times \dim F$.
> 3. If $E = E_1 \oplus E_2$, for all $u_1 \in \mathcal{L}(E_1, F)$ and $u_2 \in \mathcal{L}(E_2, F)$, there is a unique $u \in \mathcal{L}(E, F)$ that agrees with $u_1$ on $E_1$ and with $u_2$ on $E_2$.

> **Theorem (geometric form of the rank theorem).** If $S$ is a complementary subspace of $\ker u$ in $E$, then $u$ induces an isomorphism from $S$ onto $\operatorname{Im} u$.

> **Rank–nullity theorem.** If $E$ is finite-dimensional and $u \in \mathcal{L}(E, F)$, then $\operatorname{Im} u$ is finite-dimensional and
>
> $$
> \dim E = \dim \ker u + \operatorname{rank} u.
> $$

> **Corollary.** If $E$ and $F$ have the same finite dimension and $u \in \mathcal{L}(E, F)$, then $u$ is injective if and only if $u$ is surjective, if and only if $u$ is bijective. This holds in particular for $u \in \mathcal{L}(E)$ with $E$ finite-dimensional.

In infinite dimension, this is false: on $\K[X]$, differentiation $P \mapsto P'$ is surjective and not injective. In finite dimension, an endomorphism with a left or right inverse is invertible. The automorphisms of $E$ form a group under composition, the **general linear group** $GL(E)$; $\mathcal{L}(E)$ is a ring, noncommutative if $\dim E \geq 2$.

## Projections and reflections

> **Proposition.** Let $p \in \mathcal{L}(E)$ with $p \circ p = p$ (a **projection**). Then $E = \ker p \oplus \operatorname{Im} p$, and $p$ is the projection onto $\operatorname{Im} p$ along $\ker p$; moreover $\operatorname{Im} p = \ker(p - \mathrm{id}_E)$.
>
> Let $s \in \mathcal{L}(E)$ with $s \circ s = \mathrm{id}_E$ (a **reflection**, or symmetry). Then $E = \ker(s - \mathrm{id}_E) \oplus \ker(s + \mathrm{id}_E)$, and $s$ is the reflection across the first along the second.

## Linear forms and hyperplanes

A **linear form** on $E$ is an element of $\mathcal{L}(E, \K)$. A **hyperplane** of $E$ is the kernel of a nonzero linear form. If $E$ has finite dimension $n \geq 1$, the hyperplanes are exactly the subspaces of dimension $n - 1$.

> **Proposition.**
>
> 1. If $H$ is a hyperplane of $E$ and $D$ a line not contained in $H$, then $E = H \oplus D$. Conversely, every complementary subspace of a line is a hyperplane.
> 2. Two nonzero linear forms have the same kernel if and only if they are proportional: two equations of the same hyperplane are proportional.
> 3. In dimension $n$, the intersection of $m$ hyperplanes has dimension at least $n - m$; conversely, every subspace of dimension $n - m$ is the intersection of $m$ hyperplanes.

In a basis $(e_1, \dots, e_n)$, a hyperplane has an equation $a_1 x_1 + \dots + a_n x_n = 0$ with $(a_1, \dots, a_n) \neq 0$, where the $x_i$ are the **coordinate forms**. Examples: a vector line of $\R^2$ and a vector plane of $\R^3$ have one equation; a vector line of $\R^3$ has two.

## Affine subspaces

An **affine subspace** of $E$ is a subset of the form $a + F = \{ a + x : x \in F \}$, where $a \in E$ and $F$ is a vector subspace, its (unique) **direction**. We write $B = A + \vec{u}$ for $\overrightarrow{AB} = \vec{u}$. An affine hyperplane is an affine subspace whose direction is a hyperplane. The intersection of two affine subspaces is either empty or an affine subspace whose direction is the intersection of the directions.

> **Proposition (linear equations).** Let $u \in \mathcal{L}(E, F)$ and $b \in F$. The set of solutions of $u(x) = b$ is either empty, or the affine subspace $x_0 + \ker u$, where $x_0$ is a particular solution.

This result unifies linear systems, [linear differential equations](/en/linear-differential-equations) of order $1$ and $2$, arithmetico-geometric sequences and the search for interpolating polynomials.

In coordinates, linear maps become [matrices](/en/matrices).

## Common mistakes

- Confusing "complementary subspace" and "set complement": a complementary subspace is a subspace, and it is not unique.
- Deducing $E = \ker u \oplus \operatorname{Im} u$ from the rank–nullity theorem: this is false in general (for $u : (x, y) \mapsto (y, 0)$ on $\K^2$, $\ker u = \operatorname{Im} u$).
- Using "injective $\iff$ surjective" outside finite dimension, or between two spaces of different dimensions.
