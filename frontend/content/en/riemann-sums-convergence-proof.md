---
title: Riemann sums: proof of convergence and limits
kind: article
french: sommes-de-riemann
levels: First year of university (L1, MPSI, PCSI)
description: Why Riemann sums converge to the integral: proof for Lipschitz, continuous and piecewise continuous functions, error estimate and worked limits.
updated: 2026-12-25
---

## Statement

Let $a < b$ be real numbers and let $f : [a, b] \to \R$. For $n \geq 1$, cut $[a, b]$ into $n$ intervals of equal length $h = \dfrac{b - a}{n}$, at the points $x_k = a + kh$, $0 \leq k \leq n$. The left and right Riemann sums are

$$
S_n = \frac{b - a}{n} \sum_{k=0}^{n-1} f\left( a + k \, \frac{b - a}{n} \right), \qquad T_n = \frac{b - a}{n} \sum_{k=1}^{n} f\left( a + k \, \frac{b - a}{n} \right).
$$

> **Theorem (Riemann sums).** If $f$ is **piecewise continuous** on $[a, b]$, then
>
> $$
> S_n \xrightarrow[n \to +\infty]{} \int_a^b f(t) \, dt \qquad \text{and} \qquad T_n \xrightarrow[n \to +\infty]{} \int_a^b f(t) \, dt.
> $$

The most useful case is the interval $[0, 1]$:

$$
\frac{1}{n} \sum_{k=1}^{n} f\left( \frac{k}{n} \right) \xrightarrow[n \to +\infty]{} \int_0^1 f(t) \, dt.
$$

Here, piecewise continuous means continuous except at finitely many points, where $f$ has finite one-sided limits.

## Idea

The number $h f(x_k)$ is the signed area of the rectangle with base $[x_k, x_{k+1}]$ and height $f(x_k)$. On each small interval, compare this rectangle with the integral of $f$: the error comes from the gap between $f(t)$ and $f(x_k)$ for $t$ close to $x_k$. Depending on what is known about $f$, this gap is at most $K(t - x_k)$ (Lipschitz functions) or at most $\varepsilon$ (uniform continuity).

## Proof

Since $h f(x_k) = \int_{x_k}^{x_{k+1}} f(x_k) \, dt$, splitting the integral at the points $x_k$ gives, in all cases,

$$
\int_a^b f(t) \, dt - S_n = \sum_{k=0}^{n-1} \int_{x_k}^{x_{k+1}} \big( f(t) - f(x_k) \big) \, dt. \qquad (1)
$$

Moreover, $T_n - S_n = h \big( f(b) - f(a) \big)$ tends to $0$. So it is enough to deal with $S_n$.

### First case: f is Lipschitz

Suppose there is $K \geq 0$ such that $\lvert f(x) - f(y) \rvert \leq K \lvert x - y \rvert$ for all $x, y \in [a, b]$. For $t \in [x_k, x_{k+1}]$, we have $\lvert f(t) - f(x_k) \rvert \leq K (t - x_k)$. By the triangle inequality applied to (1),

$$
\left\lvert \int_a^b f(t) \, dt - S_n \right\rvert \leq \sum_{k=0}^{n-1} \int_{x_k}^{x_{k+1}} K (t - x_k) \, dt = n \cdot \frac{K h^2}{2} = \frac{K (b - a)^2}{2n}.
$$

The bound tends to $0$, so $S_n \to \int_a^b f$.

This covers functions of class $\mathcal{C}^1$: $f'$ is bounded on $[a, b]$, and the [mean value inequality](/en/mean-value-theorem-proof) allows us to take $K = \max_{[a, b]} \lvert f' \rvert$.

### Second case: f is continuous

Let $\varepsilon > 0$. The function $f$ is continuous on the closed bounded interval $[a, b]$, hence uniformly continuous ([Heine–Cantor theorem](/en/extreme-value-theorem-and-heine-theorem-proof)): there is $\delta > 0$ such that $\lvert f(x) - f(y) \rvert \leq \varepsilon$ whenever $x, y \in [a, b]$ satisfy $\lvert x - y \rvert \leq \delta$.

For $n \geq \dfrac{b - a}{\delta}$, we have $h \leq \delta$. Then $\lvert f(t) - f(x_k) \rvert \leq \varepsilon$ for every $k$ and every $t \in [x_k, x_{k+1}]$, and (1) gives

