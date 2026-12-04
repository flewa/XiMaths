---
title: Fundamental theorem of algebra (d'Alembert–Gauss): proof
kind: proof
french: theoreme-de-d-alembert-gauss
levels: First year of university (L1, MPSI)
description: An elementary proof that every non-constant complex polynomial has a root: the modulus attains a minimum by Bolzano–Weierstrass, and d'Alembert's lemma shows that this minimum is zero.
---

## Statement

> **Theorem (d'Alembert–Gauss).** Every non-constant polynomial with complex coefficients has at least one root in $\C$.

In the French MPSI and MP syllabus, the statement is required but not its proof. This proof only uses the [Bolzano–Weierstrass theorem](/en/bolzano-weierstrass-theorem-proof) and the existence of $k$-th roots of complex numbers.

## Idea

The modulus $|P|$ tends to $+\infty$ at infinity, so it attains a minimum at some point $z_0$. If $P(z_0)$ were not zero, we would find a direction in which $|P|$ decreases further (d'Alembert's lemma): a contradiction.

## Proof

Let $P = \sum_{j=0}^{d} c_j X^j$ with $d \geq 1$ and $c_d \neq 0$.

**Step 1: $|P|$ attains its minimum.** For $z \neq 0$,

$$
\lvert P(z) \rvert \geq |c_d| |z|^d - \sum_{j=0}^{d-1} |c_j| |z|^j = |z|^d \left( |c_d| - \sum_{j=0}^{d-1} \frac{|c_j|}{|z|^{d-j}} \right),
$$

which tends to $+\infty$ as $|z| \to +\infty$. So there is $\rho > 0$ such that $|P(z)| > |P(0)|$ for $|z| > \rho$. Let $m = \inf_{|z| \leq \rho} |P(z)|$ and $(z_k)$ a sequence in the disc $\overline{D}(0, \rho)$ with $|P(z_k)| \to m$. The sequences $(\operatorname{Re} z_k)$ and $(\operatorname{Im} z_k)$ are bounded; by the Bolzano–Weierstrass theorem (applied twice), a subsequence $(z_{\varphi(k)})$ converges to some $z_0$ with $|z_0| \leq \rho$. By continuity of $z \mapsto |P(z)|$, $|P(z_0)| = m$. Finally, $|P(z_0)| \leq |P(0)| < |P(z)|$ for $|z| > \rho$: $z_0$ is a **global minimum** of $|P|$ on $\C$.

**Step 2: d'Alembert's lemma.** Assume, for contradiction, that $P(z_0) \neq 0$. The polynomial $h \mapsto P(z_0 + h)$ has degree $d$; write it

$$
P(z_0 + h) = P(z_0) + b_k h^k + h^{k+1} Q(h),
$$

where $k \in \{1, \dots, d\}$ is the smallest index such that the coefficient $b_k$ of $h^k$ is nonzero (it exists, since $P$ is not constant) and $Q$ is a polynomial. Choose $\omega \in \C$ with $\omega^k = -\dfrac{P(z_0)}{b_k}$: a $k$-th root of a nonzero complex number, which exists. Then $b_k \omega^k = -P(z_0)$, and for $t \in (0, 1]$:

$$
P(z_0 + t\omega) = P(z_0) (1 - t^k) + t^{k+1} \omega^{k+1} Q(t\omega).
$$

Let $M = |\omega|^{k+1} \max_{|h| \leq |\omega|} |Q(h)|$, finite by continuity of $Q$ on a closed disc (same argument as in Step 1). We get

$$
\lvert P(z_0 + t\omega) \rvert \leq |P(z_0)| (1 - t^k) + t^{k+1} M = |P(z_0)| - t^k \big( |P(z_0)| - tM \big).
$$

For $t \in (0, 1]$ small enough that $tM < |P(z_0)|$, this bound is strictly less than $|P(z_0)|$: $|P(z_0 + t\omega)| < |P(z_0)|$, which contradicts the minimality of $|P(z_0)|$. Hence $P(z_0) = 0$.

## Remarks

- **Consequences.** By induction on the degree, every complex polynomial of degree $d \geq 1$ splits: $P = c_d \prod_{j=1}^{d} (X - z_j)$. The irreducible polynomials of $\C[X]$ are those of degree $1$; those of $\R[X]$ are the polynomials of degree $1$ and those of degree $2$ with no real root.
- **Where the proof uses $\C$.** In Step 2, we need a $k$-th root of $-\frac{P(z_0)}{b_k}$. In $\R$, it may not exist: for $P = X^2 + 1$ and $z_0 = 0$, we would need $\omega^2 = -1$. This is exactly why $X^2 + 1$ has no real root although $|P|$ attains its minimum on $\R$ at $0$.
