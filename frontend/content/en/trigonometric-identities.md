---
title: Trigonometric identities
kind: sheet
french: formulaire-trigonometrie
levels: First year of university (L1, MPSI, PCSI)
description: Every trigonometric identity to know: exact values, symmetries, addition, double-angle, product-to-sum and sum-to-product formulas, half-angle tangent, equations, with their conditions of validity.
---

## Setting and notation

Angles are in radians and $a, b, p, q, x$ denote real numbers. The tangent is defined at $x$ as soon as $\cos x \neq 0$, that is for $x \notin \frac{\pi}{2} + \pi\Z$. We write $x \equiv a \pmod{2\pi}$ when $x - a \in 2\pi\Z$.

The functions $\cos$ and $\sin$ are $2\pi$-periodic, $\tan$ is $\pi$-periodic; $\cos$ is even, $\sin$ and $\tan$ are odd.

The course: [Sums, inequalities and trigonometry](/en/sums-inequalities-and-trigonometry), [Complex numbers](/en/complex-numbers) and [Elementary functions](/en/elementary-functions).

## Exact values

$$
\begin{array}{c|ccccc}
x & 0 & \dfrac{\pi}{6} & \dfrac{\pi}{4} & \dfrac{\pi}{3} & \dfrac{\pi}{2} \\[1.6ex] \hline
\cos x & 1 & \dfrac{\sqrt{3}}{2} & \dfrac{\sqrt{2}}{2} & \dfrac{1}{2} & 0 \\[1.6ex]
\sin x & 0 & \dfrac{1}{2} & \dfrac{\sqrt{2}}{2} & \dfrac{\sqrt{3}}{2} & 1 \\[1.6ex]
\tan x & 0 & \dfrac{\sqrt{3}}{3} & 1 & \sqrt{3} & \text{undefined}
\end{array}
$$

The other values follow from the symmetries below: for instance $\cos \frac{2\pi}{3} = -\frac{1}{2}$ and $\sin \frac{5\pi}{6} = \frac{1}{2}$.

## Pythagorean identities and symmetries

$$
\cos^2 x + \sin^2 x = 1, \qquad 1 + \tan^2 x = \frac{1}{\cos^2 x}.
$$

$$
\cos(\pi - x) = -\cos x, \qquad \sin(\pi - x) = \sin x,
$$

$$
\cos(\pi + x) = -\cos x, \qquad \sin(\pi + x) = -\sin x,
$$

$$
\cos\left( \frac{\pi}{2} - x \right) = \sin x, \qquad \sin\left( \frac{\pi}{2} - x \right) = \cos x,
$$

$$
\cos\left( \frac{\pi}{2} + x \right) = -\sin x, \qquad \sin\left( \frac{\pi}{2} + x \right) = \cos x.
$$

For the tangent, whenever both sides are defined: $\tan(\pi + x) = \tan x$ and $\tan\left( \frac{\pi}{2} - x \right) = \dfrac{1}{\tan x}$.

## Addition formulas

$$
\cos(a + b) = \cos a \cos b - \sin a \sin b, \qquad \cos(a - b) = \cos a \cos b + \sin a \sin b,
$$

$$
\sin(a + b) = \sin a \cos b + \cos a \sin b, \qquad \sin(a - b) = \sin a \cos b - \cos a \sin b,
$$

$$
\tan(a + b) = \frac{\tan a + \tan b}{1 - \tan a \tan b}, \qquad \tan(a - b) = \frac{\tan a - \tan b}{1 + \tan a \tan b}.
$$

The tangent formulas hold when $\tan a$, $\tan b$ and the left-hand side are defined.

## Double angle, triple angle and power reduction

$$
\cos 2a = \cos^2 a - \sin^2 a = 2\cos^2 a - 1 = 1 - 2\sin^2 a,
$$

$$
\sin 2a = 2 \sin a \cos a, \qquad \tan 2a = \frac{2 \tan a}{1 - \tan^2 a}.
$$

$$
\cos 3a = 4\cos^3 a - 3\cos a, \qquad \sin 3a = 3\sin a - 4\sin^3 a.
$$

