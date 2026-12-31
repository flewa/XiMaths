CORRIGES = {
    "Quand deux rotations de l'espace commutent-elles ?": r"""
**1.** On pose $P = \operatorname{Vect}(x)^{\perp}$, qui est un plan. Comme $f$ et $g$ sont des isométries qui fixent $x$, elles stabilisent $P$. Les endomorphismes induits sur $P$ sont des isométries de déterminant $1$, car $\det f = \det g = 1$ : ce sont des rotations du plan, et elles commutent. Donc $f \circ g$ et $g \circ f$ coïncident sur $P$ et sur $\operatorname{Vect}(x)$ : elles sont égales.

**2.** Une rotation de $E$ a toujours $1$ pour valeur propre. Si $f = \mathrm{id}$, un vecteur fixe non nul de $g$ convient. On raisonne de même si $g = \mathrm{id}$. On suppose donc $f, g \neq \mathrm{id}$. Leurs vecteurs fixes forment des droites $\operatorname{Vect}(x)$ et $\operatorname{Vect}(y)$, avec $x$ et $y$ unitaires.

Comme $f$ et $g$ commutent, $f(g(x)) = g(f(x)) = g(x)$. Donc $g(x) \in \operatorname{Vect}(x)$, et $g(x) = \pm x$.

- **Si $g(x) = x$**, on est dans le premier cas.
- **Si $g(x) = -x$**, alors $x$ et $y$ sont des vecteurs propres de $g$ pour $-1$ et $1$ : ils sont orthogonaux. De même, $f(y) = \pm y$, et $f(y) = y$ est impossible, car $y \notin \operatorname{Vect}(x)$. Donc $f(y) = -y$.

On pose $z = x \wedge y$, qui complète $(x, y)$ en une base orthonormée. Comme $f$ et $g$ sont des rotations, $f(z) = f(x) \wedge f(y) = -z$ et $g(z) = g(x) \wedge g(y) = -z$. Donc $f$ est la symétrie orthogonale par rapport à $\operatorname{Vect}(x)$, $g$ celle par rapport à $\operatorname{Vect}(y)$, et ces droites sont orthogonales.
""",
    r"$\|x\|^2 = \sum \langle x, e_k \rangle^2$ : une base orthonormée": r"""
**1.** Si $x$ est orthogonal à tous les $e_k$, l'hypothèse donne $\|x\|^2 = 0$, donc $x = 0$. L'orthogonal de $\operatorname{Vect}(e_1, \dots, e_p)$ est donc nul, et $E = \operatorname{Vect}(e_1, \dots, e_p)$. Ainsi $p \geqslant n$, donc $p = n$, et la famille est une base de $E$.

On applique l'hypothèse à $x = e_i$ : $\|e_i\|^2 = \displaystyle\sum_{k=1}^{n} \langle e_i, e_k \rangle^2 \geqslant \|e_i\|^4$. Comme $e_i \neq 0$, $\|e_i\| \leqslant 1$.

**2.** L'espace $H = \operatorname{Vect}(e_k, k \neq i)$ est un hyperplan. Soit $x$ un vecteur unitaire orthogonal à $H$. L'hypothèse et l'inégalité de Cauchy-Schwarz donnent

$$1 = \|x\|^2 = \langle x, e_i \rangle^2 \leqslant \|x\|^2 \|e_i\|^2 = \|e_i\|^2 \leqslant 1.$$

Toutes ces inégalités sont des égalités. Donc $\|e_i\| = 1$, et $e_i$ est colinéaire à $x$, d'après le cas d'égalité. Ainsi $e_i$ est orthogonal à $H$, c'est-à-dire à tous les $e_k$ pour $k \neq i$.

Ceci vaut pour tout $i$ : $(e_1, \dots, e_n)$ est une famille orthonormée de $n$ vecteurs, donc une base orthonormée de $E$.
""",
    r"Méthode des moindres carrés : $A^\top A x = A^\top b$": r"""
**1.** L'ensemble $F = \{Ax \mid x \in \R^p\}$ est un sous-espace vectoriel de dimension finie de $\R^n$. D'après le théorème de projection orthogonale, $y \in F \mapsto \|y - b\|_2$ admet un minimum, atteint en un unique $y_0 \in F$, qui est le projeté orthogonal de $b$ sur $F$.

Comme $\operatorname{rg}(A) = p$, l'application $x \mapsto Ax$ est injective. Il existe donc un unique $x_0 \in \R^p$ tel que $Ax_0 = y_0$, et c'est l'unique point où $f$ atteint son minimum.

**2.** Le projeté orthogonal est caractérisé par $y_0 \in F$ et $b - y_0 \in F^{\perp}$. Donc $x \in \R^p$ est égal à $x_0$ si et seulement si $b - Ax$ est orthogonal à $F$, c'est-à-dire

$$\forall z \in \R^p, \quad 0 = \langle Az, b - Ax \rangle = z^{\top} A^{\top} (b - Ax) = \langle z, A^{\top} b - A^{\top} A x \rangle.$$

Cela équivaut à $A^{\top} A x = A^{\top} b$. Donc $x_0$ est l'unique solution de cette équation.
""",
    r"Un sous-espace fermé de $\R[X]$ différent de son double orthogonal": r"""
**1.** $\varphi$ est bilinéaire et symétrique. De plus, $\varphi(P, P) = P(0)^2 + \displaystyle\int_0^1 P(t)^2\,\mathrm{d}t \geqslant 0$. Si $\varphi(P, P) = 0$, alors $\displaystyle\int_0^1 P^2 = 0$. La fonction $P^2$ est continue et positive, donc nulle sur $[0, 1]$. $P$ a une infinité de racines : $P = 0$.

**2.** Tout élément de $F$ est orthogonal à $F^{\perp}$, donc $F \subset (F^{\perp})^{\perp}$. De plus,

$$(F^{\perp})^{\perp} = \bigcap_{Q \in F^{\perp}} \{P \mid \varphi(P, Q) = 0\}.$$

D'après l'inégalité de Cauchy-Schwarz, chaque application $P \mapsto \varphi(P, Q)$ est continue. Donc $(F^{\perp})^{\perp}$ est une intersection de fermés : c'est un fermé qui contient $F$, donc $\overline{F}$.

**3. $F$ est fermé.** L'application $P \mapsto P(0)$ est linéaire, et $|P(0)| \leqslant \sqrt{\varphi(P, P)}$ : elle est continue. $F$ est son noyau, donc $\overline{F} = F$.

**$F^{\perp} = \{0\}$.** Soit $P \in F^{\perp}$. Le polynôme $Q = XP$ est dans $F$, donc $0 = \varphi(P, XP) = \displaystyle\int_0^1 t P(t)^2\,\mathrm{d}t$. La fonction $t \mapsto t P(t)^2$ est continue et positive, donc nulle sur $[0, 1]$, et $P = 0$.

Donc $(F^{\perp})^{\perp} = \R[X]$, alors que $\overline{F} = F$ ne contient pas le polynôme $1$. L'inclusion est stricte.
""",
    "Transformation de Cayley d'une matrice orthogonale": r"""
**1.** $I_n \in \mathcal{O}_n(\R)$. Si $M, N \in \mathcal{O}_n(\R)$, $(MN)^{\top} MN = N^{\top} M^{\top} M N = I_n$, et $M^{-1} = M^{\top}$ est orthogonale. C'est un sous-groupe de $\mathrm{GL}_n(\R)$.

**2.** Soit $A \in \mathcal{A}_n(\R)$. Pour toute colonne $X$, $X^{\top} A X$ est un réel égal à sa transposée $-X^{\top} A X$, donc nul. Si $(I_n + A) X = 0$, alors $0 = X^{\top} X + X^{\top} A X = \|X\|^2$, donc $X = 0$. Ainsi $I_n + A$ est inversible.

**3.** Soit $M \in \mathcal{O}_n(\R) \cap \Omega$. On utilise $M^{\top} = M^{-1}$. Les matrices ci-dessous commutent :

$$f(M)^{\top} = (I_n + M^{-1})^{-1} (I_n - M^{-1}) = \big( M^{-1}(M + I_n) \big)^{-1} M^{-1} (M - I_n) = (M + I_n)^{-1} (M - I_n) = -f(M).$$

On pose $N = f(M) \in \mathcal{A}_n(\R) \subset \Omega$. Alors $I_n + N = 2(I_n + M)^{-1}$ et $I_n - N = 2M(I_n + M)^{-1}$. Donc $f(N) = (I_n - N)(I_n + N)^{-1} = M$.

**4.** On raisonne par récurrence sur $n$. Pour $n = 1$, l'un des réels $m + 1$ et $m - 1$ n'est pas nul. Pour $n \geqslant 2$, soit $M'$ la matrice obtenue en supprimant la dernière ligne et la dernière colonne de $M$. Il existe $J'$ telle que $\det(M' + J') \neq 0$. Pour $\varepsilon \in \{-1, 1\}$ et $J = \operatorname{Diag}(J', \varepsilon)$, la linéarité par rapport à la dernière colonne donne

$$\det(M + J) = \det\big( M + \operatorname{Diag}(J', 0) \big) + \varepsilon \det(M' + J').$$

Cette fonction affine de $\varepsilon$, de pente non nulle, s'annule au plus une fois. L'une des deux valeurs de $\varepsilon$ convient.

**5.** On choisit $J$ telle que $\det(M + J) \neq 0$. On a $J^2 = I_n$, et $JM \in \mathcal{O}_n(\R)$. De plus, $I_n + JM = J(J + M)$ est inversible, donc $JM \in \Omega$. On pose $A = f(JM) \in \mathcal{A}_n(\R)$. D'après la question 3, $f(A) = JM$, donc $M = Jf(A)$.
""",
    "Polynômes d'Hermite : série génératrice et orthogonalité": r"""
**1.** Pour $x$ fixé, on fait le produit de Cauchy de deux séries absolument convergentes pour tout $t \in \R$ :

$$e^{xt} e^{-t^2/2} = \left( \sum_{p=0}^{+\infty} \frac{x^p}{p!} t^p \right) \left( \sum_{q=0}^{+\infty} \frac{(-1)^q}{2^q q!} t^{2q} \right).$$

Le coefficient de $t^n$ est $H_n(x) = \displaystyle\sum_{0 \leqslant q \leqslant n/2} \frac{(-1)^q}{2^q\, q!\, (n - 2q)!}\, x^{n-2q}$, polynomial en $x$. L'unicité vient de celle du développement en série entière, pour chaque $x$.

**2.** On dérive la formule : les termes pour lesquels $n - 2q = 0$ disparaissent, et

$$H_n'(x) = \sum_{0 \leqslant q \leqslant (n-1)/2} \frac{(-1)^q}{2^q\, q!\, (n - 1 - 2q)!}\, x^{n-1-2q} = H_{n-1}(x).$$

On dérive l'identité de départ par rapport à $t$ : $(x - t) \displaystyle\sum_{n=0}^{+\infty} H_n(x) t^n = \sum_{n=1}^{+\infty} n H_n(x) t^{n-1}$. Le coefficient de $t^n$, pour $n \geqslant 1$, donne $xH_n - H_{n-1} = (n + 1) H_{n+1}$.

**3.** $H_n$ est de degré $n$, donc $(H_n)$ est une base de $\R[X]$. On note $w(x) = e^{-x^2/2}$. D'après la question 2, et comme $H_1 = X H_0$, on a pour tout $n \geqslant 0$

$$(H_n w)' = (H_n' - XH_n) w = -(n + 1) H_{n+1} w.$$

Soient $m < n$. On intègre par parties. Les termes de bord sont nuls, car $w$ l'emporte sur les polynômes :

$$\langle H_m, H_n \rangle = -\frac{1}{n} \int_{-\infty}^{+\infty} H_m (H_{n-1} w)' = \frac{1}{n} \int_{-\infty}^{+\infty} H_m' H_{n-1} w.$$

Si $m = 0$, $H_0' = 0$ et le produit scalaire est nul. Sinon, il est égal à $\dfrac{1}{n} \langle H_{m-1}, H_{n-1} \rangle$. En répétant $m$ fois, on se ramène à $\langle H_0, H_{n-m} \rangle = 0$. Donc la base est orthogonale.
""",
    "Matrices normales de taille 3": r"""
**1.** Soient $x \in F^{\perp}$ et $y \in F$. Alors $\langle A^{\top} x, y \rangle = \langle x, Ay \rangle = 0$, car $Ay \in F$. Donc $A^{\top} x \in F^{\perp}$.

**2.** $\chi_A$ est de degré $3$ : $A$ a une valeur propre réelle $\lambda$. Soit $e$ un vecteur propre unitaire associé.

**$e$ est aussi vecteur propre de $A^{\top}$.** La matrice $C = A - \lambda I_3$ vérifie $C^{\top} C = C C^{\top}$, donc

$$\|C^{\top} e\|^2 = e^{\top} C C^{\top} e = e^{\top} C^{\top} C e = \|Ce\|^2 = 0.$$

Ainsi $A^{\top} e = \lambda e$.

**Le plan $P = \operatorname{Vect}(e)^{\perp}$ est stable par $A$ et par $A^{\top}$.** C'est la question 1, appliquée à $A^{\top}$ puis à $A$. Dans une base orthonormée $(e, e_2, e_3)$, $A$ a donc pour matrice $\begin{pmatrix} \lambda & 0 \\ 0 & B \end{pmatrix}$, avec $B = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ et $B^{\top} B = B B^{\top}$. Cette égalité s'écrit

$$b^2 = c^2 \qquad \text{et} \qquad (a - d)(b - c) = 0.$$

- **Si $b = c$**, $B$ est symétrique réelle, donc diagonalisable, et $A$ aussi.
- **Si $b \neq c$**, alors $c = -b \neq 0$ et $a = d$. On obtient la forme annoncée, avec $\alpha = a$ et $\beta = b \neq 0$.
""",
    "Valeurs propres de $(1 - t)A + tB$ pour deux matrices symétriques": r"""
On note $m$ la plus petite et $M$ la plus grande des valeurs propres de $A$ et de $B$. Comme $I$ est un intervalle qui contient $m$ et $M$, $[m, M] \subset I$.

**Encadrement.** Soit $X$ une colonne unitaire. D'après le théorème spectral, il existe une base orthonormée de vecteurs propres de $A$, de valeurs propres $\lambda_1, \dots, \lambda_n$. En notant $x_i$ les coordonnées de $X$ dans cette base,

$$X^{\top} A X = \sum_{i=1}^{n} \lambda_i x_i^2 \in [m, M], \qquad \text{car } \sum_{i=1}^{n} x_i^2 = 1.$$

De même, $X^{\top} B X \in [m, M]$.

**Conclusion.** Soit $t \in [0, 1]$. La matrice $C = (1 - t)A + tB$ est symétrique réelle. Soit $\mu$ une valeur propre de $C$, et $X$ un vecteur propre unitaire associé. Alors

$$\mu = X^{\top} C X = (1 - t)\, X^{\top} A X + t\, X^{\top} B X.$$

C'est une moyenne de deux éléments de $[m, M]$, donc $\mu \in [m, M] \subset I$.
""",
    "Différentielle de la distance à un sous-espace": r"""
**1.** Soit $(e_1, \dots, e_p)$ une base orthonormale de $F$. Alors $p_F(x) = \displaystyle\sum_{i=1}^{p} \langle x, e_i \rangle e_i$. En effet, ce vecteur est dans $F$, et, pour tout $j$, $\langle x - p_F(x), e_j \rangle = \langle x, e_j \rangle - \langle x, e_j \rangle = 0$, donc $x - p_F(x) \in F^{\perp}$.

**2.** On pose $q(x) = x - p_F(x)$. Alors $d_F(x) = \|q(x)\|$. Comme $F$ est de dimension finie, il est fermé : $E \setminus F$ est un ouvert, sur lequel $q(x) \neq 0$.

- **$q$ est linéaire**, et $\|q(x)\| \leqslant \|x\|$ d'après le théorème de Pythagore. Elle est donc continue, et égale à sa différentielle en tout point.
- **$N : y \mapsto \|y\|$ est différentiable sur $E \setminus \{0\}$.** En effet, $\|y + h\|^2 = \|y\|^2 + 2\langle y, h \rangle + \|h\|^2$, donc $y \mapsto \|y\|^2$ a pour différentielle $h \mapsto 2\langle y, h \rangle$. On compose avec la racine carrée, dérivable sur $\R_+^*$ : $\mathrm{d}N(y) \cdot h = \dfrac{\langle y, h \rangle}{\|y\|}$.

Par composition, $d_F$ est différentiable, et, pour $x \in E \setminus F$ et $h \in E$,

$$\mathrm{d}(d_F)(x) \cdot h = \frac{\langle q(x), q(h) \rangle}{\|q(x)\|} = \frac{\langle x - p_F(x), h \rangle}{d(x, F)},$$

car $q(x)$ est orthogonal à $p_F(h)$.
""",
    r"Minimum de $\int_0^{+\infty} (x^3 + ax^2 + bx + c)^2 e^{-2x}\,\mathrm{d}x$": r"""
**Existence.** Pour tout polynôme $P$, $x^2 P(x) e^{-2x} \to 0$ en $+\infty$, donc $x \mapsto P(x) e^{-2x}$ est intégrable sur $[0, +\infty[$. Donc $f$ est bien définie.

**Interprétation.** On munit $\R[X]$ du produit scalaire $\langle P, Q \rangle = \displaystyle\int_0^{+\infty} P(x) Q(x) e^{-2x}\,\mathrm{d}x$. Alors $f(a, b, c) = \|X^3 + aX^2 + bX + c\|^2$. Le minimum est le carré de la distance de $X^3$ au sous-espace $\R_2[X]$. Il est atteint pour l'unique polynôme unitaire $P_0$ de degré $3$ orthogonal à $\R_2[X]$.

**Calcul.** On pose $u = 2x$. On cherche $L = u^3 + \alpha u^2 + \beta u + \gamma$ orthogonal à $1, u, u^2$ pour le poids $e^{-u}$. Comme $\displaystyle\int_0^{+\infty} u^k e^{-u}\,\mathrm{d}u = k!$, on obtient le système

$$\begin{cases} 2\alpha + \beta + \gamma = -6 \\ 6\alpha + 2\beta + \gamma = -24 \\ 24\alpha + 6\beta + 2\gamma = -120, \end{cases}$$

dont la solution est $(\alpha, \beta, \gamma) = (-9, 18, -6)$. Comme $L$ est orthogonal à $1, u, u^2$,

$$\int_0^{+\infty} L(u)^2 e^{-u}\,\mathrm{d}u = \int_0^{+\infty} u^3 L(u) e^{-u}\,\mathrm{d}u = 720 - 9 \cdot 120 + 18 \cdot 24 - 6 \cdot 6 = 36.$$

On revient à $x$ : $P_0(x) = \dfrac{1}{8} L(2x) = x^3 - \dfrac{9}{2} x^2 + \dfrac{9}{2} x - \dfrac{3}{4}$, et

$$\min f = \int_0^{+\infty} \frac{L(2x)^2}{64} e^{-2x}\,\mathrm{d}x = \frac{1}{128} \int_0^{+\infty} L(u)^2 e^{-u}\,\mathrm{d}u = \frac{36}{128} = \frac{9}{32}.$$
""",
    r"Inégalité de Hilbert pour les matrices $\left(\frac{1}{i + j + 1}\right)$": r"""
**1.** L'intégrale vaut $2\pi$ si $p = q$, et $\left[ \dfrac{e^{i(p-q)\theta}}{i(p - q)} \right]_{-\pi}^{\pi} = 0$ sinon.

**2.** Par linéarité, il suffit de le vérifier pour $P = X^k$ :

$$\int_0^{\pi} e^{i(k+1)\theta}\,\mathrm{d}\theta = \frac{(-1)^{k+1} - 1}{i(k + 1)} = i\, \frac{1 - (-1)^{k+1}}{k + 1} = i \int_{-1}^{1} t^k\,\mathrm{d}t.$$

**3.** On pose $P = \displaystyle\sum_{k=0}^{n} a_k X^k$. Comme $\dfrac{1}{i + j + 1} = \displaystyle\int_0^1 t^{i+j}\,\mathrm{d}t$, la somme est égale à $\displaystyle\int_0^1 P(t)^2\,\mathrm{d}t$. On applique la question 2 à $P^2$ :

$$\int_0^1 P(t)^2\,\mathrm{d}t \leqslant \int_{-1}^{1} P(t)^2\,\mathrm{d}t = \left| \int_0^{\pi} P(e^{i\theta})^2 e^{i\theta}\,\mathrm{d}\theta \right| \leqslant \int_0^{\pi} |P(e^{i\theta})|^2\,\mathrm{d}\theta.$$

Comme $P$ est à coefficients réels, $|P(e^{-i\theta})| = |P(e^{i\theta})|$. La dernière intégrale vaut donc

$$\frac{1}{2} \int_{-\pi}^{\pi} |P(e^{i\theta})|^2\,\mathrm{d}\theta = \frac{1}{2} \sum_{0 \leqslant p, q \leqslant n} a_p a_q \int_{-\pi}^{\pi} e^{i(p-q)\theta}\,\mathrm{d}\theta = \pi \sum_{k=0}^{n} a_k^2.$$

**4.** $H$ est symétrique réelle, donc diagonalisable. Soit $\lambda$ une valeur propre, et $A = (a_0, \dots, a_n)$ un vecteur propre associé. Avec les notations précédentes, $P \neq 0$ et

$$\lambda \|A\|^2 = A^{\top} H A = \int_0^1 P(t)^2\,\mathrm{d}t > 0.$$

De plus, la première inégalité de la question 3 est stricte, car $\displaystyle\int_{-1}^{0} P(t)^2\,\mathrm{d}t > 0$. Donc $\lambda \|A\|^2 < \pi \|A\|^2$. Ainsi $0 < \lambda < \pi$.
""",
    "Trouver un endomorphisme $u$ avec $u(x_0) = a$ et $u^*(x_0) = b$": r"""
**Condition nécessaire.** Si $u$ existe, alors $\langle a, x_0 \rangle = \langle u(x_0), x_0 \rangle = \langle x_0, u^*(x_0) \rangle = \langle x_0, b \rangle$.

**Condition suffisante.** On suppose $\langle a, x_0 \rangle = \langle b, x_0 \rangle$. Tout $x \in E$ s'écrit de façon unique $x = t x_0 + y$, avec $t \in \R$ et $y \in \operatorname{Vect}(x_0)^{\perp}$. On pose

$$u(x) = t a + \frac{\langle y, b \rangle}{\|x_0\|^2}\, x_0.$$

$u$ est linéaire, et $u(x_0) = a$. De plus, pour tout $x = t x_0 + y$,

$$\langle u(x), x_0 \rangle = t \langle a, x_0 \rangle + \langle y, b \rangle = t \langle x_0, b \rangle + \langle y, b \rangle = \langle x, b \rangle.$$

Or $\langle u(x), x_0 \rangle = \langle x, u^*(x_0) \rangle$. Donc $\langle x, u^*(x_0) - b \rangle = 0$ pour tout $x \in E$, et $u^*(x_0) = b$.

**Conclusion.** Un tel endomorphisme existe si et seulement si $\langle a, x_0 \rangle = \langle b, x_0 \rangle$.
""",
    "$n + 1$ vecteurs unitaires de même produit scalaire négatif": r"""
**1.** Comme $E$ est de dimension finie, $\dim H^{\perp} = n - (n - 1) = 1$. Donc $H^{\perp} = \operatorname{Vect}(a)$ avec $a \neq 0$, et $H = (H^{\perp})^{\perp} = \operatorname{Vect}(a)^{\perp}$.

**2.** La famille a $n + 1$ vecteurs dans un espace de dimension $n$ : elle est liée. Il existe $(t_0, \dots, t_n) \neq 0$ tel que $\displaystyle\sum_{j=0}^{n} t_j x_j = 0$. On fait le produit scalaire avec $x_i$ :

$$t_i + \alpha \sum_{j \neq i} t_j = 0, \qquad \text{soit} \qquad (1 - \alpha) t_i = -\alpha s, \quad \text{où } s = \sum_{j=0}^{n} t_j.$$

Comme $\alpha < 0$, $1 - \alpha \neq 0$ : tous les $t_i$ sont égaux à un même réel $t \neq 0$. Alors $s = (n + 1)t$, et $1 - \alpha = -\alpha(n + 1)$. Donc $\alpha = -\dfrac{1}{n}$.

**3.** On se place dans $\R^{n+1}$, muni de sa base canonique $(e_0, \dots, e_n)$. On pose $u = \displaystyle\frac{1}{n + 1} \sum_{k=0}^{n} e_k$ et $y_i = e_i - u$. Ces vecteurs sont dans l'hyperplan des vecteurs dont la somme des coordonnées est nulle, qui est un espace euclidien de dimension $n$, donc isométrique à $E$. On calcule

$$\langle y_i, y_j \rangle = \delta_{ij} - \frac{1}{n + 1}, \qquad \text{donc} \qquad \|y_i\|^2 = \frac{n}{n + 1}.$$

Les vecteurs $x_i = \sqrt{\dfrac{n + 1}{n}}\, y_i$ sont unitaires, et $\langle x_i, x_j \rangle = -\dfrac{1}{n}$ pour $i \neq j$.
""",
    "Plus grande valeur propre de la matrice de Hilbert": r"""
**1.** On suppose qu'il existe $c \in [a, b]$ tel que $f(c) > 0$. Par continuité, $f \geqslant \dfrac{f(c)}{2}$ sur un segment contenant $c$, de longueur $\eta > 0$. Comme $f$ est positive, $\displaystyle\int_a^b f \geqslant \frac{\eta f(c)}{2} > 0$ : c'est contradictoire.

**2.** $M_n$ est symétrique. Pour $x \in \R^n$, comme $\dfrac{1}{i + j - 1} = \displaystyle\int_0^1 t^{i-1} t^{j-1}\,\mathrm{d}t$,

$$x^{\top} M_n x = \int_0^1 \left( \sum_{i=1}^{n} x_i t^{i-1} \right)^2 \mathrm{d}t \geqslant 0.$$

Si cette quantité est nulle, la question 1 montre que le polynôme $\displaystyle\sum x_i t^{i-1}$ est nul sur $[0, 1]$, donc $x = 0$.

**3.** Dans une base orthonormée de vecteurs propres, de valeurs propres $\lambda_i$, $x^{\top} M_n x = \displaystyle\sum \lambda_i x_i'^2$ et $\|x\|^2 = \displaystyle\sum x_i'^2$. On encadre chaque $\lambda_i$ par $\lambda_{\min}$ et $\lambda_{\max}$.

**4.** Soit $x \in F$. On note $|x|$ le vecteur de coordonnées $|x_i|$. Les coefficients $m_{ij}$ de $M_n$ sont strictement positifs, donc

$$\lambda_{\max} \|x\|^2 = x^{\top} M_n x = \sum_{i, j} m_{ij} x_i x_j \leqslant \sum_{i, j} m_{ij} |x_i| |x_j| = |x|^{\top} M_n |x| \leqslant \lambda_{\max} \|x\|^2.$$

Il y a donc égalité partout, et $\displaystyle\sum_{i, j} m_{ij} \big( |x_i x_j| - x_i x_j \big) = 0$. Tous les termes sont positifs, donc nuls : $x_i x_j \geqslant 0$ pour tous $i, j$.

**5.** Soit $x \in F$ non nul. Quitte à changer $x$ en $-x$, ses coordonnées sont positives. Alors $\lambda_{\max} x_1 = \displaystyle\sum_{j=1}^{n} m_{1j} x_j > 0$, donc $x_1 \neq 0$. La forme linéaire $x \mapsto x_1$ est donc injective sur $F$, et $\dim F \leqslant 1$. Comme $F \neq \{0\}$, $\dim F = 1$.
""",
    r"L'opérateur de différence $u \mapsto (u_{n+1} - u_n)$ sur les suites": r"""
**1.** $D$ est linéaire, à valeurs dans $E$. Elle n'est pas injective : $D(u) = 0$ si et seulement si $u$ est constante. Elle est surjective : pour $v \in E$, la suite $u_n = \displaystyle\sum_{k=0}^{n-1} v_k$ vérifie $D(u) = v$.

**2.** $D(u) = \lambda u$ équivaut à $u_{n+1} = (1 + \lambda) u_n$ pour tout $n$, soit $u_n = (1 + \lambda)^n u_0$. Tout réel $\lambda$ est donc valeur propre, et le sous-espace propre associé est la droite dirigée par la suite $\left( (1 + \lambda)^n \right)_{n \in \N}$. Pour $\lambda = -1$, c'est la suite $(1, 0, 0, \dots)$.

**3.** Si $u \in F$, $(u_{n+1} - u_n)^2 \leqslant 2u_{n+1}^2 + 2u_n^2$, terme général d'une série convergente. Donc $D(u) \in F$.

**4.** Pour $u \in F \setminus \{0\}$, $\dfrac{\langle u, D(u) \rangle}{\|u\|^2} = r(u) - 1$, avec $r(u) = \dfrac{1}{\|u\|^2} \displaystyle\sum_{n=0}^{+\infty} u_n u_{n+1}$.

**On a $|r(u)| < 1$.** D'après l'inégalité de Cauchy-Schwarz,

$$\left| \sum_{n=0}^{+\infty} u_n u_{n+1} \right| \leqslant \left( \sum_{n=0}^{+\infty} u_n^2 \right)^{1/2} \left( \sum_{n=1}^{+\infty} u_n^2 \right)^{1/2} \leqslant \|u\|^2.$$

S'il y avait égalité, la seconde inégalité donnerait $u_0 = 0$. La première donnerait $u_{n+1} = \mu u_n$ pour tout $n$, avec un même réel $\mu$, donc $u = 0$ : c'est exclu.

**Toutes les valeurs de $]-1, 1[$ sont atteintes.** Pour $r \in \,]-1, 1[$, la suite $u_n = r^n$ est dans $F$, et $\displaystyle\sum u_n u_{n+1} = r \sum r^{2n} = r \|u\|^2$.

Donc $H = \,]-2, 0[$.
""",
    "Endomorphismes du plan qui conservent $xx' - yy'$": r"""
**1.** $\mathrm{id} \in G$. Soit $f \in G$. Si $f(u) = 0$, alors $B(u, v) = B(0, f(v)) = 0$ pour tout $v$. Avec $v = (1, 0)$ puis $v = (0, 1)$, on obtient $u = 0$. Donc $f$ est injective, et $f \in \mathrm{GL}(E)$. Si $f, g \in G$, alors $f \circ g \in G$, et $B(f^{-1}(u), f^{-1}(v)) = B(u, v)$ en appliquant la définition à $f^{-1}(u)$ et $f^{-1}(v)$.

**2.** En notant $U, V$ les colonnes associées à $u, v$, $B(u, v) = U^{\top} A V$. Donc $f \in G$ si et seulement si $U^{\top} (M_f^{\top} A M_f) V = U^{\top} A V$ pour toutes colonnes $U, V$, c'est-à-dire $M_f^{\top} A M_f = A$.

**3.** On pose $M_f = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ et $\delta = \det M_f$. En prenant le déterminant dans $M_f^{\top} A M_f = A$, $\delta^2 = 1$. Comme $A^2 = I_2$, l'égalité s'écrit $M_f^{-1} = A M_f^{\top} A$, soit

$$\delta \begin{pmatrix} d & -b \\ -c & a \end{pmatrix} = \begin{pmatrix} a & -c \\ -b & d \end{pmatrix}.$$

Donc $d = \delta a$, $b = \delta c$, et $\delta = ad - bc = \delta(a^2 - c^2)$ donne $a^2 - c^2 = 1$. On note $\varepsilon = \pm 1$ le signe de $a$, et $t$ le réel tel que $\operatorname{sh} t = \varepsilon c$. Alors $a = \varepsilon \operatorname{ch} t$, et

$$M_f = \varepsilon \begin{pmatrix} \operatorname{ch} t & \delta \operatorname{sh} t \\ \operatorname{sh} t & \delta \operatorname{ch} t \end{pmatrix}, \qquad \varepsilon, \delta \in \{-1, 1\}, \quad t \in \R.$$

Réciproquement, on vérifie que ces matrices conviennent.

**4.** Si $\delta = 1$, $M_f$ est symétrique réelle : $f$ est diagonalisable, de valeurs propres $\varepsilon e^t$ et $\varepsilon e^{-t}$. Si $\delta = -1$, la trace est nulle et le déterminant vaut $-1$ : le polynôme caractéristique est $X^2 - 1$, scindé à racines simples, et $f$ est diagonalisable. Donc $f$ est toujours diagonalisable.
""",
    r"Exponentielle d'un endomorphisme antisymétrique de $\R^3$": r"""
**1.** Si $a = 0$, $f = 0$ et $g = \mathrm{id}$. On suppose $a \neq 0$, et on pose $\alpha = \|a\|$. Soit $(e_1, e_2, e_3)$ une base orthonormée directe avec $e_1 = \dfrac{a}{\alpha}$. Alors

$$f(e_1) = 0, \qquad f(e_2) = \alpha\, e_1 \wedge e_2 = \alpha e_3, \qquad f(e_3) = \alpha\, e_1 \wedge e_3 = -\alpha e_2.$$

La matrice de $f$ est $\begin{pmatrix} 0 & 0 \\ 0 & \alpha J \end{pmatrix}$, avec $J = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$. Comme $J^2 = -I_2$, on sépare les termes pairs et impairs :

$$\exp(\alpha J) = \sum_{k=0}^{+\infty} \frac{(-1)^k \alpha^{2k}}{(2k)!} I_2 + \sum_{k=0}^{+\infty} \frac{(-1)^k \alpha^{2k+1}}{(2k + 1)!} J = \begin{pmatrix} \cos \alpha & -\sin \alpha \\ \sin \alpha & \cos \alpha \end{pmatrix}.$$

L'exponentielle se calcule bloc par bloc. Donc $g$ est la rotation d'axe dirigé et orienté par $a$, et d'angle $\|a\|$.

**2.** La matrice de $u$ dans la base canonique est antisymétrique, donc de la forme

$$\begin{pmatrix} 0 & -a_3 & a_2 \\ a_3 & 0 & -a_1 \\ -a_2 & a_1 & 0 \end{pmatrix}.$$

C'est la matrice de $x \mapsto a \wedge x$, avec $a = (a_1, a_2, a_3)$. D'après la question 1, si $u \neq 0$, $v = \exp(u)$ est la rotation d'axe dirigé et orienté par $a$, d'angle $\sqrt{a_1^2 + a_2^2 + a_3^2}$. Si $u = 0$, $v = \mathrm{id}$.
""",
    "Valeurs propres extrêmes d'une matrice tridiagonale": r"""
$A$ est symétrique réelle. D'après le théorème spectral, il existe une base orthonormée de vecteurs propres, de valeurs propres $\lambda_1 \leqslant \dots \leqslant \lambda_n$. Pour toute colonne $X$ de coordonnées $x_1', \dots, x_n'$ dans cette base,

$$X^{\top} A X = \sum_{i=1}^{n} \lambda_i x_i'^2, \qquad \text{donc} \qquad \lambda_1 \|X\|^2 \leqslant X^{\top} A X \leqslant \lambda_n \|X\|^2.$$

On note $(e_1, \dots, e_n)$ la base canonique. Il suffit de bien choisir $X$.

**Avec $X = e_1 + e_2$**, $\|X\|^2 = 2$, et $X^{\top} A X$ est la somme des quatre premiers coefficients $k + 1 + 1 + k = 2(k + 1)$. Donc $2(k + 1) \leqslant 2\lambda_n$, et $\displaystyle\max_{\lambda \in \operatorname{Sp} A} \lambda \geqslant k + 1$.

**Avec $X = e_1 - e_2$**, $\|X\|^2 = 2$ et $X^{\top} A X = k - 1 - 1 + k = 2(k - 1)$. Donc $2\lambda_1 \leqslant 2(k - 1)$, et $\displaystyle\min_{\lambda \in \operatorname{Sp} A} \lambda \leqslant k - 1$.
""",
    "Matrices circulantes de taille 3 et rotations": r"""
**1.** Les lignes de $A$ sont orthonormées si et seulement si $a^2 + b^2 + c^2 = 1$ et $ab + bc + ca = 0$. De plus,

$$\det A = a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca).$$

Si $A$ est orthogonale, $\det A = a + b + c$. Donc $A \in SO_3(\R)$ si et seulement si $a + b + c = 1$ et $ab + bc + ca = 0$, car alors $a^2 + b^2 + c^2 = 1^2 - 2 \cdot 0 = 1$.

D'après les relations entre coefficients et racines, cela signifie que $a, b, c$ sont les racines de $X^3 - X^2 + t$, avec $t = -abc$. Il reste à savoir quand ce polynôme a trois racines réelles, avec multiplicité. On étudie $h(x) = x^2 - x^3$, de dérivée $x(2 - 3x)$ : $h$ décroît sur $]-\infty, 0]$, croît sur $\left[0, \dfrac{2}{3}\right]$ de $0$ à $\dfrac{4}{27}$, puis décroît. L'équation $h(x) = t$ a trois solutions réelles, comptées avec multiplicité, si et seulement si $t \in I = \left[0, \dfrac{4}{27}\right]$.

**2.** On pose $u = (1, 1, 1)$. Alors $Au = (a + b + c) u$ : la droite $\operatorname{Vect}(u)$ est stable. Chaque colonne de $A$ a pour somme $a + b + c$, donc la somme des coordonnées de $AX$ est $(a + b + c)(x + y + z)$ : le plan d'équation $x + y + z = 0$ est stable.

**3.** Si $A \in SO_3(\R)$, $Au = u$ : c'est une rotation d'axe dirigé et orienté par $u$. Son angle $\theta$ vérifie

$$1 + 2\cos \theta = \operatorname{tr} A = 3a, \qquad \cos \theta = \frac{3a - 1}{2}.$$

La partie antisymétrique $\dfrac{A - A^{\top}}{2}$ est la matrice de $x \mapsto \sin \theta\, \dfrac{u}{\sqrt{3}} \wedge x$. En comparant les coefficients $(1, 2)$, $\dfrac{b - c}{2} = -\dfrac{\sin \theta}{\sqrt{3}}$, donc $\sin \theta = \dfrac{\sqrt{3}}{2}(c - b)$.
""",
    r"L'ordre $A \preceq B$ sur les matrices symétriques": r"""
**1.**

- **Réflexivité** : $A - A = 0 \in \mathcal{S}_n^+(\R)$.
- **Antisymétrie** : si $A \preceq B$ et $B \preceq A$, alors $X^{\top}(B - A)X = 0$ pour tout $X$. Toutes les valeurs propres de la matrice symétrique $B - A$ sont nulles, donc $B = A$.
- **Transitivité** : si $A \preceq B \preceq C$, alors $C - A = (C - B) + (B - A) \in \mathcal{S}_n^+(\R)$.

**2.** On munit $\mathcal{S}_n(\R)$ de la norme subordonnée à la norme euclidienne. Pour $A$ symétrique, $\|A\| = \displaystyle\max_{\lambda \in \operatorname{Sp} A} |\lambda| = \max_{\|X\| = 1} |X^{\top} A X|$.

Si $\|A\| \leqslant c$ pour tout $A$ d'une partie, alors $-c I_n \preceq A \preceq c I_n$ : la partie est minorée et majorée. Réciproquement, si $A_1 \preceq A \preceq A_2$, alors, pour $\|X\| = 1$, $X^{\top} A_1 X \leqslant X^{\top} A X \leqslant X^{\top} A_2 X$, donc $\|A\| \leqslant \max(\|A_1\|, \|A_2\|)$.

**3.** Soit $(A_k)$ croissante et majorée par $B$. Pour tout $X$, la suite réelle $(X^{\top} A_k X)$ est croissante et majorée par $X^{\top} B X$ : elle converge. Or

$$X^{\top} A_k Y = \frac{1}{4} \left( (X + Y)^{\top} A_k (X + Y) - (X - Y)^{\top} A_k (X - Y) \right),$$

donc $(X^{\top} A_k Y)$ converge pour tous $X, Y$. En prenant des vecteurs de la base canonique, chaque coefficient de $A_k$ converge.

**4.** Soit $R \in \mathcal{S}_n^{++}(\R)$ telle que $R^2 = B^{-1}$. On pose $C = RAR \in \mathcal{S}_n^{++}(\R)$. Pour tout $X$,

$$X^{\top} C X = (RX)^{\top} A (RX) \leqslant (RX)^{\top} B (RX) = X^{\top} X,$$

car $RBR = I_n$. Les valeurs propres de $C$ sont donc dans $]0, 1]$, et celles de $C^{-1} = R^{-1} A^{-1} R^{-1}$ sont supérieures ou égales à $1$. Ainsi $I_n \preceq C^{-1}$. En multipliant à gauche et à droite par $R$, qui est symétrique, $R^2 \preceq R C^{-1} R$, c'est-à-dire $B^{-1} \preceq A^{-1}$.
""",
    r"Endomorphismes de la forme $v \circ v^* - v^* \circ v$": r"""
**1.** $(v \circ v^*)^* = v \circ v^*$ et $(v^* \circ v)^* = v^* \circ v$, donc $u^* = u$. De plus, $\operatorname{tr}(v \circ v^*) = \operatorname{tr}(v^* \circ v)$, donc $\operatorname{tr} u = 0$.

**2.** D'après le théorème spectral, il existe une base orthonormée $(e_1, e_2)$ dans laquelle la matrice de $u$ est $\operatorname{Diag}(\alpha, -\alpha)$. On pose $f_1 = \dfrac{e_1 + e_2}{\sqrt{2}}$ et $f_2 = \dfrac{e_1 - e_2}{\sqrt{2}}$. Cette base est orthonormée, et $u(f_1) = \alpha f_2$, $u(f_2) = \alpha f_1$ : la matrice a la forme voulue.

Soit $v$ l'endomorphisme de matrice $V = \begin{pmatrix} \alpha & -1/2 \\ 1/2 & 0 \end{pmatrix}$ dans cette base. Alors

$$V V^{\top} - V^{\top} V = \begin{pmatrix} \alpha^2 + \frac{1}{4} & \frac{\alpha}{2} \\ \frac{\alpha}{2} & \frac{1}{4} \end{pmatrix} - \begin{pmatrix} \alpha^2 + \frac{1}{4} & -\frac{\alpha}{2} \\ -\frac{\alpha}{2} & \frac{1}{4} \end{pmatrix} = \begin{pmatrix} 0 & \alpha \\ \alpha & 0 \end{pmatrix}.$$

**3.** Soit $(e_1, \dots, e_n)$ une base orthonormée de vecteurs propres de $u$, de valeurs propres $\lambda_i$. On pose $e = \dfrac{1}{\sqrt{n}} \displaystyle\sum_{i=1}^{n} e_i$, qui est unitaire. Alors $\langle e, u(e) \rangle = \dfrac{1}{n} \displaystyle\sum_{i=1}^{n} \lambda_i = 0$.

On complète $e$ en une base orthonormée. La matrice de $u$ y est symétrique, de premier coefficient $\langle e, u(e) \rangle = 0$ : elle a la forme annoncée. De plus, $B$ est symétrique, de trace nulle.

**4.** On montre par récurrence sur $n \geqslant 1$ que toute matrice symétrique réelle de trace nulle s'écrit $V V^{\top} - V^{\top} V$. Pour $n = 1$, elle est nulle et $V = 0$ convient.

Pour $n \geqslant 2$, d'après la question 3 et l'hypothèse de récurrence, on se ramène à $\begin{pmatrix} 0 & L \\ L^{\top} & B \end{pmatrix}$, avec $B = W W^{\top} - W^{\top} W$. Remplacer $W$ par $W + sI_{n-1}$, avec $s \in \R$, ne change pas $W W^{\top} - W^{\top} W$. On peut donc supposer $W + W^{\top}$ inversible. On pose, pour $y \in \R^{n-1}$,

$$V = \begin{pmatrix} 0 & y^{\top} \\ -y & W \end{pmatrix}, \qquad V V^{\top} - V^{\top} V = \begin{pmatrix} 0 & y^{\top}(W + W^{\top}) \\ (W + W^{\top}) y & W W^{\top} - W^{\top} W \end{pmatrix}.$$

On choisit $y = (W + W^{\top})^{-1} L^{\top}$. On obtient la matrice voulue, ce qui achève la récurrence.
""",
    r"Réduction de la matrice $AB^\top + BA^\top$": r"""
**1.** $M^{\top} = BA^{\top} + AB^{\top} = M$. $M$ est symétrique réelle, donc diagonalisable.

**2.** Pour $X \in \R^n$, $MX = \langle B, X \rangle A + \langle A, X \rangle B$. Comme $(A, B)$ est libre, $MX = 0$ si et seulement si $\langle A, X \rangle = \langle B, X \rangle = 0$. Donc $\ker M = \operatorname{Vect}(A, B)^{\perp}$, de dimension $n - 2$, et $\operatorname{rg} M = 2$.

**3.** Comme $n \geqslant 3$, $0$ est valeur propre, de sous-espace propre $\operatorname{Vect}(A, B)^{\perp}$. Il reste à étudier $M$ sur le plan $\operatorname{Vect}(A, B)$. On pose $p = \langle A, B \rangle$. Alors

$$MA = pA + \|A\|^2 B, \qquad MB = \|B\|^2 A + pB.$$

On calcule l'image de $\|B\| A \pm \|A\| B$ :

$$M \big( \|B\| A \pm \|A\| B \big) = \big( p \pm \|A\| \|B\| \big) \big( \|B\| A \pm \|A\| B \big).$$

Ces deux vecteurs ne sont pas nuls. D'après l'inégalité de Cauchy-Schwarz, qui est stricte ici, $p + \|A\| \|B\| > 0$ et $p - \|A\| \|B\| < 0$. On a donc trouvé deux valeurs propres non nulles et distinctes :

- $\langle A, B \rangle + \|A\| \|B\|$, de sous-espace propre la droite dirigée par $\|B\| A + \|A\| B$ ;
- $\langle A, B \rangle - \|A\| \|B\|$, de sous-espace propre la droite dirigée par $\|B\| A - \|A\| B$.

La somme des dimensions est $(n - 2) + 1 + 1 = n$ : il n'y en a pas d'autre.
""",
    r"Maximum de $\operatorname{tr}(M^\top U)$ sur le groupe orthogonal": r"""
**1. Théorème spectral.** Si $S$ est une matrice symétrique réelle, il existe $P$ orthogonale et $D$ diagonale réelle telles que $S = P D P^{\top}$.

$\mathcal{S}_n^+(\R)$ est l'ensemble des matrices symétriques réelles $S$ telles que $X^{\top} S X \geqslant 0$ pour tout $X \in \R^n$. Si $S \in \mathcal{S}_n^+(\R)$ et $SX = \lambda X$ avec $\|X\| = 1$, alors $\lambda = X^{\top} S X \geqslant 0$. Réciproquement, si les valeurs propres sont positives, on pose $Y = P^{\top} X$, et $X^{\top} S X = Y^{\top} D Y = \displaystyle\sum \lambda_i y_i^2 \geqslant 0$.

**2.** $\mathcal{O}_n(\R)$ est fermé, comme image réciproque de $\{I_n\}$ par $U \mapsto U^{\top} U$, qui est continue. Il est borné, car ses coefficients sont dans $[-1, 1]$. C'est donc un compact. L'application $\varphi$ est linéaire, donc continue : elle atteint son maximum.

**3.** Pour $t \in \R$, $\exp(tA)^{\top} = \exp(-tA) = \exp(tA)^{-1}$, donc $\exp(tA) U_0 \in \mathcal{O}_n(\R)$ et $\psi$ est bien définie. L'application $t \mapsto \exp(tA)$ est dérivable, de dérivée $A \exp(tA)$. Donc $\psi$ est continue et dérivable, et

$$\psi'(0) = \operatorname{tr}(M^{\top} A U_0).$$

De plus, $\psi$ admet un maximum en $0$, car $\psi(t) \leqslant \varphi(U_0) = \psi(0)$. Donc $\psi'(0) = 0$.

**4. $S$ est symétrique.** Pour tout $A \in \mathcal{A}_n(\R)$, $0 = \operatorname{tr}(U_0 M^{\top} A) = \operatorname{tr}(S^{\top} A)$. Donc $S$ est orthogonale à $\mathcal{A}_n(\R)$ pour le produit scalaire $(M, N) \mapsto \operatorname{tr}(M^{\top} N)$. L'orthogonal de $\mathcal{A}_n(\R)$ est $\mathcal{S}_n(\R)$, donc $S$ est symétrique.

**$S$ est positive.** Soit $X$ un vecteur propre unitaire de $S$, de valeur propre $\lambda$. La matrice $R = I_n - 2XX^{\top}$ est orthogonale. Comme $M^{\top} = U_0^{\top} S$,

$$\varphi(RU_0) = \operatorname{tr}(U_0^{\top} S R U_0) = \operatorname{tr}(SR) = \operatorname{tr}(S) - 2X^{\top} S X = \varphi(U_0) - 2\lambda.$$

Or $\varphi(RU_0) \leqslant \varphi(U_0)$, donc $\lambda \geqslant 0$. Ainsi $S \in \mathcal{S}_n^+(\R)$, et $M = SU_0$ est le produit cherché.
""",
    r"Comparer les normes $|P(a)| + \max|P'|$ sur $\R[X]$": r"""
**1.** $N_a$ est bien définie, car $P'$ est continue sur le segment $[-1, 1]$. L'homogénéité et l'inégalité triangulaire sont immédiates. Si $N_a(P) = 0$, $P'$ est nul sur $[-1, 1]$, donc $P' = 0$ et $P$ est constant. Comme $P(a) = 0$, $P = 0$.

**2.** On suppose $a \neq b$ ; si $a = b$, les normes sont égales.

**Si $a$ et $b$ sont dans $[-1, 1]$**, l'inégalité des accroissements finis donne $|P(b)| \leqslant |P(a)| + |b - a| \displaystyle\max_{[-1, 1]} |P'|$. Donc

$$N_b(P) \leqslant (1 + |b - a|)\, N_a(P),$$

et de même en échangeant $a$ et $b$ : les normes sont équivalentes.

**Si l'un des deux n'est pas dans $[-1, 1]$**, on suppose, quitte à les échanger, que $|b| \geqslant |a|$. Alors $|b| > 1$. On pose $P_n(x) = \displaystyle\int_a^x t^{2n}\,\mathrm{d}t$. Alors $P_n(a) = 0$ et $\displaystyle\max_{[-1, 1]} |P_n'| = 1$, donc $N_a(P_n) = 1$. En revanche,

$$N_b(P_n) \geqslant |P_n(b)| = \frac{|b^{2n+1} - a^{2n+1}|}{2n + 1} \longrightarrow +\infty.$$

C'est clair si $|a| < |b|$. Si $a = -b$, le numérateur vaut $2|b|^{2n+1}$. Les normes ne sont donc pas équivalentes.

**Conclusion.** $N_a$ et $N_b$ sont équivalentes si et seulement si $a = b$, ou bien $a$ et $b$ sont tous deux dans $[-1, 1]$.
""",
    r"Différentielle de $X \mapsto \operatorname{tr}(X^2)$ et inégalité des accroissements finis": r"""
**1.** La trace est une forme linéaire sur un espace de dimension finie : elle est continue. Il existe donc une constante $C$ qui convient.

**2.** Pour $X, H \in E$, $g(X + H) = X^2 + XH + HX + H^2$. L'application $H \mapsto XH + HX$ est linéaire, et $\|H^2\| \leqslant \|H\|^2$, donc $H^2 = o(\|H\|)$. Ainsi $g$ est différentiable, et

$$\mathrm{d}g(X) \cdot H = XH + HX.$$

**3.** $f = \operatorname{tr} \circ g$, et la trace est linéaire. Donc $f$ est différentiable, et

$$\mathrm{d}f(X) \cdot H = \operatorname{tr}(XH + HX) = 2\operatorname{tr}(XH).$$

**4.** Pour $X, H \in E$, $|\mathrm{d}f(X) \cdot H| = 2|\operatorname{tr}(XH)| \leqslant 2C \|XH\| \leqslant 2C \|X\| \|H\|$.

On pose $h(t) = f(B + t(A - B))$ pour $t \in [0, 1]$. Cette fonction est dérivable, et $h'(t) = \mathrm{d}f(X_t) \cdot (A - B)$, avec $X_t = (1 - t)B + tA$. Comme $\|X_t\| \leqslant (1 - t)\|B\| + t\|A\| \leqslant \max(\|A\|, \|B\|)$,

$$|h'(t)| \leqslant 2C \max(\|A\|, \|B\|)\, \|A - B\|.$$

L'inégalité des accroissements finis, appliquée à $h$ entre $0$ et $1$, donne le résultat, car $h(1) - h(0) = \operatorname{tr}(A^2) - \operatorname{tr}(B^2)$.
""",
    "La jauge d'un convexe compact symétrique est une norme": r"""
On munit $E$ d'une norme $\|\cdot\|$. Toutes les normes de $E$ sont équivalentes.

**1.** Une norme est une application $N : E \to \R_+$ telle que $N(x) = 0$ seulement si $x = 0$, $N(\mu x) = |\mu| N(x)$ et $N(x + y) \leqslant N(x) + N(y)$.

**2. $C$ contient une boule de centre $0$.** Il existe $x_0$ et $r > 0$ tels que $B(x_0, r) \subset C$. Si $\|h\| < r$, $x_0 + h$ et $-x_0 + h = -(x_0 - h)$ sont dans $C$, donc leur milieu $h$ aussi.

De plus, $C$ est borné : $C \subset \overline{B}(0, R)$. Soit $x \neq 0$. Si $\lambda > \dfrac{\|x\|}{r}$, $\dfrac{x}{\lambda} \in C$ ; si $\dfrac{x}{\lambda} \in C$, $\|x\| \leqslant \lambda R$. Donc

$$\frac{\|x\|}{R} \leqslant j_C(x) \leqslant \frac{\|x\|}{r}.$$

Ainsi $j_C$ est à valeurs réelles et positive, et $j_C(x) = 0$ si et seulement si $x = 0$, car $0 \in C$. Pour $\mu > 0$, $\dfrac{x}{\lambda} \in C$ équivaut à $\dfrac{\mu x}{\mu\lambda} \in C$, donc $j_C(\mu x) = \mu j_C(x)$. Par symétrie de $C$, $j_C(-x) = j_C(x)$. Donc $j_C(\mu x) = |\mu| j_C(x)$ pour tout $\mu \in \R$.

**3.** Si $x \in C$, $\lambda = 1$ convient, donc $j_C(x) \leqslant 1$. Réciproquement, soit $x \neq 0$ avec $j = j_C(x) \leqslant 1$. Il existe $\lambda_n \to j$ tels que $\dfrac{x}{\lambda_n} \in C$. Comme $C$ est fermé, $\dfrac{x}{j} \in C$. Alors $x = j \cdot \dfrac{x}{j} + (1 - j) \cdot 0 \in C$ par convexité.

**4.** C'est clair si $x$ ou $y$ est nul. Sinon, on pose $s = j_C(x)$ et $t = j_C(y)$. D'après la question 3, $\dfrac{x}{s}, \dfrac{y}{t} \in C$. Par convexité, $\dfrac{x + y}{s + t} = \dfrac{s}{s + t} \cdot \dfrac{x}{s} + \dfrac{t}{s + t} \cdot \dfrac{y}{t} \in C$, donc $j_C(x + y) \leqslant s + t$.

**5.** $j_C$ est donc une norme, continue car équivalente à $\|\cdot\|$. On pose $f(0) = 0$ et $f(x) = \dfrac{j_C(x)}{\|x\|}\, x$ pour $x \neq 0$. Alors $\|f(x)\| = j_C(x)$, et $f$ est continue, y compris en $0$. Elle est bijective, de réciproque $y \mapsto \dfrac{\|y\|}{j_C(y)}\, y$, prolongée par $0$ en $0$.

D'après la question 3, $C = \{j_C \leqslant 1\}$, donc $f(C) = \overline{B}(0, 1)$. L'intérieur de $C$ est $\{j_C < 1\}$ : cet ensemble est un ouvert inclus dans $C$, et, si $j_C(x) = 1$, les points $\left(1 + \dfrac{1}{n}\right)x$ ne sont pas dans $C$ et tendent vers $x$. Donc $f(C \setminus \mathring{C}) = f(\{j_C = 1\}) = S(0, 1)$.
""",
    "Normes subordonnées sur l'espace des fonctions de classe $C^n$": r"""
**1.** $\pi_n$ est un maximum de semi-normes, donc homogène et vérifiant l'inégalité triangulaire. Si $\pi_n(f) = 0$, $\|f\|_{\infty} = 0$ et $f = 0$. C'est une norme.

La dérivée $k$-ième de $x \mapsto x^n$ est $\dfrac{n!}{(n - k)!} x^{n-k}$, de norme $\dfrac{n!}{(n - k)!}$, maximale pour $k = n$. Donc $\pi_n(x \mapsto x^n) = n!$.

**2.** $A_n(f)$ est de classe $\mathcal{C}^n$, et $A_n$ est linéaire. D'après la formule de Leibniz, pour $0 \leqslant k \leqslant n$,

$$A_n(f)^{(k)}(x) = x f^{(k)}(x) + k f^{(k-1)}(x),$$

le second terme étant absent pour $k = 0$. Donc $\|A_n(f)^{(k)}\|_{\infty} \leqslant (1 + k) \pi_n(f)$, et $\pi_n(A_n(f)) \leqslant (n + 1) \pi_n(f)$. Ainsi $A_n$ est continu, de norme au plus $n + 1$.

**La valeur est atteinte.** On prend $f(x) = e^{x-1}$. Toutes ses dérivées sont égales à $f$, et $\|f\|_{\infty} = 1$, donc $\pi_n(f) = 1$. De plus, $A_n(f)^{(n)}(1) = f(1) + n f(1) = n + 1$. Donc la norme subordonnée est $n + 1$.

**3.** La fonction $(x, t) \mapsto f'(xt)$ admet des dérivées partielles par rapport à $x$ jusqu'à l'ordre $n - 1$, égales à $t^k f^{(k+1)}(xt)$, continues sur le compact $[-1, 1] \times [0, 1]$, donc bornées. D'après le théorème de dérivation sous l'intégrale, $B_n(f) \in E_{n-1}$, et, pour $0 \leqslant k \leqslant n - 1$,

$$B_n(f)^{(k)}(x) = \int_0^1 t^k f^{(k+1)}(xt)\,\mathrm{d}t, \qquad \|B_n(f)^{(k)}\|_{\infty} \leqslant \frac{\|f^{(k+1)}\|_{\infty}}{k + 1} \leqslant \pi_n(f).$$

$B_n$ est linéaire, et $\pi_{n-1}(B_n(f)) \leqslant \pi_n(f)$ : elle est continue, de norme au plus $1$. Pour $f(x) = x$, $\pi_n(f) = 1$, et $B_n(f)$ est la fonction constante $1$, de norme $1$. Donc la norme subordonnée est $1$.
""",
    "Deux normes sur l'espace des suites bornées": r"""
**1.** Pour $u \in E$, $\dfrac{|u_n|}{2^n} \leqslant \dfrac{N_{\infty}(u)}{2^n}$, donc $N(u)$ est bien défini et $N(u) \leqslant 2N_{\infty}(u)$. L'homogénéité, l'inégalité triangulaire et la séparation se vérifient directement.

Elles ne sont pas équivalentes. Soit $u^{(p)}$ la suite dont le seul terme non nul est celui d'indice $p$, égal à $1$. Alors $N_{\infty}(u^{(p)}) = 1$ et $N(u^{(p)}) = \dfrac{1}{2^p} \to 0$.

**2.** On note $F$ cet ensemble. C'est un sous-espace vectoriel de $E$, différent de $E$.

**Intérieur.** On suppose que $F$ contient une boule $B(u, r)$, avec $r > 0$. Pour $v \in E$ non nul, $u + \dfrac{r}{2N_{\infty}(v)} v \in F$, donc $v \in F$, et $F = E$ : c'est faux. L'intérieur de $F$ est vide.

**Adhérence.** C'est l'ensemble des suites de limite nulle.

- Si $u_n \to 0$, la suite $u^{(p)}$ obtenue en remplaçant par $0$ les termes d'indice $n \geqslant p$ est dans $F$, et $N_{\infty}(u - u^{(p)}) = \displaystyle\sup_{n \geqslant p} |u_n| \to 0$.
- Si $u \in \overline{F}$ et $\varepsilon > 0$, il existe $v \in F$ telle que $N_{\infty}(u - v) \leqslant \varepsilon$. À partir d'un certain rang, $v_n = 0$, donc $|u_n| \leqslant \varepsilon$. Ainsi $u_n \to 0$.

**3.** On note $P$ cet ensemble.

**Intérieur.** C'est $\{u \in E \mid \inf u_n > 0\}$.

- Si $\delta = \inf u_n > 0$ et $N_{\infty}(v - u) < \delta$, alors $v_n > u_n - \delta \geqslant 0$ pour tout $n$. Donc $B(u, \delta) \subset P$.
- Si $u \in P$ et $\inf u_n = 0$, soit $r > 0$. Il existe $n$ tel que $u_n < r$. La suite $v = u - r$ vérifie $N_{\infty}(v - u) = r$ et $v_n < 0$, donc $v \notin P$. Ainsi $u$ n'est pas intérieur à $P$.

**Adhérence.** C'est l'ensemble des suites bornées à valeurs positives ou nulles. Cet ensemble est fermé, car la convergence pour $N_{\infty}$ entraîne celle de chaque terme, et il contient $P$. Réciproquement, si $u_n \geqslant 0$ pour tout $n$, la suite $u + \dfrac{1}{p}$ est dans $P$ et tend vers $u$ quand $p \to +\infty$.
""",
    "Projection sur un convexe compact d'un espace euclidien": r"""
**1. Théorème.** Une fonction continue $f$, à valeurs réelles, sur un compact non vide $K$, est bornée et atteint ses bornes.

**Démonstration.** On pose $M = \displaystyle\sup_K f \in \R \cup \{+\infty\}$. Il existe une suite $(x_n)$ de $K$ telle que $f(x_n) \to M$. Comme $K$ est compact, une sous-suite converge vers un point $a \in K$. Par continuité, $M = f(a)$. Donc $M$ est fini et atteint. On applique ce résultat à $-f$ pour la borne inférieure.

**2. Existence.** La fonction $c \mapsto \|x - c\|$ est continue sur le compact non vide $C$ : elle atteint son minimum.

**Unicité.** On note $d = d(x, C)$. Soient $y, z \in C$ tels que $\|x - y\| = \|x - z\| = d$. Par convexité, $m = \dfrac{y + z}{2} \in C$. L'identité du parallélogramme donne

$$d^2 \leqslant \|x - m\|^2 = \frac{\|x - y\|^2 + \|x - z\|^2}{2} - \frac{\|y - z\|^2}{4} = d^2 - \frac{\|y - z\|^2}{4}.$$

Donc $y = z$.

**3.** On suppose $y = p(x)$. Soient $c \in C$ et $t \in \,]0, 1]$. Comme $y + t(c - y) \in C$,

$$\|x - y\|^2 \leqslant \|x - y - t(c - y)\|^2 = \|x - y\|^2 - 2t\langle x - y, c - y \rangle + t^2 \|c - y\|^2.$$

On divise par $t$ et on fait tendre $t$ vers $0$ : $\langle x - y, c - y \rangle \leqslant 0$.

Réciproquement, si cette condition est vraie, alors, pour tout $c \in C$, $\|x - c\|^2 = \|x - y\|^2 - 2\langle x - y, c - y \rangle + \|c - y\|^2 \geqslant \|x - y\|^2$. Donc $y = p(x)$.

**4.** Soient $x, x' \in E$. On applique la question 3 en $x$ avec $c = p(x')$, et en $x'$ avec $c = p(x)$ :

$$\langle x - p(x), p(x') - p(x) \rangle \leqslant 0, \qquad \langle x' - p(x'), p(x) - p(x') \rangle \leqslant 0.$$

En additionnant, $\|p(x) - p(x')\|^2 \leqslant \langle x - x', p(x) - p(x') \rangle \leqslant \|x - x'\| \|p(x) - p(x')\|$, d'après l'inégalité de Cauchy-Schwarz. Donc $\|p(x) - p(x')\| \leqslant \|x - x'\|$ : $p$ est $1$-lipschitzienne, donc continue.
""",
    "L'ensemble des matrices de rang $p$ : connexité, adhérence, intérieur": r"""
**1.** Multiplier par des matrices inversibles ne change pas le rang. Réciproquement, si $M$ est de rang $r$, on choisit une base $(e_{r+1}, \dots, e_n)$ de $\ker M$, complétée en une base $(e_1, \dots, e_n)$ de $\C^n$. La famille $(Me_1, \dots, Me_r)$ est libre, et on la complète en une base. Dans ces deux bases, la matrice devient $J_r = \begin{pmatrix} I_r & 0 \\ 0 & 0 \end{pmatrix}$. Donc $M$ et $N$, de même rang, sont toutes deux équivalentes à $J_r$.

**2.** Soient $a \neq b$ dans $\C \setminus F$. Pour $s \in \R$, on pose $m_s = \dfrac{a + b}{2} + is(b - a)$, point de la médiatrice de $[a, b]$, et on considère la ligne brisée $a, m_s, b$. Deux telles lignes n'ont en commun que $a$ et $b$. Chaque point de $F$ est donc sur l'une d'elles au plus. Comme $F$ est fini et qu'il y a une infinité de lignes, l'une d'elles évite $F$.

**3. $\mathrm{GL}_n(\C)$ est connexe par arcs.** Soit $P \in \mathrm{GL}_n(\C)$. La fonction $z \mapsto \det\big( (1 - z)I_n + zP \big)$ est polynomiale, et non nulle en $0$ et en $1$. L'ensemble $F$ de ses zéros est fini. D'après la question 2, il existe un chemin continu $\gamma$ de $0$ à $1$ dans $\C \setminus F$. Alors $t \mapsto (1 - \gamma(t))I_n + \gamma(t)P$ relie $I_n$ à $P$ dans $\mathrm{GL}_n(\C)$.

D'après la question 1, $R_p$ est l'image de $\mathrm{GL}_n(\C) \times \mathrm{GL}_n(\C)$, connexe par arcs, par l'application continue $(P, Q) \mapsto PJ_pQ$. Il est donc connexe par arcs.

**4. Adhérence.** C'est l'ensemble des matrices de rang au plus $p$.

- Cet ensemble est fermé : il est défini par la nullité de tous les mineurs d'ordre $p + 1$, qui sont des fonctions continues.
- Si $M = PJ_rQ$ avec $r \leqslant p$, alors $M = \displaystyle\lim_{k \to +\infty} P\left( J_r + \frac{1}{k}(J_p - J_r) \right)Q$, et ces matrices sont de rang $p$.

**Intérieur.** Si $p = n$, $R_n = \mathrm{GL}_n(\C)$ est ouvert, comme image réciproque de $\C^*$ par le déterminant : il est égal à son intérieur. Si $p < n$, l'intérieur est vide. En effet, pour $M \in R_p$, $M - \dfrac{1}{k}I_n$ est inversible pour $k$ assez grand, et tend vers $M$ : toute boule de centre $M$ contient des matrices de rang $n$.
""",
    "Lemme de Riesz et sphère unité en dimension infinie": r"""
**1.** Si $x \in A$, $d(x, A) = 0$. Réciproquement, si $d(x, A) = 0$, il existe une suite $(a_n)$ de $A$ telle que $\|x - a_n\| \to 0$. Donc $x$ est limite d'éléments de $A$, qui est fermé, et $x \in A$.

**2.** Soit $y \in E \setminus F$. On pose $d = d(y, F)$. D'après la question 1, $d > 0$. Comme $\delta < 1$, $\dfrac{d}{\delta} > d$ : il existe $f \in F$ tel que $\|y - f\| \leqslant \dfrac{d}{\delta}$. On pose

$$x = \frac{y - f}{\|y - f\|},$$

qui est unitaire. Pour tout $z \in F$, $f + \|y - f\| z \in F$, donc

$$\|x - z\| = \frac{\big\| y - (f + \|y - f\| z) \big\|}{\|y - f\|} \geqslant \frac{d}{\|y - f\|} \geqslant \delta.$$

Ainsi $d(x, F) \geqslant \delta$.

**3.** On construit par récurrence une suite de vecteurs unitaires. On choisit $x_1$ unitaire. Si $x_1, \dots, x_n$ sont construits, $F_n = \operatorname{Vect}(x_1, \dots, x_n)$ est de dimension finie, donc fermé et différent de $E$. D'après la question 2, avec $\delta = \dfrac{1}{2}$, il existe $x_{n+1}$ unitaire tel que $d(x_{n+1}, F_n) \geqslant \dfrac{1}{2}$.

Pour $m < n$, $x_m \in F_{n-1}$, donc $\|x_n - x_m\| \geqslant \dfrac{1}{2}$. Aucune sous-suite de $(x_n)$ n'est convergente, car les termes d'une suite convergente se rapprochent les uns des autres. La sphère unité n'est donc pas compacte.
""",
    r"Les sous-groupes discrets de $\C^*$": r"""
**1.** On suppose $G \cap K$ infini. Il existe une suite $(g_n)$ d'éléments distincts de $G \cap K$. Comme $K$ est compact, on peut en extraire une sous-suite, notée encore $(g_n)$, qui converge vers $\ell \in K \subset \C^*$. Alors $g_{n+1} g_n^{-1} \to \ell \ell^{-1} = 1$. Or $g_{n+1} g_n^{-1}$ est dans $G$ et différent de $1$. Cela contredit l'existence d'un voisinage $V$ de $1$ tel que $V \cap G = \{1\}$.

**2.** $\mathbb{U}$ est un compact de $\C^*$, donc $G \cap \mathbb{U}$ est un groupe fini. On note $m$ son ordre. D'après le théorème de Lagrange, tous ses éléments vérifient $z^m = 1$ : il est inclus dans le groupe $\mathbb{U}_m$ des racines $m$-ièmes de l'unité, qui a $m$ éléments. Donc $G \cap \mathbb{U} = \mathbb{U}_m$, qui est cyclique.

**3.** Il existe $g \in G$ tel que $|g| \neq 1$. Alors $g$ ou $g^{-1}$ est dans $\Lambda$, donc $\Lambda \neq \varnothing$. Soit $z_0 \in \Lambda$. L'ensemble $K = \{z \in \C \mid 1 \leqslant |z| \leqslant |z_0|\}$ est un compact de $\C^*$, donc $G \cap K$ est fini. Ainsi $\Lambda \cap K$ est fini et contient $z_0$ : il a un élément $r$ de module minimal, et $|r|$ est minimal dans $\Lambda$.

Soit $g \in G$. On choisit $n \in \Z$ tel que $|r|^n \leqslant |g| < |r|^{n+1}$, et on pose $h = g r^{-n} \in G$. Alors $1 \leqslant |h| < |r|$. Par minimalité, $h \notin \Lambda$, donc $|h| = 1$ et $h \in G \cap \mathbb{U} = \mathbb{U}_m$. Ainsi

$$G = \{\zeta r^n \mid \zeta \in \mathbb{U}_m, \ n \in \Z\}.$$

Réciproquement, pour tout $m \geqslant 1$ et tout $r$ de module strictement supérieur à $1$, cet ensemble est un sous-groupe de $\C^*$ qui vérifie l'hypothèse.
""",
    "Rayon spectral et limite de $N(A^k)^{1/k}$": r"""
**1.** Pour $n \geqslant 2$, non : la matrice $E_{12}$ n'est pas nulle, et sa seule valeur propre est $0$, donc $\rho(E_{12}) = 0$. (Pour $n = 1$, $\rho$ est le module, qui est une norme.)

**2.** Soit $\lambda$ une valeur propre de $A$ de module $\rho(A)$, et $X \neq 0$ tel que $AX = \lambda X$. Alors $A^k X = \lambda^k X$, donc $|\lambda|^k \|X\| \leqslant |\!|\!|A^k|\!|\!|\, \|X\|$. On simplifie par $\|X\| > 0$ et on prend la racine $k$-ième.

**3. Si $\rho(B) < 1$, alors $B^k \to 0$.** D'après la décomposition de Dunford, $B = D + N$, avec $D$ diagonalisable de mêmes valeurs propres que $B$, $N^n = 0$ et $DN = ND$. Pour $k \geqslant n$, $B^k = \displaystyle\sum_{j=0}^{n-1} \binom{k}{j} D^{k-j} N^j$. Dans une base de diagonalisation de $D$, les coefficients de $\dbinom{k}{j} D^{k-j}$ sont majorés par $k^j \rho(B)^{k-j}$, qui tend vers $0$. La somme a $n$ termes, donc $B^k \to 0$.

**Pour la norme d'opérateur.** Soit $\varepsilon > 0$. On applique ce résultat à $B = \dfrac{A}{\rho(A) + \varepsilon}$. Pour $k$ assez grand, $|\!|\!|B^k|\!|\!| \leqslant 1$, c'est-à-dire $|\!|\!|A^k|\!|\!| \leqslant (\rho(A) + \varepsilon)^k$. Avec la question 2,

$$\rho(A) \leqslant |\!|\!|A^k|\!|\!|^{1/k} \leqslant \rho(A) + \varepsilon.$$

**Pour une norme $N$ quelconque.** En dimension finie, il existe $\alpha, \beta > 0$ tels que $\alpha |\!|\!|\cdot|\!|\!| \leqslant N \leqslant \beta |\!|\!|\cdot|\!|\!|$. Donc $\alpha^{1/k} |\!|\!|A^k|\!|\!|^{1/k} \leqslant N(A^k)^{1/k} \leqslant \beta^{1/k} |\!|\!|A^k|\!|\!|^{1/k}$. Comme $\alpha^{1/k}$ et $\beta^{1/k}$ tendent vers $1$, $N(A^k)^{1/k} \to \rho(A)$.
""",
    "L'ensemble des polynômes unitaires scindés est fermé": r"""
**1.** C'est la norme infinie sur les coordonnées dans la base $(1, X, \dots, X^d)$.

**2.** Soit $(z_k)$ une suite d'éléments de $Y$. Si l'une de ses valeurs est prise une infinité de fois, une sous-suite est constante, donc convergente dans $Y$. Sinon, chaque élément de $Y$ n'est pris qu'un nombre fini de fois. On construit alors une sous-suite de la forme $(y_{n_j})_j$ avec $n_j$ strictement croissante, qui converge vers $\ell \in Y$. Donc $Y$ est compact.

**3.** Soit $(f(x_n))$ une suite d'éléments de $f(F)$, avec $x_n \in F$, qui converge vers $y \in E'$. D'après la question 2, $K = \{f(x_n) \mid n \in \N\} \cup \{y\}$ est compact, donc $f^{-1}(K)$ aussi. Il contient tous les $x_n$ : une sous-suite $(x_{\varphi(n)})$ converge vers un point $x$. Comme $F$ est fermé, $x \in F$. Par continuité, $f(x) = \lim f(x_{\varphi(n)}) = y$. Donc $y \in f(F)$.

**4.** On note $m \leqslant d$ le degré de $P$ : $P = X^m + \displaystyle\sum_{k=0}^{m-1} p_k X^k$. Si $P(x) = 0$ et $|x| > 1$, alors

$$|x|^m \leqslant \|P\| \sum_{k=0}^{m-1} |x|^k = \|P\|\, \frac{|x|^m - 1}{|x| - 1} \leqslant \|P\|\, \frac{|x|^m}{|x| - 1}.$$

On simplifie par $|x|^m$ : $|x| - 1 \leqslant \|P\|$.

**Conclusion.** On pose $f : (x_1, \dots, x_d) \in \R^d \mapsto \displaystyle\prod_{i=1}^{d} (X - x_i) \in \R_d[X]$. Elle est continue, car les coefficients du produit sont polynomiaux en les $x_i$. Son image est l'ensemble des polynômes unitaires de degré $d$ scindés sur $\R$. Soit $K$ un compact de $\R_d[X]$, borné par $M$. $f^{-1}(K)$ est fermé, et ses éléments vérifient $|x_i| \leqslant M + 1$ pour tout $i$ : il est borné, donc compact. D'après la question 3, appliquée au fermé $\R^d$, l'image de $f$ est fermée.
""",
    "Norme d'une forme linéaire continue et distance à son noyau": r"""
On note $d = d(x_0, \ker f)$. Comme $f$ est continue, $\ker f$ est fermé. Il ne contient pas $x_0$, donc $d > 0$.

**1.** Pour $h \in \ker f$, $|f(x_0)| = |f(x_0 - h)| \leqslant \|f\|_{\mathrm{op}} \|x_0 - h\|$. En prenant la borne inférieure sur $h$, $|f(x_0)| \leqslant \|f\|_{\mathrm{op}}\, d$.

Réciproquement, soit $x \notin \ker f$. Le vecteur $h = x_0 - \dfrac{f(x_0)}{f(x)} x$ est dans $\ker f$, donc

$$d \leqslant \|x_0 - h\| = \frac{|f(x_0)|}{|f(x)|} \|x\|, \qquad \text{soit} \qquad |f(x)| \leqslant \frac{|f(x_0)|}{d} \|x\|.$$

C'est encore vrai si $x \in \ker f$. Donc $\|f\|_{\mathrm{op}} \leqslant \dfrac{|f(x_0)|}{d}$, d'où l'égalité.

**2. Le premier énoncé entraîne le second.** On pose $y = x_0 - \dfrac{f(x_0)}{f(a)} a \in \ker f$. Alors $\|x_0 - y\| = \dfrac{|f(x_0)|}{|f(a)|} = \dfrac{|f(x_0)|}{\|f\|_{\mathrm{op}}} = d$.

**Le second entraîne le premier.** On pose $a = \dfrac{x_0 - y}{\|x_0 - y\|}$, qui est unitaire. Alors $|f(a)| = \dfrac{|f(x_0)|}{d} = \|f\|_{\mathrm{op}}$.

**3.** $\Phi$ est linéaire, et $|\Phi(u)| \leqslant \displaystyle\int_{-1}^{1} |u(t)|\,\mathrm{d}t \leqslant 2\|u\|_{\infty}$. Donc $\Phi$ est continue, et $\|\Phi\|_{\mathrm{op}} \leqslant 2$.

Pour $n \geqslant 1$, soit $u_n$ la fonction continue égale à $-1$ sur $\left[ -1, -\dfrac{1}{n} \right]$, à $1$ sur $\left[ \dfrac{1}{n}, 1 \right]$, et à $nt$ entre les deux. Alors $\|u_n\|_{\infty} = 1$ et

$$\Phi(u_n) = 2\int_0^1 u_n(t)\,\mathrm{d}t = 2\left( 1 - \frac{1}{2n} \right) \longrightarrow 2.$$

Donc $\|\Phi\|_{\mathrm{op}} = 2$.
""",
    r"Les normes $\sup_{[-1, 1]} |PQ|$ sur $\R[X]$": r"""
**1.** L'homogénéité et l'inégalité triangulaire viennent de celles de la norme infinie. Si $\|P\|_Q = 0$, le polynôme $PQ$ est nul sur $[-1, 1]$, donc $PQ = 0$. Comme $Q \neq 0$, $P = 0$.

**2.** La fonction $|Q|$ est continue et strictement positive sur le segment $[-1, 1]$. Elle a un minimum $m > 0$ et un maximum $M$. Donc $m\|P\|_1 \leqslant \|P\|_Q \leqslant M\|P\|_1$ pour tout $P$.

**3.** On pose $P = 1 - \dfrac{(X - c)^2}{4}$. Alors $P(c) = 1$ et $P'(c) = 0$. Pour $x \in [-1, 1]$ différent de $c$, $0 < (x - c)^2 \leqslant 4$, donc $0 \leqslant P(x) < 1$.

**4.** Soit $\varepsilon > 0$. Comme $Q(c) = 0$, il existe $\eta > 0$ tel que $|Q(x)| \leqslant \varepsilon$ pour tout $x \in [-1, 1]$ vérifiant $|x - c| \leqslant \eta$. On note $M = \displaystyle\max_{[-1, 1]} |Q|$.

- Si $|x - c| \leqslant \eta$, $|P(x)^n Q(x)| \leqslant \varepsilon$.
- Si $|x - c| \geqslant \eta$, $0 \leqslant P(x) \leqslant 1 - \dfrac{\eta^2}{4} = q < 1$, donc $|P(x)^n Q(x)| \leqslant q^n M$.

Pour $n$ assez grand, $q^n M \leqslant \varepsilon$, et $\|P^n\|_Q \leqslant \varepsilon$. Donc $\|P^n\|_Q \to 0$.

**5.** Les normes sont équivalentes si et seulement si $Q$ n'a pas de racine dans $[-1, 1]$. La question 2 donne un sens. Réciproquement, si $Q$ a une racine $c \in [-1, 1]$, le polynôme $P$ de la question 3 vérifie $\|P^n\|_1 \geqslant P(c)^n = 1$ et $\|P^n\|_Q \to 0$ : les normes ne sont pas équivalentes.
""",
    r"Un sous-espace de fonctions continues où $\|f\|_\infty \leqslant C\|f\|_2$": r"""
**1.** Soit $f_n : t \mapsto t^n$. Alors $\|f_n\|_{\infty} = 1$ et $\|f_n\|_2 = \dfrac{1}{\sqrt{2n + 1}} \to 0$. Aucune constante $C$ ne convient pour $E$, donc $F \neq E$.

**2.** La fonction $\displaystyle\sum_{i=1}^{n} a_i f_i$ est dans $F$. Comme la famille est orthonormale, $\left\| \displaystyle\sum_{i=1}^{n} a_i f_i \right\|_2 = \sqrt{\displaystyle\sum_{i=1}^{n} a_i^2}$. On applique l'hypothèse.

**3.** On fixe $x \in [0, 1]$. On applique la question 2 avec $a_i = f_i(x)$, et on évalue en $x$ :

$$\sum_{i=1}^{n} f_i(x)^2 \leqslant C \sqrt{\sum_{i=1}^{n} f_i(x)^2}, \qquad \text{donc} \qquad \sum_{i=1}^{n} f_i(x)^2 \leqslant C^2.$$

Cette inégalité est vraie pour tout $x \in [0, 1]$. On l'intègre :

$$n = \sum_{i=1}^{n} \|f_i\|_2^2 = \int_0^1 \sum_{i=1}^{n} f_i(x)^2\,\mathrm{d}x \leqslant C^2.$$

Toute famille orthonormale finie de $F$ a donc au plus $C^2$ éléments. Si $\dim F$ était strictement supérieure à $C^2$, ou infinie, le procédé de Gram-Schmidt fournirait une famille orthonormale de plus de $C^2$ éléments. Donc $F$ est de dimension finie, et $\dim F \leqslant C^2$.
""",
}
