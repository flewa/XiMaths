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
    r"Injectivité d'une composée $g \circ f$": r"""
**1.** On suppose $g \circ f$ injective. Soient $x, y \in E$ tels que $f(x) = f(y)$. On applique $g$ : $g(f(x)) = g(f(y))$, c'est-à-dire $(g \circ f)(x) = (g \circ f)(y)$. Comme $g \circ f$ est injective, $x = y$. Donc $f$ est injective.

**2.** On prend $E = \{0\}$, $F = \{0, 1\}$ et $G = \{0\}$, avec $f(0) = 0$ et $g$ constante égale à $0$. L'application $g \circ f$ est définie sur un ensemble à un élément : elle est injective. Pourtant, $g(0) = g(1)$, donc $g$ n'est pas injective.

L'injectivité de $g \circ f$ ne renseigne sur $g$ que sur l'image de $f$.
""",
    "Équation fonctionnelle de Cauchy $f(x + y) = f(x) + f(y)$ sur les rationnels": r"""
**Zéro et l'opposé.** Avec $x = y = 0$, $f(0) = 2f(0)$, donc $f(0) = 0$. Avec $y = -x$, $0 = f(x) + f(-x)$, donc $f$ est impaire.

**Multiples entiers.** On montre par récurrence que $f(nx) = n f(x)$ pour $n \in \N$ et $x \in \R$. C'est vrai pour $n = 0$. Si c'est vrai au rang $n$, alors $f((n + 1)x) = f(nx) + f(x) = (n + 1) f(x)$. Comme $f$ est impaire, la formule est vraie pour tout $n \in \Z$.

**Rationnels.** Soit $x = \dfrac{p}{q}$, avec $p \in \Z$ et $q \in \N^*$. On calcule $f(qx)$ de deux façons :

$$q f(x) = f(qx) = f(p) = f(p \cdot 1) = p f(1).$$

Donc $f(x) = \dfrac{p}{q} f(1) = f(1)\, x$ pour tout $x \in \Q$.
""",
    r"Partie entière : $\lfloor 2x \rfloor = \lfloor x \rfloor + \lfloor x + 1/2 \rfloor$": r"""
Soit $x \in \R$. On pose $n = \lfloor x \rfloor$ et $t = x - n$, de sorte que $0 \leq t < 1$. On distingue deux cas.

**Si $0 \leq t < \frac{1}{2}$.** Alors $2x = 2n + 2t$ avec $0 \leq 2t < 1$, donc $\lfloor 2x \rfloor = 2n$. De plus, $x + \frac{1}{2} = n + \left(t + \frac{1}{2}\right)$ avec $\frac{1}{2} \leq t + \frac{1}{2} < 1$, donc $\left\lfloor x + \frac{1}{2} \right\rfloor = n$. L'égalité s'écrit $2n = n + n$.

**Si $\frac{1}{2} \leq t < 1$.** Alors $1 \leq 2t < 2$, donc $\lfloor 2x \rfloor = 2n + 1$. De plus, $1 \leq t + \frac{1}{2} < 2$, donc $\left\lfloor x + \frac{1}{2} \right\rfloor = n + 1$. L'égalité s'écrit $2n + 1 = n + (n + 1)$.

Dans les deux cas, la formule est vraie.
""",
    r"Les sous-groupes de $\Z$ sont les $n\Z$": r"""
**Existence.** Si $H = \{0\}$, alors $H = 0\Z$. On suppose $H \neq \{0\}$. Comme $H$ contient l'opposé de chacun de ses éléments, il contient un entier strictement positif. Soit $n$ le plus petit.

- $n\Z \subset H$, car $H$ est stable par addition et par passage à l'opposé.
- Soit $h \in H$. On écrit la division euclidienne $h = nq + r$, avec $0 \leq r < n$. Alors $r = h - nq \in H$. Si $r$ était non nul, ce serait un élément strictement positif de $H$ plus petit que $n$, ce qui est exclu. Donc $r = 0$ et $h \in n\Z$.

Ainsi $H = n\Z$.

**Unicité.** Si $n\Z = m\Z$ avec $n, m \geq 0$, alors $n$ est multiple de $m$ et $m$ est multiple de $n$. Comme ils sont positifs, $n = m$.
""",
    "Somme de la série de terme général $n/2^n$": r"""
**Convergence.** On pose $u_n = \dfrac{n}{2^n} > 0$. Alors $\dfrac{u_{n+1}}{u_n} = \dfrac{n + 1}{2n} \to \dfrac{1}{2} < 1$. D'après la règle de d'Alembert, la série converge.

**Somme.** Pour $|x| < 1$, $\displaystyle\sum_{n=0}^{+\infty} x^n = \frac{1}{1 - x}$. Une série entière se dérive terme à terme sur son intervalle ouvert de convergence :

$$\sum_{n=1}^{+\infty} n x^{n-1} = \frac{1}{(1 - x)^2}, \qquad \text{donc} \qquad \sum_{n=1}^{+\infty} n x^n = \frac{x}{(1 - x)^2}.$$

Pour $x = \dfrac{1}{2}$, on obtient

$$\sum_{n=1}^{+\infty} \frac{n}{2^n} = \frac{1/2}{1/4} = 2.$$
""",
    r"Noyau, image et rang de la dérivation sur $\R_n[X]$": r"""
**Linéarité.** Si $P \in E$, alors $\deg P' \leq n$, donc $D$ est bien à valeurs dans $E$. Pour $P, Q \in E$ et $\lambda \in \R$, $(\lambda P + Q)' = \lambda P' + Q'$ : $D$ est linéaire.

**Noyau.** $P' = 0$ si et seulement si $P$ est constant. Donc $\operatorname{Ker} D = \R_0[X]$, de dimension $1$.

**Rang.** D'après le théorème du rang, $\operatorname{rg} D = \dim E - \dim \operatorname{Ker} D = (n + 1) - 1 = n$.

**Image.** Si $P \in E$, alors $\deg P' \leq n - 1$, donc $\operatorname{Im} D \subset \R_{n-1}[X]$. Ces deux espaces ont la même dimension, $n$. Donc $\operatorname{Im} D = \R_{n-1}[X]$.
""",
    "Convergence simple mais non uniforme de $x^n$ sur $[0, 1]$": r"""
**1.** Si $0 \leq x < 1$, $x^n \to 0$. Si $x = 1$, $x^n = 1 \to 1$. La limite simple est la fonction $f$ nulle sur $[0, 1[$, avec $f(1) = 1$.

**2.** Les fonctions $f_n$ sont continues sur $[0, 1]$. Une limite uniforme de fonctions continues est continue. Or $f$ n'est pas continue en $1$ : la convergence n'est pas uniforme.

**3.** Soit $a \in [0, 1[$. Pour tout $x \in [0, a]$, $|f_n(x) - f(x)| = x^n \leq a^n$. Donc

$$\sup_{x \in [0, a]} |f_n(x) - f(x)| \leq a^n \xrightarrow[n \to +\infty]{} 0.$$

La convergence est uniforme sur $[0, a]$.
""",
    "Puissances de la matrice $I + J$, $J$ remplie de 1": r"""
**1.** Chaque coefficient de $J^2$ vaut $1 + 1 + 1 = 3$ : $J^2 = 3J$.

**2.** On montre par récurrence que $A^n = I_3 + c_n J$, avec $c_0 = 0$. Si c'est vrai au rang $n$,

$$A^{n+1} = (I_3 + c_n J)(I_3 + J) = I_3 + (c_n + 1 + 3c_n) J.$$

Donc $c_{n+1} = 4c_n + 1$. On cherche le point fixe : $c = 4c + 1$ donne $c = -\dfrac{1}{3}$. La suite $\left(c_n + \dfrac{1}{3}\right)$ est géométrique de raison $4$, d'où

$$c_n = \frac{4^n - 1}{3}, \qquad A^n = I_3 + \frac{4^n - 1}{3}\, J.$$

**3.** On cherche $c$ tel que $(I_3 + J)(I_3 + cJ) = I_3 + (1 + 4c) J = I_3$. Il suffit de prendre $c = -\dfrac{1}{4}$. Donc $A$ est inversible et $A^{-1} = I_3 - \dfrac{1}{4} J$. C'est la formule de la question 2 pour $n = -1$.

**4.** $J$ est de rang $1$ : $0$ est valeur propre, et son sous-espace propre est de dimension $2$. De plus, le vecteur $(1, 1, 1)$ vérifie $JX = 3X$. Les valeurs propres de $A = I_3 + J$ sont donc $1$, de multiplicité $2$, et $4$.
""",
    r"Intégrale de $e^{-2x} \sin(3x)$ sur $[0, +\infty[$ : transformée de Laplace": r"""
**Convergence.** La fonction est continue sur $[0, +\infty[$, et $|e^{-2x} \sin(3x)| \leq e^{-2x}$, qui est intégrable sur $[0, +\infty[$. L'intégrale converge absolument.

**Calcul.** On écrit $\sin(3x) = \operatorname{Im}(e^{3ix})$. Pour $A > 0$,

$$\int_0^A e^{(-2 + 3i)x}\,dx = \frac{e^{(-2 + 3i)A} - 1}{-2 + 3i} \xrightarrow[A \to +\infty]{} \frac{1}{2 - 3i},$$

car $\left|e^{(-2 + 3i)A}\right| = e^{-2A} \to 0$. On prend la partie imaginaire :

$$\int_0^{+\infty} e^{-2x} \sin(3x)\,dx = \operatorname{Im} \frac{1}{2 - 3i} = \operatorname{Im} \frac{2 + 3i}{13} = \frac{3}{13}.$$
""",
    r"La boule unité de $\ell^2$ n'est pas compacte": r"""
On cherche une suite de la boule unité fermée qui n'a pas de sous-suite convergente.

Pour $k \in \N$, soit $e_k \in \ell^2$ la suite dont tous les termes sont nuls, sauf celui d'indice $k$, qui vaut $1$. Alors $\|e_k\|_2 = 1$, donc $e_k$ est dans la boule unité fermée.

Pour $k \neq l$, la suite $e_k - e_l$ a exactement deux termes non nuls, $1$ et $-1$. Donc

$$\|e_k - e_l\|_2 = \sqrt{2}.$$

Si une sous-suite $(e_{\varphi(k)})$ convergeait, elle serait de Cauchy, et $\|e_{\varphi(k)} - e_{\varphi(l)}\|_2$ deviendrait plus petit que $1$ pour $k$ et $l$ assez grands. C'est impossible, puisque cette distance vaut $\sqrt{2}$ dès que $k \neq l$.

La suite $(e_k)$ n'a pas de sous-suite convergente. D'après la caractérisation séquentielle, la boule unité fermée de $\ell^2$ n'est pas compacte.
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
    "Ensemble triadique de Cantor : compact, de mesure nulle, non dénombrable": r"""
