---
title: Extreme value theorem and Heine–Cantor theorem: proofs
kind: proof
french: bornes-atteintes-et-theoreme-de-heine
levels: First year of university (L1, MPSI)
description: Proofs that a continuous function on a closed bounded interval is bounded, attains its bounds and is uniformly continuous (Heine–Cantor).
updated: 2026-12-25
---

## Statement

> **Theorem.** Let $f : [a, b] \to \R$ be continuous on a closed bounded interval.
>
> 1. (**Extreme value theorem**) $f$ is bounded and attains its bounds: there exist $c, d \in [a, b]$ such that $f(c) = \min_{[a, b]} f$ and $f(d) = \max_{[a, b]} f$.
> 2. (**Heine–Cantor**) $f$ is uniformly continuous: for every $\varepsilon > 0$ there exists $\delta > 0$ such that, for all $x, y \in [a, b]$, $|x - y| \leq \delta \implies |f(x) - f(y)| \leq \varepsilon$.

Together with the intermediate value theorem: the image of a closed bounded interval under a continuous function is a closed bounded interval.

## Idea

Both proofs argue by contradiction and build a sequence of points of the interval; the Bolzano–Weierstrass theorem extracts a convergent subsequence, whose limit stays in $[a, b]$ because a closed interval is closed, and continuity at that point gives the contradiction.

## Proof

**1. $f$ is bounded.** Suppose $f$ is not bounded above. For every $n \in \N$ there is $x_n \in [a, b]$ with $f(x_n) \geq n$. The sequence $(x_n)$ is bounded; by Bolzano–Weierstrass it has a subsequence $(x_{\varphi(n)})$ converging to some $\ell$, and $\ell \in [a, b]$ by letting $n \to \infty$ in $a \leq x_{\varphi(n)} \leq b$. By continuity, $f(x_{\varphi(n)}) \to f(\ell)$, whereas $f(x_{\varphi(n)}) \geq \varphi(n) \geq n \to +\infty$: a contradiction. So $f$ is bounded above; likewise, it is bounded below.

**1. $f$ attains its supremum.** Let $M = \sup_{[a, b]} f$, which exists by the above. By the characterization of the supremum, for every $n \geq 1$ there is $x_n \in [a, b]$ with $M - \dfrac{1}{n} < f(x_n) \leq M$. As above, a subsequence $(x_{\varphi(n)})$ converges to some $d \in [a, b]$, and by continuity $f(x_{\varphi(n)}) \to f(d)$. But $f(x_{\varphi(n)}) \to M$ by squeezing. Hence $f(d) = M$. The minimum is handled the same way, or by applying this result to $-f$.

**2. Heine–Cantor theorem.** Suppose $f$ is not uniformly continuous: there is $\varepsilon > 0$ such that for every $\delta > 0$ there are $x, y \in [a, b]$ with $|x - y| \leq \delta$ and $|f(x) - f(y)| > \varepsilon$. Taking $\delta = \dfrac{1}{n}$, we get two sequences $(x_n)$, $(y_n)$ in $[a, b]$ with

$$
\lvert x_n - y_n \rvert \leq \frac{1}{n} \qquad \text{and} \qquad |f(x_n) - f(y_n)| > \varepsilon.
$$

By Bolzano–Weierstrass, a subsequence $(x_{\varphi(n)})$ converges to some $\ell \in [a, b]$. Then $y_{\varphi(n)} \to \ell$ too, since $|y_{\varphi(n)} - x_{\varphi(n)}| \leq \dfrac{1}{\varphi(n)} \to 0$. By continuity of $f$ at $\ell$, $f(x_{\varphi(n)}) - f(y_{\varphi(n)}) \to f(\ell) - f(\ell) = 0$, which contradicts $|f(x_{\varphi(n)}) - f(y_{\varphi(n)})| > \varepsilon$ for every $n$.

## Remarks

- **The closed bounded interval is essential.** On $(0, 1]$, $x \mapsto \dfrac{1}{x}$ is continuous but unbounded, and $x \mapsto \sin \dfrac{1}{x}$ is bounded but not uniformly continuous. On $[0, +\infty)$, $x \mapsto x^2$ is not uniformly continuous.
- **Why Heine matters.** It is the argument showing that a continuous function on a closed interval is Riemann integrable, and that it is a uniform limit of step functions or piecewise linear functions.
- **Generalization.** Both statements hold for a continuous function on a **compact** subset of a metric space, with the same proof: the Bolzano–Weierstrass property is the sequential definition of compactness.
- These are existence theorems: they do not say where the maximum is attained. To find it, study the interior critical points ($f'(x) = 0$) and the endpoints $a$ and $b$.

See also: [Bolzano–Weierstrass theorem: statement and proof](/en/bolzano-weierstrass-theorem-proof), [Limits and continuity](/en/limits-and-continuity) and [Riemann sums: proof of convergence and limits](/en/riemann-sums-convergence-proof).
