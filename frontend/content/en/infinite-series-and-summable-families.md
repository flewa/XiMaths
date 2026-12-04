---
title: Infinite series and summable families
kind: sheet
french: series-numeriques
levels: Second year of university (L2, MP)
description: Summary on numerical series: divergence test, geometric and p-series, comparison tests, integral test, absolute convergence, ratio test, alternating series, Cauchy product, summable families and Fubini for double series.
---

## Setting and notation

Throughout this sheet, $(u_n)_{n \in \N}$ and $(v_n)_{n \in \N}$ are complex sequences. The **series** $\sum u_n$ is the sequence of its **partial sums** $S_n = \sum_{k=0}^{n} u_k$. It **converges** if $(S_n)$ has a finite limit $S$, called the **sum** of the series and written $\sum_{n=0}^{+\infty} u_n$; the **tail** of order $n$ is then $R_n = S - S_n = \sum_{k=n+1}^{+\infty} u_k$, and $R_n \to 0$. The **nature** of a series is whether it converges or diverges.

## First properties

> **Proposition (divergence test).** If $\sum u_n$ converges, then $u_n \to 0$. The converse is false: $\sum_{n \geq 1} \frac{1}{n}$ diverges.

> **Proposition (telescoping).** The sequence $(a_n)$ converges if and only if the series $\sum (a_{n+1} - a_n)$ converges.

> **Proposition (geometric series).** For $q \in \C$, the series $\sum q^n$ converges if and only if $|q| < 1$, and then $\sum_{n=0}^{+\infty} q^n = \dfrac{1}{1 - q}$.

## Series with nonnegative terms

In this section, $u_n \geq 0$ and $v_n \geq 0$ for every $n$.

> **Proposition.** The series $\sum u_n$ converges if and only if the sequence of its partial sums is bounded above.

> **Theorem (comparison).**
>
> 1. If $u_n \leq v_n$ from some index on: if $\sum v_n$ converges, then $\sum u_n$ converges; if $\sum u_n$ diverges, then $\sum v_n$ diverges.
> 2. If $u_n = O(v_n)$ (in particular if $u_n = o(v_n)$) and $\sum v_n$ converges, then $\sum u_n$ converges.
> 3. If $u_n \sim v_n$, then $\sum u_n$ and $\sum v_n$ both converge or both diverge.

> **Proposition (p-series, or Riemann series).** For $\alpha \in \R$, the series $\sum_{n \geq 1} \dfrac{1}{n^\alpha}$ converges if and only if $\alpha > 1$.

> **Theorem (integral test).** Let $f : [n_0, +\infty) \to \R_+$ be piecewise continuous and **nonincreasing**. For every integer $n \geq n_0 + 1$:
>
> $$
> \int_{n}^{n+1} f(t) \, dt \leq f(n) \leq \int_{n-1}^{n} f(t) \, dt.
> $$
>
> The series $\sum f(n)$ converges if and only if $x \mapsto \int_{n_0}^{x} f(t) \, dt$ is bounded above on $[n_0, +\infty)$, that is, if and only if the integral $\int_{n_0}^{+\infty} f$ converges.

## Absolute convergence

> **Theorem.** If $\sum |u_n|$ converges, then $\sum u_n$ converges, and $\left| \sum_{n=0}^{+\infty} u_n \right| \leq \sum_{n=0}^{+\infty} |u_n|$.

A convergent series that does not converge absolutely is called **conditionally convergent**. For a series with terms of any sign, the comparison theorem applies to $\sum |u_n|$: if $u_n = O(v_n)$ with $v_n \geq 0$ and $\sum v_n$ convergent, then $\sum u_n$ converges absolutely.

