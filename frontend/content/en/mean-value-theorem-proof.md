---
title: Rolle's theorem and the mean value theorem: proofs
kind: proof
french: theoreme-de-rolle-et-accroissements-finis
levels: First year of university (L1, MPSI)
description: Proofs of Rolle's theorem and the mean value theorem, with their consequences and the counterexamples that show why each hypothesis matters.
updated: 2026-12-23
---

## Statement

> **Rolle's theorem.** Let $a < b$ and $f : [a, b] \to \R$ be continuous on $[a, b]$ and differentiable on $(a, b)$, with $f(a) = f(b)$. Then there exists $c \in (a, b)$ such that $f'(c) = 0$.

> **Mean value theorem.** Let $a < b$ and $f : [a, b] \to \R$ be continuous on $[a, b]$ and differentiable on $(a, b)$. Then there exists $c \in (a, b)$ such that
>
> $$
> f(b) - f(a) = f'(c)(b - a).
> $$

Geometrically: at some point, the tangent line is parallel to the chord joining the endpoints of the graph.

## Idea

A continuous function on a closed bounded interval attains its bounds; if it takes the same value at both ends, one of its extrema is attained inside, where the derivative vanishes. For the mean value theorem, subtract from $f$ the affine function joining the endpoints, and apply Rolle.

## Proof

**Lemma (interior extremum).** If $f$ is differentiable at a point $c$ inside its interval of definition and has a local maximum there, then $f'(c) = 0$. Indeed, for small $h > 0$, $\dfrac{f(c + h) - f(c)}{h} \leq 0$, so in the limit $f'(c) \leq 0$; for small $h < 0$, the same quotient is nonnegative, so $f'(c) \geq 0$. The same holds for a local minimum.

**Rolle's theorem.** The function $f$ is continuous on the closed interval $[a, b]$: it is bounded there and attains its bounds $m = \min f$ and $M = \max f$.

- If $m = M$, $f$ is constant and $f'(c) = 0$ for every $c \in (a, b)$.
- Otherwise $m < M$, and at least one of these two values differs from $f(a) = f(b)$; say $M$, the other case being similar. The maximum is then attained at a point $c$ which is neither $a$ nor $b$, so $c \in (a, b)$, and the lemma gives $f'(c) = 0$.

**Mean value theorem.** For $x \in [a, b]$, let

$$
g(x) = f(x) - f(a) - \frac{f(b) - f(a)}{b - a} (x - a).
$$

The function $g$ is continuous on $[a, b]$, differentiable on $(a, b)$, and $g(a) = g(b) = 0$. By Rolle's theorem there is $c \in (a, b)$ with $g'(c) = f'(c) - \dfrac{f(b) - f(a)}{b - a} = 0$, which is the claim.

## Remarks

- **Monotonicity.** On an interval $I$, if $f' \geq 0$ then $f$ is nondecreasing: for $x < y$ in $I$, $f(y) - f(x) = f'(c)(y - x) \geq 0$. If $f' = 0$ on $I$, $f$ is constant.
- **Mean value inequality.** If $|f'| \leq M$ on $I$, then $|f(y) - f(x)| \leq M |y - x|$: $f$ is $M$-Lipschitz. This inequality still holds for complex-valued or vector-valued functions, whereas the equality fails for them.
- **Rolle's theorem fails for complex-valued functions**: $t \mapsto e^{it}$ equals $1$ at $0$ and at $2\pi$, but its derivative $ie^{it}$ never vanishes.
- The hypotheses matter: $x \mapsto |x|$ on $[-1, 1]$ takes the same value at both ends, but is not differentiable at $0$, and its derivative never vanishes.

See also: [Differentiation and convexity](/en/differentiation-and-convexity), [Darboux's theorem for derivatives: two proofs](/en/darboux-theorem-derivatives-proof) and [Taylor's formula with integral remainder: proof](/en/taylor-formula-with-integral-remainder-proof).
