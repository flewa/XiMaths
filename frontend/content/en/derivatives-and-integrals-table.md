---
title: Table of derivatives and antiderivatives
kind: sheet
french: derivees-primitives-usuelles
levels: First year of university (L1, MPSI, PCSI)
description: Derivatives and antiderivatives of the standard functions, with their domains, the rules for sums, products, quotients and compositions, integration by parts and substitution, and the common mistakes.
---

## Setting and notation

Each formula holds on every **interval** where the expressions are defined. An antiderivative is only given up to a constant: on an interval, two antiderivatives of the same function differ by a constant; on a union of disjoint intervals, the constant may change from one interval to the other. Throughout, $\alpha$ is a real number, $n$ a positive integer and $a$ a positive real number. We write $\operatorname{ch}$, $\operatorname{sh}$ and $\operatorname{th}$ for $\cosh$, $\sinh$ and $\tanh$.

## Derivatives of the standard functions

$$
\begin{array}{lll}
f(x) & f'(x) & \text{where differentiable} \\[2.4ex] \hline
x^n & n x^{n-1} & \R \\[2.4ex]
x^\alpha & \alpha x^{\alpha - 1} & (0, +\infty) \\[2.4ex]
\dfrac{1}{x} & -\dfrac{1}{x^2} & \R^* \\[2.4ex]
\sqrt{x} & \dfrac{1}{2\sqrt{x}} & (0, +\infty) \\[2.4ex]
e^x & e^x & \R \\[2.4ex]
a^x & a^x \ln a & \R \\[2.4ex]
\ln x & \dfrac{1}{x} & (0, +\infty) \\[2.4ex]
\ln \lvert x \rvert & \dfrac{1}{x} & \R^* \\[2.4ex]
\cos x & -\sin x & \R \\[2.4ex]
\sin x & \cos x & \R \\[2.4ex]
\tan x & 1 + \tan^2 x = \dfrac{1}{\cos^2 x} & x \notin \dfrac{\pi}{2} + \pi\Z \\[2.4ex]
\arcsin x & \dfrac{1}{\sqrt{1 - x^2}} & (-1, 1) \\[2.4ex]
\arccos x & -\dfrac{1}{\sqrt{1 - x^2}} & (-1, 1) \\[2.4ex]
\arctan x & \dfrac{1}{1 + x^2} & \R \\[2.4ex]
\operatorname{ch} x & \operatorname{sh} x & \R \\[2.4ex]
\operatorname{sh} x & \operatorname{ch} x & \R \\[2.4ex]
\operatorname{th} x & 1 - \operatorname{th}^2 x = \dfrac{1}{\operatorname{ch}^2 x} & \R
\end{array}
$$

## Rules: operations and compositions

If $u$ and $v$ are differentiable and $\lambda$ is a constant:

$$
(u + v)' = u' + v', \qquad (\lambda u)' = \lambda u', \qquad (uv)' = u'v + uv', \qquad \left( \frac{u}{v} \right)' = \frac{u'v - uv'}{v^2} \quad (v \neq 0).
$$

**Chain rule.** $(v \circ u)' = u' \times (v' \circ u)$. Hence, for $u$ differentiable:

$$
(u^n)' = n u' u^{n-1}, \qquad \left( \frac{1}{u} \right)' = -\frac{u'}{u^2}, \qquad (\sqrt{u})' = \frac{u'}{2\sqrt{u}} \quad (u > 0),
$$

$$
(e^u)' = u' e^u, \qquad (\ln \lvert u \rvert)' = \frac{u'}{u} \quad (u \neq 0), \qquad (\cos u)' = -u' \sin u, \qquad (\sin u)' = u' \cos u.
$$

