---
title: Real numbers and sequences
kind: sheet
french: suites-numeriques
levels: First year of university (L1, MPSI, PCSI)
description: First-year summary on real numbers and sequences: supremum, squeeze theorem, monotone convergence, Bolzano–Weierstrass and recursive sequences.
updated: 2026-12-21
---

## Setting and notation

Unless stated otherwise, sequences are real: $u = (u_n)_{n \in \N} \in \R^{\N}$. A property holds **eventually** (from some index on) if there is $N \in \N$ such that it holds for every $n \geq N$.

## Supremum

> **Definition.** Let $A$ be a subset of $\R$. A real number $M$ is an **upper bound** of $A$ if $a \leq M$ for every $a \in A$. The **supremum** (least upper bound) of $A$, written $\sup A$, is, if it exists, the smallest upper bound of $A$.

> **Theorem (least upper bound property).** Every nonempty subset of $\R$ that is bounded above has a supremum.

> **Proposition (characterization).** Let $A$ be a nonempty subset of $\R$ and $M \in \R$. The following are equivalent:
>
> 1. $M = \sup A$;
> 2. $M$ is an upper bound of $A$ and, for every $\varepsilon > 0$, there is $a \in A$ with $a > M - \varepsilon$;
> 3. $M$ is an upper bound of $A$ and there is a sequence of elements of $A$ that converges to $M$.

The infimum $\inf A$, the largest lower bound, is defined likewise. A supremum is not necessarily a largest element: $\sup \, (0, 1) = 1 \notin (0, 1)$. If $A$ is nonempty and not bounded above, there is a sequence of elements of $A$ that tends to $+\infty$.

**Intervals.** A subset $X$ of $\R$ is an interval if and only if, for all $a, b \in X$ with $a \leq b$, we have $[a, b] \subset X$. We write $\overline{\R} = \R \cup \{ -\infty, +\infty \}$ for the **extended real line**.

**Floor function.** For every $x \in \R$, there is a unique $n \in \Z$ with $n \leq x < n + 1$; it is written $\lfloor x \rfloor$.

**Decimal approximations.** For $x \in \R$ and $n \in \N$, the decimals $\dfrac{\lfloor 10^n x \rfloor}{10^n}$ and $\dfrac{\lfloor 10^n x \rfloor + 1}{10^n}$ are the approximations of $x$ to within $10^{-n}$ from below and from above: they bracket $x$ and tend to $x$.

**Density.** A subset $A$ of $\R$ is **dense** in $\R$ if it meets every nonempty open interval, which is equivalent to: every real number is the limit of a sequence of elements of $A$. The set $\mathbb{D}$ of decimals, $\Q$ and $\R \setminus \Q$ are dense in $\R$: every interval $(a, b)$ with $a < b$ contains at least one rational and at least one irrational number ([proof](/en/density-of-rationals-in-reals-proof)).

## Convergence

> **Definition.** The sequence $u$ **converges** to $\ell \in \R$ if
>
> $$
> \forall \varepsilon > 0, \ \exists N \in \N, \ \forall n \geq N, \ |u_n - \ell| \leq \varepsilon.
> $$
>
> The real number $\ell$ is then unique: it is the limit of $u$. The sequence $u$ **tends to $+\infty$** if $\forall A \in \R, \ \exists N \in \N, \ \forall n \geq N, \ u_n \geq A$.

> **Proposition.** Every convergent sequence is bounded. The converse is false: $\big( (-1)^n \big)$ is bounded and diverges.

