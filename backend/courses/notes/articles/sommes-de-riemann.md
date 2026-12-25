---
titre: Sommes de Riemann : démonstration, méthode et exercices corrigés
programmes: MPSI, MP2I, PCSI, L1
ordre: 5
notion: calcul-integral
statut: au-programme
titre_seo: Somme de Riemann : démonstration et exercices corrigés
description: Une somme de Riemann converge vers l'intégrale : preuve pour f lipschitzienne, continue, puis continue par morceaux, vitesse et exercices corrigés.
---

## Énoncé

Soient $a < b$ deux réels et $f : [a, b] \to \R$. Pour $n \geq 1$, on découpe $[a, b]$ en $n$ intervalles de même longueur $h = \dfrac{b - a}{n}$, par les points $x_k = a + kh$, $0 \leq k \leq n$. On pose

$$
S_n = \frac{b - a}{n} \sum_{k=0}^{n-1} f\left( a + k \, \frac{b - a}{n} \right), \qquad T_n = \frac{b - a}{n} \sum_{k=1}^{n} f\left( a + k \, \frac{b - a}{n} \right).
$$

> **Théorème (sommes de Riemann).** Si $f$ est **continue par morceaux** sur $[a, b]$, alors
>
> $$
> S_n \xrightarrow[n \to +\infty]{} \int_a^b f(t) \, dt \qquad \text{et} \qquad T_n \xrightarrow[n \to +\infty]{} \int_a^b f(t) \, dt.
> $$

Le cas le plus utile est celui du segment $[0, 1]$ :

$$
\frac{1}{n} \sum_{k=1}^{n} f\left( \frac{k}{n} \right) \xrightarrow[n \to +\infty]{} \int_0^1 f(t) \, dt.
$$

Le programme de MPSI et de MP2I (2021) contient le théorème pour $f$ continue par morceaux. La démonstration y est exigible pour $f$ **lipschitzienne** : c'est la première ci-dessous.

Rappel : $f$ est continue par morceaux s'il existe une subdivision $a = c_0 < c_1 < \dots < c_p = b$ telle que $f$ soit continue sur chaque $]c_{j-1}, c_j[$, avec des limites finies aux deux bouts.

## Idée

Le nombre $h f(x_k)$ est l'aire algébrique du rectangle de base $[x_k, x_{k+1}]$ et de hauteur $f(x_k)$. On compare, sur chaque petit intervalle, ce rectangle à l'intégrale de $f$ : l'erreur vient de l'écart entre $f(t)$ et $f(x_k)$ pour $t$ proche de $x_k$. Selon ce qu'on sait de $f$, on majore cet écart par $K(t - x_k)$ ($f$ lipschitzienne) ou par $\varepsilon$ (continuité uniforme).

## Démonstration

La relation de Chasles, et l'égalité $h f(x_k) = \int_{x_k}^{x_{k+1}} f(x_k) \, dt$, donnent dans tous les cas

$$
\int_a^b f(t) \, dt - S_n = \sum_{k=0}^{n-1} \int_{x_k}^{x_{k+1}} \big( f(t) - f(x_k) \big) \, dt. \qquad (1)
$$

De plus, $T_n - S_n = h \big( f(b) - f(a) \big)$ tend vers $0$. Il suffit donc de traiter $S_n$.

### Premier cas : f lipschitzienne

Supposons qu'il existe $K \geq 0$ tel que $\lvert f(x) - f(y) \rvert \leq K \lvert x - y \rvert$ pour tous $x, y \in [a, b]$. Pour $t \in [x_k, x_{k+1}]$, on a $\lvert f(t) - f(x_k) \rvert \leq K (t - x_k)$. Par l'inégalité triangulaire appliquée à (1),

$$
\left\lvert \int_a^b f(t) \, dt - S_n \right\rvert \leq \sum_{k=0}^{n-1} \int_{x_k}^{x_{k+1}} K (t - x_k) \, dt = n \cdot \frac{K h^2}{2} = \frac{K (b - a)^2}{2n}.
$$

