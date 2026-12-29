---
titre: Statistique descriptive
programmes: BCPST1, ECG1, ECG2
ordre: 20
notion: statistique-descriptive
titre_seo: Statistiques descriptives : moyenne, variance, régression
description: Cours de statistiques descriptives (BCPST, ECG) : médiane, quartiles, variance, covariance, corrélation, droite des moindres carrés et pièges fréquents.
---

## Cadre et notations

On mesure un **caractère** quantitatif sur $n$ individus, avec $n \geq 1$. On obtient une **série statistique** $x = (x_1, \dots, x_n)$, où $x_i$ est la valeur relevée sur le $i$-ième individu : une même valeur peut donc apparaître plusieurs fois.

Si la série prend les valeurs distinctes $c_1 < \dots < c_p$, l'**effectif** $n_j$ de $c_j$ est le nombre d'individus $i$ tels que $x_i = c_j$, et sa **fréquence** est $f_j = \frac{n_j}{n}$. La fréquence cumulée de $c_j$ est $f_1 + \dots + f_j$ : c'est la proportion des individus dont la valeur est au plus $c_j$.

## Position : moyenne, médiane, quartiles

> **Définition.** La **moyenne** de la série $x$ est
>
> $$
> \overline{x} = \frac{1}{n} \sum_{i=1}^{n} x_i = \sum_{j=1}^{p} f_j \, c_j.
> $$
>
> On range les valeurs dans l'ordre croissant : $x_{(1)} \leq \dots \leq x_{(n)}$. La **médiane** est $x_{\left(\frac{n+1}{2}\right)}$ si $n$ est impair, et $\frac{1}{2} \left( x_{\left(\frac{n}{2}\right)} + x_{\left(\frac{n}{2} + 1\right)} \right)$ si $n$ est pair.
>
> Le **premier quartile** $Q_1$ est la plus petite valeur de la série telle qu'au moins $25\,\%$ des données lui soient inférieures ou égales. Le **troisième quartile** $Q_3$ se définit de même avec $75\,\%$.

Un **mode** est une valeur d'effectif maximal ; il peut y en avoir plusieurs. Les **déciles** se définissent comme les quartiles, avec $10\,\%$, $20\,\%$, …, $90\,\%$.

La moyenne dépend de toutes les valeurs, et une seule valeur extrême peut la déplacer beaucoup. La médiane ne dépend que des valeurs du milieu.

## Dispersion : variance et écart type

> **Définition.** La **variance** et l'**écart type** de la série $x$ sont
>
> $$
> s_x^2 = \frac{1}{n} \sum_{i=1}^{n} (x_i - \overline{x})^2 \qquad \text{et} \qquad s_x = \sqrt{s_x^2}.
> $$
>
> L'**étendue** est $x_{(n)} - x_{(1)}$, et l'**écart interquartile** $Q_3 - Q_1$.

La **boîte à moustaches** place sur un même axe $Q_1$, la médiane et $Q_3$ (la boîte), et les valeurs extrêmes (les moustaches).

> **Théorème (formule de Koenig-Huygens).**
>
> $$
> s_x^2 = \frac{1}{n} \sum_{i=1}^{n} x_i^2 - \overline{x}^2.
> $$

La variance est positive ; elle est nulle si et seulement si toutes les valeurs sont égales.

> **Proposition (transformation affine).** Soient $a$ et $b$ deux réels, et $y_i = a x_i + b$ pour tout $i$. Alors
>
> $$
> \overline{y} = a \overline{x} + b, \qquad s_y^2 = a^2 s_x^2, \qquad s_y = |a| \, s_x,
> $$
>
> et la médiane de $y$ est l'image de celle de $x$ par $t \mapsto at + b$.

> **Proposition.** Pour tout réel $m$,
>
> $$
> \frac{1}{n} \sum_{i=1}^{n} (x_i - m)^2 = s_x^2 + (\overline{x} - m)^2.
> $$
>
> La moyenne est donc le seul réel $m$ qui rend minimale la somme des carrés des écarts à $m$.

**Exemple.** Pour les huit notes $8, 9, 9, 10, 12, 13, 15, 20$ : $\overline{x} = \frac{96}{8} = 12$ ; la médiane est $\frac{10 + 12}{2} = 11$ ; $Q_1 = 9$ (deuxième valeur) et $Q_3 = 13$ (sixième valeur) ; $s_x^2 = \frac{1264}{8} - 12^2 = 14$, donc $s_x \approx 3{,}7$.

## Séries doubles : covariance et corrélation