**1.** Chaque $K_n$ est une réunion finie de segments : c'est un compact. La suite $(K_n)$ est décroissante. L'intersection $K$ est donc un fermé borné de $\R$, c'est-à-dire un compact. Elle contient $0$ : à chaque étape, $0$ est l'extrémité d'un segment et n'est pas retiré.

$K_n$ est formé de $2^n$ segments disjoints de longueur $3^{-n}$ : sa mesure est $\left(\dfrac{2}{3}\right)^n$. Comme $K \subset K_n$ pour tout $n$, $\lambda(K) \leq \left(\dfrac{2}{3}\right)^n \to 0$. Donc $\lambda(K) = 0$.

**2.** On montre par récurrence que les segments de $K_n$ sont les segments $[a, a + 3^{-n}]$, où

$$a = \sum_{k=1}^{n} \frac{a_k}{3^k}, \qquad a_k \in \{0, 2\}.$$

C'est vrai pour $n = 0$. En retirant le tiers central ouvert de $[a, a + 3^{-n}]$, on garde les segments de longueur $3^{-n-1}$ d'origine $a$ et $a + \dfrac{2}{3^{n+1}}$, ce qui revient à choisir $a_{n+1} \in \{0, 2\}$.

Si $x \in K$, il est, pour chaque $n$, dans un segment et un seul de $K_n$. Ces segments sont emboîtés : ils définissent une suite $(a_k)$ de $\{0, 2\}$ telle que $0 \leq x - \displaystyle\sum_{k=1}^{n} \frac{a_k}{3^k} \leq 3^{-n}$. Donc $x = \displaystyle\sum_{k=1}^{+\infty} \frac{a_k}{3^k}$.

Réciproquement, si $x$ s'écrit ainsi avec $a_k \in \{0, 2\}$, alors $0 \leq x - \displaystyle\sum_{k=1}^{n} \frac{a_k}{3^k} \leq \sum_{k > n} \frac{2}{3^k} = 3^{-n}$ : $x \in K_n$ pour tout $n$, donc $x \in K$.

**$K$ n'est pas dénombrable.** L'application qui à $(a_k) \in \{0, 2\}^{\N^*}$ associe $\displaystyle\sum_{k=1}^{+\infty} \frac{a_k}{3^k}$ est une surjection sur $K$. Elle est injective : si deux suites diffèrent pour la première fois au rang $n$, les sommes diffèrent d'au moins $\dfrac{2}{3^n} - \displaystyle\sum_{k > n} \frac{2}{3^k} = \frac{1}{3^n} > 0$. Donc $K$ est en bijection avec $\{0, 2\}^{\N^*}$, qui n'est pas dénombrable d'après l'argument diagonal de Cantor.
""",
    "Intégrale de $1/(x^2 + 4)^2$ par le théorème des résidus": r"""
On pose $f(z) = \dfrac{1}{(z^2 + 4)^2} = \dfrac{1}{(z - 2i)^2 (z + 2i)^2}$. Pour $R > 2$, on intègre $f$ sur le contour formé du segment $[-R, R]$ et du demi-cercle $\Gamma_R$ de centre $0$ et de rayon $R$, situé dans le demi-plan supérieur, parcouru dans le sens direct.