Le majorant tend vers $0$, donc $S_n \to \int_a^b f$.

Ce cas contient celui des fonctions de classe $\mathcal{C}^1$ : $f'$ est bornée sur le segment $[a, b]$, et l'inégalité des accroissements finis permet de prendre $K = \max_{[a, b]} \lvert f' \rvert$.

### Deuxième cas : f continue

Soit $\varepsilon > 0$. La fonction $f$ est continue sur le segment $[a, b]$, donc uniformément continue ([théorème de Heine](/demonstrations/bornes-atteintes-et-theoreme-de-heine)) : il existe $\delta > 0$ tel que $\lvert f(x) - f(y) \rvert \leq \varepsilon$ dès que $x, y \in [a, b]$ vérifient $\lvert x - y \rvert \leq \delta$.

Pour $n \geq \dfrac{b - a}{\delta}$, on a $h \leq \delta$. Alors $\lvert f(t) - f(x_k) \rvert \leq \varepsilon$ pour tout $k$ et tout $t \in [x_k, x_{k+1}]$, et (1) donne

$$
\left\lvert \int_a^b f(t) \, dt - S_n \right\rvert \leq n \cdot \varepsilon h = \varepsilon (b - a).
$$

Comme $\varepsilon$ est arbitraire, $S_n \to \int_a^b f$.

### Cas général : f continue par morceaux

