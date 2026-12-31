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
    r"Morphismes continus de $\mathrm{GL}_n(\R)$ dans $\R_+^*$": r"""
**1.** Comme $i \neq j$, $E_{ij}^2 = 0$. Donc $T_{ij}(\lambda) T_{ij}(-\lambda) = I_n - \lambda^2 E_{ij}^2 = I_n$ : $T_{ij}(\lambda)^{-1} = T_{ij}(-\lambda)$.

**2.** Soit $f$ un morphisme continu de $(\R_+^*, \times)$ dans lui-même. Alors $g = \ln \circ f \circ \exp$ est continue sur $\R$ et vérifie $g(s + t) = g(s) + g(t)$. Donc $g$ est linéaire : $g(t) = \alpha t$. Ainsi $f(x) = x^{\alpha}$, avec $\alpha \in \R$, et toutes ces fonctions conviennent.

**3.** Soit $A$ la matrice diagonale dont le $i$-ième coefficient vaut $2$ et les autres $1$. Alors $A E_{ij} A^{-1} = 2 E_{ij}$, donc $A T_{ij}(\lambda) A^{-1} = T_{ij}(2\lambda)$. On pose $B = T_{ij}(\lambda)$. On obtient

$$ABA^{-1}B^{-1} = T_{ij}(2\lambda) T_{ij}(-\lambda) = T_{ij}(\lambda).$$

**4.** Soit $\varphi$ un tel morphisme. Comme $\R_+^*$ est commutatif, $\varphi(ABA^{-1}B^{-1}) = 1$, donc $\varphi(T_{ij}(\lambda)) = 1$.

D'après la méthode du pivot de Gauss, toute matrice $M \in \mathrm{GL}_n(\R)$ est le produit de matrices $T_{ij}(\lambda)$ et de $D(\det M)$, où $D(t) = \operatorname{Diag}(1, \dots, 1, t)$. Donc $\varphi(M) = \varphi(D(\det M))$.

- $\varphi(D(-1))^2 = \varphi(I_n) = 1$ et $\varphi(D(-1)) > 0$, donc $\varphi(D(-1)) = 1$. Ainsi $\varphi(D(t)) = \varphi(D(|t|))$.
- $t \in \R_+^* \mapsto \varphi(D(t))$ est un morphisme continu : d'après la question 2, c'est $t \mapsto t^{\alpha}$.

Les morphismes cherchés sont donc les $M \mapsto |\det M|^{\alpha}$, avec $\alpha \in \R$. Réciproquement, ils conviennent tous.
""",
    "Dimension de l'espace des matrices $M$ telles que $AMB = 0$": r"""
$E$ est le noyau de l'application linéaire $M \mapsto AMB$ : c'est un sous-espace vectoriel de $\mathcal{M}_n(\R)$.

**Dimension.** On note $r = \operatorname{rg} A$ et $s = \operatorname{rg} B$. Il existe des matrices inversibles telles que $A = P J_r Q$ et $B = P' J_s Q'$, où $J_r = \begin{pmatrix} I_r & 0 \\ 0 & 0 \end{pmatrix}$. Alors

$$AMB = 0 \iff J_r (Q M P') J_s = 0.$$

L'application $M \mapsto N = QMP'$ est un automorphisme de $\mathcal{M}_n(\R)$. Il suffit donc de calculer la dimension de $\{N \mid J_r N J_s = 0\}$.

La matrice $J_r N J_s$ s'obtient en gardant les coefficients $n_{ij}$ pour $i \leqslant r$ et $j \leqslant s$, et en remplaçant les autres par $0$. La condition impose donc la nullité de ces $rs$ coefficients, et laisse les autres libres. Ainsi

$$\dim E = n^2 - \operatorname{rg}(A) \operatorname{rg}(B).$$
""",
    "Inverse d'une matrice de Vandermonde par interpolation": r"""
**1.** On note $V_n(x_1, \dots, x_n)$ ce déterminant. On considère $D(X) = V_n(x_1, \dots, x_{n-1}, X)$. En développant par rapport à la dernière ligne, $D$ est un polynôme de degré au plus $n - 1$, dont le coefficient de $X^{n-1}$ est $V_{n-1}(x_1, \dots, x_{n-1})$. Il s'annule en $x_1, \dots, x_{n-1}$, car deux lignes sont alors égales. Donc

$$D(X) = V_{n-1}(x_1, \dots, x_{n-1}) \prod_{i=1}^{n-1} (X - x_i).$$

On prend $X = x_n$. Par récurrence, $\det V = \displaystyle\prod_{1 \leqslant i < j \leqslant n} (x_j - x_i)$.

**2.** Les $x_i$ sont distincts, donc $\det V \neq 0$ et $V$ est inversible. On introduit les polynômes de Lagrange, pour $1 \leqslant j \leqslant n$ :

$$L_j = \prod_{l \neq j} \frac{X - x_l}{x_j - x_l} = \sum_{k=1}^{n} w_{kj} X^{k-1}, \qquad L_j(x_i) = \delta_{ij}.$$

On pose $W = (w_{kj})$. Le coefficient $(i, j)$ de $VW$ est $\displaystyle\sum_{k=1}^{n} x_i^{k-1} w_{kj} = L_j(x_i) = \delta_{ij}$. Donc $V^{-1} = W$ : la $j$-ième colonne de $V^{-1}$ est formée des coefficients de $L_j$.

Plus explicitement, en notant $\sigma_m^{(j)}$ la somme des produits de $m$ éléments distincts pris parmi les $x_l$ pour $l \neq j$, avec $\sigma_0^{(j)} = 1$,

$$w_{kj} = \frac{(-1)^{n-k}\, \sigma_{n-k}^{(j)}}{\displaystyle\prod_{l \neq j} (x_j - x_l)}.$$
""",
    r"Rendre une matrice inversible en ajoutant $\pm 1$ sur la diagonale": r"""
Pour $\varepsilon = (\varepsilon_1, \dots, \varepsilon_n) \in \{-1, 1\}^n$, on note $D_{\varepsilon} = \operatorname{Diag}(\varepsilon_1, \dots, \varepsilon_n)$. On va montrer que

$$\sum_{\varepsilon \in \{-1, 1\}^n} \varepsilon_1 \cdots \varepsilon_n \det(A + D_{\varepsilon}) = 2^n.$$

**Développement du déterminant.** Chaque $\varepsilon_i$ ne figure que dans la $i$-ième ligne. Donc

$$\det(A + D_{\varepsilon}) = \sum_{I \subset [\![1, n]\!]} c_I \prod_{i \in I} \varepsilon_i,$$

où les réels $c_I$ ne dépendent que de $A$. Pour $I = [\![1, n]\!]$, on prend $\varepsilon_i$ dans toutes les lignes, et $c_I = 1$.

**Calcul de la somme.** Comme $\varepsilon_i^2 = 1$, on a $\varepsilon_1 \cdots \varepsilon_n \displaystyle\prod_{i \in I} \varepsilon_i = \prod_{i \notin I} \varepsilon_i$. Or

$$\sum_{\varepsilon} \prod_{i \notin I} \varepsilon_i = 2^{\operatorname{card}(I)} \prod_{i \notin I} \big( 1 + (-1) \big),$$

qui est nul dès que $I \neq [\![1, n]\!]$, et vaut $2^n$ si $I = [\![1, n]\!]$. D'où la formule.

**Conclusion.** La somme n'est pas nulle, donc l'un des déterminants $\det(A + D_{\varepsilon})$ ne l'est pas. La matrice $A + D_{\varepsilon}$ correspondante est inversible.
""",
    r"Indépendance de formes linéaires et déterminant $\det(f_i(x_j))$": r"""
**(i) ⟹ (ii).** On raisonne par contraposée. Si $\varphi$ n'est pas surjective, $\operatorname{Im} \varphi$ est un sous-espace strict de $\C^p$, donc inclus dans un hyperplan. Il existe $(\lambda_1, \dots, \lambda_p) \neq 0$ tel que, pour tout $x \in E$,

$$\lambda_1 f_1(x) + \dots + \lambda_p f_p(x) = 0.$$

Donc $\displaystyle\sum_{i=1}^{p} \lambda_i f_i = 0$, et la famille est liée.

**(ii) ⟹ (iii).** On note $(e_1, \dots, e_p)$ la base canonique de $\C^p$. Pour chaque $j$, il existe $x_j \in E$ tel que $\varphi(x_j) = e_j$. Alors $\left( f_i(x_j) \right) = I_p$, de déterminant $1$.

**(iii) ⟹ (i).** On suppose $\displaystyle\sum_{i=1}^{p} \lambda_i f_i = 0$. En évaluant en $x_1, \dots, x_p$, on obtient une relation entre les lignes $L_i$ de la matrice $\left( f_i(x_j) \right)$ : $\displaystyle\sum_{i=1}^{p} \lambda_i L_i = 0$. Comme la matrice est inversible, ses lignes sont libres, et tous les $\lambda_i$ sont nuls. La famille est libre.
""",
    "Matrices à diagonale impaire et problème des $2p + 1$ masses": r"""
Le déterminant d'une matrice entière est un polynôme à coefficients entiers en ses coefficients. On peut donc le calculer modulo $2$.

**1.** Modulo $2$, $A$ est la matrice identité. Donc $\det A \equiv 1 \pmod 2$ : $\det A$ est impair, donc non nul, et $A$ est inversible.

**2.** Modulo $2$, $A$ est égale à $J - I_n$, où $J$ est la matrice dont tous les coefficients valent $1$. Les valeurs propres de $J$ sont $n$ (simple) et $0$ (d'ordre $n - 1$), donc $\det(J - I_n) = (-1)^{n-1}(n - 1)$. Ainsi $\det A \equiv n - 1 \pmod 2$.

- **Si $n$ est pair**, $\det A$ est impair, et $A$ est inversible.
- **Si $n$ est impair**, ce n'est plus toujours vrai. La matrice $nI_n - J$ a des coefficients diagonaux égaux à $n - 1$, pairs, et les autres égaux à $-1$, impairs. La somme de chaque ligne est nulle : elle n'est pas inversible.

**3.** On note $m_1, \dots, m_{2p+1}$ les masses. Pour chaque $i$, l'hypothèse donne une relation $\displaystyle\sum_{j \neq i} a_{ij} m_j = 0$, où $p$ des $a_{ij}$ valent $1$ et les $p$ autres $-1$. On pose $a_{ii} = 0$. La matrice $A = (a_{ij})$ est de taille $2p + 1$, et son noyau contient

$$(m_1, \dots, m_{2p+1}) \qquad \text{et} \qquad (1, 1, \dots, 1).$$

En supprimant la dernière ligne et la dernière colonne de $A$, on obtient une matrice de taille paire $2p$, à diagonale paire et aux autres coefficients impairs. Elle est inversible d'après la question 2. Donc $\operatorname{rg} A \geqslant 2p$, et $\ker A$ est de dimension $1$ au plus. Il est engendré par $(1, \dots, 1)$, donc les masses sont toutes égales.
""",
    "Formes linéaires telles que $f(AB) = f(BA)$ et endomorphismes d'algèbre": r"""
**1.** On note $E_{ij}$ les matrices élémentaires, avec $E_{ij} E_{kl} = \delta_{jk} E_{il}$.

- Si $i \neq j$, $E_{ij} = E_{ii} E_{ij}$ et $E_{ij} E_{ii} = 0$. Donc $f(E_{ij}) = f(0) = 0$.
- $E_{ii} = E_{ij} E_{ji}$ et $E_{jj} = E_{ji} E_{ij}$. Donc $f(E_{ii}) = f(E_{jj})$. On note $c$ cette valeur commune.

Par linéarité, pour $M = (m_{ij})$, $f(M) = \displaystyle\sum_{i, j} m_{ij} f(E_{ij}) = c \sum_{i=1}^{n} m_{ii} = c \operatorname{tr}(M)$.

**2.** On pose $f = \operatorname{tr} \circ g$. C'est une forme linéaire. Comme $g$ est un endomorphisme d'algèbre,

$$f(AB) = \operatorname{tr}\big( g(A) g(B) \big) = \operatorname{tr}\big( g(B) g(A) \big) = f(BA).$$

D'après la question 1, il existe $c \in \K$ tel que $\operatorname{tr} \circ g = c \operatorname{tr}$. On évalue en $I_n$ : comme $g(I_n) = I_n$, on obtient $n = cn$, donc $c = 1$. Ainsi $\operatorname{tr} \circ g = \operatorname{tr}$.
""",
    r"Rang de la comatrice et équation $\operatorname{Com}(A) = A$": r"""
**1.** On note $c_{ij}$ les cofacteurs de $A$. Le coefficient $(i, j)$ de $\operatorname{Com}(A)^{\top} A$ est $\displaystyle\sum_{k=1}^{n} c_{ki} a_{kj}$. C'est le développement, par rapport à la $i$-ième colonne, du déterminant de la matrice obtenue en remplaçant la $i$-ième colonne de $A$ par la $j$-ième. Il vaut $\det A$ si $i = j$, et $0$ sinon, car deux colonnes sont alors égales.

**2.**

- Si $\operatorname{rg} A = n$, la relation montre que $\operatorname{Com}(A)$ est inversible, de rang $n$.
- Si $\operatorname{rg} A = n - 1$, $\operatorname{Com}(A)^{\top} A = 0$, donc $\operatorname{Im} A \subset \ker \operatorname{Com}(A)^{\top}$, et $\operatorname{rg} \operatorname{Com}(A) \leqslant 1$. De plus, l'un des mineurs d'ordre $n - 1$ de $A$ n'est pas nul. Donc le rang est $1$.
- Si $\operatorname{rg} A \leqslant n - 2$, tous les mineurs d'ordre $n - 1$ sont nuls, et $\operatorname{Com}(A) = 0$.

**3.** On suppose $\operatorname{Com}(A) = A$. Les rangs sont égaux. Comme $n \geqslant 3$, $n - 1 \neq 1$ : la question 2 impose $\operatorname{rg} A = n$ ou $A = 0$.

Si $A$ est inversible, $A^{\top} A = \det(A) I_n$. En prenant la trace, $n \det A = \displaystyle\sum_{i, j} a_{ij}^2 > 0$, donc $\det A > 0$. En prenant le déterminant, $(\det A)^2 = (\det A)^n$, donc $(\det A)^{n-2} = 1$ et $\det A = 1$. Ainsi $A^{\top} A = I_n$ : $A$ est une matrice orthogonale directe.

Réciproquement, $A = 0$ convient. Si $A$ est orthogonale de déterminant $1$, $\operatorname{Com}(A)^{\top} = A^{-1} = A^{\top}$, donc $\operatorname{Com}(A) = A$.

Les solutions sont la matrice nulle et les éléments de $\mathrm{SO}_n(\R)$.
""",
    "Moyenne sur un groupe fini et supplémentaire stable (théorème de Maschke)": r"""
**1.** L'application $g \mapsto h \circ g$ est à valeurs dans $G$, et injective car $h$ est inversible. Comme $G$ est fini, c'est une bijection. Donc, pour tout $h \in G$,

$$h \circ p = \frac{1}{|G|} \sum_{g \in G} h \circ g = p, \qquad \text{puis} \qquad p \circ p = \frac{1}{|G|} \sum_{h \in G} h \circ p = p.$$

Donc $p$ est un projecteur.

**2.** On montre que $\operatorname{Im} p = V^G$. Si $x \in V^G$, $p(x) = x$, donc $x \in \operatorname{Im} p$. Si $x = p(y)$, alors $h(x) = (h \circ p)(y) = p(y) = x$ pour tout $h \in G$, donc $x \in V^G$.

Le rang d'un projecteur est égal à sa trace :

$$\dim(V^G) = \operatorname{rg} p = \operatorname{tr} p = \frac{1}{|G|} \sum_{g \in G} \operatorname{tr}(g).$$

**3.** Soit $q$ un projecteur d'image $V$. On fait la moyenne de ses conjugués :

$$\pi = \frac{1}{|G|} \sum_{g \in G} g \circ q \circ g^{-1}.$$

- $\operatorname{Im} \pi \subset V$, car $V$ est stable par tout $g \in G$.
- Pour $x \in V$, $g^{-1}(x) \in V$, donc $q(g^{-1}(x)) = g^{-1}(x)$ et $\pi(x) = x$.

Donc $\pi$ est un projecteur d'image $V$. De plus, pour $h \in G$, $h \circ \pi \circ h^{-1} = \dfrac{1}{|G|} \displaystyle\sum_{g \in G} (hg) \circ q \circ (hg)^{-1} = \pi$ : $\pi$ commute avec $h$. Donc $\ker \pi$ est stable par $h$. C'est un supplémentaire de $V$ stable par $G$.
""",
    "Réduction d'une matrice bordée par une colonne $Y$ et sa transposée": r"""
**1.** Les $n - 1$ premières colonnes de $A$ sont proportionnelles au dernier vecteur $e_n$ de la base canonique, et ne sont pas toutes nulles. La dernière colonne est $\begin{pmatrix} Y \\ z \end{pmatrix}$, avec $Y \neq 0$. Donc $\operatorname{rg} A = 2$ et $\dim \ker A = n - 2$ : $0$ est racine de $\chi_A$ d'ordre au moins $n - 2$. Donc $\chi_A = X^{n-2}(X - \lambda)(X - \mu)$.

$\lambda + \mu = \operatorname{tr} A = z$. On calcule $A^2 = \begin{pmatrix} Y Y^{\top} & zY \\ z Y^{\top} & \alpha + z^2 \end{pmatrix}$. Comme $\operatorname{tr}(Y Y^{\top}) = \alpha$, $\lambda^2 + \mu^2 = \operatorname{tr}(A^2) = 2\alpha + z^2$. Donc $\lambda\mu = \dfrac{z^2 - (2\alpha + z^2)}{2} = -\alpha$, et

$$\chi_A = X^{n-2}(X^2 - zX - \alpha).$$

**2.** On pose $f_1 = \begin{pmatrix} Y \\ 0 \end{pmatrix}$ et $f_2 = e_n$. C'est une base de $\operatorname{Im} A$, et $A f_1 = \alpha f_2$, $A f_2 = f_1 + z f_2$. L'endomorphisme induit sur $\operatorname{Im} A$ a pour matrice $\begin{pmatrix} 0 & 1 \\ \alpha & z \end{pmatrix}$, dont le rang est celui de $A^2$. Donc $\operatorname{rg}(A^2) = 2$ si $\alpha \neq 0$, et $\operatorname{rg}(A^2) = 1$ si $\alpha = 0$.

D'après le théorème de Cayley-Hamilton appliqué à cet endomorphisme induit, $(A^2 - zA - \alpha I_n) A = 0$. Donc $\pi_A$ divise $X(X^2 - zX - \alpha)$. On montre qu'il y a égalité.

- **Si $\alpha \neq 0$**, $0$ est valeur propre de $A$, donc $X$ divise $\pi_A$. Le vecteur $f_2$ n'est pas propre, donc le polynôme minimal de l'endomorphisme induit est de degré $2$ : c'est $X^2 - zX - \alpha$, qui divise $\pi_A$. Il est premier avec $X$. Donc $\pi_A = X(X^2 - zX - \alpha)$.
- **Si $\alpha = 0$**, $X(X^2 - zX) = X^2(X - z)$. Si $z \neq 0$, $0$ et $z$ sont valeurs propres, et $X(X - z)$ n'annule pas $A$, car $A^2 = zA$ entraînerait $\operatorname{rg}(A^2) = 2$. Si $z = 0$, $A^2 \neq 0$. Dans les deux cas, $\pi_A = X^2(X - z)$.
""",
    r"Diagonaliser l'endomorphisme $M \mapsto M + \operatorname{tr}(AM)B$": r"""
**1.** On pose $g = f - \mathrm{id}$, donc $g(M) = \operatorname{tr}(AM) B$, et $t = \operatorname{tr}(AB)$. Alors

$$g^2(M) = \operatorname{tr}\big( A \operatorname{tr}(AM) B \big) B = \operatorname{tr}(AM) \operatorname{tr}(AB) B = t\, g(M).$$

Donc $(f - \mathrm{id})^2 = t(f - \mathrm{id})$ : le polynôme $(X - 1)(X - 1 - t)$ annule $f$.

**2. Si $\operatorname{tr}(AB) \neq 0$**, ce polynôme est scindé à racines simples : $f$ est diagonalisable. Ses éléments propres sont

- la valeur propre $1$, de sous-espace propre $\{M \mid \operatorname{tr}(AM) = 0\}$, qui est un hyperplan car $A \neq 0$ ;
- la valeur propre $1 + \operatorname{tr}(AB)$, de sous-espace propre la droite dirigée par $B$, car $g(B) = tB$.

**Si $\operatorname{tr}(AB) = 0$**, $(X - 1)^2$ annule $f$, et $1$ est la seule valeur propre possible. Si $f$ était diagonalisable, on aurait $f = \mathrm{id}$, donc $g = 0$. Or $g(A^{\top}) = \operatorname{tr}(A A^{\top}) B \neq 0$, car $A \neq 0$ et $B \neq 0$. Donc $f$ n'est pas diagonalisable.
""",
    r"Matrice réelle diagonalisable sur $\C$ : forme réduite sur $\R$": r"""
**Les valeurs propres réelles.** Pour $\lambda \in \R$, le rang de $A - \lambda I_n$ est le même sur $\R$ et sur $\C$. On peut donc choisir une base de $\ker(A - \lambda I_n)$ formée de vecteurs réels.

**Les valeurs propres non réelles.** Comme $A$ est réelle, elles vont par paires conjuguées. Soit $\lambda = a + ib$, avec $b \neq 0$. Soit $(Z_1, \dots, Z_m)$ une base de $\ker(A - \lambda I_n)$. En conjuguant, $(\overline{Z_1}, \dots, \overline{Z_m})$ est une base de $\ker(A - \overline{\lambda} I_n)$.

On écrit $Z_k = X_k + iY_k$, avec $X_k, Y_k \in \R^n$. Les parties réelle et imaginaire de $AZ_k = \lambda Z_k$ sont

$$AX_k = aX_k - bY_k, \qquad AY_k = aY_k + bX_k.$$

Dans $(Y_k, X_k)$, $A$ agit donc par la matrice $\begin{pmatrix} a & -b \\ b & a \end{pmatrix}$.

**On réunit ces vecteurs.** $A$ est diagonalisable sur $\C$ : les vecteurs propres réels, les $Z_k$ et les $\overline{Z_k}$, pour toutes les valeurs propres, forment une base de $\C^n$. Comme $\operatorname{Vect}_{\C}(Z_k, \overline{Z_k}) = \operatorname{Vect}_{\C}(X_k, Y_k)$, on peut remplacer chaque couple $(Z_k, \overline{Z_k})$ par $(Y_k, X_k)$ : on obtient $n$ vecteurs réels qui engendrent $\C^n$. Leur déterminant n'est pas nul, donc ils forment une base de $\R^n$. Dans cette base, la matrice de $A$ a la forme annoncée.
""",
    "Théorème de Kronecker : polynômes entiers dont les racines sont de module au plus 1": r"""
**1.** On note $\sigma_k$ la somme des produits de $k$ racines d'indices distincts. Alors $a_{n-k} = (-1)^k \sigma_k(z_1, \dots, z_n)$ pour $1 \leqslant k \leqslant n$.

**2.** $\sigma_{n-k}$ est une somme de $\dbinom{n}{n-k} = \dbinom{n}{k}$ termes de module au plus $1$. Donc $|a_k| \leqslant \dbinom{n}{k}$. Les $a_k$ sont des entiers bornés : il n'y a qu'un nombre fini de choix, et $S_n$ est fini.

**3.** On note $C$ cette matrice et $(e_1, \dots, e_n)$ la base canonique. Alors $Ce_k = e_{k+1}$ pour $k < n$, donc $C^k e_1 = e_{k+1}$, et

$$C^n e_1 = Ce_n = -\sum_{k=0}^{n-1} a_k e_{k+1} = -\sum_{k=0}^{n-1} a_k C^k e_1.$$

Donc $P(C) e_1 = 0$, puis $P(C) C^k e_1 = 0$ pour tout $k$, et $P(C) = 0$. Si $Q$ est un polynôme non nul de degré strictement inférieur à $n$, $Q(C) e_1 \neq 0$, car $(e_1, \dots, e_n)$ est libre. Le polynôme minimal de $C$ est donc $P$, de degré $n$. Il divise $\chi_C$, unitaire de degré $n$ : $\chi_C = P$.

**4.** On trigonalise $C$ sur $\C$, avec pour diagonale $z_1, \dots, z_n$. Alors $C^p$ est semblable à une matrice triangulaire de diagonale $z_1^p, \dots, z_n^p$. On pose $Q_p = \chi_{C^p} = \displaystyle\prod_{i=1}^{n} (X - z_i^p)$. Il est unitaire de degré $n$, à coefficients entiers car $C^p \in \mathcal{M}_n(\Z)$, et ses racines sont de module au plus $1$. Donc $Q_p \in S_n$.

**5.** Comme $S_n$ est fini, l'ensemble des racines de ses éléments est fini. Pour $i$ fixé, les $z_i^p$, pour $p \in \N$, sont dans cet ensemble. Il existe donc $p < q$ tels que $z_i^p = z_i^q$. Si $z_i \neq 0$, $z_i^{q-p} = 1$, donc $|z_i| = 1$. On a même montré que $z_i$ est une racine de l'unité.
""",
    "Diagonalisabilité d'une matrice par blocs construite avec $A$ et $I_n$": r"""
**1.** $B - I_{2n} = \begin{pmatrix} A - I_n & A \\ 0 & 0 \end{pmatrix}$. En retranchant le second bloc de colonnes au premier, on ne change pas le rang :

$$\operatorname{rg}(B - I_{2n}) = \operatorname{rg} \begin{pmatrix} -I_n & A \\ 0 & 0 \end{pmatrix} = n.$$

**2.** On en déduit $\dim \ker(B - I_{2n}) = n$. De plus, $\chi_B = \chi_A \cdot (X - 1)^n$.

**Condition nécessaire.** On suppose $B$ diagonalisable. La multiplicité de $1$ dans $\chi_B$ est alors égale à $\dim \ker(B - I_{2n}) = n$, donc $1$ n'est pas racine de $\chi_A$. De plus, il existe un polynôme $P$ scindé à racines simples tel que $P(B) = 0$. Le premier bloc diagonal de $P(B)$ est $P(A)$, donc $P(A) = 0$ et $A$ est diagonalisable.

**Condition suffisante.** On suppose $A$ diagonalisable, et $1$ non valeur propre de $A$. Pour $\lambda \in \operatorname{Sp}(A)$, l'application $X \mapsto \begin{pmatrix} X \\ 0 \end{pmatrix}$ est injective de $\ker(A - \lambda I_n)$ dans $\ker(B - \lambda I_{2n})$. Donc

$$\dim \ker(B - I_{2n}) + \sum_{\lambda \in \operatorname{Sp}(A)} \dim \ker(B - \lambda I_{2n}) \geqslant n + n = 2n,$$

et $B$ est diagonalisable.

**Conclusion.** $B$ est diagonalisable si et seulement si $A$ est diagonalisable et n'a pas $1$ pour valeur propre.
""",
    r"Symétries à coefficients entiers et conjugaison dans $\mathrm{GL}_2(\Z)$": r"""
**1.** Si $M$ est inversible, $M^{-1} = \dfrac{1}{\det M} \operatorname{Com}(M)^{\top}$.

**2.** Si $M \in \mathrm{GL}_2(\Z)$, $\det M$ et $\det M^{-1}$ sont des entiers de produit $1$, donc $\det M = \pm 1$. Réciproquement, si $M \in \mathcal{M}_2(\Z)$ et $\det M = \pm 1$, la formule précédente montre que $M^{-1}$ est à coefficients entiers. L'ensemble $\mathrm{GL}_2(\Z)$ contient $I_2$, et il est stable par produit et par inverse : c'est un groupe. Comme $\det S_a = -1$ et $\det T_a = 1$, $S_a$ et $T_a$ en font partie.

**3.** $T_b S_a T_b^{-1} = \begin{pmatrix} 1 & a - b \\ 0 & -1 \end{pmatrix} \begin{pmatrix} 1 & -b \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 1 & a - 2b \\ 0 & -1 \end{pmatrix} = S_{a-2b}$.

**4.** $1$ est valeur propre de $M$, et le système $MX = X$ est à coefficients entiers : il a une solution non nulle dans $\Q^2$. En la multipliant par un rationnel, on obtient un vecteur propre $(u, v) \in \Z^2$ avec $u$ et $v$ premiers entre eux. D'après le théorème de Bézout, il existe $s, t \in \Z$ tels que $ut - vs = 1$. La matrice $P_1 = \begin{pmatrix} u & s \\ v & t \end{pmatrix}$ est dans $\mathrm{GL}_2(\Z)$, et

$$P_1^{-1} M P_1 = \begin{pmatrix} 1 & a \\ 0 & d \end{pmatrix}, \qquad a, d \in \Z.$$

La trace de $M$ est nulle, donc $d = -1$ et $M = P_1 S_a P_1^{-1}$.

On écrit $a = 2b + \varepsilon$, avec $\varepsilon \in \{0, 1\}$. D'après la question 3, $T_b S_a T_b^{-1} = S_{\varepsilon}$. Donc $M = P S_{\varepsilon} P^{-1}$ avec $P = P_1 T_b^{-1} \in \mathrm{GL}_2(\Z)$.
""",
    "$P(A) = P(B)$ avec $P$ injective et $A$, $B$ diagonalisables": r"""
On va retrouver $A$ et $B$ à partir de $P(A) = P(B)$, avec un même polynôme.

**Un polynôme qui inverse $P$ sur les valeurs propres.** On note $\lambda_1, \dots, \lambda_r$ les éléments distincts de $\operatorname{Sp}(A) \cup \operatorname{Sp}(B)$, qui sont réels. Comme $P$ est injective sur $\R$, les réels $P(\lambda_1), \dots, P(\lambda_r)$ sont distincts. D'après l'interpolation de Lagrange, il existe $Q \in \R[X]$ tel que

$$Q(P(\lambda_i)) = \lambda_i \qquad \text{pour } 1 \leqslant i \leqslant r.$$

**On applique $Q$.** $A$ est diagonalisable : $A = R \operatorname{Diag}(\alpha_1, \dots, \alpha_n) R^{-1}$, où les $\alpha_j$ sont parmi les $\lambda_i$. Donc

$$Q(P(A)) = R \operatorname{Diag}\big( Q(P(\alpha_1)), \dots, Q(P(\alpha_n)) \big) R^{-1} = R \operatorname{Diag}(\alpha_1, \dots, \alpha_n) R^{-1} = A.$$

De même, $Q(P(B)) = B$.

**Conclusion.** $A = Q(P(A)) = Q(P(B)) = B$.
""",
    "Valeurs propres communes et équation $AC = CB$": r"""
**1.** Il existe une colonne $X \neq 0$ telle que $AX = \lambda X$. $B$ et $B^{\top}$ ont les mêmes valeurs propres : il existe une colonne $Y \neq 0$ telle que $B^{\top} Y = \lambda Y$, soit $Y^{\top} B = \lambda Y^{\top}$. On pose $C = XY^{\top}$, qui n'est pas nulle. Alors

$$AC = (AX) Y^{\top} = \lambda C \qquad \text{et} \qquad CB = X(Y^{\top} B) = \lambda C.$$

**2.** On écrit $C = P J_r Q$, avec $P, Q$ inversibles et $J_r = \begin{pmatrix} I_r & 0 \\ 0 & 0 \end{pmatrix}$. On pose $A' = P^{-1} A P$ et $B' = Q B Q^{-1}$. L'égalité $AC = CB$ devient $A' J_r = J_r B'$. Avec des blocs,

$$\begin{pmatrix} A_1 & 0 \\ A_3 & 0 \end{pmatrix} = \begin{pmatrix} B_1 & B_2 \\ 0 & 0 \end{pmatrix}.$$

Donc $A_1 = B_1$, $A_3 = 0$ et $B_2 = 0$. Les matrices $A'$ et $B'$ sont triangulaires par blocs, et $\chi_{A_1} = \chi_{B_1}$, de degré $r$, divise $\chi_{A'} = \chi_A$ et $\chi_{B'} = \chi_B$.

**3. Pour $r = 1$**, la réciproque est vraie : un diviseur commun de degré $1$ donne une valeur propre commune, et la question 1 fournit une matrice $C$ de rang $1$.

**En général, elle est fausse.** On prend $n = r = 2$, $A = 0$ et $B = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$. Alors $\chi_A = \chi_B = X^2$. Si $C$ était de rang $2$ avec $AC = CB$, on aurait $CB = 0$, donc $B = 0$ : c'est faux.
""",
    r"Éléments propres de $P \mapsto (X^2 - 1)P' - 2(nX - a)P$": r"""
**Endomorphisme.** $\Phi_a$ est linéaire. Pour $0 \leqslant k \leqslant 2n$,

$$\Phi_a(X^k) = (k - 2n) X^{k+1} + 2a X^k - k X^{k-1}.$$

Le terme en $X^{k+1}$ disparaît pour $k = 2n$, donc $\Phi_a(X^k) \in \R_{2n}[X]$.

**Analyse.** Soit $P \neq 0$ tel que $\Phi_a(P) = \lambda P$. Alors $(X^2 - 1) P' = (2nX - 2a + \lambda) P$, et

$$\frac{P'}{P} = \frac{2nX - 2a + \lambda}{(X - 1)(X + 1)} = \frac{\alpha}{X - 1} + \frac{\beta}{X + 1}, \qquad \alpha = n - a + \frac{\lambda}{2}, \quad \beta = n + a - \frac{\lambda}{2}.$$

Or $\dfrac{P'}{P} = \displaystyle\sum_j \frac{m_j}{X - z_j}$, où les $z_j$ sont les racines complexes de $P$ et les $m_j$ leurs multiplicités. Par unicité de la décomposition en éléments simples, $P$ n'a pas d'autre racine que $1$ et $-1$, et $\alpha$ et $\beta$ sont leurs multiplicités. Donc $\alpha = k \in \N$ et $\beta = 2n - k \in \N$, d'où $k \in [\![0, 2n]\!]$, et

$$\lambda = 2(a + k - n), \qquad P = c\,(X - 1)^k (X + 1)^{2n-k}.$$

**Synthèse.** Pour $k \in [\![0, 2n]\!]$, ces polynômes sont dans $E$, et les calculs se remontent.

**Conclusion.** Les valeurs propres de $\Phi_a$ sont les $2n + 1$ nombres $\lambda_k = 2(a + k - n)$, pour $0 \leqslant k \leqslant 2n$. Le sous-espace propre associé à $\lambda_k$ est la droite dirigée par $(X - 1)^k (X + 1)^{2n-k}$. Comme $\dim E = 2n + 1$, $\Phi_a$ est diagonalisable. Comme $a \notin \Z$, aucun $\lambda_k$ n'est nul : $\Phi_a$ est un automorphisme.
""",
    r"Un sous-groupe de $\mathrm{GL}_n(\C)$ d'exposant fini, par la trace": r"""
**1.** Si $M$ est nilpotente, $M^k$ aussi : sa seule valeur propre est $0$, et $\operatorname{tr}(M^k) = 0$.

Réciproquement, on suppose que $M$ a des valeurs propres non nulles. On note $\lambda_1, \dots, \lambda_r$ celles qui sont distinctes, de multiplicités $m_1, \dots, m_r \geqslant 1$. Alors $\displaystyle\sum_{i=1}^{r} m_i \lambda_i^k = 0$ pour $1 \leqslant k \leqslant r$. Le déterminant de ce système linéaire en les $m_i$ est

$$\det(\lambda_i^k) = \lambda_1 \cdots \lambda_r \prod_{i < j} (\lambda_j - \lambda_i) \neq 0.$$

Donc tous les $m_i$ sont nuls, ce qui est contradictoire. Ainsi $\chi_M = X^n$, et $M$ est nilpotente.

**2.** Soient $A, B \in G$ de même image. Par linéarité, $\operatorname{tr}(AM) = \operatorname{tr}(BM)$ pour tout $M \in \operatorname{Vect}(G)$. On pose $U = AB^{-1} \in G$. Pour $k \geqslant 1$, avec $M = B^{-1} U^{k-1} \in G$,

$$\operatorname{tr}(U^k) = \operatorname{tr}(A B^{-1} U^{k-1}) = \operatorname{tr}(B B^{-1} U^{k-1}) = \operatorname{tr}(U^{k-1}).$$

Donc $\operatorname{tr}(U^k) = n$ pour tout $k \in \N$. Alors, pour $k \geqslant 1$,

$$\operatorname{tr}\big( (U - I_n)^k \big) = \sum_{j=0}^{k} \binom{k}{j} (-1)^{k-j}\, n = 0.$$

D'après la question 1, $U - I_n$ est nilpotente. Or $U^N = I_n$, et $X^N - 1$ est scindé à racines simples : $U$ est diagonalisable, donc $U - I_n$ aussi. Une matrice diagonalisable et nilpotente est nulle. Donc $U = I_n$ et $A = B$.

**Conséquence.** Pour $M \in G$, les valeurs propres de $M$ sont des racines $N$-ièmes de l'unité. Donc $\operatorname{tr}(M)$ ne prend qu'un nombre fini de valeurs, au plus $N^n$. L'application injective est à valeurs dans un ensemble fini : $G$ est fini, de cardinal au plus $(N^n)^p \leqslant N^{n^3}$.
""",
    "Traces nulles jusqu'à l'ordre $n - 1$ : la matrice est diagonalisable": r"""
On note $\lambda_1, \dots, \lambda_r$ les valeurs propres non nulles distinctes de $A$, et $m_1, \dots, m_r \geqslant 1$ leurs multiplicités. En trigonalisant $A$ sur $\C$, on obtient, pour $k \geqslant 1$,

$$\operatorname{tr}(A^k) = \sum_{i=1}^{r} m_i \lambda_i^k.$$

**On a $r \geqslant 1$**, car $\operatorname{tr}(A^n) \neq 0$.

**On a $r = n$.** On suppose par l'absurde que $r \leqslant n - 1$. L'hypothèse donne $\displaystyle\sum_{i=1}^{r} m_i \lambda_i^k = 0$ pour $1 \leqslant k \leqslant r$. C'est un système linéaire de $r$ équations en $m_1, \dots, m_r$. Son déterminant se ramène à un déterminant de Vandermonde :

$$\det\left( \lambda_i^k \right)_{1 \leqslant k, i \leqslant r} = \lambda_1 \cdots \lambda_r \prod_{1 \leqslant i < j \leqslant r} (\lambda_j - \lambda_i) \neq 0.$$

Donc tous les $m_i$ sont nuls, ce qui est contradictoire.

**Conclusion.** $A$ a $n$ valeurs propres distinctes : elle est diagonalisable.
""",
    "Valeurs propres d'une matrice stochastique": r"""
On note $U$ la colonne dont tous les coefficients valent $1$, et $\|X\|_{\infty} = \displaystyle\max_i |x_i|$.

**1.** La somme de chaque ligne vaut $1$, donc $MU = U$ : $1$ est valeur propre. Soient $\lambda \in \C$ et $X \neq 0$ tels que $MX = \lambda X$. On choisit $i$ tel que $|x_i| = \|X\|_{\infty}$. Alors

$$|\lambda|\, |x_i| = \left| \sum_{j=1}^{n} m_{ij} x_j \right| \leqslant \sum_{j=1}^{n} m_{ij} |x_j| \leqslant |x_i|,$$

et $|\lambda| \leqslant 1$, car $|x_i| > 0$.

**2.** Avec les mêmes notations, on isole le terme $j = i$ : $(\lambda - m_{ii}) x_i = \displaystyle\sum_{j \neq i} m_{ij} x_j$. Donc

$$|\lambda - m_{ii}| \leqslant 1 - m_{ii}.$$

On suppose $|\lambda| = 1$. En élevant au carré, $1 - 2m_{ii} \operatorname{Re}(\lambda) + m_{ii}^2 \leqslant 1 - 2m_{ii} + m_{ii}^2$. Comme $m_{ii} > 0$, $\operatorname{Re}(\lambda) \geqslant 1$. Avec $|\lambda| = 1$, on obtient $\lambda = 1$.

**3.** L'inclusion $\ker(M - I_n) \subset \ker(M - I_n)^2$ est claire. Soit $X \in \ker(M - I_n)^2$. On pose $Y = (M - I_n) X$. Alors $MY = Y$ et $MX = X + Y$, donc, par récurrence, $M^k X = X + kY$ pour tout $k \in \N$.

D'après le calcul de la question 1, $\|MZ\|_{\infty} \leqslant \|Z\|_{\infty}$ pour toute colonne $Z$. Donc $\|M^k X\|_{\infty} \leqslant \|X\|_{\infty}$, et

$$k \|Y\|_{\infty} = \|M^k X - X\|_{\infty} \leqslant 2 \|X\|_{\infty} \qquad \text{pour tout } k.$$

Donc $Y = 0$, c'est-à-dire $X \in \ker(M - I_n)$.
""",
    "Racine carrée d'une matrice complexe inversible": r"""
**1.** On raisonne par récurrence sur $n$. Le cas $n = 1$ est clair. Soit $M \in \mathcal{M}_n(\C)$, avec $n \geqslant 2$. $\chi_M$ a une racine $\lambda$ dans $\C$. On complète un vecteur propre associé en une base : $M$ est semblable à $\begin{pmatrix} \lambda & L \\ 0 & M' \end{pmatrix}$. Par hypothèse de récurrence, $M' = QT'Q^{-1}$, avec $T'$ triangulaire. En conjuguant par $\begin{pmatrix} 1 & 0 \\ 0 & Q \end{pmatrix}$, on obtient une matrice triangulaire.

**2.** Pour chaque valeur distincte $\alpha$ parmi les $\alpha_i$, on choisit $\beta \in \C$ tel que $\beta^2 = \alpha$. D'après l'interpolation de Lagrange, il existe un polynôme $f$ qui prend en $\alpha$ la valeur $\beta$ choisie. Alors $f(\alpha_i)^2 = \alpha_i$ pour tout $i$, et $f(D)^2 = \operatorname{Diag}\big( f(\alpha_i)^2 \big) = D$.

**3.** Pour $2 \leqslant m \leqslant n - 1$, le coefficient de $X^m$ dans $\phi^2$ est $\displaystyle\sum_{k + l = m - 2} c_k c_l = c_{m-1}$. Les coefficients de $1$ et de $X$ sont nuls. Le reste est donc

$$\sum_{m=2}^{n-1} c_{m-1} X^m = \phi - X - c_{n-1} X^n.$$

(Pour $n = 1$, le reste est nul.) En particulier, $X^n$ divise $\phi^2 - \phi + X$.

**4.** $(1 - 2\phi)^2 = 1 - 4\phi + 4\phi^2$, donc $X^n$ divise $(1 - 2\phi)^2 - (1 - 4X)$. On pose $g(X) = 1 - 2\phi\left( -\dfrac{X}{4} \right)$. Alors $X^n$ divise $g^2 - (1 + X)$. Si $N$ est nilpotente, $N^n = 0$, donc $g(N)^2 = I_n + N$.

**5.** D'après la décomposition de Dunford, $A = D + N$, avec $D$ diagonalisable, $N$ nilpotente, $DN = ND$, et $D, N \in \C[A]$. Les valeurs propres de $D$ sont celles de $A$, donc $D$ est inversible, et $D^{-1} \in \C[D] \subset \C[A]$. On écrit

$$A = D(I_n + N'), \qquad N' = D^{-1} N,$$

où $N'$ est nilpotente, car $D^{-1}$ et $N$ commutent. D'après la question 2, appliquée à une forme diagonale de $D$, il existe un polynôme $f$ tel que $f(D)^2 = D$. On pose $R = f(D) g(N') \in \C[A]$. Les éléments de $\C[A]$ commutent, donc $R^2 = f(D)^2 g(N')^2 = D(I_n + N') = A$.
""",
    r"Série des $\operatorname{tr}(A^k)/k$ et polynôme caractéristique": r"""
**1.** $\lambda$ est valeur propre de $A$ si et seulement si $\lambda I_n - A$ n'est pas inversible, c'est-à-dire si $\chi_A(\lambda) = \det(\lambda I_n - A) = 0$. Le polynôme $\chi_A$ est de degré $n \geqslant 1$ : il a au moins une racine complexe, et un nombre fini. Donc $\operatorname{Sp}(A)$ est fini et non vide, et $\rho(A)$ est bien défini.

**2.** On note $\lambda_1, \dots, \lambda_n$ les valeurs propres, répétées selon leur multiplicité. Alors $P_A(X) = X^n \displaystyle\prod_{i=1}^{n} \left( \frac{1}{X} - \lambda_i \right) = \prod_{i=1}^{n} (1 - \lambda_i X)$, et

$$\frac{P_A'}{P_A} = \sum_{i=1}^{n} \frac{-\lambda_i}{1 - \lambda_i X} = \sum_{\lambda_i \neq 0} \frac{1}{X - \frac{1}{\lambda_i}}.$$

**3.** Pour $t \in [0, 1]$, $1 - \lambda_i t \neq 0$ : si $t < 1$, $|\lambda_i t| < 1$, et si $t = 1$, $\lambda_i \neq 1$. Donc $\dfrac{P_A'}{P_A}$ est continue sur $[0, 1]$.

Soit $\lambda = \lambda_i$. La somme géométrique donne, pour $N \geqslant 1$ et $t \in [0, 1]$,

$$\frac{\lambda}{1 - \lambda t} = \sum_{k=1}^{N} \lambda^k t^{k-1} + \frac{\lambda^{N+1} t^N}{1 - \lambda t}.$$

On intègre sur $[0, 1]$. En notant $C$ un majorant de $t \mapsto \dfrac{1}{|1 - \lambda t|}$ sur $[0, 1]$,

$$\left| \int_0^1 \frac{\lambda}{1 - \lambda t}\,\mathrm{d}t - \sum_{k=1}^{N} \frac{\lambda^k}{k} \right| \leqslant C \int_0^1 t^N\,\mathrm{d}t = \frac{C}{N + 1} \longrightarrow 0.$$

Donc $\displaystyle\sum \frac{\lambda_i^k}{k}$ converge, de somme $\displaystyle\int_0^1 \frac{\lambda_i}{1 - \lambda_i t}\,\mathrm{d}t$. On additionne ces $n$ séries. Comme $\operatorname{tr}(A^k) = \displaystyle\sum_{i=1}^{n} \lambda_i^k$, la série $\displaystyle\sum \frac{\operatorname{tr}(A^k)}{k}$ converge, et sa somme est $-\displaystyle\int_0^1 \frac{P_A'(t)}{P_A(t)}\,\mathrm{d}t$.
""",
    "Bicommutant d'un endomorphisme": r"""
**1.** Pour toute partie $A$, $\mathcal{C}(A)$ contient $\mathrm{id}$, et il est stable par combinaison linéaire et par composition : c'est une sous-algèbre de $\mathcal{L}(E)$. En particulier, $\mathcal{B}(f)$ en est une. Si $u$ commute avec $f$, il commute avec tout polynôme en $f$. Donc $\K[f] \subset \mathcal{B}(f)$.

**2.** Comme $f^{n-1} \neq 0$ et $f^n = 0$, il existe $x \in E$ tel que $f^{n-1}(x) \neq 0$, et $(x, f(x), \dots, f^{n-1}(x))$ est une base de $E$. Soit $g \in \mathcal{B}(f)$. Comme $f \in \mathcal{C}(\{f\})$, $g$ commute avec $f$. On écrit $g(x) = \displaystyle\sum_{k=0}^{n-1} a_k f^k(x) = P(f)(x)$. Alors, pour tout $j$,

$$g(f^j(x)) = f^j(g(x)) = f^j(P(f)(x)) = P(f)(f^j(x)).$$

$g$ et $P(f)$ coïncident sur une base : $g = P(f) \in \K[f]$.

**3.** Soit $g \in \mathcal{B}(f)$.

**$G_1$ et $G_2$ sont stables par $g$.** Le projecteur sur $G_1$ parallèlement à $G_2$ commute avec $f$, car $G_1$ et $G_2$ sont stables par $f$. Donc $g$ commute avec ce projecteur, et stabilise son image $G_1$ et son noyau $G_2$. On note $g_1$ et $g_2$ les endomorphismes induits.

**$g_i \in \mathcal{B}(f_i)$.** Soit $u_1 \in \mathcal{L}(G_1)$ qui commute avec $f_1$. On le prolonge par $0$ sur $G_2$ : l'endomorphisme $u$ obtenu commute avec $f$, donc avec $g$. En restreignant à $G_1$, $g_1 u_1 = u_1 g_1$. On raisonne de même pour $g_2$.

**Conclusion.** Par hypothèse, il existe $P_1, P_2 \in \K[X]$ tels que $g_1 = P_1(f_1)$ et $g_2 = P_2(f_2)$. Comme $\pi_{f_1}$ et $\pi_{f_2}$ sont premiers entre eux, le théorème des restes chinois donne $P \in \K[X]$ tel que $P \equiv P_1$ modulo $\pi_{f_1}$ et $P \equiv P_2$ modulo $\pi_{f_2}$. Alors $P(f)$ induit $P_1(f_1) = g_1$ sur $G_1$ et $P_2(f_2) = g_2$ sur $G_2$. Donc $g = P(f) \in \K[f]$.
""",
}