**Power reduction** (linearization): replace a product or a power by a sum, to integrate or differentiate more easily.

$$
\cos^2 a = \frac{1 + \cos 2a}{2}, \qquad \sin^2 a = \frac{1 - \cos 2a}{2}, \qquad \sin a \cos a = \frac{\sin 2a}{2},
$$

$$
\cos a \cos b = \frac{\cos(a - b) + \cos(a + b)}{2}, \qquad \sin a \sin b = \frac{\cos(a - b) - \cos(a + b)}{2},
$$

$$
\sin a \cos b = \frac{\sin(a + b) + \sin(a - b)}{2}.
$$

For higher powers, use Euler's formulas (see below).

## Sum-to-product formulas

These factor a sum, to solve an equation or study a sign:

$$
\cos p + \cos q = 2 \cos \frac{p + q}{2} \cos \frac{p - q}{2}, \qquad \cos p - \cos q = -2 \sin \frac{p + q}{2} \sin \frac{p - q}{2},
$$

$$
\sin p + \sin q = 2 \sin \frac{p + q}{2} \cos \frac{p - q}{2}, \qquad \sin p - \sin q = 2 \cos \frac{p + q}{2} \sin \frac{p - q}{2}.
$$

## Tangent half-angle substitution

For $x \notin \pi + 2\pi\Z$, let $t = \tan \frac{x}{2}$. Then

$$
\cos x = \frac{1 - t^2}{1 + t^2}, \qquad \sin x = \frac{2t}{1 + t^2}, \qquad \tan x = \frac{2t}{1 - t^2} \quad (t^2 \neq 1).
$$

This change of variable turns the integral of a rational function of $\cos x$ and $\sin x$ into the integral of a rational function of $t$, with $dx = \dfrac{2 \, dt}{1 + t^2}$.

## Writing a cos x + b sin x as a single cosine

For $(a, b) \neq (0, 0)$, let $R = \sqrt{a^2 + b^2}$ and choose $\varphi$ with $\cos \varphi = \dfrac{a}{R}$ and $\sin \varphi = \dfrac{b}{R}$. Then, for every $x$:

$$
a \cos x + b \sin x = R \cos(x - \varphi).
$$

This is how one solves $a \cos x + b \sin x = c$, or finds the amplitude of a sum of oscillations.

## Trigonometric equations

$$
\cos x = \cos a \iff x \equiv a \pmod{2\pi} \ \text{ or } \ x \equiv -a \pmod{2\pi},
$$

$$
\sin x = \sin a \iff x \equiv a \pmod{2\pi} \ \text{ or } \ x \equiv \pi - a \pmod{2\pi},
$$

$$
\tan x = \tan a \iff x \equiv a \pmod{\pi} \qquad \left( x, a \notin \frac{\pi}{2} + \pi\Z \right).
$$

## Link with the complex exponential

Euler's and de Moivre's formulas recover all the identities above:

$$
\cos x = \frac{e^{ix} + e^{-ix}}{2}, \qquad \sin x = \frac{e^{ix} - e^{-ix}}{2i},
$$

$$
(\cos x + i \sin x)^n = \cos(nx) + i \sin(nx) \quad (n \in \Z).
$$

For instance, $\cos(a + b) + i \sin(a + b) = e^{i(a + b)} = e^{ia} e^{ib}$ gives both addition formulas at once, by expanding the product and comparing real and imaginary parts.

## Common mistakes

- In $\cos x = \cos a$, one forgets the second family of solutions $x \equiv -a \pmod{2\pi}$; in $\sin x = \sin a$, the family $x \equiv \pi - a \pmod{2\pi}$.
- $\arcsin(\sin x) = x$ only for $x \in \left[ -\frac{\pi}{2}, \frac{\pi}{2} \right]$; likewise $\arccos(\cos x) = x$ only on $[0, \pi]$.
- $\cos(a + b) \neq \cos a + \cos b$: the addition formulas are not linear.
- $\cos^2 x$ means $(\cos x)^2$, whereas $\cos(x^2)$ is a different function.
