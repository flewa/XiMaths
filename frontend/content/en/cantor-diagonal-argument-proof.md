---
title: Cantor's diagonal argument: ℝ is uncountable
kind: article
french: diagonale-de-cantor
levels: First and second year of university (L1, L2, MP)
description: Cantor's diagonal argument on an example, a complete proof that the real numbers are uncountable, a proof without decimals, and solved exercises.
updated: 2026-12-30
---

## Statement

A set is **countably infinite** if it is in bijection with $\N = \{0, 1, 2, \dots\}$, and **countable** if it is finite or countably infinite. A nonempty set is countable if and only if all its elements can be listed in a sequence $x_1, x_2, x_3, \dots$, possibly with repetitions.

> **Theorem (Cantor).** Let $(x_n)_{n \geq 1}$ be a sequence of elements of $[0, 1)$. There is a real number $x \in [0, 1)$ such that $x \neq x_n$ for every $n \geq 1$.
>
> Hence $[0, 1)$ is uncountable, and so is $\R$.

## Idea

A sequence of real numbers in $[0, 1)$ is a list of decimal expansions. For example:

$$
\begin{array}{l}
x_1 = 0.\boxed{5}\,1\,0\,5\,1 \dots \\
x_2 = 0.1\,\boxed{4}\,1\,5\,9 \dots \\
x_3 = 0.3\,3\,\boxed{3}\,3\,3 \dots \\
x_4 = 0.7\,1\,8\,\boxed{2}\,8 \dots \\
x_5 = 0.0\,0\,0\,0\,\boxed{0} \dots
\end{array}
$$

Read the diagonal, $5, 4, 3, 2, 0, \dots$, and change **every** digit: a $5$ becomes a $4$, any other digit becomes a $5$. This gives

$$
x = 0.4\,5\,5\,5\,5 \dots
$$

This number is not $x_1$, since their first decimals differ. It is not $x_2$, since their second decimals differ. And so on: $x$ is nowhere in the list.

One point needs care: two different decimal expansions can represent the same number, as in $0.4999\dots = 0.5$. Step 1 deals with it, and it explains the choice of the digits $4$ and $5$.

## Proof

### Step 1: when two expansions give the same number

> **Lemma.** Let $(a_k)_{k \geq 1}$ and $(b_k)_{k \geq 1}$ be two different sequences of digits in $\{0, 1, \dots, 9\}$ such that $\displaystyle\sum_{k=1}^{+\infty} \frac{a_k}{10^k} = \sum_{k=1}^{+\infty} \frac{b_k}{10^k}$. Then one of them consists only of $0$s from some index on, and the other only of $9$s.

*Proof.* Let $m$ be the smallest index with $a_m \neq b_m$. Swapping the sequences if necessary, assume $a_m < b_m$, so $b_m - a_m \geq 1$. Then

$$
0 = \sum_{k=1}^{+\infty} \frac{b_k - a_k}{10^k} = \frac{b_m - a_m}{10^m} + \sum_{k=m+1}^{+\infty} \frac{b_k - a_k}{10^k} \geq \frac{1}{10^m} - \sum_{k=m+1}^{+\infty} \frac{9}{10^k} = \frac{1}{10^m} - \frac{1}{10^m} = 0.
$$

So the inequality is an equality, and each term equals its lower bound: $b_k - a_k = -9$ for every $k > m$, that is, $b_k = 0$ and $a_k = 9$.

In particular, **a decimal expansion containing only $4$s and $5$s is the only expansion of the number it represents**.

### Step 2: the diagonal argument

Every real number in $[0, 1)$ has a decimal expansion. For each $n \geq 1$, choose one for $x_n$ (for instance the one that does not end in $9$s):

$$
x_n = \sum_{k=1}^{+\infty} \frac{d_{n,k}}{10^k}, \qquad d_{n,k} \in \{0, 1, \dots, 9\}.
$$

For every $n \geq 1$, set

$$
c_n = \begin{cases} 4 & \text{if } d_{n,n} = 5, \\ 5 & \text{if } d_{n,n} \neq 5, \end{cases}
\qquad \text{and} \qquad x = \sum_{k=1}^{+\infty} \frac{c_k}{10^k}.
$$

