---
title: Sums, inequalities and trigonometry
kind: sheet
french: calcul-algebrique
levels: First year of university (L1, MPSI)
description: First-year summary on algebraic computation: sigma notation, telescoping sums, change of index, double sums, binomial coefficients, Gaussian elimination, inequalities, absolute value, floor function and trigonometric formulas and equations.
---

## Setting and notation

Throughout this sheet, $n \in \N$ and the $a_k$, $b_k$ are real numbers (or complex numbers for sums). For a finite set $I$, we write $\sum_{i \in I} a_i$ and $\prod_{i \in I} a_i$; a sum over the empty set is $0$, a product over the empty set is $1$. We write $\{p, \dots, q\}$ for the set of integers $k$ with $p \leq k \leq q$.

The formulas are collected in the [standard sums and products](/en/standard-sums-and-products), [classic inequalities](/en/classic-inequalities) and [trigonometric identities](/en/trigonometric-identities) sheets.

## Sums and products

**Telescoping.** $\sum_{k=0}^{n} (a_{k+1} - a_k) = a_{n+1} - a_0$ and, if the $a_k$ are nonzero, $\prod_{k=0}^{n} \frac{a_{k+1}}{a_k} = \frac{a_{n+1}}{a_0}$.

**Change of index.** $\sum_{k=1}^{n} a_k = \sum_{j=0}^{n-1} a_{j+1}$ (with $j = k - 1$) and $\sum_{k=0}^{n} a_k = \sum_{j=0}^{n} a_{n-j}$ (with $j = n - k$).

> **Proposition (standard sums).** For $n \in \N^*$ and $x \in \C$:
>
> $$
> \sum_{k=1}^{n} k = \frac{n(n+1)}{2}, \qquad \sum_{k=1}^{n} k^2 = \frac{n(n+1)(2n+1)}{6}, \qquad \sum_{k=0}^{n} x^k = \begin{cases} \dfrac{1 - x^{n+1}}{1 - x} & \text{if } x \neq 1, \\ n + 1 & \text{if } x = 1. \end{cases}
> $$
>
> For all $a, b \in \C$: $a^n - b^n = (a - b) \sum_{k=0}^{n-1} a^k b^{n-1-k}$.

**Double sums.** Over a rectangle, the order can be swapped: $\sum_{i=1}^{n} \sum_{j=1}^{p} a_{ij} = \sum_{j=1}^{p} \sum_{i=1}^{n} a_{ij}$, and $\left( \sum_{i=1}^{n} a_i \right) \left( \sum_{j=1}^{p} b_j \right) = \sum_{i=1}^{n} \sum_{j=1}^{p} a_i b_j$. Over a triangle, rewrite the set of indices:

$$
\sum_{i=1}^{n} \sum_{j=i}^{n} a_{ij} = \sum_{1 \leq i \leq j \leq n} a_{ij} = \sum_{j=1}^{n} \sum_{i=1}^{j} a_{ij}.
$$

## Binomial coefficients

For $0 \leq k \leq n$, let $\binom{n}{k} = \dfrac{n!}{k! \, (n - k)!}$, with $0! = 1$; by convention $\binom{n}{k} = 0$ if $k < 0$ or $k > n$.

