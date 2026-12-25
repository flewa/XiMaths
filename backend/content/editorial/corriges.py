"""Corrigés des exercices de la rédaction les plus lus, par titre.

Ceux du lot 9 et des suivants sont écrits avec leur énoncé (clé « correction »). Un corrigé ne
s'affiche que si on l'ouvre ; une copie envoyée ensuite ne rapporte plus de points.
"""

CORRECTIONS = {
    r"Moment d'ordre 2 d'une loi géométrique : calcul de $E(X^2)$": r"""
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
    "Théorème de Banach-Steinhaus par le théorème de Baire": r"""
**1.** Pour $i \in I$, l'application $x \mapsto \|T_i(x)\|$ est continue sur $E$. L'ensemble

$$A_n = \bigcap_{i \in I} \{x \in E : \|T_i(x)\| \leq n\}$$

est donc une intersection de fermés : il est fermé.

Soit $x \in E$. Par hypothèse, $\sup_i \|T_i(x)\|$ est fini : il est majoré par un entier $n$, et $x \in A_n$. Ainsi $E = \displaystyle\bigcup_{n \in \N} A_n$.

L'espace $E$ est complet et non vide. D'après le théorème de Baire, une réunion dénombrable de fermés d'intérieur vide est d'intérieur vide. Comme la réunion des $A_n$ est $E$, l'un d'eux, noté $A_N$, est d'intérieur non vide.

**2.** Il existe $a \in E$ et $r > 0$ tels que la boule fermée de centre $a$ et de rayon $r$ soit incluse dans $A_N$.

Soit $x \in E$ avec $\|x\| \leq 1$. Les vecteurs $a$ et $a + rx$ sont dans $A_N$. Pour tout $i \in I$,

$$r \|T_i(x)\| = \|T_i(a + rx) - T_i(a)\| \leq \|T_i(a + rx)\| + \|T_i(a)\| \leq 2N.$$

Donc $\|T_i\| \leq \dfrac{2N}{r}$ pour tout $i$, et $\displaystyle\sup_{i \in I} \|T_i\| \leq \frac{2N}{r} < +\infty$.

**3.** *Linéarité.* Pour $x, y \in E$ et $\lambda$ scalaire, on passe à la limite dans $T_n(x + \lambda y) = T_n(x) + \lambda T_n(y)$ : on obtient $T(x + \lambda y) = T(x) + \lambda T(y)$.

*Continuité.* Pour tout $x \in E$, la suite $(T_n(x))$ converge, donc elle est bornée. La question 2 s'applique : $M = \displaystyle\sup_n \|T_n\|$ est fini. Alors, pour tous $x \in E$ et $n \in \N$,

$$\|T_n(x)\| \leq M \|x\|,$$

et, en faisant tendre $n$ vers l'infini, $\|T(x)\| \leq M\|x\|$. L'application linéaire $T$ est donc continue.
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
    r"Intégrale de $x^2 \ln x$ sur $]0, 1]$": r"""
**Convergence.** La fonction $f : x \mapsto x^2 \ln x$ est continue sur $]0, 1]$. Par croissances comparées, $f(x) \to 0$ quand $x \to 0^+$ : elle se prolonge par continuité en $0$, donc l'intégrale converge.

**Calcul.** Soit $\varepsilon \in \, ]0, 1]$. On intègre par parties sur $[\varepsilon, 1]$, où les fonctions $x \mapsto \ln x$ et $x \mapsto \dfrac{x^3}{3}$ sont de classe $\mathcal{C}^1$ :

$$\int_\varepsilon^1 x^2 \ln x\,dx = \left[\frac{x^3}{3} \ln x\right]_\varepsilon^1 - \int_\varepsilon^1 \frac{x^2}{3}\,dx = -\frac{\varepsilon^3 \ln \varepsilon}{3} - \frac{1 - \varepsilon^3}{9}.$$

Quand $\varepsilon \to 0$, on a $\varepsilon^3 \ln \varepsilon \to 0$, et donc

$$\int_0^1 x^2 \ln x\,dx = -\frac{1}{9}.$$

**Vérification rapide.** Sur $]0, 1[$, $x^2 \ln x < 0$ : une valeur négative est bien attendue.
""",
    r"Développement limité de $\arcsin x$ à l'ordre 5": r"""
**1.** Au voisinage de $0$, on a $(1 + u)^\alpha = 1 + \alpha u + \dfrac{\alpha(\alpha - 1)}{2} u^2 + o(u^2)$. Avec $\alpha = -\dfrac{1}{2}$ et $u = -x^2$, qui tend vers $0$ :

$$\frac{1}{\sqrt{1 - x^2}} = 1 + \frac{1}{2} x^2 + \frac{3}{8} x^4 + o(x^4).$$

En effet $\dfrac{\alpha(\alpha-1)}{2} = \dfrac{1}{2} \cdot \left(-\dfrac{1}{2}\right) \cdot \left(-\dfrac{3}{2}\right) = \dfrac{3}{8}$.

**2.** La fonction $\arcsin$ est dérivable sur $]-1, 1[$, et sa dérivée est $x \mapsto \dfrac{1}{\sqrt{1 - x^2}}$. Un développement limité de la dérivée s'intègre terme à terme, en ajoutant la valeur de la fonction en $0$. Comme $\arcsin 0 = 0$ :

$$\arcsin x = x + \frac{x^3}{6} + \frac{3}{40} x^5 + o(x^5).$$

**3.** Le coefficient de $x^5$ est $\dfrac{3}{40}$.

**À retenir.** On intègre un développement limité sans précaution, mais on ne le dérive pas en général : l'ordre des calculs compte.
""",
    r"Équation différentielle $y' + 2y = 0$ avec condition initiale": r"""
C'est une équation linéaire homogène du premier ordre à coefficient constant. Ses solutions sur $\R$ sont les fonctions

$$y : x \mapsto C e^{-2x}, \qquad C \in \R.$$

La condition $y(0) = 3$ impose $C = 3$. L'unique solution du problème est donc

$$y(x) = 3 e^{-2x}, \qquad \text{et} \qquad y(1) = 3 e^{-2}.$$

**Pourquoi il n'y en a pas d'autre.** Si $y$ est une solution, la fonction $z : x \mapsto y(x) e^{2x}$ a pour dérivée

$$z'(x) = \big(y'(x) + 2y(x)\big) e^{2x} = 0.$$

Elle est donc constante sur $\R$, égale à $z(0) = y(0) = 3$.
""",
    r"Point fixe d'une fonction continue de $[0, 1]$ dans lui-même": r"""
**Existence d'un point fixe.** On pose $g(x) = f(x) - x$ pour $x \in [0, 1]$. La fonction $g$ est continue, et comme $f$ est à valeurs dans $[0, 1]$ :

$$g(0) = f(0) \geq 0, \qquad g(1) = f(1) - 1 \leq 0.$$

D'après le théorème des valeurs intermédiaires, il existe $c \in [0, 1]$ tel que $g(c) = 0$, c'est-à-dire $f(c) = c$.

**Sur $[0, 1[$, le résultat est faux.** On prend

$$f : [0, 1[ \to [0, 1[, \qquad x \mapsto \frac{1 + x}{2}.$$

Elle est continue, et pour $x \in [0, 1[$ on a bien $\dfrac{1}{2} \leq f(x) < 1$. Mais $f(x) = x$ équivaut à $1 + x = 2x$, soit $x = 1$, qui n'est pas dans $[0, 1[$. Cette fonction n'a donc aucun point fixe.

**Où la preuve échoue.** Sans la borne $1$, on ne dispose plus d'un point où $g$ est négative ou nulle.
""",
    r"Extremums de $f(x, y) = x^3 + y^3 - 3xy$": r"""
**1.** La fonction $f$ est polynomiale, donc de classe $\mathcal{C}^2$ sur $\R^2$. Un point $(x, y)$ est critique si et seulement si

$$\frac{\partial f}{\partial x} = 3x^2 - 3y = 0 \qquad \text{et} \qquad \frac{\partial f}{\partial y} = 3y^2 - 3x = 0,$$

c'est-à-dire $y = x^2$ et $x = y^2$. Alors $x = x^4$, soit $x(x^3 - 1) = 0$, et $x \in \{0, 1\}$ puisque $x$ est réel. Les points critiques sont $(0, 0)$ et $(1, 1)$.

**2.** La matrice hessienne de $f$ est

$$H(x, y) = \begin{pmatrix} 6x & -3 \\ -3 & 6y \end{pmatrix}.$$

- En $(0, 0)$, $\det H = -9 < 0$ : c'est un point col, sans extremum.
- En $(1, 1)$, $\det H = 36 - 9 = 27 > 0$ et $\operatorname{tr} H = 12 > 0$ : les deux valeurs propres sont strictement positives, donc $f$ admet un minimum local strict.

Ce minimum local vaut $f(1, 1) = 1 + 1 - 3 = -1$.

**3.** Non. On a $f(x, 0) = x^3 \to -\infty$ quand $x \to -\infty$ : la fonction n'est pas minorée.
""",
    "Inégalité de Chernoff": r"""
Soit $t \in \R$. Comme $\lambda > 0$, la fonction $x \mapsto e^{\lambda x}$ est strictement croissante. On a donc l'égalité d'événements

$$\{X \geq t\} = \{e^{\lambda X} \geq e^{\lambda t}\}.$$

La variable $Y = e^{\lambda X}$ est positive et d'espérance finie, et le réel $a = e^{\lambda t}$ est strictement positif. L'inégalité de Markov donne

$$P(X \geq t) = P(Y \geq a) \leq \frac{E(Y)}{a} = e^{-\lambda t}\, E\left(e^{\lambda X}\right).$$

**Rappel de l'inégalité de Markov.** On a $a\, \mathbf{1}_{\{Y \geq a\}} \leq Y$, car $Y$ est positive. En prenant l'espérance, $a\, P(Y \geq a) \leq E(Y)$.

**Pour s'en servir.** La majoration est vraie pour tous les $\lambda > 0$ permis : on choisit ensuite celui qui la rend la plus petite,

$$P(X \geq t) \leq \inf_{\lambda} \, e^{-\lambda t}\, E\left(e^{\lambda X}\right).$$
""",
    r"Raccordement des solutions de $xy' - 2y = 0$ sur $\R$": r"""
**1.** Sur $]0, +\infty[$, l'équation équivaut à $y' = \dfrac{2}{x} y$. Une primitive de $x \mapsto \dfrac{2}{x}$ est $x \mapsto 2 \ln x$, et $e^{2 \ln x} = x^2$. Les solutions sont les fonctions $x \mapsto A x^2$, avec $A \in \R$.

Sur $]-\infty, 0[$, on fait de même avec $x \mapsto 2 \ln |x|$ : les solutions sont les fonctions $x \mapsto B x^2$, avec $B \in \R$.

**2.** *Analyse.* Soit $y$ une solution sur $\R$. D'après la question 1, il existe $A$ et $B$ tels que $y(x) = A x^2$ pour $x > 0$ et $y(x) = B x^2$ pour $x < 0$. L'équation prise en $x = 0$ donne $-2y(0) = 0$, soit $y(0) = 0$.

*Synthèse.* Soient $A, B \in \R$ et

$$y(x) = \begin{cases} A x^2 & \text{si } x \geq 0, \\ B x^2 & \text{si } x < 0. \end{cases}$$

Cette fonction est dérivable sur $\R^*$. En $0$, le taux d'accroissement $\dfrac{y(x) - y(0)}{x}$ vaut $Ax$ ou $Bx$ : il tend vers $0$, donc $y$ est dérivable en $0$ et $y'(0) = 0$. Elle vérifie l'équation pour $x \neq 0$ d'après la question 1, et en $0$ car $0 \cdot y'(0) - 2y(0) = 0$.

Les solutions sur $\R$ sont donc exactement ces fonctions, pour tous les couples $(A, B)$.

**3.** L'application qui envoie $(A, B)$ sur la solution correspondante est linéaire et bijective de $\R^2$ sur l'espace des solutions. Cet espace est donc de dimension $2$.

**Remarque.** Pour une équation $y' = a(x) y$ avec $a$ continue sur un intervalle, on trouverait la dimension $1$. Ici, le coefficient $x$ devant $y'$ s'annule en $0$, et les deux morceaux se choisissent librement.
""",
    r"Somme des $k \binom{n}{k}$": r"""
Pour $1 \leq k \leq n$, on a

$$k \binom{n}{k} = \frac{n!}{(k-1)!\,(n-k)!} = n \cdot \frac{(n-1)!}{(k-1)!\,\big((n-1) - (k-1)\big)!} = n \binom{n-1}{k-1}.$$

Le terme $k = 0$ est nul. En posant $j = k - 1$, puis avec la formule du binôme,

$$\sum_{k=0}^{n} k \binom{n}{k} = n \sum_{j=0}^{n-1} \binom{n-1}{j} = n\, 2^{n-1}.$$

**Autre méthode.** On dérive l'égalité $(1 + x)^n = \displaystyle\sum_{k=0}^{n} \binom{n}{k} x^k$ :

$$n (1 + x)^{n-1} = \sum_{k=1}^{n} k \binom{n}{k} x^{k-1}.$$

Pour $x = 1$, on retrouve $n\, 2^{n-1}$.
""",
    "Polynôme caractéristique d'une matrice compagnon": r"""
**1.** On montre par récurrence sur $n \geq 2$ que

$$\Delta_n(a_0, \dots, a_{n-1}) = \det(X I_n - C) = \begin{vmatrix} X & & & a_0 \\ -1 & \ddots & & \vdots \\ & \ddots & X & a_{n-2} \\ & & -1 & X + a_{n-1} \end{vmatrix}$$

est égal à $X^n + a_{n-1} X^{n-1} + \dots + a_1 X + a_0$.

*Initialisation.* Pour $n = 2$, $X(X + a_1) + a_0 = X^2 + a_1 X + a_0$.

*Hérédité.* Soit $n \geq 3$. On développe selon la première ligne, dont les seuls coefficients non nuls sont $X$ (colonne $1$) et $a_0$ (colonne $n$).

- Le mineur associé à $X$ est $\Delta_{n-1}(a_1, \dots, a_{n-1})$.
- Le mineur associé à $a_0$ est un déterminant triangulaire supérieur d'ordre $n - 1$ dont la diagonale est formée de $-1$ : il vaut $(-1)^{n-1}$.

Donc

$$\Delta_n = X\, \Delta_{n-1}(a_1, \dots, a_{n-1}) + (-1)^{n+1} (-1)^{n-1} a_0 = X \left(X^{n-1} + a_{n-1} X^{n-2} + \dots + a_1\right) + a_0 = P.$$

**2.** Soit $\lambda$ une valeur propre de $C$. Dans $C - \lambda I_n$, on supprime la première ligne et la dernière colonne. Il reste une matrice triangulaire supérieure d'ordre $n - 1$, avec des $1$ sur la diagonale : elle est inversible. Donc

$$\operatorname{rg}(C - \lambda I_n) \geq n - 1,$$

et $\dim \ker(C - \lambda I_n) \leq 1$. Comme $\lambda$ est valeur propre, cette dimension vaut exactement $1$.

**3.** La matrice $C$ est diagonalisable si et seulement si son polynôme caractéristique est scindé sur $\K$ et si la dimension de chaque sous-espace propre est égale à la multiplicité de la valeur propre.

D'après 1, le polynôme caractéristique est $P$. D'après 2, toutes ces dimensions valent $1$. La condition s'écrit donc : $P$ est scindé, et toutes ses racines sont de multiplicité $1$.
""",
    r"Limite de $\sin(3x)/(2x)$ en 0": r"""
Pour $x \neq 0$, on fait apparaître le quotient $\dfrac{\sin u}{u}$ avec $u = 3x$ :

$$\frac{\sin(3x)}{2x} = \frac{3}{2} \cdot \frac{\sin(3x)}{3x}.$$

Quand $x \to 0$, on a $u = 3x \to 0$, et $\dfrac{\sin u}{u} \to 1$. Donc

$$\lim_{x \to 0} \frac{\sin(3x)}{2x} = \frac{3}{2}.$$

**D'où vient la limite $\frac{\sin u}{u} \to 1$ ?** C'est le taux d'accroissement de la fonction $\sin$ en $0$ : il tend vers $\sin'(0) = \cos 0 = 1$.

**Avec les équivalents.** $\sin(3x) \sim 3x$ en $0$, donc le quotient est équivalent à $\dfrac{3x}{2x} = \dfrac{3}{2}$.
""",
    r"Équation différentielle $y' + 2xy = 2x$": r"""
**Équation homogène.** Une primitive de $x \mapsto 2x$ est $x \mapsto x^2$. Les solutions de $y' + 2xy = 0$ sur $\R$ sont les fonctions $x \mapsto C e^{-x^2}$, avec $C \in \R$.

**Solution particulière.** La fonction constante égale à $1$ convient : sa dérivée est nulle et $2x \cdot 1 = 2x$.

**Solution générale.** Les solutions sur $\R$ sont les fonctions

$$y(x) = 1 + C e^{-x^2}, \qquad C \in \R.$$

**Condition initiale.** $y(0) = 1 + C = 0$ donne $C = -1$. La solution cherchée est

$$y(x) = 1 - e^{-x^2}, \qquad \text{et} \qquad y(1) = 1 - \frac{1}{e}.$$

**Réflexe utile.** Avant de faire varier la constante, on cherche une solution évidente : ici, le second membre est exactement le coefficient de $y$.
""",
    "Distance entre deux droites non coplanaires de l'espace": r"""
**1.** On calcule $\overrightarrow{AB} = (-1, 1, 1)$ et

$$\vec{u} \wedge \vec{v} = (1, 1, 0) \wedge (0, 1, 1) = (1, -1, 1).$$

Alors $\det(\overrightarrow{AB}, \vec{u}, \vec{v}) = \overrightarrow{AB} \cdot (\vec{u} \wedge \vec{v}) = -1 - 1 + 1 = -1$. Ce déterminant n'est pas nul : les droites ne sont pas coplanaires.

**2.** On écrit $H_1 = (1 + s,\, s,\, 0)$ et $H_2 = (0,\, 1 + t,\, 1 + t)$, avec $s, t \in \R$. Alors

$$\overrightarrow{H_1 H_2} = (-1 - s,\ 1 + t - s,\ 1 + t).$$

Les conditions d'orthogonalité donnent

$$\overrightarrow{H_1 H_2} \cdot \vec{u} = t - 2s = 0 \qquad \text{et} \qquad \overrightarrow{H_1 H_2} \cdot \vec{v} = 2 + 2t - s = 0.$$

On remplace $t$ par $2s$ : $2 + 3s = 0$, d'où $s = -\dfrac{2}{3}$ et $t = -\dfrac{4}{3}$. Les points cherchés sont

$$H_1 = \left(\frac{1}{3}, -\frac{2}{3}, 0\right), \qquad H_2 = \left(0, -\frac{1}{3}, -\frac{1}{3}\right).$$

**3.** On trouve $\overrightarrow{H_1 H_2} = \left(-\dfrac{1}{3}, \dfrac{1}{3}, -\dfrac{1}{3}\right)$, de norme $\dfrac{\sqrt{3}}{3}$.

C'est bien la plus petite distance. Si $M_1 \in D_1$ et $M_2 \in D_2$, le vecteur $\overrightarrow{M_1 M_2} = \overrightarrow{M_1 H_1} + \overrightarrow{H_1 H_2} + \overrightarrow{H_2 M_2}$ est la somme de $\overrightarrow{H_1 H_2}$ et d'un vecteur $\vec{w}$ du plan engendré par $\vec{u}$ et $\vec{v}$, qui lui est orthogonal. Le théorème de Pythagore donne

$$M_1 M_2^2 = H_1 H_2^2 + \|\vec{w}\|^2 \geq H_1 H_2^2.$$

La distance entre $D_1$ et $D_2$ est donc $\dfrac{\sqrt{3}}{3}$.
""",
    r"Le polynôme dérivé d'un polynôme scindé sur $\R$ est scindé": r"""
On note $\alpha_1 < \dots < \alpha_r$ les racines réelles distinctes de $P$, et $m_1, \dots, m_r \geq 1$ leurs multiplicités. Comme $P$ est scindé sur $\R$,

$$m_1 + \dots + m_r = n.$$

On compte les racines réelles de $P'$, avec multiplicité.

**Les racines multiples de $P$.** Pour chaque $i$, $\alpha_i$ est racine de $P'$ de multiplicité $m_i - 1$ (ce n'est pas une racine si $m_i = 1$). Cela fait au total

$$\sum_{i=1}^{r} (m_i - 1) = n - r \text{ racines.}$$

**Les racines données par le théorème de Rolle.** Pour $1 \leq i \leq r - 1$, la fonction $P$ est dérivable sur $[\alpha_i, \alpha_{i+1}]$ et s'annule aux deux bornes. Il existe donc $\beta_i \in \, ]\alpha_i, \alpha_{i+1}[$ tel que $P'(\beta_i) = 0$. Ces $r - 1$ réels sont distincts entre eux, et distincts des $\alpha_i$.

**Conclusion.** On a trouvé au moins $(n - r) + (r - 1) = n - 1$ racines réelles de $P'$, comptées avec multiplicité. Or $P'$ est de degré $n - 1$ : il n'en a pas d'autre, et il est scindé sur $\R$.
""",
    "L'adhérence d'un sous-espace vectoriel ; un hyperplan est fermé ou dense": r"""
**1.** On a $0 \in F \subset \overline{F}$. Soient $x, y \in \overline{F}$ et $\lambda$ un scalaire. Il existe des suites $(x_n)$ et $(y_n)$ d'éléments de $F$ qui convergent vers $x$ et $y$. Pour tout $n$, $x_n + \lambda y_n \in F$, et

$$x_n + \lambda y_n \xrightarrow[n \to +\infty]{} x + \lambda y.$$

Donc $x + \lambda y \in \overline{F}$ : c'est un sous-espace vectoriel de $E$.

**2.** Montrons d'abord que les seuls sous-espaces de $E$ qui contiennent l'hyperplan $F$ sont $F$ et $E$. Soit $G$ un sous-espace qui contient $F$, avec $G \neq F$, et soit $a \in G \setminus F$. Comme $F$ est un hyperplan et $a \notin F$, on a $E = F \oplus \operatorname{Vect}(a) \subset G$, donc $G = E$.

D'après la question 1, $\overline{F}$ est un sous-espace qui contient $F$. Deux cas sont possibles :

- $\overline{F} = F$, et $F$ est fermé ;
- $\overline{F} = E$, et $F$ est dense dans $E$.

**3.** On prend $E = \R[X]$ avec la norme $\|P\| = \displaystyle\sup_{x \in [0, 1]} |P(x)|$, et

$$F = \{P \in E : P(2) = 0\}.$$

C'est le noyau de la forme linéaire non nulle $P \mapsto P(2)$, donc un hyperplan. On pose $P_n = 1 - \left(\dfrac{X}{2}\right)^n$ pour $n \geq 1$. Alors $P_n(2) = 0$, donc $P_n \in F$, et

$$\|P_n - 1\| = \sup_{x \in [0, 1]} \left(\frac{x}{2}\right)^n = \frac{1}{2^n} \to 0.$$

Le polynôme constant $1$ est donc dans $\overline{F}$, mais pas dans $F$ : $F$ n'est pas fermé. D'après la question 2, il est dense.
""",
    r"Intégrale de $\ln(\sin t)$ sur $]0, \pi/2]$": r"""
**1.** La fonction $t \mapsto \ln(\sin t)$ est continue sur $]0, \frac{\pi}{2}]$. Pour $t \to 0^+$, on écrit

$$\ln(\sin t) = \ln t + \ln\left(\frac{\sin t}{t}\right).$$

Le second terme tend vers $0$, et $\ln$ est intégrable sur $\left]0, \frac{\pi}{2}\right]$. L'intégrale $I$ converge donc.

Le changement de variable $u = \dfrac{\pi}{2} - t$, affine donc sans danger pour la convergence, donne

$$I = \int_0^{\pi/2} \ln\left(\sin\left(\frac{\pi}{2} - u\right)\right) \mathrm{d}u = \int_0^{\pi/2} \ln(\cos u)\, \mathrm{d}u = J.$$

**2.** Pour $t \in \left]0, \frac{\pi}{2}\right[$, $\ln(\sin t) + \ln(\cos t) = \ln\left(\dfrac{\sin 2t}{2}\right) = \ln(\sin 2t) - \ln 2$. Donc

$$I + J = \int_0^{\pi/2} \ln(\sin 2t)\, \mathrm{d}t - \frac{\pi}{2} \ln 2.$$

On pose $u = 2t$ :

$$\int_0^{\pi/2} \ln(\sin 2t)\, \mathrm{d}t = \frac{1}{2} \int_0^{\pi} \ln(\sin u)\, \mathrm{d}u.$$

Comme $\sin(\pi - u) = \sin u$, les intégrales sur $\left]0, \frac{\pi}{2}\right]$ et sur $\left[\frac{\pi}{2}, \pi\right[$ sont égales : cette dernière expression vaut $\dfrac{1}{2} \cdot 2I = I$.

Ainsi $I + J = I - \dfrac{\pi}{2} \ln 2$. Avec $I = J$, on obtient

$$I = -\frac{\pi \ln 2}{2}.$$
""",
    "Théorème de Riesz : la boule unité n'est compacte qu'en dimension finie": r"""
**1.** Soit $a \in E \setminus F$. Comme $F$ est fermé, $\delta = d(a, F)$ est strictement positif. Comme $2\delta > \delta$, il existe $b \in F$ tel que $\delta \leq \|a - b\| \leq 2\delta$. On pose

$$u = \frac{a - b}{\|a - b\|}, \qquad \text{de norme } 1.$$

Soit $x \in F$. Le vecteur $b + \|a - b\|\, x$ appartient à $F$, donc

$$\|u - x\| = \frac{\big\|a - \big(b + \|a - b\|\, x\big)\big\|}{\|a - b\|} \geq \frac{\delta}{2\delta} = \frac{1}{2}.$$

En prenant la borne inférieure sur $x \in F$, $d(u, F) \geq \dfrac{1}{2}$.

**2.** On construit la suite par récurrence. On choisit $u_0$ de norme $1$. Si $u_0, \dots, u_n$ sont construits, on pose $F_n = \operatorname{Vect}(u_0, \dots, u_n)$. Ce sous-espace est de dimension finie, donc fermé, et il est distinct de $E$, qui est de dimension infinie. La question 1 donne $u_{n+1}$ de norme $1$ tel que $d(u_{n+1}, F_n) \geq \dfrac{1}{2}$.

Si $m < n$, alors $u_m \in F_{n-1}$ et $\|u_n - u_m\| \geq d(u_n, F_{n-1}) \geq \dfrac{1}{2}$.

**3.** *Si $E$ est de dimension finie,* la boule unité fermée est fermée et bornée, donc compacte.

*Si $E$ est de dimension infinie,* on prend la suite $(u_n)$ de la question 2, qui est dans la boule unité. Deux termes distincts d'une suite extraite sont toujours à distance au moins $\dfrac{1}{2}$ : aucune suite extraite n'est de Cauchy, donc aucune ne converge. La boule unité fermée n'est pas compacte.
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
    "Un nombre premier congru à 1 modulo 4 est somme de deux carrés": r"""
**1.** On pose $m = \dfrac{p-1}{2}$, qui est un entier pair car $p \equiv 1 \pmod 4$. On regroupe les facteurs de $(p-1)!$ en deux moitiés :

$$(p-1)! = \prod_{k=1}^{m} k \cdot \prod_{k=1}^{m} (p - k) \equiv m! \cdot (-1)^m\, m! = a^2 \pmod p.$$

D'après le théorème de Wilson, $a^2 \equiv -1 \pmod p$.

**2.** On pose $s = \lfloor \sqrt{p} \rfloor$. Il y a $(s+1)^2$ couples $(x, y)$, et $s + 1 > \sqrt{p}$, donc $(s+1)^2 > p$. Comme il n'y a que $p$ classes modulo $p$, le principe des tiroirs donne deux couples distincts $(x, y)$ et $(x', y')$ tels que $x - ay \equiv x' - ay' \pmod p$.

**3.** On pose $u = x - x'$ et $v = y - y'$. Alors $u \equiv av \pmod p$, donc

$$u^2 + v^2 \equiv (a^2 + 1) v^2 \equiv 0 \pmod p.$$

Les couples sont distincts, donc $u^2 + v^2 > 0$. De plus $|u| \leq s$ et $|v| \leq s$. Comme $p$ est premier, ce n'est pas un carré, et $s < \sqrt{p}$. Ainsi

$$0 < u^2 + v^2 \leq 2s^2 < 2p.$$

Le seul multiple de $p$ strictement compris entre $0$ et $2p$ est $p$ : donc $u^2 + v^2 = p$.

**4.** Non. Modulo $4$, un carré est congru à $0$ ou à $1$. Une somme de deux carrés est donc congrue à $0$, $1$ ou $2$, jamais à $3$.
""",
    r"Somme des cubes des $n$ premiers entiers, par récurrence": r"""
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
    r"$\sqrt{2} + \sqrt{3}$ est irrationnel": r"""
**1.** On a $a^2 = 2 + 2\sqrt{6} + 3 = 5 + 2\sqrt{6}$. Donc $(a^2 - 5)^2 = 24$, soit $a^4 - 10a^2 + 1 = 0$. Le polynôme

$$P = X^4 - 10X^2 + 1$$

est unitaire, de degré $4$, à coefficients entiers, et $P(a) = 0$.

**2.** Soit $Q = X^n + c_{n-1} X^{n-1} + \dots + c_1 X + c_0$ à coefficients entiers, avec $n \geq 1$, et $r = \dfrac{u}{v}$ une racine rationnelle, avec $u \in \Z$, $v \geq 1$ et $u$ et $v$ premiers entre eux. On multiplie $Q(r) = 0$ par $v^n$ :

$$u^n = -v \left(c_{n-1} u^{n-1} + c_{n-2} u^{n-2} v + \dots + c_0 v^{n-1}\right).$$

Donc $v$ divise $u^n$. Comme $v$ est premier avec $u$, il l'est avec $u^n$, et $v = 1$ : $r = u$ est un entier.

On écrit alors $c_0 = -u\left(u^{n-1} + c_{n-1} u^{n-2} + \dots + c_1\right)$ : $u$ divise $c_0$.

**3.** Si $a$ était rationnel, ce serait d'après 2 un entier qui divise $1$, donc $1$ ou $-1$. Or $P(1) = P(-1) = -8 \neq 0$. Donc $a$ est irrationnel.
""",
    r"Somme $\arctan x + \arctan(1/x)$": r"""
**Pour $x > 0$.** On pose $f(x) = \arctan x + \arctan \dfrac{1}{x}$ sur $]0, +\infty[$. Cette fonction est dérivable, et

$$f'(x) = \frac{1}{1 + x^2} + \frac{-1/x^2}{1 + 1/x^2} = \frac{1}{1 + x^2} - \frac{1}{x^2 + 1} = 0.$$

Comme $]0, +\infty[$ est un intervalle, $f$ y est constante, égale à

$$f(1) = 2 \arctan 1 = 2 \cdot \frac{\pi}{4} = \frac{\pi}{2}.$$

**Pour $x < 0$.** La fonction $\arctan$ est impaire. En posant $t = -x > 0$,

$$\arctan x + \arctan \frac{1}{x} = -\left(\arctan t + \arctan \frac{1}{t}\right) = -\frac{\pi}{2}.$$

**Le piège.** La dérivée est nulle sur $\R^*$ tout entier, et pourtant la somme prend deux valeurs. Une fonction de dérivée nulle n'est constante que sur un intervalle, et $\R^*$ n'en est pas un.
""",
    "Nombre moyen de lancers pour obtenir deux 6 consécutifs": r"""
On note $T$ le nombre de lancers.

**L'espérance est finie.** On groupe les lancers deux par deux. Chaque groupe donne deux 6 avec la probabilité $\dfrac{1}{36}$, indépendamment des autres. Donc $P(T > 2n) \leq \left(\dfrac{35}{36}\right)^n$, et la série $\sum P(T > n)$ converge.

**Deux situations.** On note $E_0$ le nombre moyen de lancers restants quand le dernier lancer n'est pas un 6 (ou au départ), et $E_1$ ce nombre quand le dernier lancer est un 6. On regarde le lancer suivant.

- À partir de la première situation, on passe dans la seconde avec la probabilité $\dfrac{1}{6}$, et on y reste sinon :

$$E_0 = 1 + \frac{1}{6} E_1 + \frac{5}{6} E_0.$$

- À partir de la seconde, on a fini avec la probabilité $\dfrac{1}{6}$, et on revient à la première sinon :

$$E_1 = 1 + \frac{5}{6} E_0.$$

**Résolution.** La première équation s'écrit $E_0 = 6 + E_1$. Avec la seconde, $E_0 = 7 + \dfrac{5}{6} E_0$, donc

$$E(T) = E_0 = 42.$$

**Pour comparer.** Il faut $6$ lancers en moyenne pour un premier 6. Deux 6 de suite en demandent $42 = 6 + 6^2$, plus que les $36$ auxquels on pourrait s'attendre.
""",
    r"Équation différentielle $y' + y = x e^{-x}$": r"""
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
    r"Équation différentielle $y'' + y = \cos x$ : la résonance": r"""
**Équation homogène.** L'équation caractéristique $r^2 + 1 = 0$ a pour racines $i$ et $-i$. Les solutions de $y'' + y = 0$ sont les fonctions $x \mapsto A \cos x + B \sin x$, avec $A, B \in \R$.

**Solution particulière.** Le second membre $\cos x$ est lui-même solution de l'équation homogène : c'est la résonance. On cherche donc une solution avec un facteur $x$, sous la forme $y_p(x) = \lambda x \sin x$. On a

$$y_p''(x) = \lambda (2 \cos x - x \sin x), \qquad \text{donc} \qquad y_p''(x) + y_p(x) = 2\lambda \cos x.$$

Il suffit de prendre $\lambda = \dfrac{1}{2}$.

**Solution générale.** $y(x) = A \cos x + B \sin x + \dfrac{x \sin x}{2}$.

**Conditions initiales.** $y(0) = A = 0$. De plus $y'(x) = -A \sin x + B \cos x + \dfrac{\sin x + x \cos x}{2}$, donc $y'(0) = B = 0$. La solution est

$$y(x) = \frac{x \sin x}{2}, \qquad \text{et} \qquad y\left(\frac{\pi}{2}\right) = \frac{\pi}{4}.$$

**Ce que dit le résultat.** L'amplitude $\dfrac{x}{2}$ croît sans limite : le système est excité à sa propre fréquence.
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
}


def with_corrections(specs):
    """Les exercices, avec leur corrigé quand il est écrit ici."""
    unknown = sorted(set(CORRECTIONS) - {spec["title"] for spec in specs})
    if unknown:
        raise ValueError(f"Corrigés : titres inconnus de la rédaction : {unknown}")
    return [
        {**spec, "correction": CORRECTIONS[spec["title"]]} if spec["title"] in CORRECTIONS else spec
        for spec in specs
    ]