> **Proposition (operations).** If $u \to \ell$ and $v \to \ell'$ (finite limits), then $\lambda u + \mu v \to \lambda \ell + \mu \ell'$, $uv \to \ell \ell'$ and, if $\ell' \neq 0$, $\frac{u}{v} \to \frac{\ell}{\ell'}$. The product of a bounded sequence and a sequence with limit zero tends to $0$. If $u$ converges to $\ell > 0$, then $u_n > 0$ eventually.

To show that $u \to \ell$, one often looks for a bound $|u_n - \ell| \leq v_n$ with $v_n \to 0$.

> **Proposition (limits preserve inequalities).** If $u_n \leq v_n$ eventually and $u$ and $v$ converge to $\ell$ and $\ell'$, then $\ell \leq \ell'$.

Strict inequalities become non-strict: $\frac{1}{n+1} > 0$ for every $n$, but the limit is $0$.

> **Theorem (squeeze).** If $v_n \leq u_n \leq w_n$ eventually and $v$ and $w$ converge to the same real number $\ell$, then $u$ converges to $\ell$. If $u_n \geq v_n$ eventually and $v$ tends to $+\infty$, then $u$ tends to $+\infty$.

## Monotone sequences

> **Theorem (monotone convergence).** Let $u$ be an increasing sequence.
>
> 1. If $u$ is bounded above, it converges to $\sup \{ u_n : n \in \N \}$.
> 2. Otherwise, it tends to $+\infty$.

> **Theorem (adjacent sequences).** If $u$ is increasing, $v$ decreasing and $v_n - u_n \to 0$, then $u$ and $v$ converge to the same limit $\ell$, and $u_n \leq \ell \leq v_n$ for every $n \in \N$.

## Subsequences

A **subsequence** of $u$ is a sequence $(u_{\varphi(n)})_{n \in \N}$, where $\varphi : \N \to \N$ is strictly increasing.

> **Proposition.**
>
> 1. If $u$ converges to $\ell$, every subsequence of $u$ converges to $\ell$.
> 2. If $(u_{2n})$ and $(u_{2n+1})$ converge to the same real number $\ell$, then $u$ converges to $\ell$.

To show that a sequence diverges, it is enough to exhibit two subsequences with different limits.

> **Theorem ([Bolzano–Weierstrass](/en/bolzano-weierstrass-theorem-proof)).** Every bounded real sequence has a convergent subsequence. The same holds for every bounded complex sequence.

## Standard sequences

**Geometric sequences.** For $q \in \R$: if $|q| < 1$, $q^n \to 0$; if $q = 1$, the sequence is constant; if $q > 1$, $q^n \to +\infty$; if $q \leq -1$, $(q^n)$ has no limit.

**Arithmetico-geometric sequences.** If $u_{n+1} = a u_n + b$ for every $n$, with $a \neq 1$, let $\ell = \frac{b}{1 - a}$; then $u_n - \ell = a^n (u_0 - \ell)$ for every $n \in \N$.

> **Proposition (linear recurrences of order 2).** Let $a, b \in \C$ with $b \neq 0$, and $u \in \C^{\N}$ with $u_{n+2} = a u_{n+1} + b u_n$ for every $n \in \N$. The characteristic equation is $r^2 = a r + b$.
>
> 1. If it has two distinct roots $r_1$ and $r_2$, there are $\lambda, \mu \in \C$ with $u_n = \lambda r_1^n + \mu r_2^n$ for every $n$.
> 2. If it has a double root $r$, there are $\lambda, \mu \in \C$ with $u_n = (\lambda + \mu n) r^n$ for every $n$.
>
> If $a$, $b$ and $u$ are real and the roots are $\rho e^{\pm i\theta}$ with $\rho > 0$ and $\theta \in (0, \pi)$, there are $\lambda, \mu \in \R$ with $u_n = \rho^n \big( \lambda \cos(n\theta) + \mu \sin(n\theta) \big)$.

## Sequences defined by $u_{n+1} = f(u_n)$

Let $I$ be an interval, $f : I \to \R$ with $f(I) \subset I$, and $u_0 \in I$. The sequence defined by $u_{n+1} = f(u_n)$ is then well defined, with values in $I$.

> **Proposition.** If $u$ converges to a real number $\ell \in I$ and $f$ is continuous at $\ell$, then $f(\ell) = \ell$.

- If $f$ is increasing on $I$, the sequence $u$ is monotone: increasing if $u_1 \geq u_0$, decreasing if $u_1 \leq u_0$.
- If $f$ is decreasing on $I$, the sequences $(u_{2n})$ and $(u_{2n+1})$ are monotone, in opposite directions.

## Complex sequences

A complex sequence $u$ converges to $\ell \in \C$ if $|u_n - \ell| \to 0$; this holds if and only if $(\operatorname{Re} u_n)$ and $(\operatorname{Im} u_n)$ converge to $\operatorname{Re} \ell$ and $\operatorname{Im} \ell$. For $q \in \C$: if $|q| < 1$, $q^n \to 0$; if $|q| \geq 1$ and $q \neq 1$, the sequence $(q^n)$ diverges.

## Common mistakes

- Writing $\lim u_n$ before proving that the limit exists.
- Concluding $f(\ell) = \ell$ without checking that $\ell \in I$ and that $f$ is continuous at $\ell$.
- Believing that an increasing sequence converges: it must be bounded above.
- Keeping a strict inequality after taking a limit.

See also: [Monotone convergence theorem for sequences: proof](/en/monotone-convergence-theorem-sequences-proof).
