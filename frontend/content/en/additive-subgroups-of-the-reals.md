---
title: Additive subgroups of the real numbers are cyclic or dense: proof
kind: proof
french: sous-groupes-additifs-de-r
levels: Second year of university (L2, MP)
description: Proof that every subgroup of (R, +) is either of the form aZ or dense in R, with the corollary that Z + αZ is dense exactly when α is irrational, and the density of {cos n}.
---

## Statement

> **Theorem.** Let $G$ be a subgroup of $(\R, +)$. Then either there is a unique $a \geq 0$ such that $G = a\Z$, or $G$ is **dense** in $\R$.
>
> **Corollary.** For $\alpha \in \R$, the subgroup $\Z + \alpha\Z = \{ p + q\alpha : p, q \in \Z \}$ is dense in $\R$ if and only if $\alpha$ is irrational.

## Idea

Everything depends on $a = \inf \big( G \cap (0, +\infty) \big)$. If $a > 0$, it is an element of $G$ and every element of $G$ is a multiple of $a$, by a Euclidean division. If $a = 0$, $G$ contains arbitrarily small positive elements, and their multiples fill every interval.

## Proof

If $G = \{0\}$, then $G = 0\Z$. Assume $G \neq \{0\}$: if $x \in G$ is nonzero, $x$ or $-x$ is a positive element of $G$. The set $G_+ = G \cap (0, +\infty)$ is therefore nonempty and bounded below by $0$; let $a = \inf G_+ \geq 0$.

**Case $a > 0$.**

*$a$ belongs to $G$.* Otherwise, by the characterization of the infimum, there is $x \in G_+$ with $a < x < 2a$ (since $x \neq a$), then $y \in G_+$ with $a < y < x$. Then $x - y \in G$ and $0 < x - y < 2a - a = a$: an element of $G_+$ smaller than $a$, a contradiction.

*$G = a\Z$.* Since $a \in G$, all its integer multiples are in $G$: $a\Z \subset G$. Conversely, let $g \in G$ and $n = \left\lfloor \frac{g}{a} \right\rfloor$. Then $r = g - na \in G$ and $0 \leq r < a$. If $r > 0$, $r$ would be an element of $G_+$ smaller than $a$: so $r = 0$ and $g = na \in a\Z$.

The uniqueness of $a$ comes from the fact that $a$ is then the smallest positive element of $G$.

**Case $a = 0$.** Let $(x, y)$ be an open interval with $x < y$. Since $\inf G_+ = 0 < y - x$, there is $g \in G_+$ with $0 < g < y - x$. Let $n = \left\lfloor \frac{x}{g} \right\rfloor + 1$: then $n - 1 \leq \frac{x}{g} < n$, so

$$
x < ng \leq x + g < y.
$$

The element $ng$ of $G$ lies in $(x, y)$: $G$ meets every nonempty open interval, so it is dense in $\R$.

**Corollary.** If $\alpha = \frac{p}{q}$ with $p \in \Z$ and $q \geq 1$, then $\Z + \alpha\Z \subset \frac{1}{q}\Z$, which does not meet the interval $\left( 0, \frac{1}{q} \right)$: it is not dense. If $\alpha$ is irrational and $\Z + \alpha\Z = a\Z$ with $a \geq 0$, then $a > 0$ (since $1 \in a\Z$), and $1 = ma$, $\alpha = m'a$ for some integers $m \neq 0$ and $m'$, so $\alpha = \frac{m'}{m} \in \Q$: a contradiction. By the theorem, $\Z + \alpha\Z$ is dense.

## Remarks

- **Application.** $\pi$ is irrational, so $\Z + 2\pi\Z$ is dense in $\R$. For every $t \in \R$, there are therefore integers $p_k$, $q_k$ with $p_k + 2\pi q_k \to t$, hence $\cos p_k = \cos(p_k + 2\pi q_k) \to \cos t$: the set $\{ \cos n : n \in \Z \}$ is dense in $[-1, 1]$.
- **Subgroups of $\Z$.** The same proof, in the case $a > 0$, shows that the subgroups of $(\Z, +)$ are the $n\Z$, $n \in \N$: this is the starting point of arithmetic.
- The density of $\Q$ in $\R$ can also be derived directly: see [density of the rationals in the reals](/en/density-of-rationals-in-reals-proof).