Soit $a = c_0 < c_1 < \dots < c_p = b$ une subdivision comme dans le rappel. La restriction de $f$ à chaque $]c_{j-1}, c_j[$ se prolonge en une fonction continue sur $[c_{j-1}, c_j]$, donc elle est uniformément continue et bornée. Ainsi $f$ est bornée sur $[a, b]$, disons $\lvert f \rvert \leq M$. Soit $\varepsilon > 0$ : en prenant le plus petit des $p$ nombres obtenus, on trouve $\delta > 0$ tel que $\lvert f(x) - f(y) \rvert \leq \varepsilon$ dès que $x$ et $y$ sont dans le **même** intervalle $]c_{j-1}, c_j[$ et $\lvert x - y \rvert \leq \delta$.

Prenons $n$ assez grand pour que $h \leq \delta$, et séparons les intervalles $[x_k, x_{k+1}]$ en deux familles.

- **Ceux qui ne contiennent aucun $c_j$.** Chacun est inclus dans un seul $]c_{j-1}, c_j[$, et sa contribution à (1) est au plus $\varepsilon h$ en valeur absolue. Il y en a au plus $n$.
- **Ceux qui contiennent un $c_j$.** Chaque $c_j$ est dans deux de ces intervalles au plus : il y en a au plus $2(p + 1)$. La contribution de chacun est au plus $2Mh$, car $\lvert f(t) - f(x_k) \rvert \leq 2M$.

Au total,

$$
\left\lvert \int_a^b f(t) \, dt - S_n \right\rvert \leq \varepsilon (b - a) + 4 (p + 1) M h.
$$

Le dernier terme tend vers $0$ quand $n \to +\infty$ : pour $n$ assez grand, il est au plus $\varepsilon$, et l'erreur est au plus $\varepsilon (b - a + 1)$. Donc $S_n \to \int_a^b f$.

## Vitesse de convergence

La majoration du premier cas est la meilleure possible : pour $f(x) = Kx$, l'erreur vaut exactement $\dfrac{K (b - a)^2}{2n}$. Pour une fonction de classe $\mathcal{C}^1$, on connaît même la limite de l'erreur multipliée par $n$.

> **Proposition.** Si $f$ est de classe $\mathcal{C}^1$ sur $[a, b]$, alors
>
> $$
> n \left( \int_a^b f(t) \, dt - S_n \right) \xrightarrow[n \to +\infty]{} \frac{b - a}{2} \big( f(b) - f(a) \big).
> $$

*Preuve.* Une intégration par parties, avec $t \mapsto t - x_{k+1}$ pour primitive de $1$, donne

$$
\int_{x_k}^{x_{k+1}} \big( f(t) - f(x_k) \big) \, dt = \int_{x_k}^{x_{k+1}} (x_{k+1} - t) f'(t) \, dt,
$$

car le terme entre crochets est nul aux deux bornes. Soit $\varepsilon > 0$. La fonction $f'$ est uniformément continue sur $[a, b]$ : pour $n$ assez grand, $\lvert f'(t) - f'(x_k) \rvert \leq \varepsilon$ pour tout $k$ et tout $t \in [x_k, x_{k+1}]$. Comme $\int_{x_k}^{x_{k+1}} (x_{k+1} - t) \, dt = \dfrac{h^2}{2}$, on obtient en sommant sur $k$

$$
\left\lvert \int_a^b f(t) \, dt - S_n - \frac{h^2}{2} \sum_{k=0}^{n-1} f'(x_k) \right\rvert \leq n \cdot \frac{\varepsilon h^2}{2}.
$$

On multiplie par $n$ : puisque $nh = b - a$,

$$
\left\lvert n \left( \int_a^b f(t) \, dt - S_n \right) - \frac{b - a}{2} \cdot h \sum_{k=0}^{n-1} f'(x_k) \right\rvert \leq \frac{\varepsilon (b - a)^2}{2}.
$$

Or $h \sum_{k=0}^{n-1} f'(x_k)$ est une somme de Riemann de la fonction continue $f'$ : elle tend vers $\int_a^b f'(t) \, dt = f(b) - f(a)$. D'où le résultat.

Pour les sommes $T_n$, l'égalité $T_n = S_n + h \big( f(b) - f(a) \big)$ donne la limite opposée.

Cette proposition ne figure pas dans la section « Sommes de Riemann » du programme de MPSI et de MP2I : dans une copie, il faut la redémontrer.

## Méthode : reconnaître une somme de Riemann

On cherche la limite d'une somme dont le nombre de termes grandit avec $n$.

1. **Mettre $\dfrac{1}{n}$ en facteur**, en sortant la plus grande puissance de $n$ de chaque terme, pour que $k$ n'apparaisse que dans $\dfrac{k}{n}$.
2. **Écrire le reste sous la forme $f\left( \dfrac{k}{n} \right)$**, avec une fonction $f$ qui ne dépend pas de $n$.
3. **Lire le segment** : si $k$ va de $1$ à $n$ (ou de $0$ à $n - 1$), c'est $[0, 1]$ ; si $k$ va de $1$ à $2n$, c'est $[0, 2]$.
4. **Vérifier que $f$ est continue** (ou continue par morceaux) sur ce segment, bornes comprises, puis calculer l'intégrale.

Ajouter ou retirer un terme, avec $\dfrac{k}{n}$ dans le segment, ne change pas la limite : $f$ est bornée, donc $\dfrac{1}{n} f\left( \dfrac{k}{n} \right)$ tend vers $0$. Pour un **produit** de termes strictement positifs, on passe d'abord au logarithme.

## Exercices corrigés

### Deux sommes classiques

*Déterminer les limites de $u_n = \displaystyle\sum_{k=1}^{n} \frac{1}{n + k}$ et de $v_n = \displaystyle\sum_{k=1}^{n} \frac{n}{n^2 + k^2}$.*

On met $\dfrac{1}{n}$ en facteur :

$$
u_n = \frac{1}{n} \sum_{k=1}^{n} \frac{1}{1 + \frac{k}{n}} \longrightarrow \int_0^1 \frac{dx}{1 + x} = \ln 2, \qquad v_n = \frac{1}{n} \sum_{k=1}^{n} \frac{1}{1 + \left( \frac{k}{n} \right)^2} \longrightarrow \int_0^1 \frac{dx}{1 + x^2} = \frac{\pi}{4}.
$$

Les fonctions $x \mapsto \dfrac{1}{1 + x}$ et $x \mapsto \dfrac{1}{1 + x^2}$ sont bien continues sur $[0, 1]$. La proposition précise la première limite : ici $u_n = T_n$, donc $n (\ln 2 - u_n) \to -\dfrac{1}{2} \left( \dfrac{1}{2} - 1 \right) = \dfrac{1}{4}$.

### Une somme de 2n termes

*Déterminer la limite de $w_n = \displaystyle\sum_{k=n+1}^{3n} \frac{1}{k}$.*

On pose $k = n + j$, avec $1 \leq j \leq 2n$ :

$$
w_n = \sum_{j=1}^{2n} \frac{1}{n + j} = \frac{1}{n} \sum_{j=1}^{2n} \frac{1}{1 + \frac{j}{n}}.
$$

C'est une somme de Riemann de $x \mapsto \dfrac{1}{1 + x}$ sur $[0, 2]$, découpé en $2n$ intervalles de longueur $\dfrac{1}{n}$. Donc $w_n \to \displaystyle\int_0^2 \frac{dx}{1 + x} = \ln 3$.

### Un produit

*Déterminer la limite de $p_n = \displaystyle\left( \prod_{k=1}^{n} \left( 1 + \frac{k^2}{n^2} \right) \right)^{1/n}$.*

Tous les facteurs sont strictement positifs, et

$$
\ln p_n = \frac{1}{n} \sum_{k=1}^{n} \ln\left( 1 + \left( \frac{k}{n} \right)^2 \right) \longrightarrow \int_0^1 \ln(1 + x^2) \, dx.
$$

Par parties,

$$
\int_0^1 \ln(1 + x^2) \, dx = \big[ x \ln(1 + x^2) \big]_0^1 - \int_0^1 \frac{2x^2}{1 + x^2} \, dx = \ln 2 - 2 \left( 1 - \frac{\pi}{4} \right) = \ln 2 - 2 + \frac{\pi}{2}.
$$

L'exponentielle est continue, donc $p_n \to 2 \, e^{\frac{\pi}{2} - 2}$.

Sur le même modèle, à chercher : [la limite de $\frac{1}{n} \left( \frac{(2n)!}{n!} \right)^{1/n}$](/exercices/239).

### Une somme de Riemann cachée

*Déterminer la limite de $s_n = \displaystyle\sum_{k=1}^{n} \sin\left( \frac{k}{n^2} \right)$.*

Le terme $\sin\left( \dfrac{k}{n^2} \right)$ n'est pas de la forme $\dfrac{1}{n} f\left( \dfrac{k}{n} \right)$. Mais $\dfrac{k}{n^2}$ est petit, et $\lvert \sin x - x \rvert \leq \dfrac{x^3}{6}$ pour $x \geq 0$. Comme $0 \leq \dfrac{k}{n^2} \leq \dfrac{1}{n}$,

$$
\left\lvert s_n - \sum_{k=1}^{n} \frac{k}{n^2} \right\rvert \leq n \cdot \frac{1}{6 n^3} = \frac{1}{6 n^2}.
$$

Or $\displaystyle\sum_{k=1}^{n} \frac{k}{n^2} = \frac{1}{n} \sum_{k=1}^{n} \frac{k}{n}$ tend vers $\displaystyle\int_0^1 x \, dx = \frac{1}{2}$. Donc $s_n \to \dfrac{1}{2}$.

## Pièges

- **Il manque le facteur $\frac{1}{n}$.** La somme $\displaystyle\sum_{k=1}^{n} \frac{1}{\sqrt{n + k}}$ vaut $\sqrt{n} \times \displaystyle\frac{1}{n} \sum_{k=1}^{n} \frac{1}{\sqrt{1 + \frac{k}{n}}}$. La somme de Riemann tend vers $\displaystyle\int_0^1 \frac{dx}{\sqrt{1 + x}} = 2(\sqrt{2} - 1)$ : la somme de départ tend vers $+\infty$, et elle est équivalente à $2(\sqrt{2} - 1) \sqrt{n}$.
- **La fonction dépend de $n$.** Dans $\displaystyle\sum_{k=1}^{n} \frac{n}{n^2 + k}$, mettre $\dfrac{1}{n}$ en facteur laisse $\dfrac{1}{1 + \frac{k}{n^2}}$, qui n'est pas une fonction fixe de $\dfrac{k}{n}$. Un encadrement suffit : la somme est comprise entre $\dfrac{n^2}{n^2 + n}$ et $\dfrac{n^2}{n^2 + 1}$, donc elle tend vers $1$.
- **La fonction n'est pas continue sur le segment fermé.** La somme $\displaystyle\frac{1}{n} \sum_{k=1}^{n} \ln \frac{k}{n}$ ne relève pas du théorème, car $\ln$ n'est pas bornée près de $0$. On compare à une intégrale : $\ln$ est croissante, donc
  $$\int_{\frac{k-1}{n}}^{\frac{k}{n}} \ln t \, dt \leq \frac{1}{n} \ln \frac{k}{n} \ (2 \leq k \leq n) \qquad \text{et} \qquad \frac{1}{n} \ln \frac{k}{n} \leq \int_{\frac{k}{n}}^{\frac{k+1}{n}} \ln t \, dt \ (1 \leq k \leq n - 1).$$
  Le terme $k = n$ est nul, le terme $k = 1$ vaut $-\dfrac{\ln n}{n}$, et $\displaystyle\int_{\frac{1}{n}}^{1} \ln t \, dt = -1 + \frac{1}{n} + \frac{\ln n}{n}$. En sommant,
  $$-1 + \frac{1}{n} \leq \frac{1}{n} \sum_{k=1}^{n} \ln \frac{k}{n} \leq -1 + \frac{1}{n} + \frac{\ln n}{n}.$$
  La limite est donc $-1$, c'est-à-dire $\dfrac{(n!)^{1/n}}{n} \to \dfrac{1}{e}$, ce que redonne la [formule de Stirling](/demonstrations/formule-de-stirling).

## Remarques

- **D'autres points que les extrémités.** Dans les trois cas, on peut remplacer $f(x_k)$ par $f(\xi_k)$, où $\xi_k$ est un point quelconque de $[x_k, x_{k+1}]$ : la limite est la même. Pour $f$ lipschitzienne, la majoration $\dfrac{K (b - a)^2}{2n}$ reste même valable, car $\displaystyle\int_{x_k}^{x_{k+1}} \lvert t - \xi_k \rvert \, dt = \frac{(\xi_k - x_k)^2 + (x_{k+1} - \xi_k)^2}{2} \leq \frac{h^2}{2}$.
- **Sans hypothèse sur $f$, la limite de $S_n$ ne dit rien.** Soit $f$ la fonction qui vaut $1$ sur $\Q$ et $0$ ailleurs, sur $[0, 1]$. Les points $\dfrac{k}{n}$ sont rationnels, donc $S_n = 1$ pour tout $n$. Avec les points $\dfrac{k}{n} + \dfrac{1}{n \sqrt{2}}$, irrationnels et situés dans les mêmes intervalles, toutes les sommes valent $0$. Cette fonction n'est pas continue par morceaux.
- **Ne pas confondre** avec les [séries de Riemann](/demonstrations/series-de-riemann) $\displaystyle\sum \frac{1}{k^\alpha}$. Dans la somme partielle $\displaystyle\sum_{k=1}^{n} \frac{1}{k^\alpha}$, le terme d'indice $k$ ne dépend pas de $n$ ; dans une somme de Riemann, il dépend en général de $k$ et de $n$.

Voir aussi : [Intégration sur un segment](/rappels/calcul-integral) et les [exercices de calcul intégral](/chapitres/calcul-integral).