$$
\left\lvert \int_a^b f(t) \, dt - S_n \right\rvert \leq n \cdot \varepsilon h = \varepsilon (b - a).
$$

Since $\varepsilon$ is arbitrary, $S_n \to \int_a^b f$.

### General case: f is piecewise continuous

Let $a = c_0 < c_1 < \dots < c_p = b$ be a partition of $[a, b]$ whose points include all the discontinuities of $f$. The restriction of $f$ to each $(c_{j-1}, c_j)$ extends to a continuous function on $[c_{j-1}, c_j]$, so it is uniformly continuous and bounded. Hence $f$ is bounded on $[a, b]$, say $\lvert f \rvert \leq M$. Let $\varepsilon > 0$. Taking the smallest of the $p$ numbers obtained, we find $\delta > 0$ such that $\lvert f(x) - f(y) \rvert \leq \varepsilon$ whenever $x$ and $y$ lie in the **same** interval $(c_{j-1}, c_j)$ and $\lvert x - y \rvert \leq \delta$.

Take $n$ large enough that $h \leq \delta$, and split the intervals $[x_k, x_{k+1}]$ into two families.

- **Those containing no $c_j$.** Each is contained in a single $(c_{j-1}, c_j)$, and contributes at most $\varepsilon h$ to (1) in absolute value. There are at most $n$ of them.
- **Those containing some $c_j$.** Each $c_j$ lies in at most two of these intervals, so there are at most $2(p + 1)$ of them. Each contributes at most $2Mh$, because $\lvert f(t) - f(x_k) \rvert \leq 2M$.

Altogether,

$$
\left\lvert \int_a^b f(t) \, dt - S_n \right\rvert \leq \varepsilon (b - a) + 4 (p + 1) M h.
$$

The last term tends to $0$ as $n \to +\infty$: for $n$ large enough it is at most $\varepsilon$, and the error is at most $\varepsilon (b - a + 1)$. So $S_n \to \int_a^b f$.

## Rate of convergence

The bound in the first case is the best possible: for $f(x) = Kx$, the error is exactly $\dfrac{K (b - a)^2}{2n}$. For a function of class $\mathcal{C}^1$, we even know the limit of $n$ times the error.

> **Proposition.** If $f$ is of class $\mathcal{C}^1$ on $[a, b]$, then
>
> $$
> n \left( \int_a^b f(t) \, dt - S_n \right) \xrightarrow[n \to +\infty]{} \frac{b - a}{2} \big( f(b) - f(a) \big).
> $$

*Proof.* Integrating by parts, with $t \mapsto t - x_{k+1}$ as an antiderivative of $1$, we get

$$
\int_{x_k}^{x_{k+1}} \big( f(t) - f(x_k) \big) \, dt = \int_{x_k}^{x_{k+1}} (x_{k+1} - t) f'(t) \, dt,
$$

because the boundary term vanishes at both ends. Let $\varepsilon > 0$. The function $f'$ is uniformly continuous on $[a, b]$: for $n$ large enough, $\lvert f'(t) - f'(x_k) \rvert \leq \varepsilon$ for every $k$ and every $t \in [x_k, x_{k+1}]$. Since $\int_{x_k}^{x_{k+1}} (x_{k+1} - t) \, dt = \dfrac{h^2}{2}$, summing over $k$ gives

$$
\left\lvert \int_a^b f(t) \, dt - S_n - \frac{h^2}{2} \sum_{k=0}^{n-1} f'(x_k) \right\rvert \leq n \cdot \frac{\varepsilon h^2}{2}.
$$

Multiply by $n$: since $nh = b - a$,

$$
\left\lvert n \left( \int_a^b f(t) \, dt - S_n \right) - \frac{b - a}{2} \cdot h \sum_{k=0}^{n-1} f'(x_k) \right\rvert \leq \frac{\varepsilon (b - a)^2}{2}.
$$

Now $h \sum_{k=0}^{n-1} f'(x_k)$ is a Riemann sum of the continuous function $f'$: it tends to $\int_a^b f'(t) \, dt = f(b) - f(a)$. The result follows.

For the right sums, $T_n = S_n + h \big( f(b) - f(a) \big)$ gives the opposite limit.

## How to recognize a Riemann sum

The goal is the limit of a sum whose number of terms grows with $n$.

