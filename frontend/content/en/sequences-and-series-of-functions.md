---
title: Sequences and series of functions
kind: sheet
french: suites-series-fonctions
levels: Second year of university (L2, MP)
description: Summary on sequences and series of functions: pointwise, uniform and normal convergence, continuity of the limit, interchange of limits, integration and differentiation term by term, and Weierstrass approximation.
---

## Setting and notation

Throughout this sheet, $\K = \R$ or $\C$, $A$ is a subset of $\K$ (most often an interval $I$ of $\R$), and $f_n, f : A \to \K$. For a bounded function $g : A \to \K$, we write $\|g\|_\infty = \sup_{x \in A} |g(x)|$.

## Modes of convergence of sequences of functions

> **Definition.**
>
> 1. $(f_n)$ **converges pointwise** to $f$ on $A$ if, for every $x \in A$, $f_n(x) \to f(x)$.
> 2. $(f_n)$ **converges uniformly** to $f$ on $A$ if $f_n - f$ is bounded on $A$ from some index on and $\|f_n - f\|_\infty \to 0$.

Uniform convergence implies pointwise convergence; the uniform limit is therefore necessarily the pointwise limit.

**Method.** First compute the pointwise limit $f$. To prove uniform convergence, bound $|f_n(x) - f(x)|$ by a real number $\varepsilon_n$ **independent of $x$** with $\varepsilon_n \to 0$. To disprove it, exhibit a sequence $(x_n)$ of points of $A$ such that $f_n(x_n) - f(x_n)$ does not tend to $0$.

## Properties of the uniform limit

> **Theorem ([continuity](/en/uniform-limit-of-continuous-functions-proof)).** If each $f_n$ is continuous on $A$ and $(f_n)$ converges uniformly to $f$ on $A$, then $f$ is continuous on $A$. On an interval $I$, it is enough for the convergence to be uniform on every closed bounded interval contained in $I$.

Example: on $[0, 1]$, $f_n : x \mapsto x^n$ converges pointwise to the function that is zero on $[0, 1)$ and equal to $1$ at $1$; this limit is not continuous, so the convergence is not uniform on $[0, 1]$.

> **Theorem (interchange of limits).** Let $a$ be a point adherent to $A$ (possibly $\pm\infty$ if $A \subset \R$). If $(f_n)$ converges uniformly to $f$ on $A$ and, for every $n$, $f_n(x) \to \ell_n \in \K$ as $x \to a$, then the sequence $(\ell_n)$ converges to some $\ell \in \K$ and $f(x) \to \ell$ as $x \to a$.

> **Theorem (integration on a closed interval).** If each $f_n$ is continuous on $[a, b]$ and $(f_n)$ converges uniformly to $f$ on $[a, b]$, then $\int_a^b f_n \to \int_a^b f$.

> **Theorem ([differentiation](/en/differentiating-the-limit-of-a-sequence-of-functions)).** Let $I$ be an interval. If each $f_n$ is $\mathcal{C}^1$ on $I$, $(f_n)$ converges pointwise to $f$ on $I$ and $(f_n')$ converges uniformly on every closed bounded subinterval of $I$ to a function $g$, then $f$ is $\mathcal{C}^1$ on $I$ and $f' = g$.

## Series of functions

Consider the series of functions $\sum f_n$, with partial sums $S_n = \sum_{k=0}^{n} f_k$.

> **Definition.**
>
> 1. $\sum f_n$ **converges pointwise** on $A$ if, for every $x \in A$, the numerical series $\sum f_n(x)$ converges.
> 2. $\sum f_n$ **converges uniformly** on $A$ if the sequence $(S_n)$ converges uniformly on $A$; equivalently, if it converges pointwise and the sequence of tails $R_n = \sum_{k=n+1}^{+\infty} f_k$ converges uniformly to $0$ on $A$.
> 3. $\sum f_n$ **converges normally** on $A$ if each $f_n$ is bounded on $A$ and the numerical series $\sum \|f_n\|_\infty$ converges.

Normal convergence $\implies$ uniform convergence $\implies$ pointwise convergence; normal convergence also implies absolute convergence at every point. To prove normal convergence, it is enough to find a sequence $(\alpha_n)$ with $|f_n(x)| \leq \alpha_n$ for all $n$ and $x \in A$, and $\sum \alpha_n$ convergent (Weierstrass M-test).

> **Theorem.** Let $I$ be an interval.
>
> 1. **Continuity:** if each $f_n$ is continuous on $A$ and $\sum f_n$ converges uniformly on $A$ (or, on an interval, on every closed bounded subinterval of $I$), then its sum is continuous.
> 2. **Interchange of limits:** if $\sum f_n$ converges uniformly on $A$ and $f_n(x) \to \ell_n$ as $x \to a$ for every $n$, then $\sum \ell_n$ converges and $\sum_{n=0}^{+\infty} f_n(x) \to \sum_{n=0}^{+\infty} \ell_n$ as $x \to a$.
> 3. **Integration on a closed interval:** if each $f_n$ is continuous on $[a, b]$ and $\sum f_n$ converges uniformly on $[a, b]$, then $\int_a^b \sum_{n=0}^{+\infty} f_n = \sum_{n=0}^{+\infty} \int_a^b f_n$.
> 4. **Differentiation:** if each $f_n$ is $\mathcal{C}^1$ on $I$, $\sum f_n$ converges pointwise on $I$ and $\sum f_n'$ converges uniformly on every closed bounded subinterval of $I$, then $\sum_{n=0}^{+\infty} f_n$ is $\mathcal{C}^1$ on $I$ and its derivative is $\sum_{n=0}^{+\infty} f_n'$.

More generally, for $k \geq 1$: if each $f_n$ is $\mathcal{C}^k$ on $I$, the series $\sum f_n^{(j)}$ converge pointwise on $I$ for $0 \leq j \leq k - 1$ and $\sum f_n^{(k)}$ converges uniformly on every closed bounded subinterval of $I$, then the sum is $\mathcal{C}^k$ and can be differentiated $k$ times term by term.

## Approximation

> **Theorem ([Weierstrass](/en/weierstrass-approximation-theorem-proof)).** Every continuous function on a closed interval $[a, b]$, with values in $\K$, is the uniform limit on $[a, b]$ of a sequence of polynomial functions.

## Common mistakes

- Bounding $|f_n(x) - f(x)|$ by a quantity that still depends on $x$, and concluding uniform convergence.
- Concluding uniform convergence on the whole of $I$ when it was proved on each closed interval $[a, b] \subset I$: this is not the same thing, but it is enough for continuity and differentiation.
- Differentiating term by term after checking uniform convergence of $\sum f_n$ instead of $\sum f_n'$.
