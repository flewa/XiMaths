---
title: Complex numbers and trigonometry
kind: sheet
french: nombres-complexes
levels: First year of university (L1, MPSI, PCSI)
description: First-year summary on complex numbers: conjugate and modulus, triangle inequality, complex exponential, Euler and de Moivre formulas, half-angle technique, linearization, n-th roots, quadratic equations and plane geometry with complex numbers.
---

## Setting and notation

Every complex number $z$ can be written uniquely as $z = a + ib$ with $(a, b) \in \R^2$: $a = \operatorname{Re} z$ is its real part, $b = \operatorname{Im} z$ its imaginary part. Its **conjugate** is $\overline{z} = a - ib$ and its **modulus** is $|z| = \sqrt{a^2 + b^2}$. We write $\mathbb{U} = \{ z \in \C : |z| = 1 \}$.

The trigonometric formulas used below are collected in the [trigonometric identities](/en/trigonometric-identities) sheet.

## Conjugate and modulus

> **Proposition.** For all $z, w \in \C$:
>
> $$
> \overline{z + w} = \overline{z} + \overline{w}, \qquad \overline{z w} = \overline{z} \, \overline{w}, \qquad z \overline{z} = |z|^2, \qquad |z w| = |z| \, |w|,
> $$
>
> $$
> \operatorname{Re} z = \frac{z + \overline{z}}{2}, \qquad \operatorname{Im} z = \frac{z - \overline{z}}{2i}.
> $$
>
> If $z \neq 0$, then $\dfrac{1}{z} = \dfrac{\overline{z}}{|z|^2}$.

> **Theorem (triangle inequality).** For all $z, w \in \C$:
>
> $$
> \big\lvert \lvert z \rvert - \lvert w \rvert \big\rvert \leq \lvert z + w \rvert \leq \lvert z \rvert + \lvert w \rvert.
> $$
>
> Moreover $|z + w| = |z| + |w|$ if and only if $w = 0$ or there is $\lambda \in \R_+$ with $z = \lambda w$.

## Complex exponential

> **Definition.** For $\theta \in \R$, let $e^{i\theta} = \cos \theta + i \sin \theta$. For $z = a + ib$ with $(a, b) \in \R^2$, let $e^z = e^a e^{ib}$.

