---
title: Normed vector spaces and topology
kind: sheet
french: espaces-vectoriels-normes
levels: Second year of university (L2, MP)
description: Summary on normed vector spaces: equivalent norms, open and closed sets, density, continuous linear maps, compactness and path-connectedness.
updated: 2026-12-15
---

## Setting and notation

Throughout this sheet, $\K = \R$ or $\C$ and $E$, $F$ are vector spaces over $\K$.

## Norms

> **Definition.** A **norm** on $E$ is a map $N : E \to \R_+$ such that, for all $x, y \in E$ and $\lambda \in \K$:
>
> 1. **separation:** $N(x) = 0 \implies x = 0$;
> 2. **homogeneity:** $N(\lambda x) = |\lambda| \, N(x)$;
> 3. **triangle inequality:** $N(x + y) \leq N(x) + N(y)$.

We often write $\|x\|$; the associated **distance** is $d(x, y) = \|x - y\|$. We always have $\big| \|x\| - \|y\| \big| \leq \|x - y\|$. The **open ball** with center $a$ and radius $r > 0$ is $B(a, r) = \{ x \in E : \|x - a\| < r \}$; the closed ball $B_f(a, r)$ is defined with $\leq$.

On $\K^n$, for $x = (x_1, \dots, x_n)$:

$$
\|x\|_1 = \sum_{i=1}^{n} |x_i|, \qquad \|x\|_2 = \left( \sum_{i=1}^{n} |x_i|^2 \right)^{1/2}, \qquad \|x\|_\infty = \max_{1 \leq i \leq n} |x_i|.
$$

> **Definition.** Two norms $N$ and $N'$ on $E$ are **equivalent** if there are $\alpha, \beta > 0$ such that $\alpha N \leq N' \leq \beta N$.

> **Theorem.** On a **finite-dimensional** vector space, [all norms are equivalent](/en/equivalence-of-norms-in-finite-dimension-proof).

In infinite dimension, this is false: on $\mathcal{C}([0, 1], \R)$, with $f_n(t) = t^n$, we have $\|f_n\|_\infty = 1$ and $\|f_n\|_1 = \int_0^1 |f_n| = \frac{1}{n+1}$, so there is no $\beta > 0$ with $\|\cdot\|_\infty \leq \beta \|\cdot\|_1$.

## Sequences

A sequence $(x_n)$ of elements of $E$ **converges** to $\ell \in E$ if $\|x_n - \ell\| \to 0$. In finite dimension, this notion does not depend on the norm, and a sequence converges if and only if each of its coordinate sequences in a basis converges.

## Topology

Let $A$ be a subset of $E$.

> **Definition.**
>
> 1. $A$ is **open** if, for every $a \in A$, there is $r > 0$ such that $B(a, r) \subset A$.
> 2. $A$ is **closed** if its complement $E \setminus A$ is open.
> 3. A point $x \in E$ is **adherent** to $A$ if some sequence of elements of $A$ converges to $x$; the **closure** $\overline{A}$ is the set of these points. $A$ is **dense** in $E$ if $\overline{A} = E$.

> **Proposition (sequential characterization of closed sets).** The subset $A$ is closed if and only if, for every sequence of elements of $A$ that converges in $E$, the limit belongs to $A$.

Any union of open sets is open, a **finite** intersection of open sets is open; dually for closed sets. In finite dimension, these notions do not depend on the norm.

## Limits and continuity

Let $A \subset E$, $f : A \to F$ and $a$ a point adherent to $A$. The function $f$ tends to $\ell \in F$ at $a$ if $\forall \varepsilon > 0, \ \exists \delta > 0, \ \forall x \in A, \ \|x - a\| \leq \delta \implies \|f(x) - \ell\| \leq \varepsilon$. The sequential characterization of limits and continuity still holds.

> **Proposition.** If $f : E \to F$ is continuous, the preimage under $f$ of an open (resp. closed) subset of $F$ is an open (resp. closed) subset of $E$.

Example: if $f : E \to \R$ is continuous, $\{ x \in E : f(x) > 0 \}$ is open and $\{ x \in E : f(x) = 0 \}$ is closed.

> **Theorem (continuity of linear maps).** Let $u \in \mathcal{L}(E, F)$. The map $u$ is continuous on $E$ if and only if there is $C \geq 0$ such that $\|u(x)\| \leq C \|x\|$ for every $x \in E$. If $E$ is **finite-dimensional**, every linear map from $E$ to $F$ is continuous.

## Compactness

> **Definition.** A subset $K$ of $E$ is **compact** if every sequence of elements of $K$ has a subsequence that converges to an element of $K$.

> **Proposition.** A compact subset is closed and bounded.

> **Theorem.** If $E$ is **finite-dimensional**, the compact subsets of $E$ are exactly the closed bounded subsets.

In infinite dimension, the closed unit ball is never compact.

> **Theorem.** Let $K$ be a compact subset of $E$ and $f : K \to F$ continuous.
>
> 1. $f(K)$ is compact.
> 2. **([extreme value theorem](/en/extreme-value-theorem-and-heine-theorem-proof))** If $F = \R$ and $K \neq \varnothing$, $f$ is bounded and attains its bounds.
> 3. **(Heine)** $f$ is uniformly continuous on $K$.

## Path-connectedness

A subset $A$ of $E$ is **path-connected** if, for all $x, y \in A$, there is a continuous map $\gamma : [0, 1] \to A$ with $\gamma(0) = x$ and $\gamma(1) = y$. Convex subsets are path-connected; the path-connected subsets of $\R$ are the intervals.

> **Theorem (intermediate values).** The image of a path-connected set under a continuous map is path-connected. In particular, if $A$ is path-connected and $f : A \to \R$ is continuous, $f(A)$ is an interval.

## Common mistakes

- Using the equivalence of norms, or "closed and bounded $\iff$ compact", in infinite dimension.
- Believing that a set that is not open is closed: $[0, 1)$ is neither open nor closed in $\R$, and $\R$ is both open and closed.
- Forgetting that an intersection of infinitely many open sets need not be open: $\bigcap_{n \geq 1} \left( -\frac{1}{n}, \frac{1}{n} \right) = \{0\}$.

See also: [Hölder's and Minkowski's inequalities](/en/holder-and-minkowski-inequalities-proof).
