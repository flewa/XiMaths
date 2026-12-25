---
title: A uniform limit of continuous functions is continuous: proof
kind: proof
french: continuite-limite-uniforme
levels: Second year of university (L2, MP)
description: The epsilon-over-three proof that a uniform limit of continuous functions is continuous, and why pointwise convergence is not enough.
updated: 2026-12-15
---

## Statement

> **Theorem.** Let $A$ be a subset of a normed vector space $E$, $a \in A$, and $(f_n)$ a sequence of functions from $A$ to $\K$ converging **uniformly** on $A$ to $f$. If each $f_n$ is continuous at $a$, then $f$ is continuous at $a$. In particular, every uniform limit on $A$ of continuous functions on $A$ is continuous on $A$.

Uniform convergence means: $\sup_{x \in A} |f_n(x) - f(x)| \to 0$.

## Idea

Go from $f(x)$ to $f(a)$ through $f_N$: $f(x) - f(a) = \big( f(x) - f_N(x) \big) + \big( f_N(x) - f_N(a) \big) + \big( f_N(a) - f(a) \big)$. Uniform convergence controls the first and last terms **independently of $x$**, continuity of $f_N$ controls the middle one. This is the "$\varepsilon / 3$" argument.

## Proof

Let $\varepsilon > 0$.

**Choice of $N$.** By uniform convergence there is $N \in \N$ such that $|f_N(y) - f(y)| \leq \frac{\varepsilon}{3}$ for **every** $y \in A$. Fix this integer $N$.

**Choice of $\delta$.** The function $f_N$ is continuous at $a$: there is $\delta > 0$ such that, for every $x \in A$ with $\|x - a\| \leq \delta$, $|f_N(x) - f_N(a)| \leq \frac{\varepsilon}{3}$.

**Conclusion.** For every $x \in A$ with $\|x - a\| \leq \delta$:

$$
\lvert f(x) - f(a) \rvert \leq |f(x) - f_N(x)| + |f_N(x) - f_N(a)| + |f_N(a) - f(a)| \leq \frac{\varepsilon}{3} + \frac{\varepsilon}{3} + \frac{\varepsilon}{3} = \varepsilon.
$$

So $f$ is continuous at $a$.

The first term is bounded **because** the integer $N$ works for all points of $A$ at once, including $x$, which is only chosen after $N$. With mere pointwise convergence, the integer would depend on $x$ and the argument would collapse.

## Remarks

- **Pointwise convergence is not enough.** The functions $f_n : x \mapsto x^n$ are continuous on $[0, 1]$ and converge pointwise to the function equal to $0$ on $[0, 1)$ and to $1$ at $1$: the limit is not continuous. By contraposition, the convergence is not uniform on $[0, 1]$.
- **Local version.** Continuity is a local property: it is enough for the convergence to be uniform on a neighborhood of each point, for instance on every closed bounded interval contained in an interval $I$, for the limit to be continuous on $I$. This is how one proves that $\zeta : s \mapsto \sum_{n \geq 1} n^{-s}$ is continuous on $(1, +\infty)$, with normal convergence on each $[a, +\infty)$, $a > 1$, but not on the whole of $(1, +\infty)$.
- The same argument gives the theorem for functions taking values in a finite-dimensional normed vector space.

See also: [Sequences and series of functions](/en/sequences-and-series-of-functions) and [Differentiating the limit of a sequence of functions: proof](/en/differentiating-the-limit-of-a-sequence-of-functions).
