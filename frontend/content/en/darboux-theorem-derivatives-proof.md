---
title: Darboux's theorem for derivatives: two proofs
kind: article
french: theoreme-de-darboux
levels: First year of university (L1, MPSI)
description: The intermediate value theorem for derivatives, even discontinuous ones: two proofs of Darboux's theorem, counterexamples and worked exercises.
updated: 2026-12-23
---

## Statement

> **Darboux's theorem.** Let $I$ be an interval of $\R$ and let $f : I \to \R$ be **differentiable** on $I$. Let $a < b$ in $I$. For every real number $y$ strictly between $f'(a)$ and $f'(b)$, there exists $c \in (a, b)$ such that $f'(c) = y$.

Equivalent form: the image under $f'$ of every interval contained in $I$ is an interval.

If $f$ is of class $\mathcal{C}^1$, this is the [intermediate value theorem](/en/intermediate-value-theorem-proof) applied to $f'$. The point is that $f'$ is **not** assumed to be continuous. (Other results also bear Darboux's name, in symplectic geometry and in integration theory; this page is about derivatives.)

## Idea

**First proof.** Subtracting $x \mapsto yx$ from $f$ reduces the problem to $y = 0$. We then want a point where the derivative vanishes, and we look for it where the function attains its minimum, if the derivative is negative at $a$ and positive at $b$ (or its maximum, in the opposite case). The signs of the derivative at the two ends prevent this point from being $a$ or $b$.

**Second proof.** The number $f'(a)$ is a limit of slopes of chords, and the slope of a chord varies continuously with its endpoints. Apply the intermediate value theorem to the slopes; the mean value theorem then turns a slope into a value of $f'$.

## Proof

### First proof: a minimum

Replacing $f$ by $-f$ and $y$ by $-y$ if necessary, we may assume $f'(a) < y < f'(b)$. For $x \in [a, b]$, let

$$
g(x) = f(x) - yx.
$$

The function $g$ is differentiable on $[a, b]$, with $g'(a) = f'(a) - y < 0$ and $g'(b) = f'(b) - y > 0$. It is therefore continuous on $[a, b]$, and it attains its minimum at some point $c$ ([extreme value theorem](/en/extreme-value-theorem-and-heine-theorem-proof)).

**The minimum is not attained at $a$.** As $x \to a$ with $x > a$, the quotient $\dfrac{g(x) - g(a)}{x - a}$ tends to $g'(a) < 0$. So it is negative for $x > a$ close enough to $a$; since $x - a > 0$, we get $g(x) < g(a)$. Hence $c \neq a$.

**The minimum is not attained at $b$.** As $x \to b$ with $x < b$, the quotient $\dfrac{g(x) - g(b)}{x - b}$ tends to $g'(b) > 0$. So it is positive for $x < b$ close enough to $b$; since $x - b < 0$, we get $g(x) < g(b)$. Hence $c \neq b$.

So $c \in (a, b)$: the function $g$ is differentiable at $c$ and has a minimum at this interior point, so $g'(c) = 0$, that is, $f'(c) = y$.

### Second proof: slopes of chords

Assume again $f'(a) < y < f'(b)$. Let $p = \dfrac{f(b) - f(a)}{b - a}$ be the slope of the chord between $a$ and $b$ and, for $x \in [a, b]$, let

$$
\varphi(x) = \begin{cases} \dfrac{f(x) - f(a)}{x - a} & \text{if } x \neq a, \\ f'(a) & \text{if } x = a, \end{cases}
\qquad
\psi(x) = \begin{cases} \dfrac{f(b) - f(x)}{b - x} & \text{if } x \neq b, \\ f'(b) & \text{if } x = b. \end{cases}
$$

Both functions are continuous on $[a, b]$: at $a$ for $\varphi$ and at $b$ for $\psi$, this is the definition of the derivative. Moreover $\varphi(b) = \psi(a) = p$.

- **If $y = p$**, the mean value theorem directly gives $c \in (a, b)$ with $f'(c) = p = y$.
- **If $y < p$**, then $\varphi(a) = f'(a) < y < p = \varphi(b)$. The intermediate value theorem gives $x_0 \in (a, b)$ with $\varphi(x_0) = y$. The mean value theorem on $[a, x_0]$ gives $c \in (a, x_0)$ with $f'(c) = \varphi(x_0) = y$.
- **If $y > p$**, then $\psi(a) = p < y < f'(b) = \psi(b)$. Likewise, there is $x_0 \in (a, b)$ with $\psi(x_0) = y$, and then $c \in (x_0, b)$ with $f'(c) = \psi(x_0) = y$.

### The interval form

Let $J \subset I$ be an interval, and let $u < v$ be two values of $f'$, taken at two points of $J$. By the theorem, every $y \in (u, v)$ is a value of $f'$ between these two points, hence on $J$. So $f'(J)$ contains every real number lying between two of its elements: it is an interval.

Conversely, suppose that the image under $f'$ of every interval contained in $I$ is an interval. For $a < b$ in $I$ and $y$ strictly between $f'(a)$ and $f'(b)$, the number $y$ belongs to $f'([a, b])$: there is $c \in [a, b]$ with $f'(c) = y$, and $c$ is neither $a$ nor $b$, since $y$ differs from $f'(a)$ and $f'(b)$.

## Consequences

> **Corollary 1.** If $f$ is differentiable on an interval $I$ and $f'$ never vanishes on $I$, then $f'$ has constant sign, and $f$ is strictly monotonic on $I$.

Indeed, if $f'$ took a negative value and a positive value, it would also take the value $0$. So $f' > 0$ on $I$, or $f' < 0$ on $I$.

> **Corollary 2 (no jumps).** Let $f$ be differentiable on an interval $I$, and let $x_0 \in I$ not be the right endpoint of $I$. If $f'(x)$ has a limit $\ell$, finite or infinite, as $x \to x_0$ with $x > x_0$, then $\ell = f'(x_0)$. In particular, $\ell$ is finite. The symmetric statement holds on the left.

*Proof.* Suppose $\ell > f'(x_0)$ (the case $\ell < f'(x_0)$ follows by changing $f$ into $-f$). Let $y$ be a real number with $f'(x_0) < y < \ell$. By definition of the limit, there is $b > x_0$ in $I$ such that $f'(x) > y$ for every $x \in (x_0, b]$. Then $f'(x_0) < y < f'(b)$, and Darboux's theorem gives $c \in (x_0, b)$ with $f'(c) = y$, contradicting $f'(c) > y$.

