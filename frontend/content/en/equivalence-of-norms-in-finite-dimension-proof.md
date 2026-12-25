---
title: All norms are equivalent in finite dimension: proof
kind: proof
french: equivalence-des-normes
levels: Second year of university (L2, MP)
description: Proof that all norms on a finite-dimensional vector space are equivalent, by comparison with the sup norm, with a counterexample in infinite dimension.
updated: 2026-12-15
---

## Statement

> **Theorem.** On a finite-dimensional vector space $E$ over $\K$, all norms are equivalent: if $N$ and $N'$ are two norms on $E$, there exist $\alpha, \beta > 0$ such that $\alpha N \leq N' \leq \beta N$.

In the French MP syllabus, the statement is required but not its proof.

## Idea

Compare every norm $N$ with the sup norm in a basis. The upper bound is a simple computation. For the lower bound, show that $N$ attains a positive minimum on the unit sphere of the sup norm, using the Bolzano–Weierstrass theorem coordinate by coordinate.

## Proof

If $E = \{0\}$ there is nothing to prove. Otherwise let $(e_1, \dots, e_n)$ be a basis of $E$. For $x = \sum_{i=1}^{n} x_i e_i$, let $N_\infty(x) = \max_i |x_i|$: it is a norm on $E$. Since equivalence of norms is symmetric and transitive, it is enough to show that every norm $N$ is equivalent to $N_\infty$.

**Upper bound.** By the triangle inequality,

$$
N(x) \leq \sum_{i=1}^{n} |x_i| \, N(e_i) \leq \beta \, N_\infty(x), \qquad \text{with} \quad \beta = \sum_{i=1}^{n} N(e_i) > 0.
$$

In particular, $|N(x) - N(y)| \leq N(x - y) \leq \beta N_\infty(x - y)$: if $N_\infty(x_k - x) \to 0$, then $N(x_k) \to N(x)$.

**Lower bound.** Let $S = \{ x \in E : N_\infty(x) = 1 \}$, which is nonempty, and $\alpha = \inf_{x \in S} N(x) \geq 0$. Let $(x_k)$ be a sequence in $S$ with $N(x_k) \to \alpha$, and write $x_{k,i}$ for its coordinates: $|x_{k,i}| \leq 1$.

- By Bolzano–Weierstrass in $\K$, extract from $(x_k)$ a subsequence whose first coordinate converges; from it, a subsequence whose second coordinate converges; and so on. After $n$ extractions we get a subsequence $(x_{\varphi(k)})$ all of whose coordinates converge, to $\ell_1, \dots, \ell_n$.
- Let $\ell = \sum \ell_i e_i$. Then $N_\infty(x_{\varphi(k)} - \ell) = \max_i |x_{\varphi(k), i} - \ell_i| \to 0$. Since $|N_\infty(x_{\varphi(k)}) - N_\infty(\ell)| \leq N_\infty(x_{\varphi(k)} - \ell)$, we get $N_\infty(\ell) = 1$: $\ell \in S$, and in particular $\ell \neq 0$.
- By the remark after the upper bound, $N(x_{\varphi(k)}) \to N(\ell)$; so $N(\ell) = \alpha$. Since $\ell \neq 0$, $\alpha = N(\ell) > 0$.

For $x \neq 0$, the vector $\frac{x}{N_\infty(x)}$ lies in $S$, so $N\left( \frac{x}{N_\infty(x)} \right) \geq \alpha$, that is $N(x) \geq \alpha N_\infty(x)$; this also holds for $x = 0$. Hence $\alpha N_\infty \leq N \leq \beta N_\infty$.

## Remarks

- **Consequences.** In finite dimension, convergence of a sequence, continuity of a function, and whether a subset is open, closed, bounded or compact do not depend on the norm. A sequence converges if and only if each of its coordinates in a basis converges; every linear map is continuous.
- **False in infinite dimension.** On $\R[X]$, the norms $N_1\left( \sum a_k X^k \right) = \sum |a_k|$ and $N_\infty\left( \sum a_k X^k \right) = \max |a_k|$ are not equivalent: for $P_n = 1 + X + \dots + X^n$, $N_1(P_n) = n + 1$ while $N_\infty(P_n) = 1$.

See also: [Normed vector spaces and topology](/en/normed-vector-spaces) and [Bolzano–Weierstrass theorem: statement and proof](/en/bolzano-weierstrass-theorem-proof).
