---
title: Intermediate value theorem: statement and proof
kind: proof
french: theoreme-des-valeurs-intermediaires
levels: First year of university (L1, MPSI)
description: Proof of the intermediate value theorem by bisection, its equivalent form (the image of an interval is an interval) and its classic applications.
updated: 2026-12-23
---

## Statement

> **Intermediate value theorem.** Let $f : [a, b] \to \R$ be continuous, with $a < b$. For every real number $y$ between $f(a)$ and $f(b)$, there exists $c \in [a, b]$ such that $f(c) = y$.

Equivalent form: the image of an interval under a continuous function is an interval.

## Idea

Reduce to $f(a) \leq 0 \leq f(b)$ and look for a zero by **bisection**: cut the interval in half and keep the half at whose endpoints $f$ still changes sign. The two sequences of endpoints are adjacent, and their common limit is a zero by continuity.

## Proof

Replacing $f$ by $f - y$ or by $y - f$, we may assume $f(a) \leq 0 \leq f(b)$ and look for $c$ with $f(c) = 0$.

We build two sequences $(a_n)$ and $(b_n)$ by induction. Let $a_0 = a$ and $b_0 = b$. If $a_n$ and $b_n$ are built with $f(a_n) \leq 0 \leq f(b_n)$, let $m_n = \dfrac{a_n + b_n}{2}$:

- if $f(m_n) \leq 0$, set $a_{n+1} = m_n$ and $b_{n+1} = b_n$;
- otherwise $f(m_n) > 0$, and set $a_{n+1} = a_n$ and $b_{n+1} = m_n$.

In both cases, $f(a_{n+1}) \leq 0 \leq f(b_{n+1})$, $a_n \leq a_{n+1} \leq b_{n+1} \leq b_n$ and $b_{n+1} - a_{n+1} = \dfrac{b_n - a_n}{2}$.

The sequence $(a_n)$ is nondecreasing, $(b_n)$ is nonincreasing, and $b_n - a_n = \dfrac{b - a}{2^n} \to 0$: the two sequences are **adjacent**, so they converge to the same limit $c \in [a, b]$. By continuity of $f$ at $c$, $f(a_n) \to f(c)$ and $f(b_n) \to f(c)$. Letting $n \to \infty$ in the non-strict inequalities $f(a_n) \leq 0$ and $f(b_n) \geq 0$ gives $f(c) \leq 0$ and $f(c) \geq 0$, hence $f(c) = 0$.

*Interval form.* Let $I$ be an interval and $u < v$ two values of $f$ on $I$, $u = f(x)$ and $v = f(x')$. Applying the theorem to $f$ on the segment with endpoints $x$ and $x'$ shows that every $y \in [u, v]$ is a value of $f$: $f(I)$ is an interval.

## Remarks

- **Algorithm.** The proof is constructive: after $n$ steps, $c$ is known to within $\dfrac{b - a}{2^n}$. Ten steps divide the uncertainty by about a thousand.
- **Another proof, with the supremum.** With $f(a) \leq 0 \leq f(b)$, let $c = \sup\{x \in [a, b] : f(x) \leq 0\}$ and show by continuity that $f(c) = 0$. Both proofs rely on the completeness of $\R$; the theorem fails over $\Q$: $x \mapsto x^2 - 2$ changes sign on $[0, 2] \cap \Q$ without vanishing there.
- **Applications.** A real polynomial of odd degree has a real root; a continuous injective function on an interval is strictly monotonic; a continuous function from $[0, 1]$ to $[0, 1]$ has a fixed point (apply the theorem to $x \mapsto f(x) - x$).
- The converse fails: having the intermediate value property does not make a function continuous. A derivative always has it ([Darboux's theorem](/en/darboux-theorem-derivatives-proof)) without being continuous in general.

See also: [Limits and continuity](/en/limits-and-continuity), [Monotone convergence theorem for sequences: proof](/en/monotone-convergence-theorem-sequences-proof) and [Extreme value theorem and Heine–Cantor theorem: proofs](/en/extreme-value-theorem-and-heine-theorem-proof).
