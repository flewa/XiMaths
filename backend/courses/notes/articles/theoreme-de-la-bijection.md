---
titre: Théorème de la bijection : énoncé, rédaction, démonstration
programmes: MPSI, MP2I, PCSI, PTSI, L1
ordre: 8
notion: limites-continuite
statut: preuve-hors-programme
titre_seo: Théorème de la bijection : énoncé, rédaction et preuve
description: Une fonction continue et strictement monotone sur un intervalle est une bijection sur son image : énoncé, rédaction type, preuve, dérivée de la réciproque.
---

## Énoncé

Dans toute la page, $I$ est un intervalle de $\R$ non réduit à un point.

> **Théorème de la bijection.** Soit $f : I \to \R$ une fonction **continue** et **strictement monotone** sur $I$. Alors :
>
> 1. $J = f(I)$ est un intervalle ;
> 2. $f$ réalise une bijection de $I$ sur $J$ ;
> 3. la réciproque $f^{-1} : J \to I$ est strictement monotone, de même sens que $f$ ;
> 4. $f^{-1}$ est continue sur $J$.

L'intervalle $J$ se lit aux bornes de $I$. Si $f$ est strictement **croissante**, avec $a < b$ les bornes de $I$, réelles quand elles sont dans $I$, éventuellement infinies sinon :

