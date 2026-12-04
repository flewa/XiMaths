---
title: Differentiating the limit of a sequence of functions: theorem and proof
kind: proof
french: derivation-suite-de-fonctions
levels: Second year of university (L2, MP)
description: Proof of the theorem on differentiating a limit: if the derivatives converge uniformly on compact intervals, the limit is continuously differentiable and can be differentiated term by term.
---

## Statement

> **Theorem.** Let $I$ be an interval of $\R$ and $(u_n)$ a sequence of continuously differentiable functions on $I$, with values in $\K$. Assume that:
>
> 1. $(u_n)$ converges **pointwise** on $I$ to a function $u$;
> 2. $(u_n')$ converges **uniformly on every closed bounded interval** of $I$ to a function $v$.
>
> Then $u$ is continuously differentiable on $I$, $u' = v$, and $(u_n)$ converges to $u$ uniformly on every closed bounded interval of $I$.

## Idea

Write each $u_n$ as the integral of its derivative, $u_n(x) = u_n(a) + \int_a^x u_n'$, and pass to the limit: uniform convergence allows exchanging limit and integral on a closed bounded interval. We get $u(x) = u(a) + \int_a^x v$, and the fundamental theorem of calculus concludes.

## Proof

Fix $a \in I$.

**Step 1: $v$ is continuous on $I$.** Every point $x_0$ of $I$ lies in a closed bounded interval $S \subset I$ that is a neighborhood of $x_0$ in $I$. On $S$, the continuous functions $u_n'$ converge uniformly to $v$, so $v$ is continuous on $S$, in particular at $x_0$ ([a uniform limit of continuous functions is continuous](/en/uniform-limit-of-continuous-functions-proof)).

**Step 2: passing to the limit in the integral.** For $x \in I$, let $S_x$ be the closed interval with endpoints $a$ and $x$, contained in $I$ since $I$ is an interval. Since $u_n$ is continuously differentiable, $u_n(x) = u_n(a) + \int_a^x u_n'(t) \, dt$. Moreover

$$
\left| \int_a^x u_n'(t) \, dt - \int_a^x v(t) \, dt \right| \leq |x - a| \, \sup_{t \in S_x} |u_n'(t) - v(t)| \xrightarrow[n \to +\infty]{} 0,
$$

by uniform convergence of $(u_n')$ on $S_x$. Letting $n \to +\infty$ and using the pointwise convergence of $(u_n)$ at $x$ and at $a$:

$$
u(x) = u(a) + \int_a^x v(t) \, dt \qquad \text{for every } x \in I.
$$

**Step 3: regularity.** Since $v$ is continuous on the interval $I$, the function $x \mapsto \int_a^x v(t) \, dt$ is continuously differentiable with derivative $v$ (fundamental theorem of calculus). So $u$ is continuously differentiable and $u' = v$.

**Step 4: uniform convergence on closed bounded intervals.** Let $[c, d]$ be a closed bounded interval of $I$, and $S = [\min(a, c), \max(a, d)]$, a closed bounded interval of $I$ containing $a$ and $[c, d]$. For $x \in [c, d]$, subtracting the integral formulas for $u_n$ and $u$:

$$
\lvert u_n(x) - u(x) \rvert \leq |u_n(a) - u(a)| + \left| \int_a^x (u_n' - v) \right| \leq |u_n(a) - u(a)| + \ell(S) \sup_{S} |u_n' - v|,
$$

where $\ell(S)$ is the length of $S$. The bound does not depend on $x$ and tends to $0$: the convergence is uniform on $[c, d]$.

## Remarks

- **The hypothesis is on the derivatives.** Uniform convergence of $(u_n)$ is not enough: $u_n(x) = \frac{\sin(nx)}{\sqrt{n}}$ converges uniformly to $0$ on $\R$, but $u_n'(x) = \sqrt{n} \cos(nx)$ does not even converge pointwise (at $x = 0$ it tends to $+\infty$).
- Hypothesis 1 can be weakened: it is enough that $(u_n(a))$ converges for **one** point $a$ of $I$. The formula $u_n(x) = u_n(a) + \int_a^x u_n'$ then gives pointwise convergence everywhere.
- **For series of functions**, apply the theorem to the partial sums: if $\sum u_n$ converges pointwise and $\sum u_n'$ converges uniformly on every closed bounded interval, the sum is continuously differentiable and can be differentiated term by term.
