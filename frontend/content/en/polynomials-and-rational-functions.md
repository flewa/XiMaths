---
title: Polynomials and rational functions
kind: sheet
french: polynomes
levels: First year of university (L1, MPSI, PCSI)
description: First-year summary on polynomials: division, roots and multiplicity, factorization over ℂ and ℝ, Vieta, Lagrange interpolation and partial fractions.
updated: 2026-12-15
---

## Setting and notation

Throughout this sheet, $\K = \R$ or $\C$. We write $\K[X]$ for the set of polynomials with coefficients in $\K$, and $\K_n[X]$ for that of polynomials of degree at most $n$. By convention, $\deg 0 = -\infty$. For $P = \sum_{k=0}^{n} a_k X^k$ and $x \in \K$, $P(x) = \sum_{k=0}^{n} a_k x^k$.

## Degree and Euclidean division

> **Proposition.** For all $P, Q \in \K[X]$: $\deg(PQ) = \deg P + \deg Q$ and $\deg(P + Q) \leq \max(\deg P, \deg Q)$, with equality if $\deg P \neq \deg Q$. In particular, $PQ = 0$ implies $P = 0$ or $Q = 0$: the ring $\K[X]$ is an integral domain.

The **composition** of $P = \sum a_k X^k$ with $Q$ is $P \circ Q = \sum a_k Q^k$; if $P \neq 0$ and $Q$ is not constant, $\deg(P \circ Q) = \deg P \times \deg Q$. Two polynomials $A$ and $B$ are **associated** ($A \mid B$ and $B \mid A$) if and only if there is $\lambda \in \K^*$ with $A = \lambda B$.

> **Theorem (Euclidean division).** For all $A, B \in \K[X]$ with $B \neq 0$, there is a unique pair $(Q, R) \in \K[X]^2$ such that
>
> $$
> A = BQ + R \qquad \text{and} \qquad \deg R < \deg B.
> $$

## Roots

> **Proposition.** Let $P \in \K[X]$ and $a \in \K$. The remainder of the division of $P$ by $X - a$ is $P(a)$; so $a$ is a root of $P$ if and only if $(X - a)$ divides $P$.

**Horner's method.** To evaluate $P = a_n X^n + \dots + a_0$ at $x$, compute $b_n = a_n$, then $b_k = b_{k+1} x + a_k$ for $k$ from $n - 1$ down to $0$: this gives $P(x) = b_0$ with $n$ multiplications.

> **Definition.** Let $P \in \K[X]$ be nonzero, $a \in \K$ and $m \in \N^*$. The scalar $a$ is a **root of multiplicity $m$** of $P$ if $(X - a)^m$ divides $P$ and $(X - a)^{m+1}$ does not divide $P$.

> **Theorem (characterization by derivatives).** Let $P \in \K[X]$ be nonzero, $a \in \K$ and $m \in \N^*$. The scalar $a$ is a root of multiplicity $m$ of $P$ if and only if
>
> $$
> P(a) = P'(a) = \dots = P^{(m-1)}(a) = 0 \qquad \text{and} \qquad P^{(m)}(a) \neq 0.
> $$

> **Theorem.** A nonzero polynomial of degree $n$ has at most $n$ roots, counted with multiplicity. Consequently, a polynomial of $\K_n[X]$ with at least $n + 1$ distinct roots is zero, and a polynomial with infinitely many roots is zero.

> **Taylor formula for polynomials.** For all $P \in \K[X]$ and $a \in \K$:
>
> $$
> P = \sum_{k=0}^{\deg P} \frac{P^{(k)}(a)}{k!} (X - a)^k.
> $$

## Factorization

