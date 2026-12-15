---
titre: Théorème de Rolle et égalité des accroissements finis
programmes: MPSI, MP2I, PCSI, PTSI, BCPST1, L1
statut: au-programme
ordre: 23
notion: derivation
---

## Énoncé

> **Théorème de Rolle.** Soit $a < b$ et $f : [a, b] \to \R$ continue sur $[a, b]$, dérivable sur $]a, b[$, telle que $f(a) = f(b)$. Alors il existe $c \in \, ]a, b[$ tel que $f'(c) = 0$.

> **Égalité des accroissements finis.** Soit $a < b$ et $f : [a, b] \to \R$ continue sur $[a, b]$ et dérivable sur $]a, b[$. Alors il existe $c \in \, ]a, b[$ tel que
>
> $$
> f(b) - f(a) = f'(c)(b - a).
> $$

Géométriquement : il existe un point où la tangente est parallèle à la corde qui joint les extrémités du graphe.

## Idée

Une fonction continue sur un segment atteint ses bornes ; si elle prend la même valeur aux deux bouts, l'un de ses extremums est atteint à l'intérieur, et la dérivée y est nulle. Pour les accroissements finis, on retranche à $f$ la fonction affine qui joint les extrémités, et on applique Rolle.

## Démonstration

### Lemme : extremum intérieur

Si $f$ est dérivable en un point $c$ intérieur à son intervalle de définition et y atteint un maximum local, alors $f'(c) = 0$.

En effet, pour $h \neq 0$ assez petit, $f(c + h) - f(c) \leq 0$, donc

$$
h > 0 : \ \frac{f(c + h) - f(c)}{h} \leq 0 \implies f'(c) \leq 0, \qquad h < 0 : \ \frac{f(c + h) - f(c)}{h} \geq 0 \implies f'(c) \geq 0.
$$

Donc $f'(c) = 0$. De même pour un minimum local.

### Théorème de Rolle

La fonction $f$ est continue sur le segment $[a, b]$ : elle y est bornée et atteint ses bornes

$$
m = \min_{[a, b]} f, \qquad M = \max_{[a, b]} f.
$$

- **Si $m = M$**, $f$ est constante, et $f'(c) = 0$ pour tout $c \in \, ]a, b[$.
- **Sinon**, $m < M$, et l'une au moins de ces deux valeurs est différente de $f(a) = f(b)$ ; disons $M$, l'autre cas étant analogue. Le maximum est alors atteint en un point $c \notin \{a, b\}$, donc $c \in \, ]a, b[$, et le lemme donne $f'(c) = 0$.

### Accroissements finis

On pose, pour $x \in [a, b]$,

$$
g(x) = f(x) - f(a) - \frac{f(b) - f(a)}{b - a} (x - a).
$$

- $g$ est continue sur $[a, b]$ et dérivable sur $]a, b[$ ;
- $g(a) = g(b) = 0$.

Par le théorème de Rolle, il existe $c \in \, ]a, b[$ tel que

$$
g'(c) = f'(c) - \frac{f(b) - f(a)}{b - a} = 0,
$$

ce qui est l'égalité annoncée.

## Remarques

- **Monotonie.** Sur un intervalle $I$, si $f' \geq 0$, alors $f$ est croissante : pour $x < y$ dans $I$, $f(y) - f(x) = f'(c)(y - x) \geq 0$. Si $f' = 0$ sur $I$, $f$ est constante.
- **Inégalité des accroissements finis.** Si $|f'| \leq M$ sur $I$, alors $|f(y) - f(x)| \leq M |y - x|$ : $f$ est $M$-lipschitzienne. Cette inégalité reste vraie pour une fonction à valeurs complexes ou vectorielles, alors que l'égalité devient fausse.
- **Le théorème de Rolle est faux pour les fonctions à valeurs complexes** : $t \mapsto e^{it}$ vaut $1$ en $0$ et en $2\pi$, mais sa dérivée $ie^{it}$ ne s'annule jamais.
- Les hypothèses comptent : $x \mapsto |x|$ sur $[-1, 1]$ prend la même valeur aux bouts, mais n'est pas dérivable en $0$, et sa dérivée ne s'annule pas.

Voir aussi : [Dérivation et convexité](/rappels/derivation) et [Formule de Taylor avec reste intégral et inégalité de Taylor-Lagrange](/demonstrations/formule-de-taylor-reste-integral).
