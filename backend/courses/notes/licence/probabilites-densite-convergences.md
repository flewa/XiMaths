---
titre: Probabilités : lois à densité et théorèmes limites
programmes: L2, L3
ordre: 4
notion: variables-a-densite
---

## Cadre et notations

Un **espace probabilisé** $(\Omega, \mathcal{A}, P)$ est un espace mesuré tel que $P(\Omega) = 1$. Une **variable aléatoire réelle** est une fonction mesurable $X : \Omega \to \R$ ; sa **loi** est la mesure $P_X(B) = P(X \in B)$, et sa **fonction de répartition** $F_X(x) = P(X \leq x)$ est croissante, continue à droite, de limites $0$ en $-\infty$ et $1$ en $+\infty$. Elle caractérise la loi.

## Lois à densité

$X$ a pour **densité** $f$ si $f \geq 0$, $\int_\R f = 1$ et $P(X \in B) = \int_B f(x) \, \mathrm{d}x$ pour tout borélien $B$. Alors $F_X$ est continue, $P(X = a) = 0$ pour tout $a$, et $F_X' = f$ aux points de continuité de $f$.

$$
\begin{array}{lll}
\text{loi} & \text{densité} & E(X), \ V(X) \\[0.8ex] \hline
\mathcal{U}([a, b]) & \frac{1}{b - a} \text{ sur } [a, b] & \frac{a + b}{2}, \ \frac{(b - a)^2}{12} \\[1.2ex]
\mathcal{E}(\lambda) & \lambda e^{-\lambda x} \text{ sur } [0, +\infty[ & \frac{1}{\lambda}, \ \frac{1}{\lambda^2} \\[1.2ex]
\mathcal{N}(m, \sigma^2) & \frac{1}{\sigma\sqrt{2\pi}} \exp\left(-\frac{(x - m)^2}{2\sigma^2}\right) & m, \ \sigma^2 \\[1.2ex]
\Gamma(a, \lambda) & \frac{\lambda^a}{\Gamma(a)} x^{a-1} e^{-\lambda x} \text{ sur } ]0, +\infty[ & \frac{a}{\lambda}, \ \frac{a}{\lambda^2} \\[1.2ex]
\text{Cauchy} & \frac{1}{\pi(1 + x^2)} & \text{pas d'espérance}
\end{array}
$$

La loi exponentielle est **sans mémoire** : $P(X > s + t \mid X > s) = P(X > t)$. Si $X \sim \mathcal{N}(m, \sigma^2)$, alors $\dfrac{X - m}{\sigma} \sim \mathcal{N}(0, 1)$, et $aX + b \sim \mathcal{N}(am + b, a^2\sigma^2)$ pour $a \neq 0$.

## Espérance et variance

$E(X) = \int_\Omega X \, \mathrm{d}P$ quand $X$ est intégrable. **Théorème de transfert** : si $X$ a pour densité $f$, alors $E(g(X)) = \int_\R g(x) f(x) \, \mathrm{d}x$ dès que cette intégrale converge absolument. La variance est $V(X) = E\big((X - E(X))^2\big) = E(X^2) - E(X)^2$.

> **Inégalités.** Si $X \geq 0$ et $a > 0$, $P(X \geq a) \leq \dfrac{E(X)}{a}$ (**Markov**). Si $X$ a une variance, $P\big(|X - E(X)| \geq \varepsilon\big) \leq \dfrac{V(X)}{\varepsilon^2}$ (**Bienaymé-Tchebychev**). Si $\varphi$ est convexe, $\varphi(E(X)) \leq E(\varphi(X))$ (**Jensen**).

## Indépendance et sommes

$X$ et $Y$ sont **indépendantes** si $P(X \in A, Y \in B) = P(X \in A) \, P(Y \in B)$ pour tous boréliens $A$, $B$. Alors $E(XY) = E(X) E(Y)$ et $V(X + Y) = V(X) + V(Y)$ quand ces quantités existent. Si $X$ et $Y$ indépendantes ont des densités $f$ et $g$, $X + Y$ a pour densité le **produit de convolution**

$$
(f * g)(t) = \int_{\R} f(x) \, g(t - x) \, \mathrm{d}x.
$$

Exemples : la somme de $n$ variables indépendantes de loi $\mathcal{E}(\lambda)$ suit $\Gamma(n, \lambda)$ ; si $X_i \sim \mathcal{N}(m_i, \sigma_i^2)$ sont indépendantes, $X_1 + X_2 \sim \mathcal{N}(m_1 + m_2, \sigma_1^2 + \sigma_2^2)$.

La **fonction caractéristique** $\varphi_X(t) = E\left(e^{itX}\right)$ caractérise la loi, et $\varphi_{X+Y} = \varphi_X \varphi_Y$ si $X$ et $Y$ sont indépendantes. Pour $\mathcal{N}(0, 1)$, $\varphi(t) = e^{-t^2/2}$.

## Modes de convergence

Soit $(X_n)$ et $X$ des variables aléatoires réelles.

- **Presque sûre** : $P(X_n \to X) = 1$.
- **En probabilité** : pour tout $\varepsilon > 0$, $P(|X_n - X| > \varepsilon) \to 0$.
- **Dans $L^p$** : $E(|X_n - X|^p) \to 0$.
- **En loi** : $F_{X_n}(x) \to F_X(x)$ en tout point de continuité de $F_X$ ; de façon équivalente, $E(h(X_n)) \to E(h(X))$ pour toute $h$ continue bornée, ou $\varphi_{X_n} \to \varphi_X$ point par point (théorème de Lévy).

Presque sûre $\implies$ en probabilité $\implies$ en loi, et $L^p$ $\implies$ en probabilité. Une suite qui converge en probabilité a une sous-suite qui converge presque sûrement.

> **Lemmes de Borel-Cantelli.** Soit $(A_n)$ des événements.
>
> 1. Si $\sum P(A_n) < +\infty$, presque sûrement seul un nombre fini des $A_n$ est réalisé.
> 2. Si les $A_n$ sont **indépendants** et $\sum P(A_n) = +\infty$, presque sûrement une infinité des $A_n$ sont réalisés.

## Théorèmes limites

Soit $(X_n)$ une suite de variables **indépendantes et de même loi**, et $\overline{X}_n = \dfrac{X_1 + \dots + X_n}{n}$.

> **Théorème (loi forte des grands nombres).** Si $E(|X_1|) < +\infty$, alors $\overline{X}_n \to E(X_1)$ presque sûrement.

La loi **faible** (convergence en probabilité) se démontre en une ligne par Bienaymé-Tchebychev quand $X_1$ a une variance.

> **Théorème central limite.** Si $X_1$ a une variance $\sigma^2 > 0$ et une espérance $m$, alors
>
> $$
> \sqrt{n} \, \frac{\overline{X}_n - m}{\sigma} \xrightarrow[n \to +\infty]{\text{loi}} \mathcal{N}(0, 1).
> $$

Pratique : pour $n$ grand, $P\left(\left|\overline{X}_n - m\right| \leq 1{,}96 \dfrac{\sigma}{\sqrt{n}}\right) \approx 0{,}95$, ce qui donne les intervalles de confiance.

## Pièges fréquents

- Une densité n'est pas une probabilité : elle peut dépasser $1$, et $P(X = a) = 0$ pour une variable à densité.
- La loi de Cauchy n'a pas d'espérance : la moyenne de $n$ variables de Cauchy indépendantes suit encore la loi de Cauchy, et la loi des grands nombres ne s'applique pas.
- Covariance nulle n'implique pas indépendance, sauf pour un **vecteur** gaussien.
- La convergence en loi ne dit rien des valeurs : si $X \sim \mathcal{N}(0, 1)$, la suite constante égale à $-X$ converge en loi vers $X$, mais pas en probabilité.
- Le second lemme de Borel-Cantelli exige l'indépendance.
