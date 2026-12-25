---
title: Standard limits and asymptotic equivalents
kind: sheet
french: limites-equivalents-usuels
levels: First year of university (L1, MPSI, PCSI)
description: Formula sheet of standard limits and equivalents: growth rates, equivalents at 0, Stirling, rules for computing with equivalents and classic mistakes.
updated: 2026-12-25
---

## Setting and notation

Let $f$ and $g$ be defined near $a \in \overline{\R}$. We say that $f$ is **equivalent** to $g$ at $a$, written $f \underset{a}{\sim} g$, if there is a function $\varepsilon$ with limit zero at $a$ such that $f = g(1 + \varepsilon)$ near $a$. When $g$ does not vanish near $a$ (except perhaps at $a$), this means $\dfrac{f(x)}{g(x)} \xrightarrow[x \to a]{} 1$. The same definitions hold for sequences, at $+\infty$.

The course: [Limits and continuity](/en/limits-and-continuity) and [Asymptotic analysis](/en/asymptotic-analysis-taylor-expansions), which gives the standard Taylor expansions.

## Growth rates

For all $\alpha, \beta, \gamma > 0$:

$$
\frac{(\ln x)^\beta}{x^\alpha} \xrightarrow[x \to +\infty]{} 0, \qquad \frac{x^\alpha}{e^{\gamma x}} \xrightarrow[x \to +\infty]{} 0, \qquad x^\alpha \lvert \ln x \rvert^\beta \xrightarrow[x \to 0^+]{} 0.
$$

For sequences, with $\alpha > 0$ and $q > 1$:

$$
\frac{(\ln n)^\beta}{n^\alpha} \longrightarrow 0, \qquad \frac{n^\alpha}{q^n} \longrightarrow 0, \qquad \frac{q^n}{n!} \longrightarrow 0, \qquad \frac{n!}{n^n} \longrightarrow 0.
$$

## Standard limits at 0

$$
\frac{\sin x}{x} \xrightarrow[x \to 0]{} 1, \qquad \frac{\tan x}{x} \xrightarrow[x \to 0]{} 1, \qquad \frac{1 - \cos x}{x^2} \xrightarrow[x \to 0]{} \frac{1}{2},
$$

$$
\frac{\ln(1 + x)}{x} \xrightarrow[x \to 0]{} 1, \qquad \frac{e^x - 1}{x} \xrightarrow[x \to 0]{} 1, \qquad \frac{(1 + x)^\alpha - 1}{x} \xrightarrow[x \to 0]{} \alpha \quad (\alpha \in \R).
$$

These are difference quotients: each limit is the derivative at $0$ of the function in the numerator.

## Standard limits at infinity

$$
\left( 1 + \frac{a}{x} \right)^x \xrightarrow[x \to +\infty]{} e^a \quad (a \in \R), \qquad \left( 1 + \frac{1}{n} \right)^n \longrightarrow e, \qquad x^{1/x} \xrightarrow[x \to +\infty]{} 1, \qquad x \sin\frac{1}{x} \xrightarrow[x \to +\infty]{} 1.
$$

For the first one, write $\left( 1 + \frac{a}{x} \right)^x = \exp\left( x \ln\left( 1 + \frac{a}{x} \right) \right)$ and use $\ln(1 + u) \sim u$ at $0$.

## Standard equivalents at 0

$$
\sin x \sim x, \qquad \tan x \sim x, \qquad 1 - \cos x \sim \frac{x^2}{2}, \qquad \arcsin x \sim x, \qquad \arctan x \sim x,
$$

$$
\ln(1 + x) \sim x, \qquad e^x - 1 \sim x, \qquad (1 + x)^\alpha - 1 \sim \alpha x \quad (\alpha \neq 0),
$$

$$
\sinh x \sim x, \qquad \cosh x - 1 \sim \frac{x^2}{2}, \qquad \tanh x \sim x.
$$

They can all be read off the standard Taylor expansions, at the first nonzero term.

## Equivalents of classic sequences and functions

- **Polynomial.** If $a_p \neq 0$, $a_p x^p + \dots + a_1 x + a_0 \underset{+\infty}{\sim} a_p x^p$, and at $0$ it is equivalent to its nonzero term of lowest degree.
- **[Stirling](/en/stirling-formula-proof).** $n! \sim \sqrt{2\pi n} \left( \dfrac{n}{e} \right)^n$.
- **Harmonic series.** $\sum_{k=1}^{n} \dfrac{1}{k} \sim \ln n$; more precisely, $\sum_{k=1}^{n} \dfrac{1}{k} = \ln n + \gamma + o(1)$, where $\gamma \approx 0.577$ is the Euler–Mascheroni constant.
- **Logarithm.** $\ln(n + 1) \sim \ln n$, and $\ln(1 + x) \underset{+\infty}{\sim} \ln x$.

## Computation rules

- Equivalents can be **multiplied**, **divided** and raised to a **fixed power**: if $f \sim g$ and $u \sim v$ at $a$, then $fu \sim gv$, $\dfrac{f}{u} \sim \dfrac{g}{v}$ and $f^\alpha \sim g^\alpha$ (for $f, g > 0$).
- If $f \sim g$ at $a$ and $g(x) \to \ell$, then $f(x) \to \ell$: an equivalent gives the limit and the sign near $a$.
- **Logarithm.** If $f \sim g$ at $a$, with $g > 0$ and $g(x) \to \ell \in [0, +\infty] \setminus \{1\}$, then $\ln f \sim \ln g$.
- You can **compose on the right** with a function tending to $a$: if $f \underset{0}{\sim} g$ and $u(x) \to 0$, then $f \circ u \sim g \circ u$. Thus $\sin\frac{1}{n} \sim \frac{1}{n}$.

## Common mistakes

- Equivalents cannot be **added**: $x + x^2 \underset{0}{\sim} x$ and $-x \underset{0}{\sim} -x + x^3$, but $x^2 \not\sim x^3$. Use Taylor expansions instead.
- You cannot **compose on the left**: $x + 1 \underset{+\infty}{\sim} x$, but $e^{x + 1} = e \cdot e^x$ is not equivalent to $e^x$. For the exponential, $e^f \sim e^g$ if and only if $f - g \to 0$.
- "$f \sim 0$" only makes sense if $f$ is zero near $a$: write $f = o(1)$ or $f \to 0$ instead.
- An equivalent depends on the point: $\sin x \underset{0}{\sim} x$, but $\sin x$ is not equivalent to anything simple at $+\infty$.

See also: [Riemann sums: proof of convergence and limits](/en/riemann-sums-convergence-proof).