> **Proposition.** For all $\theta, \theta' \in \R$ and all $z, w \in \C$:
>
> 1. $e^{i\theta} \in \mathbb{U}$, and every element of $\mathbb{U}$ can be written $e^{i\theta}$ with $\theta \in \R$;
> 2. $e^{i\theta} = e^{i\theta'}$ if and only if $\theta - \theta' \in 2\pi\Z$;
> 3. $e^{z + w} = e^z e^w$, $e^z \neq 0$ and $|e^z| = e^{\operatorname{Re} z}$;
> 4. $e^z = e^w$ if and only if $z - w \in 2i\pi\Z$.

> **Euler and de Moivre formulas.** For every $\theta \in \R$ and every $n \in \Z$:
>
> $$
> \cos \theta = \frac{e^{i\theta} + e^{-i\theta}}{2}, \qquad \sin \theta = \frac{e^{i\theta} - e^{-i\theta}}{2i}, \qquad (\cos \theta + i \sin \theta)^n = \cos(n\theta) + i \sin(n\theta).
> $$

**Polar form.** Every $z \in \C^*$ can be written $z = r e^{i\theta}$ with $r = |z| > 0$ and $\theta \in \R$; the real number $\theta$ is unique modulo $2\pi$ and is called **an argument** of $z$. The number $0$ has no argument. If $z, w \in \C^*$ have arguments $\theta$ and $\theta'$, then $\theta + \theta'$ is an argument of $zw$ and $\theta - \theta'$ an argument of $\dfrac{z}{w}$.

**Equation $e^z = w$.** For $w \in \C^*$ with argument $\alpha$, the solutions of $e^z = w$ are the $z = \ln|w| + i(\alpha + 2k\pi)$, $k \in \Z$. The equation $e^z = 0$ has no solution.

## Half-angle technique

For all $a, b \in \R$:

$$
e^{ia} + e^{ib} = 2 \cos\left( \frac{a - b}{2} \right) e^{i\frac{a+b}{2}}, \qquad e^{ia} - e^{ib} = 2i \sin\left( \frac{a - b}{2} \right) e^{i\frac{a+b}{2}}.
$$

Application: for $\theta \in \R \setminus 2\pi\Z$ and $n \in \N$,

$$
\sum_{k=0}^{n} e^{ik\theta} = \frac{e^{i(n+1)\theta} - 1}{e^{i\theta} - 1} = e^{i\frac{n\theta}{2}} \, \frac{\sin\left( \frac{(n+1)\theta}{2} \right)}{\sin\left( \frac{\theta}{2} \right)}.
$$

Taking real and imaginary parts gives $\sum_{k=0}^{n} \cos(k\theta)$ and $\sum_{k=0}^{n} \sin(k\theta)$.

The same factorization gives, for all $p, q \in \R$:

$$
\cos p + \cos q = 2 \cos\left( \frac{p + q}{2} \right) \cos\left( \frac{p - q}{2} \right), \qquad \cos p - \cos q = -2 \sin\left( \frac{p + q}{2} \right) \sin\left( \frac{p - q}{2} \right),
$$

$$
\sin p + \sin q = 2 \sin\left( \frac{p + q}{2} \right) \cos\left( \frac{p - q}{2} \right), \qquad \sin p - \sin q = 2 \cos\left( \frac{p + q}{2} \right) \sin\left( \frac{p - q}{2} \right).
$$

## Linearization and de Moivre's formula

To **linearize** $\cos^n \theta$ or $\sin^n \theta$ is to write it as a combination of $\cos(k\theta)$ and $\sin(k\theta)$: expand $\left( \frac{e^{i\theta} + e^{-i\theta}}{2} \right)^n$ with the binomial formula, then group conjugate terms. Example:

$$
\cos^3 \theta = \frac{\cos(3\theta) + 3 \cos \theta}{4}.
$$

Conversely, de Moivre's formula and the binomial formula express $\cos(n\theta)$ and $\sin(n\theta)$ in terms of $\cos \theta$ and $\sin \theta$: $\cos(3\theta) = 4 \cos^3 \theta - 3 \cos \theta$ and $\sin(3\theta) = 3 \sin \theta - 4 \sin^3 \theta$.

> **Proposition.** Let $(a, b) \in \R^2 \setminus \{ (0, 0) \}$ and $A = \sqrt{a^2 + b^2}$. There is $\varphi \in \R$ with $a + ib = A e^{i\varphi}$, and then, for every $t \in \R$,
>
> $$
> a \cos t + b \sin t = A \cos(t - \varphi).
> $$

## $n$-th roots

In this section, $n \in \N^*$.

> **Proposition ($n$-th roots of unity).** The set $\mathbb{U}_n = \{ z \in \C : z^n = 1 \}$ has exactly $n$ elements:
>
> $$
> \mathbb{U}_n = \left\{ e^{\frac{2ik\pi}{n}} : k \in \{0, \dots, n - 1\} \right\}.
> $$
>
> If $n \geq 2$, the sum of the elements of $\mathbb{U}_n$ is zero.

> **Proposition ($n$-th roots of a nonzero complex number).** Let $w = \rho e^{i\alpha}$ with $\rho > 0$ and $\alpha \in \R$. The equation $z^n = w$ has exactly $n$ solutions in $\C$:
>
> $$
> z_k = \rho^{1/n} \, e^{i\frac{\alpha + 2k\pi}{n}}, \qquad k \in \{0, \dots, n - 1\}.
> $$

**Square roots in algebraic form.** To find the $z = x + iy$ ($x, y \in \R$) with $z^2 = a + ib$ ($a, b \in \R$), solve the system $x^2 - y^2 = a$, $2xy = b$, $x^2 + y^2 = \sqrt{a^2 + b^2}$; the last equation comes from $|z|^2 = |z^2|$.

> **Theorem (quadratic equation).** Let $a, b, c \in \C$ with $a \neq 0$, $\Delta = b^2 - 4ac$, and $\delta \in \C$ with $\delta^2 = \Delta$. The solutions of $a z^2 + b z + c = 0$ are
>
> $$
> z_1 = \frac{-b + \delta}{2a} \qquad \text{and} \qquad z_2 = \frac{-b - \delta}{2a},
> $$
>
> which coincide if and only if $\Delta = 0$. They satisfy $z_1 + z_2 = -\dfrac{b}{a}$ and $z_1 z_2 = \dfrac{c}{a}$.

If $a, b, c$ are real and $\Delta < 0$, one can take $\delta = i\sqrt{-\Delta}$: the two solutions are complex conjugates.

More generally, if $P$ is a polynomial function with complex coefficients and $P(a) = 0$, there is a polynomial function $Q$ with $P(z) = (z - a) Q(z)$ for every $z \in \C$.

## Geometry

The plane, with a direct orthonormal frame, is identified with $\C$: the point $M$ with affix $z$. The distance from $M$ to the point with affix $z_0$ is $|z - z_0|$; the circle with center $z_0$ and radius $r$ is $\{ z : |z - z_0| = r \}$, and the corresponding closed disk $\{ z : |z - z_0| \leq r \}$. Conjugation $z \mapsto \overline{z}$ is the reflection across the real axis. Let $A$, $B$, $C$ be three points with affixes $a$, $b$, $c$, with $A \neq B$ and $A \neq C$.

- An argument of $\dfrac{c - a}{b - a}$ is a measure of the oriented angle $(\overrightarrow{AB}, \overrightarrow{AC})$.
- $A$, $B$, $C$ are collinear if and only if $\dfrac{c - a}{b - a} \in \R$.
- $(AB) \perp (AC)$ if and only if $\dfrac{c - a}{b - a} \in i\R$.

> **Proposition (direct similarities).** Let $\alpha \in \C^*$, $\beta \in \C$ and $f : z \mapsto \alpha z + \beta$.
>
> 1. If $\alpha = 1$, $f$ is the translation by the vector with affix $\beta$.
> 2. If $\alpha \neq 1$, $f$ has a unique fixed point $\omega = \dfrac{\beta}{1 - \alpha}$, and $f(z) - \omega = \alpha (z - \omega)$ for every $z \in \C$: $f$ is the direct similarity with center $\omega$, ratio $|\alpha|$ and angle an argument of $\alpha$.

## Common mistakes

- Writing $\sqrt{z}$ for a complex number $z$ that is not a nonnegative real: this notation is not defined. A nonzero complex number has **two** square roots, opposite to each other.
- Confusing $|z|^2 = z \overline{z}$ and $z^2$: they are equal only if $z$ is real.
- Speaking of "the argument" of $z$: it is defined only up to $2\pi$, and not at all for $z = 0$.
- Concluding $z = w$ from $e^z = e^w$: we only know that $z - w \in 2i\pi\Z$.
