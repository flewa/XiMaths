CORRIGES = {
    r"Limite de $\sin(3x)/(2x)$ en 0": r"""
Pour $x \neq 0$, on fait apparaître le quotient $\dfrac{\sin u}{u}$ avec $u = 3x$ :

$$\frac{\sin(3x)}{2x} = \frac{3}{2} \cdot \frac{\sin(3x)}{3x}.$$

Quand $x \to 0$, on a $u = 3x \to 0$, et $\dfrac{\sin u}{u} \to 1$. Donc

$$\lim_{x \to 0} \frac{\sin(3x)}{2x} = \frac{3}{2}.$$

**D'où vient la limite $\frac{\sin u}{u} \to 1$ ?** C'est le taux d'accroissement de la fonction $\sin$ en $0$ : il tend vers $\sin'(0) = \cos 0 = 1$.

**Avec les équivalents.** $\sin(3x) \sim 3x$ en $0$, donc le quotient est équivalent à $\dfrac{3x}{2x} = \dfrac{3}{2}$.
""",
    "Somme des cubes des $n$ premiers entiers, par récurrence": r"""
Pour $n \geq 1$, on note $\mathcal{P}(n)$ l'égalité $\displaystyle\sum_{k=1}^{n} k^3 = \left(\frac{n(n+1)}{2}\right)^2$.

**Initialisation.** Pour $n = 1$, la somme vaut $1$ et $\left(\dfrac{1 \cdot 2}{2}\right)^2 = 1$. L'égalité $\mathcal{P}(1)$ est vraie.

**Hérédité.** Soit $n \geq 1$ tel que $\mathcal{P}(n)$ soit vraie. Alors

$$\sum_{k=1}^{n+1} k^3 = \left(\frac{n(n+1)}{2}\right)^2 + (n+1)^3 = \frac{(n+1)^2}{4} \left(n^2 + 4(n+1)\right).$$

Or $n^2 + 4n + 4 = (n+2)^2$. Donc

$$\sum_{k=1}^{n+1} k^3 = \frac{(n+1)^2 (n+2)^2}{4} = \left(\frac{(n+1)(n+2)}{2}\right)^2,$$

ce qui est exactement $\mathcal{P}(n+1)$.

**Conclusion.** Par récurrence, l'égalité est vraie pour tout entier $n \geq 1$.

**À remarquer.** Le membre de droite est le carré de $1 + 2 + \dots + n$.
""",
    r"$\Q$ n'est pas un $G_\delta$ de $\R$ (théorème de Baire)": r"""
On raisonne par l'absurde. On suppose que $\Q = \displaystyle\bigcap_{n \in \N} O_n$, où chaque $O_n$ est un ouvert de $\R$.

**Des ouverts denses.** Chaque $O_n$ contient $\Q$, donc il est dense dans $\R$.

**On retire un rationnel à chacun.** L'ensemble $\Q$ est dénombrable : on l'écrit $\Q = \{q_n : n \in \N\}$. On pose

$$U_n = O_n \setminus \{q_n\}.$$

- $U_n$ est ouvert, comme intersection des ouverts $O_n$ et $\R \setminus \{q_n\}$.
- $U_n$ est dense. En effet, si $J$ est un intervalle ouvert non vide, $O_n \cap J$ est un ouvert non vide de $\R$ : il est infini, donc il contient un point autre que $q_n$.

**La contradiction.** L'espace $\R$ est complet. D'après le théorème de Baire, $\displaystyle\bigcap_{n \in \N} U_n$ est dense dans $\R$, en particulier non vide. Or

$$\bigcap_{n \in \N} U_n = \left(\bigcap_{n \in \N} O_n\right) \setminus \{q_n : n \in \N\} = \Q \setminus \Q = \varnothing.$$

C'est absurde : $\Q$ n'est pas une intersection dénombrable d'ouverts.

**Remarque.** L'ensemble des irrationnels, lui, en est une : $\R \setminus \Q = \displaystyle\bigcap_{n \in \N} \left(\R \setminus \{q_n\}\right)$.
""",
    "Inverse d'une matrice par un polynôme annulateur": r"""
**1.** On isole $I_n$ dans l'égalité $A^2 - 3A + 2I_n = 0$ :

$$A (3I_n - A) = 2 I_n, \qquad \text{soit} \qquad A \cdot \frac{1}{2}(3I_n - A) = I_n.$$

La matrice $A$ est donc inversible, et

$$A^{-1} = \frac{1}{2}(3I_n - A).$$

**2.** Le polynôme $X^2 - 3X + 2 = (X - 1)(X - 2)$ annule $A$. Il est scindé à racines simples sur $\R$, donc $A$ est diagonalisable.

Les valeurs propres de $A$ sont racines de tout polynôme annulateur : elles sont parmi $1$ et $2$.

**Attention.** On ne peut pas dire que $1$ et $2$ sont toutes les deux valeurs propres. Les matrices $I_n$ et $2I_n$ vérifient l'équation et n'ont qu'une seule valeur propre.
""",
    "Équation différentielle $y' + 2y = 0$ avec condition initiale": r"""
C'est une équation linéaire homogène du premier ordre à coefficient constant. Ses solutions sur $\R$ sont les fonctions

$$y : x \mapsto C e^{-2x}, \qquad C \in \R.$$

La condition $y(0) = 3$ impose $C = 3$. L'unique solution du problème est donc

$$y(x) = 3 e^{-2x}, \qquad \text{et} \qquad y(1) = 3 e^{-2}.$$

**Pourquoi il n'y en a pas d'autre.** Si $y$ est une solution, la fonction $z : x \mapsto y(x) e^{2x}$ a pour dérivée

$$z'(x) = \big(y'(x) + 2y(x)\big) e^{2x} = 0.$$

Elle est donc constante sur $\R$, égale à $z(0) = y(0) = 3$.
""",
    "Moment d'ordre 2 d'une loi géométrique : calcul de $E(X^2)$": r"""
On pose $q = 1 - p = \frac{3}{4}$. L'idée est de calculer d'abord $E[X(X-1)]$ : le facteur $k(k-1)$ est celui que donne une dérivée seconde.

**Une série entière.** Pour $|x| < 1$, on dérive deux fois terme à terme $\displaystyle\sum_{k=0}^{+\infty} x^k = \frac{1}{1-x}$ :

$$\sum_{k=2}^{+\infty} k(k-1) x^{k-2} = \frac{2}{(1-x)^3}.$$

**Calcul de $E[X(X-1)]$.** Le théorème de transfert, avec des termes positifs, donne

$$E[X(X-1)] = \sum_{k=2}^{+\infty} k(k-1)\, p\, q^{k-1} = pq \cdot \frac{2}{(1-q)^3} = \frac{2q}{p^2},$$

car $1 - q = p$. Cette espérance est finie, donc $E[X^2]$ l'est aussi.

**Conclusion.** Comme $X^2 = X(X-1) + X$ et $E[X] = \dfrac{1}{p}$,

$$E[X^2] = \frac{2q}{p^2} + \frac{1}{p} = \frac{2 - p}{p^2}.$$

Pour $p = \frac{1}{4}$, on trouve $E[X^2] = 24 + 4 = 28$.
""",
    r"Intégrale de $x^2 \ln x$ sur $]0, 1]$": r"""
**Convergence.** La fonction $f : x \mapsto x^2 \ln x$ est continue sur $]0, 1]$. Par croissances comparées, $f(x) \to 0$ quand $x \to 0^+$ : elle se prolonge par continuité en $0$, donc l'intégrale converge.

**Calcul.** Soit $\varepsilon \in \, ]0, 1]$. On intègre par parties sur $[\varepsilon, 1]$, où les fonctions $x \mapsto \ln x$ et $x \mapsto \dfrac{x^3}{3}$ sont de classe $\mathcal{C}^1$ :

$$\int_\varepsilon^1 x^2 \ln x\,dx = \left[\frac{x^3}{3} \ln x\right]_\varepsilon^1 - \int_\varepsilon^1 \frac{x^2}{3}\,dx = -\frac{\varepsilon^3 \ln \varepsilon}{3} - \frac{1 - \varepsilon^3}{9}.$$

Quand $\varepsilon \to 0$, on a $\varepsilon^3 \ln \varepsilon \to 0$, et donc

$$\int_0^1 x^2 \ln x\,dx = -\frac{1}{9}.$$

**Vérification rapide.** Sur $]0, 1[$, $x^2 \ln x < 0$ : une valeur négative est bien attendue.
""",
    "Rayon de courbure au sommet d'une parabole": r"""
On paramètre la parabole par $M(t) = (t, t^2)$, pour $t \in \R$. Alors

$$M'(t) = (1, 2t), \qquad M''(t) = (0, 2).$$

Le vecteur $M'(t)$ n'est jamais nul : la courbe est régulière. Sa courbure est

$$\gamma(t) = \frac{\det(M'(t), M''(t))}{\|M'(t)\|^3} = \frac{2}{(1 + 4t^2)^{3/2}}.$$

Au sommet, $t = 0$ et $\gamma(0) = 2$. Le rayon de courbure est donc

$$R = \frac{1}{\gamma(0)} = \frac{1}{2}.$$

**Pour voir le résultat.** Le cercle osculateur au sommet a pour centre $\left(0, \frac{1}{2}\right)$ et pour rayon $\frac{1}{2}$. C'est au sommet que la parabole tourne le plus : $\gamma(t)$ est maximale en $t = 0$.
""",
    "Équation différentielle $y' + y = x e^{-x}$": r"""
**Équation homogène.** Les solutions de $y' + y = 0$ sur $\R$ sont les fonctions $x \mapsto C e^{-x}$, avec $C \in \R$.

**Solution particulière.** On fait varier la constante : on cherche $y(x) = C(x) e^{-x}$, avec $C$ dérivable. Alors

$$y'(x) + y(x) = C'(x) e^{-x},$$

et l'équation équivaut à $C'(x) = x$. On choisit $C(x) = \dfrac{x^2}{2}$.

**Solution générale.** Les solutions sur $\R$ sont les fonctions

$$y(x) = \left(\frac{x^2}{2} + C\right) e^{-x}, \qquad C \in \R.$$

**Condition initiale.** $y(0) = C = 1$. La solution cherchée est

$$y(x) = \left(\frac{x^2}{2} + 1\right) e^{-x}, \qquad \text{et} \qquad y(1) = \frac{3}{2e}.$$

**Pourquoi un $x^2$ ?** Le second membre contient $e^{-x}$, déjà solution de l'équation homogène : il faut monter d'un degré.
""",
}
