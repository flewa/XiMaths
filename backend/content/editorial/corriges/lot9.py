CORRIGES = {
    "Centre et rayon du cercle passant par trois points": r"""
**1.** Le milieu de $[AB]$ est $(2, 0)$ et $\overrightarrow{AB} = (4, 0)$ est normal à la médiatrice, qui a donc pour équation

$$x = 2.$$

Le milieu de $[AC]$ est $\left(\frac{1}{2}, \frac{3}{2}\right)$ et $\overrightarrow{AC} = (1, 3)$ est normal à la médiatrice. Son équation est $\left(x - \frac{1}{2}\right) + 3\left(y - \frac{3}{2}\right) = 0$, soit

$$x + 3y = 5.$$

**2.** Le centre $\Omega$ est le point commun aux deux médiatrices : $x = 2$ et $3y = 3$, donc $\Omega(2, 1)$.

**3.** Le rayon est $\Omega A = \sqrt{2^2 + 1^2} = \sqrt{5}$.

**Vérification.** $\Omega B^2 = 2^2 + 1^2 = 5$ et $\Omega C^2 = 1^2 + 2^2 = 5$.
""",
    "Volume d'un tétraèdre et distance d'un sommet à la face opposée": r"""
**1.** On a $\overrightarrow{AB} = (-1, 2, 0)$, $\overrightarrow{AC} = (-1, 0, 3)$ et $\overrightarrow{AD} = (0, 1, 1)$. Alors

$$\overrightarrow{AB} \wedge \overrightarrow{AC} = (6, 3, 2),$$

et $\det(\overrightarrow{AB}, \overrightarrow{AC}, \overrightarrow{AD}) = (6, 3, 2) \cdot (0, 1, 1) = 5$. Le volume du tétraèdre est donc $V = \dfrac{5}{6}$.

**2.** L'aire du triangle $ABC$ est

$$\mathcal{A} = \frac{1}{2} \left\|\overrightarrow{AB} \wedge \overrightarrow{AC}\right\| = \frac{1}{2} \sqrt{36 + 9 + 4} = \frac{7}{2}.$$

**3.** Si $h$ est la distance de $D$ au plan $(ABC)$, alors $V = \dfrac{1}{3} \mathcal{A} h$, donc

$$h = \frac{3V}{\mathcal{A}} = \frac{5/2}{7/2} = \frac{5}{7}.$$

*Avec une équation.* Le vecteur $(6, 3, 2)$ est normal au plan, qui passe par $A(1, 0, 0)$ : une équation est $6x + 3y + 2z = 6$. La formule de la distance donne

$$h = \frac{|6 + 3 + 2 - 6|}{\sqrt{49}} = \frac{5}{7}.$$
""",
    "Théorème de la médiane et points $M$ tels que $MA^2 + MB^2 = k$": r"""
**1.** Soit $M$ un point du plan. Par la relation de Chasles,

$$MA^2 = \left\|\overrightarrow{MI} + \overrightarrow{IA}\right\|^2 = MI^2 + 2\, \overrightarrow{MI} \cdot \overrightarrow{IA} + IA^2,$$

et de même $MB^2 = MI^2 + 2\, \overrightarrow{MI} \cdot \overrightarrow{IB} + IB^2$. On additionne :

$$MA^2 + MB^2 = 2\, MI^2 + 2\, \overrightarrow{MI} \cdot \left(\overrightarrow{IA} + \overrightarrow{IB}\right) + IA^2 + IB^2.$$

Comme $I$ est le milieu de $[AB]$, on a $\overrightarrow{IA} + \overrightarrow{IB} = \vec{0}$ et $IA = IB = \dfrac{AB}{2}$. Il reste

$$MA^2 + MB^2 = 2\, MI^2 + \frac{AB^2}{2}.$$

**2.** D'après 1, $MA^2 + MB^2 = k$ équivaut à $MI^2 = \dfrac{k}{2} - \dfrac{AB^2}{4}$.

- Si $k < \dfrac{AB^2}{2}$, l'ensemble est vide.
- Si $k = \dfrac{AB^2}{2}$, c'est le point $I$.
- Si $k > \dfrac{AB^2}{2}$, c'est le cercle de centre $I$ et de rayon $\sqrt{\dfrac{k}{2} - \dfrac{AB^2}{4}}$.

**3.** Le rayon vaut $\sqrt{13 - 4} = 3$.
""",
    "La droite d'Euler d'un triangle": r"""
On note $R$ le rayon du cercle circonscrit : $OA = OB = OC = R$.

**1.** On a $\overrightarrow{AH} = \overrightarrow{OH} - \overrightarrow{OA} = \overrightarrow{OB} + \overrightarrow{OC}$, donc

$$\overrightarrow{AH} \cdot \overrightarrow{BC} = \left(\overrightarrow{OC} + \overrightarrow{OB}\right) \cdot \left(\overrightarrow{OC} - \overrightarrow{OB}\right) = OC^2 - OB^2 = 0.$$

Le point $H$ est donc sur la hauteur issue de $A$. Les trois sommets jouent le même rôle dans la définition de $H$ : il est aussi sur les hauteurs issues de $B$ et de $C$. Comme le triangle n'est pas aplati, ces hauteurs se coupent en un seul point, l'orthocentre, et c'est $H$.

**2.** Le centre de gravité vérifie $\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = 3\, \overrightarrow{OG}$. Donc $\overrightarrow{OH} = 3\, \overrightarrow{OG}$, et les points $O$, $G$ et $H$ sont alignés.

**3.** Si $O = G$, alors $\overrightarrow{OB} + \overrightarrow{OC} = -\overrightarrow{OA}$. En élevant au carré,

$$2R^2 + 2\, \overrightarrow{OB} \cdot \overrightarrow{OC} = R^2, \qquad \text{donc} \qquad \overrightarrow{OB} \cdot \overrightarrow{OC} = -\frac{R^2}{2}.$$

Alors $BC^2 = \left\|\overrightarrow{OC} - \overrightarrow{OB}\right\|^2 = 2R^2 - 2\, \overrightarrow{OB} \cdot \overrightarrow{OC} = 3R^2$. Le même calcul donne $CA^2 = AB^2 = 3R^2$ : le triangle est équilatéral.
""",
    "Triangle équilatéral et nombres complexes : $a + jb + j^2 c = 0$": r"""
**1.** Le triangle $ABC$ est équilatéral direct si et seulement si $AC = AB$ et l'angle orienté $(\overrightarrow{AB}, \overrightarrow{AC})$ vaut $\frac{\pi}{3}$. Cela signifie que $C$ est l'image de $B$ par la rotation de centre $A$ et d'angle $\frac{\pi}{3}$, c'est-à-dire

$$c - a = e^{i\pi/3} (b - a).$$

**2.** On a $e^{i\pi/3} = -e^{4i\pi/3} = -j^2$. La condition s'écrit $c - a + j^2 (b - a) = 0$, soit

$$-(1 + j^2)\, a + j^2 b + c = 0.$$

Comme $1 + j + j^2 = 0$, on a $-(1 + j^2) = j$, et la condition devient $ja + j^2 b + c = 0$. On multiplie par $j^2 \neq 0$, avec $j^3 = 1$ :

$$a + jb + j^2 c = 0.$$

**3.** Le triangle $ABC$ est équilatéral indirect si et seulement si $ACB$ est équilatéral direct, donc, en échangeant $b$ et $c$ dans la question 2, si et seulement si $a + jc + j^2 b = 0$.

Ainsi $ABC$ est équilatéral si et seulement si

$$(a + jb + j^2 c)(a + j^2 b + jc) = 0.$$

On développe. Les carrés donnent $a^2 + j^3 b^2 + j^3 c^2 = a^2 + b^2 + c^2$. Les termes croisés donnent

$$(j + j^2)\, ab + (j + j^2)\, ac + (j^2 + j^4)\, bc = -(ab + ac + bc),$$

car $j^4 = j$. La condition est donc $a^2 + b^2 + c^2 = ab + bc + ca$.
""",
    "Angle entre deux faces d'un tétraèdre régulier": r"""
**1.** Deux sommets distincts ont exactement une coordonnée en commun, et leurs deux autres coordonnées sont opposées : elles diffèrent de $2$ en valeur absolue. La distance entre deux sommets est donc toujours

$$\sqrt{2^2 + 2^2} = 2\sqrt{2}.$$

**2.** On a $I(1, 0, 0)$ et $\overrightarrow{AB} = (0, -2, -2)$. De plus

$$\overrightarrow{IC} = (-2, 1, -1), \qquad \overrightarrow{ID} = (-2, -1, 1).$$

Alors $\overrightarrow{IC} \cdot \overrightarrow{AB} = -2 + 2 = 0$ et $\overrightarrow{ID} \cdot \overrightarrow{AB} = 2 - 2 = 0$.

C'était prévisible : dans les triangles équilatéraux $ABC$ et $ABD$, les droites $(IC)$ et $(ID)$ sont des médianes, donc aussi des hauteurs.

**3.** On calcule $\overrightarrow{IC} \cdot \overrightarrow{ID} = 4 - 1 - 1 = 2$ et $IC = ID = \sqrt{4 + 1 + 1} = \sqrt{6}$. Donc

$$\cos \theta = \frac{2}{6} = \frac{1}{3},$$

soit un angle $\theta \approx 70{,}5°$ entre deux faces.
""",
    "Triangle d'aire maximale inscrit dans un cercle": r"""
**1.** Une rotation de centre $O$ conserve les aires : on peut placer un sommet en $(1, 0)$. On numérote ensuite les deux autres dans le sens direct. Leurs angles polaires dans $[0, 2\pi]$ s'écrivent $\alpha$ et $\alpha + \beta$, avec $\alpha, \beta \geq 0$ et $\alpha + \beta \leq 2\pi$.

**2.** En développant le déterminant,

$$\det(\overrightarrow{M_1 M_2}, \overrightarrow{M_1 M_3}) = \det(\overrightarrow{OM_1}, \overrightarrow{OM_2}) + \det(\overrightarrow{OM_2}, \overrightarrow{OM_3}) + \det(\overrightarrow{OM_3}, \overrightarrow{OM_1}).$$

Pour deux points du cercle, ce déterminant est le sinus de la différence des angles. On obtient $\sin \alpha + \sin \beta - \sin(\alpha + \beta)$. Cette quantité est positive, car elle est égale à

$$4 \sin \frac{\alpha}{2} \sin \frac{\beta}{2} \sin \frac{\alpha + \beta}{2},$$

où les trois angles sont dans $[0, \pi]$. L'aire est donc $S(\alpha, \beta)$.

**3.** L'ensemble $K = \{(\alpha, \beta) : \alpha \geq 0,\ \beta \geq 0,\ \alpha + \beta \leq 2\pi\}$ est fermé et borné, et $S$ est continue : elle atteint un maximum sur $K$. D'après la forme factorisée, $S$ est nulle si $\alpha = 0$, si $\beta = 0$ ou si $\alpha + \beta = 2\pi$, et strictement positive à l'intérieur. Le maximum est donc atteint à l'intérieur de $K$.

**4.** Ce maximum est atteint en un point critique :

$$\cos \alpha - \cos(\alpha + \beta) = 0 \qquad \text{et} \qquad \cos \beta - \cos(\alpha + \beta) = 0.$$

On pose $\gamma = 2\pi - \alpha - \beta \in \, ]0, 2\pi[$. Alors $\cos \alpha = \cos \beta = \cos \gamma$. L'égalité $\cos \alpha = \cos \beta$ donne $\alpha = \beta$ ou $\alpha + \beta = 2\pi$. Le second cas est exclu, car $\gamma > 0$. De même, $\beta = \gamma$. Donc $\alpha = \beta = \gamma = \dfrac{2\pi}{3}$, et

$$S_{\max} = \frac{1}{2} \cdot 3 \sin \frac{2\pi}{3} = \frac{3\sqrt{3}}{4}.$$

Il est atteint exactement par les triangles équilatéraux.
""",
    "Théorème de Ptolémée par les nombres complexes": r"""
**1.** Le membre de droite vaut

$$ac - ad - bc + bd + ab - bd - ac + cd = ab - ad - bc + cd,$$

et c'est aussi le développement de $(a - c)(b - d)$.

**2.** On prend les modules, avec $a, b, c, d$ les affixes des quatre points. L'inégalité triangulaire donne

$$|a - c|\,|b - d| \leq |a - b|\,|c - d| + |b - c|\,|a - d|.$$

**3.** Une similitude multiplie les deux membres par le même réel : on peut supposer que le cercle est le cercle unité, et que les points le parcourent dans le sens direct. On écrit $a = e^{i\alpha}$, $b = e^{i\beta}$, $c = e^{i\gamma}$ et $d = e^{i\delta}$ avec

$$\alpha < \beta < \gamma < \delta < \alpha + 2\pi.$$

En factorisant par l'angle moitié, et avec $\sigma = \dfrac{\alpha + \beta + \gamma + \delta}{2}$,

$$(a - b)(c - d) = -4 \sin\left(\frac{\alpha - \beta}{2}\right) \sin\left(\frac{\gamma - \delta}{2}\right) e^{i\sigma},$$

$$(b - c)(a - d) = -4 \sin\left(\frac{\beta - \gamma}{2}\right) \sin\left(\frac{\alpha - \delta}{2}\right) e^{i\sigma}.$$

Les quatre angles sont dans $]-\pi, 0[$ : les quatre sinus sont strictement négatifs, et chacun des deux produits de sinus est strictement positif. Les deux nombres complexes sont donc des multiples strictement positifs de $-e^{i\sigma}$. Ils ont le même argument, et l'inégalité triangulaire de la question 2 est une égalité.

**4.** Soient $A, B, C, D$ quatre sommets consécutifs du pentagone. Alors $AB = BC = CD = s$, et $AC = BD = AD = \ell$. La question 3 donne

$$\ell^2 = s^2 + s \ell.$$

Le rapport $x = \dfrac{\ell}{s} > 0$ vérifie $x^2 - x - 1 = 0$. Donc $\dfrac{\ell}{s} = \dfrac{1 + \sqrt{5}}{2}$ : c'est le nombre d'or.
""",
    "Une application qui conserve les distances et fixe l'origine est linéaire": r"""
**1.** Avec $y = 0$, on obtient $\|f(x)\| = \|x\|$ pour tout $x \in E$. On développe ensuite

$$\|f(x) - f(y)\|^2 = \|f(x)\|^2 - 2 \langle f(x), f(y) \rangle + \|f(y)\|^2, \qquad \|x - y\|^2 = \|x\|^2 - 2 \langle x, y \rangle + \|y\|^2.$$

Ces deux quantités sont égales, et les carrés des normes aussi. Donc $\langle f(x), f(y) \rangle = \langle x, y \rangle$.

**2.** D'après 1, $\langle f(e_i), f(e_j) \rangle = \langle e_i, e_j \rangle$. La famille $(f(e_1), \dots, f(e_n))$ est donc orthonormée, donc libre. Elle a $n = \dim E$ éléments : c'est une base orthonormée de $E$.

Soit $x \in E$. On décompose $f(x)$ dans cette base :

$$f(x) = \sum_{i=1}^{n} \langle f(x), f(e_i) \rangle f(e_i) = \sum_{i=1}^{n} \langle x, e_i \rangle f(e_i).$$

Pour chaque $i$, l'application $x \mapsto \langle x, e_i \rangle$ est linéaire. Donc $f$ est linéaire.

**3.** Soit $g$ une application qui conserve les distances. On pose $f = g - g(0)$. Alors $f(0) = 0$ et $f$ conserve les distances : d'après ce qui précède, $f$ est linéaire et conserve la norme, c'est une isométrie vectorielle. Ainsi

$$g : x \mapsto u(x) + b, \qquad u \in \mathrm{O}(E),\ b \in E.$$

Réciproquement, $\|u(x) + b - u(y) - b\| = \|u(x - y)\| = \|x - y\|$ : toutes ces applications conviennent.
""",
    "Développée de la parabole $y = x^2$": r"""
**1.** On a $M'(t) = (1, 2t)$ et $M''(t) = (0, 2)$. Donc

$$\gamma(t) = \frac{\det(M'(t), M''(t))}{\|M'(t)\|^3} = \frac{2}{(1 + 4t^2)^{3/2}}.$$

Le vecteur tangent unitaire est $\vec{T}(t) = \dfrac{(1, 2t)}{\sqrt{1 + 4t^2}}$. En le tournant de $\dfrac{\pi}{2}$, on obtient $\vec{N}(t) = \dfrac{(-2t, 1)}{\sqrt{1 + 4t^2}}$.

**2.** Le centre de courbure est

$$I(t) = M(t) + \frac{1}{\gamma(t)} \vec{N}(t) = (t, t^2) + \frac{1 + 4t^2}{2} (-2t, 1).$$

Son abscisse est $t - t(1 + 4t^2) = -4t^3$. Son ordonnée est $t^2 + \dfrac{1}{2} + 2t^2 = 3t^2 + \dfrac{1}{2}$.

**3.** On note $(X, Y)$ les coordonnées de $I(t)$. Alors $t^2 = \dfrac{1}{3}\left(Y - \dfrac{1}{2}\right)$ et $X^2 = 16 t^6$, donc

$$27 X^2 = 16 \left(Y - \frac{1}{2}\right)^3.$$

Réciproquement, soit $(X, Y)$ un point qui vérifie cette équation. On prend pour $t$ l'unique réel tel que $-4t^3 = X$. Alors $\left(Y - \frac{1}{2}\right)^3 = 27 t^6$, donc $Y - \frac{1}{2} = 3t^2$, et le point est $I(t)$.

**4.** On a $I'(t) = (-12t^2, 6t)$, qui s'annule seulement pour $t = 0$. Le point singulier est $I(0) = \left(0, \dfrac{1}{2}\right)$ : c'est le centre de courbure au sommet de la parabole, là où la courbure est maximale. La développée y présente un point de rebroussement.
""",
    "Inégalité isopérimétrique par les séries de Fourier": r"""
**1.** Comme $z$ est de classe $\mathcal{C}^1$ et $2\pi$-périodique, une intégration par parties donne $c_n(z') = i n c_n$. La formule de Parseval pour la fonction continue $z'$ s'écrit

$$\sum_{n \in \Z} n^2 |c_n|^2 = \frac{1}{2\pi} \int_0^{2\pi} |z'(t)|^2\, \mathrm{d}t = 1.$$

**2.** La formule de Parseval, appliquée au produit scalaire de $z$ et $z'$, donne

$$\int_0^{2\pi} \overline{z(t)}\, z'(t)\, \mathrm{d}t = 2\pi \sum_{n \in \Z} \overline{c_n} \cdot i n c_n = 2 i \pi \sum_{n \in \Z} n |c_n|^2.$$

En prenant la moitié de la partie imaginaire, $A = \pi \displaystyle\sum_{n \in \Z} n |c_n|^2$.

**3.** Pour tout $n \in \Z$, $n \leq n^2$. Donc

$$A = \pi \sum_{n \in \Z} n |c_n|^2 \leq \pi \sum_{n \in \Z} n^2 |c_n|^2 = \pi.$$

L'égalité a lieu si et seulement si $(n^2 - n)|c_n|^2 = 0$ pour tout $n$, c'est-à-dire $c_n = 0$ dès que $n \notin \{0, 1\}$. Alors, comme $z$ est continue et de classe $\mathcal{C}^1$, elle est la somme de sa série de Fourier :

$$z(t) = c_0 + c_1 e^{it}, \qquad |c_1| = 1,$$

où la valeur de $|c_1|$ vient de la question 1. C'est le cercle de centre $c_0$ et de rayon $1$. Réciproquement, ce cercle a une aire égale à $\pi$.

**4.** Une homothétie de rapport $\dfrac{2\pi}{L}$ ramène à la longueur $2\pi$, et multiplie l'aire par $\dfrac{4\pi^2}{L^2}$. Pour une courbe de longueur $L$ qui entoure l'aire $A$,

$$4\pi A \leq L^2,$$

avec égalité seulement pour les cercles. À longueur donnée, le cercle entoure la plus grande aire.
""",
    r"$\sqrt{n}$ est rationnel si et seulement si $n$ est un carré parfait": r"""
**1.** On écrit $\sqrt{n} = \dfrac{a}{b}$, avec $a, b \in \N^*$ premiers entre eux. Alors $a^2 = n b^2$, donc $b$ divise $a^2$. Comme $b$ est premier avec $a$, il est premier avec $a^2$. Un entier qui divise $a^2$ et qui est premier avec lui vaut $1$ : donc $b = 1$ et $n = a^2$.

**2.** Pour $n \geq 1$,

$$n^2 < n(n+1) < (n+1)^2.$$

L'entier $n(n+1)$ est strictement compris entre deux carrés consécutifs : ce n'est pas un carré parfait. D'après 1, $\sqrt{n(n+1)}$ est irrationnel.

**3.** On pose $x = \sqrt{n} + \sqrt{n+1}$. Alors

$$x^2 = 2n + 1 + 2\sqrt{n(n+1)}, \qquad \text{donc} \qquad \sqrt{n(n+1)} = \frac{x^2 - 2n - 1}{2}.$$

Si $x$ était rationnel, $\sqrt{n(n+1)}$ le serait aussi, ce qui contredit la question 2. Donc $x$ est irrationnel.
""",
    "PGCD de $2^a - 1$ et $2^b - 1$": r"""
**1.** On écrit

$$2^a - 1 = 2^r \left(2^{bq} - 1\right) + (2^r - 1).$$

De plus $2^{bq} - 1 = (2^b - 1)\left(1 + 2^b + \dots + 2^{b(q-1)}\right)$ est un multiple de $2^b - 1$ (il est nul si $q = 0$). Donc $2^a - 1 = k (2^b - 1) + (2^r - 1)$ avec $k$ entier. Les diviseurs communs de $2^a - 1$ et $2^b - 1$ sont donc ceux de $2^b - 1$ et $2^r - 1$, d'où l'égalité des PGCD.

**2.** L'algorithme d'Euclide appliqué à $a$ et $b$ produit des restes successifs, dont le dernier non nul est $d = \operatorname{pgcd}(a, b)$. La question 1 s'applique à chaque étape, et le dernier reste $0$ correspond à $2^0 - 1 = 0$. Donc

$$\operatorname{pgcd}(2^a - 1, 2^b - 1) = \operatorname{pgcd}(2^d - 1, 0) = 2^d - 1.$$

**3.** $\operatorname{pgcd}(30, 18) = 6$, donc le PGCD cherché est $2^6 - 1 = 63$.

**4.** On montre la contraposée. Si $n = 1$, alors $2^n - 1 = 1$ n'est pas premier. Si $n = dm$ avec $1 < d < n$, alors $2^d - 1$ divise $2^n - 1$ d'après 2, et

$$1 < 2^d - 1 < 2^n - 1.$$

Donc $2^n - 1$ n'est pas premier.

**Attention.** La réciproque est fausse : $2^{11} - 1 = 2047 = 23 \times 89$.
""",
    "Déchiffrer un message RSA avec de petits nombres": r"""
**1.** Comme $55 = 5 \times 11$, $\varphi(55) = 4 \times 10 = 40$. On cherche l'inverse de $3$ modulo $40$ : $3 \times 27 = 81 = 2 \times 40 + 1$. Donc $d = 27$.

**2.** On a $3d = 81$. Soit $m$ un entier.

- *Modulo $5$.* Si $5$ divise $m$, les deux membres sont nuls. Sinon $m^4 \equiv 1$ d'après le petit théorème de Fermat, et $m^{81} = (m^4)^{20} \cdot m \equiv m$.
- *Modulo $11$.* Si $11$ divise $m$, les deux membres sont nuls. Sinon $m^{10} \equiv 1$, et $m^{81} = (m^{10})^8 \cdot m \equiv m$.

Donc $5$ et $11$ divisent $m^{81} - m$. Comme ils sont premiers entre eux, $55$ le divise aussi.

**3.** D'après 2, $m \equiv m^{81} = (m^3)^{27} \equiv 17^{27} \pmod{55}$.

- *Modulo $5$.* $17 \equiv 2$ et $27 = 4 \times 6 + 3$, donc $17^{27} \equiv 2^3 = 8 \equiv 3$.
- *Modulo $11$.* $17 \equiv 6$ et $27 = 10 \times 2 + 7$, donc $17^{27} \equiv 6^7$. Or $6^2 \equiv 3$, $6^4 \equiv 9$, $6^6 \equiv 27 \equiv 5$, et $6^7 \equiv 30 \equiv 8$.

On cherche $m \in \{0, \dots, 54\}$ congru à $3$ modulo $5$ et à $8$ modulo $11$ : $m = 8$ convient, et il est unique d'après le théorème chinois.

**Vérification.** $8^3 = 512 = 9 \times 55 + 17$.
""",
    r"Nombre de solutions de $x^2 \equiv 1$ modulo 60": r"""
**1.** Dans $\Z/p\Z$, $x^2 = 1$ équivaut à $(x - 1)(x + 1) = 0$. Comme $\Z/p\Z$ est un corps, un produit y est nul si et seulement si l'un des facteurs l'est : $x = 1$ ou $x = -1$. Ces deux solutions sont distinctes, car $p \neq 2$.

**2.** Dans $\Z/4\Z$, les carrés de $0, 1, 2, 3$ sont $0, 1, 0, 1$. Les solutions sont $1$ et $3 = -1$.

**3.** Les entiers $4$, $3$ et $5$ sont premiers entre eux deux à deux. D'après le théorème chinois, l'anneau $\Z/60\Z$ est isomorphe à $\Z/4\Z \times \Z/3\Z \times \Z/5\Z$. L'équation $x^2 = 1$ se résout donc séparément dans chaque facteur, où elle a deux solutions, $1$ et $-1$. Il y a

$$2 \times 2 \times 2 = 8 \text{ solutions.}$$

Chaque choix de signes modulo $4$, $3$ et $5$, dans cet ordre, donne une classe modulo $60$ :

- $(1, 1, 1)$ donne $x = 1$ ;
- $(1, 1, -1)$ donne $x = 49$ ;
- $(1, -1, 1)$ donne $x = 41$ ;
- $(1, -1, -1)$ donne $x = 29$.

Les quatre autres solutions sont les opposées : $59$, $11$, $19$ et $31$. L'ensemble des solutions est donc $\{1, 11, 19, 29, 31, 41, 49, 59\}$.

**À retenir.** Un polynôme de degré $2$ peut avoir plus de deux racines dans un anneau qui n'est pas intègre.
""",
    "561 est un nombre de Carmichael": r"""
**1.** $561 = 3 \times 11 \times 17$.

**2.** Soit $a$ premier avec $561$. Il n'est divisible ni par $3$, ni par $11$, ni par $17$. Le petit théorème de Fermat s'applique à chacun de ces nombres premiers :

- $a^2 \equiv 1 \pmod 3$ et $560 = 2 \times 280$, donc $a^{560} \equiv 1 \pmod 3$ ;
- $a^{10} \equiv 1 \pmod{11}$ et $560 = 10 \times 56$, donc $a^{560} \equiv 1 \pmod{11}$ ;
- $a^{16} \equiv 1 \pmod{17}$ et $560 = 16 \times 35$, donc $a^{560} \equiv 1 \pmod{17}$.

**3.** Les nombres $3$, $11$ et $17$ divisent $a^{560} - 1$ et sont premiers entre eux deux à deux. Leur produit $561$ le divise donc aussi : $a^{560} \equiv 1 \pmod{561}$.

Pourtant $561$ n'est pas premier. La réciproque du petit théorème de Fermat est fausse, même si l'on demande la congruence pour **tous** les entiers $a$ premiers avec $n$.

**4.** Soit $a$ premier avec $n$, et $i \in \{1, \dots, r\}$. Alors $p_i$ ne divise pas $a$, donc $a^{p_i - 1} \equiv 1 \pmod{p_i}$. Comme $n - 1$ est un multiple de $p_i - 1$, on obtient $a^{n-1} \equiv 1 \pmod{p_i}$. Les $p_i$ sont des nombres premiers distincts : leur produit $n$ divise $a^{n-1} - 1$.
""",
    "Une infinité de nombres premiers congrus à 1 modulo 4": r"""
**1.** Comme $a^2 \equiv -1 \pmod p$, l'entier $p$ ne divise pas $a$. Le petit théorème de Fermat donne $a^{p-1} \equiv 1 \pmod p$. Mais aussi

$$a^{p-1} = (a^2)^{(p-1)/2} \equiv (-1)^{(p-1)/2} \pmod p.$$

Donc $(-1)^{(p-1)/2} \equiv 1 \pmod p$. Comme $p > 2$, on a $-1 \not\equiv 1 \pmod p$ : l'exposant $\dfrac{p-1}{2}$ est donc pair, et $p \equiv 1 \pmod 4$.

**2.** Si $p \leq n$, alors $p$ divise $n!$, donc $p$ divise $(n!)^2 + 1 - (n!)^2 = 1$, ce qui est impossible. Donc $p > n \geq 2$, et $p$ est impair.

L'entier $a = n!$ vérifie $a^2 \equiv -1 \pmod p$. D'après 1, $p \equiv 1 \pmod 4$.

**3.** Pour tout $n \geq 2$, l'entier $(n!)^2 + 1 \geq 2$ admet un diviseur premier. D'après 2, il existe donc un nombre premier congru à $1$ modulo $4$ et strictement plus grand que $n$. L'ensemble de ces nombres premiers n'est pas majoré : il est infini.
""",
    "Les triplets pythagoriciens": r"""
**1.** Si un nombre premier divise deux des entiers $x, y, z$, il divise le carré du troisième, donc le troisième. C'est exclu : ils sont premiers entre eux deux à deux.

En particulier, $x$ et $y$ ne sont pas tous les deux pairs. S'ils étaient tous les deux impairs, on aurait $z^2 = x^2 + y^2 \equiv 2 \pmod 4$, ce qui est impossible pour un carré. L'un est donc pair et l'autre impair, et $z$ est impair.

**2.** Les entiers $x$ et $z$ sont impairs : $s = \dfrac{z + x}{2}$ et $t = \dfrac{z - x}{2}$ sont des entiers strictement positifs. On a $s + t = z$ et $s - t = x$. Un diviseur commun à $s$ et $t$ divise donc $z$ et $x$, qui sont premiers entre eux : $s$ et $t$ sont premiers entre eux. Enfin,

$$s t = \frac{z^2 - x^2}{4} = \left(\frac{y}{2}\right)^2.$$

**3.** Les entiers $s$ et $t$ sont premiers entre eux et leur produit est un carré : ce sont des carrés, $s = u^2$ et $t = v^2$, avec $u, v > 0$. Alors

$$z = s + t = u^2 + v^2, \qquad x = s - t = u^2 - v^2, \qquad y = 2\sqrt{st} = 2uv.$$

Comme $x > 0$, on a $u > v$. Les entiers $u$ et $v$ sont premiers entre eux, comme $s$ et $t$. Enfin $z$ est impair, donc $u$ et $v$ sont de parités différentes.

**4.** Pour tous $u > v > 0$,

$$(u^2 - v^2)^2 + (2uv)^2 = u^4 + 2u^2 v^2 + v^4 = (u^2 + v^2)^2.$$

Si de plus $u$ et $v$ sont premiers entre eux et de parités différentes, un nombre premier $p$ qui divise $x$ et $z$ est impair, car $z$ est impair. Il divise $z + x = 2u^2$ et $z - x = 2v^2$, donc $u$ et $v$ : c'est impossible. Le triplet est bien formé d'entiers premiers entre eux.

Pour $z = 65$, on cherche $u^2 + v^2 = 65$ : $64 + 1$ et $49 + 16$. Les solutions sont

- $(u, v) = (8, 1)$, soit $63^2 + 16^2 = 65^2$ ;
- $(u, v) = (7, 4)$, soit $33^2 + 56^2 = 65^2$.
""",
    "L'équation $x^4 + y^4 = z^2$ n'a pas de solution : la descente infinie de Fermat": r"""
**1.** Soit $p$ un nombre premier qui divise $x$ et $y$. Alors $p^4$ divise $z^2$, donc $p^2$ divise $z$. Le triplet $\left(\dfrac{x}{p}, \dfrac{y}{p}, \dfrac{z}{p^2}\right)$ est une solution, avec un dernier terme strictement plus petit que $z$. C'est absurde.

**2.** Le triplet $(x^2, y^2, z)$ vérifie $(x^2)^2 + (y^2)^2 = z^2$, et ses termes sont premiers entre eux. Comme $y^2$ est pair, il existe $u > v > 0$ premiers entre eux, de parités différentes, tels que

$$x^2 = u^2 - v^2, \qquad y^2 = 2uv, \qquad z = u^2 + v^2.$$

Donc $x^2 + v^2 = u^2$. L'entier $x$ est impair, puisqu'il est premier avec $y$, qui est pair. Si $v$ était impair, $u$ serait pair, et on aurait $u^2 = x^2 + v^2 \equiv 2 \pmod 4$ : impossible. Donc $v$ est pair.

**3.** Le triplet $(x, v, u)$ est pythagoricien, ses termes sont premiers entre eux, et $v$ est pair. Il existe donc $r > s > 0$ premiers entre eux tels que

$$x = r^2 - s^2, \qquad v = 2rs, \qquad u = r^2 + s^2.$$

Alors $y^2 = 2uv = 4rs(r^2 + s^2)$, soit $\left(\dfrac{y}{2}\right)^2 = rs(r^2 + s^2)$.

**4.** Les entiers $r$ et $s$ sont premiers entre eux. Un nombre premier qui divise $r$ et $r^2 + s^2$ divise $s^2$, donc $s$ : c'est exclu. De même pour $s$. Les trois entiers $r$, $s$ et $r^2 + s^2$ sont donc premiers entre eux deux à deux, et leur produit est un carré. Chacun est un carré :

$$r = a^2, \qquad s = b^2, \qquad r^2 + s^2 = c^2, \qquad \text{avec } a, b, c > 0.$$

On obtient $a^4 + b^4 = c^2$ : c'est une nouvelle solution. Or

$$c \leq c^2 = u \leq u^2 < u^2 + v^2 = z.$$

Cela contredit le choix de $z$. L'équation n'a donc aucune solution en entiers strictement positifs.

**5.** Une solution de $x^4 + y^4 = z^4$ donnerait la solution $(x, y, z^2)$ de l'équation précédente. Il n'y en a donc pas non plus : c'est le grand théorème de Fermat pour l'exposant $4$.
""",
    "La série des inverses des nombres premiers diverge": r"""
**1.** Si la série converge, la suite de ses restes tend vers $0$ : l'un d'eux est strictement plus petit que $\dfrac{1}{2}$.

**2.** Pour chaque $k > K$, l'ensemble $\{1, \dots, N\}$ contient $\left\lfloor \dfrac{N}{p_k} \right\rfloor \leq \dfrac{N}{p_k}$ multiples de $p_k$. Donc

$$N_1 \leq \sum_{k > K} \frac{N}{p_k} < \frac{N}{2}.$$

**3.** Soit $b^2$ le plus grand carré qui divise $n$, et $a = \dfrac{n}{b^2}$. Si le carré $p^2$ d'un nombre premier divisait $a$, alors $(pb)^2$ diviserait $n$, ce qui contredit le choix de $b$.

Soit maintenant $n \leq N$ un entier compté dans $N_2$ : ses facteurs premiers sont parmi $p_1, \dots, p_K$. On écrit $n = ab^2$.

- L'entier $a$ est un produit de nombres premiers distincts choisis parmi $p_1, \dots, p_K$ : il y a au plus $2^K$ possibilités.
- On a $b^2 \leq n \leq N$, donc $b \leq \sqrt{N}$ : il y a au plus $\sqrt{N}$ possibilités.

Donc $N_2 \leq 2^K \sqrt{N}$.

**4.** On a $N = N_1 + N_2 < \dfrac{N}{2} + 2^K \sqrt{N}$ pour tout $N \geq 1$. Avec $N = 4^{K+1}$, $\sqrt{N} = 2^{K+1}$ et

$$2^K \sqrt{N} = 2^{2K+1} = \frac{N}{2}.$$

On obtient $N < N$, ce qui est absurde. La série des inverses des nombres premiers diverge.

**Ce que cela apprend.** Les nombres premiers sont plus nombreux que les carrés, au sens où $\displaystyle\sum \frac{1}{n^2}$ converge. Cette preuve est due à Paul Erdős.
""",
    "Un théorème taubérien : réciproque partielle du théorème d'Abel": r"""
**1.** La suite $(n a_n)$ converge, donc $(a_n)$ tend vers $0$ : elle est bornée. Pour $|x| < 1$, la série $\sum a_n x^n$ est donc absolument convergente.

**2.** On sépare la somme $f(x_N)$ à l'indice $N$ :

$$S_N - f(x_N) = \sum_{n=1}^{N} a_n (1 - x_N^n) - \sum_{n=N+1}^{+\infty} a_n x_N^n.$$

Pour $x \in [0, 1]$, $0 \leq 1 - x^n = (1 - x)(1 + x + \dots + x^{n-1}) \leq n (1 - x)$. Avec $1 - x_N = \dfrac{1}{N}$, on obtient $0 \leq 1 - x_N^n \leq \dfrac{n}{N}$. L'inégalité triangulaire donne le résultat.

**3.** *Premier terme.* C'est la moyenne de Cesàro de la suite $(n|a_n|)_{n \geq 1}$, qui tend vers $0$ : elle tend donc vers $0$.

*Second terme.* On pose $\varepsilon_N = \displaystyle\sup_{n > N} n|a_n|$, qui tend vers $0$. Pour $n > N$, $|a_n| \leq \dfrac{\varepsilon_N}{n} \leq \dfrac{\varepsilon_N}{N}$. Donc

$$\sum_{n=N+1}^{+\infty} |a_n| x_N^n \leq \frac{\varepsilon_N}{N} \sum_{n=0}^{+\infty} x_N^n = \frac{\varepsilon_N}{N} \cdot \frac{1}{1 - x_N} = \varepsilon_N \to 0.$$

**4.** D'après 2 et 3, $S_N - f(x_N) \to 0$. Comme $x_N \to 1^-$, on a $f(x_N) \to S$. Donc $S_N \to S$ : la série converge et sa somme est $S$.

**5.** On prend $a_n = (-1)^n$. Pour $|x| < 1$, $f(x) = \dfrac{1}{1 + x}$, qui tend vers $\dfrac{1}{2}$ quand $x \to 1^-$. Pourtant la série $\sum (-1)^n$ diverge, car son terme général ne tend pas vers $0$.
""",
    "Le problème du scrutin et le principe de réflexion": r"""
**1.** Un chemin est déterminé par les positions de ses $a$ montées parmi les $n$ pas : il y en a $\displaystyle\binom{n}{a}$. Ceux qui commencent par une montée ont encore $a - 1$ montées à placer parmi $n - 1$ pas : il y en a $\displaystyle\binom{n-1}{a-1}$.

**2.** Soit un chemin de $(1, 1)$ à $(n, a - b)$ qui touche l'axe. On note $T$ l'instant de son premier passage en $0$, et on remplace la partie du chemin située avant $T$ par sa symétrique par rapport à l'axe. On obtient un chemin de $(1, -1)$ à $(n, a - b)$.

Cette transformation est une bijection. En effet, un chemin qui part de $-1$ et arrive en $a - b > 0$ passe forcément par $0$, puisqu'il avance de $1$ en $1$ : on peut refaire la même symétrie avant son premier passage en $0$, et on retrouve le chemin de départ.

**3.** Le candidat $A$ est toujours strictement en tête si et seulement si le chemin commence par une montée, puis ne touche plus l'axe.

Un chemin de $(1, -1)$ à $(n, a - b)$ a $n - 1$ pas et monte de $a - b + 1$ au total. Son nombre de montées est donc $\dfrac{(n - 1) + (a - b + 1)}{2} = a$. Il y a $\displaystyle\binom{n-1}{a}$ tels chemins.

Avec les questions 1 et 2, le nombre de dépouillements favorables est

$$\binom{n-1}{a-1} - \binom{n-1}{a} = \left(\frac{a}{n} - \frac{b}{n}\right) \binom{n}{a}.$$

Tous les chemins sont équiprobables. La probabilité cherchée est donc $\dfrac{a - b}{n} = \dfrac{a - b}{a + b}$.

**4.** Pour $a = 6$ et $b = 4$, on trouve $\dfrac{2}{10} = \dfrac{1}{5}$.
""",
    "Inégalité de Hardy pour les séries": r"""
**1.** Pour $n \geq 1$, $n b_n = a_1 + \dots + a_n$ et $(n-1) b_{n-1} = a_1 + \dots + a_{n-1}$ (c'est encore vrai pour $n = 1$, où les deux membres sont nuls). Donc

$$a_n = n b_n - (n - 1) b_{n-1}.$$

**2.** On remplace $a_n$ par cette expression :

$$b_n^2 - 2 a_n b_n = (1 - 2n) b_n^2 + 2(n - 1) b_n b_{n-1}.$$

Or $2 b_n b_{n-1} \leq b_n^2 + b_{n-1}^2$ et $n - 1 \geq 0$. Donc

$$b_n^2 - 2 a_n b_n \leq (1 - 2n + n - 1) b_n^2 + (n - 1) b_{n-1}^2 = (n-1) b_{n-1}^2 - n b_n^2.$$

**3.** On additionne ces inégalités pour $n$ de $1$ à $N$. Le membre de droite est télescopique :

$$\sum_{n=1}^{N} b_n^2 - 2 \sum_{n=1}^{N} a_n b_n \leq -N b_N^2 \leq 0.$$

**4.** On pose $\displaystyle B_N = \sum_{n=1}^{N} b_n^2$. D'après 3 et l'inégalité de Cauchy-Schwarz,

$$B_N \leq 2 \sum_{n=1}^{N} a_n b_n \leq 2 \left(\sum_{n=1}^{N} a_n^2\right)^{1/2} B_N^{1/2}.$$

Si $B_N > 0$, on divise par $B_N^{1/2}$, puis on élève au carré :

$$B_N \leq 4 \sum_{n=1}^{N} a_n^2 \leq 4 \sum_{n=1}^{+\infty} a_n^2.$$

L'inégalité est évidente si $B_N = 0$. La suite croissante $(B_N)$ est donc majorée : la série $\sum b_n^2$ converge, et on obtient l'inégalité annoncée en faisant tendre $N$ vers l'infini.

**Remarque.** La constante $4$ est la meilleure possible. On s'en approche avec $a_n = \dfrac{1}{\sqrt{n}}$ pour $n \leq M$ et $a_n = 0$ ensuite, quand $M$ tend vers l'infini.
""",
    "Tout sous-groupe fini du groupe multiplicatif d'un corps est cyclique": r"""
**1.** D'après le théorème de Lagrange, l'ordre de chaque élément de $G$ divise $n$. On range les $n$ éléments de $G$ selon leur ordre : $\displaystyle\sum_{d \mid n} \psi(d) = n$.

**2.** On note $\langle x \rangle$ le sous-groupe engendré par $x$. Il a $d$ éléments, et chacun vérifie $y^d = 1$ : ce sont $d$ racines distinctes de $X^d - 1$ dans $\K$. Comme $\K$ est un corps commutatif, ce polynôme de degré $d$ a au plus $d$ racines. Les racines sont donc exactement les éléments de $\langle x \rangle$.

Un élément de $G$ d'ordre $d$ est une racine de $X^d - 1$, donc il est dans $\langle x \rangle$. Or $\langle x \rangle$ est cyclique d'ordre $d$ : il contient exactement $\varphi(d)$ éléments d'ordre $d$. Donc $\psi(d) = \varphi(d)$.

**3.** D'après 2, pour chaque diviseur $d$ de $n$, $\psi(d)$ vaut $0$ ou $\varphi(d)$. Dans tous les cas, $\psi(d) \leq \varphi(d)$. Or

$$\sum_{d \mid n} \psi(d) = n = \sum_{d \mid n} \varphi(d).$$

Toutes les inégalités sont donc des égalités. En particulier $\psi(n) = \varphi(n) \geq 1$ : le groupe $G$ contient un élément d'ordre $n$, donc il est cyclique.

**4.** $\Z/p\Z$ est un corps commutatif fini : le groupe $(\Z/p\Z)^*$ est cyclique, d'ordre $p - 1$. Il existe donc un entier $g$ dont les puissances donnent toutes les classes non nulles modulo $p$.
""",
    "Matrices de trace nulle : diagonale nulle et commutateurs": r"""
**1.** Pour tout $x \neq 0$, il existe un unique scalaire $\lambda_x$ tel que $u(x) = \lambda_x x$. Soient $x$ et $y$ non nuls. Montrons que $\lambda_x = \lambda_y$.

- Si $(x, y)$ est libre, on calcule $u(x + y)$ de deux façons : $\lambda_{x+y}(x + y) = \lambda_x x + \lambda_y y$. Par liberté, $\lambda_x = \lambda_{x+y} = \lambda_y$.
- Si $y = \mu x$, alors $u(y) = \mu \lambda_x x = \lambda_x y$, donc $\lambda_y = \lambda_x$.

Le scalaire $\lambda_x$ ne dépend pas de $x$ : $u$ est une homothétie.

**2.** On raisonne par récurrence sur $n$. Pour $n = 1$, $A = (0)$.

Soit $n \geq 2$. Si $A = \lambda I_n$, alors $\operatorname{tr} A = n\lambda = 0$, donc $A = 0$ et le résultat est vrai. Sinon, d'après 1, il existe $x \in \K^n$ tel que $(x, Ax)$ soit libre. On la complète en une base $(x, Ax, e_3, \dots, e_n)$. Dans cette base, la première colonne est $(0, 1, 0, \dots, 0)$ : $A$ est semblable à

$$\begin{pmatrix} 0 & L \\ C & B \end{pmatrix}, \qquad B \in \mathcal{M}_{n-1}(\K), \quad \operatorname{tr} B = \operatorname{tr} A = 0.$$

Par hypothèse de récurrence, il existe $P$ inversible telle que $P^{-1} B P$ ait une diagonale nulle. Avec $Q = \begin{pmatrix} 1 & 0 \\ 0 & P \end{pmatrix}$,

$$Q^{-1} \begin{pmatrix} 0 & L \\ C & B \end{pmatrix} Q = \begin{pmatrix} 0 & LP \\ P^{-1}C & P^{-1}BP \end{pmatrix},$$

dont la diagonale est nulle.

**3.** Le coefficient $(i, j)$ de $DN - ND$ est $i\, n_{i,j} - n_{i,j}\, j = (i - j)\, n_{i,j}$. Il est nul si $i = j$ : l'application est bien à valeurs dans les matrices de diagonale nulle. Pour $i \neq j$, $i - j \neq 0$. Une matrice $T$ de diagonale nulle a donc un unique antécédent, donné par $n_{i,j} = \dfrac{t_{i,j}}{i - j}$ si $i \neq j$ et $n_{i,i} = 0$.

**4.** Pour toutes matrices $M$ et $N$, $\operatorname{tr}(MN) = \operatorname{tr}(NM)$, donc $\operatorname{tr}(MN - NM) = 0$.

Réciproquement, soit $A$ de trace nulle. D'après 2, $A = P T P^{-1}$ avec $T$ de diagonale nulle. D'après 3, $T = DN - ND$. Alors

$$A = (PDP^{-1})(PNP^{-1}) - (PNP^{-1})(PDP^{-1}),$$

qui est bien de la forme voulue.
""",
    "Fonction de Takagi : continue partout, dérivable nulle part": r"""
**1.** La fonction $d$ est continue sur $\R$ et $0 \leq d \leq \dfrac{1}{2}$. Donc $0 \leq \dfrac{d(2^n x)}{2^n} \leq \dfrac{1}{2^{n+1}}$ pour tout $x$ : la série de fonctions continues converge normalement sur $\R$, et sa somme $T$ est continue.

**2.** Si $u_k < x < v_k$, on pose $\lambda_k = \dfrac{v_k - x}{v_k - u_k} \in \, ]0, 1[$. Alors

$$\frac{f(v_k) - f(u_k)}{v_k - u_k} = \lambda_k\, \frac{f(v_k) - f(x)}{v_k - x} + (1 - \lambda_k)\, \frac{f(x) - f(u_k)}{x - u_k}.$$

C'est une moyenne pondérée de deux taux d'accroissement. Si $u_k = x$ ou $v_k = x$, le quotient est lui-même un taux d'accroissement en $x$. Dans tous les cas, l'écart entre le quotient et $f'(x)$ est majoré par le plus grand des écarts de ces taux avec $f'(x)$, qui tend vers $0$.

**3.** On regarde chaque terme de la série.

- *Si $n \geq k$,* les nombres $2^n u_k$ et $2^n v_k$ sont entiers, donc $d(2^n u_k) = d(2^n v_k) = 0$.
- *Si $n < k$,* la fonction $y \mapsto d(2^n y)$ est affine, de pente $\pm 2^n$, entre deux multiples consécutifs de $\dfrac{1}{2^{n+1}}$. Comme $n + 1 \leq k$, ces multiples sont aussi des multiples de $\dfrac{1}{2^k}$, et l'intervalle $[u_k, v_k]$ est contenu dans un seul de ces morceaux. Le terme $\dfrac{d(2^n \cdot)}{2^n}$ y a donc une pente $\varepsilon_n \in \{-1, 1\}$.

Le morceau qui contient $[u_k, v_k]$ est celui qui contient $[u_{n+1}, v_{n+1}]$, car ces intervalles sont emboîtés : $\varepsilon_n$ ne dépend pas de $k$. En additionnant,

$$\frac{T(v_k) - T(u_k)}{v_k - u_k} = \sum_{n=0}^{k-1} \varepsilon_n.$$

**4.** Supposons $T$ dérivable en $x$. On a $u_k \leq x < v_k$ et $v_k - u_k = \dfrac{1}{2^k} \to 0$ : les deux suites tendent vers $x$. D'après 2 et 3, la suite $\left(\displaystyle\sum_{n=0}^{k-1} \varepsilon_n\right)_k$ convergerait. Mais deux termes consécutifs diffèrent de $\varepsilon_k = \pm 1$ : c'est impossible. Donc $T$ n'est dérivable en aucun point.
""",
    r"Degré et groupe de Galois de $\Q(\sqrt{2}, \sqrt{3})$": r"""
**1.** Supposons $\sqrt{3} = a + b\sqrt{2}$ avec $a, b \in \Q$. Alors $3 = a^2 + 2b^2 + 2ab\sqrt{2}$. Comme $\sqrt{2}$ est irrationnel, $ab = 0$.

- Si $b = 0$, alors $\sqrt{3} = a$ est rationnel : c'est faux.
- Si $a = 0$, alors $3 = 2b^2$, donc $\sqrt{6} = 2|b|$ est rationnel : c'est faux aussi.

Donc $\sqrt{3} \notin \Q(\sqrt{2})$, et $X^2 - 3$ est irréductible sur $\Q(\sqrt{2})$. Par multiplicativité des degrés,

$$[L : \Q] = [L : \Q(\sqrt{2})] \cdot [\Q(\sqrt{2}) : \Q] = 2 \times 2 = 4.$$

**2.** $L$ est le corps de décomposition sur $\Q$ du polynôme $(X^2 - 2)(X^2 - 3)$, dont les racines sont simples. L'extension est donc normale et séparable : elle est galoisienne.

**3.** Un automorphisme $\sigma \in \operatorname{Gal}(L/\Q)$ est déterminé par $\sigma(\sqrt{2})$ et $\sigma(\sqrt{3})$. Il envoie une racine de $X^2 - 2$ sur une racine de $X^2 - 2$, et de même pour $X^2 - 3$ :

$$\sigma(\sqrt{2}) = \pm\sqrt{2}, \qquad \sigma(\sqrt{3}) = \pm\sqrt{3}.$$

Il y a donc au plus $4$ automorphismes. Comme l'extension est galoisienne de degré $4$, il y en a exactement $4$ : les quatre choix de signes conviennent. Chacun est son propre inverse, donc $\operatorname{Gal}(L/\Q) \simeq \Z/2\Z \times \Z/2\Z$.

**4.** Le groupe $\Z/2\Z \times \Z/2\Z$ a cinq sous-groupes : lui-même, le sous-groupe trivial, et trois sous-groupes d'ordre $2$. Par la correspondance de Galois, il y a cinq corps intermédiaires :

$$\Q, \quad \Q(\sqrt{2}), \quad \Q(\sqrt{3}), \quad \Q(\sqrt{6}), \quad L.$$

Le corps $\Q(\sqrt{6})$ est fixé par l'automorphisme qui change les deux signes à la fois.

**5.** On pose $\theta = \sqrt{2} + \sqrt{3}$. Les quatre automorphismes l'envoient sur $\pm\sqrt{2} \pm\sqrt{3}$, qui sont quatre nombres distincts. Seule l'identité fixe $\theta$, donc $\Q(\theta)$ est le corps fixé par le sous-groupe trivial : $\Q(\theta) = L$.
""",
    "Tout groupe d'ordre 15 est cyclique, par les théorèmes de Sylow": r"""
**1.** On note $n_p$ le nombre de $p$-sous-groupes de Sylow de $G$.

- $n_3$ divise $5$ et $n_3 \equiv 1 \pmod 3$ : parmi $1$ et $5$, seul $1$ convient.
- $n_5$ divise $3$ et $n_5 \equiv 1 \pmod 5$ : parmi $1$ et $3$, seul $1$ convient.

Il y a donc un unique sous-groupe $H$ d'ordre $3$ et un unique sous-groupe $K$ d'ordre $5$. Pour $g \in G$, $gHg^{-1}$ est un sous-groupe d'ordre $3$, donc il est égal à $H$ : $H$ est distingué. De même pour $K$.

**2.** L'ordre de $H \cap K$ divise $3$ et $5$ : il vaut $1$, et $H \cap K = \{e\}$.

Soient $h \in H$ et $k \in K$. Comme $K$ est distingué, $hkh^{-1} \in K$, donc $hkh^{-1}k^{-1} \in K$. Comme $H$ est distingué, $kh^{-1}k^{-1} \in H$, donc $hkh^{-1}k^{-1} \in H$. Ce commutateur est dans $H \cap K = \{e\}$, donc $hk = kh$.

**3.** Les groupes $H$ et $K$ sont d'ordre premier, donc cycliques. Soient $h$ un générateur de $H$, d'ordre $3$, et $k$ un générateur de $K$, d'ordre $5$. Ils commutent et leurs ordres sont premiers entre eux : l'ordre de $hk$ est $3 \times 5 = 15$. Donc $G$ est cyclique, engendré par $hk$, et isomorphe à $\Z/15\Z$.

**4.** Non. Pour $|G| = 21 = 3 \times 7$, on a bien $n_7 = 1$, mais $n_3$ divise $7$ et $7 \equiv 1 \pmod 3$ : $n_3$ peut valoir $1$ ou $7$. Il existe d'ailleurs un groupe non abélien d'ordre $21$, formé des applications $x \mapsto ax + b$ de $\Z/7\Z$ dans lui-même avec $a \in \{1, 2, 4\}$ et $b \in \Z/7\Z$.
""",
    r"Opérateur diagonal sur $\ell^2$ : norme et compacité": r"""
**1.** On pose $M = \displaystyle\sup_n |\lambda_n|$. Pour $x = (x_n) \in \ell^2(\N)$,

$$\sum_{n=0}^{+\infty} |\lambda_n x_n|^2 \leq M^2 \sum_{n=0}^{+\infty} |x_n|^2.$$

Donc $T(x) \in \ell^2(\N)$ et $\|T(x)\| \leq M\|x\|$. L'application $T$ est clairement linéaire : elle est continue, et $\|T\| \leq M$. De plus $\|T(e_n)\| = |\lambda_n|$ avec $\|e_n\| = 1$, donc $\|T\| \geq |\lambda_n|$ pour tout $n$. Ainsi $\|T\| = M$.

**2.** Pour $N \in \N$, on note $T_N$ l'opérateur diagonal associé à la suite $(\lambda_0, \dots, \lambda_N, 0, 0, \dots)$. Il est de rang fini et continu, donc compact. L'opérateur $T - T_N$ est diagonal, et la question 1 donne

$$\|T - T_N\| = \sup_{n > N} |\lambda_n| \xrightarrow[N \to +\infty]{} 0.$$

L'ensemble des opérateurs compacts est fermé pour la norme d'opérateur, car $\ell^2(\N)$ est complet. Donc $T$ est compact.

**3.** Il existe $\varepsilon > 0$ et une suite strictement croissante $(n_k)$ telle que $|\lambda_{n_k}| \geq \varepsilon$ pour tout $k$. Pour $k \neq l$, le théorème de Pythagore donne

$$\|T e_{n_k} - T e_{n_l}\|^2 = |\lambda_{n_k}|^2 + |\lambda_{n_l}|^2 \geq 2\varepsilon^2.$$

La suite $(e_{n_k})$ est bornée, mais aucune suite extraite de $(T e_{n_k})$ n'est de Cauchy, donc aucune ne converge. L'opérateur $T$ n'est pas compact.

**4.** L'identité est l'opérateur diagonal associé à $\lambda_n = 1$, qui ne tend pas vers $0$ : elle n'est jamais compacte. Cela signifie que la boule unité fermée de $\ell^2(\N)$ n'est pas compacte, ce qu'affirme le théorème de Riesz pour tout espace normé de dimension infinie.
""",
    "Résoudre $xT = 0$ au sens des distributions": r"""
**1.** Pour $\varphi \in \mathcal{D}(\R)$, $\langle x\delta_0, \varphi \rangle = \langle \delta_0, x\varphi \rangle = 0 \cdot \varphi(0) = 0$.

**2.** Pour $x \in \R$, comme $\varphi(0) = 0$,

$$\varphi(x) = \int_0^1 \frac{\mathrm{d}}{\mathrm{d}t} \big(\varphi(tx)\big)\, \mathrm{d}t = x \int_0^1 \varphi'(tx)\, \mathrm{d}t.$$

On pose $\psi(x) = \displaystyle\int_0^1 \varphi'(tx)\, \mathrm{d}t$. On intègre sur un segment une fonction de classe $\mathcal{C}^\infty$ de $(t, x)$ : $\psi$ est de classe $\mathcal{C}^\infty$ sur $\R$. De plus $\psi(x) = \dfrac{\varphi(x)}{x}$ pour $x \neq 0$, donc $\psi$ est nulle en dehors d'un segment, comme $\varphi$. Ainsi $\psi \in \mathcal{D}(\R)$ et $\varphi = x\psi$.

**3.** Avec les notations de la question 2, $\langle T, \varphi \rangle = \langle T, x\psi \rangle = \langle xT, \psi \rangle = 0$.

**4.** On fixe $\chi \in \mathcal{D}(\R)$ telle que $\chi(0) = 1$. Soit $\varphi \in \mathcal{D}(\R)$. La fonction $\varphi - \varphi(0)\chi$ est dans $\mathcal{D}(\R)$ et s'annule en $0$. D'après 3,

$$\langle T, \varphi \rangle = \varphi(0) \langle T, \chi \rangle = c\, \langle \delta_0, \varphi \rangle, \qquad \text{avec } c = \langle T, \chi \rangle,$$

et $c$ ne dépend pas de $\varphi$. Donc $T = c\,\delta_0$. Réciproquement, ces distributions conviennent d'après 1.

**5.** L'équation $xT = 1$ équivaut à $x\left(T - \operatorname{vp}\left(\dfrac{1}{x}\right)\right) = 0$. D'après 4, les solutions sont

$$T = \operatorname{vp}\left(\frac{1}{x}\right) + c\,\delta_0, \qquad c \in \C.$$
""",
    r"Dérivée de $\ln|x|$ au sens des distributions : la valeur principale de $1/x$": r"""
**1.** La fonction $x \mapsto \ln|x|$ est continue sur $\R^*$, et intégrable au voisinage de $0$ : une primitive de $\ln$ est $x \mapsto x\ln x - x$, qui a une limite finie en $0$. Elle est donc localement intégrable sur $\R$, et définit une distribution.

**2.** On intègre par parties sur $[\varepsilon, +\infty[$. Comme $\varphi$ est à support compact,

$$\int_\varepsilon^{+\infty} \ln(x)\, \varphi'(x)\, \mathrm{d}x = -\ln(\varepsilon)\varphi(\varepsilon) - \int_\varepsilon^{+\infty} \frac{\varphi(x)}{x}\, \mathrm{d}x.$$

Sur $]-\infty, -\varepsilon]$, la dérivée de $\ln|x|$ est encore $\dfrac{1}{x}$, et

$$\int_{-\infty}^{-\varepsilon} \ln|x|\, \varphi'(x)\, \mathrm{d}x = \ln(\varepsilon)\varphi(-\varepsilon) - \int_{-\infty}^{-\varepsilon} \frac{\varphi(x)}{x}\, \mathrm{d}x.$$

On additionne et on change les signes.

**3.** On fait tendre $\varepsilon$ vers $0$.

- Le membre de gauche tend vers $-\displaystyle\int_\R \ln|x|\, \varphi'(x)\, \mathrm{d}x$, car $\ln|x|\, \varphi'$ est intégrable sur $\R$.
- D'après l'inégalité des accroissements finis, $|\varphi(\varepsilon) - \varphi(-\varepsilon)| \leq 2\varepsilon \sup|\varphi'|$. Comme $\varepsilon \ln \varepsilon \to 0$, le premier terme de droite tend vers $0$.

L'intégrale $\displaystyle\int_{|x| > \varepsilon} \frac{\varphi(x)}{x}\, \mathrm{d}x$ a donc une limite, et

$$\left\langle \operatorname{vp}\left(\frac{1}{x}\right), \varphi \right\rangle = -\int_\R \ln|x|\, \varphi'(x)\, \mathrm{d}x = \big\langle (\ln|x|)', \varphi \big\rangle.$$

Cela montre aussi que $\operatorname{vp}\left(\dfrac{1}{x}\right)$ est une distribution, comme dérivée d'une distribution.

**4.** Pour $\varphi \in \mathcal{D}(\R)$,

$$\left\langle x \operatorname{vp}\left(\frac{1}{x}\right), \varphi \right\rangle = \lim_{\varepsilon \to 0^+} \int_{|x| > \varepsilon} \frac{x\varphi(x)}{x}\, \mathrm{d}x = \int_\R \varphi(x)\, \mathrm{d}x = \langle 1, \varphi \rangle.$$

**5.** La fonction $x \mapsto \dfrac{1}{x}$ n'est pas intégrable au voisinage de $0$. Si $\varphi(0) \neq 0$, l'intégrale $\displaystyle\int_\R \frac{\varphi(x)}{x}\, \mathrm{d}x$ diverge. La valeur principale existe seulement parce que l'on retire un intervalle symétrique autour de $0$, où les deux moitiés se compensent.
""",
    "Variation quadratique du mouvement brownien": r"""
On note $\Delta_k = B_{kt/n} - B_{(k-1)t/n}$. Par définition du mouvement brownien, les variables $\Delta_1, \dots, \Delta_n$ sont indépendantes, de loi $\mathcal{N}\left(0, \dfrac{t}{n}\right)$.

**1.** Par linéarité, $E(Q_n) = \displaystyle\sum_{k=1}^{n} E(\Delta_k^2) = n \cdot \frac{t}{n} = t$.

**2.** Pour chaque $k$,

$$\operatorname{Var}(\Delta_k^2) = E(\Delta_k^4) - E(\Delta_k^2)^2 = 3\left(\frac{t}{n}\right)^2 - \left(\frac{t}{n}\right)^2 = \frac{2t^2}{n^2}.$$

Les variables $\Delta_k^2$ sont indépendantes, donc leurs variances s'additionnent :

$$\operatorname{Var}(Q_n) = n \cdot \frac{2t^2}{n^2} = \frac{2t^2}{n}.$$

**3.** Comme $E(Q_n) = t$, $E\left((Q_n - t)^2\right) = \operatorname{Var}(Q_n) = \dfrac{2t^2}{n} \to 0$. Donc $Q_n \to t$ dans $L^2$.

**4.** De la convergence dans $L^2$, on extrait une sous-suite $(Q_{n_j})$ qui converge vers $t$ presque sûrement. Sur un événement de probabilité $1$, on a donc $Q_{n_j}(\omega) \to t$, et la trajectoire $s \mapsto B_s(\omega)$ est continue.

Soit $\omega$ dans cet événement. Supposons que la trajectoire soit à variation bornée sur $[0, t]$, de variation totale $V < +\infty$. Alors

$$Q_{n_j}(\omega) \leq \max_{1 \leq k \leq n_j} |\Delta_k(\omega)| \cdot \sum_{k=1}^{n_j} |\Delta_k(\omega)| \leq V \max_{1 \leq k \leq n_j} |\Delta_k(\omega)|.$$

La trajectoire est continue sur le segment $[0, t]$, donc uniformément continue : ce maximum tend vers $0$. On aurait $Q_{n_j}(\omega) \to 0$, alors que la limite est $t > 0$. C'est absurde.

**Pourquoi c'est important.** On ne peut pas définir $\displaystyle\int H_s\, \mathrm{d}B_s$ trajectoire par trajectoire, comme une intégrale de Stieltjes. C'est ce qui rend nécessaire l'intégrale d'Itô.
""",
    "Ruine du joueur dans le cas biaisé, par une martingale": r"""
On note $\mathcal{F}_n = \sigma(X_1, \dots, X_n)$.

**1.** Pour $n$ fixé, $2^{-S_n}$ est bornée par $2^n$, donc intégrable, et $\mathcal{F}_n$-mesurable. Comme $X_{n+1}$ est indépendante de $\mathcal{F}_n$,

$$E(M_{n+1} \mid \mathcal{F}_n) = M_n\, E\left(2^{-X_{n+1}}\right) = M_n \left(\frac{2}{3} \cdot \frac{1}{2} + \frac{1}{3} \cdot 2\right) = M_n.$$

**2.** Tant que la marche n'est pas sortie, elle est en $0$ ou en $1$. Si les deux pas suivants sont des $+1$, elle atteint $2$ au plus tard au second. Cela a une probabilité $\dfrac{4}{9}$, indépendamment du passé. Donc

$$P(T > 2n) \leq \left(\frac{5}{9}\right)^n \to 0,$$

et $T$ est fini presque sûrement.

**3.** Le processus arrêté $(M_{n \wedge T})$ est une martingale, donc $E(M_{n \wedge T}) = E(M_0) = 1$ pour tout $n$. Comme $S_{n \wedge T} \in \{-1, 0, 1, 2\}$, on a $0 \leq M_{n \wedge T} \leq 2$. De plus $M_{n \wedge T} \to M_T$ presque sûrement. Le théorème de convergence dominée donne $E(M_T) = 1$.

**4.** On note $q$ la probabilité que $S_T = 2$. Alors $M_T$ vaut $2^{-2} = \dfrac{1}{4}$ avec la probabilité $q$, et $2^{1} = 2$ avec la probabilité $1 - q$. Donc

$$1 = \frac{q}{4} + 2(1 - q), \qquad \text{soit} \qquad q = \frac{4}{7}.$$

**Pour comparer.** Dans le cas équitable, $S_n$ est elle-même une martingale, et on trouverait $\dfrac{1}{3}$.
""",
    "Équation de la chaleur : unicité et décroissance par l'énergie": r"""
**1.** La fonction $u^2$ est de classe $\mathcal{C}^1$ sur $[0, +\infty[ \, \times [0, 1]$, et on intègre sur un segment : on peut dériver sous le signe intégral. Avec l'équation, puis une intégration par parties,

$$E'(t) = \int_0^1 u\, \frac{\partial u}{\partial t}\, \mathrm{d}x = \int_0^1 u\, \frac{\partial^2 u}{\partial x^2}\, \mathrm{d}x = \left[u\, \frac{\partial u}{\partial x}\right]_{x=0}^{x=1} - \int_0^1 \left(\frac{\partial u}{\partial x}\right)^2 \mathrm{d}x.$$

Le crochet est nul, car $u(t, 0) = u(t, 1) = 0$.

**2.** Soient $u_1$ et $u_2$ deux solutions avec la même donnée initiale. L'équation est linéaire : $w = u_1 - u_2$ est une solution, nulle à l'instant $0$ et aux bords. Son énergie $E_w$ est positive, décroissante d'après 1, et $E_w(0) = 0$. Donc $E_w(t) = 0$ pour tout $t \geq 0$. Comme $w(t, \cdot)^2$ est continue, positive et d'intégrale nulle, $w = 0$ et $u_1 = u_2$.

**3.** À $t$ fixé, on applique l'inégalité de Poincaré à $v = u(t, \cdot)$ :

$$E'(t) = -\int_0^1 \left(\frac{\partial u}{\partial x}\right)^2 \mathrm{d}x \leq -\pi^2 \int_0^1 u^2\, \mathrm{d}x = -2\pi^2 E(t).$$

La fonction $t \mapsto E(t) e^{2\pi^2 t}$ a donc une dérivée négative ou nulle. Elle est décroissante, et

$$E(t) e^{2\pi^2 t} \leq E(0).$$

**4.** On cherche $u(t, x) = f(t) \sin(\pi x)$, qui s'annule en $x = 0$ et $x = 1$. L'équation donne $f'(t) = -\pi^2 f(t)$. On prend

$$u(t, x) = e^{-\pi^2 t} \sin(\pi x).$$

Alors $E(t) = \dfrac{1}{2} e^{-2\pi^2 t} \displaystyle\int_0^1 \sin^2(\pi x)\, \mathrm{d}x = E(0) e^{-2\pi^2 t}$ : c'est une égalité.
""",
}
