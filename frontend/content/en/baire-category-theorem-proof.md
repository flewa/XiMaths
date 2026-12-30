---
title: Baire category theorem: proof and applications
kind: article
french: theoreme-de-baire
levels: Third year of university (L3)
description: Proof of the Baire category theorem with nested closed balls, counterexamples for each hypothesis, and applications: ℝ is uncountable, ℚ is not a Gδ.
updated: 2026-12-16
---

## Statement

> **Theorem (Baire).** Let $(E, d)$ be a **complete** metric space.
>
> 1. If $(U_n)_{n \in \N}$ is a sequence of **dense** open sets in $E$, then $\displaystyle\bigcap_{n \in \N} U_n$ is dense in $E$.
> 2. Equivalently, if $(F_n)_{n \in \N}$ is a sequence of closed sets with empty interior (nowhere dense closed sets), then $\displaystyle\bigcup_{n \in \N} F_n$ has empty interior.

It is most often used in this form: if $E$ is complete, nonempty, and the union of a sequence of closed sets $F_n$, then one of the $F_n$ has nonempty interior.

## Idea

To show that a set is dense, show that it meets every nonempty open set $W$. Build a sequence of nested closed balls, the $n$-th one contained in $U_n$ and of radius at most $2^{-n}$. Their centers form a Cauchy sequence; its limit, which exists because $E$ is complete, lies in every ball, hence in $W$ and in every $U_n$.

## Proof

Write $B(x, r) = \{y \in E : d(x, y) < r\}$ for the open ball and $B'(x, r) = \{y \in E : d(x, y) \leq r\}$ for the closed ball, which is a closed subset of $E$. One remark is used at each step: a nonempty open set $V$ contains a closed ball $B'(x, r)$ with radius $r > 0$ as small as we like. Indeed, $V$ contains an open ball $B(x, \rho)$ with $\rho > 0$, and $B'(x, r) \subset B(x, \rho)$ whenever $0 < r < \rho$.

**Step 1: form 1.** Let $W$ be a nonempty open subset of $E$. We must show that $W \cap \bigcap_n U_n$ is nonempty.

*First step.* $U_0$ is dense and $W$ is a nonempty open set, so $U_0 \cap W$ is a nonempty open set. By the remark, choose $x_0 \in U_0 \cap W$ and $r_0 \in (0, 1]$ with $B'(x_0, r_0) \subset U_0 \cap W$.

*Next step.* Suppose $x_{n-1}$ and $r_{n-1} > 0$ have been built, for some $n \geq 1$. The open ball $B(x_{n-1}, r_{n-1})$ is a nonempty open set and $U_n$ is dense, so $U_n \cap B(x_{n-1}, r_{n-1})$ is a nonempty open set. By the remark, choose $x_n \in U_n \cap B(x_{n-1}, r_{n-1})$ and $r_n \in (0, 2^{-n}]$ with

$$
B'(x_n, r_n) \subset U_n \cap B(x_{n-1}, r_{n-1}).
$$

*The balls are nested.* For every $n \geq 1$, $B'(x_n, r_n) \subset B(x_{n-1}, r_{n-1}) \subset B'(x_{n-1}, r_{n-1})$. By induction, $B'(x_p, r_p) \subset B'(x_n, r_n)$ whenever $p \geq n$.

*The centers form a Cauchy sequence.* For $p \geq n$, $x_p \in B'(x_p, r_p) \subset B'(x_n, r_n)$, so

$$
d(x_p, x_n) \leq r_n \leq 2^{-n}.
$$

For $p, q \geq n$, the triangle inequality gives $d(x_p, x_q) \leq d(x_p, x_n) + d(x_n, x_q) \leq 2^{1-n}$, which tends to $0$. Since $E$ is complete, $(x_p)$ converges to some $x \in E$.

*The limit lies in every ball.* Fix $n$. For $p \geq n$, $x_p$ lies in $B'(x_n, r_n)$, which is closed, so the limit $x$ lies there too. Hence $x \in B'(x_n, r_n) \subset U_n$ for every $n$, and $x \in B'(x_0, r_0) \subset W$. So $x \in W \cap \bigcap_n U_n$, which is nonempty.

**Step 2: form 2.** A subset $A$ of $E$ has empty interior if and only if its complement $E \setminus A$ is dense: both say that no nonempty open set is contained in $A$. Let $(F_n)$ be closed sets with empty interior. The sets $U_n = E \setminus F_n$ are dense open sets, and