- si $I = [a, b]$, alors $J = [f(a), f(b)]$ ;
- si $I = [a, b[$, alors $J = \left[ f(a), \lim_{b} f \right[$ ;
- si $I = \, ]a, b]$, alors $J = \left] \lim_{a} f, f(b) \right]$ ;
- si $I = \, ]a, b[$, alors $J = \left] \lim_{a} f, \lim_{b} f \right[$.

Ces limites existent, finies ou infinies, d'après le [théorème de la limite monotone](/articles/theoreme-de-la-limite-monotone). Si $f$ est strictement **décroissante**, les bornes s'échangent : par exemple, $f\big( [a, b[ \big) = \left] \lim_{b} f, f(a) \right]$.

L'énoncé est au programme de MPSI, MP2I, PCSI et PTSI (2021). Sa démonstration n'y est pas exigible.

## Rédaction

*Montrer que l'équation $x^3 + x - 1 = 0$ a une unique solution réelle, et qu'elle est dans $]0, 1[$.*

On pose $f(x) = x^3 + x - 1$ pour $x \in \R$.

- $f$ est **continue** sur l'**intervalle** $\R$, car c'est une fonction polynomiale.
- $f$ est dérivable et $f'(x) = 3x^2 + 1 > 0$ pour tout $x \in \R$, donc $f$ est **strictement croissante** sur $\R$.
- $\displaystyle\lim_{x \to -\infty} f(x) = -\infty$ et $\displaystyle\lim_{x \to +\infty} f(x) = +\infty$, donc $f(\R) = \R$.

D'après le théorème de la bijection, $f$ réalise une bijection de $\R$ sur $\R$. Comme $0 \in \R$, il existe un unique $\alpha \in \R$ tel que $f(\alpha) = 0$. Enfin $f(0) = -1 < 0 = f(\alpha) < 1 = f(1)$, et $f$ est strictement croissante, donc $0 < \alpha < 1$.

Trois points font la rédaction : la continuité, la **stricte** monotonie sur un **intervalle**, et l'appartenance de la valeur cherchée à $f(I)$.

## Idée de la preuve

Les deux premiers points sont courts. L'image est un intervalle à cause du théorème des valeurs intermédiaires, et la stricte monotonie donne l'injectivité.

La continuité de $f^{-1}$ demande plus de soin. Autour de $x_0$, on choisit deux points $x_0 - \varepsilon$ et $x_0 + \varepsilon$. Leurs images encadrent $y_0 = f(x_0)$ : entre ces deux images, $f^{-1}$ reste entre $x_0 - \varepsilon$ et $x_0 + \varepsilon$.

## Démonstration

Si $f$ est strictement décroissante, $g = -f$ est strictement croissante, $f(I)$ est l'opposé de $g(I)$ et $f^{-1}(y) = g^{-1}(-y)$ : le résultat pour $g$ donne celui pour $f$. On suppose donc $f$ strictement croissante.

### Étape 1 : l'image est un intervalle

Soient $y_1 < y_2$ dans $J$ et $y \in [y_1, y_2]$. On écrit $y_1 = f(x_1)$ et $y_2 = f(x_2)$, avec $x_1, x_2 \in I$. La fonction $f$ est continue sur le segment d'extrémités $x_1$ et $x_2$, inclus dans $I$. D'après le [théorème des valeurs intermédiaires](/demonstrations/theoreme-des-valeurs-intermediaires), elle y prend la valeur $y$, donc $y \in J$. Ainsi $J$ est un intervalle.

### Étape 2 : la bijection

Soient $x \neq x'$ dans $I$, par exemple $x < x'$. Alors $f(x) < f(x')$, donc $f(x) \neq f(x')$ : $f$ est injective. Par définition de $J = f(I)$, elle est surjective de $I$ sur $J$.

### Étape 3 : le sens de variation de la réciproque

Soient $y < y'$ dans $J$, et $x = f^{-1}(y)$, $x' = f^{-1}(y')$. Si l'on avait $x \geq x'$, la croissance de $f$ donnerait $y = f(x) \geq f(x') = y'$, ce qui est faux. Donc $x < x'$ : $f^{-1}$ est strictement croissante.

### Étape 4 : la continuité de la réciproque

Soient $y_0 \in J$, $x_0 = f^{-1}(y_0)$ et $\varepsilon > 0$.

**Si $x_0$ n'est pas une borne de $I$.** Quitte à diminuer $\varepsilon$, on suppose que $x_0 - \varepsilon$ et $x_0 + \varepsilon$ sont dans $I$. Comme $f$ est strictement croissante,

$$
f(x_0 - \varepsilon) < y_0 < f(x_0 + \varepsilon).
$$

On pose $\delta = \min\big( y_0 - f(x_0 - \varepsilon), \ f(x_0 + \varepsilon) - y_0 \big) > 0$. Soit $y \in J$ tel que $\lvert y - y_0 \rvert < \delta$. Alors $f(x_0 - \varepsilon) < y < f(x_0 + \varepsilon)$. On applique $f^{-1}$, strictement croissante d'après l'étape 3 :

$$
x_0 - \varepsilon < f^{-1}(y) < x_0 + \varepsilon,
$$

c'est-à-dire $\lvert f^{-1}(y) - f^{-1}(y_0) \rvert < \varepsilon$.

**Si $x_0$ est une borne de $I$.** Supposons que $x_0$ est le plus petit élément de $I$ ; l'autre cas est symétrique. Quitte à diminuer $\varepsilon$, on suppose $x_0 + \varepsilon \in I$, et on pose $\delta = f(x_0 + \varepsilon) - y_0 > 0$. Soit $y \in J$ tel que $\lvert y - y_0 \rvert < \delta$. Alors $y < f(x_0 + \varepsilon)$, donc $f^{-1}(y) < x_0 + \varepsilon$. Comme $f^{-1}(y) \in I$, on a aussi $f^{-1}(y) \geq x_0$. Donc $\lvert f^{-1}(y) - f^{-1}(y_0) \rvert < \varepsilon$.

Dans les deux cas, $f^{-1}$ est continue en $y_0$.

### Étape 5 : les bornes de l'image

Soit $b \in \R \cup \{+\infty\}$ la borne droite de $I$.

- **Si $b \in I$**, alors $f(x) \leq f(b)$ pour tout $x \in I$ : $f(b)$ est le plus grand élément de $J$.
- **Si $b \notin I$**, le théorème de la limite monotone donne $\displaystyle\lim_{x \to b} f(x) = \sup J$, dans $\R \cup \{+\infty\}$. Cette borne n'est pas atteinte : si l'on avait $f(c) = \sup J$ avec $c \in I$, on choisirait $d \in I$ tel que $c < d < b$, et $f(d) > \sup J$, ce qui est absurde.

On raisonne de même à gauche. Comme $J$ est un intervalle, ses bornes le déterminent, et on obtient les quatre cas annoncés.

## Dériver la réciproque

> **Proposition.** Sous les hypothèses du théorème, soit $a \in I$ où $f$ est dérivable, et $b = f(a)$. Si $f'(a) \neq 0$, alors $f^{-1}$ est dérivable en $b$, et
>
> $$
> (f^{-1})'(b) = \frac{1}{f'(a)} = \frac{1}{f'\big( f^{-1}(b) \big)}.
> $$

*Preuve.* Soit $y \in J$ avec $y \neq b$, et $x = f^{-1}(y)$. Par injectivité, $x \neq a$, et

$$
\frac{f^{-1}(y) - f^{-1}(b)}{y - b} = \frac{x - a}{f(x) - f(a)}.
$$

Quand $y \to b$, on a $x \to a$, parce que $f^{-1}$ est **continue** en $b$. Le quotient tend donc vers $\dfrac{1}{f'(a)}$.

Si $f'(a) = 0$, la réciproque n'est pas dérivable en $b$. Par exemple, $x \mapsto x^3$ est une bijection dérivable de $\R$ sur $\R$, mais sa réciproque, la racine cubique, n'est pas dérivable en $0$ : son graphe y a une tangente verticale.

## Une suite de solutions

*Pour $n \in \N$, montrer que l'équation $x + \ln x = n$ a une unique solution $x_n > 0$, puis que $x_n \sim n$.*

**Existence et unicité.** La fonction $f : x \mapsto x + \ln x$ est continue sur l'intervalle $]0, +\infty[$. Elle y est strictement croissante, comme somme de deux fonctions strictement croissantes. Sa limite est $-\infty$ en $0$ et $+\infty$ en $+\infty$. C'est donc une bijection de $]0, +\infty[$ sur $\R$, et $x_n = f^{-1}(n)$ convient, et lui seul.

**Limite.** La réciproque $f^{-1}$ est strictement croissante et a pour image $]0, +\infty[$, donc $\displaystyle\lim_{y \to +\infty} f^{-1}(y) = +\infty$. Ainsi $x_n \to +\infty$.

**Équivalent.** On divise l'égalité $x_n + \ln x_n = n$ par $x_n$ :

$$
\frac{n}{x_n} = 1 + \frac{\ln x_n}{x_n} \longrightarrow 1,
$$

par croissances comparées, puisque $x_n \to +\infty$. Donc $x_n \sim n$.

## Remarques

- **Il faut un intervalle.** Soit $f$ définie sur $[0, 1[ \, \cup \, [2, 3]$ par $f(x) = x$ si $x < 1$ et $f(x) = x - 1$ si $x \geq 2$. Elle est continue, strictement croissante, et c'est une bijection sur $[0, 2]$. Pourtant sa réciproque n'est pas continue en $1$ : elle y saute de $1$ à $2$.
- **Il faut la continuité.** Soit $f(x) = x$ si $x \leq 0$ et $f(x) = x + 1$ si $x > 0$. Elle est strictement croissante sur $\R$, mais son image $]{-\infty}, 0] \, \cup \, ]1, +\infty[$ n'est pas un intervalle : l'équation $f(x) = \frac{1}{2}$ n'a pas de solution.
- **« Croissante » ne suffit pas.** Une fonction constante sur un morceau de $I$ n'est pas injective.
- **La réciproque de l'énoncé.** Une fonction continue et injective sur un intervalle est strictement monotone : c'est l'objet d'un [exercice classique](/exercices/218). Pour une fonction continue sur un intervalle, « injective » et « strictement monotone » veulent donc dire la même chose.
- **En terminale**, on énonce seulement le cas d'une équation : si $f$ est continue et strictement monotone sur $[a, b]$, et si $k$ est compris entre $f(a)$ et $f(b)$, l'équation $f(x) = k$ a une unique solution dans $[a, b]$. On le cite comme un corollaire du théorème des valeurs intermédiaires.
- **Autres noms.** On dit aussi « théorème de la bijection monotone » ou « de la bijection continue ». Une bijection continue dont la réciproque est continue est dite bicontinue : c'est un **homéomorphisme**.
- **Le théorème définit des fonctions usuelles.** $\arcsin$ est la réciproque de $\sin$ restreinte à $\left[ -\frac{\pi}{2}, \frac{\pi}{2} \right]$, $\arccos$ celle de $\cos$ restreinte à $[0, \pi]$, $\arctan$ celle de $\tan$ restreinte à $\left] {-}\frac{\pi}{2}, \frac{\pi}{2} \right[$. La racine $n$-ième est la réciproque de $x \mapsto x^n$ sur $[0, +\infty[$.

Voir aussi : [Limites et continuité](/rappels/limites-continuite), [Fonctions usuelles](/rappels/fonctions-usuelles) et les [exercices sur la continuité](/chapitres/limites-continuite).
