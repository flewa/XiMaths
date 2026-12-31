CORRIGES = {
    "Le groupe des polynômes en une matrice nilpotente de terme constant 1": r"""
**Les éléments de $G$ sont inversibles.** Soit $P \in \C[X]$ tel que $P(0) = 1$. On écrit $P = 1 + R$, avec $R(0) = 0$, donc $R = XS$. La matrice $R(N) = N S(N)$ est nilpotente, car $N$ et $S(N)$ commutent : $R(N)^n = N^n S(N)^n = 0$. On calcule

$$\big(I_n + R(N)\big) \sum_{k=0}^{n-1} (-1)^k R(N)^k = I_n - (-1)^n R(N)^n = I_n.$$

Donc $P(N)$ est inversible, et $P(N)^{-1} = T(N)$, avec $T = \displaystyle\sum_{k=0}^{n-1} (-R)^k$.

**$G$ est un sous-groupe.**

- $I_n \in G$, avec $P = 1$.
- Si $P(0) = Q(0) = 1$, alors $P(N) Q(N) = (PQ)(N)$ et $(PQ)(0) = 1$ : $G$ est stable par produit.
- Avec les notations précédentes, $T(0) = 1$, car $R(0) = 0$. Donc $P(N)^{-1} = T(N) \in G$.
""",
    r"Deux matrices qui engendrent $SL_2(\Z)$": r"""
**1.** $I_2 \in SL_2(\Z)$. Un produit de matrices entières de déterminant $1$ est entier, de déterminant $1$. Si $M = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ avec $ad - bc = 1$, alors $M^{-1} = \begin{pmatrix} d & -b \\ -c & a \end{pmatrix} \in SL_2(\Z)$. C'est un sous-groupe de $\mathrm{GL}_2(\R)$.

**2.** On note $S$ et $T$ les deux matrices, et $H$ le sous-groupe qu'elles engendrent. Pour $k \in \Z$, $T^k = \begin{pmatrix} 1 & k \\ 0 & 1 \end{pmatrix}$. De plus, $S^2 = -I_2$, donc $-I_2 \in H$. On calcule

$$T^k \begin{pmatrix} a & b \\ c & d \end{pmatrix} = \begin{pmatrix} a + kc & b + kd \\ c & d \end{pmatrix}, \qquad S \begin{pmatrix} a & b \\ c & d \end{pmatrix} = \begin{pmatrix} c & d \\ -a & -b \end{pmatrix}.$$

On montre par récurrence forte sur $|c|$ que $M \in H$.

- **Si $c = 0$**, $ad = 1$, donc $a = d = \pm 1$. Alors $M = T^b$ ou $M = -T^{-b}$, et $M \in H$.
- **Si $c \neq 0$**, on effectue la division euclidienne $a = qc + r$, avec $0 \leqslant r < |c|$. La première colonne de $T^{-q} M$ est $\begin{pmatrix} r \\ c \end{pmatrix}$, donc celle de $S T^{-q} M$ est $\begin{pmatrix} c \\ -r \end{pmatrix}$, avec $|-r| < |c|$. Par hypothèse de récurrence, $S T^{-q} M \in H$, donc $M \in H$.

C'est l'algorithme d'Euclide appliqué à la première colonne.
""",
    "Les faux nombres premiers et leurs facteurs": r"""
**1.** On suppose $n$ pair. Comme $n$ n'est pas premier, $n \geqslant 4$. L'entier $a = -1$ est premier avec $n$, et $a^{n-1} = -1$ car $n - 1$ est impair. Donc $-1 \equiv 1 \pmod n$, c'est-à-dire $n \mid 2$, ce qui est contradictoire. Donc $n$ est impair.

**2.** $n$ n'est pas premier, car $r \geqslant 2$. Soit $a$ premier avec $n$. Pour tout $i$, $p_i$ ne divise pas $a$, donc $a^{p_i - 1} \equiv 1 \pmod{p_i}$ d'après le petit théorème de Fermat. Comme $p_i - 1$ divise $n - 1$, $a^{n-1} \equiv 1 \pmod{p_i}$. Les $p_i$ sont premiers entre eux deux à deux, donc leur produit $n$ divise $a^{n-1} - 1$.

**3.** Soit $n$ un faux premier. Il est impair : $n = \displaystyle\prod_{i=1}^{r} p_i^{\nu_i}$, avec des $p_i$ impairs distincts. On fixe $i$, et on choisit $g$ dont la classe engendre $(\Z/p_i^{\nu_i}\Z)^{\times}$. D'après le théorème des restes chinois, il existe $a \in \Z$ tel que

$$a \equiv g \pmod{p_i^{\nu_i}} \qquad \text{et} \qquad a \equiv 1 \pmod{p_j^{\nu_j}} \text{ pour } j \neq i.$$

Cet entier est premier avec $n$, donc $a^{n-1} \equiv 1 \pmod{p_i^{\nu_i}}$. L'ordre de $g$, qui est $p_i^{\nu_i - 1}(p_i - 1)$, divise donc $n - 1$.

- Si $\nu_i \geqslant 2$, $p_i$ divise $n - 1$ et $n$ : c'est impossible. Donc $\nu_i = 1$.
- Il reste que $p_i - 1$ divise $n - 1$.

Enfin, $r \geqslant 2$, car $n$ n'est pas premier.
""",
    "Coefficients binomiaux et produit des nombres premiers jusqu'à $2n + 1$": r"""
**1. Majoration.** $4^n = (1 + 1)^{2n} = \displaystyle\sum_{k=0}^{2n} \binom{2n}{k} > \binom{2n}{n}$, car les autres termes sont strictement positifs.

**Minoration.** On pose $u_n = \dfrac{\sqrt{n}}{4^n} \dbinom{2n}{n}$. Alors $u_1 = \dfrac{1}{2}$, et

$$\frac{u_{n+1}}{u_n} = \frac{1}{4} \sqrt{\frac{n + 1}{n}} \cdot \frac{(2n + 2)(2n + 1)}{(n + 1)^2} = \frac{2n + 1}{2\sqrt{n(n + 1)}} > 1,$$

car $(2n + 1)^2 = 4n(n + 1) + 1$. La suite $(u_n)$ est strictement croissante, donc $u_n > \dfrac{1}{2}$ pour $n \geqslant 2$. C'est la minoration demandée.

**2.** Les coefficients $\dbinom{2n+1}{n}$ et $\dbinom{2n+1}{n+1}$ sont égaux et figurent tous deux dans le développement de $(1 + 1)^{2n+1}$, qui contient aussi le terme $\dbinom{2n+1}{0} = 1$. Donc $2 \dbinom{2n+1}{n} < 2^{2n+1}$, soit $\dbinom{2n+1}{n} < 4^n$.

**3.** $\dfrac{P_{2n+1}}{P_{n+1}}$ est le produit des nombres premiers $p$ tels que $n + 2 \leqslant p \leqslant 2n + 1$. Soit $p$ l'un d'eux. Il divise

$$(2n + 1)! = \binom{2n+1}{n} \, n! \, (n + 1)!$$

et ne divise pas $n! \, (n + 1)!$, dont tous les facteurs sont strictement inférieurs à $p$. Donc $p$ divise $\dbinom{2n+1}{n}$. Ces nombres premiers sont distincts, donc leur produit divise $\dbinom{2n+1}{n}$. Ainsi $\dfrac{P_{2n+1}}{P_{n+1}} \leqslant \dbinom{2n+1}{n} < 4^n$.
""",
    "Caractères d'un groupe abélien fini : prolongement depuis un sous-groupe": r"""
**1.** L'application constante égale à $1$ est un caractère. Comme $\C^*$ est commutatif, le produit de deux caractères et l'inverse $g \mapsto \chi(g)^{-1}$ sont des caractères. Donc $\widehat{G}$ est un groupe. D'après le théorème de Lagrange, $g^n = e$, donc $\chi(g)^n = \chi(g^n) = 1$ et $\chi(g) \in \mathbb{U}_n$.

**2.** Soit $a$ un générateur de $G$, d'ordre $n$. Le morphisme $k \in \Z \mapsto a^k$ est surjectif, de noyau $n\Z$ : $G$ est isomorphe à $\Z/n\Z$.

L'application $\chi \in \widehat{G} \mapsto \chi(a) \in \mathbb{U}_n$ est un morphisme. Il est injectif, car $\chi(a^k) = \chi(a)^k$. Il est surjectif : pour $\zeta \in \mathbb{U}_n$, $a^k \mapsto \zeta^k$ est bien défini, car $\zeta^n = 1$. Donc $\widehat{G}$ est isomorphe à $\mathbb{U}_n$, cyclique d'ordre $n$, donc à $G$.

**3.** Si $H = G$, il n'y a rien à faire. Sinon, soit $a \in G \setminus H$. On prolonge $\xi$ au sous-groupe $K = \{h a^k \mid h \in H, \ k \in \Z\}$.

L'ensemble $\{k \in \Z \mid a^k \in H\}$ est un sous-groupe non nul de $\Z$, de la forme $d\Z$ avec $d \geqslant 1$. On choisit $z \in \C^*$ tel que $z^d = \xi(a^d)$, et on pose $\psi(h a^k) = \xi(h) z^k$.

- **$\psi$ est bien définie.** Si $h a^k = h' a^l$, alors $a^{k-l} = h^{-1} h' \in H$, donc $k - l = dm$ et $\xi(h^{-1} h') = \xi(a^d)^m = z^{dm} = z^{k-l}$. Donc $\xi(h) z^k = \xi(h') z^l$.
- **$\psi$ est un morphisme**, car $G$ est abélien, et $\psi_{|H} = \xi$.

Le sous-groupe $K$ contient strictement $H$. Comme $G$ est fini, on atteint $G$ en répétant cette construction un nombre fini de fois.
""",
    "Toute fraction entre 0 et 1 est une somme alternée d'inverses d'entiers": r"""
On montre par récurrence forte sur $p$ qu'il existe une telle écriture avec $a_1 = \left\lfloor \dfrac{q}{p} \right\rfloor$.

**Division euclidienne.** On écrit $q = ap + r$ avec $0 \leqslant r < p$. Alors $a = \left\lfloor \dfrac{q}{p} \right\rfloor \geqslant 1$, car $p < q$, et

$$\frac{1}{a} - \frac{p}{q} = \frac{q - ap}{aq} = \frac{r}{aq}.$$

**Si $r = 0$**, $p$ divise $q$. Comme ils sont premiers entre eux, $p = 1$ : l'écriture $\dfrac{p}{q} = \dfrac{1}{q}$ convient. C'est en particulier le cas $p = 1$, qui initialise la récurrence.

**Si $r \geqslant 1$**, on écrit $\dfrac{r}{aq} = \dfrac{p'}{q'}$ sous forme irréductible. Alors $p' \leqslant r < p$, et $p' < q'$ car $r < q \leqslant aq$. Par hypothèse de récurrence,

$$\frac{p'}{q'} = \sum_{k=1}^{m} \frac{(-1)^{k-1}}{b_k}, \qquad b_1 < \dots < b_m, \qquad b_1 = \left\lfloor \frac{aq}{r} \right\rfloor.$$

Donc $\dfrac{p}{q} = \dfrac{1}{a} - \displaystyle\sum_{k=1}^{m} \frac{(-1)^{k-1}}{b_k}$, qui a la forme voulue avec la liste $(a, b_1, \dots, b_m)$.

**La liste est strictement croissante.** Comme $q > p > r$, on a $\dfrac{q}{r} = \dfrac{ap}{r} + 1 > a + 1 \geqslant 2$. Donc $\dfrac{aq}{r} \geqslant 2a \geqslant a + 1$, et $b_1 \geqslant a + 1 > a$.
""",
    "Théorème de Cauchy-Davenport : cardinal de $A + B$ dans un corps": r"""
**1.** On range les éléments : $a_1 < \dots < a_m$ et $b_1 < \dots < b_n$. Alors

$$a_1 + b_1 < a_1 + b_2 < \dots < a_1 + b_n < a_2 + b_n < \dots < a_m + b_n.$$

Ce sont $m + n - 1$ éléments distincts de $C$.

**2.** L'ordre lexicographique est un ordre total sur $\C$, et il est compatible avec l'addition : si $z < z'$, alors $z + w < z' + w$. La démonstration précédente s'applique.

**3.** Les valeurs $(f(a))_{a \in A}$ sont les solutions d'un système linéaire de $m$ équations, pour $k \in \{0, \dots, m - 1\}$, à $m$ inconnues. Sa matrice $(a^k)$ est une matrice de Vandermonde aux éléments distincts de $A$ : elle est inversible dans le corps $\Z/p\Z$. Donc $f$ existe.

Pour $g$, on raisonne de même avec les exposants $0, \dots, n - 1$. Il faut vérifier que $n + 1 - q$ en fait partie. D'une part, $q \geqslant 2$ donne $n + 1 - q \leqslant n - 1$. D'autre part, $C$ contient un translaté de $A$, donc $m + n - q \geqslant m$ et $q \leqslant n$.

**4. Première façon.** Pour tout $(a, b) \in A \times B$, $a + b \in C$, donc le produit contient un facteur nul. Ainsi $Q = 0$.

**Deuxième façon.** On pose $N = m + n - q$. Le polynôme $\displaystyle\prod_{c \in C} (X + Y - c)$ est de degré total $N$, et sa partie homogène de degré $N$ est $(X + Y)^N$. En développant, $Q$ est une combinaison linéaire des

$$\left( \sum_{a \in A} f(a) a^i \right) \left( \sum_{b \in B} g(b) b^j \right), \qquad i + j \leqslant N.$$

Un tel produit est nul si $i \leqslant m - 2$. Si $i \geqslant m - 1$, alors $j \leqslant N - (m - 1) = n + 1 - q$, et le second facteur est nul sauf si $j = n + 1 - q$, ce qui impose $i = m - 1$. Il reste un seul terme, égal au coefficient de $X^{m-1} Y^{n+1-q}$ dans $(X + Y)^N$ :

$$Q = \binom{N}{m - 1} \quad \text{dans } \Z/p\Z.$$

Comme $N < p$, $p$ ne divise pas $N!$, donc ne divise pas ce coefficient : $Q \neq 0$. C'est contradictoire. Donc $\operatorname{card}(C) \geqslant \min(p, m + n - 1)$.
""",
    "Ordre d'un produit et exposant d'un groupe commutatif fini": r"""
**1.** Soient $r$ et $s$ les ordres de $a$ et $b$. On a $(ab)^{rs} = a^{rs} b^{rs} = e$. Réciproquement, si $(ab)^k = e$, alors $a^k = b^{-k}$. L'ordre de cet élément divise $r$ et $s$, qui sont premiers entre eux, donc $a^k = b^k = e$. Ainsi $r$ et $s$ divisent $k$, donc $rs$ aussi. L'ordre de $ab$ est $rs$.

**2.** Soit $a \in G$ d'ordre maximal $m$. On montre que l'ordre $s$ de tout $b \in G$ divise $m$. Sinon, il existe un nombre premier $p$ dont l'exposant $\beta$ dans $s$ est strictement supérieur à son exposant $\alpha$ dans $m$. On écrit $m = p^{\alpha} m'$ et $s = p^{\beta} s'$. Alors

- $a^{p^{\alpha}}$ est d'ordre $m'$, premier avec $p$ ;
- $b^{s'}$ est d'ordre $p^{\beta}$.

D'après la question 1, leur produit est d'ordre $p^{\beta} m' > m$, ce qui contredit la maximalité de $m$. Donc $m$ est un multiple commun des ordres, et c'est l'un d'eux : c'est leur ppcm.

**3.** $\mathbb{F}_p^*$ est commutatif, d'ordre $p - 1$. Soit $m$ le ppcm des ordres de ses éléments, qui est l'ordre d'un élément $a$. Tout élément de $\mathbb{F}_p^*$ est racine de $X^m - 1$. Ce polynôme a au plus $m$ racines dans le corps $\mathbb{F}_p$, donc $p - 1 \leqslant m$. Or $m$ divise $p - 1$. Donc $m = p - 1$, et $a$ engendre $\mathbb{F}_p^*$.
""",
    "Radical d'un idéal": r"""
**1.** Avec $n = 1$, $I \subset R(I)$. Soient $x, y \in R(I)$, avec $x^n \in I$ et $y^m \in I$, et $a \in A$.

- $(ax)^n = a^n x^n \in I$, donc $ax \in R(I)$.
- Comme $A$ est commutatif, $(x + y)^{n+m} = \displaystyle\sum_{k=0}^{n+m} \binom{n+m}{k} x^k y^{n+m-k}$. Si $k \geqslant n$, $x^k \in I$. Sinon, $n + m - k > m$ et $y^{n+m-k} \in I$. Tous les termes sont dans $I$, donc $x + y \in R(I)$.

Donc $R(I)$ est un idéal contenant $I$.

**2.** Si $x^n \in I \cap J$, alors $x \in R(I)$ et $x \in R(J)$. Réciproquement, si $x^n \in I$ et $x^m \in J$, alors $x^{n+m} \in I \cap J$. D'où l'égalité.

Si $I \subset I'$, alors $R(I) \subset R(I')$. Comme $I$ et $J$ sont inclus dans $I + J$, $R(I)$ et $R(J)$ sont inclus dans $R(I + J)$. C'est un idéal, donc il contient $R(I) + R(J)$.

**3.** Soit $n = \displaystyle\prod_{i=1}^{r} p_i^{\alpha_i}$, avec $\alpha_i \geqslant 1$. Si $n$ divise une puissance de $x$, chaque $p_i$ divise $x$. Réciproquement, si chaque $p_i$ divise $x$, $n$ divise $x^{\max \alpha_i}$. Donc

$$R(n\Z) = (p_1 p_2 \cdots p_r)\Z.$$

Cet idéal est égal à $n\Z$ si et seulement si $n = p_1 \cdots p_r$, c'est-à-dire si tous les $\alpha_i$ valent $1$. Le cas $n = 1$ convient, avec un produit vide.
""",
    r"Inversibles de l'anneau $\Z[\alpha]$, où $\alpha$ est le nombre d'or": r"""
Les relations entre coefficients et racines donnent $\alpha + \beta = 1$ et $\alpha\beta = -1$. De plus, $\alpha = \dfrac{1 + \sqrt{5}}{2}$ est irrationnel : l'écriture $x + \alpha y$ est unique, et $\sigma$ est bien définie.

**1.** Comme $\alpha^2 = \alpha + 1$,

$$(x + \alpha y)(x' + \alpha y') = (xx' + yy') + \alpha(xy' + x'y + yy') \in A.$$

$A$ contient $1$ et est stable par différence : c'est un sous-anneau de $\R$. Comme $\beta^2 = \beta + 1$, le même calcul avec $\beta$ montre que $\sigma(zz') = \sigma(z)\sigma(z')$. De plus, $\sigma$ est additive et $\sigma(1) = 1$. Enfin, $\beta = 1 - \alpha$ donne $\sigma(x + \alpha y) = (x + y) - \alpha y \in A$, puis $\sigma \circ \sigma = \mathrm{id}$. Donc $\sigma$ est un automorphisme, et $\sigma^{-1} = \sigma$.

**2.** $N(x + \alpha y) = x^2 + xy - y^2 \in \Z$, et $N$ est multiplicative. Si $zz' = 1$, alors $N(z) N(z') = 1$ dans $\Z$, donc $|N(z)| = 1$. Réciproquement, si $N(z) = \pm 1$, alors $z \cdot (\pm \sigma(z)) = 1$, et $z \in U$.

**3.** Soit $z = x + \alpha y \in V$. Alors $z > 1$ et $|\sigma(z)| = \dfrac{1}{z} < 1$.

- $z - \sigma(z) = (\alpha - \beta) y = \sqrt{5}\, y > 0$, donc $y \geqslant 1$.
- $x + \beta y > -1$ et $\beta < 0$, donc $x > -1 - \beta y > -1$, et $x \geqslant 0$.

**4.** $N(\alpha) = -1$, donc $\alpha \in U$. Comme $\alpha > 1$, $\alpha^n \in V$ pour tout $n \in \N^*$.

Réciproquement, soit $z \in V$. D'après la question 3, $z \geqslant \alpha$ : aucun élément de $V$ n'est strictement inférieur à $\alpha$. Soit $n \geqslant 1$ l'entier tel que $\alpha^n \leqslant z < \alpha^{n+1}$. Alors $z\alpha^{-n} \in U$ et $1 \leqslant z\alpha^{-n} < \alpha$. Si $z\alpha^{-n}$ était différent de $1$, il serait dans $V$ et strictement inférieur à $\alpha$, ce qui est impossible. Donc $z = \alpha^n$.
""",
    r"Produit des $Q(\zeta)$ sur les racines $n$-ièmes de l'unité": r"""
**Valeur en une racine $\zeta \neq 1$.** On calcule

$$(1 - X) Q = 1 + X + X^2 + \dots + X^{n-1} - nX^n.$$

Si $\zeta \in \mathbb{U}_n$ et $\zeta \neq 1$, alors $1 + \zeta + \dots + \zeta^{n-1} = 0$ et $\zeta^n = 1$. Donc $(1 - \zeta) Q(\zeta) = -n$, soit $Q(\zeta) = \dfrac{n}{\zeta - 1}$.

**Valeur en $1$.** $Q(1) = 1 + 2 + \dots + n = \dfrac{n(n + 1)}{2}$.

**Produit.** Le polynôme $\displaystyle\prod_{\zeta \neq 1} (X - \zeta) = 1 + X + \dots + X^{n-1}$ vaut $n$ en $1$. Donc

$$\prod_{\zeta \neq 1} (\zeta - 1) = (-1)^{n-1} \prod_{\zeta \neq 1} (1 - \zeta) = (-1)^{n-1} n.$$

On conclut :

$$\prod_{\zeta \in \mathbb{U}_n} Q(\zeta) = \frac{n(n + 1)}{2} \cdot \frac{n^{n-1}}{(-1)^{n-1} n} = \frac{(-1)^{n-1} n^{n-1} (n + 1)}{2}.$$
""",
    "Entiers de la forme $au + bv$ avec $u$ et $v$ positifs": r"""
**Condition suffisante.** On suppose que tout entier $n \geqslant ab$ s'écrit $au + bv$. Soit $d$ un diviseur commun de $a$ et $b$. Alors $d$ divise $ab$ et $ab + 1$, donc $d$ divise $1$. Les entiers $a$ et $b$ sont premiers entre eux.

**Condition nécessaire.** On suppose $a$ et $b$ premiers entre eux. Soit $n \geqslant ab$. D'après le théorème de Bézout, il existe $u_0, v_0 \in \Z$ tels que $au_0 + bv_0 = n$.

On effectue la division euclidienne de $u_0$ par $b$ : $u_0 = kb + u$, avec $0 \leqslant u \leqslant b - 1$. On pose $v = v_0 + ka$. Alors $au + bv = au_0 + bv_0 = n$, et

$$bv = n - au \geqslant ab - a(b - 1) = a > 0.$$

Donc $v > 0$, et $(u, v) \in \N^2$ convient.
""",
    r"Polynômes à valeurs entières et base des $\frac{1}{k!}X(X - 1)\cdots(X - k + 1)$": r"""
**1.** Chaque $B_k$ est de degré $k$. La famille $(B_0, \dots, B_N)$ est donc libre, et elle a $N + 1 = \dim \R_N[X]$ éléments : c'est une base.

**2.** On écrit $P = \displaystyle\sum_{k=0}^{N} \lambda_k B_k$. Pour $n \in \N$, $B_k(n) = \dbinom{n}{k}$, qui est nul si $k > n$. Donc, pour $n \leqslant N$,

$$P(n) = \lambda_n + \sum_{k=0}^{n-1} \lambda_k \binom{n}{k}.$$

Par récurrence, tous les $\lambda_n$ sont entiers. Il reste à voir que $B_k(m) \in \Z$ pour $m \in \Z$. Si $m = -j$ avec $j \geqslant 1$ et $k \geqslant 1$,

$$B_k(-j) = (-1)^k \frac{j(j + 1) \cdots (j + k - 1)}{k!} = (-1)^k \binom{j + k - 1}{k} \in \Z.$$

Donc $P(\Z) \subset \Z$.

**3.** On raisonne par récurrence sur le degré de $P$. Si $P$ est une constante $c$, alors $e^{2i\pi c} = 1$ et $c \in \Z$.

Si $\deg P = d \geqslant 1$, on pose $\Delta P = P(X + 1) - P(X)$, de degré $d - 1$. Alors

$$\exp(2i\pi \Delta P(n)) = \frac{\exp(2i\pi P(n + 1))}{\exp(2i\pi P(n))} \longrightarrow 1.$$

Par hypothèse de récurrence, $\Delta P(\Z) \subset \Z$. Donc $P(n) - P(0) \in \Z$ pour tout $n \in \Z$, et $\exp(2i\pi P(n)) = \exp(2i\pi P(0))$ est constante. Sa limite est $1$, donc $P(0) \in \Z$, et $P(\Z) \subset \Z$.

**4.** Comme $\lfloor P(n) \rfloor$ est entier, $\exp(2i\pi P(n)) = \exp\big( 2i\pi (P(n) - \lfloor P(n) \rfloor) \big) \to 1$. On applique la question 3.
""",
    "Un groupe commutatif de cardinal $pq$ est cyclique": r"""
**1.** Soit $x \in G$ différent de l'élément neutre. Son ordre est $p$, $q$ ou $pq$. S'il est $pq$, $x$ engendre $G$. Sinon, quitte à échanger $p$ et $q$, on suppose que $x$ est d'ordre $p$.

Comme $G$ est commutatif, on peut former le groupe quotient $G / \langle x \rangle$, d'ordre $q$. Comme $q$ est premier, il existe $y \in G$ dont la classe est d'ordre $q$. L'ordre de cette classe divise l'ordre de $y$ : l'ordre de $y$ est $q$ ou $pq$.

- S'il est $pq$, $y$ engendre $G$.
- S'il est $q$, alors $xy$ est d'ordre $pq$. En effet, si $(xy)^k = e$, alors $x^k = y^{-k}$ a un ordre qui divise $p$ et $q$, donc $x^k = y^k = e$, et $p$ et $q$ divisent $k$.

Dans tous les cas, $G$ est cyclique.

**2.** Le groupe symétrique $\mathfrak{S}_3$ est d'ordre $6 = 2 \times 3$. Il n'est pas commutatif, donc pas cyclique.
""",
    r"Les inversibles de $\Z[i]$": r"""
**Anneau intègre.** $\Z[i]$ contient $1$, il est stable par différence, et par produit car

$$(a + ib)(c + id) = (ac - bd) + i(ad + bc).$$

C'est un sous-anneau du corps $\C$ : il est commutatif et intègre.

**Inversibles.** Pour $z = a + ib$, on pose $N(z) = |z|^2 = a^2 + b^2 \in \N$. Si $z$ est inversible dans $\Z[i]$, il existe $z' \in \Z[i]$ tel que $zz' = 1$, donc $N(z) N(z') = 1$. Ce sont des entiers naturels, donc $a^2 + b^2 = 1$ :

$$(a, b) \in \{(1, 0), (-1, 0), (0, 1), (0, -1)\}.$$

Réciproquement, $1$, $-1$, $i$ et $-i$ sont inversibles, car $i \cdot (-i) = 1$. Les inversibles de $\Z[i]$ sont donc $1, -1, i, -i$.
""",
    "Un groupe fini dont tout élément est d'ordre 1 ou 2": r"""
**$G$ est commutatif.** Tout $x \in G$ vérifie $x^2 = e$, donc $x^{-1} = x$. Pour $x, y \in G$,

$$xy = (xy)^{-1} = y^{-1} x^{-1} = yx.$$

**$G$ est un espace vectoriel sur $\Z/2\Z$.** On note maintenant $G$ additivement, avec $0$ pour élément neutre. On définit la loi externe par $\overline{0} \cdot x = 0$ et $\overline{1} \cdot x = x$. La seule propriété à vérifier est $(\overline{1} + \overline{1}) \cdot x = x + x$ : le membre de gauche est $0$, et $x + x = 0$ par hypothèse. Les autres sont immédiates.

**Conclusion.** $G$ est fini, donc de dimension finie $d$ sur le corps $\Z/2\Z$. Il est isomorphe à $(\Z/2\Z)^d$, donc son cardinal est $2^d$.
""",
    r"Le PGCD de $P(0), P(1), \dots, P(n)$ divise toutes les valeurs de $P$": r"""
On pose $B_0 = 1$ et $B_k = \dfrac{1}{k!} X(X - 1) \cdots (X - k + 1)$ pour $k \geqslant 1$. Comme $\deg B_k = k$, $(B_0, \dots, B_n)$ est une base de $\R_n[X]$, et on écrit $P = \displaystyle\sum_{k=0}^{n} \lambda_k B_k$.

**$d$ divise chaque $\lambda_k$.** Pour $j \in \{0, \dots, n\}$, $B_k(j) = \dbinom{j}{k}$, nul si $k > j$. Donc

$$\lambda_j = P(j) - \sum_{k=0}^{j-1} \lambda_k \binom{j}{k}.$$

Pour $j = 0$, $\lambda_0 = P(0)$ est divisible par $d$. Par récurrence, $\lambda_j$ est un entier divisible par $d$ pour tout $j \leqslant n$.

**Les $B_k$ sont à valeurs entières sur $\Z$.** Si $m \in \N$, $B_k(m) = \dbinom{m}{k}$. Si $m = -j$ avec $j \geqslant 1$, $B_k(m) = (-1)^k \dbinom{j + k - 1}{k}$.

**Conclusion.** Pour tout $m \in \Z$, $P(m) = \displaystyle\sum_{k=0}^{n} \lambda_k B_k(m)$ est une somme d'entiers divisibles par $d$.
""",
    "Racine de grande multiplicité d'un polynôme à coefficients rationnels": r"""
**1.** Soit $\mu \in I$ non nul, de degré minimal. Soit $P \in I$. On écrit $P = \mu Q + R$, avec $\deg R < \deg \mu$. Alors $R = P - \mu Q \in I$, donc $R = 0$ par minimalité. Ainsi $I \subset \mu\,\Q[X]$, et l'autre inclusion est claire.

**2.** $I_{\lambda}$ contient $0$, il est stable par somme, et si $P(\lambda) = 0$, alors $(PQ)(\lambda) = 0$ pour tout $Q \in \Q[X]$.

**3.** Le pgcd de $P$ et $P'$ dans $\Q[X]$ divise $P$, qui est irréductible : il est constant ou associé à $P$. Or $P' \neq 0$ et $\deg P' < \deg P$, donc $P$ ne divise pas $P'$. Le pgcd est $1$, et il existe $U, V \in \Q[X]$ tels que $UP + VP' = 1$. Donc $P$ et $P'$ n'ont pas de racine complexe commune : les racines de $P$ sont simples.

**4.** $I_{\lambda} \neq \{0\}$, car il contient $P$. Soit $\mu$ tel que $I_{\lambda} = \mu\,\Q[X]$. Le polynôme $\mu$ est irréductible : si $\mu = AB$, alors $A(\lambda) = 0$ ou $B(\lambda) = 0$, donc $\mu$ divise $A$ ou $B$. D'après la question 3, $\lambda$ est racine simple de $\mu$.

On écrit $P = \mu^k R$, où $\mu$ ne divise pas $R$. Alors $R(\lambda) \neq 0$, donc la multiplicité de $\lambda$ dans $P$ est $k = m$. Ainsi

$$m \deg \mu \leqslant \deg P < 2m, \qquad \text{donc} \qquad \deg \mu = 1.$$

La racine d'un polynôme de degré $1$ à coefficients rationnels est rationnelle : $\lambda \in \Q$.
""",
    "Théorème de Gauss-Lucas : les racines de $P'$ et celles de $P$": r"""
**1.** On note $a_1, \dots, a_r$ les racines distinctes de $P$ et $m_1, \dots, m_r$ leurs multiplicités. Alors $\dfrac{P'}{P} = \displaystyle\sum_{j=1}^{r} \frac{m_j}{X - a_j}$.

**2.** L'ensemble $K = \operatorname{Conv}(\mathcal{Z}(P))$ est convexe. Il suffit donc de montrer que toute racine $z$ de $P'$ est dans $K$. C'est clair si $P(z) = 0$. Sinon, $\displaystyle\sum_{j=1}^{r} \frac{m_j}{z - a_j} = 0$. On prend le conjugué, et on utilise $\dfrac{1}{\overline{w}} = \dfrac{w}{|w|^2}$ :

$$\sum_{j=1}^{r} \mu_j (z - a_j) = 0, \qquad \text{avec } \mu_j = \frac{m_j}{|z - a_j|^2} > 0.$$

Donc $z = \displaystyle\sum_{j=1}^{r} \frac{\mu_j}{\mu_1 + \dots + \mu_r}\, a_j \in K$.

**3.** On suppose que $H$ ne contient aucune racine de $P$. Alors toutes les racines de $P$ sont dans $\C \setminus H$, qui est un demi-plan ouvert, donc convexe. Il contient $K$, donc toutes les racines de $P'$ : c'est contradictoire.

Soit $w \in \C$. Le polynôme $P - w$ est de degré au moins $2$, et sa dérivée est $P'$. $H$ contient une racine de $(P - w)'$, donc une racine de $P - w$. Il existe donc $z \in H$ tel que $P(z) = w$. Ainsi $P(H) = \C$.
""",
    "Applications linéaires telles que $uvu = u$ et $vuv = v$": r"""
**1. Somme directe.** Soit $x \in \ker u \cap \operatorname{Im} v$. On écrit $x = v(y)$. Alors $x = v(y) = vuv(y) = v(u(x)) = 0$.

**Somme égale à $E$.** Pour $x \in E$, on écrit $x = \big( x - vu(x) \big) + vu(x)$. Le second terme est dans $\operatorname{Im} v$. Le premier est dans $\ker u$, car $u(x) - uvu(x) = 0$.

**2.** Comme $E_1$ est un supplémentaire de $\ker u$, $u$ induit un isomorphisme $\widetilde{u}$ de $E_1$ sur $\operatorname{Im} u$.

**Unicité.** Soit $v$ une solution. Elle est nulle sur $F_1$. Soit $y \in \operatorname{Im} u$ : $y = u(x)$ avec $x \in E_1$. Alors $v(y) = vu(x) \in \operatorname{Im} v = E_1$, et $u(vu(x)) = u(x)$. Comme $u$ est injective sur $E_1$, $vu(x) = x$, c'est-à-dire $v(y) = \widetilde{u}^{-1}(y)$. Comme $F = \operatorname{Im} u \oplus F_1$, $v$ est entièrement déterminée.

**Existence.** On définit $v$ par $v = \widetilde{u}^{-1}$ sur $\operatorname{Im} u$ et $v = 0$ sur $F_1$.

- $\widetilde{u}^{-1}$ est injective d'image $E_1$, donc $\ker v = F_1$ et $\operatorname{Im} v = E_1$.
- Pour $x \in E$, $u(v(u(x))) = u\big( \widetilde{u}^{-1}(u(x)) \big) = u(x)$.
- Pour $y \in \operatorname{Im} u$, $v(u(v(y))) = v(y)$, car $u(v(y)) = y$. Pour $y \in F_1$, les deux membres sont nuls.
""",
    "Rang d'une matrice par blocs et dimension d'un espace de matrices de rang au plus $p$": r"""
**1.** Soient $X \in \R^p$ et $Y \in \R^{n-p}$. Alors

$$M \begin{pmatrix} X \\ Y \end{pmatrix} = 0 \iff \begin{cases} AX + BY = 0 \\ CX + DY = 0 \end{cases} \iff \begin{cases} X = -A^{-1} B Y \\ (D - CA^{-1} B) Y = 0. \end{cases}$$

L'application linéaire est donc bien à valeurs dans $\ker(D - CA^{-1} B)$. Elle est injective, car $Y$ détermine $X$. Elle est surjective, en prenant $X = -A^{-1} B Y$.

**2.** $\operatorname{rg}(M) = n - \dim \ker(D - CA^{-1} B)$. Ce rang vaut $p$ si et seulement si ce noyau est $\R^{n-p}$ tout entier, c'est-à-dire si $D = CA^{-1} B$.

**3.** Soit $M_0 \in V$ de rang $p$. Il existe $P, Q$ inversibles telles que $P M_0 Q = J_p = \begin{pmatrix} I_p & 0 \\ 0 & 0 \end{pmatrix}$. L'espace $PVQ$ a la même dimension que $V$, ses matrices ont les mêmes rangs, et il contient $J_p$. On remplace $V$ par $PVQ$.

**4.** Soit $M = \begin{pmatrix} 0 & B \\ B^{\top} & A \end{pmatrix} \in V \cap W$. Pour $\lambda \in \R^*$, $\lambda J_p + M = \begin{pmatrix} \lambda I_p & B \\ B^{\top} & A \end{pmatrix} \in V$. Son rang est au plus $p$, et au moins $p$ grâce au bloc $\lambda I_p$. D'après la question 2, $A = \dfrac{1}{\lambda} B^{\top} B$. Avec $\lambda = 1$ et $\lambda = -1$, on obtient $A = 0$ et $B^{\top} B = 0$. La trace de $B^{\top} B$ est la somme des carrés des coefficients de $B$, donc $B = 0$ et $M = 0$.

**5.** $\dim W = (n - p)^2 + p(n - p) = n(n - p)$. Comme $V \cap W = \{0\}$, $\dim V + \dim W \leqslant n^2$. Donc $\dim V \leqslant n^2 - n(n - p) = np$.
""",
    r"Rang de $u + v$ inversible quand $u \circ v = 0$": r"""
**1.** $\operatorname{Im}(u \circ v) \subset \operatorname{Im} u$, donc $\operatorname{rg}(u \circ v) \leqslant \operatorname{rg} u$. De plus, $\operatorname{Im}(u \circ v)$ est l'image de $\operatorname{Im} v$ par $u$. Le théorème du rang, appliqué à la restriction de $u$ à $\operatorname{Im} v$, donne

$$\operatorname{rg}(u \circ v) = \operatorname{rg} v - \dim(\ker u \cap \operatorname{Im} v).$$

Donc $\operatorname{rg}(u \circ v) \leqslant \operatorname{rg} v$, et $\operatorname{rg}(u \circ v) \geqslant \operatorname{rg} v - \dim \ker u = \operatorname{rg} v + \operatorname{rg} u - \dim E$.

**2.** Comme $u \circ v = 0$, la question 1 donne $\operatorname{rg} u + \operatorname{rg} v \leqslant \dim E$. Comme $u + v$ est surjective, $E = \operatorname{Im}(u + v) \subset \operatorname{Im} u + \operatorname{Im} v$, donc $\dim E \leqslant \operatorname{rg} u + \operatorname{rg} v$. D'où l'égalité.

$u \circ v = 0$ donne aussi $\operatorname{Im} v \subset \ker u$. Or $\dim \ker u = \dim E - \operatorname{rg} u = \operatorname{rg} v$. Donc $\operatorname{Im} v = \ker u$.

Enfin, $E = \operatorname{Im} u + \operatorname{Im} v = \operatorname{Im} u + \ker u$, et la somme des dimensions est $\dim E$ : la somme est directe.
""",
    "Le groupe engendré par une transposition et un cycle, en matrices": r"""
**1.** Pour $\sigma \in \mathfrak{S}_n$, on note $P_{\sigma}$ la matrice telle que $P_{\sigma} e_j = e_{\sigma(j)}$. L'application $\sigma \mapsto P_{\sigma}$ est un morphisme injectif de $\mathfrak{S}_n$ dans $\mathrm{GL}_n(\R)$. $B$ est l'image de $\tau = (1\ 2)$, et $C$ celle de $c = (1\ 2\ \dots\ n)$.

Or $\tau$ et $c$ engendrent $\mathfrak{S}_n$. En effet, pour $0 \leqslant k \leqslant n - 2$, $c^k \tau c^{-k} = (k + 1 \ \ k + 2)$, et ces transpositions engendrent $\mathfrak{S}_n$.

Donc $G$ est le groupe des matrices de permutation, qui a $n!$ éléments.

**2.** Soit $\sigma \in \mathfrak{S}_n$, d'ordre $m$. On a $P_{\sigma}^m = I_n$, donc les valeurs propres de $P_{\sigma}$ sont des racines de l'unité.

- Si $P_{\sigma}$ est diagonalisable sur $\R$, ses valeurs propres sont réelles, donc égales à $1$ ou $-1$. Alors $P_{\sigma}^2 = I_n$ et $\sigma^2 = \mathrm{id}$.
- Réciproquement, si $\sigma^2 = \mathrm{id}$, $X^2 - 1 = (X - 1)(X + 1)$ annule $P_{\sigma}$, qui est diagonalisable.

Les éléments diagonalisables sont les $P_{\sigma}$ avec $\sigma^2 = \mathrm{id}$, c'est-à-dire l'identité et les produits de transpositions à supports disjoints.
""",
    "Sous-espaces stables d'un endomorphisme nilpotent de rang $n - 1$": r"""
**Les noyaux des puissances.** On pose $K_k = \ker u^k$ pour $0 \leqslant k \leqslant n$. Ces sous-espaces sont stables par $u$. On a $\dim K_1 = 1$, car $\operatorname{rg} u = n - 1$.

L'application $u^k$ envoie $K_{k+1}$ dans $K_1$, avec pour noyau $K_k$. Donc $\dim K_{k+1} - \dim K_k \leqslant 1$. Comme $u$ est nilpotent, $u^n = 0$ et $\dim K_n = n$. En partant de $\dim K_0 = 0$, on fait $n$ pas d'au plus $1$ pour atteindre $n$ : chaque pas vaut $1$, et

$$\dim K_k = k \qquad \text{pour } 0 \leqslant k \leqslant n.$$

On a donc $n + 1$ sous-espaces stables distincts.

**Il n'y en a pas d'autre.** Soit $F$ un sous-espace stable, de dimension $k$. L'endomorphisme induit par $u$ sur $F$ est nilpotent en dimension $k$, donc sa puissance $k$-ième est nulle : $F \subset K_k$. Les dimensions sont égales, donc $F = K_k$.
""",
    r"Résoudre $x + \lambda u(x) = b$ quand $u^n = \mathrm{id}$": r"""
On pose $\varepsilon = -\lambda$ et $w = \varepsilon u$. L'équation s'écrit $x - w(x) = b$, et $w^n = \varepsilon^n\, \mathrm{id}$. De plus,

$$(\mathrm{id} - w) \circ \sum_{k=0}^{n-1} w^k = \mathrm{id} - w^n = (1 - \varepsilon^n)\, \mathrm{id}.$$

**Premier cas : $(-\lambda)^n \neq 1$.** $\mathrm{id} - w$ est inversible. Il y a une unique solution :

$$x = \frac{1}{1 - (-\lambda)^n} \sum_{k=0}^{n-1} (-\lambda)^k u^k(b).$$

**Second cas : $(-\lambda)^n = 1$.** Comme $\lambda$ est réel, cela signifie $\lambda = -1$, ou bien $\lambda = 1$ avec $n$ pair. Alors $w^n = \mathrm{id}$.

- **Condition nécessaire.** Si $x$ est solution, $\displaystyle\sum_{k=0}^{n-1} w^k(b) = x - w^n(x) = 0$. Si cette somme n'est pas nulle, il n'y a pas de solution.
- **Si $\displaystyle\sum_{k=0}^{n-1} w^k(b) = 0$**, on pose $x_0 = -\dfrac{1}{n} \displaystyle\sum_{k=1}^{n-1} k\, w^k(b)$. Alors

$$x_0 - w(x_0) = -\frac{1}{n} \left( \sum_{k=1}^{n-1} w^k(b) - (n - 1) w^n(b) \right) = -\frac{1}{n} \big( -b - (n - 1) b \big) = b.$$

Les solutions sont les $x_0 + y$, où $y \in \ker(\mathrm{id} - w)$, c'est-à-dire $u(y) = -\lambda y$.
""",
}
