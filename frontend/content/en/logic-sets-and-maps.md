---
title: Logic, sets and maps
kind: sheet
french: raisonnement-ensembles
levels: First year of university (L1, MPSI)
description: First-year summary on proofs: quantifiers, contrapositive, contradiction, induction, sets, injective and surjective maps, equivalence relations.
updated: 2026-12-15
---

## Setting and notation

A **proposition** is a statement that is true or false. We write $\forall$ ("for all") and $\exists$ ("there exists") for the quantifiers; they are used to write precise statements, not to abbreviate a sentence. Throughout this sheet, $E$, $F$, $G$ are sets.

## Logic

**Negation.** The negation of "$\forall x \in E, \ P(x)$" is "$\exists x \in E, \ \text{not } P(x)$", and that of "$\exists x \in E, \ P(x)$" is "$\forall x \in E, \ \text{not } P(x)$". The negation of "$P$ and $Q$" is "not $P$ or not $Q$"; that of "$P$ or $Q$" is "not $P$ and not $Q$".

Example: "$f$ does not tend to $\ell$ at $a$" reads

$$
\exists \varepsilon > 0, \ \forall \delta > 0, \ \exists x \in I, \ |x - a| \leq \delta \ \text{and} \ |f(x) - \ell| > \varepsilon.
$$

**Implication.** "$P \implies Q$" is false only when $P$ is true and $Q$ false. Its **contrapositive** "not $Q \implies$ not $P$" is equivalent to it; its **converse** "$Q \implies P$" is not. The negation of "$P \implies Q$" is "$P$ and not $Q$". If $P \implies Q$, we say that $Q$ is a **necessary condition** for $P$ and that $P$ is a **sufficient condition** for $Q$; "$P \iff Q$" means that $P \implies Q$ and $Q \implies P$.

## Methods of proof

- **Proof by cases:** prove the result in each case of a list that covers them all (for instance $n$ even, $n$ odd).
- **Contrapositive:** to prove $P \implies Q$, prove not $Q \implies$ not $P$.
- **Contradiction:** assume the negation of the result and reach a contradiction (example: [the irrationality of $\sqrt{2}$](/en/proof-that-sqrt-2-is-irrational)).
- **Analysis-synthesis:** to find the objects that satisfy a property, the **analysis** assumes such an object exists and deduces its form (necessary conditions); the **synthesis** checks that the objects of that form work (sufficient conditions). Example: every function $f : \R \to \R$ can be written uniquely as the sum of an even function and an odd function, $f(x) = \frac{f(x) + f(-x)}{2} + \frac{f(x) - f(-x)}{2}$.

> **Theorem (induction).** Let $n_0 \in \N$ and $P(n)$ a proposition defined for $n \geq n_0$.
>
> 1. **Simple:** if $P(n_0)$ is true and $P(n) \implies P(n + 1)$ for every $n \geq n_0$, then $P(n)$ is true for every $n \geq n_0$.
> 2. **Two-step:** if $P(n_0)$ and $P(n_0 + 1)$ are true and $\big( P(n) \text{ and } P(n + 1) \big) \implies P(n + 2)$ for every $n \geq n_0$, then $P(n)$ is true for every $n \geq n_0$.
> 3. **Strong:** if $P(n_0)$ is true and, for every $n \geq n_0$, $\big( P(n_0), \dots, P(n) \big) \implies P(n + 1)$, then $P(n)$ is true for every $n \geq n_0$.

These principles rest on the fact that every nonempty subset of $\N$ has a smallest element.

## Sets

We write $A \subset E$ if every element of $A$ belongs to $E$; $A = B$ if and only if $A \subset B$ and $B \subset A$. For $A, B \subset E$: $A \cup B$, $A \cap B$, $A \setminus B = \{ x \in A : x \notin B \}$, and the **complement** $\overline{A} = E \setminus A$.

> **Proposition (De Morgan's laws).** For $A, B \subset E$: $\overline{A \cup B} = \overline{A} \cap \overline{B}$ and $\overline{A \cap B} = \overline{A} \cup \overline{B}$.

The **Cartesian product** $E_1 \times \dots \times E_n$ is the set of $n$-tuples $(x_1, \dots, x_n)$ with $x_i \in E_i$. The set of subsets of $E$ (its power set) is written $\mathcal{P}(E)$. A **partition** of $E$ is a family of nonempty, pairwise disjoint subsets whose union is $E$.

## Maps

A **map** $f : E \to F$ assigns to each element of $E$ a unique element of $F$. We write $\mathcal{F}(E, F)$ or $F^E$ for the set of these maps. The **indicator function** of $A \subset E$ is $\mathbf{1}_A : E \to \{0, 1\}$, equal to $1$ on $A$ and $0$ elsewhere.

For $A \subset E$ and $B \subset F$, the **image** is $f(A) = \{ f(x) : x \in A \}$ and the **preimage** is $f^{-1}(B) = \{ x \in E : f(x) \in B \}$. The preimage always exists, even if $f$ is not bijective.

> **Definition.** The map $f : E \to F$ is
>
> 1. **injective** if, for all $x, x' \in E$, $f(x) = f(x') \implies x = x'$;
> 2. **surjective** if every $y \in F$ has at least one preimage: $f(E) = F$;
> 3. **bijective** if it is injective and surjective: every $y \in F$ has a unique preimage, written $f^{-1}(y)$.

> **Proposition.** Let $f : E \to F$ and $g : F \to G$.
>
> 1. If $f$ and $g$ are injective (resp. surjective, bijective), so is $g \circ f$.
> 2. If $f$ and $g$ are bijective, $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$.
> 3. $f$ is bijective if and only if there is $h : F \to E$ with $h \circ f = \mathrm{id}_E$ and $f \circ h = \mathrm{id}_F$; then $h = f^{-1}$.

The **restriction** of $f$ to $A \subset E$ is $f_{|A} : A \to F$, $x \mapsto f(x)$.

## Relations

A binary relation $\mathcal{R}$ on $E$ is an **equivalence relation** if it is reflexive ($x \mathcal{R} x$), symmetric ($x \mathcal{R} y \implies y \mathcal{R} x$) and transitive ($x \mathcal{R} y$ and $y \mathcal{R} z \implies x \mathcal{R} z$). The **equivalence classes** $\{ y \in E : x \mathcal{R} y \}$ form a partition of $E$. Examples: congruence modulo $n$ on $\Z$ and congruence modulo $2\pi$ on $\R$, written $a \equiv b \pmod{n}$ and $a \equiv b \pmod{2\pi}$.

It is an **order relation** if it is reflexive, antisymmetric ($x \mathcal{R} y$ and $y \mathcal{R} x \implies x = y$) and transitive. The order is **total** if any two elements are comparable, **partial** otherwise: $\leq$ on $\R$ is total, inclusion on $\mathcal{P}(E)$ and divisibility on $\N$ are partial.

## Common mistakes

- Negating "$\forall \varepsilon > 0, \exists N$…" without swapping each quantifier: the negation starts with $\exists \varepsilon > 0$.
- Confusing the converse of an implication and its contrapositive.
- Forgetting the synthesis in an analysis-synthesis argument: the analysis only gives necessary conditions.
- Believing that the notation $f^{-1}(B)$ requires $f$ to be bijective: the preimage is always defined.
- Starting a two-step induction with a single base case.

See also: [Cantor's diagonal argument: ℝ is uncountable](/en/cantor-diagonal-argument-proof).
