---
title: Monotone convergence theorem for sequences: proof
kind: article
french: theoreme-de-la-limite-monotone
levels: First year of university (L1, MPSI)
description: Proof of the monotone convergence theorem for real sequences from the supremum, then adjacent sequences and monotone functions, with e and the AGM.
updated: 2026-12-21
---

## Statement

> **Theorem 1 (monotone convergence).** Let $(u_n)_{n \in \N}$ be an **increasing** real sequence.
>
> 1. If $(u_n)$ is bounded above, it converges, and its limit is $\ell = \sup \{ u_n : n \in \N \}$. In particular, $u_n \leq \ell$ for every $n \in \N$.
> 2. If $(u_n)$ is not bounded above, it tends to $+\infty$.
>
> Likewise, a decreasing sequence that is bounded below converges to the infimum of its terms, and a decreasing sequence that is not bounded below tends to $-\infty$.

> **Theorem 2 (adjacent sequences).** Let $(u_n)$ be an increasing sequence and $(v_n)$ a decreasing sequence such that $v_n - u_n \to 0$. Then $(u_n)$ and $(v_n)$ converge to the same limit $\ell$, and
> $$u_n \leq \ell \leq v_n \quad \text{for every } n \in \N.$$

> **Theorem 3 (monotone functions).** Let $a < b$ in $\R \cup \{-\infty, +\infty\}$ and let $f : (a, b) \to \R$ be increasing. Then $f$ has a limit at $b$, equal to $\sup_{(a, b)} f$: it is finite if $f$ is bounded above, and $+\infty$ otherwise. Likewise, $f$ has a limit at $a$, equal to $\inf_{(a, b)} f$: finite if $f$ is bounded below, and $-\infty$ otherwise.

Theorem 2 is often stated as the nested interval theorem: the intervals $[u_n, v_n]$ are nested and their lengths tend to $0$, so they shrink to a single point. In measure theory, "monotone convergence theorem" also names a different result, on integrals of increasing sequences of functions (see [the Lebesgue integral and its convergence theorems](/en/lebesgue-integral-convergence-theorems)); this page is about real sequences.

## Idea

An increasing sequence that is bounded above has only one candidate for its limit: the supremum of its terms, which exists because every nonempty subset of $\R$ that is bounded above has a supremum. By definition of the supremum, the sequence eventually exceeds $\ell - \varepsilon$; since it increases without ever exceeding $\ell$, it then stays between $\ell - \varepsilon$ and $\ell$. Adjacent sequences follow: each one bounds the other.

## Proof

### Step 1: an increasing sequence bounded above converges

Assume $(u_n)$ is increasing and bounded above. The set $A = \{ u_n : n \in \N \}$ is a nonempty subset of $\R$, bounded above: it has a supremum $\ell$. Since $\ell$ is an upper bound of $A$, $u_n \leq \ell$ for every $n$.

Let $\varepsilon > 0$. The number $\ell - \varepsilon$ is smaller than $\ell$, the least upper bound of $A$, so it is not an upper bound of $A$. There is an index $N$ such that $u_N > \ell - \varepsilon$. For every $n \geq N$, since $(u_n)$ is increasing,

$$
\ell - \varepsilon < u_N \leq u_n \leq \ell,
$$

so $\lvert u_n - \ell \rvert < \varepsilon$. Hence $(u_n)$ converges to $\ell$.

### Step 2: an increasing sequence not bounded above tends to $+\infty$

Assume $(u_n)$ is increasing and not bounded above. Let $M \in \R$. Since $M$ is not an upper bound, there is $N$ with $u_N > M$, and for every $n \geq N$, $u_n \geq u_N > M$. So $u_n \to +\infty$.

For a decreasing sequence $(u_n)$, apply steps 1 and 2 to the increasing sequence $(-u_n)$: this gives the infimum, or $-\infty$.

### Step 3: adjacent sequences

Let $(u_n)$ be increasing, $(v_n)$ decreasing, and $w_n = v_n - u_n$, with $w_n \to 0$.

**The gap is nonnegative.** For every $n$, $w_{n+1} - w_n = (v_{n+1} - v_n) - (u_{n+1} - u_n) \leq 0$: the sequence $(w_n)$ is decreasing. If $w_N < 0$ for some $N$, then $w_n \leq w_N$ for every $n \geq N$, and letting $n \to +\infty$ in this non-strict inequality gives $0 \leq w_N < 0$, which is impossible. So $u_n \leq v_n$ for every $n$.

