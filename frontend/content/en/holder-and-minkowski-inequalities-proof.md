---
title: Hölder's and Minkowski's inequalities: proof
kind: article
french: inegalites-de-holder-et-de-minkowski
levels: Second and third year of university (L2, L3, MP)
description: Full proofs of Young's, Hölder's and Minkowski's inequalities with the equality cases for sums, the integral versions and four solved exercises.
updated: 2027-01-01
---

## Statement

Two real numbers $p, q > 1$ are **conjugate** if $\dfrac{1}{p} + \dfrac{1}{q} = 1$. For $x = (x_1, \dots, x_n) \in \R^n$ and $p \geq 1$, set

$$
\|x\|_p = \left( \sum_{k=1}^{n} |x_k|^p \right)^{1/p}.
$$

> **Theorem (Hölder's inequality).** Let $p, q > 1$ be conjugate. For all $x, y \in \R^n$:
>
> $$
> \sum_{k=1}^{n} |x_k y_k| \leq \|x\|_p \, \|y\|_q,
> $$
>
> with equality if and only if the families $(|x_k|^p)$ and $(|y_k|^q)$ are proportional, that is, one of them is a nonnegative multiple of the other.

> **Theorem (Minkowski's inequality).** Let $p \geq 1$. For all $x, y \in \R^n$:
>
> $$
> \|x + y\|_p \leq \|x\|_p + \|y\|_p.
> $$
>
> If $p > 1$, equality holds if and only if one of the vectors $x$, $y$ is a nonnegative multiple of the other.

The same inequalities hold for integrals. If $f$ and $g$ are continuous on $[a, b]$, with $a < b$, the first one holds for conjugate $p, q > 1$ and the second for every $p \geq 1$:

$$
\int_a^b |f g| \leq \left( \int_a^b |f|^p \right)^{1/p} \left( \int_a^b |g|^q \right)^{1/q}, \qquad \left( \int_a^b |f + g|^p \right)^{1/p} \leq \left( \int_a^b |f|^p \right)^{1/p} + \left( \int_a^b |g|^p \right)^{1/p}.
$$

For $p = q = 2$, Hölder's inequality is the [Cauchy–Schwarz inequality](/en/cauchy-schwarz-inequality-proof).

## Idea

Bound each product $|x_k y_k|$ by a sum, using Young's inequality $ab \leq \dfrac{a^p}{p} + \dfrac{b^q}{q}$. Applied directly, it gives a sum instead of a product of norms. So first divide $x$ and $y$ by their norms: the right-hand side becomes $\dfrac{1}{p} + \dfrac{1}{q} = 1$.

Minkowski's inequality follows by writing $|x_k + y_k|^p = |x_k + y_k| \, |x_k + y_k|^{p-1}$ and applying Hölder's inequality twice.

## Proof

We use the following relations between conjugate exponents, which all come from $q = \dfrac{p}{p - 1}$:

$$
(p - 1) q = p, \qquad (q - 1) p = q, \qquad (p - 1)(q - 1) = 1.
$$

### Step 1: Young's inequality

> **Lemma.** Let $p, q > 1$ be conjugate. For all real numbers $a, b \geq 0$, $ab \leq \dfrac{a^p}{p} + \dfrac{b^q}{q}$, with equality if and only if $a^p = b^q$.

*Proof.* If $b = 0$, the inequality reads $0 \leq \dfrac{a^p}{p}$, with equality if and only if $a = 0$.

If $b > 0$, fix $b$ and study the function $\varphi : a \mapsto \dfrac{a^p}{p} + \dfrac{b^q}{q} - ab$ on $[0, +\infty)$. Its derivative is $\varphi'(a) = a^{p-1} - b$. It is negative before $a_0 = b^{1/(p-1)} = b^{q-1}$ and positive after. So $\varphi$ attains its minimum at $a_0$, and only there. Since $a_0^p = b^{(q-1)p} = b^q$ and $a_0 b = b^q$,

$$
\varphi(a_0) = \frac{b^q}{p} + \frac{b^q}{q} - b^q = 0.
$$

Thus $\varphi \geq 0$, and $\varphi(a) = 0$ if and only if $a = a_0$, that is, $a^p = b^q$.

### Step 2: Hölder's inequality

If $x = 0$ or $y = 0$, both sides are zero and the two families are proportional. So assume $x \neq 0$ and $y \neq 0$; then $\|x\|_p > 0$ and $\|y\|_q > 0$. Young's inequality with $a = \dfrac{|x_k|}{\|x\|_p}$ and $b = \dfrac{|y_k|}{\|y\|_q}$ gives, for every $k$,

$$
\frac{|x_k y_k|}{\|x\|_p \, \|y\|_q} \leq \frac{1}{p} \frac{|x_k|^p}{\|x\|_p^p} + \frac{1}{q} \frac{|y_k|^q}{\|y\|_q^q}.
$$

Sum over $k$. Since $\sum |x_k|^p = \|x\|_p^p$ and $\sum |y_k|^q = \|y\|_q^q$, we get

$$
\frac{1}{\|x\|_p \, \|y\|_q} \sum_{k=1}^{n} |x_k y_k| \leq \frac{1}{p} + \frac{1}{q} = 1.
$$

**Equality case.** Equality holds in the sum if and only if it holds for every $k$, hence, by Step 1, if and only if

$$
\frac{|x_k|^p}{\|x\|_p^p} = \frac{|y_k|^q}{\|y\|_q^q} \quad \text{for every } k.
$$

Then the families $(|x_k|^p)$ and $(|y_k|^q)$ are proportional. Conversely, if $|x_k|^p = \lambda |y_k|^q$ for every $k$, summing gives $\|x\|_p^p = \lambda \|y\|_q^q$, and we recover the equalities above.

### Step 3: Minkowski's inequality

If $p = 1$, add up the inequalities $|x_k + y_k| \leq |x_k| + |y_k|$.

Let $p > 1$, and let $q$ be its conjugate exponent. If $x + y = 0$, the inequality is obvious. Otherwise, set $z = x + y$. For every $k$,

$$
\lvert z_k \rvert^p = |x_k + y_k| \, |z_k|^{p-1} \leq |x_k| \, |z_k|^{p-1} + |y_k| \, |z_k|^{p-1}.
$$

Sum over $k$, then apply Hölder's inequality to each of the two sums. Since $(p - 1) q = p$,

$$
\left( \sum_{k=1}^{n} |z_k|^{(p-1)q} \right)^{1/q} = \left( \sum_{k=1}^{n} |z_k|^p \right)^{1/q} = \|z\|_p^{p/q} = \|z\|_p^{p-1},
$$

and we get

$$
\|z\|_p^p \leq \left( \|x\|_p + \|y\|_p \right) \|z\|_p^{p-1}.
$$

Since $\|z\|_p > 0$, divide by $\|z\|_p^{p-1}$: $\|x + y\|_p \leq \|x\|_p + \|y\|_p$.

**Equality case, for $p > 1$.** If $y = \lambda x$ with $\lambda \geq 0$, both sides equal $(1 + \lambda) \|x\|_p$; likewise if $x = \lambda y$.

Conversely, suppose equality holds. If $x = 0$ or $y = 0$, there is nothing to prove. Otherwise $\|z\|_p = \|x\|_p + \|y\|_p > 0$, and every inequality used above is an equality. The equality case of Hölder's inequality, with $|z_k|^{(p-1)q} = |z_k|^p$, gives for every $k$

$$
\frac{|x_k|}{\|x\|_p} = \frac{|z_k|}{\|z\|_p} = \frac{|y_k|}{\|y\|_p}.
$$

If $z_k = 0$, then $x_k = y_k = 0$. If $z_k \neq 0$, the equality $|x_k + y_k| = |x_k| + |y_k|$ shows that $x_k$ and $y_k$ have the same sign. In all cases, $\dfrac{x_k}{\|x\|_p} = \dfrac{y_k}{\|y\|_p}$: each of $x$ and $y$ is a positive multiple of the other.

### Step 4: integrals

Let $f, g$ be continuous on $[a, b]$, $F = \left( \int_a^b |f|^p \right)^{1/p}$ and $G = \left( \int_a^b |g|^q \right)^{1/q}$. If $F = 0$, the function $|f|^p$ is continuous and nonnegative with zero integral, so $f = 0$ and Hölder's inequality holds; likewise if $G = 0$. Otherwise, apply Young's inequality to $\dfrac{|f(t)|}{F}$ and $\dfrac{|g(t)|}{G}$, and integrate over $[a, b]$:

$$
\frac{1}{FG} \int_a^b |f g| \leq \frac{1}{p} + \frac{1}{q} = 1.
$$

Minkowski's inequality follows as in Step 3, with integrals instead of sums: if $\int_a^b |f + g|^p = 0$, it is obvious; otherwise, apply Hölder's inequality with the function $|f + g|^{p-1}$, which is continuous since $p - 1 > 0$.

## Consequence: the p-norm

For every $p \geq 1$, $\|\cdot\|_p$ is a **norm** on $\R^n$. The triangle inequality is Minkowski's inequality; homogeneity and separation are immediate. Likewise, $f \mapsto \left( \int_a^b |f|^p \right)^{1/p}$ is a norm on $\mathcal{C}([a, b], \R)$, where separation comes from continuity.

**This fails for $0 < p < 1$ as soon as $n \geq 2$.** With $x = (1, 0, \dots, 0)$ and $y = (0, 1, 0, \dots, 0)$, the same formula gives $1$ for $x$ and for $y$, but $2^{1/p} > 2$ for $x + y$. For example, $p = \dfrac{1}{2}$ gives $4 > 1 + 1$.

## Solved exercises

### A constrained minimum

*Find the minimum of $x^3 + y^3$ for $x, y \geq 0$ such that $x + 4y = 9$.*

Apply Hölder's inequality with $p = 3$ and $q = \dfrac{3}{2}$ to $(x, y)$ and $(1, 4)$. Since $4^{3/2} = 8$,

$$
9 = x \cdot 1 + y \cdot 4 \leq (x^3 + y^3)^{1/3} \left( 1 + 4^{3/2} \right)^{2/3} = (x^3 + y^3)^{1/3} \cdot 9^{2/3}.
$$

Cubing gives $9^3 \leq 9^2 (x^3 + y^3)$, so $x^3 + y^3 \geq 9$.

Equality holds if and only if $(x^3, y^3)$ is proportional to $(1, 8)$, that is, $y = 2x$. With $x + 4y = 9$, this gives $x = 1$ and $y = 2$, and indeed $1 + 8 = 9$. The minimum is $9$, attained only at $(1, 2)$.

### Comparing p-norms

*Let $1 \leq p < r$. Show that $\|x\|_r \leq \|x\|_p \leq n^{\frac{1}{p} - \frac{1}{r}} \|x\|_r$ for every $x \in \R^n$.*

Assume $x \neq 0$, since otherwise everything is zero.

*Left inequality.* By homogeneity, we may assume $\|x\|_p = 1$. Then $|x_k| \leq 1$ for every $k$, so $|x_k|^r \leq |x_k|^p$. Summing, $\|x\|_r^r \leq 1$, so $\|x\|_r \leq 1 = \|x\|_p$.

*Right inequality.* Apply Hölder's inequality to the families $(|x_k|^p)$ and $(1, \dots, 1)$, with the exponent $\dfrac{r}{p} > 1$. The reciprocal of its conjugate is $1 - \dfrac{p}{r}$, so

$$
\sum_{k=1}^{n} |x_k|^p \cdot 1 \leq \left( \sum_{k=1}^{n} |x_k|^r \right)^{p/r} n^{1 - \frac{p}{r}}.
$$

Raise both sides to the power $\dfrac{1}{p}$ to get the result.

These constants are optimal: $x = (1, 0, \dots, 0)$ gives equality on the left, and $x = (1, \dots, 1)$ gives equality on the right.

### The limit as p tends to infinity

*Show that $\|x\|_p \to \|x\|_\infty = \max_k |x_k|$ as $p \to +\infty$.*

In the sum $\sum |x_k|^p$, the largest term is $\|x\|_\infty^p$, and each of the $n$ terms is at most equal to it. So $\|x\|_\infty^p \leq \|x\|_p^p \leq n \|x\|_\infty^p$, and then

$$
\|x\|_\infty \leq \|x\|_p \leq n^{1/p} \, \|x\|_\infty.
$$

Since $n^{1/p} = e^{\frac{\ln n}{p}} \to 1$, the squeeze theorem gives the result. This explains the notation $\|\cdot\|_\infty$.

### An inequality between three integrals

*Let $f$ be continuous on $[a, b]$. Show that $\displaystyle\int_a^b f^2 \leq \left( \int_a^b |f| \right)^{2/3} \left( \int_a^b f^4 \right)^{1/3}$.*

We want $|f|$ and $f^4$ to appear: write $f^2 = |f|^{2/3} \cdot |f|^{4/3}$, and apply Hölder's inequality with $p = \dfrac{3}{2}$ and $q = 3$, which are conjugate since $\dfrac{2}{3} + \dfrac{1}{3} = 1$. Since $\left( |f|^{2/3} \right)^{3/2} = |f|$ and $\left( |f|^{4/3} \right)^{3} = f^4$, this is the required inequality.

For example, for $f(t) = t$ on $[0, 1]$, it reads $\dfrac{1}{3} \leq \left( \dfrac{1}{2} \right)^{2/3} \left( \dfrac{1}{5} \right)^{1/3} = \dfrac{1}{\sqrt[3]{20}} \approx 0.368$.

## Common mistakes

- **Using exponents that are not conjugate.** With $p = q = 3$, $n = 8$ and $x = y = (1, \dots, 1)$, the sum is $8$ while $\|x\|_3 \, \|y\|_3 = 8^{1/3} \cdot 8^{1/3} = 4$.
- **Dividing by a zero norm.** The cases $x = 0$, $y = 0$ and, for Minkowski, $x + y = 0$ must be treated separately.
- **Thinking that equality in Hölder requires $x$ and $y$ to be collinear.** It is the families $(|x_k|^p)$ and $(|y_k|^q)$ that are proportional. In the first exercise, equality holds for $(1, 2)$ and $(1, 4)$.
- **Extending Minkowski's equality case to $p = 1$.** For $x = (1, 0)$ and $y = (0, 1)$, $\|x + y\|_1 = 2 = \|x\|_1 + \|y\|_1$, yet $x$ and $y$ are not collinear.

## Remarks

- **Young's inequality by convexity.** For $a, b > 0$, the convexity of the exponential function gives $ab = e^{\frac{1}{p} \ln(a^p) + \frac{1}{q} \ln(b^q)} \leq \dfrac{a^p}{p} + \dfrac{b^q}{q}$.
- **The limit case $p = 1$, $q = \infty$.** Directly, $\sum |x_k y_k| \leq \|x\|_1 \, \|y\|_\infty$.
- **The p-norm as a maximum.** For conjugate $p, q > 1$, $\|x\|_p = \max \left\{ \sum x_k y_k : \|y\|_q = 1 \right\}$. Hölder's inequality gives $\sum x_k y_k \leq \|x\|_p$. If $x \neq 0$, equality holds for $y_k = \varepsilon_k \dfrac{|x_k|^{p-1}}{\|x\|_p^{p-1}}$, where $\varepsilon_k = 1$ if $x_k \geq 0$ and $\varepsilon_k = -1$ otherwise.
- **Complex numbers.** Both inequalities remain true in $\C^n$, with the same proof, where $|\cdot|$ is the modulus. In Minkowski's equality case, "the same sign" becomes "the same argument".
- **Some history.** Leonard James Rogers published Hölder's inequality in 1888, in a slightly different form. Otto Hölder found it again in another form in 1889, citing Rogers. See the [biography of Rogers](https://mathshistory.st-andrews.ac.uk/Biographies/Rogers_James/).

See also: [Classic inequalities](/en/classic-inequalities) and [Normed vector spaces and topology](/en/normed-vector-spaces).