**Résidu.** Le seul pôle à l'intérieur est $2i$, qui est double. En posant $g(z) = (z - 2i)^2 f(z) = (z + 2i)^{-2}$,

$$\operatorname{Res}(f, 2i) = g'(2i) = \frac{-2}{(4i)^3} = \frac{-2}{-64i} = \frac{1}{32i}.$$

**Demi-cercle.** Pour $|z| = R$, $|z^2 + 4| \geq R^2 - 4$. Donc

$$\left| \int_{\Gamma_R} f(z)\,dz \right| \leq \frac{\pi R}{(R^2 - 4)^2} \xrightarrow[R \to +\infty]{} 0.$$

**Conclusion.** La fonction $x \mapsto \dfrac{1}{(x^2 + 4)^2}$ est intégrable sur $\R$, car équivalente à $\dfrac{1}{x^4}$ à l'infini. En faisant tendre $R$ vers $+\infty$ dans le théorème des résidus,

$$\int_{-\infty}^{+\infty} \frac{dx}{(x^2 + 4)^2} = 2i\pi \cdot \frac{1}{32i} = \frac{\pi}{16}.$$
""",
    "Lemme de Riemann-Lebesgue pour une fonction intégrable": r"""
On montre le résultat pour les fonctions indicatrices de segments, puis on l'étend par densité.

**Fonctions en escalier.** Si $f = \mathbb{1}_{[a, b]}$ et $\xi \neq 0$,

$$\left| \int_a^b e^{-ix\xi}\,dx \right| = \left| \frac{e^{-ia\xi} - e^{-ib\xi}}{i\xi} \right| \leq \frac{2}{|\xi|} \xrightarrow[|\xi| \to +\infty]{} 0.$$

Par linéarité, le résultat est vrai pour toute fonction en escalier à support borné.

**Cas général.** Soient $f \in L^1(\R)$ et $\varepsilon > 0$. Les fonctions en escalier à support borné sont denses dans $L^1(\R)$ : il existe une telle fonction $g$ avec $\|f - g\|_{L^1} \leq \dfrac{\varepsilon}{2}$. Pour tout $\xi \in \R$,

$$\left| \int_{\R} f(x)\, e^{-ix\xi}\,dx \right| \leq \int_{\R} |f(x) - g(x)|\,dx + \left| \int_{\R} g(x)\, e^{-ix\xi}\,dx \right| \leq \frac{\varepsilon}{2} + \left| \int_{\R} g(x)\, e^{-ix\xi}\,dx \right|.$$

D'après le premier cas, le dernier terme est inférieur à $\dfrac{\varepsilon}{2}$ pour $|\xi|$ assez grand. L'intégrale est alors majorée par $\varepsilon$ en module, ce qui conclut.
""",
    r"Idéaux premiers et maximaux de $\Z[X]$ : $(X)$ et $(2, X)$": r"""
On rappelle qu'un idéal $I$ d'un anneau commutatif $A$ est premier si et seulement si $A / I$ est intègre, et maximal si et seulement si $A / I$ est un corps.

**1.** L'application $\varphi : \Z[X] \to \Z$, $P \mapsto P(0)$, est un morphisme d'anneaux surjectif. Son noyau est l'ensemble des polynômes de terme constant nul, c'est-à-dire $(X)$. Donc $\Z[X] / (X) \simeq \Z$.

L'anneau $\Z$ est intègre, mais ce n'est pas un corps : l'idéal $(X)$ est premier, et il n'est pas maximal.

**2.** L'application $\psi : \Z[X] \to \Z / 2\Z$, $P \mapsto P(0) \bmod 2$, est un morphisme d'anneaux surjectif.

Son noyau contient $2$ et $X$, donc $(2, X)$. Réciproquement, soit $P \in \operatorname{Ker} \psi$. On écrit $P = P(0) + X Q$, avec $Q \in \Z[X]$, et $P(0) = 2m$ avec $m \in \Z$. Donc $P = 2m + XQ \in (2, X)$.

Ainsi $\operatorname{Ker} \psi = (2, X)$ et $\Z[X] / (2, X) \simeq \Z / 2\Z$, qui est un corps. L'idéal $(2, X)$ est maximal.
""",
    "Loi forte des grands nombres avec un moment d'ordre 4": r"""
**1.** On développe $S_n^4 = \displaystyle\sum_{i, j, k, l} X_i X_j X_k X_l$. Toutes ces variables ont une espérance, car $E[X_1^4] < +\infty$. Si l'un des indices n'apparaît qu'une fois, l'indépendance et $E[X_i] = 0$ montrent que l'espérance du produit est nulle. Il reste deux sortes de termes.

- Les quatre indices sont égaux : il y a $n$ termes, d'espérance $E[X_1^4]$.
- Les indices sont égaux deux à deux, avec deux valeurs distinctes. Il y a $\dbinom{n}{2}$ choix des valeurs et $\dbinom{4}{2} = 6$ répartitions, soit $3n(n - 1)$ termes, d'espérance $E[X_1^2]^2$.

Donc $E[S_n^4] = n\, E[X_1^4] + 3n(n - 1)\, E[X_1^2]^2$.

**2.** Il existe donc une constante $C$ telle que $E[S_n^4] \leq C n^2$ pour tout $n \geq 1$. Par le théorème de Tonelli,

$$E\left[ \sum_{n=1}^{+\infty} \left( \frac{S_n}{n} \right)^4 \right] = \sum_{n=1}^{+\infty} \frac{E[S_n^4]}{n^4} \leq \sum_{n=1}^{+\infty} \frac{C}{n^2} < +\infty.$$

Une variable positive d'espérance finie est finie presque sûrement. Donc, presque sûrement, la série $\displaystyle\sum \left( \frac{S_n}{n} \right)^4$ converge, son terme général tend vers $0$, et $\dfrac{S_n}{n} \to 0$.
""",
    "Temps de sortie moyen d'une marche aléatoire simple": r"""
On note $X_1, X_2, \dots$ les pas de la marche, et $\mathcal{F}_n = \sigma(X_1, \dots, X_n)$.

**$T$ est presque sûrement fini, et même intégrable.** Quelle que soit la position dans $\{1, 2, 3, 4\}$, quatre pas $+1$ de suite font sortir la marche. Donc, sachant $(T > 4k)$, la probabilité que $T \leq 4k + 4$ est au moins $2^{-4}$. Par récurrence, $P(T > 4k) \leq (1 - 2^{-4})^k$. Cette suite est géométrique : $T$ est presque sûrement fini, et $E[T] < +\infty$.

**Probabilité de sortie.** $(S_n)$ est une martingale, donc $E[S_{T \wedge n}] = 2$ pour tout $n$. Comme $0 \leq S_{T \wedge n} \leq 5$, le théorème de convergence dominée donne $E[S_T] = 2$. Or $S_T \in \{0, 5\}$, donc $5\, P(S_T = 5) = 2$ et $P(S_T = 5) = \dfrac{2}{5}$.

