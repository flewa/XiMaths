---
titre: Théorème de Darboux : deux démonstrations et exemples
programmes: MPSI, MP2I, L1
ordre: 4
notion: derivation
statut: hors-programme
titre_seo: Théorème de Darboux : deux démonstrations, exemples
description: Une dérivée vérifie la propriété des valeurs intermédiaires, même discontinue : deux preuves du théorème de Darboux, contre-exemples et exercices corrigés.
---

## Énoncé

> **Théorème de Darboux.** Soient $I$ un intervalle de $\R$ et $f : I \to \R$ une fonction **dérivable** sur $I$. Soient $a < b$ dans $I$. Pour tout réel $y$ strictement compris entre $f'(a)$ et $f'(b)$, il existe $c \in \, ]a, b[$ tel que $f'(c) = y$.

Forme équivalente : l'image par $f'$ de tout intervalle inclus dans $I$ est un intervalle.

Si $f$ est de classe $\mathcal{C}^1$, c'est le [théorème des valeurs intermédiaires](/demonstrations/theoreme-des-valeurs-intermediaires) appliqué à $f'$. Tout l'intérêt est qu'on ne suppose **pas** $f'$ continue.

Ce théorème ne figure pas dans le programme de MPSI et de MP2I (2021). Dans une copie, il faut donc le redémontrer, et la première preuve ci-dessous tient en quelques lignes.

## Idée

**Première preuve.** On se ramène à $y = 0$ en retranchant à $f$ la fonction $x \mapsto yx$. Il s'agit alors de trouver un point où la dérivée s'annule : on le cherche là où la fonction atteint son minimum, si la dérivée est négative en $a$ et positive en $b$ (ou son maximum, dans le cas contraire). Les signes de la dérivée aux deux bouts empêchent ce point d'être $a$ ou $b$.

**Seconde preuve.** Le nombre $f'(a)$ est une limite de pentes de cordes. Or la pente d'une corde varie continûment avec ses extrémités : on applique le théorème des valeurs intermédiaires aux pentes, puis l'égalité des accroissements finis change une pente en une valeur de $f'$.

## Démonstration

### Première preuve : par un minimum

Quitte à remplacer $f$ par $-f$ et $y$ par $-y$, on peut supposer $f'(a) < y < f'(b)$. On pose, pour $x \in [a, b]$,

$$
g(x) = f(x) - yx.
$$

La fonction $g$ est dérivable sur $[a, b]$, avec $g'(a) = f'(a) - y < 0$ et $g'(b) = f'(b) - y > 0$. Elle est donc continue sur le segment $[a, b]$, et elle y atteint son minimum en un point $c$ ([théorème des bornes atteintes](/demonstrations/bornes-atteintes-et-theoreme-de-heine)).

**Le minimum n'est pas atteint en $a$.** Quand $x \to a$ avec $x > a$, le quotient $\dfrac{g(x) - g(a)}{x - a}$ tend vers $g'(a) < 0$. Il est donc strictement négatif pour $x > a$ assez proche de $a$ ; comme $x - a > 0$, on a alors $g(x) < g(a)$. Donc $c \neq a$.

**Le minimum n'est pas atteint en $b$.** Quand $x \to b$ avec $x < b$, le quotient $\dfrac{g(x) - g(b)}{x - b}$ tend vers $g'(b) > 0$. Il est strictement positif pour $x < b$ assez proche de $b$ ; comme $x - b < 0$, on a alors $g(x) < g(b)$. Donc $c \neq b$.

Ainsi $c \in \, ]a, b[$ : la fonction $g$, dérivable en $c$, a un minimum en ce point intérieur, donc $g'(c) = 0$, c'est-à-dire $f'(c) = y$.

### Seconde preuve : par les pentes

On suppose encore $f'(a) < y < f'(b)$. Notons $p = \dfrac{f(b) - f(a)}{b - a}$ la pente de la corde entre $a$ et $b$, et posons, pour $x \in [a, b]$,

$$
\varphi(x) = \begin{cases} \dfrac{f(x) - f(a)}{x - a} & \text{si } x \neq a, \\ f'(a) & \text{si } x = a, \end{cases}
\qquad
\psi(x) = \begin{cases} \dfrac{f(b) - f(x)}{b - x} & \text{si } x \neq b, \\ f'(b) & \text{si } x = b. \end{cases}
$$

Ces deux fonctions sont continues sur $[a, b]$ : en $a$ pour $\varphi$ et en $b$ pour $\psi$, c'est la définition du nombre dérivé. De plus $\varphi(b) = \psi(a) = p$.

- **Si $y = p$**, l'égalité des accroissements finis donne directement $c \in \, ]a, b[$ tel que $f'(c) = p = y$.
- **Si $y < p$**, alors $\varphi(a) = f'(a) < y < p = \varphi(b)$. Le théorème des valeurs intermédiaires donne $x_0 \in \, ]a, b[$ tel que $\varphi(x_0) = y$. L'égalité des accroissements finis sur $[a, x_0]$ donne $c \in \, ]a, x_0[$ tel que $f'(c) = \varphi(x_0) = y$.
- **Si $y > p$**, alors $\psi(a) = p < y < f'(b) = \psi(b)$. De même, il existe $x_0 \in \, ]a, b[$ tel que $\psi(x_0) = y$, puis $c \in \, ]x_0, b[$ tel que $f'(c) = \psi(x_0) = y$.

### La forme « intervalle »

Soient $J \subset I$ un intervalle, et $u < v$ deux valeurs de $f'$ sur $J$, prises en deux points de $J$. Tout $y \in \, ]u, v[$ est, d'après le théorème, une valeur de $f'$ entre ces deux points, donc sur $J$. Ainsi $f'(J)$ contient tout réel situé entre deux de ses éléments : c'est un intervalle.

Réciproquement, supposons que l'image par $f'$ de tout intervalle inclus dans $I$ est un intervalle. Pour $a < b$ dans $I$ et $y$ strictement compris entre $f'(a)$ et $f'(b)$, le réel $y$ est dans $f'([a, b])$ : il existe $c \in [a, b]$ tel que $f'(c) = y$, et $c$ n'est ni $a$ ni $b$, puisque $y$ diffère de $f'(a)$ et de $f'(b)$.

## Conséquences

> **Corollaire 1.** Si $f$ est dérivable sur un intervalle $I$ et si $f'$ ne s'annule pas sur $I$, alors $f'$ garde un signe constant, et $f$ est strictement monotone sur $I$.

En effet, si $f'$ prenait une valeur strictement négative et une valeur strictement positive, elle prendrait aussi la valeur $0$. Donc $f' > 0$ sur $I$, ou $f' < 0$ sur $I$.

> **Corollaire 2 (pas de saut).** Soient $f$ dérivable sur un intervalle $I$ et $x_0 \in I$ qui n'est pas l'extrémité droite de $I$. Si $f'(x)$ a une limite $\ell$, finie ou infinie, quand $x \to x_0$ avec $x > x_0$, alors $\ell = f'(x_0)$. En particulier, $\ell$ est finie. L'énoncé symétrique vaut à gauche.

*Preuve.* Supposons $\ell > f'(x_0)$ (le cas $\ell < f'(x_0)$ s'en déduit en changeant $f$ en $-f$). Soit $y$ un réel tel que $f'(x_0) < y < \ell$. Par définition de la limite, il existe $b > x_0$ dans $I$ tel que $f'(x) > y$ pour tout $x \in \, ]x_0, b]$. Alors $f'(x_0) < y < f'(b)$, et le théorème de Darboux donne $c \in \, ]x_0, b[$ tel que $f'(c) = y$ : contradiction avec $f'(c) > y$.

Une dérivée peut donc être discontinue, mais jamais « par saut » : en un point de discontinuité, il y a au moins un côté où elle n'a pas de limite.

## Exemples et contre-exemples

- **Une dérivée discontinue.** Soit $f(x) = x^2 \sin \dfrac{1}{x}$ pour $x \neq 0$, et $f(0) = 0$. Comme $\left\lvert \dfrac{f(x)}{x} \right\rvert \leq \lvert x \rvert$, $f$ est dérivable en $0$ et $f'(0) = 0$. Pour $x \neq 0$,
  $$f'(x) = 2x \sin \frac{1}{x} - \cos \frac{1}{x}.$$
  Pour tout entier $n \geq 1$, $f'\left( \dfrac{1}{2n\pi} \right) = -1$ et $f'\left( \dfrac{1}{(2n + 1)\pi} \right) = 1$ : $f'$ n'a pas de limite en $0$. Sur chaque intervalle $]0, \delta[$, avec $\delta > 0$, $f'$ est continue et prend les valeurs $-1$ et $1$ : elle y prend toutes celles de $[-1, 1]$, par le théorème des valeurs intermédiaires. Le théorème de Darboux dit davantage : l'image d'un intervalle qui contient $0$, où $f'$ est discontinue, est encore un intervalle.
- **Des fonctions sans primitive.** La partie entière n'est la dérivée d'aucune fonction dérivable sur $\R$ : elle prend les valeurs $0$ et $1$, mais pas $\frac{1}{2}$. De même pour la fonction signe, ou pour la fonction qui vaut $1$ sur $\Q$ et $0$ ailleurs. C'est un usage courant du théorème.
- **Il faut un intervalle.** Sur $\R^*$, la fonction $x \mapsto \lvert x \rvert$ est dérivable, et sa dérivée ne prend que les valeurs $-1$ et $1$.
- **C'est faux pour les fonctions à valeurs complexes.** Pour $f(t) = e^{it}$, on a $f'(0) = i$ et $f'(\pi) = -i$. Le nombre $0$ est au milieu du segment qui joint ces deux valeurs, mais $\lvert f'(t) \rvert = 1$ pour tout $t$ : $f'$ ne s'annule jamais.

## Exercices corrigés

### Les fonctions dérivables dont la dérivée vaut 1 ou −1 en chaque point

*Trouver toutes les fonctions $f : \R \to \R$ dérivables telles que $f'(x)^2 = 1$ pour tout $x \in \R$.*

Pour chaque $x$, $f'(x) = 1$ ou $f'(x) = -1$, mais le signe pourrait dépendre de $x$. Comme $f'$ ne prend pas la valeur $0$, le corollaire 1 l'exclut : $f' = 1$ sur $\R$, ou $f' = -1$ sur $\R$. Donc $f(x) = x + C$ ou $f(x) = -x + C$, avec $C \in \R$. Ces fonctions conviennent.

### La réciproque est fausse

*Pour $\lambda \in \R$, soit $g_\lambda$ la fonction définie par $g_\lambda(x) = \cos \dfrac{1}{x}$ si $x \neq 0$, et $g_\lambda(0) = \lambda$. Pour quels $\lambda$ l'image par $g_\lambda$ de tout intervalle est-elle un intervalle ? Pour quels $\lambda$ la fonction $g_\lambda$ est-elle une dérivée ?*

**Les valeurs intermédiaires.** Sur un intervalle qui ne contient pas $0$, $g_\lambda$ est continue : l'image est un intervalle. Un intervalle $J$ qui contient $0$ et un autre point contient un intervalle $]0, \delta[$ ou $]{-\delta}, 0[$, sur lequel $\cos \frac{1}{x}$ prend toutes les valeurs de $[-1, 1]$. Donc $g_\lambda(J) = [-1, 1] \cup \{\lambda\}$, qui est un intervalle si et seulement si $\lambda \in [-1, 1]$. Enfin, si $J = \{0\}$, l'image est réduite à un point. La réponse à la première question est donc $\lambda \in [-1, 1]$.

**Le cas $\lambda = 0$.** Soit $k(x) = 2x \sin \dfrac{1}{x}$ pour $x \neq 0$, et $k(0) = 0$. Cette fonction est continue sur $\R$ : elle a une primitive $K$. Avec la fonction $f$ de l'exemple précédent, $K - f$ est dérivable, de dérivée $k - f'$, qui vaut $\cos \dfrac{1}{x}$ si $x \neq 0$ et $0$ en $0$. Donc $g_0$ est la dérivée de $G = K - f$.

**Le cas général.** Si $g_\lambda$ est la dérivée d'une fonction $H$, alors $H - G$ est dérivable sur $\R$, de dérivée $g_\lambda - g_0$, qui vaut $\lambda$ en $0$ et $0$ ailleurs. L'image de cette dérivée est $\{0, \lambda\}$, et c'est un intervalle d'après le théorème de Darboux : donc $\lambda = 0$. La réponse à la seconde question est donc : $g_\lambda$ est une dérivée si et seulement si $\lambda = 0$.

Ainsi, pour $\lambda \in [-1, 1]$ non nul, $g_\lambda$ vérifie la propriété des valeurs intermédiaires sans être une dérivée. Au passage, $g_1$ et $-g_0$ la vérifient toutes les deux, mais pas leur somme, qui vaut $1$ en $0$ et $0$ ailleurs : cette propriété ne passe pas aux sommes. Les dérivées, elles, s'ajoutent sans problème.

## Remarques

- **Erreur fréquente.** Écrire « $f'$ change de signe, donc elle s'annule d'après le théorème des valeurs intermédiaires » alors que $f$ est seulement dérivable. Le théorème des valeurs intermédiaires demande la continuité de $f'$ ; sans elle, il faut citer ou redémontrer Darboux.
- **Le lien avec le théorème des valeurs intermédiaires.** Une fonction continue sur un intervalle y a une primitive : c'est une dérivée. Le théorème de Darboux contient donc le théorème des valeurs intermédiaires comme cas particulier. Pour en tirer une preuve de ce dernier, il faut partir de la première démonstration : la seconde l'utilise.
- **Le lien avec le théorème de la limite de la dérivée.** Ce théorème, au programme de MPSI, dit que si $f$ est continue sur $I$, dérivable sur $I \setminus \{x_0\}$ et si $f'$ a une limite finie $\ell$ en $x_0$, alors $f$ est dérivable en $x_0$ et $f'(x_0) = \ell$. Il suppose seulement $f$ continue en $x_0$, ce qui est plus faible que dérivable. Appliqué à droite de $x_0$, il redonne le corollaire 2 quand $\ell$ est finie. Son extension au cas $\ell = \pm\infty$, elle aussi au programme, exclut une limite infinie quand $f$ est dérivable en $x_0$.
- **Le lien avec le théorème de Rolle.** La première preuve reprend l'idée de celle du [théorème de Rolle](/demonstrations/theoreme-de-rolle-et-accroissements-finis) : un extremum intérieur annule la dérivée.
- **Histoire.** Gaston Darboux publie ce résultat en 1875, dans son [Mémoire sur les fonctions discontinues](https://www.numdam.org/item/ASENS_1875_2_4__57_0/), pour montrer que la propriété des valeurs intermédiaires ne caractérise pas les fonctions continues. Sa preuve est la première ci-dessus, avec un maximum au lieu d'un minimum.

Voir aussi : [Dérivation et convexité](/rappels/derivation), [Limites et continuité](/rappels/limites-continuite) et les [exercices sur la dérivation](/chapitres/derivation).