> **Theorem (fundamental theorem of algebra, d'Alembert–Gauss).** Every nonconstant polynomial of $\C[X]$ has at least one root in $\C$.

> **Corollary.**
>
> 1. Every polynomial $P \in \C[X]$ of degree $n \geq 1$ **splits**: $P = \lambda \prod_{k=1}^{n} (X - z_k)$, where $\lambda$ is the leading coefficient of $P$ and $z_1, \dots, z_n$ its roots, repeated according to multiplicity. The irreducible polynomials of $\C[X]$ are those of degree $1$.
> 2. The irreducible polynomials of $\R[X]$ are those of degree $1$ and those of degree $2$ with negative discriminant. Every nonconstant polynomial of $\R[X]$ is the product of its leading coefficient and of monic irreducible polynomials.

> **Proposition.** If $P \in \R[X]$ and $z \in \C$ is a root of $P$ of multiplicity $m$, then $\overline{z}$ is a root of $P$ of the same multiplicity $m$.

In $\C[X]$, $A$ divides $B$ if and only if every root of $A$ is a root of $B$ with at least the same multiplicity; two polynomials of $\C[X]$ are coprime if and only if they have no common root. For $n \in \N^*$:

$$
X^n - 1 = \prod_{k=0}^{n-1} \left( X - e^{\frac{2ik\pi}{n}} \right).
$$

> **Vieta's formulas (coefficients and roots).** Let $P = \sum_{k=0}^{n} a_k X^k$ be of degree $n \geq 1$ and split, with roots $x_1, \dots, x_n$ repeated according to multiplicity. For $k \in \{1, \dots, n\}$, let $\sigma_k = \sum_{1 \leq i_1 < \dots < i_k \leq n} x_{i_1} \cdots x_{i_k}$. Then
>
> $$
> \sigma_k = (-1)^k \frac{a_{n-k}}{a_n}; \qquad \text{in particular} \quad \sum_{i=1}^{n} x_i = -\frac{a_{n-1}}{a_n}, \qquad \prod_{i=1}^{n} x_i = (-1)^n \frac{a_0}{a_n}.
> $$

## Lagrange interpolation

> **Theorem.** Let $n \in \N$, scalars $x_0, \dots, x_n$ that are **pairwise distinct**, and $y_0, \dots, y_n \in \K$. There is a unique $P \in \K_n[X]$ with $P(x_i) = y_i$ for every $i \in \{0, \dots, n\}$:
>
> $$
> P = \sum_{i=0}^{n} y_i L_i, \qquad \text{where} \quad L_i = \prod_{\substack{0 \leq j \leq n \\ j \neq i}} \frac{X - x_j}{x_i - x_j}.
> $$
>
> The polynomials $Q \in \K[X]$ with $Q(x_i) = y_i$ for every $i$ are the $P + A \prod_{j=0}^{n} (X - x_j)$, with $A \in \K[X]$.

## Arithmetic in $\K[X]$

Euclidean division, the (extended) Euclidean algorithm, Bézout's identity and Gauss's lemma carry over from $\Z$ to $\K[X]$ (see [number theory in the integers](/en/number-theory-in-the-integers)). A **gcd** of $A$ and $B$ (not both zero) is a common divisor of maximal degree; they are all associated, and the unique monic gcd is written $A \wedge B$. The common divisors of $A$ and $B$ are the divisors of $A \wedge B$. Likewise one defines the monic lcm $A \vee B$, the gcd of finitely many polynomials, and polynomials that are coprime as a whole or pairwise. In particular, two polynomials $A$ and $B$ are coprime if and only if there are $U, V \in \K[X]$ with $AU + BV = 1$, and if $A$ divides $BC$ with $A$ and $B$ coprime, then $A$ divides $C$.

## Rational functions

A **rational function** is a quotient $F = \dfrac{P}{Q}$ with $P, Q \in \K[X]$, $Q \neq 0$; they form a field, written $\K(X)$. Every nonzero rational function has an **irreducible form** $\frac{P}{Q}$ with $P \wedge Q = 1$. Its **degree** is $\deg F = \deg P - \deg Q$ (independent of the representation). In irreducible form, the **zeros** of $F$ are the roots of $P$ and its **poles** the roots of $Q$, with their multiplicities. The **polynomial part** of $F$ is the quotient $E$ of the Euclidean division of $P$ by $Q$: $F = E + \frac{R}{Q}$ with $\deg R < \deg Q$.

> **Theorem (partial fraction decomposition).** Let $F = \frac{P}{Q}$ in irreducible form, with polynomial part $E$.
>
> 1. **Over $\C$:** if $Q = \lambda \prod_{k=1}^{r} (X - z_k)^{m_k}$ with distinct $z_k$, there are unique complex numbers $a_{k,j}$ such that
>
> $$
> F = E + \sum_{k=1}^{r} \sum_{j=1}^{m_k} \frac{a_{k,j}}{(X - z_k)^j}.
> $$
>
> 2. **Over $\R$:** if $Q$ is real, its irreducible factors are some $(X - a)^m$ and some $(X^2 + pX + q)^m$ with $p^2 - 4q < 0$; the decomposition has terms $\frac{c}{(X - a)^j}$ and terms $\frac{bX + c}{(X^2 + pX + q)^j}$, $1 \leq j \leq m$, with unique real coefficients.

**Computing the coefficients.** If $\lambda$ is a **simple pole**, the coefficient of $\frac{1}{X - \lambda}$ is $\frac{P(\lambda)}{Q'(\lambda)}$ (or the value at $\lambda$ of $(X - \lambda) F$). If $P$ splits, with distinct roots $z_1, \dots, z_r$ of multiplicities $m_1, \dots, m_r$:

$$
\frac{P'}{P} = \sum_{k=1}^{r} \frac{m_k}{X - z_k}.
$$

The decomposition is used to compute antiderivatives of rational functions and $k$-th derivatives. Example: $\dfrac{1}{X^2 - 1} = \dfrac{1}{2} \left( \dfrac{1}{X - 1} - \dfrac{1}{X + 1} \right)$.

## Common mistakes

- Forgetting that $\deg 0 = -\infty$ in degree computations.
- Believing that a real polynomial of degree $n$ has $n$ real roots: $X^2 + 1$ has none.
- Confusing "$P$ has $n$ distinct roots" and "$P$ has $n$ roots counted with multiplicity".
- Confusing the polynomial $P$ and the function $x \mapsto P(x)$ in an argument about degree or formal differentiation: over $\K = \R$ or $\C$, each determines the other, but the definitions are different.

See also: [Eisenstein's criterion: proof and examples](/en/eisenstein-criterion-proof), for irreducibility over $\Q$.