1. **Factor out $\dfrac{1}{n}$**, taking the highest power of $n$ out of each term, so that $k$ appears only through $\dfrac{k}{n}$.
2. **Write what remains as $f\left( \dfrac{k}{n} \right)$**, with a function $f$ that does not depend on $n$.
3. **Read off the interval**: if $k$ runs from $1$ to $n$ (or from $0$ to $n - 1$), it is $[0, 1]$; if $k$ runs from $1$ to $2n$, it is $[0, 2]$.
4. **Check that $f$ is continuous** (or piecewise continuous) on this interval, endpoints included, then compute the integral.

Adding or removing one term, with $\dfrac{k}{n}$ in the interval, does not change the limit: $f$ is bounded, so $\dfrac{1}{n} f\left( \dfrac{k}{n} \right)$ tends to $0$. For a **product** of positive terms, take the logarithm first.

## Worked examples

### Two classic sums

*Find the limits of $u_n = \displaystyle\sum_{k=1}^{n} \frac{1}{n + k}$ and $v_n = \displaystyle\sum_{k=1}^{n} \frac{n}{n^2 + k^2}$.*

Factor out $\dfrac{1}{n}$:

$$
u_n = \frac{1}{n} \sum_{k=1}^{n} \frac{1}{1 + \frac{k}{n}} \longrightarrow \int_0^1 \frac{dx}{1 + x} = \ln 2, \qquad v_n = \frac{1}{n} \sum_{k=1}^{n} \frac{1}{1 + \left( \frac{k}{n} \right)^2} \longrightarrow \int_0^1 \frac{dx}{1 + x^2} = \frac{\pi}{4}.
$$

The functions $x \mapsto \dfrac{1}{1 + x}$ and $x \mapsto \dfrac{1}{1 + x^2}$ are indeed continuous on $[0, 1]$. The proposition says more about the first limit: here $u_n = T_n$, so $n (\ln 2 - u_n) \to -\dfrac{1}{2} \left( \dfrac{1}{2} - 1 \right) = \dfrac{1}{4}$.

### A sum with 2n terms

*Find the limit of $w_n = \displaystyle\sum_{k=n+1}^{3n} \frac{1}{k}$.*

Put $k = n + j$, with $1 \leq j \leq 2n$:

$$
w_n = \sum_{j=1}^{2n} \frac{1}{n + j} = \frac{1}{n} \sum_{j=1}^{2n} \frac{1}{1 + \frac{j}{n}}.
$$

This is a Riemann sum of $x \mapsto \dfrac{1}{1 + x}$ on $[0, 2]$, cut into $2n$ intervals of length $\dfrac{1}{n}$. So $w_n \to \displaystyle\int_0^2 \frac{dx}{1 + x} = \ln 3$.

### A product

*Find the limit of $p_n = \displaystyle\left( \prod_{k=1}^{n} \left( 1 + \frac{k^2}{n^2} \right) \right)^{1/n}$.*

All the factors are positive, and

$$
\ln p_n = \frac{1}{n} \sum_{k=1}^{n} \ln\left( 1 + \left( \frac{k}{n} \right)^2 \right) \longrightarrow \int_0^1 \ln(1 + x^2) \, dx.
$$

By parts,

$$
\int_0^1 \ln(1 + x^2) \, dx = \big[ x \ln(1 + x^2) \big]_0^1 - \int_0^1 \frac{2x^2}{1 + x^2} \, dx = \ln 2 - 2 \left( 1 - \frac{\pi}{4} \right) = \ln 2 - 2 + \frac{\pi}{2}.
$$

The exponential is continuous, so $p_n \to 2 \, e^{\frac{\pi}{2} - 2}$.

### A hidden Riemann sum

*Find the limit of $s_n = \displaystyle\sum_{k=1}^{n} \sin\left( \frac{k}{n^2} \right)$.*

The term $\sin\left( \dfrac{k}{n^2} \right)$ is not of the form $\dfrac{1}{n} f\left( \dfrac{k}{n} \right)$. But $\dfrac{k}{n^2}$ is small, and $\lvert \sin x - x \rvert \leq \dfrac{x^3}{6}$ for $x \geq 0$. Since $0 \leq \dfrac{k}{n^2} \leq \dfrac{1}{n}$,

$$
\left\lvert s_n - \sum_{k=1}^{n} \frac{k}{n^2} \right\rvert \leq n \cdot \frac{1}{6 n^3} = \frac{1}{6 n^2}.
$$