$$
E \setminus \bigcup_{n \in \N} F_n = \bigcap_{n \in \N} U_n
$$

is dense by form 1, so $\bigcup_n F_n$ has empty interior. The converse is proved the same way, by taking complements.

Finally, if $E$ is nonempty and $E = \bigcup_n F_n$, the union has interior $E \neq \emptyset$, so one of the $F_n$ does not have empty interior.

## Remarks

- **Every hypothesis matters.**
  - *Complete.* In $\Q$ with the distance $\lvert x - y \rvert$, enumerate the rationals: $\Q = \{q_n : n \in \N\}$. Each singleton $\{q_n\}$ is closed with empty interior in $\Q$, since every ball $(q_n - \varepsilon, q_n + \varepsilon) \cap \Q$ of $\Q$ contains rationals other than $q_n$. Yet their union is all of $\Q$. The space $\Q$ is not complete, and the conclusion fails.
  - *Countable.* $\R = \bigcup_{x \in \R} \{x\}$ is a union of closed sets with empty interior, but the family is not countable.
  - *Open.* $\Q$ and $\R \setminus \Q$ are both dense in $\R$, and their intersection is empty: dense sets that are not open are not enough, even just two of them.
- **$\R$ is uncountable.** If $\R = \{x_n : n \in \N\}$, then $\R$ would be a countable union of singletons, which are closed with empty interior; the theorem forbids this since $\R$ is complete and nonempty. The same argument shows that a nonempty complete metric space with no isolated point is uncountable: a singleton $\{x\}$ is closed, and has empty interior if and only if $x$ is not an isolated point.
- **$\Q$ is not a countable intersection of open subsets of $\R$ (not a $G_\delta$).** Suppose $\Q = \bigcap_n U_n$ with $U_n$ open. Each $U_n$ contains $\Q$, so it is dense. The sets $V_q = \R \setminus \{q\}$, $q \in \Q$, are also dense open sets, and there are countably many of them. The intersection of all the $U_n$ and all the $V_q$ is $\Q \cap (\R \setminus \Q) = \emptyset$, which contradicts the Baire theorem in $\R$.
- **No function $f : \R \to \R$ is continuous exactly on $\Q$.** For $k \geq 1$, let $O_k$ be the set of $x$ for which there is $\delta > 0$ with $\lvert f(y) - f(z) \rvert < \frac{1}{k}$ for all $y, z \in (x - \delta, x + \delta)$. Each $O_k$ is open: if $x \in O_k$ with some $\delta$ and $\lvert x' - x \rvert < \delta$, the radius $\delta - \lvert x' - x \rvert$ works for $x'$. And $f$ is continuous at $x$ if and only if $x \in \bigcap_k O_k$. So the set of points of continuity is always a countable intersection of open sets, which $\Q$ is not. On the other hand, there are functions continuous exactly on $\R \setminus \Q$ (Thomae's function).
- **No norm makes $\R[X]$ complete.** For any norm, each $\R_n[X]$ is finite-dimensional, hence complete (all norms are equivalent there, see [equivalence of norms in finite dimension](/en/equivalence-of-norms-in-finite-dimension-proof)), hence closed. It also has empty interior: a subspace containing a ball $B(a, r)$ contains $B(0, r)$ by translation, then the whole space by scaling. So a proper subspace has empty interior, and $\R_n[X]$ is one, since it does not contain $X^{n+1}$. Since $\R[X] = \bigcup_n \R_n[X]$, the Baire theorem rules out completeness. More generally, an infinite-dimensional Banach space has no countable (Hamel) basis.
- **In functional analysis**, Baire is the tool behind the big theorems on Banach spaces: uniform boundedness (Banach–Steinhaus), the open mapping theorem, the closed graph theorem (see the exercise [Banach–Steinhaus via the Baire theorem](/exercices/142), in French).
- **Link with the fixed point theorem.** The proof uses completeness as the [Banach fixed point theorem](/en/banach-fixed-point-theorem-proof) does: build a Cauchy sequence whose limit is not known in advance.

See also: [Metric spaces: completeness, compactness, connectedness](/en/metric-spaces-completeness-compactness-connectedness) and [Cantor's diagonal argument](/en/cantor-diagonal-argument-proof), a proof from scratch that $\R$ is uncountable.
