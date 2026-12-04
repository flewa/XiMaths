---
title: Probability on a finite sample space
kind: sheet
french: probabilites-univers-fini
levels: First year of university (L1, MPSI, PCSI)
description: First-year summary on finite probability: probability measures, conditional probability, law of total probability, Bayes' formula, independence, random variables, expectation, variance, standard distributions, covariance, Markov and Chebyshev inequalities.
---

## Setting and notation

Throughout this sheet, $\Omega$ is a nonempty finite set (the **sample space**); the **events** are the subsets of $\Omega$. For an event $A$, we write $\overline{A} = \Omega \setminus A$ for its complement. For a finite set $A$, $|A|$ is its number of elements.

Counting techniques: [combinatorics and counting](/en/combinatorics-counting).

## Probability

> **Definition.** A **probability** on $\Omega$ is a map $P : \mathcal{P}(\Omega) \to [0, 1]$ such that $P(\Omega) = 1$ and $P(A \cup B) = P(A) + P(B)$ for all **disjoint** events $A$ and $B$.

> **Proposition.** For all events $A$ and $B$:
>
> $$
> P(\varnothing) = 0, \qquad P(\overline{A}) = 1 - P(A), \qquad A \subset B \implies P(A) \leq P(B), \qquad P(A \cup B) = P(A) + P(B) - P(A \cap B).
> $$

A probability is determined by the values $p_\omega = P(\{\omega\})$, which are nonnegative real numbers with sum $1$, and conversely every such family defines a probability. The **uniform probability** is given by $P(A) = \dfrac{|A|}{|\Omega|}$.

## Conditional probability

> **Definition.** Let $B$ be an event with $P(B) > 0$. The **probability of $A$ given $B$** is $P_B(A) = P(A \mid B) = \dfrac{P(A \cap B)}{P(B)}$. The map $P_B$ is a probability on $\Omega$.

By convention, $P(A \mid B) P(B) = 0$ when $P(B) = 0$.

> **Chain rule (compound probability).** If $P(A_1 \cap \dots \cap A_{m-1}) > 0$, then
>
> $$
> P(A_1 \cap \dots \cap A_m) = P(A_1) \, P_{A_1}(A_2) \, P_{A_1 \cap A_2}(A_3) \cdots P_{A_1 \cap \dots \cap A_{m-1}}(A_m).
> $$

A **complete system of events** is a family $(A_1, \dots, A_m)$ of pairwise disjoint events whose union is $\Omega$.

> **Law of total probability.** If $(A_1, \dots, A_m)$ is a complete system of events, then for every event $B$:
>
> $$
> P(B) = \sum_{i=1}^{m} P(B \cap A_i) = \sum_{i=1}^{m} P(A_i) \, P_{A_i}(B),
> $$
>
> where, in the second sum, a term with $P(A_i) = 0$ counts as zero.

> **Bayes' formula.** If $P(A) > 0$ and $P(B) > 0$:
>
> $$
> P_B(A) = \frac{P_A(B) \, P(A)}{P(B)}.
> $$

## Independence

> **Definition.** Two events $A$ and $B$ are **independent** if $P(A \cap B) = P(A) P(B)$. Events $A_1, \dots, A_m$ are **mutually independent** if, for every subset $J$ of $\{1, \dots, m\}$, $P\left( \bigcap_{j \in J} A_j \right) = \prod_{j \in J} P(A_j)$.

If $P(B) > 0$, $A$ and $B$ are independent if and only if $P(A \mid B) = P(A)$. If $A$ and $B$ are independent, so are $A$ and $\overline{B}$; more generally, replacing some of the $A_i$ by their complements preserves mutual independence.

Mutual independence implies pairwise independence; the converse is false. Example: two tosses of a fair coin, $A$ = "the first gives heads", $B$ = "the second gives heads", $C$ = "both give the same result"; the events are pairwise independent, but $P(A \cap B \cap C) = \frac{1}{4} \neq \frac{1}{8}$.

## Random variables

A **random variable** is a map $X : \Omega \to E$. For $A \subset E$, we write $\{ X \in A \}$ or $(X \in A)$ for the event $X^{-1}(A)$. The **distribution** of $X$ is the probability $P_X$ on $X(\Omega)$ given by $P_X(A) = P(X \in A)$; it is determined by the $P(X = x)$, $x \in X(\Omega)$. We write $X \sim Y$ if $X$ and $Y$ have the same distribution; then $f(X) \sim f(Y)$ for every function $f$. If $P(A) > 0$, the **conditional distribution** of $X$ given $A$ is the distribution of $X$ under the probability $P_A$.

**Pairs.** A pair $(X, Y)$ is a random variable with values in a product. Its **joint distribution** is given by the $P(X = x, Y = y)$; its **marginal distributions** are those of $X$ and of $Y$, with $P(X = x) = \sum_{y \in Y(\Omega)} P(X = x, Y = y)$. The marginal distributions do not determine the joint distribution. Everything extends to $n$-tuples of random variables.

> **Definition.** Let $X$ be a real random variable. Its **expectation** is $E(X) = \sum_{x \in X(\Omega)} x \, P(X = x) = \sum_{\omega \in \Omega} X(\omega) P(\{\omega\})$, its **variance** is $V(X) = E\big( (X - E(X))^2 \big)$ and its standard deviation is $\sigma(X) = \sqrt{V(X)}$. The variable $X$ is **centered** if $E(X) = 0$; if $\sigma(X) > 0$, the variable $\dfrac{X - E(X)}{\sigma(X)}$ is standardized (centered with variance $1$).