Now $\displaystyle\sum_{k=1}^{n} \frac{k}{n^2} = \frac{1}{n} \sum_{k=1}^{n} \frac{k}{n}$ tends to $\displaystyle\int_0^1 x \, dx = \frac{1}{2}$. So $s_n \to \dfrac{1}{2}$.

## Common mistakes

- **The factor $\frac{1}{n}$ is missing.** The sum $\displaystyle\sum_{k=1}^{n} \frac{1}{\sqrt{n + k}}$ equals $\sqrt{n} \times \displaystyle\frac{1}{n} \sum_{k=1}^{n} \frac{1}{\sqrt{1 + \frac{k}{n}}}$. The Riemann sum tends to $\displaystyle\int_0^1 \frac{dx}{\sqrt{1 + x}} = 2(\sqrt{2} - 1)$: the original sum tends to $+\infty$, and it is asymptotically equivalent to $2(\sqrt{2} - 1) \sqrt{n}$.
- **The function depends on $n$.** In $\displaystyle\sum_{k=1}^{n} \frac{n}{n^2 + k}$, factoring out $\dfrac{1}{n}$ leaves $\dfrac{1}{1 + \frac{k}{n^2}}$, which is not a fixed function of $\dfrac{k}{n}$. The squeeze theorem is enough: the sum lies between $\dfrac{n^2}{n^2 + n}$ and $\dfrac{n^2}{n^2 + 1}$, so it tends to $1$.
- **The function is not continuous on the closed interval.** The theorem does not apply to $\displaystyle\frac{1}{n} \sum_{k=1}^{n} \ln \frac{k}{n}$, because $\ln$ is unbounded near $0$. Compare with an integral: $\ln$ is increasing, so
  $$\int_{\frac{k-1}{n}}^{\frac{k}{n}} \ln t \, dt \leq \frac{1}{n} \ln \frac{k}{n} \ (2 \leq k \leq n) \qquad \text{and} \qquad \frac{1}{n} \ln \frac{k}{n} \leq \int_{\frac{k}{n}}^{\frac{k+1}{n}} \ln t \, dt \ (1 \leq k \leq n - 1).$$
  The term $k = n$ is zero, the term $k = 1$ equals $-\dfrac{\ln n}{n}$, and $\displaystyle\int_{\frac{1}{n}}^{1} \ln t \, dt = -1 + \frac{1}{n} + \frac{\ln n}{n}$. Summing,
  $$-1 + \frac{1}{n} \leq \frac{1}{n} \sum_{k=1}^{n} \ln \frac{k}{n} \leq -1 + \frac{1}{n} + \frac{\ln n}{n}.$$
  So the limit is $-1$, that is, $\dfrac{(n!)^{1/n}}{n} \to \dfrac{1}{e}$, in agreement with [Stirling's formula](/en/stirling-formula-proof).

## Remarks

- **Points other than the endpoints.** In all three cases, $f(x_k)$ can be replaced by $f(\xi_k)$, where $\xi_k$ is any point of $[x_k, x_{k+1}]$: the limit is the same. For Lipschitz $f$, the bound $\dfrac{K (b - a)^2}{2n}$ even remains valid, because $\displaystyle\int_{x_k}^{x_{k+1}} \lvert t - \xi_k \rvert \, dt = \frac{(\xi_k - x_k)^2 + (x_{k+1} - \xi_k)^2}{2} \leq \frac{h^2}{2}$.
- **Without a hypothesis on $f$, the limit of $S_n$ says nothing.** On $[0, 1]$, let $f$ equal $1$ at rational points and $0$ elsewhere. The points $\dfrac{k}{n}$ are rational, so $S_n = 1$ for every $n$. With the points $\dfrac{k}{n} + \dfrac{1}{n \sqrt{2}}$, which are irrational and lie in the same intervals, all the sums equal $0$. This function is not piecewise continuous.
- **Do not confuse** Riemann sums with the Riemann series $\displaystyle\sum \frac{1}{k^\alpha}$, also called [p-series](/en/p-series-and-harmonic-series-proof). In the partial sum $\displaystyle\sum_{k=1}^{n} \frac{1}{k^\alpha}$, the term of index $k$ does not depend on $n$; in a Riemann sum, it depends in general on both $k$ and $n$.

See also: [Integration on a closed interval](/en/integration-on-a-closed-interval) and [Standard limits and asymptotic equivalents](/en/standard-limits-and-asymptotic-equivalents).