**Durée moyenne.** $M_n = S_n^2 - n$ est une martingale, car

$$E[S_{n+1}^2 \mid \mathcal{F}_n] = S_n^2 + 2 S_n E[X_{n+1}] + E[X_{n+1}^2] = S_n^2 + 1.$$

Le théorème d'arrêt donne $E[S_{T \wedge n}^2] - E[T \wedge n] = 4$. On fait tendre $n$ vers $+\infty$ : convergence dominée pour le premier terme, convergence monotone pour le second. Donc

$$E[T] = E[S_T^2] - 4 = 25 \cdot \frac{2}{5} - 4 = 6.$$
""",
    "Injection de Sobolev en dimension 1 : $H^1$ et fonctions höldériennes": r"""
**L'inégalité.** On peut supposer $x \leq y$. Comme $u$ est de classe $C^1$, l'inégalité de Cauchy-Schwarz donne

$$|u(y) - u(x)| = \left| \int_x^y u'(t)\,dt \right| \leq \left( \int_x^y 1\,dt \right)^{1/2} \left( \int_x^y |u'(t)|^2\,dt \right)^{1/2} \leq |x - y|^{1/2}\, \|u'\|_{L^2(0, 1)}.$$

**Extension à $H^1(0, 1)$.** Soit $u \in H^1(0, 1)$. L'espace $C^1([0, 1])$ est dense dans $H^1(0, 1)$ : il existe une suite $(u_n)$ de $C^1([0, 1])$ telle que $u_n \to u$ dans $H^1$.

On commence par une majoration uniforme. Pour $w \in C^1([0, 1])$, la fonction $|w|$ est continue : il existe $y_0 \in [0, 1]$ tel que $|w(y_0)| = \displaystyle\int_0^1 |w| \leq \|w\|_{L^2}$. Avec l'inégalité précédente, pour tout $x \in [0, 1]$,

$$|w(x)| \leq |w(y_0)| + |w(x) - w(y_0)| \leq \|w\|_{L^2} + \|w'\|_{L^2} \leq 2 \|w\|_{H^1}.$$

On l'applique à $w = u_n - u_m$ : la suite $(u_n)$ est de Cauchy pour la norme uniforme. Elle converge uniformément vers une fonction continue $\tilde{u}$. Comme $u_n \to u$ dans $L^2$, on a $\tilde{u} = u$ presque partout : $\tilde{u}$ est un représentant continu de $u$.

Enfin, pour tous $x, y \in [0, 1]$, on passe à la limite dans $|u_n(x) - u_n(y)| \leq |x - y|^{1/2} \|u_n'\|_{L^2}$, avec $\|u_n'\|_{L^2} \to \|u'\|_{L^2}$ :

$$|\tilde{u}(x) - \tilde{u}(y)| \leq |x - y|^{1/2}\, \|u'\|_{L^2(0, 1)}.$$

Le représentant $\tilde{u}$ est höldérien d'exposant $\frac{1}{2}$.
""",
    "Problème de Dirichlet $-u'' + u = f$ par le théorème de Lax-Milgram": r"""
On se place dans $H = H^1_0(0, 1)$, sous-espace fermé de $H^1(0, 1)$, donc espace de Hilbert pour la norme $\|u\|_{H^1}^2 = \|u\|_{L^2}^2 + \|u'\|_{L^2}^2$. On pose

$$a(u, v) = \int_0^1 (u'v' + uv), \qquad \ell(v) = \int_0^1 f v.$$

**Les hypothèses du théorème.**

- $a$ est bilinéaire, et continue : d'après l'inégalité de Cauchy-Schwarz, $|a(u, v)| \leq \|u\|_{H^1} \|v\|_{H^1}$.
- $a$ est coercive : $a(u, u) = \|u\|_{H^1}^2$.
- $\ell$ est linéaire, et continue : $|\ell(v)| \leq \|f\|_{L^2} \|v\|_{L^2} \leq \|f\|_{L^2} \|v\|_{H^1}$.

D'après le théorème de Lax-Milgram, il existe une unique fonction $u \in H$ telle que $a(u, v) = \ell(v)$ pour tout $v \in H$.

**La majoration.** On prend $v = u$ :

$$\|u\|_{H^1}^2 = a(u, u) = \ell(u) \leq \|f\|_{L^2} \|u\|_{H^1}.$$

Si $u \neq 0$, on divise par $\|u\|_{H^1}$. Si $u = 0$, l'inégalité est évidente. Dans les deux cas, $\|u\|_{H^1} \leq \|f\|_{L^2}$.
""",
    "Moment d'ordre 4 du mouvement brownien par la formule d'Itô": r"""
La fonction $f(x) = x^4$ est de classe $C^2$, avec $f'(x) = 4x^3$ et $f''(x) = 12x^2$. La formule d'Itô donne

$$B_t^4 = 4 \int_0^t B_s^3\,dB_s + 6 \int_0^t B_s^2\,ds.$$

**L'intégrale stochastique est centrée.** $B_s$ a la même loi que $\sqrt{s}\, B_1$, donc $E[B_s^6] = s^3 E[B_1^6]$, qui est fini. Ainsi $E\left[ \displaystyle\int_0^t B_s^6\,ds \right] < +\infty$ : le processus $(B_s^3)$ est de carré intégrable sur $\Omega \times [0, t]$, et l'intégrale $\displaystyle\int_0^t B_s^3\,dB_s$ est une martingale nulle en $0$, donc d'espérance nulle.

**Conclusion.** On prend l'espérance, et on échange avec l'intégrale par le théorème de Tonelli, l'intégrande étant positif :

$$E[B_t^4] = 6 \int_0^t E[B_s^2]\,ds = 6 \int_0^t s\,ds = 3t^2.$$
""",
    "Ruine du joueur : probabilité de ruine dans le cas équitable": r"""
**1.** Pour $k \in \{0, \dots, 10\}$, on note $p_k$ la probabilité d'atteindre $10$ euros avant la ruine, en partant de $k$ euros. On a $p_0 = 0$ et $p_{10} = 1$.

Pour $1 \leq k \leq 9$, on raisonne sur le résultat de la première partie. D'après la formule des probabilités totales,

