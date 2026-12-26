---
title: Leibniz rule: nth derivative of a product
kind: article
french: formule-de-leibniz
levels: First year of university (L1, MPSI)
description: The general Leibniz rule for the nth derivative of a product, proved by induction, with a method and three worked examples, including arctan at 0.
updated: 2026-12-26
---

## Statement

Throughout this page, $\K$ denotes $\R$ or $\C$, and $f^{(k)}$ the $k$-th derivative of $f$, with $f^{(0)} = f$.

> **Theorem (general Leibniz rule).** Let $I$ be an interval of $\R$, let $n \in \N$, and let $f, g : I \to \K$ be $n$ times differentiable on $I$. Then $fg$ is $n$ times differentiable on $I$, and
>
> $$
> (fg)^{(n)} = \sum_{k=0}^{n} \binom{n}{k} f^{(k)} g^{(n-k)}.
> $$
>
> If $f$ and $g$ are of class $\mathcal{C}^n$, so is $fg$.

The first cases are

$$
(fg)' = f'g + fg', \qquad (fg)'' = f''g + 2f'g' + fg''.
$$

## Idea

The formula looks like the [binomial theorem](/en/binomial-theorem-proof), and it is proved in the same way. Differentiating $f^{(k)} g^{(n-k)}$ gives two terms: one with an extra derivative on $f$, the other with an extra derivative on $g$. Each term $f^{(j)} g^{(n+1-j)}$ is thus obtained twice, and Pascal's rule adds the two coefficients.

## Proof

We prove by induction on $n \in \N$ the statement $\mathcal{P}(n)$: "for all functions $f$ and $g$ that are $n$ times differentiable on $I$, $fg$ is $n$ times differentiable on $I$ and the formula holds".

**Base case.** For $n = 0$, both sides equal $fg$.

**Inductive step.** Assume $\mathcal{P}(n)$. Let $f$ and $g$ be $n + 1$ times differentiable on $I$. In particular they are $n$ times differentiable, so

$$
(fg)^{(n)} = \sum_{k=0}^{n} \binom{n}{k} f^{(k)} g^{(n-k)}.
$$

For $0 \leq k \leq n$, the integers $k$ and $n - k$ are at most $n$, so $f^{(k)}$ and $g^{(n-k)}$ are differentiable. By sums and products, $(fg)^{(n)}$ is differentiable, and

$$
(fg)^{(n+1)} = \sum_{k=0}^{n} \binom{n}{k} f^{(k+1)} g^{(n-k)} + \sum_{k=0}^{n} \binom{n}{k} f^{(k)} g^{(n+1-k)}.
$$

Set $j = k + 1$ in the first sum and $j = k$ in the second. With the convention $\dbinom{n}{-1} = \dbinom{n}{n+1} = 0$:

$$
\begin{aligned}
(fg)^{(n+1)} &= \sum_{j=1}^{n+1} \binom{n}{j-1} f^{(j)} g^{(n+1-j)} + \sum_{j=0}^{n} \binom{n}{j} f^{(j)} g^{(n+1-j)} \\
&= \sum_{j=0}^{n+1} \left( \binom{n}{j-1} + \binom{n}{j} \right) f^{(j)} g^{(n+1-j)}.
\end{aligned}
$$

By Pascal's rule, the bracket equals $\dbinom{n+1}{j}$: this is $\mathcal{P}(n + 1)$.

**Class $\mathcal{C}^n$.** If $f$ and $g$ are of class $\mathcal{C}^n$, all the functions $f^{(k)}$ and $g^{(n-k)}$, for $0 \leq k \leq n$, are continuous. By the formula, so is $(fg)^{(n)}$.

## Method

1. **Call $f$ the polynomial factor**, if there is one. Its derivatives vanish beyond its degree, so only a few terms remain, whatever $n$ is.
2. **Write the derivatives of the other factor** to all orders. If they are not standard, prove them by induction.
3. **Check small values of $n$.** For $n = 0$ and $n = 1$, the result must give back the function and its derivative.

The most useful $n$-th derivatives, for $n \in \N$ and $a \in \R$:

- $x \mapsto e^{ax}$: $a^n e^{ax}$;
- $x \mapsto \sin x$: $\sin\left( x + n \dfrac{\pi}{2} \right)$, and $x \mapsto \cos x$: $\cos\left( x + n \dfrac{\pi}{2} \right)$;
- $x \mapsto \dfrac{1}{x - a}$: $\dfrac{(-1)^n \, n!}{(x - a)^{n+1}}$;
- $x \mapsto \ln x$: $\dfrac{(-1)^{n-1} (n - 1)!}{x^n}$, only for $n \geq 1$;
- $x \mapsto x^p$, with $p \in \N$: $\dfrac{p!}{(p - n)!} \, x^{p-n}$ if $n \leq p$, and $0$ if $n > p$.

## Examples

### A polynomial times a sine

*Compute the $n$-th derivative of $h : x \mapsto (x^2 + 1) \sin x$ on $\R$.*

Take $f(x) = x^2 + 1$ and $g(x) = \sin x$. Then $f'(x) = 2x$, $f''(x) = 2$, and $f^{(k)} = 0$ for $k \geq 3$. For every $n \in \N$,