On mesure deux caractères sur les mêmes $n$ individus. Les points de coordonnées $(x_i, y_i)$ forment un **nuage**, de **point moyen** $(\overline{x}, \overline{y})$.

> **Définition.** La **covariance** de $x$ et de $y$ est
>
> $$
> s_{xy} = \frac{1}{n} \sum_{i=1}^{n} (x_i - \overline{x})(y_i - \overline{y}) = \frac{1}{n} \sum_{i=1}^{n} x_i y_i - \overline{x} \, \overline{y}.
> $$
>
> Si $s_x \neq 0$ et $s_y \neq 0$, le **coefficient de corrélation linéaire** est $r_{xy} = \dfrac{s_{xy}}{s_x s_y}$.

La variance de la série $(x_i + y_i)$ est $s_x^2 + 2 s_{xy} + s_y^2$.

> **Théorème.** On suppose $s_x \neq 0$ et $s_y \neq 0$. Alors $-1 \leq r_{xy} \leq 1$, et $|r_{xy}| = 1$ si et seulement si tous les points $(x_i, y_i)$ sont sur une même droite.

L'encadrement vient de l'[inégalité de Cauchy-Schwarz](/demonstrations/inegalite-de-cauchy-schwarz), appliquée aux listes des écarts $x_i - \overline{x}$ et $y_i - \overline{y}$. Le coefficient $r_{xy}$ n'a pas d'unité : il ne change pas si l'on remplace $x$ par $ax + b$ avec $a > 0$, et il change de signe si $a < 0$.

## Droite des moindres carrés

On cherche la droite d'équation $y = ax + b$ la plus proche du nuage, c'est-à-dire celle qui rend minimale la moyenne des carrés des écarts verticaux.

> **Théorème (ajustement affine).** On suppose $s_x \neq 0$. La fonction
>
> $$
> (a, b) \mapsto \frac{1}{n} \sum_{i=1}^{n} (y_i - a x_i - b)^2
> $$
>
> atteint son minimum sur $\R^2$ en un unique couple :
>
> $$
> a = \frac{s_{xy}}{s_x^2}, \qquad b = \overline{y} - a \overline{x}.
> $$
>
> Si de plus $s_y \neq 0$, ce minimum vaut $s_y^2 (1 - r_{xy}^2)$.

La droite obtenue s'appelle la **droite de régression de $y$ en $x$** ; elle passe par le point moyen. Le nombre $r_{xy}^2$ est la part de la variance de $y$ que l'ajustement explique : plus il est proche de $1$, plus le nuage est proche de la droite.

**Exemple.** Pour $x = (0, 1, 2, 3, 4)$ et $y = (1, 3, 4, 6, 6)$ : $\overline{x} = 2$, $\overline{y} = 4$, $s_x^2 = 2$, $s_y^2 = 3{,}6$ et $s_{xy} = 2{,}6$. La droite de régression de $y$ en $x$ est $y = 1{,}3\,x + 1{,}4$, et $r_{xy} = \frac{2{,}6}{\sqrt{7{,}2}} \approx 0{,}97$.

**Se ramener à une droite.** Quand le nuage n'est pas rectiligne, un changement de variable peut le redresser :

- si l'on attend $y = C e^{kx}$ avec $C > 0$, alors $\ln y = kx + \ln C$ : on ajuste $\ln y$ en fonction de $x$ ;
- si l'on attend $y = C x^{\alpha}$ avec $C > 0$ et $x > 0$, alors $\ln y = \alpha \ln x + \ln C$ : on ajuste $\ln y$ en fonction de $\ln x$.

## Pièges fréquents

- Prendre la moyenne des moyennes de deux groupes : il faut les pondérer par les effectifs. La variance du tout n'est pas non plus la moyenne des variances.
- Lire le mauvais écart type sur la calculatrice : elle en affiche souvent deux, avec $\frac{1}{n}$ et avec $\frac{1}{n - 1}$. Ici, c'est $\frac{1}{n}$ ; l'autre sert à [estimer une variance à partir d'un échantillon](/rappels/statistiques).
- Conclure de $r_{xy} = 0$ qu'il n'y a aucun lien entre $x$ et $y$ : il n'y a pas de lien **affine**. À l'inverse, une corrélation forte ne prouve pas que l'un des caractères cause l'autre.
- Échanger les rôles de $x$ et de $y$ : la droite de régression de $x$ en $y$ n'est pas la même, sauf si les points sont alignés.
- Prolonger la droite loin des valeurs observées : rien ne dit que l'ajustement y reste bon.
