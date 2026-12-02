---
titre: Statistiques : estimation, intervalles de confiance et tests
programmes: L2, L3, ECG2, BCPST2
ordre: 7
notion: theoremes-limites
---

## Cadre et notations

On observe $x_1, \dots, x_n$, réalisations de variables $X_1, \dots, X_n$ **indépendantes et de même loi** $P_\theta$, qui dépend d'un paramètre inconnu $\theta$ : c'est un **échantillon** de taille $n$. On note $\overline{X}_n$ la **moyenne empirique** et $S_n^2$ la **variance empirique corrigée** :

$$
\overline{X}_n = \frac{1}{n} \sum_{i=1}^{n} X_i, \qquad S_n^2 = \frac{1}{n - 1} \sum_{i=1}^{n} \left(X_i - \overline{X}_n\right)^2.
$$

## Estimateurs

Un **estimateur** de $\theta$ est une variable $T_n = g(X_1, \dots, X_n)$ qui ne dépend pas de $\theta$.

- **Biais** : $b(T_n) = E(T_n) - \theta$ ; $T_n$ est **sans biais** si $b(T_n) = 0$.
- **Risque quadratique** : $E\big((T_n - \theta)^2\big) = V(T_n) + b(T_n)^2$.
- $T_n$ est **convergent** (ou consistant) s'il converge en probabilité vers $\theta$ ; c'est le cas dès que son risque quadratique tend vers $0$, par l'inégalité de Markov.

Si $E(X_1) = m$ et $V(X_1) = \sigma^2$ : $\overline{X}_n$ est un estimateur sans biais et convergent de $m$, de variance $\dfrac{\sigma^2}{n}$, et $S_n^2$ est un estimateur sans biais de $\sigma^2$. La version non corrigée, avec $\dfrac{1}{n}$, a un biais $-\dfrac{\sigma^2}{n}$.

## Deux méthodes d'estimation

- **Méthode des moments.** On écrit $E(X_1) = h(\theta)$ et on résout $\overline{X}_n = h(\hat\theta)$. Exemple : pour $\mathcal{E}(\lambda)$, $E(X_1) = \dfrac{1}{\lambda}$ donne $\hat\lambda = \dfrac{1}{\overline{X}_n}$.
- **Maximum de vraisemblance.** On maximise en $\theta$ la vraisemblance $L(\theta) = \prod_{i=1}^{n} p_\theta(x_i)$, où $p_\theta$ est la loi (discrète) ou la densité ; on maximise en pratique $\ln L$. Exemples : pour $\mathcal{B}(p)$, $\hat p = \overline{x}_n$ ; pour $\mathcal{N}(m, \sigma^2)$, $\hat m = \overline{x}_n$ et $\hat\sigma^2 = \dfrac{1}{n} \sum (x_i - \overline{x}_n)^2$ ; pour $\mathcal{U}([0, \theta])$, $\hat\theta = \max_i x_i$.

## Intervalles de confiance

Un **intervalle de confiance** de niveau $1 - \alpha$ est un intervalle $[A_n, B_n]$, dont les bornes sont calculées à partir de l'échantillon, tel que $P(A_n \leq \theta \leq B_n) \geq 1 - \alpha$. On note $u_\alpha$ le réel tel que $P(|Z| \leq u_\alpha) = 1 - \alpha$ pour $Z \sim \mathcal{N}(0, 1)$ : $u_{0{,}05} \approx 1{,}96$ et $u_{0{,}01} \approx 2{,}58$.

- **Moyenne d'une loi normale, $\sigma$ connu** : $\left[\overline{X}_n - u_\alpha \dfrac{\sigma}{\sqrt{n}}, \ \overline{X}_n + u_\alpha \dfrac{\sigma}{\sqrt{n}}\right]$, de niveau exactement $1 - \alpha$.
- **Moyenne, $\sigma$ inconnu, échantillon gaussien** : on remplace $\sigma$ par $S_n$ et $u_\alpha$ par le quantile de la loi de Student à $n - 1$ degrés de liberté.
- **Grand échantillon, loi quelconque** : par le théorème central limite, $\left[\overline{X}_n \pm u_\alpha \dfrac{S_n}{\sqrt{n}}\right]$ est de niveau **asymptotique** $1 - \alpha$.
- **Proportion** : pour $\mathcal{B}(p)$, $\left[\overline{X}_n \pm \dfrac{u_\alpha}{2\sqrt{n}}\right]$ est de niveau asymptotique au moins $1 - \alpha$, car $p(1 - p) \leq \dfrac{1}{4}$. Avec Bienaymé-Tchebychev, $\left[\overline{X}_n \pm \dfrac{1}{2\sqrt{n\alpha}}\right]$ est de niveau au moins $1 - \alpha$ pour tout $n$.

## Tests d'hypothèses

On teste une **hypothèse nulle** $H_0$ contre une **alternative** $H_1$ à l'aide d'une statistique $T$ et d'une **région de rejet** $W$ : on rejette $H_0$ si $T \in W$.

- **Erreur de première espèce** : rejeter $H_0$ alors qu'elle est vraie ; sa probabilité maximale est le **niveau** $\alpha$ du test, fixé à l'avance (souvent $5 \, \%$).
- **Erreur de seconde espèce** : conserver $H_0$ alors que $H_1$ est vraie ; $1 - P(\text{erreur de seconde espèce})$ est la **puissance**.
- La **p-valeur** est la probabilité, sous $H_0$, d'observer une statistique au moins aussi extrême que celle obtenue ; on rejette $H_0$ au niveau $\alpha$ si la p-valeur est inférieure à $\alpha$.

Exemple : une pièce est-elle équilibrée ? Sur $n = 400$ lancers, on obtient $220$ piles. Sous $H_0 : p = \dfrac{1}{2}$, $Z = \dfrac{\overline{X}_n - 1/2}{1/(2\sqrt{n})}$ suit presque la loi $\mathcal{N}(0, 1)$. Ici $Z = \dfrac{0{,}55 - 0{,}5}{0{,}025} = 2 > 1{,}96$ : on rejette $H_0$ au niveau $5 \, \%$.

**Test du $\chi^2$ d'adéquation.** Pour des effectifs observés $N_1, \dots, N_k$ et des probabilités théoriques $p_1, \dots, p_k$, la statistique $\displaystyle \sum_{j=1}^{k} \frac{(N_j - np_j)^2}{np_j}$ suit approximativement, sous $H_0$, la loi du $\chi^2$ à $k - 1$ degrés de liberté, quand les effectifs théoriques $np_j$ sont assez grands (au moins $5$).

## Pièges fréquents

- Un intervalle de confiance est **aléatoire**, pas le paramètre : « $\theta$ a $95 \, \%$ de chances d'être dans $[0{,}48 ; 0{,}53]$ » n'a pas de sens une fois l'échantillon observé.
- Ne pas rejeter $H_0$ ne prouve pas $H_0$ : le test peut simplement manquer de puissance.
- Diviser par $n - 1$, et non par $n$, pour estimer la variance sans biais.
- La largeur d'un intervalle de confiance décroît en $\dfrac{1}{\sqrt{n}}$ : pour la diviser par $2$, il faut quatre fois plus d'observations.