The digits $c_k$ lie between $4$ and $5$, so $\dfrac{4}{9} \leq x \leq \dfrac{5}{9}$, and $x \in [0, 1)$.

Let $n \geq 1$. If $x$ were equal to $x_n$, then $(c_k)_{k \geq 1}$ and $(d_{n,k})_{k \geq 1}$ would be two expansions of the same number. The first contains only $4$s and $5$s, so by Step 1 the two sequences would be equal. We would get $c_n = d_{n,n}$, which the choice of $c_n$ rules out. So $x \neq x_n$.

### Step 3: from [0, 1) to ℝ

If $[0, 1)$ were countable, some sequence would contain all its elements, which Step 2 forbids.

Now suppose that $\R$ is countable, and let $(y_n)_{n \geq 1}$ be a sequence containing all real numbers. Set $x_n = y_n$ if $y_n \in [0, 1)$, and $x_n = 0$ otherwise. The sequence $(x_n)$ takes its values in $[0, 1)$ and contains all its elements, which is again impossible. So $\R$ is uncountable.

## Another proof, without decimals

This proof only uses nested intervals. It shows directly that **every closed interval $[a, b]$ with $a < b$** is uncountable.

Let $(x_n)_{n \geq 1}$ be a sequence of real numbers. Set $I_0 = [a, b]$. We build by induction closed intervals $I_n$, of length $\dfrac{b - a}{3^n}$, such that $I_n \subset I_{n-1}$ and $x_n \notin I_n$. Once $I_{n-1}$ is built, cut it into three closed intervals of equal length. The left one and the right one are disjoint, so at least one of them does not contain $x_n$: take it as $I_n$ (the left one if both work).

The left endpoints of the $I_n$ form an increasing sequence, the right endpoints a decreasing one, and the length tends to $0$: by the [nested interval theorem](/en/monotone-convergence-theorem-sequences-proof), the two sequences have a common limit $x$, which belongs to every $I_n$. For every $n \geq 1$, $x \in I_n$ and $x_n \notin I_n$, so $x \neq x_n$. Thus $x$ is an element of $[a, b]$ that is not in the sequence.

## Cantor's theorem: a set and its power set

> **Theorem.** Let $E$ be a set. There is no surjection from $E$ onto the set $\mathcal{P}(E)$ of its subsets.

*Proof.* Let $f : E \to \mathcal{P}(E)$. Set $A = \{x \in E : x \notin f(x)\}$. Suppose that $A = f(a)$ with $a \in E$.

- If $a \in A$, then $a \notin f(a)$ by definition of $A$, that is, $a \notin A$: contradiction.
- If $a \notin A$, then $a \notin f(a)$, so $a \in A$ by definition of $A$: contradiction.

So $A$ has no preimage, and $f$ is not surjective.

This is the diagonal argument again. For $E = \N$, write on row $n$ the sequence of $0$s and $1$s whose term of index $k$ is $1$ if $k \in f(n)$, and $0$ otherwise. The set $A$ corresponds to the diagonal with $0$s and $1$s swapped.

In particular, **$\mathcal{P}(\N)$ is uncountable**, and so is the set $\{0, 1\}^{\N}$ of sequences of $0$s and $1$s.

## Solved exercises

We use two standard facts: a subset of a countable set is countable, and a countable union of countable sets is countable.

### Irrational numbers

*Show that $\R \setminus \Q$ is uncountable.*

$\Q$ is countable. If $\R \setminus \Q$ were countable, $\R = \Q \cup (\R \setminus \Q)$ would be countable too, as a union of two countable sets, which is false.

### Transcendental numbers exist

*A real number is algebraic if it is a root of a nonzero polynomial with rational coefficients, and transcendental otherwise. Show that there are transcendental real numbers.*

For each $n \in \N$, the set $\Q_n[X]$ of polynomials of degree at most $n$ is in bijection with $\Q^{n+1}$, hence countable. So the union $\Q[X]$ of the $\Q_n[X]$ is countable. Every nonzero polynomial has finitely many roots, so the set of real algebraic numbers is a countable union of finite sets: it is countable. Since $\R$ is not, there are transcendental real numbers, and they even form an uncountable set.

