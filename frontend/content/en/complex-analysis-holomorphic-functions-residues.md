---
title: Complex analysis: holomorphic functions and residues
kind: sheet
french: analyse-complexe
levels: Third year of university (L3)
description: Complex analysis summary: holomorphic functions, Cauchy–Riemann equations, contour integrals, Cauchy's theorem and integral formula, Liouville, Laurent series, the residue theorem and real integrals.
---

## Setting and notation

Throughout this sheet, $U$ is an open subset of $\C$ and $f : U \to \C$. We write $z = x + iy$ and $f = P + iQ$ with $P, Q$ real-valued. $D(a, r)$ is the open disc with center $a$ and radius $r$, and $C(a, r)$ its boundary, traversed once counterclockwise.

## Holomorphic functions

> **Definition.** $f$ is **holomorphic** on $U$ if, at every $z_0 \in U$, the quotient $\dfrac{f(z) - f(z_0)}{z - z_0}$ has a limit $f'(z_0)$ as $z \to z_0$.

> **Proposition (Cauchy–Riemann).** $f$ is holomorphic on $U$ if and only if $P$ and $Q$ are differentiable on $U$ and satisfy $\dfrac{\partial P}{\partial x} = \dfrac{\partial Q}{\partial y}$ and $\dfrac{\partial P}{\partial y} = -\dfrac{\partial Q}{\partial x}$.

Polynomials, the exponential and sums of power series (on their disc of convergence) are holomorphic. The function $z \mapsto \overline{z}$ is holomorphic nowhere.

## Contour integrals

For a piecewise $\mathcal{C}^1$ path $\gamma : [a, b] \to U$, $\displaystyle \int_\gamma f(z) \, \mathrm{d}z = \int_a^b f(\gamma(t)) \gamma'(t) \, \mathrm{d}t$, and $\displaystyle \left| \int_\gamma f \right| \leq L(\gamma) \sup_\gamma |f|$, where $L(\gamma)$ is the length of the path. The fundamental example:

$$
\int_{C(a, r)} (z - a)^n \, \mathrm{d}z = \begin{cases} 2i\pi & \text{if } n = -1, \\ 0 & \text{if } n \in \Z \setminus \{-1\}. \end{cases}
$$

If $f$ has an antiderivative $F$ on $U$, the integral over any closed path is zero; this is why $\dfrac{1}{z}$ has no antiderivative on $\C^*$.

## Cauchy's theorem and integral formula

> **Theorem (Cauchy).** If $U$ is **star-shaped** and $f$ is holomorphic on $U$, then $\int_\gamma f = 0$ for every closed path $\gamma$ in $U$, and $f$ has an antiderivative on $U$.

> **Cauchy's integral formula.** If $f$ is holomorphic on $U$ and $\overline{D}(a, r) \subset U$, then for every $z \in D(a, r)$:
>
> $$
> f(z) = \frac{1}{2i\pi} \int_{C(a, r)} \frac{f(w)}{w - z} \, \mathrm{d}w.
> $$

Consequences:

- **Analyticity.** $f$ is given by a power series on every disc $D(a, r) \subset U$, hence is $\mathcal{C}^\infty$, with $f^{(n)}(a) = \dfrac{n!}{2i\pi} \displaystyle \int_{C(a, r)} \frac{f(w)}{(w - a)^{n+1}} \, \mathrm{d}w$.
- **Cauchy's estimates.** $\left|f^{(n)}(a)\right| \leq \dfrac{n!}{r^n} \sup_{C(a, r)} |f|$.
- **Liouville.** A bounded holomorphic function on $\C$ is constant. Hence the [**fundamental theorem of algebra**](/en/fundamental-theorem-of-algebra-proof): every non-constant polynomial has a root in $\C$.
- **Isolated zeros.** If $U$ is connected and $f$ is not identically zero, its zeros are isolated. Two holomorphic functions that agree on a subset of $U$ with an accumulation point in $U$ are equal (**analytic continuation**).
- **Maximum principle.** If $U$ is connected and $|f|$ attains a local maximum, $f$ is constant.

## Singularities and residues

If $f$ is holomorphic on $D(a, r) \setminus \{a\}$, it can be written $f(z) = \sum_{n \in \Z} c_n (z - a)^n$ (**Laurent series**). The point $a$ is a **removable** singularity if $c_n = 0$ for every $n < 0$, a **pole of order $m$** if $c_{-m} \neq 0$ and $c_n = 0$ for $n < -m$, and an **essential** singularity otherwise. The **residue** is $\operatorname{Res}(f, a) = c_{-1}$.

- Simple pole: $\operatorname{Res}(f, a) = \lim_{z \to a} (z - a) f(z)$; if $f = \dfrac{g}{h}$ with $g(a) \neq 0$, $h(a) = 0$ and $h'(a) \neq 0$, then $\operatorname{Res}(f, a) = \dfrac{g(a)}{h'(a)}$.
- Pole of order $m$: $\operatorname{Res}(f, a) = \dfrac{1}{(m - 1)!} \lim_{z \to a} \dfrac{\mathrm{d}^{m-1}}{\mathrm{d}z^{m-1}} \big((z - a)^m f(z)\big)$.

> **Residue theorem.** Let $f$ be holomorphic on a star-shaped open set $U$ minus finitely many points $a_1, \dots, a_p$, and $\gamma$ a closed path in $U$ avoiding every $a_k$. Then
>
> $$
> \int_\gamma f(z) \, \mathrm{d}z = 2i\pi \sum_{k=1}^{p} \operatorname{Ind}_\gamma(a_k) \operatorname{Res}(f, a_k),
> $$
>
> where the winding number $\operatorname{Ind}_\gamma(a)$ counts the turns of $\gamma$ around $a$; it equals $1$ for a point inside a circle traversed once counterclockwise.

## Computing real integrals

- **Rational functions of $\cos \theta$, $\sin \theta$.** With $z = e^{i\theta}$, $\cos \theta = \dfrac{z + z^{-1}}{2}$, $\sin \theta = \dfrac{z - z^{-1}}{2i}$ and $\mathrm{d}\theta = \dfrac{\mathrm{d}z}{iz}$, the integral over $[0, 2\pi]$ becomes an integral over $C(0, 1)$. Thus $\displaystyle \int_0^{2\pi} \frac{\mathrm{d}\theta}{a + \cos \theta} = \frac{2\pi}{\sqrt{a^2 - 1}}$ for $a > 1$.
- **Rational functions on $\R$.** If $\deg Q \geq \deg P + 2$ and $Q$ has no real root, integrate over the upper half-circle of radius $R \to +\infty$: $\displaystyle \int_{-\infty}^{+\infty} \frac{P}{Q} = 2i\pi \sum_{\operatorname{Im} a > 0} \operatorname{Res}\left(\frac{P}{Q}, a\right)$. Example: $\displaystyle \int_{-\infty}^{+\infty} \frac{\mathrm{d}x}{1 + x^2} = 2i\pi \cdot \frac{1}{2i} = \pi$.

## Common mistakes

- Holomorphic does not mean "differentiable from $\R^2$ to $\R^2$": the Cauchy–Riemann equations are needed as well.
- Cauchy's theorem requires an open set without holes (star-shaped, or simply connected): on $\C^*$, $\int_{C(0, 1)} \dfrac{\mathrm{d}z}{z} = 2i\pi \neq 0$.
- In the half-circle method, you must show that the integral over the arc tends to $0$, by bounding $|f|$ on the arc times the length $\pi R$.
- Isolated zeros require a **connected** open set: on the union of two disjoint discs, a function can vanish on one and not on the other.