> **Ratio test (d'Alembert).** If $u_n \neq 0$ from some index on and $\dfrac{|u_{n+1}|}{|u_n|} \to \ell \in [0, +\infty]$:
>
> 1. if $\ell < 1$, the series $\sum u_n$ converges absolutely;
> 2. if $\ell > 1$, its general term does not tend to $0$: it diverges;
> 3. if $\ell = 1$, no conclusion: $\sum \frac{1}{n}$ diverges and $\sum \frac{1}{n^2}$ converges.

> **Theorem (alternating series test).** Let $(a_n)$ be a **nonincreasing** real sequence with limit zero. Then the series $\sum (-1)^n a_n$ converges; its tail $R_n = \sum_{k=n+1}^{+\infty} (-1)^k a_k$ satisfies $|R_n| \leq a_{n+1}$ and has the sign of $(-1)^{n+1}$.

## Summation of asymptotic relations

> **Theorem ([proof](/en/summation-of-asymptotic-relations)).** Let $(v_n)$ be a **nonnegative** sequence.
>
> 1. If $\sum v_n$ converges and $u_n = o(v_n)$ (resp. $O(v_n)$), then $\sum u_n$ converges and $\sum_{k=n+1}^{+\infty} u_k = o\left( \sum_{k=n+1}^{+\infty} v_k \right)$ (resp. $O$).
> 2. If $\sum v_n$ diverges and $u_n = o(v_n)$ (resp. $O(v_n)$), then $\sum_{k=0}^{n} u_k = o\left( \sum_{k=0}^{n} v_k \right)$ (resp. $O$).
> 3. If $u_n \sim v_n$: in the convergent case, the tails are equivalent; in the divergent case, the partial sums are equivalent.

## Cauchy product

> **Theorem.** If $\sum a_n$ and $\sum b_n$ converge **absolutely**, then, with $c_n = \sum_{k=0}^{n} a_k b_{n-k}$, the series $\sum c_n$ converges absolutely and
>
> $$
> \sum_{n=0}^{+\infty} c_n = \left( \sum_{n=0}^{+\infty} a_n \right) \left( \sum_{n=0}^{+\infty} b_n \right).
> $$

## Summable families

In this section, $I$ is a **countable** set (in bijection with $\N$).

> **Definition.**
>
> 1. For a family $(u_i)_{i \in I}$ of elements of $[0, +\infty]$, its sum is $\sum_{i \in I} u_i = \sup \left\{ \sum_{i \in J} u_i : J \subset I, \ J \text{ finite} \right\} \in [0, +\infty]$. The family is **summable** if this sum is finite.
> 2. A family $(u_i)_{i \in I}$ of complex numbers is **summable** if the family $(|u_i|)_{i \in I}$ is.

For $I = \N$, the family $(u_n)$ is summable if and only if the series $\sum u_n$ converges absolutely, and the two sums agree. The sum of a summable family does not depend on the order of its terms.

> **Theorem (summation by blocks).** Let $(I_k)_{k \in K}$ be a partition of $I$ ($K$ finite or countable).
>
> 1. For a family of elements of $[0, +\infty]$, we always have, in $[0, +\infty]$: $\sum_{i \in I} u_i = \sum_{k \in K} \left( \sum_{i \in I_k} u_i \right)$.
> 2. For a **summable** complex family, each subfamily $(u_i)_{i \in I_k}$ is summable, the family of sums is summable, and the same equality holds.

> **Theorem (Fubini for double series).** Let $(u_{m,n})_{(m,n) \in \N^2}$ be a complex family. If $\sum_{m=0}^{+\infty} \left( \sum_{n=0}^{+\infty} |u_{m,n}| \right) < +\infty$, the family is summable and
>
> $$
> \sum_{m=0}^{+\infty} \sum_{n=0}^{+\infty} u_{m,n} = \sum_{n=0}^{+\infty} \sum_{m=0}^{+\infty} u_{m,n}.
> $$
>
> For a family of elements of $[0, +\infty]$, the interchange is always allowed, without any assumption.

## Common mistakes

- Concluding that $\sum u_n$ converges because $u_n \to 0$.
- Using equivalents for a series whose general term does not have a constant sign: $u_n = \frac{(-1)^n}{\sqrt{n}}$ and $v_n = \frac{(-1)^n}{\sqrt{n}} + \frac{1}{n}$ are equivalent, $\sum u_n$ converges and $\sum v_n$ diverges.
- Applying the alternating series test without checking that $(a_n)$ is nonincreasing.
- Interchanging two sums without checking summability (or nonnegativity).
