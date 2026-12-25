---
title: Banach fixed-point theorem (contraction mapping): proof
kind: proof
french: theoreme-du-point-fixe
levels: Second year of university (L2, MP)
description: Proof of the contraction mapping theorem: existence and uniqueness of the fixed point, convergence of the iterates with a geometric error bound.
updated: 2026-12-16
---

## Statement

> **Theorem (Picard–Banach fixed point).** Let $E$ be a finite-dimensional normed vector space, $F$ a nonempty **closed** subset of $E$, and $f : F \to F$ a **contraction**: there is $k \in [0, 1)$ such that $\|f(x) - f(y)\| \leq k \|x - y\|$ for all $x, y \in F$. Then:
>
> 1. $f$ has a unique fixed point $\ell \in F$;
> 2. for every $x_0 \in F$, the sequence defined by $x_{n+1} = f(x_n)$ converges to $\ell$, and
>
> $$
> \|x_n - \ell\| \leq \frac{k^n}{1 - k} \, \|x_1 - x_0\| \qquad \text{for every } n \in \N.
> $$

The theorem remains true in every Banach space (complete normed space), a notion outside the French MP syllabus.

## Idea

The steps $x_{n+1} - x_n$ decrease at least like a geometric sequence with ratio $k$. The series of steps therefore converges absolutely, which gives the convergence of $(x_n)$; its limit is a fixed point by continuity of $f$.

## Proof

**Existence.** By induction, $\|x_{n+1} - x_n\| = \|f(x_n) - f(x_{n-1})\| \leq k \|x_n - x_{n-1}\|$, so

$$
\|x_{n+1} - x_n\| \leq k^n \|x_1 - x_0\| \qquad \text{for every } n \in \N.
$$

The series $\sum (x_{n+1} - x_n)$ therefore converges absolutely (comparison with a geometric series, $0 \leq k < 1$). In a finite-dimensional space, an absolutely convergent series converges: the sequence of its partial sums, $x_n - x_0$, converges, so $(x_n)$ converges to some $\ell \in E$. Since $F$ is closed and all the $x_n$ lie in $F$, we have $\ell \in F$. Finally, $f$ is Lipschitz hence continuous, and letting $n \to +\infty$ in $x_{n+1} = f(x_n)$ gives $\ell = f(\ell)$.

**Uniqueness.** If $\ell$ and $\ell'$ are two fixed points, $\|\ell - \ell'\| = \|f(\ell) - f(\ell')\| \leq k \|\ell - \ell'\|$, so $(1 - k) \|\ell - \ell'\| \leq 0$, and $\ell = \ell'$ since $k < 1$.

**Rate.** For $n \in \N$, $\ell - x_n = \sum_{p=n}^{+\infty} (x_{p+1} - x_p)$, so

$$
\|x_n - \ell\| \leq \sum_{p=n}^{+\infty} \|x_{p+1} - x_p\| \leq \|x_1 - x_0\| \sum_{p=n}^{+\infty} k^p = \frac{k^n}{1 - k} \, \|x_1 - x_0\|.
$$

## Remarks

- **Every hypothesis matters.**
  - $k < 1$ is essential, even with a strict inequality: $f(x) = \sqrt{1 + x^2}$ satisfies $|f(x) - f(y)| < |x - y|$ for $x \neq y$ ([mean value theorem](/en/mean-value-theorem-proof), $|f'| < 1$), but has no fixed point on $\R$ since $f(x) > |x| \geq x$.
  - $F$ closed: $x \mapsto \frac{x}{2}$ is a contraction from $(0, 1]$ to $(0, 1]$, with no fixed point in $(0, 1]$.
- **In practice**, for a differentiable real function on a closed stable interval $I$, one gets $k$ by bounding $|f'|$ by a constant $k < 1$ on $I$ (mean value inequality). Example: $\cos$ maps $[0, 1]$ into $[\cos 1, 1] \subset [0, 1]$ and $|\cos'| = |\sin| \leq \sin 1 < 1$ on $[0, 1]$; the equation $\cos x = x$ therefore has a unique solution in $[0, 1]$, the limit of every sequence $x_{n+1} = \cos x_n$ starting in $[0, 1]$.
- **Applications.** The Cauchy–Lipschitz theorem and the inverse function theorem are proved with this theorem, in a function space that is infinite-dimensional but complete.

See also: [Baire category theorem: proof and applications](/en/baire-category-theorem-proof), another theorem that relies on completeness.