> **Proposition.** For $n \in \N$ and $k \in \Z$: $\binom{n}{k} = \binom{n}{n-k}$ and, for $n \geq 1$, $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$ (**Pascal's rule**). In particular, $\binom{n}{k}$ is an integer.

> **Binomial formula.** For all $a, b \in \C$ and $n \in \N$:
>
> $$
> (a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^k b^{n-k}.
> $$

Useful cases: $\sum_{k=0}^{n} \binom{n}{k} = 2^n$ and, for $n \geq 1$, $\sum_{k=0}^{n} (-1)^k \binom{n}{k} = 0$.

## Linear systems and Gaussian elimination

A system of two or three equations in two or three unknowns is solved with **elementary row operations**, which give an **equivalent** system (same solutions):

- swapping two rows, written $L_i \leftrightarrow L_j$;
- multiplying a row by a **nonzero** real number, written $L_i \leftarrow \lambda L_i$ ($\lambda \neq 0$);
- adding to a row a multiple of **another** row, written $L_i \leftarrow L_i + \lambda L_j$ ($j \neq i$).

This reduces the system to a triangular one, solved by back substitution. Geometrically, we look for the intersection of lines in $\R^2$ or planes in $\R^3$: it can be empty, a single point, or infinite.

## Inequalities

The order on $\R$ is compatible with addition ($a \leq b \implies a + c \leq b + c$) and with multiplication by a **nonnegative** real number; multiplying by a negative real number reverses inequalities. If $0 < a \leq b$, then $\frac{1}{b} \leq \frac{1}{a}$.

**Absolute value.** $|x| = \max(x, -x)$. For $a \in \R$ and $b \geq 0$: $|x - a| \leq b \iff a - b \leq x \leq a + b$, that is, $x$ is at distance at most $b$ from $a$.

> **Triangle inequality.** For all $x, y \in \R$: $\big\lvert \lvert x \rvert - \lvert y \rvert \big\rvert \leq \lvert x + y \rvert \leq \lvert x \rvert + \lvert y \rvert$.

A subset $A$ of $\R$ is **bounded above** if there is $M$ with $a \leq M$ for every $a \in A$; a **maximum** of $A$ is an upper bound that belongs to $A$. Likewise for bounded below and minimum; bounded means bounded above and below.

**Floor function.** For $x \in \R$, $\lfloor x \rfloor$ is the unique integer $n$ with $n \leq x < n + 1$. So $x - 1 < \lfloor x \rfloor \leq x$, and $\lfloor -2.5 \rfloor = -3$.

## Trigonometry

We write $a \equiv b \pmod{2\pi}$ if $a - b \in 2\pi\Z$. For every $x \in \R$, $\cos^2 x + \sin^2 x = 1$, and

$$
\cos(\pi - x) = -\cos x, \quad \sin(\pi - x) = \sin x, \quad \cos(\pi + x) = -\cos x, \quad \sin(\pi + x) = -\sin x,
$$

$$
\cos\left( \tfrac{\pi}{2} - x \right) = \sin x, \quad \sin\left( \tfrac{\pi}{2} - x \right) = \cos x, \quad \cos\left( \tfrac{\pi}{2} + x \right) = -\sin x, \quad \sin\left( \tfrac{\pi}{2} + x \right) = \cos x.
$$

Standard values: $\cos \frac{\pi}{6} = \frac{\sqrt{3}}{2}$, $\sin \frac{\pi}{6} = \frac{1}{2}$; $\cos \frac{\pi}{4} = \sin \frac{\pi}{4} = \frac{\sqrt{2}}{2}$; $\cos \frac{\pi}{3} = \frac{1}{2}$, $\sin \frac{\pi}{3} = \frac{\sqrt{3}}{2}$.

> **Addition formulas.** For all $a, b \in \R$:
>
> $$
> \cos(a \pm b) = \cos a \cos b \mp \sin a \sin b, \qquad \sin(a \pm b) = \sin a \cos b \pm \cos a \sin b.
> $$
>
> In particular $\cos(2a) = \cos^2 a - \sin^2 a = 2\cos^2 a - 1 = 1 - 2\sin^2 a$ and $\sin(2a) = 2 \sin a \cos a$.

Adding or subtracting two addition formulas gives:

$$
\cos a \cos b = \frac{\cos(a - b) + \cos(a + b)}{2}, \quad \sin a \sin b = \frac{\cos(a - b) - \cos(a + b)}{2}, \quad \sin a \cos b = \frac{\sin(a + b) + \sin(a - b)}{2}.
$$

**Tangent.** On $\R \setminus \left( \frac{\pi}{2} + \pi\Z \right)$, $\tan x = \frac{\sin x}{\cos x}$. It is odd, $\pi$-periodic ($\tan(\pi + x) = \tan x$), differentiable, with derivative $\tan' = 1 + \tan^2 = \frac{1}{\cos^2}$. Values: $\tan \frac{\pi}{6} = \frac{1}{\sqrt{3}}$, $\tan \frac{\pi}{4} = 1$, $\tan \frac{\pi}{3} = \sqrt{3}$. When the tangents are defined:

$$
\tan(a \pm b) = \frac{\tan a \pm \tan b}{1 \mp \tan a \tan b}, \qquad \cos x = \frac{1 - t^2}{1 + t^2}, \quad \sin x = \frac{2t}{1 + t^2} \quad \text{with } t = \tan \frac{x}{2}.
$$

> **Proposition (trigonometric equations).** For all $a, b \in \R$:
>
> 1. $\cos a = \cos b \iff a \equiv b \pmod{2\pi}$ or $a \equiv -b \pmod{2\pi}$;
> 2. $\sin a = \sin b \iff a \equiv b \pmod{2\pi}$ or $a \equiv \pi - b \pmod{2\pi}$;
> 3. if $\tan a$ and $\tan b$ are defined, $\tan a = \tan b \iff a - b \in \pi\Z$.

For every $x \in \R$, $|\sin x| \leq |x|$.

## Common mistakes

- Forgetting that an empty sum is $0$ and an empty product is $1$.
- Changing the index without changing the bounds, or swapping a triangular double sum as if it were rectangular.
- Multiplying an inequality by a number whose sign is unknown.
- Believing that $\lfloor -x \rfloor = -\lfloor x \rfloor$: this is false as soon as $x \notin \Z$.
- Writing $\cos a = \cos b \implies a = b$: this forgets the solutions $a \equiv -b \pmod{2\pi}$ and the period.
