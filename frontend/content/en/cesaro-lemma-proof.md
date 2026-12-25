---
title: Cesàro lemma (Cesàro mean): proof
kind: proof
french: lemme-de-cesaro
levels: First year of university (L1, MPSI, PCSI)
description: Proof that the averages of a convergent sequence converge to the same limit, with the infinite case, a counterexample to the converse and an application.
updated: 2026-12-15
---

## Statement

> **Cesàro lemma.** Let $(u_n)_{n \geq 1}$ be a real sequence, and $v_n = \dfrac{u_1 + u_2 + \dots + u_n}{n}$ the average of its first $n$ terms.
>
> 1. If $u_n \to \ell \in \R$, then $v_n \to \ell$.
> 2. If $u_n \to +\infty$, then $v_n \to +\infty$; likewise for $-\infty$.

The converse is false: for $u_n = (-1)^n$, we have $v_n \to 0$ while $(u_n)$ has no limit.

## Idea

Split the average in two. The first terms, a fixed number of them, weigh less and less once divided by $n$. The following terms are all close to $\ell$, so their average is too.

## Proof

**Part 1.** Let $\varepsilon > 0$. There is $N \geq 1$ such that $|u_k - \ell| \leq \varepsilon$ for every $k > N$. For $n > N$, write $v_n - \ell = \dfrac{1}{n} \sum_{k=1}^{n} (u_k - \ell)$ and split the sum:

$$
\lvert v_n - \ell \rvert \leq \frac{1}{n} \sum_{k=1}^{N} |u_k - \ell| + \frac{1}{n} \sum_{k=N+1}^{n} |u_k - \ell| \leq \frac{C}{n} + \frac{n - N}{n} \, \varepsilon \leq \frac{C}{n} + \varepsilon,
$$

where $C = \sum_{k=1}^{N} |u_k - \ell|$ does not depend on $n$. Since $\frac{C}{n} \to 0$, there is $N' \geq N$ such that $\frac{C}{n} \leq \varepsilon$ for $n > N'$. Then $|v_n - \ell| \leq 2\varepsilon$ for every $n > N'$: the sequence $(v_n)$ converges to $\ell$.

**Part 2.** Let $A \in \R$. There is $N \geq 1$ such that $u_k \geq A + 1$ for every $k > N$. For $n > N$:

$$
v_n \geq \frac{1}{n} \sum_{k=1}^{N} u_k + \frac{n - N}{n} (A + 1).
$$

As $n \to +\infty$, the first term tends to $0$ and the second to $A + 1$: the lower bound tends to $A + 1 > A$, so it eventually exceeds $A$, and so does $v_n$. Hence $v_n \to +\infty$. The case $-\infty$ follows by replacing $u$ with $-u$.

## Remarks

- **Useful form.** If $u_{n+1} - u_n \to \ell$, then $\dfrac{u_n}{n} \to \ell$: apply the lemma to the sequence of differences, whose sums telescope, $\dfrac{u_n - u_0}{n} = \dfrac{1}{n} \sum_{k=0}^{n-1} (u_{k+1} - u_k)$.
- **Classic application.** Let $u_0 \in (0, \pi)$ and $u_{n+1} = \sin u_n$. The sequence is positive, decreasing from index $1$ on, and tends to $0$. The expansion $\dfrac{1}{\sin^2 x} = \dfrac{1}{x^2} + \dfrac{1}{3} + o(1)$ at $0$ gives $\dfrac{1}{u_{n+1}^2} - \dfrac{1}{u_n^2} \to \dfrac{1}{3}$, so $\dfrac{1}{n u_n^2} \to \dfrac{1}{3}$ by the previous form, and $u_n \sim \sqrt{\dfrac{3}{n}}$.
- **Weighted averages.** The same splitting shows that, if $u_n \to \ell$ and $(a_n)$ is a sequence of positive real numbers with $\sum a_n$ divergent, then $\dfrac{a_1 u_1 + \dots + a_n u_n}{a_1 + \dots + a_n} \to \ell$.
- **Series.** The lemma says that if a series converges, the average of its partial sums converges to the same sum. Cesàro summation extends this idea to divergent series: $\sum (-1)^n$ has Cesàro sum $\frac{1}{2}$.

See also: [Real numbers and sequences](/en/real-numbers-and-sequences) and [Summation of asymptotic relations for series: proof](/en/summation-of-asymptotic-relations).
