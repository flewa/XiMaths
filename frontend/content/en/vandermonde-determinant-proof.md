---
title: Vandermonde determinant: two proofs, applications
kind: article
french: determinant-de-vandermonde
levels: First year of university (L1, MPSI)
description: The Vandermonde determinant formula with two proofs, by a polynomial and by column operations, then Lagrange interpolation and two more applications.
updated: 2026-12-26
---

## Statement

Throughout this page, $\K$ denotes $\R$ or $\C$.

> **Theorem (Vandermonde determinant).** Let $n \geq 1$ and $x_1, \dots, x_n \in \K$. Set
>
> $$
> V(x_1, \dots, x_n) = \begin{vmatrix} 1 & x_1 & x_1^2 & \cdots & x_1^{n-1} \\ 1 & x_2 & x_2^2 & \cdots & x_2^{n-1} \\ \vdots & \vdots & \vdots & & \vdots \\ 1 & x_n & x_n^2 & \cdots & x_n^{n-1} \end{vmatrix}.
> $$
>
> Then
>
> $$
> V(x_1, \dots, x_n) = \prod_{1 \leq i < j \leq n} (x_j - x_i).
> $$

> **Corollary.** The Vandermonde matrix $\big( x_i^{\, j-1} \big)_{1 \leq i, j \leq n}$ is invertible if and only if $x_1, \dots, x_n$ are pairwise distinct.

The corollary is immediate: a product is zero if and only if one of its factors is.

For $n = 1$ the product is empty and equals $1$. The first useful cases are

$$
V(a, b) = b - a, \qquad V(a, b, c) = (b - a)(c - a)(c - b).
$$

A determinant does not change under transposition, so the same formula holds when the powers are written in rows.

## Idea

**First proof.** Fix $x_1, \dots, x_{n-1}$ and replace $x_n$ by a variable $X$. The determinant becomes a polynomial in $X$ with $n - 1$ known roots: if $X = x_i$, two rows are equal.

**Second proof.** Create zeros in the first row by subtracting from each column $x_1$ times the previous one. The factors $x_i - x_1$ then come out of each row, and a smaller Vandermonde determinant remains.

## Proof

### First proof: a polynomial

We argue by induction on $n$. For $n = 1$, $V(x_1) = 1$.

Let $n \geq 2$, and assume the formula for any $n - 1$ elements of $\K$.

**If two of the numbers $x_1, \dots, x_{n-1}$ are equal**, the matrix has two equal rows, so $V(x_1, \dots, x_n) = 0$. The product contains a zero factor, so both sides are equal.

**If $x_1, \dots, x_{n-1}$ are pairwise distinct**, set

$$
P(X) = V(x_1, \dots, x_{n-1}, X).
$$

*Degree.* Expand along the last row, $(1, X, \dots, X^{n-1})$. The minors do not contain $X$, so $P$ is a polynomial of degree at most $n - 1$. Its coefficient of $X^{n-1}$ is the determinant obtained by deleting the last row and the last column, with the sign $(-1)^{n+n} = 1$: it is $V(x_1, \dots, x_{n-1})$.

*Roots.* For $1 \leq i \leq n - 1$, $P(x_i)$ is the determinant of a matrix whose rows $i$ and $n$ are equal, so $P(x_i) = 0$.

Hence $P$ is divisible by $\displaystyle\prod_{i=1}^{n-1} (X - x_i)$, which is monic of degree $n - 1$. Since $\deg P \leq n - 1$, the quotient is a constant, equal to the coefficient of $X^{n-1}$:

$$
P(X) = V(x_1, \dots, x_{n-1}) \prod_{i=1}^{n-1} (X - x_i).
$$

Set $X = x_n$ and apply the induction hypothesis:

$$
V(x_1, \dots, x_n) = \prod_{1 \leq i < j \leq n - 1} (x_j - x_i) \times \prod_{i=1}^{n-1} (x_n - x_i) = \prod_{1 \leq i < j \leq n} (x_j - x_i).
$$

### Second proof: column operations

Let $n \geq 2$. For $j = n$, then $j = n - 1$, and so on down to $j = 2$, **in this order**, perform the operation

$$
C_j \leftarrow C_j - x_1 C_{j-1}.
$$

Each one uses a column that has not been modified yet, and none of them changes the determinant. For $j \geq 2$, the entry in row $i$ and column $j$ becomes

$$
x_i^{\, j-1} - x_1 x_i^{\, j-2} = (x_i - x_1) \, x_i^{\, j-2}.
$$

The first row is now $(1, 0, \dots, 0)$. Expand along this row, then factor $x_i - x_1$ out of the row of $x_i$, for $2 \leq i \leq n$:

$$
V(x_1, \dots, x_n) = \prod_{i=2}^{n} (x_i - x_1) \times V(x_2, \dots, x_n).
$$

An induction on $n$ completes the proof: the first product contains the factors $x_j - x_i$ with $i = 1$, and $V(x_2, \dots, x_n)$ all those with $2 \leq i < j$.

## Examples

### A direct computation

