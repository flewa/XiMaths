---
title: Rank–nullity theorem: statement and proof
kind: proof
french: theoreme-du-rang
levels: First year of university (L1, MPSI)
description: Proof of the rank–nullity theorem with a complement of the kernel, its matrix form, isomorphisms in finite dimension and counterexamples.
updated: 2026-12-15
---

## Statement

> **Rank–nullity theorem.** Let $E$ be a **finite-dimensional** vector space over a field $\K$, $F$ a vector space and $u : E \to F$ a linear map. Then $\operatorname{Im} u$ is finite-dimensional and
>
> $$
> \dim E = \dim \ker u + \operatorname{rank} u.
> $$
>
> More precisely, every complement $S$ of $\ker u$ in $E$ is isomorphic to $\operatorname{Im} u$ through the restriction of $u$.

## Idea

What $u$ "crushes" is the kernel. On a complement of the kernel, $u$ loses nothing: it is injective there, and it already reaches the whole image. The dimensions can then be read off this decomposition.

## Proof

Since $E$ is finite-dimensional, the subspace $\ker u$ has a complement $S$: $E = \ker u \oplus S$, hence $\dim E = \dim \ker u + \dim S$. Let $v : S \to \operatorname{Im} u$ be the restriction of $u$ to $S$, with values in $\operatorname{Im} u$; it is linear.

*$v$ is injective.* If $x \in S$ and $v(x) = u(x) = 0$, then $x \in \ker u \cap S = \{0\}$.

*$v$ is surjective.* Let $y \in \operatorname{Im} u$: $y = u(x)$ with $x \in E$. Write $x = k + s$ with $k \in \ker u$ and $s \in S$. Then $y = u(k) + u(s) = u(s) = v(s)$.

So $v$ is an isomorphism from $S$ onto $\operatorname{Im} u$. In particular $\operatorname{Im} u$ is finite-dimensional, and $\operatorname{rank} u = \dim \operatorname{Im} u = \dim S = \dim E - \dim \ker u$.

## Remarks

- **Matrix form.** For $A \in \mathcal{M}_{n,p}(\K)$, $p = \dim \ker A + \operatorname{rank} A$: the number of unknowns of a homogeneous system $AX = 0$ is the rank plus the dimension of the solution space.
- **Isomorphisms.** If $\dim E = \dim F$ is finite, then $u$ injective $\iff$ $u$ surjective $\iff$ $u$ bijective. For a square matrix, a left inverse (or a right inverse) is enough for it to be invertible.
- **It fails in infinite dimension.** On $\K[X]$, differentiation $P \mapsto P'$ is surjective but not injective, and $P \mapsto XP$ is injective but not surjective.
- The theorem does not say that $\ker u$ and $\operatorname{Im} u$ are complementary when $F = E$: for $u : (x, y) \mapsto (y, 0)$ on $\R^2$, $\ker u = \operatorname{Im} u = \R \times \{0\}$.

See also: [Vector spaces and linear maps](/en/vector-spaces-and-linear-maps) and [Matrices](/en/matrices).
