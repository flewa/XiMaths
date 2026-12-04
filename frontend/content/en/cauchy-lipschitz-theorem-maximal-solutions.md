---
title: Nonlinear differential equations: Cauchy–Lipschitz theorem and maximal solutions
kind: sheet
french: equations-differentielles-non-lineaires
levels: Third year of university (L3)
description: Summary on nonlinear ODEs: integral form, Cauchy–Lipschitz (Picard–Lindelöf) existence and uniqueness, maximal solutions, blow-up, Grönwall's lemma, separable, autonomous and Bernoulli equations.
---

## Setting and notation

We study the equation $y' = f(t, y)$, where $f : U \to \R^n$ is continuous on an open subset $U$ of $\R \times \R^n$. A **solution** is a pair $(I, y)$ made of an interval $I$ and a differentiable function $y : I \to \R^n$, with $(t, y(t)) \in U$ and $y'(t) = f(t, y(t))$ for every $t \in I$. The **initial value problem** (Cauchy problem) adds an initial condition $y(t_0) = y_0$. An equation of order $p$ reduces to order $1$ by setting $Y = (y, y', \dots, y^{(p-1)})$.

## Integral form

A continuous function $y$ solves the initial value problem on $I$ if and only if, for every $t \in I$,

$$
y(t) = y_0 + \int_{t_0}^{t} f(s, y(s)) \, \mathrm{d}s.
$$

Existence and uniqueness are proved in this form, by a [fixed-point argument](/en/banach-fixed-point-theorem-proof).

## The Cauchy–Lipschitz theorem

$f$ is **locally Lipschitz in $y$** if every point of $U$ has a neighborhood $V$ and a constant $k$ such that $\|f(t, y) - f(t, z)\| \leq k \|y - z\|$ for $(t, y), (t, z) \in V$. This holds as soon as $f$ is $\mathcal{C}^1$.

> **Theorem (Cauchy–Lipschitz, or Picard–Lindelöf).** If $f$ is continuous and locally Lipschitz in $y$, then for every $(t_0, y_0) \in U$:
>
> 1. the initial value problem has a solution on an open interval containing $t_0$;
> 2. two solutions agree on the intersection of their intervals of definition;
> 3. there is a unique **maximal solution**, which is not the restriction of any other solution, and its interval is open.

Consequence: two distinct trajectories never cross. For example, a solution of $y' = y(1 - y)$ equal to $\dfrac{1}{2}$ at $0$ stays strictly between the constant solutions $0$ and $1$.

Without the Lipschitz assumption, solutions exist (**Peano's theorem**) but need not be unique: $y' = 2\sqrt{|y|}$, $y(0) = 0$, has the solutions $y = 0$ and $y(t) = t^2$ for $t \geq 0$, zero for $t < 0$.

## Leaving every compact set and blow-up

> **Theorem (leaving every compact set).** Let $((\alpha, \beta), y)$ be a maximal solution, with $\beta < +\infty$. Then, for every compact $K \subset U$, $(t, y(t))$ leaves $K$ for $t$ close to $\beta$. In particular, if $U = I \times \R^n$ and $\beta$ is interior to $I$, then $\|y(t)\| \to +\infty$ as $t \to \beta$: the solution **blows up**.

- **Global solutions**: if $f$ is defined on $I \times \R^n$ and satisfies $\|f(t, y)\| \leq a(t) \|y\| + b(t)$ with $a, b$ continuous, every maximal solution is defined on the whole of $I$. This is the case for **linear equations**.
- **Example of blow-up**: $y' = y^2$, $y(0) = 1$ has the maximal solution $y(t) = \dfrac{1}{1 - t}$ on $(-\infty, 1)$.
- **Method**: to show that a solution is global, bound it a priori (energy inequality, Lyapunov function, or Grönwall's lemma), then apply the theorem on leaving every compact set.

## Grönwall's lemma and dependence on initial conditions

> **Grönwall's lemma.** If $\varphi$ is continuous, nonnegative on $[t_0, T]$ and satisfies $\varphi(t) \leq a + b \int_{t_0}^{t} \varphi(s) \, \mathrm{d}s$ with $a, b \geq 0$, then $\varphi(t) \leq a \, e^{b(t - t_0)}$.

If $f$ is $k$-Lipschitz in $y$, two solutions $y$ and $z$ satisfy $\|y(t) - z(t)\| \leq \|y(t_0) - z(t_0)\| \, e^{k|t - t_0|}$: the solution depends continuously on the initial condition, but the gap can grow exponentially.

## Autonomous equations and solving methods

- **Separable equations** $y' = g(t) h(y)$: where $h(y) \neq 0$, write $\dfrac{y'}{h(y)} = g(t)$ and integrate; the zeros of $h$ give constant solutions, which the other solutions do not cross.
- **Autonomous equation** $y' = h(y)$ in dimension $1$: solutions are monotonic, and a bounded global solution tends to a zero of $h$.
- **Bernoulli equation** $y' = a(t) y + b(t) y^m$: the substitution $z = y^{1-m}$ makes it linear.
- **Conservative systems**: for $x'' = -V'(x)$, the energy $\dfrac{x'^2}{2} + V(x)$ is constant along solutions.

## Common mistakes

- A nonlinear equation can have solutions that are not defined on the whole interval where $f$ is: never assume a solution is global without proving it.
- To separate variables, first justify that $h(y(t))$ does not vanish, usually by Cauchy–Lipschitz uniqueness.
- Uniqueness is **local** in time and then propagates, but it requires the Lipschitz assumption: continuity alone is not enough.
- The theorem on leaving every compact set does not say that $y$ has a limit at $\beta$: the solution may also oscillate or approach the boundary of $U$.