**Both sequences converge.** For every $n$, $u_n \leq v_n \leq v_0$: $(u_n)$ is increasing and bounded above by $v_0$, so it converges to some $\ell$ by step 1. Likewise $v_n \geq u_n \geq u_0$: $(v_n)$ is decreasing and bounded below by $u_0$, so it converges to some $\ell'$.

**The limits are equal.** Taking the difference, $\ell' - \ell = \lim (v_n - u_n) = 0$.

**The bounds.** By step 1, $\ell$ is the supremum of the $u_n$, so $u_n \leq \ell$; and $\ell = \ell'$ is the infimum of the $v_n$, so $\ell \leq v_n$.

### Step 4: monotone functions

Let $f : (a, b) \to \R$ be increasing.

**If $f$ is bounded above**, the set $f((a, b))$ is nonempty and bounded above; let $S$ be its supremum. Let $\varepsilon > 0$. As in step 1, $S - \varepsilon$ is not an upper bound of $f((a, b))$: there is $x_0 \in (a, b)$ with $f(x_0) > S - \varepsilon$. For every $x \in (x_0, b)$, since $f$ is increasing,

$$
S - \varepsilon < f(x_0) \leq f(x) \leq S.
$$

If $b$ is real, set $\delta = b - x_0 > 0$: for every $x$ with $b - \delta < x < b$, that is $x \in (x_0, b)$, we get $\lvert f(x) - S \rvert < \varepsilon$. If $b = +\infty$, the bounds hold for every $x > x_0$. In both cases, $f(x) \to S$ as $x$ tends to $b$.

**If $f$ is not bounded above**, for every real $M$ there is $x_0$ with $f(x_0) > M$, and then $f(x) \geq f(x_0) > M$ for every $x \in (x_0, b)$: $f$ tends to $+\infty$ at $b$.

The limit at $a$ follows by applying the above to $x \mapsto -f(-x)$, which is increasing on $(-b, -a)$.

## Remarks

