---
title: Bolzano–Weierstrass theorem: two proofs
kind: proof
french: theoreme-de-bolzano-weierstrass
levels: First year of university (L1, MPSI)
description: Every bounded real sequence has a convergent subsequence: two proofs (peak lemma, bisection), the extension to ℂ and ℝⁿ, and why it fails in ℚ.
updated: 2026-12-21
---

## Statement

> **Bolzano–Weierstrass theorem.** Every bounded real sequence has a convergent subsequence.

More generally, every bounded sequence in $\C$, or in $\R^n$ with any norm, has a convergent subsequence.

## Idea

First show that **every** real sequence has a monotone subsequence, by looking at its "peaks": the terms that are at least as large as all the following ones. A monotone and bounded subsequence converges, by the monotone convergence theorem.

## Proof

Let $(u_n)$ be a real sequence. Call the index $n$ a **peak** if $u_n \geq u_m$ for every $m > n$: no later term exceeds $u_n$.

**First case: there are infinitely many peaks.** List them in increasing order, $n_0 < n_1 < n_2 < \cdots$. Since $n_k$ is a peak and $n_{k+1} > n_k$, we have $u_{n_k} \geq u_{n_{k+1}}$: the subsequence $(u_{n_k})$ is nonincreasing.

**Second case: there are finitely many peaks.** Then there is an index $N$ beyond which no index is a peak. Let $n_0 = N$. Since $n_0$ is not a peak, there is $n_1 > n_0$ with $u_{n_1} > u_{n_0}$. Since $n_1 > N$ is not a peak either, there is $n_2 > n_1$ with $u_{n_2} > u_{n_1}$, and so on: by induction we build a strictly increasing sequence of indices $(n_k)$ such that $(u_{n_k})$ is strictly increasing.

In both cases, $(u_n)$ has a monotone subsequence. If $(u_n)$ is bounded, this subsequence is monotone and bounded, hence convergent by the monotone convergence theorem (which relies on the existence of the supremum in $\R$).

**Extension to $\C$ and $\R^n$.** Let $(z_n)$ be a bounded sequence of complex numbers. The sequences $(\operatorname{Re} z_n)$ and $(\operatorname{Im} z_n)$ are bounded. Extract from the first a convergent subsequence $(\operatorname{Re} z_{\varphi(n)})$, then from $(\operatorname{Im} z_{\varphi(n)})$ a convergent subsequence $(\operatorname{Im} z_{\varphi(\psi(n))})$. Then $(z_{\varphi(\psi(n))})$ converges, since both its real and imaginary parts do. Proceed coordinate by coordinate in $\R^n$; since all norms on $\R^n$ are equivalent, the result holds for each of them.

## Remarks

- **Another proof, by bisection.** If $(u_n)$ takes its values in $[a, b]$, one of the two halves of $[a, b]$ contains $u_n$ for infinitely many indices; keep it and start again. The nested intervals obtained have lengths tending to $0$ and, by the nested interval theorem, define the limit of a subsequence.
- The theorem fails in $\Q$: the decimal approximations of $\sqrt{2}$ form a bounded sequence of rational numbers with no subsequence converging in $\Q$. It relies on the **completeness** of $\R$.
- It fails in infinite dimension: in $\ell^2$, the sequence $(e_n)$ of basis vectors is bounded, but $\|e_n - e_m\| = \sqrt{2}$ for $n \neq m$, so no subsequence is Cauchy.
- Consequence: a bounded sequence with a single accumulation point converges to it.

See also: [Real numbers and sequences](/en/real-numbers-and-sequences), [Monotone convergence theorem for sequences: proof](/en/monotone-convergence-theorem-sequences-proof) and [Extreme value theorem and Heine–Cantor theorem: proofs](/en/extreme-value-theorem-and-heine-theorem-proof).
