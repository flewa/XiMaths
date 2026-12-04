---
title: Fourier series: coefficients, Parseval, Dirichlet
kind: sheet
french: series-de-fourier
levels: Second and third year of university (L2, L3)
description: Fourier series summary: complex and real coefficients, Parseval's identity, Dirichlet's theorem, normal convergence, Fejér, classic computations of ζ(2) and ζ(4), and the heat equation.
---

## Setting and notation

Throughout this sheet, $f : \R \to \C$ is $2\pi$-periodic and **piecewise continuous**. For a period $T$, replace $nt$ by $n\omega t$ with $\omega = \dfrac{2\pi}{T}$, and $\dfrac{1}{2\pi} \int_{-\pi}^{\pi}$ by $\dfrac{1}{T} \int_{0}^{T}$.

## Fourier coefficients

$$
c_n(f) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(t) e^{-int} \, \mathrm{d}t \quad (n \in \Z), \qquad a_n(f) = \frac{1}{\pi} \int_{-\pi}^{\pi} f(t) \cos(nt) \, \mathrm{d}t, \qquad b_n(f) = \frac{1}{\pi} \int_{-\pi}^{\pi} f(t) \sin(nt) \, \mathrm{d}t.
$$

The two forms are related by $a_n = c_n + c_{-n}$ and $b_n = i(c_n - c_{-n})$ for $n \geq 1$, and $a_0 = 2c_0$. The **partial sums** of the Fourier series are

$$
S_N(f)(x) = \sum_{n=-N}^{N} c_n e^{inx}, \qquad S_N(f)(x) = \frac{a_0}{2} + \sum_{n=1}^{N} (a_n \cos nx + b_n \sin nx).
$$

- If $f$ is **even**, $b_n = 0$ and $a_n = \dfrac{2}{\pi} \displaystyle \int_0^\pi f(t) \cos(nt) \, \mathrm{d}t$; if $f$ is **odd**, $a_n = 0$ and $b_n = \dfrac{2}{\pi} \displaystyle \int_0^\pi f(t) \sin(nt) \, \mathrm{d}t$.
- If $f$ is real-valued, $c_{-n} = \overline{c_n}$, and the $a_n$, $b_n$ are real.
- If $f$ is continuous and piecewise $\mathcal{C}^1$, $c_n(f') = in \, c_n(f)$: each differentiation multiplies the coefficients by $in$.
- **Riemann–Lebesgue lemma**: $c_n(f) \to 0$ as $|n| \to +\infty$.

## The Hilbert space point of view

On the space of $2\pi$-periodic piecewise continuous functions, let $\langle f, g \rangle = \dfrac{1}{2\pi} \displaystyle \int_{-\pi}^{\pi} f \, \overline{g}$. The functions $e_n : t \mapsto e^{int}$, $n \in \Z$, form an orthonormal family, $c_n(f) = \langle f, e_n \rangle$, and $S_N(f)$ is the orthogonal projection of $f$ onto $\operatorname{span}(e_{-N}, \dots, e_N)$: it is the trigonometric polynomial of degree $N$ closest to $f$ in mean square.

> **Theorem (Parseval).** For $f$ piecewise continuous, with $\|f\|_2^2 = \dfrac{1}{2\pi} \displaystyle \int_{-\pi}^{\pi} |f(t)|^2 \, \mathrm{d}t$:
>
> $$
> \|f\|_2^2 = \sum_{n \in \Z} |c_n|^2, \qquad \|f\|_2^2 = \frac{|a_0|^2}{4} + \frac{1}{2} \sum_{n=1}^{+\infty} \left( |a_n|^2 + |b_n|^2 \right),
> $$
>
> and $S_N(f)$ converges to $f$ in mean square.

The inequality $\sum |c_n|^2 \leq \|f\|_2^2$ (**Bessel**) is immediate; equality requires the density of trigonometric polynomials.

## Pointwise and uniform convergence

> **Theorem (Dirichlet).** If $f$ is piecewise $\mathcal{C}^1$, then for every real $x$,
>
> $$
> S_N(f)(x) \xrightarrow[N \to +\infty]{} \frac{f(x^+) + f(x^-)}{2}.
> $$
>
> In particular, the Fourier series converges to $f(x)$ at every point where $f$ is continuous.

> **Theorem (normal convergence).** If $f$ is **continuous** and piecewise $\mathcal{C}^1$, then $\sum |c_n| < +\infty$ and the Fourier series converges normally to $f$ on $\R$.

**Fejér.** For $f$ merely continuous, the Cesàro means $\dfrac{1}{N} \sum_{k=0}^{N-1} S_k(f)$ converge uniformly to $f$. By contrast, the Fourier series of a continuous function may diverge at a point.

## Classic examples

- **The function $x$.** For $f$ odd and equal to $x$ on $(-\pi, \pi)$: $b_n = \dfrac{2(-1)^{n+1}}{n}$. Dirichlet at $\dfrac{\pi}{2}$ gives back $\dfrac{\pi}{4} = \sum_{k \geq 0} \dfrac{(-1)^k}{2k + 1}$, and Parseval gives $\dfrac{\pi^2}{3} = \dfrac{1}{2} \sum \dfrac{4}{n^2}$, that is $\displaystyle \sum_{n=1}^{+\infty} \frac{1}{n^2} = \frac{\pi^2}{6}$ (for an elementary proof, see the [Basel problem](/en/basel-problem-proof)).
- **The function $x^2$.** For $f$ even and equal to $x^2$ on $[-\pi, \pi]$: $a_0 = \dfrac{2\pi^2}{3}$ and $a_n = \dfrac{4(-1)^n}{n^2}$. Parseval gives $\displaystyle \sum_{n=1}^{+\infty} \frac{1}{n^4} = \frac{\pi^4}{90}$.
- **Square wave.** For $f$ odd and equal to $1$ on $(0, \pi)$: $b_n = \dfrac{4}{\pi n}$ for odd $n$, $0$ otherwise.

## Application: the heat equation

For $\dfrac{\partial u}{\partial t} = \dfrac{\partial^2 u}{\partial x^2}$ on $[0, \pi]$ with $u(t, 0) = u(t, \pi) = 0$ and $u(0, x) = f(x)$, look for $u(t, x) = \sum_{n \geq 1} \beta_n(t) \sin(nx)$. The equation gives $\beta_n' = -n^2 \beta_n$, so $u(t, x) = \sum_{n \geq 1} b_n e^{-n^2 t} \sin(nx)$, where the $b_n$ are the coefficients of the odd extension of $f$.

## Common mistakes

- Dirichlet's theorem gives the **average** of the left and right limits: at a jump, the series does not converge to $f(x)$.
- A piecewise continuous function does not necessarily have a Fourier series that converges everywhere; a regularity assumption is needed, such as piecewise $\mathcal{C}^1$.
- Normal convergence requires $f$ to be **continuous** on the whole of $\R$, including at the ends of the period: $x$ on $(-\pi, \pi)$, extended by periodicity, has a jump at $\pi$.
- Near a jump, the partial sums overshoot the value of the function by about $9\,\%$ of the jump, whatever $N$ (Gibbs phenomenon): the convergence is not uniform.
