---
title: Combinatorics: counting
kind: sheet
french: denombrement
levels: First year of university (L1, MPSI)
description: Counting summary: cardinality of finite sets, union, complement and product, tuples, arrangements, permutations and combinations, combinatorial proofs and how to choose the right model.
---

## Setting and notation

Throughout this sheet, $E$ and $F$ are finite sets, and $|E|$ (or $\operatorname{Card} E$) is the number of elements of $E$. For $n \in \N$, $\{1, \dots, n\}$ has $n$ elements.

## Cardinality

> **Proposition.**
>
> 1. If $A \subset E$, then $|A| \leq |E|$, with equality if and only if $A = E$.
> 2. If $|E| = |F|$, a map $f : E \to F$ is bijective if and only if it is injective, if and only if it is surjective.

> **Proposition (operations).** For subsets $A$ and $B$ of a finite set:
>
> $$
> |A \cup B| = |A| + |B| - |A \cap B|, \qquad |A \setminus B| = |A| - |A \cap B|, \qquad |\overline{A}| = |E| - |A| \ \ (A \subset E),
> $$
>
> and $|A \cup B| = |A| + |B|$ if $A$ and $B$ are disjoint. Moreover $|E \times F| = |E| \, |F|$, the set $F^E$ of maps from $E$ to $F$ has $|F|^{|E|}$ elements, and the power set $\mathcal{P}(E)$ has $2^{|E|}$.

More generally, the cardinality of a union of pairwise disjoint subsets is the sum of their cardinalities. The inclusion–exclusion principle, for an arbitrary union of more than two subsets, is not in the French first-year syllabus.

## Tuples and combinations

Let $n = |E|$ and $p \in \N$.

> **Theorem.**
>
> 1. The number of **$p$-tuples** of elements of $E$ is $n^p$.
> 2. The number of $p$-tuples of **distinct** elements of $E$, that is, of injective maps from $\{1, \dots, p\}$ to $E$, is
>
> $$
> n (n - 1) \cdots (n - p + 1) = \frac{n!}{(n - p)!} \quad \text{if } p \leq n, \qquad 0 \quad \text{if } p > n.
> $$
>
> 3. The number of **permutations** of $E$ (bijections from $E$ to $E$) is $n!$.
> 4. The number of **subsets with $p$ elements** ($p$-combinations) of $E$ is $\dbinom{n}{p}$.

**Combinatorial proofs.** We get $\sum_{p=0}^{n} \binom{n}{p} = 2^n$ by counting the subsets of $E$ according to their number of elements. **Pascal's rule** $\binom{n}{p} = \binom{n-1}{p-1} + \binom{n-1}{p}$ follows by fixing $a \in E$ and separating the $p$-element subsets that contain $a$ from those that do not. The [binomial theorem](/en/binomial-theorem-proof) follows by expanding $(a + b)^n$: the coefficient of $a^k b^{n-k}$ is the number of ways to choose the $k$ factors that give $a$.

**Choosing the right model.** Order matters and repetitions allowed: $p$-tuples, $n^p$. Order matters, no repetition: $p$-tuples of distinct elements. Order does not matter, no repetition: subsets, $\binom{n}{p}$.

Examples: the number of $5$-letter words over a $26$-letter alphabet is $26^5$; the number of podiums (gold, silver, bronze) among $10$ runners is $10 \times 9 \times 8 = 720$; the number of $5$-card hands from a $32$-card deck is $\binom{32}{5} = 201\,376$.

## Common mistakes

- Counting tuples when order does not matter: each subset is then counted $p!$ times.
- Forgetting repetitions or counting them twice: successive draws with replacement give $p$-tuples, without replacement $p$-tuples of distinct elements.
- Adding the cardinalities of two subsets that are not disjoint.
