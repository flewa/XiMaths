---
title: Eisenstein's criterion: proof and examples
kind: article
french: critere-d-eisenstein
levels: Third year of university (L3)
description: Proof of Eisenstein's irreducibility criterion with Gauss's lemma, worked examples (cyclotomic polynomials, X⁴ + 1) and a counterexample for each hypothesis.
updated: 2026-12-28
---

## Statement

> **Theorem (Eisenstein's criterion).** Let $P = a_n X^n + a_{n-1} X^{n-1} + \dots + a_1 X + a_0$ be a polynomial with **integer** coefficients, of degree $n \geq 1$. Suppose there is a **prime** number $p$ such that
>
> 1. $p$ does not divide $a_n$;
> 2. $p$ divides $a_0, a_1, \dots, a_{n-1}$;
> 3. $p^2$ does not divide $a_0$.
>
> Then $P$ is irreducible in $\Q[X]$.

Recall that a polynomial of $\Q[X]$ of degree at least $1$ is **irreducible** in $\Q[X]$ if it is not the product of two polynomials of $\Q[X]$ of degree at least $1$.

For example, $X^5 - 6X + 3$ is irreducible in $\Q[X]$: take $p = 3$.

## Idea

Modulo $p$, the polynomial $P$ reduces to $\overline{a_n} X^n$. If $P$ factored, both factors would reduce to monomials, so both constant coefficients would be divisible by $p$. Their product $a_0$ would be divisible by $p^2$.

To reduce modulo $p$ we need factors with integer coefficients, while the statement is about $\Q[X]$: this is what Gauss's lemma provides.

## Proof

### Step 1: Gauss's lemma

> **Lemma (Gauss).** Let $P \in \Z[X]$ be nonzero. If $P = QR$ with $Q, R \in \Q[X]$, there are $Q_1, R_1 \in \Z[X]$, of the same degrees as $Q$ and $R$, such that $P = Q_1 R_1$.

The **content** $c(S)$ of a nonzero polynomial $S \in \Z[X]$ is the (positive) gcd of its coefficients. We say that $S$ is **primitive** if $c(S) = 1$.

*The product of two primitive polynomials is primitive.* Let $S$ and $T$ be primitive. If $ST$ were not, some prime $\ell$ would divide all its coefficients. Reducing modulo $\ell$, we would get $\overline{S} \, \overline{T} = 0$ in $(\Z/\ell\Z)[X]$. This ring is an integral domain, because $\Z/\ell\Z$ is a field, so $\overline{S} = 0$ or $\overline{T} = 0$. Then $\ell$ would divide all the coefficients of $S$, or all those of $T$, which is impossible.

*Proof of the lemma.* Put the coefficients of $Q$ over a common denominator, then factor out their gcd: $Q = \alpha Q_0$ with $\alpha \in \Q$, $\alpha > 0$, and $Q_0 \in \Z[X]$ primitive. Likewise, $R = \beta R_0$. Write $\alpha \beta = \dfrac{u}{v}$ with positive integers $u, v$. Then

$$
v P = u \, Q_0 R_0.
$$

Take contents. The left-hand side gives $v \, c(P)$; the right-hand side gives $u$, since $Q_0 R_0$ is primitive. So $\alpha \beta = \dfrac{u}{v} = c(P)$ is an integer, and $P = \big( c(P) \, Q_0 \big) R_0$ is the required factorization.

### Step 2: reduction modulo p

Suppose, for contradiction, that $P$ is not irreducible in $\Q[X]$. By Step 1, $P = QR$ with

$$
Q = b_q X^q + \dots + b_0 \in \Z[X], \qquad R = c_r X^r + \dots + c_0 \in \Z[X], \qquad q, r \geq 1, \quad q + r = n,
$$

where $b_q c_r = a_n$. Reduce modulo $p$. By hypothesis 2,

$$
\overline{Q} \, \overline{R} = \overline{a_n} \, X^n \qquad \text{in } (\Z/p\Z)[X],
$$

with $\overline{a_n} \neq 0$ by hypothesis 1. Since $p$ does not divide $b_q c_r$, it divides neither $b_q$ nor $c_r$: $\overline{Q}$ has degree $q$ and $\overline{R}$ has degree $r$.

The ring $(\Z/p\Z)[X]$ is a polynomial ring over a field, so factorization into irreducibles is unique there. The only divisors of $\overline{a_n} X^n$ are the $\lambda X^i$ with $\lambda \neq 0$ and $0 \leq i \leq n$. Hence

$$
\overline{Q} = \overline{b_q} \, X^q \qquad \text{and} \qquad \overline{R} = \overline{c_r} \, X^r.
$$

Since $q \geq 1$ and $r \geq 1$, the constant coefficients vanish modulo $p$: $p \mid b_0$ and $p \mid c_0$. Then $p^2 \mid b_0 c_0 = a_0$, which contradicts hypothesis 3. So $P$ is irreducible in $\Q[X]$.

### Another Step 2: coefficients only

Start from the same factorization $P = QR$ in $\Z[X]$. The prime $p$ divides $a_0 = b_0 c_0$ but $p^2$ does not, so $p$ divides exactly one of $b_0$ and $c_0$. Swapping $Q$ and $R$ if necessary, assume $p \mid b_0$ and $p \nmid c_0$.

Since $p \nmid a_n = b_q c_r$, $p$ does not divide $b_q$. Let $i$ be the smallest index with $p \nmid b_i$: then $1 \leq i \leq q < n$. With the convention $c_j = 0$ for $j > r$,

$$
a_i = b_i c_0 + b_{i-1} c_1 + \dots + b_0 c_i.
$$

Every term except the first is divisible by $p$, and $p \nmid b_i c_0$. So $p \nmid a_i$ with $i < n$, which contradicts hypothesis 2.

## How to use it

1. **Clear denominators**: multiplying $P$ by a nonzero rational number does not change its irreducibility in $\Q[X]$.
2. **Look for $p$ among the prime factors of $a_0$** that appear with exponent $1$, then check hypotheses 1 and 2.
3. **If no $p$ works, shift**: try $P(X + a)$ with $a \in \Z$, often $a = 1$ or $a = -1$. If $P = QR$, then $P(X + a) = Q(X + a) R(X + a)$ with the same degrees. So $P$ is irreducible if and only if $P(X + a)$ is.
4. **Or reverse the coefficients**: if $a_0 \neq 0$, $P$ is irreducible if and only if $X^n P\left( \dfrac{1}{X} \right) = a_0 X^n + a_1 X^{n-1} + \dots + a_n$ is. Indeed, if $P = QR$ with $\deg Q = q$ and $\deg R = r$, this polynomial is the product of $X^q Q\left( \dfrac{1}{X} \right)$ and $X^r R\left( \dfrac{1}{X} \right)$, of degrees $q$ and $r$ since $Q(0) R(0) = a_0 \neq 0$; and reversing twice gives back $P$. For example, $2X^3 + 4X + 1$ reverses to $X^3 + 4X^2 + 2$, and the criterion applies with $p = 2$.

## Worked examples

### Three direct applications

*Show that $A = X^4 - 10X^2 + 5X + 15$, $B = \dfrac{1}{3} X^3 - \dfrac{5}{2} X + \dfrac{5}{6}$ and $C = X^n - 12$, where $n \geq 1$, are irreducible in $\Q[X]$.*

- For $A$, take $p = 5$: it divides $15$, $5$, $-10$ and $0$ (the coefficient of $X^3$), it does not divide $1$, and $25 \nmid 15$. The prime $3$ does not work, since it does not divide $5$.
- For $B$, multiply by $6$: $6B = 2X^3 - 15X + 5$, and $p = 5$ works.
- For $C$, $p = 3$ works, since $9 \nmid 12$. With $p = 2$ the criterion says nothing, because $4 \mid 12$.

### Roots of primes and the degree of an extension

*Let $p$ be a prime and $n \geq 2$. Show that $\sqrt[n]{p}$ is irrational, and find the dimension of $\Q(\sqrt[n]{p})$ as a vector space over $\Q$.*

The criterion applies to $X^n - p$ with the prime $p$: this polynomial is irreducible in $\Q[X]$. If it had a rational root $s$, it would be divisible by $X - s$, hence reducible, since $n \geq 2$. So $\sqrt[n]{p}$ is irrational (for $n = p = 2$, this is the [irrationality of √2](/en/proof-that-sqrt-2-is-irrational)).

Moreover, $X^n - p$ is monic, irreducible and vanishes at $\sqrt[n]{p}$: it is its minimal polynomial over $\Q$. So $\Q(\sqrt[n]{p})$ has dimension $n$ over $\Q$, with basis $1, \sqrt[n]{p}, \dots, \sqrt[n]{p}^{\, n-1}$.

In particular, $\Q[X]$ contains irreducible polynomials of every degree $n \geq 1$, whereas those of $\R[X]$ have degree $1$ or $2$.

### Cyclotomic polynomials of prime index

*Let $p$ be a prime. Show that $\Phi_p = X^{p-1} + X^{p-2} + \dots + X + 1$ is irreducible in $\Q[X]$.*

The constant coefficient is $1$, so the criterion does not apply directly. Shift the variable. Since $(X - 1) \Phi_p = X^p - 1$, we have $X \, \Phi_p(X + 1) = (X + 1)^p - 1$, and the [binomial theorem](/en/binomial-theorem-proof) gives

$$
\Phi_p(X + 1) = \sum_{k=1}^{p} \binom{p}{k} X^{k-1} = X^{p-1} + p X^{p-2} + \dots + \binom{p}{2} X + p.
$$

- The leading coefficient is $1$.
- For $1 \leq k \leq p - 1$, $p$ divides $\dbinom{p}{k}$. Indeed, $k \dbinom{p}{k} = p \dbinom{p-1}{k-1}$ and $p$ is coprime to $k$.
- The constant coefficient is $p$, which $p^2$ does not divide.

So $\Phi_p(X + 1)$ is irreducible, and so is $\Phi_p$.

The index must be prime: $X^3 + X^2 + X + 1 = (X + 1)(X^2 + 1)$ is reducible.

### The polynomial X⁴ + 1

*Show that $P = X^4 + 1$ is irreducible in $\Q[X]$, but that its reduction modulo $\ell$ is reducible for every prime $\ell$.*

**Over $\Q$.** Shift: $P(X + 1) = X^4 + 4X^3 + 6X^2 + 4X + 2$, and the criterion applies with $p = 2$.

**Modulo $2$.** $X^4 + 1 = (X + 1)^4$.

**Modulo an odd prime $\ell$.** In the group $(\Z/\ell\Z)^\times$, the squares form a subgroup of index $2$, because the homomorphism $x \mapsto x^2$ has kernel $\{-1, 1\}$, of order $2$. So the product of two non-squares is a square. Hence at least one of $-1$, $2$ and $-2 = (-1) \times 2$ is a square.

- If $-1 = s^2$, then $X^4 + 1 = (X^2 - s)(X^2 + s)$.
- If $2 = s^2$, then $X^4 + 1 = (X^2 + 1)^2 - (sX)^2 = (X^2 + sX + 1)(X^2 - sX + 1)$.
- If $-2 = s^2$, then $X^4 + 1 = (X^2 - 1)^2 - (sX)^2 = (X^2 + sX - 1)(X^2 - sX - 1)$.

So a polynomial can be irreducible in $\Q[X]$ without being irreducible modulo any prime.

### The exponential series truncated at a prime order

*Let $p$ be a prime. Show that $E_p = \displaystyle\sum_{k=0}^{p} \frac{X^k}{k!}$ is irreducible in $\Q[X]$.*

Multiply by $p!$: $p! \, E_p = \displaystyle\sum_{k=0}^{p} \frac{p!}{k!} X^k$. The leading coefficient is $1$. For $0 \leq k \leq p - 1$, the integer $\dfrac{p!}{k!} = p (p-1) \cdots (k+1)$ is divisible by $p$. Finally, the constant coefficient is $p! = p \times (p-1)!$, and $p$ does not divide $(p-1)!$, a product of integers strictly between $0$ and $p$: $p^2$ does not divide $p!$. The criterion applies.

## Common mistakes

- **Every hypothesis matters.** The following polynomials are reducible in $\Q[X]$:
  - $X^2 - 4 = (X - 2)(X + 2)$: with $p = 2$, only the condition $p^2 \nmid a_0$ fails;
  - $X^2 + X - 2 = (X - 1)(X + 2)$: with $p = 2$, only the condition $p \mid a_1$ fails;
  - $2X^2 - 2 = 2(X - 1)(X + 1)$: with $p = 2$, only the condition $p \nmid a_n$ fails;
  - $X^2 - 4$ again: the integer $4$ divides $0$ and $-4$, it does not divide $1$, and $4^2 \nmid -4$. But $4$ is not prime.
- **The criterion is not necessary.** When it does not apply, nothing follows. Even shifts are not always enough: $X^2 + 4$ is irreducible in $\Q[X]$ (degree $2$, no real root), yet no $P(X + a) = X^2 + 2aX + a^2 + 4$ with $a \in \Z$ satisfies the hypotheses. Indeed, if $p$ divides $2a$ and $a^2 + 4$, either $p$ is odd, so $p \mid a$ and then $p \mid 4$, which is impossible; or $p = 2$, so $a$ is even and $4 \mid a^2 + 4$.
- **Irreducible in $\Q[X]$ does not mean irreducible in $\Z[X]$.** The criterion applies to $3X^2 - 6$ with $p = 2$. But $3X^2 - 6 = 3(X^2 - 2)$ is reducible in $\Z[X]$, where $3$ is not a unit. If moreover $P$ is primitive, for instance monic, it is also irreducible in $\Z[X]$.
- **"No root" is not enough** from degree $4$ on: $X^4 + 4 = (X^2 + 2X + 2)(X^2 - 2X + 2)$ has no real root.

## Remarks

- **In a unique factorization domain.** Let $A$ be a UFD, $K$ its field of fractions and $p$ an irreducible element of $A$. If $P \in A[X]$, of degree $n \geq 1$, satisfies the three hypotheses, it is irreducible in $K[X]$. Gauss's lemma is proved in the same way (contents are defined up to a unit, and one reduces modulo the prime ideal generated by an irreducible element $\ell$), and the second version of Step 2 is unchanged.
- **An example in two variables.** For every field $k$, the polynomial $Y^2 - X^3 + X$ is irreducible in $k[X, Y]$. View it as a polynomial in $Y$ with coefficients in $A = k[X]$: the irreducible element $X$ divides $-X^3 + X = -X(X^2 - 1)$, but $X^2$ does not. So the polynomial is irreducible in $k(X)[Y]$, and then in $k[X, Y]$ because it is monic in $Y$.
- **Some history.** Theodor Schönemann published a slightly more general criterion in 1846, in Crelle's journal, from which this one follows. Gotthold Eisenstein published his in the same journal in 1850. [David Cox](https://dacox.people.amherst.edu/normat.pdf) tells the story.

See also: [Groups, rings and fields](/en/groups-rings-and-fields) and [Fundamental theorem of algebra: proof](/en/fundamental-theorem-of-algebra-proof).