**Inverse function.** If $f$ is a differentiable bijection from $I$ onto $J$ and $f'$ does not vanish on $I$, then $f^{-1}$ is differentiable on $J$ and $(f^{-1})' = \dfrac{1}{f' \circ f^{-1}}$.

## Antiderivatives of the standard functions

$$
\begin{array}{lll}
f(x) & \text{an antiderivative } F(x) & \text{on} \\[2.4ex] \hline
x^\alpha \ (\alpha \neq -1) & \dfrac{x^{\alpha + 1}}{\alpha + 1} & (0, +\infty) \ \text{(or } \R \text{ if } \alpha \in \N) \\[2.4ex]
\dfrac{1}{x} & \ln \lvert x \rvert & (-\infty, 0) \ \text{or} \ (0, +\infty) \\[2.4ex]
e^{\lambda x} \ (\lambda \in \C^*) & \dfrac{e^{\lambda x}}{\lambda} & \R \\[2.4ex]
\ln x & x \ln x - x & (0, +\infty) \\[2.4ex]
\cos x & \sin x & \R \\[2.4ex]
\sin x & -\cos x & \R \\[2.4ex]
\dfrac{1}{\cos^2 x} = 1 + \tan^2 x & \tan x & \left( -\dfrac{\pi}{2}, \dfrac{\pi}{2} \right) \ \text{(modulo } \pi) \\[2.4ex]
\tan x & -\ln \lvert \cos x \rvert & \left( -\dfrac{\pi}{2}, \dfrac{\pi}{2} \right) \ \text{(modulo } \pi) \\[2.4ex]
\operatorname{ch} x & \operatorname{sh} x & \R \\[2.4ex]
\operatorname{sh} x & \operatorname{ch} x & \R \\[2.4ex]
\dfrac{1}{1 + x^2} & \arctan x & \R \\[2.4ex]
\dfrac{1}{a^2 + x^2} & \dfrac{1}{a} \arctan \dfrac{x}{a} & \R \\[2.4ex]
\dfrac{1}{\sqrt{1 - x^2}} & \arcsin x & (-1, 1) \\[2.4ex]
\dfrac{1}{\sqrt{a^2 - x^2}} & \arcsin \dfrac{x}{a} & (-a, a) \\[2.4ex]
\dfrac{1}{x^2 - a^2} & \dfrac{1}{2a} \ln \left\lvert \dfrac{x - a}{x + a} \right\rvert & \text{each interval avoiding } \pm a \\[2.4ex]
\dfrac{1}{\sqrt{x^2 + 1}} & \ln\left( x + \sqrt{x^2 + 1} \right) & \R \\[2.4ex]
\dfrac{1}{\sqrt{x^2 - 1}} & \ln\left( x + \sqrt{x^2 - 1} \right) & (1, +\infty)
\end{array}
$$

## Antiderivatives of compositions

Read the differentiation rules backwards. For $u$ continuously differentiable:

$$
u' u^\alpha \longmapsto \frac{u^{\alpha + 1}}{\alpha + 1} \ (\alpha \neq -1), \qquad \frac{u'}{u} \longmapsto \ln \lvert u \rvert, \qquad \frac{u'}{\sqrt{u}} \longmapsto 2\sqrt{u}, \qquad u' e^u \longmapsto e^u,
$$

$$
u' \cos u \longmapsto \sin u, \qquad u' \sin u \longmapsto -\cos u, \qquad \frac{u'}{1 + u^2} \longmapsto \arctan u, \qquad \frac{u'}{\sqrt{1 - u^2}} \longmapsto \arcsin u.
$$

Example: $\dfrac{x}{1 + x^2} = \dfrac{1}{2} \cdot \dfrac{2x}{1 + x^2}$ has antiderivative $\dfrac{1}{2} \ln(1 + x^2)$.

## Methods

**Integration by parts.** For $u, v$ continuously differentiable on $[a, b]$:

$$
\int_a^b u'(t) v(t) \, dt = \big[ u(t) v(t) \big]_a^b - \int_a^b u(t) v'(t) \, dt.
$$

Use it for $t^n e^t$, $t^n \cos t$, $\ln t$, $\arctan t$: differentiate the factor that simplifies.

**Substitution.** If $\varphi$ is continuously differentiable on $[\alpha, \beta]$ and $f$ is continuous on $\varphi([\alpha, \beta])$:

$$
\int_{\varphi(\alpha)}^{\varphi(\beta)} f(x) \, dx = \int_\alpha^\beta f\big( \varphi(t) \big) \varphi'(t) \, dt.
$$

**Exponential times trigonometric.** $e^{ax} \cos(bx)$ and $e^{ax} \sin(bx)$ are the real and imaginary parts of $e^{(a + ib)x}$, whose antiderivative is $\dfrac{e^{(a + ib)x}}{a + ib}$ when $(a, b) \neq (0, 0)$.

**Powers of cos and sin.** Use power reduction (see the [trigonometric identities](/en/trigonometric-identities)), or, for an odd power, substitute $u = \sin x$ or $u = \cos x$: $\cos^3 x = (1 - \sin^2 x) \cos x$ has antiderivative $\sin x - \dfrac{\sin^3 x}{3}$.

## Common mistakes

- An antiderivative of $\dfrac{1}{x^2}$ is $-\dfrac{1}{x}$, not a logarithm: the logarithm only appears for the exponent $-1$.
- $\ln \lvert x \rvert$ is an antiderivative of $\dfrac{1}{x}$ on each of the two intervals $(-\infty, 0)$ and $(0, +\infty)$ separately; one never integrates $\dfrac{1}{x}$ across $0$.
- Signs: an antiderivative of $\tan x$ is $-\ln \lvert \cos x \rvert$, and an antiderivative of $\sin x$ is $-\cos x$.
- In a substitution, change the bounds and the element $dx$ too.
