---
title: Density of the rationals and of the irrationals in ℝ: proof
kind: proof
french: densite-de-q-dans-r
levels: First year of university (L1, MPSI)
description: Proof that between two real numbers there is always a rational and an irrational number, with the Archimedean property and the floor function.
updated: 2026-12-15
---

## Statement

> **Theorem.** Between two distinct real numbers there is always a rational and an irrational number: for all real numbers $x < y$, there exist $r \in \Q$ and $s \in \R \setminus \Q$ such that $x < r < y$ and $x < s < y$.

Equivalently, every real number is the limit of a sequence of rational numbers, and of a sequence of irrational numbers.

## Idea

Choose a denominator $q$ large enough for the step $\dfrac{1}{q}$ to be smaller than the gap $y - x$: one of the points $\dfrac{p}{q}$ must then fall between $x$ and $y$. The two tools are the Archimedean property and the floor function.

## Proof

**Archimedean property.** For every real $\varepsilon > 0$ and every real $A$, there is an integer $n$ with $n\varepsilon > A$. Otherwise the set $\{n\varepsilon : n \in \N\}$ would be bounded above; let $M$ be its supremum. Then $M - \varepsilon$ is not an upper bound: $n\varepsilon > M - \varepsilon$ for some $n$, so $(n + 1)\varepsilon > M$, a contradiction. This is where the existence of suprema in $\R$ is used.

**A rational between $x$ and $y$.** Since $y - x > 0$, the Archimedean property gives an integer $q \geq 1$ with $q(y - x) > 1$. Let $p = \lfloor qx \rfloor + 1$, where $\lfloor \cdot \rfloor$ is the floor function. By definition of the floor function,

$$
p - 1 \leq qx < p, \qquad \text{so} \qquad qx < p \leq qx + 1 < qx + q(y - x) = qy.
$$

Dividing by $q > 0$: $x < \dfrac{p}{q} < y$, and $r = \dfrac{p}{q}$ is rational.

**An irrational between $x$ and $y$.** Apply the above to $x - \sqrt{2} < y - \sqrt{2}$: there is a rational $r$ with $x - \sqrt{2} < r < y - \sqrt{2}$. Then $s = r + \sqrt{2}$ satisfies $x < s < y$, and $s$ is irrational: otherwise $\sqrt{2} = s - r$ would be rational, which is false (see the [proof that √2 is irrational](/en/proof-that-sqrt-2-is-irrational)).

**Sequences.** For $x \in \R$ and $n \geq 1$, choose a rational $r_n$ in $\left( x - \dfrac{1}{n}, x \right)$: then $r_n \to x$. Likewise with irrationals. Explicitly, $r_n = \dfrac{\lfloor 10^n x \rfloor}{10^n}$, the decimal truncation of $x$, is a sequence of rationals tending to $x$, since $0 \leq x - r_n < 10^{-n}$.

## Remarks

- Each interval $(x, y)$ actually contains **infinitely many** rationals and irrationals: just start again in $(x, r)$.
- **Density and continuity.** Two continuous functions on $\R$ that agree on $\Q$ are equal. This is how one shows that the continuous solutions of $f(x + y) = f(x) + f(y)$ are the maps $x \mapsto ax$: first $f(r) = f(1) r$ for $r \in \Q$, then conclude by density.
- **Dense but small.** $\Q$ is dense in $\R$ but countable, and has Lebesgue measure zero: it can be covered by intervals of total length as small as we like. $\R \setminus \Q$ is dense too, and "much larger": it is uncountable.
- More generally, an additive subgroup of $\R$ is either of the form $a\Z$ or dense: see [additive subgroups of the reals](/en/additive-subgroups-of-the-reals). For instance, $\Z + \sqrt{2}\Z$ is dense in $\R$.

See also: [Cantor's diagonal argument: ℝ is uncountable](/en/cantor-diagonal-argument-proof).