- **The limit is the supremum, not just any upper bound.** A common mistake is to write: "$(u_n)$ is increasing and bounded above by $M$, so it converges to $M$". The sequence $u_n = -\frac{1}{n + 1}$ is increasing, bounded above by $1$, and converges to $0$. The theorem only gives $\ell \leq M$. Likewise, $u_n < M$ for every $n$ does not give $\ell < M$: here $u_n < 0$ and $\ell = 0$. Taking limits turns strict inequalities into non-strict ones.
- **The supremum property cannot be dropped.** The theorem fails in $\Q$. Let $u_n$ be $\sqrt{2}$ truncated to $n$ decimal places: $u_0 = 1$, $u_1 = 1.4$, $u_2 = 1.41$, $u_3 = 1.414$… This sequence of rationals is increasing, bounded above by $2$, and converges to $\sqrt{2}$, which is irrational (see [the proof that √2 is irrational](/en/proof-that-sqrt-2-is-irrational)). So it has no limit in $\Q$. In an ordered field, the monotone convergence theorem is in fact equivalent to the supremum property: it is one way of saying that $\R$ "has no gaps". The converse, not proved here, goes through the Archimedean property: in a non-Archimedean ordered field, the sequence $(n)$ is increasing and bounded above, and does not converge.
- **The gap must tend to $0$.** The sequences $u_n = 0$ and $v_n = 1 + \frac{1}{n + 1}$ are increasing and decreasing, and they converge, but to $0$ and $1$. Without $v_n - u_n \to 0$, one only gets two limits $\ell \leq \ell'$.
- **Application: a series with nonnegative terms converges if and only if its partial sums are bounded.** If $a_n \geq 0$, the partial sums $S_n = a_0 + \dots + a_n$ form an increasing sequence: this is Theorem 1. The whole theory of series with nonnegative terms rests on it, from [p-series](/en/p-series-and-harmonic-series-proof) to the comparison tests.
- **Application: the number $e$.** For $n \geq 1$, let
  $$u_n = \sum_{k=0}^{n} \frac{1}{k!} \quad \text{and} \quad v_n = u_n + \frac{1}{n \cdot n!}.$$
  The sequence $(u_n)$ is strictly increasing. For $(v_n)$, over the common denominator $n (n + 1) (n + 1)!$,
  $$v_{n+1} - v_n = \frac{1}{(n + 1)!} + \frac{1}{(n + 1) (n + 1)!} - \frac{1}{n \cdot n!} = \frac{n (n + 1) + n - (n + 1)^2}{n (n + 1) (n + 1)!} = -\frac{1}{n (n + 1) (n + 1)!} < 0.$$
  Finally $v_n - u_n = \frac{1}{n \cdot n!} \to 0$: the sequences are adjacent. They only start at $n = 1$, but Theorem 2 holds for sequences defined from some index $n_0$ on, with the same proof ($v_{n_0}$ bounds the $u_n$ above, $u_{n_0}$ bounds the $v_n$ below). Their common limit is $e$, since $u_n \to e$ (Taylor's formula for the exponential at $1$). Since both sequences are strictly monotone, the bounds are strict: $u_n < e < v_n$. With $n = 6$, this gives $\frac{1957}{720} < e < \frac{11743}{4320}$, so $2.718 < e < 2.7183$. It is also the starting point of the proof that [$e$ is irrational](/en/irrationality-of-e-and-pi-proof).
- **Application: the arithmetic–geometric mean.** Let $a \geq b > 0$. Set $a_0 = a$, $b_0 = b$ and, for every $n$,
  $$a_{n+1} = \frac{a_n + b_n}{2}, \qquad b_{n+1} = \sqrt{a_n b_n}.$$
  By induction, $a_n$ and $b_n$ are positive, and
  $$a_{n+1} - b_{n+1} = \frac{a_n + b_n - 2 \sqrt{a_n b_n}}{2} = \frac{\big( \sqrt{a_n} - \sqrt{b_n} \big)^2}{2} \geq 0.$$
  So $b_n \leq a_n$ for every $n$ (for $n = 0$, this is the assumption $b \leq a$). Hence $a_{n+1} \leq \frac{a_n + a_n}{2} = a_n$ and $b_{n+1} \geq \sqrt{b_n b_n} = b_n$: $(a_n)$ decreases and $(b_n)$ increases. Finally $a_{n+1} - b_{n+1} \leq a_{n+1} - b_n = \frac{a_n - b_n}{2}$, so $0 \leq a_n - b_n \leq \frac{a - b}{2^n}$, which tends to $0$. The sequences are adjacent: they have a common limit, the arithmetic–geometric mean of $a$ and $b$. For $a = 2$ and $b = 1$, already at $n = 3$ one reads $b_3 \approx 1.45679101$ and $a_3 \approx 1.45679105$, so the limit lies between $1.4567910$ and $1.4567911$. Convergence is much faster than the $2^{-n}$ bound suggests: since $\big( \sqrt{a_n} + \sqrt{b_n} \big)^2 \geq 4 b_n$, the identity above gives
  $$a_{n+1} - b_{n+1} = \frac{(a_n - b_n)^2}{2 \big( \sqrt{a_n} + \sqrt{b_n} \big)^2} \leq \frac{(a_n - b_n)^2}{8 \, b_n},$$
  and the number of correct digits roughly doubles at each step.
- **Other adjacent sequences on the site.** The proof of the [intermediate value theorem](/en/intermediate-value-theorem-proof) builds two adjacent sequences by bisection; the proof of the [alternating series test](/en/alternating-series-test-proof) shows that the even and odd partial sums are adjacent. The [Bolzano–Weierstrass theorem](/en/bolzano-weierstrass-theorem-proof) rests on Theorem 1, applied to a monotone subsequence.
- **For functions, a useful consequence.** If $f$ is increasing on an open interval $I$ and $x_0 \in I$, Theorem 3, applied to $f$ on the intervals to the left and to the right of $x_0$ (where $f$ is bounded above, or below, by $f(x_0)$), gives finite one-sided limits at $x_0$, with $\lim_{x \to x_0^-} f(x) \leq f(x_0) \leq \lim_{x \to x_0^+} f(x)$. So a monotone function only has jump discontinuities.

See also: [Real numbers and sequences](/en/real-numbers-and-sequences) and [Limits and continuity](/en/limits-and-continuity).