Expectation is defined in the same way for a complex variable. For an event $A$, $E(\mathbf{1}_A) = P(A)$.

> **Proposition.**
>
> 1. **Linearity:** $E(aX + bY) = a E(X) + b E(Y)$; **positivity:** if $X \geq 0$, then $E(X) \geq 0$; **monotonicity:** if $X \leq Y$, then $E(X) \leq E(Y)$; $|E(X)| \leq E(|X|)$.
> 2. **Transfer formula (law of the unconscious statistician):** for $f : X(\Omega) \to \R$, $E\big( f(X) \big) = \sum_{x \in X(\Omega)} f(x) \, P(X = x)$.
> 3. **König–Huygens formula:** $V(X) = E(X^2) - E(X)^2$, and $V(aX + b) = a^2 V(X)$.

**Standard distributions**, for $p \in [0, 1]$ and $m \in \N^*$:

- **Bernoulli** $\mathcal{B}(p)$: $P(X = 1) = p$ and $P(X = 0) = 1 - p$; $E(X) = p$ and $V(X) = p(1 - p)$.
- **Binomial** $\mathcal{B}(m, p)$: $P(X = k) = \binom{m}{k} p^k (1 - p)^{m-k}$ for $k \in \{0, \dots, m\}$; $E(X) = mp$ and $V(X) = mp(1 - p)$.
- **Uniform** on $\{1, \dots, m\}$: $P(X = k) = \frac{1}{m}$ for $k \in \{1, \dots, m\}$; $E(X) = \frac{m + 1}{2}$ and $V(X) = \frac{m^2 - 1}{12}$.

The number of successes in $m$ independent repetitions of a Bernoulli trial with parameter $p$ follows the distribution $\mathcal{B}(m, p)$.

Two random variables $X$ and $Y$ are **independent** if the events $(X \in A)$ and $(Y \in B)$ are independent for all subsets $A$ and $B$, which is equivalent to $P(X = x, Y = y) = P(X = x) P(Y = y)$ for all $x \in X(\Omega)$ and $y \in Y(\Omega)$. The variables $X_1, \dots, X_n$ are (mutually) independent if the events $(X_1 \in A_1), \dots, (X_n \in A_n)$ are, for all subsets $A_i$; this is how $n$ independent experiments are modeled.

> **Proposition.**
>
> 1. If $X$ and $Y$ are independent, so are $f(X)$ and $g(Y)$.
> 2. **Grouping lemma:** if $X_1, \dots, X_n$ are independent, then $f(X_1, \dots, X_m)$ and $g(X_{m+1}, \dots, X_n)$ are independent.
> 3. If $X_1, \dots, X_n$ are independent with distribution $\mathcal{B}(p)$, then $X_1 + \dots + X_n \sim \mathcal{B}(n, p)$.
> 4. If $X$ and $Y$ are independent, $E(XY) = E(X) E(Y)$.

The **covariance** is $\operatorname{Cov}(X, Y) = E\big( (X - E(X))(Y - E(Y)) \big) = E(XY) - E(X) E(Y)$; two variables with zero covariance are called **uncorrelated**. Independent variables are uncorrelated; the converse is false. In general,

$$
V\left( \sum_{i=1}^{n} X_i \right) = \sum_{i=1}^{n} V(X_i) + 2 \sum_{1 \leq i < j \leq n} \operatorname{Cov}(X_i, X_j),
$$

so the variance of a sum of pairwise uncorrelated variables is the sum of the variances. This gives back $V(X) = np(1 - p)$ for $X \sim \mathcal{B}(n, p)$.

> **Markov's inequality.** If $X \geq 0$ and $a > 0$, then $P(X \geq a) \leq \dfrac{E(X)}{a}$.

> **Chebyshev's inequality (Bienaymé–Chebyshev).** For every $\varepsilon > 0$, $P\big( |X - E(X)| \geq \varepsilon \big) \leq \dfrac{V(X)}{\varepsilon^2}$.

**Sample mean.** If $X_1, \dots, X_n$ are independent, identically distributed, with expectation $m$ and variance $\sigma^2$, and $\overline{X}_n = \frac{X_1 + \dots + X_n}{n}$, then $E(\overline{X}_n) = m$, $V(\overline{X}_n) = \frac{\sigma^2}{n}$, and

$$
P\big( |\overline{X}_n - m| \geq \varepsilon \big) \leq \frac{\sigma^2}{n \varepsilon^2}.
$$

So the frequency of an event over $n$ independent repetitions is close to its probability with a probability that tends to $1$: this is the frequentist interpretation ([weak law of large numbers](/en/weak-law-of-large-numbers-proof)). Infinite sample spaces: [probability spaces and discrete random variables](/en/probability-spaces-and-discrete-random-variables).

## Common mistakes

- Confusing **independent** events and **mutually exclusive** events: two mutually exclusive events with nonzero probabilities are never independent.
- Confusing $P_B(A)$ and $P_A(B)$; Bayes' formula goes from one to the other.
- Writing $E(XY) = E(X) E(Y)$ or $V(X + Y) = V(X) + V(Y)$ without independence.
