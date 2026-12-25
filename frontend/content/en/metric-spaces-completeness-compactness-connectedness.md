---
title: Complete and compact metric spaces: summary
kind: sheet
french: espaces-metriques
levels: Third year of university (L3)
description: Complete and compact metric spaces: Cauchy sequences, Banach fixed point, Baire, Borel–Lebesgue, Heine, then connectedness, with common mistakes.
updated: 2026-12-21
---

## Setting and notation

A **metric** on a set $E$ is a map $d : E \times E \to \R_+$ such that, for all $x, y, z \in E$: $d(x, y) = 0 \iff x = y$, $d(x, y) = d(y, x)$ and $d(x, z) \leq d(x, y) + d(y, z)$. We write $B(a, r) = \{x \in E : d(a, x) < r\}$ for the open ball. A subset $U$ is **open** if it contains a ball centered at each of its points, **closed** if its complement is open. Every normed vector space is a metric space for $d(x, y) = \|x - y\|$, and every subset of a metric space is one for the induced metric.

## Sequences and continuity

A sequence $(x_n)$ converges to $\ell$ if $d(x_n, \ell) \to 0$; the limit is unique. A subset $F$ is closed if and only if every sequence of $F$ that converges in $E$ has its limit in $F$.

> **Definition.** Let $f : (E, d) \to (E', d')$.
>
> 1. $f$ is **continuous** at $a$ if $\forall \varepsilon > 0, \ \exists \delta > 0, \ d(x, a) < \delta \implies d'(f(x), f(a)) < \varepsilon$.
> 2. $f$ is **uniformly continuous** if the same $\delta$ works for every point $a$.
> 3. $f$ is **$k$-Lipschitz** if $d'(f(x), f(y)) \leq k \, d(x, y)$ for all $x, y$.

Lipschitz $\implies$ uniformly continuous $\implies$ continuous. The function $f$ is continuous if and only if the preimage of every open set is open, if and only if it maps convergent sequences to convergent sequences.

## Completeness

A sequence $(x_n)$ is **Cauchy** if $\forall \varepsilon > 0, \ \exists N, \ \forall p, q \geq N, \ d(x_p, x_q) < \varepsilon$. Every convergent sequence is Cauchy; the space is **complete** if the converse holds.

- $\R^n$ and every finite-dimensional normed vector space are complete; $\Q$ is not.
- A subset of a complete space is complete if and only if it is closed.
- A Cauchy sequence with a cluster point converges to it.
- $\big(\mathcal{C}([a, b]), \|\cdot\|_\infty\big)$ is complete: a [uniform limit of continuous functions is continuous](/en/uniform-limit-of-continuous-functions-proof). By contrast, $\big(\mathcal{C}([0, 1]), \|\cdot\|_1\big)$ is not complete.

> **Theorem ([Banach fixed point](/en/banach-fixed-point-theorem-proof)).** Let $(E, d)$ be complete and $f : E \to E$ a $k$-Lipschitz map with $k < 1$. Then $f$ has a unique fixed point $a$, and for every $x_0 \in E$, the sequence $x_{n+1} = f(x_n)$ converges to $a$ with $d(x_n, a) \leq \dfrac{k^n}{1 - k} d(x_1, x_0)$.

> **Theorem (Baire).** In a complete space, a countable intersection of dense open sets is dense. Equivalently, a countable union of closed sets with empty interior has empty interior.

Consequences: $\R$ is uncountable; $\Q$ is not a countable intersection of open subsets of $\R$; an infinite-dimensional Banach space has no countable basis.

## Compactness

> **Definition.** A metric space $K$ is **compact** if every cover of $K$ by open sets has a finite subcover (Borel–Lebesgue property).

> **Theorem.** For a metric space $K$, the following are equivalent:
>
> 1. $K$ is compact;
> 2. every sequence of $K$ has a subsequence converging in $K$ ([Bolzano–Weierstrass](/en/bolzano-weierstrass-theorem-proof));
> 3. $K$ is complete and **totally bounded**: for every $\varepsilon > 0$, $K$ is covered by finitely many balls of radius $\varepsilon$.

- A compact set is closed and bounded; a closed subset of a compact set is compact.
- In $\R^n$, and more generally in finite dimension, the compact sets are exactly the closed bounded sets.
- In infinite dimension, the closed unit ball is never compact (Riesz's theorem).
- A finite product of compact sets is compact.

> **Theorem.** Let $f : K \to E'$ be continuous, with $K$ compact.
>
> 1. $f(K)$ is compact. If $E' = \R$, $f$ is bounded and attains its bounds.
> 2. (**Heine**) $f$ is uniformly continuous.
> 3. If $f$ is bijective, its inverse is continuous: $f$ is a homeomorphism.

## Connectedness

> **Definition.** $E$ is **connected** if it is not the union of two disjoint nonempty open sets; equivalently, if every continuous function from $E$ to $\{0, 1\}$ is constant. It is **path-connected** if any two points are joined by a continuous path $\gamma : [0, 1] \to E$.

- The connected subsets of $\R$ are the intervals.
- The image of a connected set under a continuous map is connected: this is the [intermediate value theorem](/en/intermediate-value-theorem-proof).
- Path-connected $\implies$ connected; the converse is false in general, but true for an **open** subset of a normed vector space.
- The closure of a connected subset is connected.

Example: $\R$ and $\R^2$ are not homeomorphic, since $\R^2$ minus a point is connected while $\R$ minus a point is not.

## Common mistakes

- Closed and bounded does not imply compact in infinite dimension, nor in an arbitrary metric space: on $\R$ with $d(x, y) = \min(|x - y|, 1)$, $\R$ is closed and bounded, but not compact.
- Completeness depends on the metric, not only on the topology: $(0, 1)$ is homeomorphic to $\R$, which is complete, but $(0, 1)$ is not.
- For the Banach fixed point theorem, $d(f(x), f(y)) < d(x, y)$ is not enough without compactness: $x \mapsto x + \dfrac{1}{x}$ on $[1, +\infty)$ has no fixed point.
- A Cauchy sequence does not necessarily converge: the space must be complete.

See also: [Baire category theorem: proof and applications](/en/baire-category-theorem-proof) and [Banach fixed-point theorem: proof](/en/banach-fixed-point-theorem-proof).