So a derivative may be discontinuous, but never with a jump: at a point of discontinuity it fails to have a limit on at least one side.

## Examples and counterexamples

- **A discontinuous derivative.** Let $f(x) = x^2 \sin \dfrac{1}{x}$ for $x \neq 0$, and $f(0) = 0$. Since $\left\lvert \dfrac{f(x)}{x} \right\rvert \leq \lvert x \rvert$, $f$ is differentiable at $0$ and $f'(0) = 0$. For $x \neq 0$,
  $$f'(x) = 2x \sin \frac{1}{x} - \cos \frac{1}{x}.$$
  For every integer $n \geq 1$, $f'\left( \dfrac{1}{2n\pi} \right) = -1$ and $f'\left( \dfrac{1}{(2n + 1)\pi} \right) = 1$, so $f'$ has no limit at $0$. On each interval $(0, \delta)$ with $\delta > 0$, $f'$ is continuous and takes the values $-1$ and $1$, so it takes every value of $[-1, 1]$ by the intermediate value theorem. Darboux's theorem says more: the image of an interval containing $0$, where $f'$ is discontinuous, is still an interval.
- **Functions with no antiderivative.** The floor function is not the derivative of any differentiable function on $\R$: it takes the values $0$ and $1$, but not $\frac{1}{2}$. The same goes for the sign function, and for the function equal to $1$ on $\Q$ and $0$ elsewhere. This is a common use of the theorem.
- **The domain must be an interval.** On $\R \setminus \{0\}$, the function $x \mapsto \lvert x \rvert$ is differentiable, and its derivative only takes the values $-1$ and $1$.
- **The theorem fails for complex-valued functions.** For $f(t) = e^{it}$, we have $f'(0) = i$ and $f'(\pi) = -i$. The number $0$ is the midpoint of the segment joining these two values, but $\lvert f'(t) \rvert = 1$ for every $t$: $f'$ never vanishes.

