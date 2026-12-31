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
}
