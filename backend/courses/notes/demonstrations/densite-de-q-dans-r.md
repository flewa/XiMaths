---
titre: Densité de ℚ et des irrationnels dans ℝ
programmes: MPSI, MP2I, PCSI, PTSI, L1
statut: au-programme
ordre: 34
notion: nombres-reels
---

## Énoncé

> **Théorème.** Entre deux réels distincts, il y a toujours un rationnel et un irrationnel : pour tous réels $x < y$, il existe $r \in \Q$ et $s \in \R \setminus \Q$ tels que $x < r < y$ et $x < s < y$.

De façon équivalente, tout réel est limite d'une suite de rationnels, et d'une suite d'irrationnels.

## Idée

On choisit un dénominateur $q$ assez grand pour que le pas $\dfrac{1}{q}$ soit plus petit que l'écart $y - x$ : l'un des points $\dfrac{p}{q}$ tombe alors forcément entre $x$ et $y$. Les deux outils sont la propriété d'Archimède et la partie entière.

## Démonstration

### Étape 1 : propriété d'Archimède

$$
\forall \varepsilon > 0, \quad \forall A \in \R, \quad \exists n \in \N, \quad n\varepsilon > A.
$$

Sinon, l'ensemble $\{n\varepsilon : n \in \N\}$ serait majoré ; soit $M$ sa borne supérieure. Alors $M - \varepsilon$ ne le majore pas :

$$
\exists n \in \N, \quad n\varepsilon > M - \varepsilon, \qquad \text{donc} \qquad (n + 1)\varepsilon > M,
$$

ce qui contredit la définition de $M$. C'est ici que sert l'existence de la borne supérieure dans $\R$.

### Étape 2 : un rationnel entre $x$ et $y$

Comme $y - x > 0$, la propriété d'Archimède donne un entier $q \geq 1$ tel que $q(y - x) > 1$. On pose

$$
p = \lfloor qx \rfloor + 1,
$$

où $\lfloor \cdot \rfloor$ est la partie entière. Par définition de la partie entière,

$$
p - 1 \leq qx < p, \qquad \text{donc} \qquad qx < p \leq qx + 1 < qx + q(y - x) = qy.
$$

En divisant par $q > 0$ :

$$
x < \frac{p}{q} < y,
$$

et $r = \dfrac{p}{q}$ est rationnel.

### Étape 3 : un irrationnel entre $x$ et $y$

L'étape 2, appliquée à $x - \sqrt{2} < y - \sqrt{2}$, donne un rationnel $r$ tel que

$$
x - \sqrt{2} < r < y - \sqrt{2}.
$$

Alors $s = r + \sqrt{2}$ vérifie $x < s < y$, et $s$ est irrationnel : sinon $\sqrt{2} = s - r$ serait rationnel, ce qui est faux.

### Étape 4 : suites

Pour $x \in \R$ et $n \geq 1$, on choisit un rationnel $r_n \in \left] x - \dfrac{1}{n}, x \right[$ : alors $r_n \to x$. De même avec des irrationnels.

Explicitement, la troncature décimale

$$
r_n = \frac{\lfloor 10^n x \rfloor}{10^n}
$$

est une suite de rationnels qui tend vers $x$, puisque $0 \leq x - r_n < 10^{-n}$.

## Remarques

- Chaque intervalle $]x, y[$ contient en fait une **infinité** de rationnels et d'irrationnels : il suffit de recommencer dans $]x, r[$.
- **Densité et continuité.** Deux fonctions continues sur $\R$ qui coïncident sur $\Q$ sont égales. C'est ainsi qu'on montre que les solutions continues de $f(x + y) = f(x) + f(y)$ sont les $x \mapsto ax$ : on trouve d'abord $f(r) = f(1) r$ pour $r \in \Q$, puis on conclut par densité.
- **Densité sans « taille ».** $\Q$ est dense dans $\R$ mais dénombrable, et de mesure nulle : on peut le recouvrir par des intervalles de longueur totale aussi petite qu'on veut. $\R \setminus \Q$ est dense aussi, et « beaucoup plus gros » : il n'est pas dénombrable.
- Plus généralement, un sous-groupe de $(\R, +)$ est soit de la forme $a\Z$, soit dense : voir la démonstration [Sous-groupes additifs de ℝ](/demonstrations/sous-groupes-additifs-de-r). Par exemple, $\Z + \sqrt{2}\Z$ est dense dans $\R$.