$$p_k = \frac{1}{2} p_{k+1} + \frac{1}{2} p_{k-1}, \qquad \text{c'est-à-dire} \qquad p_{k+1} - p_k = p_k - p_{k-1}.$$

Les accroissements sont constants : la suite $(p_k)$ est arithmétique. Avec $p_0 = 0$ et $p_{10} = 1$, on obtient $p_k = \dfrac{k}{10}$. En partant de $3$ euros, la probabilité cherchée est $\dfrac{3}{10}$.

**2.** On vérifie que la partie s'arrête presque sûrement. Quelle que soit la fortune, dix gains de suite, de probabilité $2^{-10}$, terminent le jeu. La probabilité que le jeu dure plus de $10m$ parties est donc au plus $(1 - 2^{-10})^m$, qui tend vers $0$.

Le joueur finit ainsi presque sûrement à $0$ ou à $10$ euros. Sa probabilité de ruine est

$$1 - \frac{3}{10} = \frac{7}{10}.$$
""",
    r"Formule du binôme : somme des $\binom{5}{k} 2^k$": r"""
On reconnaît la formule du binôme, avec $a = 2$ et $b = 1$ :

$$(2 + 1)^5 = \sum_{k=0}^{5} \binom{5}{k}\, 2^k\, 1^{5-k} = \sum_{k=0}^{5} \binom{5}{k}\, 2^k.$$

La somme vaut donc $3^5 = 243$.

**Vérification directe.** $1 + 5 \cdot 2 + 10 \cdot 4 + 10 \cdot 8 + 5 \cdot 16 + 32 = 1 + 10 + 40 + 80 + 80 + 32 = 243$.
""",
    r"Racines $n$-ièmes de l'unité : somme, et produit des $1 - \omega^k$": r"""
**1.** Comme $n \geq 2$, $\omega \neq 1$, et $\omega^n = e^{2i\pi} = 1$. C'est une somme géométrique :

$$\sum_{k=0}^{n-1} \omega^k = \frac{1 - \omega^n}{1 - \omega} = 0.$$

**2.** Les nombres $\omega^k$, pour $0 \leq k \leq n - 1$, sont les $n$ racines du polynôme unitaire $X^n - 1$. Donc

$$X^n - 1 = (X - 1) \prod_{k=1}^{n-1} (X - \omega^k).$$

De plus, $X^n - 1 = (X - 1)(1 + X + \dots + X^{n-1})$. En simplifiant par $X - 1$,

$$\prod_{k=1}^{n-1} (X - \omega^k) = 1 + X + \dots + X^{n-1}.$$

On évalue en $1$ : $\displaystyle\prod_{k=1}^{n-1} (1 - \omega^k) = n$.
""",
    r"Suite récurrente $u_{n+1} = \sqrt{2 + u_n}$ : convergence et limite": r"""
On pose $f(x) = \sqrt{2 + x}$, continue et croissante sur $[0, 2]$.

**La suite est bien définie et reste dans $[0, 2]$.** On a $u_0 = 0$. Si $0 \leq u_n \leq 2$, alors $\sqrt{2} \leq u_{n+1} \leq \sqrt{4} = 2$, donc $u_{n+1} \in [0, 2]$.

**Elle est croissante.** $u_1 = \sqrt{2} \geq u_0$. Si $u_{n+1} \geq u_n$, alors, $f$ étant croissante, $u_{n+2} = f(u_{n+1}) \geq f(u_n) = u_{n+1}$.

**Conclusion.** La suite est croissante et majorée par $2$ : elle converge vers un réel $\ell \in [0, 2]$. Comme $f$ est continue, $\ell = \sqrt{2 + \ell}$, donc $\ell^2 - \ell - 2 = 0$, c'est-à-dire $(\ell - 2)(\ell + 1) = 0$. Puisque $\ell \geq 0$, $\ell = 2$.
""",
    "Intégrales de Wallis : relation de récurrence et valeur de $W_4$": r"""
**1.** On intègre par parties $W_{n+2} = \displaystyle\int_0^{\pi/2} \sin^{n+1} t \cdot \sin t\,dt$, avec $u(t) = \sin^{n+1} t$ et $v(t) = -\cos t$, qui sont de classe $C^1$ :

$$W_{n+2} = \Big[ -\sin^{n+1} t \cos t \Big]_0^{\pi/2} + (n + 1) \int_0^{\pi/2} \sin^n t \cos^2 t\,dt.$$

Le crochet est nul. On remplace $\cos^2 t$ par $1 - \sin^2 t$ :

$$W_{n+2} = (n + 1) W_n - (n + 1) W_{n+2}, \qquad \text{donc} \qquad (n + 2) W_{n+2} = (n + 1) W_n.$$

**2.** $W_0 = \dfrac{\pi}{2}$. On applique la relation pour $n = 0$, puis pour $n = 2$ :

$$W_2 = \frac{1}{2} W_0 = \frac{\pi}{4}, \qquad W_4 = \frac{3}{4} W_2 = \frac{3\pi}{16}.$$
""",
    "Nombre de diviseurs positifs de 144": r"""
On décompose $144$ en facteurs premiers : $144 = 12^2 = 2^4 \times 3^2$.

Les diviseurs positifs de $144$ sont les entiers $2^a \times 3^b$, avec $0 \leq a \leq 4$ et $0 \leq b \leq 2$. D'après l'unicité de la décomposition, des couples $(a, b)$ différents donnent des diviseurs différents.

Il y a $5$ choix pour $a$ et $3$ choix pour $b$. L'entier $144$ admet donc $5 \times 3 = 15$ diviseurs positifs.
""",
    "PGCD de 120 et 84 par l'algorithme d'Euclide, et relation de Bézout": r"""
**1.** On effectue les divisions euclidiennes successives :

$$120 = 84 \times 1 + 36, \qquad 84 = 36 \times 2 + 12, \qquad 36 = 12 \times 3 + 0.$$

Le dernier reste non nul est $12$ : $d = 12$.

**2.** On remonte les calculs :

$$12 = 84 - 2 \times 36 = 84 - 2 \times (120 - 84) = 3 \times 84 - 2 \times 120.$$

On peut prendre $u = -2$ et $v = 3$. On vérifie : $-240 + 252 = 12$.
""",
    "Reste de $3^{100}$ modulo 7": r"""
On calcule les premières puissances de $3$ modulo $7$ : $3^2 \equiv 2$, $3^3 \equiv 6 \equiv -1$, donc $3^6 \equiv 1 \pmod 7$. C'est aussi ce que donne le petit théorème de Fermat, car $7$ est premier et ne divise pas $3$.

On divise l'exposant par $6$ : $100 = 6 \times 16 + 4$. Donc

$$3^{100} = (3^6)^{16} \times 3^4 \equiv 3^4 = 81 \equiv 4 \pmod 7,$$

car $81 = 7 \times 11 + 4$. Le reste cherché est $4$.
""",
    r"Nombre de surjections de $\{1, \dots, n\}$ sur $\{1, 2\}$": r"""
Une application de $\{1, \dots, n\}$ dans $\{1, 2\}$ associe à chacun des $n$ éléments l'une des deux valeurs : il y a $2^n$ applications.

Une application n'est pas surjective si et seulement si elle ne prend pas la valeur $1$ ou pas la valeur $2$. Elle est alors constante, égale à $2$ ou à $1$. Comme $n \geq 1$, il y a exactement $2$ applications constantes.

Il y a donc $2^n - 2$ surjections. Pour $n = 4$, on en trouve $16 - 2 = 14$.
""",
    r"Module du nombre complexe $(1 + i\sqrt{3})^5$": r"""
Le module est compatible avec le produit, donc avec les puissances : $\left|(1 + i\sqrt{3})^5\right| = |1 + i\sqrt{3}|^5$. Or

$$|1 + i\sqrt{3}| = \sqrt{1^2 + (\sqrt{3})^2} = \sqrt{4} = 2.$$

Le module cherché est donc $2^5 = 32$. Il est inutile de développer la puissance.
""",
    "Équation différentielle $y'' - 3y' + 2y = 0$ avec conditions initiales": r"""
**Équation caractéristique.** $r^2 - 3r + 2 = (r - 1)(r - 2) = 0$ a pour racines $1$ et $2$. Les solutions sont les fonctions

$$y(x) = A e^x + B e^{2x}, \qquad (A, B) \in \R^2.$$

**Conditions initiales.** $y(0) = A + B = 1$ et $y'(0) = A + 2B = 0$. Par différence, $B = -1$, puis $A = 2$. L'unique solution est

$$y(x) = 2e^x - e^{2x}.$$

**Conclusion.** $y(1) = 2e - e^2$.
""",
    r"Développement limité de $\tan x$ à l'ordre 5": r"""
La fonction tangente est de classe $C^\infty$ au voisinage de $0$ : elle y admet un développement limité à tout ordre. Comme elle est impaire, il s'écrit $\tan x = a x + b x^3 + c x^5 + o(x^5)$. Puisque $\tan x \sim x$, $a = 1$.

On utilise la relation $\tan' = 1 + \tan^2$. D'une part, $\tan'$ a pour développement à l'ordre $4$ la dérivée du précédent, soit $1 + 3b x^2 + 5c x^4 + o(x^4)$. D'autre part,

$$1 + \tan^2 x = 1 + \left(x + b x^3 + o(x^4)\right)^2 = 1 + x^2 + 2b x^4 + o(x^4).$$

Par unicité du développement limité, $3b = 1$ et $5c = 2b$. Donc $b = \dfrac{1}{3}$ et $c = \dfrac{2}{15}$ :

$$\tan x = x + \frac{x^3}{3} + \frac{2x^5}{15} + o(x^5).$$

Le coefficient de $x^5$ est $\dfrac{2}{15}$.
""",
    r"Aire entre les courbes $y = x^2$ et $y = \sqrt{x}$": r"""
**Points d'intersection.** Pour $x \geq 0$, $x^2 = \sqrt{x}$ équivaut à $x^4 = x$, c'est-à-dire $x(x^3 - 1) = 0$, donc $x = 0$ ou $x = 1$.

**Position relative.** Pour $x \in [0, 1]$, $x^2 \leq x \leq \sqrt{x}$. La courbe $y = \sqrt{x}$ est au-dessus.

**Aire.**

$$\int_0^1 \left(\sqrt{x} - x^2\right) dx = \left[ \frac{2}{3} x^{3/2} - \frac{x^3}{3} \right]_0^1 = \frac{2}{3} - \frac{1}{3} = \frac{1}{3}.$$

L'aire est $\dfrac{1}{3}$ unité d'aire.
""",
    "Distance du point $A(1, 2)$ à la droite $3x + 4y = 0$": r"""
La distance du point $A(x_A, y_A)$ à la droite d'équation $ax + by + c = 0$ est, en repère orthonormé, $\dfrac{|a x_A + b y_A + c|}{\sqrt{a^2 + b^2}}$. Ici,

$$d = \frac{|3 \cdot 1 + 4 \cdot 2|}{\sqrt{3^2 + 4^2}} = \frac{11}{5}.$$

**D'où vient la formule.** Le vecteur $\vec{n} = (3, 4)$ est normal à la droite, qui passe par $O$. La distance cherchée est la longueur du projeté orthogonal de $\overrightarrow{OA}$ sur la direction de $\vec{n}$, soit $\dfrac{|\overrightarrow{OA} \cdot \vec{n}|}{\|\vec{n}\|}$.
""",
    "Aire d'un triangle de l'espace par le produit vectoriel": r"""
L'aire du triangle $ABC$ est la moitié de celle du parallélogramme construit sur $\overrightarrow{AB}$ et $\overrightarrow{AC}$, c'est-à-dire $\dfrac{1}{2} \left\| \overrightarrow{AB} \wedge \overrightarrow{AC} \right\|$.

On a $\overrightarrow{AB} = (-1, 2, 0)$ et $\overrightarrow{AC} = (-1, 0, 3)$. Donc

$$\overrightarrow{AB} \wedge \overrightarrow{AC} = \begin{pmatrix} 2 \cdot 3 - 0 \cdot 0 \\ 0 \cdot (-1) - (-1) \cdot 3 \\ (-1) \cdot 0 - 2 \cdot (-1) \end{pmatrix} = \begin{pmatrix} 6 \\ 3 \\ 2 \end{pmatrix}.$$

Sa norme est $\sqrt{36 + 9 + 4} = 7$. L'aire du triangle est $\dfrac{7}{2}$.
""",
    r"Axe et angle d'une rotation de $\R^3$ donnée par sa matrice": r"""
**1.** Les colonnes de $M$ sont les vecteurs $e_2$, $e_3$, $e_1$ : elles forment une base orthonormée de $\R^3$. Donc $M$ est orthogonale. De plus, en développant par rapport à la première ligne, $\det M = 1 \cdot (1 \cdot 1 - 0 \cdot 0) = 1$. Donc $f$ est une rotation.

**2. Axe.** Pour $X = (x, y, z)$, $MX = (z, x, y)$. L'équation $MX = X$ équivaut à $x = y = z$. L'axe est la droite dirigée par $(1, 1, 1)$.

**Angle.** Dans une base orthonormée adaptée, la matrice d'une rotation d'angle $\theta$ a pour trace $1 + 2\cos\theta$. La trace ne dépend pas de la base. Donc

$$1 + 2\cos\theta = \operatorname{tr} M = 0, \qquad \cos\theta = -\frac{1}{2}.$$

L'angle vaut $\pm\dfrac{2\pi}{3}$ selon l'orientation de l'axe. C'est cohérent avec $M^3 = I_3$.
""",
    "Longueur d'une arche de cycloïde": r"""
La longueur de l'arc est $L = \displaystyle\int_0^{2\pi} \sqrt{x'(t)^2 + y'(t)^2}\,dt$, avec $x'(t) = 1 - \cos t$ et $y'(t) = \sin t$. On calcule

$$x'(t)^2 + y'(t)^2 = 1 - 2\cos t + \cos^2 t + \sin^2 t = 2(1 - \cos t) = 4 \sin^2 \frac{t}{2}.$$

Pour $t \in [0, 2\pi]$, $\dfrac{t}{2} \in [0, \pi]$, donc $\sin \dfrac{t}{2} \geq 0$ et la racine carrée vaut $2 \sin \dfrac{t}{2}$. Ainsi

$$L = \int_0^{2\pi} 2 \sin \frac{t}{2}\,dt = \left[ -4 \cos \frac{t}{2} \right]_0^{2\pi} = 4 + 4 = 8.$$
""",
    "Déterminant d'une matrice à diagonale constante": r"""
On ajoute toutes les colonnes à la première. Chaque coefficient de la première colonne devient $3 + 1 + 1 + 1 = 6$. On met $6$ en facteur :

$$\det = 6 \begin{vmatrix} 1 & 1 & 1 & 1 \\ 1 & 3 & 1 & 1 \\ 1 & 1 & 3 & 1 \\ 1 & 1 & 1 & 3 \end{vmatrix}.$$

On retranche la première ligne aux trois autres :

$$\det = 6 \begin{vmatrix} 1 & 1 & 1 & 1 \\ 0 & 2 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 2 \end{vmatrix} = 6 \times 2^3 = 48.$$

**Autre méthode.** La matrice est $2I_4 + J$, où $J$ est remplie de $1$. Les valeurs propres de $J$ sont $0$ (triple) et $4$. Celles de la matrice sont donc $2$ (triple) et $6$, et leur produit est $48$.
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
    "Rayon et somme de la série entière de terme général $n^2 x^n$": r"""
**1. Rayon.** Pour $x \neq 0$, $\left| \dfrac{(n + 1)^2 x^{n+1}}{n^2 x^n} \right| \to |x|$. D'après la règle de d'Alembert, $R = 1$.

**Somme.** Pour $|x| < 1$, on part de $\displaystyle\sum_{n=0}^{+\infty} x^n = \frac{1}{1 - x}$. On peut dériver terme à terme sur $]-1, 1[$, puis multiplier par $x$ :

$$\sum_{n=1}^{+\infty} n x^n = \frac{x}{(1 - x)^2}.$$

On recommence. La dérivée de $\dfrac{x}{(1 - x)^2}$ est $\dfrac{(1 - x) + 2x}{(1 - x)^3} = \dfrac{1 + x}{(1 - x)^3}$, donc

$$\sum_{n=1}^{+\infty} n^2 x^n = \frac{x(1 + x)}{(1 - x)^3}.$$

**2.** Pour $x = \dfrac{1}{2}$, qui est dans $]-1, 1[$ :

$$\sum_{n=1}^{+\infty} \frac{n^2}{2^n} = \frac{\frac{1}{2} \cdot \frac{3}{2}}{\frac{1}{8}} = 6.$$
""",
    r"Intégrale de Dirichlet : convergence et valeur de l'intégrale de $\sin x / x$": r"""
**1. Convergence.** La fonction se prolonge par continuité en $0$ par $1$ : il n'y a pas de problème en $0$. Sur $[1, A]$, on intègre par parties :

$$\int_1^A \frac{\sin x}{x}\,dx = \left[ -\frac{\cos x}{x} \right]_1^A - \int_1^A \frac{\cos x}{x^2}\,dx.$$

Quand $A \to +\infty$, le crochet a une limite finie, et $\dfrac{|\cos x|}{x^2} \leq \dfrac{1}{x^2}$ est intégrable. L'intégrale converge.

**Pas d'absolue convergence.** Pour $k \geq 1$,

$$\int_{k\pi}^{(k+1)\pi} \frac{|\sin x|}{x}\,dx \geq \frac{1}{(k + 1)\pi} \int_{k\pi}^{(k+1)\pi} |\sin x|\,dx = \frac{2}{(k + 1)\pi}.$$

La série de terme général $\dfrac{2}{(k + 1)\pi}$ diverge, donc $\displaystyle\int_0^{+\infty} \frac{|\sin x|}{x}\,dx = +\infty$.

**2.** On pose $h(t, x) = e^{-tx} \dfrac{\sin x}{x}$. Pour tout $t > 0$, $|h(t, x)| \leq e^{-tx}$, intégrable. De plus, $\dfrac{\partial h}{\partial t}(t, x) = -e^{-tx} \sin x$. Soit $a > 0$. Pour $t \geq a$,

$$\left| \frac{\partial h}{\partial t}(t, x) \right| \leq e^{-ax},$$

qui est intégrable et ne dépend pas de $t$. Le théorème de dérivation sous l'intégrale s'applique sur $[a, +\infty[$ pour tout $a > 0$, donc $F$ est dérivable sur $]0, +\infty[$ et

$$F'(t) = -\int_0^{+\infty} e^{-tx} \sin x\,dx = -\operatorname{Im} \int_0^{+\infty} e^{(-t + i)x}\,dx = -\operatorname{Im} \frac{1}{t - i} = -\frac{1}{1 + t^2}.$$

**3.** Il existe donc $C \in \R$ tel que $F(t) = C - \arctan t$ pour tout $t > 0$. Comme $|F(t)| \leq \displaystyle\int_0^{+\infty} e^{-tx}\,dx = \frac{1}{t}$, $F(t) \to 0$ quand $t \to +\infty$, donc $C = \dfrac{\pi}{2}$.

$F$ est continue en $0$ : on fait tendre $t$ vers $0$, et

$$\int_0^{+\infty} \frac{\sin x}{x}\,dx = F(0) = \frac{\pi}{2}.$$
""",
    "Meilleure approximation affine de $x^2$ dans $L^2$, par projection orthogonale": r"""
Le minimum est le carré de la distance de $f : x \mapsto x^2$ au sous-espace $F = \operatorname{Vect}(1, x)$, de dimension finie. Il est atteint au projeté orthogonal $p : x \mapsto ax + b$, caractérisé par $f - p \perp 1$ et $f - p \perp x$ :

$$\begin{cases} \displaystyle\int_0^1 (x^2 - ax - b)\,dx = \frac{1}{3} - \frac{a}{2} - b = 0 \\[1ex] \displaystyle\int_0^1 (x^2 - ax - b)\,x\,dx = \frac{1}{4} - \frac{a}{3} - \frac{b}{2} = 0. \end{cases}$$

La première équation donne $b = \dfrac{1}{3} - \dfrac{a}{2}$. On reporte dans la seconde : $\dfrac{1}{4} - \dfrac{a}{3} - \dfrac{1}{6} + \dfrac{a}{4} = 0$, donc $a = 1$, puis $b = -\dfrac{1}{6}$.

Comme $f - p$ est orthogonal à $p$, le minimum vaut

$$\|f - p\|^2 = \langle f - p, f \rangle = \int_0^1 \left( x^2 - x + \frac{1}{6} \right) x^2\,dx = \frac{1}{5} - \frac{1}{4} + \frac{1}{18} = \frac{1}{180}.$$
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
    "Diagonalisation d'une matrice symétrique et trace de $A^{10}$": r"""
**1.** $A$ est symétrique réelle : d'après le théorème spectral, elle est diagonalisable dans une base orthonormée. Son polynôme caractéristique est

$$\chi_A = X^2 - 2X - 3 = (X - 3)(X + 1).$$

- Pour $3$ : $AX = 3X$ équivaut à $x = y$. Un vecteur propre unitaire est $u = \dfrac{1}{\sqrt{2}}(1, 1)$.
- Pour $-1$ : $AX = -X$ équivaut à $x = -y$. Un vecteur propre unitaire est $v = \dfrac{1}{\sqrt{2}}(1, -1)$.

La base $(u, v)$ est orthonormée. Avec $P = \dfrac{1}{\sqrt{2}} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$, qui est orthogonale,

$$A = P \begin{pmatrix} 3 & 0 \\ 0 & -1 \end{pmatrix} P^{\top}.$$

**2.** $A^{10} = P \begin{pmatrix} 3^{10} & 0 \\ 0 & 1 \end{pmatrix} P^{\top}$. La trace est invariante par changement de base :

$$\operatorname{tr}(A^{10}) = 3^{10} + 1 = 59\,049 + 1 = 59\,050.$$
""",
    "Intégrale double de $e^{-x^2 - y^2}$ sur le disque unité, en coordonnées polaires": r"""
On passe en coordonnées polaires : $x = r \cos\theta$, $y = r \sin\theta$, avec $0 \leq r \leq 1$ et $0 \leq \theta \leq 2\pi$. L'élément d'aire $dx\,dy$ devient $r\,dr\,d\theta$, et $x^2 + y^2 = r^2$. Donc

$$\iint_{x^2 + y^2 \leq 1} e^{-(x^2 + y^2)}\,dx\,dy = \int_0^{2\pi} \left( \int_0^1 e^{-r^2}\, r\,dr \right) d\theta.$$

Une primitive de $r \mapsto r e^{-r^2}$ est $r \mapsto -\dfrac{1}{2} e^{-r^2}$ :

$$\int_0^1 e^{-r^2}\, r\,dr = \frac{1 - e^{-1}}{2}.$$

L'intégrale vaut $2\pi \cdot \dfrac{1 - e^{-1}}{2} = \pi \left(1 - e^{-1}\right)$.
""",
    "Minimum de $f(x, y) = x^2 + xy + y^2 - 3x$": r"""
**Points critiques.** $f$ est polynomiale, donc de classe $C^1$ sur $\R^2$, qui est ouvert. On résout

$$\frac{\partial f}{\partial x} = 2x + y - 3 = 0, \qquad \frac{\partial f}{\partial y} = x + 2y = 0.$$

La seconde équation donne $x = -2y$, puis la première $-3y = 3$. L'unique point critique est $(2, -1)$, et $f(2, -1) = 4 - 2 + 1 - 6 = -3$.

**Minimum global.** On pose $x = 2 + h$ et $y = -1 + k$, et on développe. Les termes de degré $1$ disparaissent, puisque le point est critique :

$$f(2 + h, -1 + k) = -3 + h^2 + hk + k^2 = -3 + \left( h + \frac{k}{2} \right)^2 + \frac{3}{4} k^2.$$

Donc $f(x, y) \geq -3$ pour tout $(x, y) \in \R^2$, avec égalité seulement si $k = 0$ et $h = 0$. Le minimum global de $f$ est $-3$, atteint au seul point $(2, -1)$.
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
    "Somme de deux lois de Poisson indépendantes": r"""
$X + Y$ est à valeurs dans $\N$. Soit $n \in \N$. L'évènement $(X + Y = n)$ est la réunion disjointe des évènements $(X = k, Y = n - k)$ pour $k \in \{0, \dots, n\}$. Par indépendance,

$$P(X + Y = n) = \sum_{k=0}^{n} P(X = k)\, P(Y = n - k) = \sum_{k=0}^{n} e^{-\lambda} \frac{\lambda^k}{k!}\, e^{-\mu} \frac{\mu^{n-k}}{(n - k)!}.$$

On fait apparaître les coefficients binomiaux en multipliant et en divisant par $n!$ :

$$P(X + Y = n) = \frac{e^{-(\lambda + \mu)}}{n!} \sum_{k=0}^{n} \binom{n}{k} \lambda^k \mu^{n-k} = e^{-(\lambda + \mu)} \frac{(\lambda + \mu)^n}{n!},$$

d'après la formule du binôme. Donc $X + Y$ suit la loi de Poisson de paramètre $\lambda + \mu$.
""",
    "Inégalité de Bienaymé-Tchebychev : combien de lancers pour estimer une proportion": r"""
Le nombre de piles $S_n$ suit la loi binomiale $\mathcal{B}\left(n, \frac{1}{2}\right)$, et $F_n = \dfrac{S_n}{n}$. Donc

$$E(F_n) = \frac{1}{2}, \qquad V(F_n) = \frac{V(S_n)}{n^2} = \frac{n/4}{n^2} = \frac{1}{4n}.$$

L'inégalité de Bienaymé-Tchebychev, avec un écart de $\frac{1}{10}$, donne

$$P\left( \left| F_n - \tfrac{1}{2} \right| \geq \tfrac{1}{10} \right) \leq \frac{V(F_n)}{(1/10)^2} = \frac{100}{4n} = \frac{25}{n}.$$

Ce majorant est inférieur ou égal à $\dfrac{1}{20}$ si et seulement si $n \geq 500$. Le plus petit entier est $n = 500$.

Cette inégalité est grossière : en réalité, une centaine de lancers suffit à peu près.
""",
    "Commutant d'une matrice diagonale à coefficients distincts": r"""
Soit $M = (m_{ij}) \in \mathcal{M}_n(\R)$. Multiplier à gauche par $D$ multiplie la ligne $i$ par $\lambda_i$, et multiplier à droite par $D$ multiplie la colonne $j$ par $\lambda_j$. Donc

$$(DM)_{ij} = \lambda_i m_{ij}, \qquad (MD)_{ij} = \lambda_j m_{ij}.$$

Ainsi $DM = MD$ si et seulement si $(\lambda_i - \lambda_j)\, m_{ij} = 0$ pour tous $i, j$.

- Si $i \neq j$, $\lambda_i - \lambda_j \neq 0$ par hypothèse : la condition équivaut à $m_{ij} = 0$.
- Si $i = j$, la condition est toujours vraie.

Donc $M$ commute avec $D$ si et seulement si $M$ est diagonale. L'espace des matrices diagonales a pour base $(E_{11}, \dots, E_{nn})$ : il est de dimension $n$.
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
    "Équation du plan tangent à une sphère en un point": r"""
$1^2 + 2^2 + 2^2 = 9$, donc $A \in S$.

On pose $f(x, y, z) = x^2 + y^2 + z^2$. La sphère $S$ est la surface de niveau $f = 9$. Le gradient $\nabla f(A) = (2, 4, 4)$ n'est pas nul : il est normal au plan tangent en $A$. Ce plan a pour équation

$$2(x - 1) + 4(y - 2) + 4(z - 2) = 0, \qquad \text{soit} \qquad x + 2y + 2z = 9.$$

**Vérification.** Le vecteur normal $(1, 2, 2)$ est $\overrightarrow{OA}$ : le plan tangent à une sphère est perpendiculaire au rayon. Sa distance au centre est $\dfrac{9}{\sqrt{1 + 4 + 4}} = 3$, le rayon de $S$.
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
