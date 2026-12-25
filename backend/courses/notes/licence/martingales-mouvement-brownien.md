---
titre: Marches aléatoires, martingales et mouvement brownien
programmes: L3, M1, M2
ordre: 11
notion: marches-aleatoires
---

## Cadre et notations

On travaille sur un espace probabilisé $(\Omega, \mathcal{A}, P)$, muni d'une **filtration** $(\mathcal{F}_n)_{n \in \N}$ : une suite croissante de sous-tribus de $\mathcal{A}$. Une suite $(M_n)$ est **adaptée** si $M_n$ est $\mathcal{F}_n$-mesurable pour tout $n$. On note $n \wedge T = \min(n, T)$.

Le cours : [Variables aléatoires discrètes](/rappels/variables-aleatoires-discretes) et [Lois à densité et théorèmes limites](/rappels/probabilites-densite-convergences).

## Espérance conditionnelle

Soit $X$ intégrable et $\mathcal{G}$ une sous-tribu de $\mathcal{A}$. Il existe une variable $\mathcal{G}$-mesurable et intégrable, unique presque sûrement, notée $E(X \mid \mathcal{G})$, telle que $E\big(E(X \mid \mathcal{G}) \mathbf{1}_A\big) = E(X \mathbf{1}_A)$ pour tout $A \in \mathcal{G}$.

- Si $Y$ est $\mathcal{G}$-mesurable et $XY$ intégrable, $E(XY \mid \mathcal{G}) = Y \, E(X \mid \mathcal{G})$.
- Si $X$ est indépendante de $\mathcal{G}$, $E(X \mid \mathcal{G}) = E(X)$.
- Si $\mathcal{H} \subset \mathcal{G}$, $E\big(E(X \mid \mathcal{G}) \mid \mathcal{H}\big) = E(X \mid \mathcal{H})$. En particulier, $E\big(E(X \mid \mathcal{G})\big) = E(X)$.
- Si $X \in L^2$, $E(X \mid \mathcal{G})$ est la projection orthogonale de $X$ sur $L^2(\Omega, \mathcal{G}, P)$.

## Marche aléatoire simple

Soient $(X_i)$ indépendantes, $P(X_i = 1) = p$, $P(X_i = -1) = 1 - p$ avec $0 < p < 1$, et $S_n = X_1 + \dots + X_n$.

- $P(S_{2n} = 0) = \displaystyle \binom{2n}{n} p^n (1 - p)^n$, équivalent à $\dfrac{1}{\sqrt{\pi n}}$ si $p = \dfrac{1}{2}$.
- La marche revient en $0$ presque sûrement si et seulement si $p = \dfrac{1}{2}$. Dans $\Z^d$, la marche symétrique est récurrente si et seulement si $d \leq 2$ (**théorème de Pólya**).

> **Proposition (ruine du joueur).** La marche part de $k \in \{0, \dots, N\}$. On pose $r = \dfrac{1 - p}{p}$. La probabilité d'atteindre $N$ avant $0$ est
>
> $$
> \frac{k}{N} \; \text{ si } p = \frac{1}{2}, \qquad \frac{1 - r^k}{1 - r^N} \; \text{ si } p \neq \frac{1}{2}.
> $$
>
> Si $p = \dfrac{1}{2}$, la durée moyenne de la partie est $k(N - k)$.

## Martingales

Une suite adaptée $(M_n)$ de variables intégrables est une **martingale** si $E(M_{n+1} \mid \mathcal{F}_n) = M_n$ pour tout $n$, une **sous-martingale** si $E(M_{n+1} \mid \mathcal{F}_n) \geq M_n$, une **surmartingale** si $E(M_{n+1} \mid \mathcal{F}_n) \leq M_n$.

**Exemples.** $E(X \mid \mathcal{F}_n)$ pour $X$ intégrable. Pour la marche simple : $r^{S_n}$, et si $p = \dfrac{1}{2}$, $S_n$ et $S_n^2 - n$.

Un **temps d'arrêt** est une variable $T$ à valeurs dans $\N \cup \{+\infty\}$ telle que $\{T \leq n\} \in \mathcal{F}_n$ pour tout $n$. Si $(M_n)$ est une martingale, $(M_{n \wedge T})$ en est une aussi.

