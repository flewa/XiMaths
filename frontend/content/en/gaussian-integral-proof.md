---
title: Gaussian integral: proof that ∫ e^(−x²) dx = √π
kind: proof
french: integrale-de-gauss
levels: Second year of university (L2, MP)
description: A proof of the Gaussian integral without double integrals, using an integral depending on a parameter and differentiation under the integral sign, with the polar coordinates proof, the normal distribution and Γ(1/2) = √π.
---

## Statement

> **Theorem.** The Gaussian integral converges and
>
> $$
> \int_0^{+\infty} e^{-t^2} \, dt = \frac{\sqrt{\pi}}{2}, \qquad \text{so} \qquad \int_{-\infty}^{+\infty} e^{-t^2} \, dt = \sqrt{\pi}.
> $$

The function $t \mapsto e^{-t^2}$ has no antiderivative expressible with elementary functions: the integral is computed without an antiderivative. Here is the proof with an integral depending on a parameter over a closed bounded interval.

## Idea

Introduce two functions of $x$: the square of the partial integral $\int_0^x e^{-t^2} \, dt$, and a well-chosen integral with parameter over $[0, 1]$. Their derivatives are opposite, so their sum is constant. The second one tends to $0$ at $+\infty$, which gives the limit of the first.

## Proof

For $x \in \R$, let

$$
G(x) = \left( \int_0^x e^{-t^2} \, dt \right)^2, \qquad F(x) = \int_0^1 \frac{e^{-x^2 (1 + t^2)}}{1 + t^2} \, dt.
$$

**Derivative of $G$.** The function $t \mapsto e^{-t^2}$ is continuous, so $x \mapsto \int_0^x e^{-t^2} \, dt$ is of class $\mathcal{C}^1$, with derivative $x \mapsto e^{-x^2}$. Hence $G'(x) = 2 e^{-x^2} \int_0^x e^{-t^2} \, dt$.

**Derivative of $F$.** The function $h : (x, t) \mapsto \frac{e^{-x^2 (1 + t^2)}}{1 + t^2}$ is continuous on $\R \times [0, 1]$, and so is its partial derivative $\frac{\partial h}{\partial x}(x, t) = -2x \, e^{-x^2 (1 + t^2)}$. For $|x| \leq a$, we have $\left| \frac{\partial h}{\partial x}(x, t) \right| \leq 2a$, which is integrable on the closed interval $[0, 1]$. The theorem on differentiation under the integral sign shows that $F$ is of class $\mathcal{C}^1$ on $\R$, with

$$
F'(x) = -2x \, e^{-x^2} \int_0^1 e^{-x^2 t^2} \, dt.
$$

For $x > 0$, the substitution $u = xt$ gives $x \int_0^1 e^{-x^2 t^2} \, dt = \int_0^x e^{-u^2} \, du$, so $F'(x) = -2 e^{-x^2} \int_0^x e^{-u^2} \, du = -G'(x)$. For $x = 0$, $F'(0) = 0 = G'(0)$.

**The sum is constant.** So $(F + G)' = 0$ on the interval $[0, +\infty)$, and $F + G$ is constant there, equal to

$$
F(0) + G(0) = \int_0^1 \frac{dt}{1 + t^2} + 0 = \arctan 1 = \frac{\pi}{4}.
$$

**Taking the limit.** For $x \geq 0$ and $t \in [0, 1]$, $0 \leq h(x, t) \leq \frac{e^{-x^2}}{1 + t^2}$, so $0 \leq F(x) \leq \frac{\pi}{4} e^{-x^2}$, and $F(x) \to 0$ as $x \to +\infty$. Consequently $G(x) \to \frac{\pi}{4}$.

The function $x \mapsto \int_0^x e^{-t^2} \, dt$ is nonnegative and increasing on $[0, +\infty)$, and its square $G$ tends to $\frac{\pi}{4}$: so it tends to $\sqrt{\frac{\pi}{4}} = \frac{\sqrt{\pi}}{2}$. The integral converges and equals $\frac{\sqrt{\pi}}{2}$. Since $t \mapsto e^{-t^2}$ is even, the integral over $\R$ equals $\sqrt{\pi}$.

## Remarks

- **With a double integral.** The best-known proof uses polar coordinates: $\left( \int_\R e^{-x^2} \, dx \right)^2 = \iint_{\R^2} e^{-(x^2 + y^2)} \, dx \, dy = \int_0^{2\pi} \int_0^{+\infty} e^{-r^2} r \, dr \, d\theta = \pi$. It requires Fubini's theorem and the change of variables in dimension $2$, which are not in the French MP syllabus.
- **Normal distribution.** The substitution $t = \frac{x - m}{\sigma \sqrt{2}}$ gives $\int_{-\infty}^{+\infty} \frac{1}{\sigma \sqrt{2\pi}} e^{-\frac{(x - m)^2}{2\sigma^2}} \, dx = 1$: this is what makes this function a probability density.
- **Gamma function.** The substitution $x = t^2$ gives $\Gamma\left( \frac{1}{2} \right) = \int_0^{+\infty} x^{-1/2} e^{-x} \, dx = 2 \int_0^{+\infty} e^{-t^2} \, dt = \sqrt{\pi}$.
- **Link with Stirling.** Wallis integrals, used in [Stirling's formula](/en/stirling-formula-proof), give another proof, through the bracketing $1 - t^2 \leq e^{-t^2} \leq \frac{1}{1 + t^2}$.