$$
\begin{vmatrix} 1 & 1 & 1 \\ 1 & 2 & 4 \\ 1 & 4 & 16 \end{vmatrix} = V(1, 2, 4) = (2 - 1)(4 - 1)(4 - 2) = 6.
$$

### A hidden Vandermonde determinant

Let $a, b, c \in \K$ and

$$
D = \begin{vmatrix} 1 & a & bc \\ 1 & b & ca \\ 1 & c & ab \end{vmatrix}.
$$

Set $s = a + b + c$ and $q = ab + bc + ca$. Since $q = bc + a(b + c) = bc + a(s - a)$, we have

$$
bc = q - sa + a^2,
$$

and likewise $ca = q - sb + b^2$ and $ab = q - sc + c^2$. The operation $C_3 \leftarrow C_3 - q \, C_1 + s \, C_2$ does not change the determinant and turns the third column into the column of squares:

$$
D = V(a, b, c) = (b - a)(c - a)(c - b).
$$

## Applications

### Lagrange interpolation

> **Proposition.** Let $x_1, \dots, x_n \in \K$ be pairwise distinct and let $y_1, \dots, y_n \in \K$. There is a unique polynomial $P \in \K[X]$ of degree at most $n - 1$ such that $P(x_i) = y_i$ for every $i \in \{1, \dots, n\}$.

*Proof.* Write $P = a_0 + a_1 X + \dots + a_{n-1} X^{n-1}$. The conditions $P(x_i) = y_i$ form a linear system of $n$ equations in the unknowns $a_0, \dots, a_{n-1}$, whose matrix is the Vandermonde matrix. It is invertible, so the system has exactly one solution.

In fact, the Vandermonde matrix represents, in the canonical bases, the linear map $P \mapsto \big( P(x_1), \dots, P(x_n) \big)$ from the polynomials of degree at most $n - 1$ to $\K^n$. The columns of its inverse are therefore the coefficients of the **Lagrange polynomials**

$$
L_j = \prod_{\substack{1 \leq i \leq n \\ i \neq j}} \frac{X - x_i}{x_j - x_i}.
$$

### Linear independence of exponentials

*Let $\lambda_1, \dots, \lambda_n \in \C$ be pairwise distinct. The functions $f_k : t \mapsto e^{\lambda_k t}$, from $\R$ to $\C$, are linearly independent.*

Let $c_1, \dots, c_n \in \C$ be such that $c_1 f_1 + \dots + c_n f_n = 0$. Differentiate $j$ times, for $0 \leq j \leq n - 1$, then set $t = 0$:

$$
\sum_{k=1}^{n} c_k \lambda_k^{\, j} = 0 \qquad (0 \leq j \leq n - 1).
$$

The matrix of this system is the transpose of a Vandermonde matrix. Since the $\lambda_k$ are distinct, it is invertible, and $c_1 = \dots = c_n = 0$.

### A criterion for nilpotency

*Let $A \in \mathcal{M}_n(\C)$ be such that $\operatorname{tr}(A^k) = 0$ for every $k \in \{1, \dots, n\}$. Then $A$ is nilpotent.*

Suppose, for contradiction, that $A$ has nonzero eigenvalues. Let $\mu_1, \dots, \mu_r$ be these eigenvalues, pairwise distinct, and $m_1, \dots, m_r \geq 1$ their algebraic multiplicities, with $1 \leq r \leq n$. Over $\C$, $A$ is similar to an upper triangular matrix, so $A^k$ is similar to a triangular matrix whose diagonal consists of the $k$-th powers of the eigenvalues, repeated according to multiplicity. Hence

$$
\sum_{i=1}^{r} m_i \, \mu_i^{\, k} = \operatorname{tr}(A^k) = 0 \qquad (1 \leq k \leq r).
$$

This is a linear system in $(m_1, \dots, m_r)$, with determinant $\mu_1 \cdots \mu_r \, V(\mu_1, \dots, \mu_r) \neq 0$. So $m_1 = \dots = m_r = 0$, a contradiction.

The only eigenvalue of $A$ is $0$: its characteristic polynomial is $X^n$, and $A^n = 0$ by the [Cayley–Hamilton theorem](/en/cayley-hamilton-theorem-proof).

## Remarks

- **The order of the factors matters.** The product runs over $x_j - x_i$ with $i < j$: the larger index comes first. Writing every factor the other way round multiplies the result by $(-1)^{n(n-1)/2}$.
- **So does the order of the operations.** The second proof starts with the **last** column. Starting with $C_2$ would subtract columns that have already been modified.
- **All powers from $0$ to $n - 1$ are needed.** If one is missing, the formula fails. For example,
  $$\begin{vmatrix} 1 & a^2 \\ 1 & b^2 \end{vmatrix} = (b - a)(b + a),$$
  which can be zero even though $a \neq b$.
- **The field plays no role.** Both proofs only use the rules for determinants and division by $X - x_i$, so the theorem holds over any field.

See also: [Permutations and determinants](/en/permutations-and-determinants) and [Polynomials and rational functions](/en/polynomials-and-rational-functions).