Written this way, the argument proves that they exist without exhibiting a single one. But applying Step 2 to an explicit list of the algebraic numbers in $[0, 1)$ would build one, digit by digit.

### Finite subsets of ℕ

*Show that the set of finite subsets of $\N$ is countable.*

To a finite subset $A$ of $\N$, associate the integer $\displaystyle\sum_{k \in A} 2^k$, which is $0$ for the empty set. Every natural number can be written in exactly one way as a sum of distinct powers of $2$ (its binary expansion), so this map is a bijection onto $\N$.

For example, $\{0, 1, 3\}$ gives $1 + 2 + 8 = 11$. So it is the **infinite** subsets of $\N$ that make $\mathcal{P}(\N)$ uncountable.

### The plane minus a countable set

*Let $D$ be a countable subset of $\R^2$. Show that $\R^2 \setminus D$ is path-connected.*

Let $A$ and $B$ be two points of $\R^2 \setminus D$. We look for a broken line from $A$ to $B$ that avoids $D$.

A point of $D$ lies on exactly one line through $A$, since $A \notin D$. So there are countably many lines through $A$ that meet $D$, and the slopes of the non-vertical ones form a countable set $S_A$. Define $S_B$ in the same way with the lines through $B$.

Since $\R$ is uncountable, we can choose a real number $s \notin S_A$, then a real number $t \notin S_B \cup \{s\}$. The line of slope $s$ through $A$ and the line of slope $t$ through $B$ are not parallel, so they meet at a point $C$. Neither line meets $D$, so the segments $[A, C]$ and $[C, B]$ join $A$ to $B$ in $\R^2 \setminus D$.

For example, $\R^2 \setminus \Q^2$ is path-connected, although $\Q^2$ is dense in $\R^2$.

## Common mistakes

- **Changing the digits carelessly.** Take the rule "subtract $1$ from the digit, and $0$ becomes $9$", with the sequence $x_1 = 0.5$ and $x_n = 0$ for $n \geq 2$. The diagonal is $5, 0, 0, 0, \dots$ and we get $0.4999\dots = 0.5 = x_1$: the number we built is in the list. Using only $4$s and $5$s avoids the expansions that end in $0$s or $9$s.
- **Thinking that the argument applies to $\Q$.** We can list the rational numbers of $[0, 1)$ and build $x$ in the same way. There is no contradiction: we have only proved that $x$ is not rational. For $[0, 1)$ the argument works because $x$ does belong to $[0, 1)$.
- **"Just add $x$ to the list."** The new sequence misses a number too. The theorem is about **all** sequences: none of them contains every real number of $[0, 1)$.
- **Confusing "dense" and "uncountable".** $\Q$ is [dense in $\R$](/en/density-of-rationals-in-reals-proof) and countable. The Cantor ternary set is uncountable, yet it is not dense in any nonempty open interval.
- **Thinking that every infinite set is uncountable.** $\N$, $\Z$, $\Q$ and $\N^2$ are infinite and countable.

## Remarks

- **All intervals.** An interval with at least two points contains some $[a, b]$ with $a < b$, so it is uncountable. Hence it contains irrational numbers, and even transcendental ones.
- **With the Baire category theorem.** $\R$ is uncountable, since otherwise it would be a countable union of singletons, which are closed with empty interior: see the [Baire category theorem](/en/baire-category-theorem-proof).
- **From subsets of $\N$ to real numbers.** The map sending $A \subset \N$ to $\displaystyle\sum_{k \in A} \frac{1}{10^{k+1}}$ is injective: these expansions contain only $0$s and $1$s, hence no $9$, and the lemma of Step 1 applies. Since $\mathcal{P}(\N)$ is uncountable, this shows again that $\R$ is.
- **Some history.** Georg Cantor published a first proof in 1874, in Crelle's journal: it does not use the diagonal. The diagonal argument dates from his paper of 1891. See his [biography](https://mathshistory.st-andrews.ac.uk/DSB/Cantor.pdf).

See also: [Logic, sets and maps](/en/logic-sets-and-maps) and [√2 is irrational: proofs](/en/proof-that-sqrt-2-is-irrational).