> **Théorème (arrêt).** Soit $(M_n)$ une martingale et $T$ un temps d'arrêt. On a $E(M_T) = E(M_0)$ dans chacun des cas suivants :
>
> - $T$ est borné ;
> - $T$ est fini presque sûrement et $(M_{n \wedge T})$ est bornée par une constante ;
> - $E(T) < +\infty$ et les accroissements $|M_{n+1} - M_n|$ sont bornés par une constante.

> **Théorème (inégalités de Doob).** Soit $(M_n)$ une sous-martingale positive et $\lambda > 0$. Alors
>
> $$
> \lambda \, P\left( \max_{k \leq n} M_k \geq \lambda \right) \leq E(M_n), \qquad E\left( \max_{k \leq n} M_k^2 \right) \leq 4 \, E(M_n^2).
> $$

> **Théorème (convergence).** Une martingale bornée dans $L^1$ converge presque sûrement vers une variable intégrable. Si elle est bornée dans $L^2$, elle converge aussi dans $L^2$. Elle converge dans $L^1$ si et seulement si elle est uniformément intégrable.

## Mouvement brownien

Un **mouvement brownien** issu de $0$ est un processus $(B_t)_{t \geq 0}$ à trajectoires continues, à accroissements indépendants, tel que $B_0 = 0$ et $B_t - B_s$ suit la loi $\mathcal{N}(0, t - s)$ pour $0 \leq s < t$.

- $\operatorname{Cov}(B_s, B_t) = \min(s, t)$, et $\left( c^{-1/2} B_{ct} \right)_{t \geq 0}$ est un mouvement brownien pour tout $c > 0$.
- $B_t$, $B_t^2 - t$ et $\exp\left( \lambda B_t - \dfrac{\lambda^2 t}{2} \right)$, pour $\lambda \in \R$, sont des martingales.
- **Principe de réflexion.** Pour $a > 0$, $P\left( \displaystyle \sup_{s \leq t} B_s \geq a \right) = 2 P(B_t \geq a)$.
- Presque sûrement, les trajectoires ne sont dérivables en aucun point.

> **Théorème (formule d'Itô).** Si $f : \R \to \R$ est de classe $\mathcal{C}^2$, alors, presque sûrement, pour tout $t \geq 0$,
>
> $$
> f(B_t) = f(0) + \int_0^t f'(B_s) \, \mathrm{d}B_s + \frac{1}{2} \int_0^t f''(B_s) \, \mathrm{d}s.
> $$

**Isométrie d'Itô.** Si $H$ est progressivement mesurable et $E\left( \displaystyle \int_0^t H_s^2 \, \mathrm{d}s \right) < +\infty$, alors $E\left( \left( \displaystyle \int_0^t H_s \, \mathrm{d}B_s \right)^2 \right) = E\left( \displaystyle \int_0^t H_s^2 \, \mathrm{d}s \right)$.

## Exemples

- **Durée d'une partie équitable.** Soit $T$ le premier instant où la marche symétrique issue de $0$ atteint $-a$ ou $b$, avec $a, b \in \N^*$. L'arrêt appliqué à $S_n$ donne $P(S_T = b) = \dfrac{a}{a + b}$. Appliqué à $S_n^2 - n$, il donne $E(T) = E(S_T^2) = ab$.
- **Une intégrale stochastique.** Avec $f(x) = x^2$, la formule d'Itô donne $\displaystyle \int_0^t B_s \, \mathrm{d}B_s = \frac{B_t^2 - t}{2}$.

## Pièges fréquents

- Le théorème d'arrêt a des hypothèses. Pour la marche symétrique et $T$ le premier passage en $1$, $T$ est fini presque sûrement, mais $E(S_T) = 1 \neq E(S_0) = 0$.
- Une martingale bornée dans $L^1$ peut ne pas converger dans $L^1$. Si l'on double sa mise à pile et que l'on perd tout à face, la fortune $M_n$ vérifie $E(M_n) = M_0$ et tend vers $0$ presque sûrement.
- $E(X \mid \mathcal{G})$ est une **variable aléatoire**, pas un nombre.