## Worked exercises

### Differentiable functions whose derivative is 1 or −1 at each point

*Find all differentiable functions $f : \R \to \R$ such that $f'(x)^2 = 1$ for every $x \in \R$.*

For each $x$, $f'(x) = 1$ or $f'(x) = -1$, but the sign might depend on $x$. Since $f'$ never takes the value $0$, Corollary 1 rules this out: $f' = 1$ on $\R$, or $f' = -1$ on $\R$. So $f(x) = x + C$ or $f(x) = -x + C$, with $C \in \R$. These functions are solutions.

### The converse is false

*For $\lambda \in \R$, let $g_\lambda(x) = \cos \dfrac{1}{x}$ if $x \neq 0$, and $g_\lambda(0) = \lambda$. For which $\lambda$ does $g_\lambda$ map every interval to an interval? For which $\lambda$ is $g_\lambda$ a derivative?*

**Intermediate values.** On an interval that does not contain $0$, $g_\lambda$ is continuous, so the image is an interval. An interval $J$ containing $0$ and another point contains some $(0, \delta)$ or $(-\delta, 0)$, on which $\cos \frac{1}{x}$ takes every value of $[-1, 1]$. So $g_\lambda(J) = [-1, 1] \cup \{\lambda\}$, which is an interval if and only if $\lambda \in [-1, 1]$. Finally, if $J = \{0\}$, the image is a single point. The answer to the first question is therefore $\lambda \in [-1, 1]$.

**The case $\lambda = 0$.** Let $k(x) = 2x \sin \dfrac{1}{x}$ for $x \neq 0$, and $k(0) = 0$. This function is continuous on $\R$, so it has an antiderivative $K$. With the function $f$ of the example above, $K - f$ is differentiable, and its derivative $k - f'$ equals $\cos \dfrac{1}{x}$ if $x \neq 0$ and $0$ at $0$. So $g_0$ is the derivative of $G = K - f$.

**The general case.** If $g_\lambda$ is the derivative of a function $H$, then $H - G$ is differentiable on $\R$, and its derivative $g_\lambda - g_0$ equals $\lambda$ at $0$ and $0$ elsewhere. The image of this derivative is $\{0, \lambda\}$, and it is an interval by Darboux's theorem: so $\lambda = 0$. The answer to the second question is therefore: $g_\lambda$ is a derivative if and only if $\lambda = 0$.

Thus, for nonzero $\lambda \in [-1, 1]$, $g_\lambda$ has the intermediate value property without being a derivative. Note also that $g_1$ and $-g_0$ both have this property, but their sum, equal to $1$ at $0$ and $0$ elsewhere, does not: the intermediate value property is not preserved by sums. Sums of derivatives, on the other hand, are derivatives.

## Remarks

- **A common mistake.** Writing "$f'$ changes sign, so it vanishes by the intermediate value theorem" when $f$ is only known to be differentiable. The intermediate value theorem requires $f'$ to be continuous; without that, quote or prove Darboux's theorem.
- **Link with the intermediate value theorem.** A continuous function on an interval has an antiderivative there: it is a derivative. So Darboux's theorem contains the intermediate value theorem as a special case. To turn this into a proof of the latter, start from the first proof: the second one uses it.
- **Link with Rolle's theorem.** The first proof uses the same idea as the proof of [Rolle's theorem](/en/mean-value-theorem-proof): the derivative vanishes at an interior extremum.
- **History.** Gaston Darboux published this result in 1875, in his [Mémoire sur les fonctions discontinues](https://www.numdam.org/item/ASENS_1875_2_4__57_0/) (in French), to show that the intermediate value property does not characterize continuous functions. His proof is the first one above, with a maximum instead of a minimum.

See also: [Differentiation and convexity](/en/differentiation-and-convexity) and [Limits and continuity](/en/limits-and-continuity).