$$
\begin{aligned}
h^{(n)}(x) = {} & (x^2 + 1) \sin\left( x + n \tfrac{\pi}{2} \right) + 2nx \sin\left( x + (n - 1) \tfrac{\pi}{2} \right) \\
& + n(n - 1) \sin\left( x + (n - 2) \tfrac{\pi}{2} \right).
\end{aligned}
$$

The coefficients $\dbinom{n}{1} = n$ and $\dbinom{n}{2} = \dfrac{n(n-1)}{2}$ are zero when the term does not exist, so the formula also holds for $n = 0$ and $n = 1$. Since $\sin\left( \theta - \frac{\pi}{2} \right) = -\cos \theta$ and $\sin(\theta - \pi) = -\sin \theta$, it simplifies to

$$
h^{(n)}(x) = \big( x^2 + 1 - n(n - 1) \big) \sin\left( x + n \tfrac{\pi}{2} \right) - 2nx \cos\left( x + n \tfrac{\pi}{2} \right).
$$

### An alternating sum that collapses

*Let $n \geq 1$. Show that the $n$-th derivative of $x \mapsto x^{n-1} \ln x$ on $(0, +\infty)$ is $x \mapsto \dfrac{(n - 1)!}{x}$.*

Take $f(x) = x^{n-1}$ and $g(x) = \ln x$. The term $k = n$ is zero, because $f$ is a polynomial of degree $n - 1$. For $0 \leq k \leq n - 1$, we have $n - k \geq 1$ and

$$
\begin{aligned}
f^{(k)}(x) \, g^{(n-k)}(x) &= \frac{(n - 1)!}{(n - 1 - k)!} \, x^{n-1-k} \times \frac{(-1)^{n-k-1} (n - k - 1)!}{x^{n-k}} \\
&= (-1)^{n-k-1} \, \frac{(n - 1)!}{x}.
\end{aligned}
$$

So the $n$-th derivative at $x$ equals

$$
\frac{(n - 1)!}{x} \sum_{k=0}^{n-1} (-1)^{n-k-1} \binom{n}{k}.
$$

By the binomial theorem, $\displaystyle\sum_{k=0}^{n} (-1)^{n-k} \binom{n}{k} = (1 - 1)^n = 0$, hence $\displaystyle\sum_{k=0}^{n-1} (-1)^{n-k} \binom{n}{k} = -1$. Changing signs, the sum we want equals $1$, which gives the result.

### Differentiating an equation: the derivatives of arctan at 0

*Compute $\arctan^{(n)}(0)$ for every $n \in \N$.*

The function $f = \arctan$ is of class $\mathcal{C}^\infty$ on $\R$ and satisfies

$$
(1 + x^2) f'(x) = 1.
$$

Let $n \geq 1$. Differentiate this identity $n$ times, applying the Leibniz rule to $x \mapsto 1 + x^2$ and $f'$:

$$
(1 + x^2) f^{(n+1)}(x) + 2nx f^{(n)}(x) + n(n - 1) f^{(n-1)}(x) = 0.
$$

At $x = 0$ this leaves $f^{(n+1)}(0) = -n(n - 1) f^{(n-1)}(0)$. Since $f(0) = 0$ and $f'(0) = 1$, an induction gives, for every $p \in \N$,

$$
\arctan^{(2p)}(0) = 0, \qquad \arctan^{(2p+1)}(0) = (-1)^p \, (2p)!.
$$

## For polynomials

The same proof, with the formal derivative, gives for all $P, Q \in \K[X]$:

$$
(PQ)^{(n)} = \sum_{k=0}^{n} \binom{n}{k} P^{(k)} Q^{(n-k)}.
$$

This links multiplicity and derivatives. Let $a \in \K$, $m \geq 1$ and $P = (X - a)^m Q$. For $0 \leq j \leq m$, the $j$-th derivative of $(X - a)^m$ is $\dfrac{m!}{(m - j)!} (X - a)^{m-j}$, which vanishes at $a$ if $j < m$. Hence

$$
P(a) = P'(a) = \dots = P^{(m-1)}(a) = 0 \qquad \text{and} \qquad P^{(m)}(a) = m! \, Q(a).
$$

If $a$ is a root of multiplicity **exactly** $m$, then $Q(a) \neq 0$ and $P^{(m)}(a) \neq 0$.

## Remarks

- **Both functions must be $n$ times differentiable.** The product may be smooth when they are not: with $f(x) = g(x) = \lvert x \rvert$, we get $f(x) g(x) = x^2$, although $f$ is not differentiable at $0$. The formula does not apply.
- **For a quotient**, go back to a product. If $h = \dfrac{f}{g}$, differentiate the identity $f = gh$: this gives a relation between the successive derivatives of $h$, as in the arctan example.
- **Other results share the name.** The "Leibniz integral rule", which differentiates an integral with respect to a parameter, is on the page [Dominated convergence and parametric integrals](/en/dominated-convergence-and-parametric-integrals). The "Leibniz formula" for determinants is a sum over permutations: see [Permutations and determinants](/en/permutations-and-determinants).

See also: [Differentiation and convexity](/en/differentiation-and-convexity) and [Polynomials and rational functions](/en/polynomials-and-rational-functions).
