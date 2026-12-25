"""Neuvième lot : géométrie, arithmétique, exercices difficiles et master.

Pas de corrigé : les solutions viennent des membres. Chaque réponse finale a été recalculée
indépendamment (SymPy).
"""

EXERCISES = [
    # ------------------------------------------------------------------ géométrie
    {
        "title": "Centre et rayon du cercle passant par trois points",
        "statement": r"""
Dans le plan muni d'un repère orthonormé, on considère les points $A(0, 0)$, $B(4, 0)$ et $C(1, 3)$.

1. Donner une équation de la médiatrice de $[AB]$ et une équation de la médiatrice de $[AC]$.
2. En déduire les coordonnées du centre $\Omega$ du cercle circonscrit au triangle $ABC$.
3. Calculer le rayon de ce cercle.
""",
        "hints": [
            r"La médiatrice de $[AC]$ passe par le milieu de $[AC]$ et admet $\overrightarrow{AC}$ pour vecteur normal.",
            r"Le centre est à égale distance des trois points : il est sur les deux médiatrices.",
        ],
        "final_answer": "sqrt(5)",
        "difficulty": 1,
        "primary_level": "L1",
        "levels": ["L1", "PTSI", "PCSI", "MPSI", "MP2I", "BCPST1"],
        "topics": ["geometrie-plan-espace"],
    },
    {
        "title": "Volume d'un tétraèdre et distance d'un sommet à la face opposée",
        "statement": r"""
Dans l'espace muni d'un repère orthonormé direct, on considère les points $A(1, 0, 0)$, $B(0, 2, 0)$, $C(0, 0, 3)$ et $D(1, 1, 1)$.

1. Calculer le volume du tétraèdre $ABCD$.
2. Calculer l'aire du triangle $ABC$.
3. En déduire la distance du point $D$ au plan $(ABC)$, puis la retrouver avec une équation de ce plan.
""",
        "hints": [
            r"Le volume du tétraèdre est $\dfrac{1}{6} \left|\det(\overrightarrow{AB}, \overrightarrow{AC}, \overrightarrow{AD})\right|$.",
            r"L'aire du triangle est la moitié de la norme de $\overrightarrow{AB} \wedge \overrightarrow{AC}$.",
            r"Le volume est aussi le tiers de l'aire de la base multipliée par la hauteur.",
        ],
        "final_answer": "5/7",
        "difficulty": 1,
        "primary_level": "PTSI",
        "levels": ["PTSI", "PCSI", "MPSI", "L1"],
        "topics": ["geometrie-plan-espace", "determinants"],
    },
    {
        "title": r"Théorème de la médiane et points $M$ tels que $MA^2 + MB^2 = k$",
        "statement": r"""
Soient $A$ et $B$ deux points distincts du plan, et $I$ le milieu de $[AB]$.

1. Montrer que, pour tout point $M$ du plan, $\displaystyle MA^2 + MB^2 = 2\, MI^2 + \frac{AB^2}{2}$.
2. Soit $k$ un réel. Déterminer, selon la valeur de $k$, l'ensemble des points $M$ du plan tels que $MA^2 + MB^2 = k$.
3. On suppose $AB = 4$ et $k = 26$. Quel est le rayon du cercle obtenu ?
""",
        "hints": [
            r"Écrire $\overrightarrow{MA} = \overrightarrow{MI} + \overrightarrow{IA}$, et de même pour $\overrightarrow{MB}$, puis développer les carrés scalaires.",
            r"$\overrightarrow{IA} + \overrightarrow{IB} = \vec{0}$.",
        ],
        "final_answer": "3",
        "difficulty": 2,
        "primary_level": "L1",
        "levels": ["L1", "PTSI", "PCSI", "MPSI"],
        "topics": ["geometrie-plan-espace"],
    },
    {
        "title": "La droite d'Euler d'un triangle",
        "statement": r"""
Soit $ABC$ un triangle non aplati du plan, $O$ le centre de son cercle circonscrit et $G$ son centre de gravité. On définit le point $H$ par

$$\overrightarrow{OH} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}.$$

1. Montrer que $\overrightarrow{AH} \cdot \overrightarrow{BC} = 0$. En déduire que $H$ est l'orthocentre du triangle.
2. Montrer que $O$, $G$ et $H$ sont alignés, et que $\overrightarrow{OH} = 3\, \overrightarrow{OG}$.
3. Montrer que si $O = G$, alors le triangle est équilatéral.
""",
        "hints": [
            r"$\overrightarrow{AH} = \overrightarrow{OB} + \overrightarrow{OC}$ et $\overrightarrow{BC} = \overrightarrow{OC} - \overrightarrow{OB}$.",
            r"Pour tout point $M$, $\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC} = 3\, \overrightarrow{MG}$.",
            r"Pour 3, élever au carré l'égalité $\overrightarrow{OB} + \overrightarrow{OC} = -\overrightarrow{OA}$ et en déduire $BC$.",
        ],
        "difficulty": 3,
        "primary_level": "L1",
        "levels": ["L1", "MPSI", "PCSI", "PTSI"],
        "topics": ["geometrie-plan-espace"],
    },
    {
        "title": r"Triangle équilatéral et nombres complexes : $a + jb + j^2 c = 0$",
        "statement": r"""
Soient $A$, $B$ et $C$ trois points distincts du plan complexe, d'affixes $a$, $b$ et $c$. On pose $j = e^{2i\pi/3}$.

1. Montrer que le triangle $ABC$ est équilatéral direct si et seulement si $c - a = e^{i\pi/3}(b - a)$.
2. En déduire qu'il est équilatéral direct si et seulement si $a + jb + j^2 c = 0$.
3. Montrer que $ABC$ est équilatéral si et seulement si $a^2 + b^2 + c^2 = ab + bc + ca$.
""",
        "hints": [
            r"La rotation de centre $A$ et d'angle $\frac{\pi}{3}$ envoie $B$ sur $C$.",
            r"$e^{i\pi/3} = -j^2$ et $1 + j + j^2 = 0$.",
            r"Pour 3, développer $(a + jb + j^2 c)(a + j^2 b + jc)$.",
        ],
        "difficulty": 3,
        "primary_level": "MPSI",
        "levels": ["MPSI", "MP2I", "PCSI", "PTSI", "L1"],
        "topics": ["nombres-complexes", "geometrie-plan-espace"],
    },
    {
        "title": "Angle entre deux faces d'un tétraèdre régulier",
        "statement": r"""
Dans l'espace muni d'un repère orthonormé, on considère les points $A(1, 1, 1)$, $B(1, -1, -1)$, $C(-1, 1, -1)$ et $D(-1, -1, 1)$.

1. Vérifier que $ABCD$ est un tétraèdre régulier : ses six arêtes ont la même longueur.
2. Soit $I$ le milieu de $[AB]$. Montrer que les droites $(IC)$ et $(ID)$ sont orthogonales à l'arête $(AB)$.
3. L'angle entre les faces $ABC$ et $ABD$ est l'angle $\theta = \widehat{CID}$. Calculer $\cos \theta$.
""",
        "hints": [
            r"Deux sommets quelconques diffèrent par exactement deux coordonnées, qui changent de signe.",
            r"$\cos \theta = \dfrac{\overrightarrow{IC} \cdot \overrightarrow{ID}}{IC \cdot ID}$.",
        ],
        "final_answer": "1/3",
        "difficulty": 2,
        "primary_level": "PCSI",
        "levels": ["PCSI", "PTSI", "MPSI", "MP2I", "L1"],
        "topics": ["geometrie-plan-espace"],
    },
    {
        "title": "Triangle d'aire maximale inscrit dans un cercle",
        "statement": r"""
On cherche, parmi les triangles inscrits dans le cercle de centre $O$ et de rayon $1$, ceux dont l'aire est la plus grande.

1. Justifier qu'il suffit d'étudier les triangles de sommets $M_1 = (1, 0)$, $M_2 = (\cos \alpha, \sin \alpha)$ et $M_3 = (\cos(\alpha + \beta), \sin(\alpha + \beta))$, avec $\alpha, \beta \geq 0$ et $\alpha + \beta \leq 2\pi$.
2. Montrer que l'aire d'un tel triangle est $\displaystyle S(\alpha, \beta) = \frac{1}{2} \left(\sin \alpha + \sin \beta - \sin(\alpha + \beta)\right)$.
3. Montrer que $S$ atteint un maximum sur l'ensemble de ces couples $(\alpha, \beta)$, et qu'il est atteint à l'intérieur.
4. Déterminer ce maximum, et les triangles pour lesquels il est atteint.
""",
        "hints": [
            r"Pour 2, l'aire vaut $\frac{1}{2} \left|\det(\overrightarrow{M_1 M_2}, \overrightarrow{M_1 M_3})\right|$. Pour le signe, factoriser : $\sin \alpha + \sin \beta - \sin(\alpha + \beta) = 4 \sin \frac{\alpha}{2} \sin \frac{\beta}{2} \sin \frac{\alpha + \beta}{2}$.",
            r"Pour 3, l'ensemble des couples est fermé et borné, et $S$ s'annule sur son bord.",
            r"En un point critique, $\cos \alpha = \cos \beta = \cos(\alpha + \beta)$. Poser $\gamma = 2\pi - \alpha - \beta$.",
        ],
        "final_answer": "3*sqrt(3)/4",
        "difficulty": 3,
        "primary_level": "PC",
        "levels": ["PC", "PSI", "PT", "MP", "MPI", "L2"],
        "topics": ["geometrie-plan-espace", "fonctions-plusieurs-variables"],
    },
    {
        "title": "Théorème de Ptolémée par les nombres complexes",
        "statement": r"""
1. Soient $a, b, c, d \in \C$. Vérifier que $(a - c)(b - d) = (a - b)(c - d) + (b - c)(a - d)$.
2. En déduire que, pour quatre points $A, B, C, D$ du plan, $AC \cdot BD \leq AB \cdot CD + BC \cdot AD$.
3. On suppose que $A, B, C, D$ sont, dans cet ordre, quatre points distincts d'un même cercle. Montrer que $AC \cdot BD = AB \cdot CD + BC \cdot AD$.
4. Application. On considère un pentagone régulier de côté $s$, dont les diagonales ont pour longueur $\ell$. Calculer $\dfrac{\ell}{s}$.
""",
        "hints": [
            r"Pour 3, se ramener au cercle unité et factoriser par l'angle moitié : $e^{i\alpha} - e^{i\beta} = 2i \sin\left(\frac{\alpha - \beta}{2}\right) e^{i(\alpha + \beta)/2}$.",
            r"L'inégalité triangulaire $|z + z'| \leq |z| + |z'|$ est une égalité quand $z$ et $z'$ ont le même argument.",
            r"Pour 4, appliquer 3 à quatre sommets du pentagone : le quadrilatère a trois côtés de longueur $s$, un de longueur $\ell$, et deux diagonales de longueur $\ell$.",
        ],
        "final_answer": "(1 + sqrt(5))/2",
        "difficulty": 4,
        "primary_level": "MPSI",
        "levels": ["MPSI", "MP2I", "PCSI", "L1", "L2"],
        "topics": ["nombres-complexes", "geometrie-plan-espace"],
    },
    {
        "title": "Une application qui conserve les distances et fixe l'origine est linéaire",
        "statement": r"""
Soit $E$ un espace euclidien et $f : E \to E$ une application telle que $f(0) = 0$ et, pour tous $x, y \in E$,

$$\|f(x) - f(y)\| = \|x - y\|.$$

On ne suppose pas $f$ linéaire.

1. Montrer que, pour tous $x, y \in E$, $\langle f(x), f(y) \rangle = \langle x, y \rangle$.
2. Soit $(e_1, \dots, e_n)$ une base orthonormée de $E$. Montrer que $(f(e_1), \dots, f(e_n))$ en est une aussi, puis que $f$ est linéaire.
3. En déduire la forme générale des applications $g : E \to E$ qui conservent les distances.
""",
        "hints": [
            r"Prendre d'abord $y = 0$ : $f$ conserve la norme. Puis développer $\|f(x) - f(y)\|^2$.",
            r"Dans une base orthonormée $(u_1, \dots, u_n)$, $v = \displaystyle\sum_{i=1}^{n} \langle v, u_i \rangle u_i$.",
            r"Pour 3, considérer $f = g - g(0)$.",
        ],
        "difficulty": 3,
        "primary_level": "MP",
        "levels": ["MP", "MPI", "PSI", "PC", "L2", "L3"],
        "topics": ["espaces-euclidiens", "geometrie-plan-espace"],
    },
    {
        "title": r"Développée de la parabole $y = x^2$",
        "statement": r"""
On paramètre la parabole d'équation $y = x^2$ par $M(t) = (t, t^2)$, avec $t \in \R$.

1. Calculer la courbure $\gamma(t)$ de la parabole au point $M(t)$, et un vecteur unitaire normal en ce point.
2. Montrer que le centre de courbure au point $M(t)$ est $\displaystyle I(t) = \left(-4t^3,\ 3t^2 + \frac{1}{2}\right)$.
3. Donner une équation cartésienne de la courbe décrite par $I(t)$, appelée développée de la parabole.
4. Quel point de la développée est singulier ? À quel point de la parabole correspond-il ?
""",
        "hints": [
            r"Le centre de courbure est $I = M + \dfrac{1}{\gamma} \vec{N}$, où $\vec{N}$ est obtenu en tournant le vecteur tangent unitaire $\vec{T}$ de $\frac{\pi}{2}$.",
            r"$\gamma(t) = \dfrac{\det(M'(t), M''(t))}{\|M'(t)\|^3}$.",
            r"Pour 3, exprimer $t^2$ avec l'ordonnée, puis élever l'abscisse au carré.",
        ],
        "difficulty": 3,
        "primary_level": "PT",
        "levels": ["PT", "PTSI", "L2"],
        "topics": ["courbes-coniques"],
    },
    {
        "title": "Inégalité isopérimétrique par les séries de Fourier",
        "statement": r"""
Une courbe fermée simple du plan complexe, de longueur $2\pi$, est paramétrée par une fonction $z : \R \to \C$ de classe $\mathcal{C}^1$, $2\pi$-périodique, telle que $|z'(t)| = 1$ pour tout $t$. Parcourue dans le sens direct, elle entoure l'aire

$$A = \frac{1}{2} \operatorname{Im} \int_0^{2\pi} \overline{z(t)}\, z'(t)\, \mathrm{d}t.$$

On note $\displaystyle c_n = \frac{1}{2\pi} \int_0^{2\pi} z(t) e^{-int}\, \mathrm{d}t$ les coefficients de Fourier de $z$, pour $n \in \Z$.

1. Montrer que $\displaystyle\sum_{n \in \Z} n^2 |c_n|^2 = 1$.
2. Montrer que $\displaystyle A = \pi \sum_{n \in \Z} n |c_n|^2$.
3. En déduire que $A \leq \pi$, avec égalité si et seulement si la courbe est un cercle.
4. Énoncer le résultat pour une courbe de longueur $L$ quelconque.
""",
        "hints": [
            r"Les coefficients de Fourier de $z'$ sont $i n c_n$. Appliquer la formule de Parseval à $z'$.",
            r"La forme polarisée de la formule de Parseval est $\displaystyle\frac{1}{2\pi} \int_0^{2\pi} \overline{f}\, g = \sum_{n \in \Z} \overline{c_n(f)}\, c_n(g)$.",
            r"Pour 3, $n \leq n^2$ pour tout entier relatif $n$. Quand a-t-on l'égalité ?",
        ],
        "difficulty": 4,
        "primary_level": "L3",
        "levels": ["L3", "M1"],
        "topics": ["series-de-fourier", "courbes-coniques"],
    },
    # ------------------------------------------------------------------ arithmétique
    {
        "title": r"$\sqrt{n}$ est rationnel si et seulement si $n$ est un carré parfait",
        "statement": r"""
1. Soit $n \in \N^*$ tel que $\sqrt{n}$ soit rationnel. Montrer que $n$ est le carré d'un entier.
2. Soit $n \in \N^*$. Montrer que $\sqrt{n(n+1)}$ est irrationnel.
3. En déduire que $\sqrt{n} + \sqrt{n+1}$ est irrationnel pour tout $n \in \N^*$.
""",
        "hints": [
            r"Écrire $\sqrt{n} = \dfrac{a}{b}$ avec $a$ et $b$ premiers entre eux, puis $a^2 = n b^2$.",
            r"Encadrer $n(n+1)$ entre deux carrés consécutifs.",
            r"Pour 3, élever au carré.",
        ],
        "difficulty": 2,
        "primary_level": "L1",
        "levels": ["L1", "MPSI", "MP2I"],
        "topics": ["divisibilite-pgcd", "nombres-reels"],
    },
    {
        "title": r"PGCD de $2^a - 1$ et $2^b - 1$",
        "statement": r"""
Soient $a$ et $b$ deux entiers strictement positifs.

1. Soit $a = bq + r$ la division euclidienne de $a$ par $b$. Montrer que $\operatorname{pgcd}(2^a - 1, 2^b - 1) = \operatorname{pgcd}(2^b - 1, 2^r - 1)$.
2. En déduire que $\operatorname{pgcd}(2^a - 1, 2^b - 1) = 2^{\operatorname{pgcd}(a, b)} - 1$.
3. Calculer $\operatorname{pgcd}(2^{30} - 1, 2^{18} - 1)$.
4. Montrer que si $2^n - 1$ est un nombre premier, alors $n$ est premier.
""",
        "hints": [
            r"$2^a - 1 = 2^r (2^{bq} - 1) + (2^r - 1)$.",
            r"$X - 1$ divise $X^q - 1$ : que donne $X = 2^b$ ?",
            r"Pour 2, suivre l'algorithme d'Euclide sur les exposants.",
        ],
        "final_answer": "63",
        "difficulty": 3,
        "primary_level": "MPSI",
        "levels": ["MPSI", "MP2I", "L1", "L2"],
        "topics": ["divisibilite-pgcd"],
    },
    {
        "title": "Déchiffrer un message RSA avec de petits nombres",
        "statement": r"""
On chiffre un message $m \in \{0, \dots, 54\}$ par $c \equiv m^3 \pmod{55}$.

1. Calculer $\varphi(55)$, puis un entier $d \in \{1, \dots, 39\}$ tel que $3d \equiv 1 \pmod{40}$.
2. Montrer que, pour tout entier $m$, $m^{3d} \equiv m \pmod{55}$.
3. On reçoit le message chiffré $c = 17$. Retrouver $m$.
""",
        "hints": [
            r"$55 = 5 \times 11$.",
            r"Pour 2, raisonner modulo $5$ puis modulo $11$, avec le petit théorème de Fermat. Attention aux multiples de $5$ et de $11$.",
            r"Pour 3, calculer $17^d$ modulo $5$ et modulo $11$, puis utiliser le théorème chinois.",
        ],
        "final_answer": "8",
        "difficulty": 2,
        "primary_level": "L2",
        "levels": ["L2", "L1", "MP", "MPI", "MP2I"],
        "topics": ["congruences"],
    },
    {
        "title": r"Nombre de solutions de $x^2 \equiv 1$ modulo 60",
        "statement": r"""
1. Soit $p$ un nombre premier impair. Résoudre l'équation $x^2 = 1$ dans $\Z/p\Z$.
2. Résoudre l'équation $x^2 = 1$ dans $\Z/4\Z$.
3. En déduire le nombre de solutions de $x^2 = 1$ dans $\Z/60\Z$, puis les donner toutes.
""",
        "hints": [
            r"Pour 1, $x^2 - 1 = (x - 1)(x + 1)$, et $\Z/p\Z$ est un corps.",
            r"$60 = 4 \times 3 \times 5$ : utiliser le théorème chinois.",
        ],
        "final_answer": "8",
        "difficulty": 3,
        "primary_level": "MP",
        "levels": ["MP", "MPI", "L2", "L3"],
        "topics": ["congruences", "groupes-anneaux"],
    },
    {
        "title": "561 est un nombre de Carmichael",
        "statement": r"""
Le petit théorème de Fermat affirme que, si $p$ est premier, alors $a^{p-1} \equiv 1 \pmod p$ pour tout entier $a$ premier avec $p$. On étudie sa réciproque.

1. Décomposer $561$ en produit de facteurs premiers.
2. Soit $a$ un entier premier avec $561$. Montrer que $a^{560} \equiv 1$ modulo chacun de ces facteurs premiers.
3. En déduire que $a^{560} \equiv 1 \pmod{561}$. Que peut-on dire de la réciproque du petit théorème de Fermat ?
4. Plus généralement, soit $n = p_1 p_2 \cdots p_r$ un produit de nombres premiers distincts tel que $p_i - 1$ divise $n - 1$ pour tout $i$. Montrer que $a^{n-1} \equiv 1 \pmod n$ pour tout entier $a$ premier avec $n$.
""",
        "hints": [
            r"$561 = 3 \times 187$.",
            r"$560$ est un multiple de $2$, de $10$ et de $16$.",
        ],
        "difficulty": 2,
        "primary_level": "L2",
        "levels": ["L2", "MPSI", "MP2I", "MP", "MPI"],
        "topics": ["congruences"],
    },
    {
        "title": "Une infinité de nombres premiers congrus à 1 modulo 4",
        "statement": r"""
1. Soit $p$ un nombre premier impair. On suppose qu'il existe un entier $a$ tel que $a^2 \equiv -1 \pmod p$. Montrer que $p \equiv 1 \pmod 4$.
2. Soit $n \geq 2$ un entier, et $p$ un diviseur premier de $(n!)^2 + 1$. Montrer que $p > n$ et que $p \equiv 1 \pmod 4$.
3. En déduire qu'il existe une infinité de nombres premiers congrus à $1$ modulo $4$.
""",
        "hints": [
            r"Pour 1, calculer $a^{p-1}$ de deux façons.",
            r"Pour 2, que se passe-t-il si $p \leq n$ ?",
        ],
        "difficulty": 3,
        "primary_level": "MPSI",
        "levels": ["MPSI", "MP2I", "MP", "MPI", "L2"],
        "topics": ["congruences"],
    },
    {
        "title": "Les triplets pythagoriciens",
        "statement": r"""
On cherche les triplets $(x, y, z)$ d'entiers strictement positifs, premiers entre eux dans leur ensemble, tels que $x^2 + y^2 = z^2$.

1. Montrer que $x$, $y$ et $z$ sont premiers entre eux deux à deux, que $z$ est impair, et que l'un des entiers $x$ et $y$ est pair. On suppose désormais que c'est $y$.
2. Montrer que $\dfrac{z + x}{2}$ et $\dfrac{z - x}{2}$ sont deux entiers premiers entre eux, dont le produit est un carré.
3. En déduire qu'il existe deux entiers $u > v > 0$, premiers entre eux et de parités différentes, tels que

$$x = u^2 - v^2, \qquad y = 2uv, \qquad z = u^2 + v^2.$$

4. Vérifier que, réciproquement, toutes ces formules donnent des solutions. Trouver celles pour lesquelles $z = 65$.
""",
        "hints": [
            r"Modulo $4$, un carré est congru à $0$ ou à $1$.",
            r"$y^2 = (z - x)(z + x)$.",
            r"Si un produit de deux entiers strictement positifs premiers entre eux est un carré, chacun est un carré.",
        ],
        "difficulty": 4,
        "primary_level": "MPSI",
        "levels": ["MPSI", "MP2I", "MP", "MPI", "L2", "L3"],
        "topics": ["divisibilite-pgcd"],
    },
    {
        "title": r"L'équation $x^4 + y^4 = z^2$ n'a pas de solution : la descente infinie de Fermat",
        "statement": r"""
On veut montrer que l'équation $x^4 + y^4 = z^2$ n'a pas de solution en entiers strictement positifs. On suppose par l'absurde qu'il en existe, et on en choisit une, $(x, y, z)$, pour laquelle $z$ est le plus petit possible.

On rappelle que les triplets pythagoriciens $(X, Y, Z)$ d'entiers strictement positifs premiers entre eux, avec $Y$ pair, s'écrivent $X = u^2 - v^2$, $Y = 2uv$ et $Z = u^2 + v^2$, avec $u > v > 0$ premiers entre eux et de parités différentes.

1. Montrer que $x$ et $y$ sont premiers entre eux. On suppose désormais $y$ pair.
2. Montrer qu'il existe $u > v > 0$ premiers entre eux tels que $x^2 + v^2 = u^2$ et $y^2 = 2uv$, puis que $v$ est pair.
3. En appliquant de nouveau le résultat rappelé, montrer qu'il existe $r > s > 0$ premiers entre eux tels que $\left(\dfrac{y}{2}\right)^2 = r s (r^2 + s^2)$.
4. En déduire une nouvelle solution $(a, b, c)$ avec $c < z$, et conclure.
5. Que peut-on dire de l'équation $x^4 + y^4 = z^4$ ?
""",
        "hints": [
            r"Pour 1, si un nombre premier $p$ divise $x$ et $y$, alors $p^4$ divise $z^2$.",
            r"Pour 2, $(x^2, y^2, z)$ est un triplet pythagoricien. Pour la parité de $v$, raisonner modulo $4$.",
            r"Pour 4, les trois entiers $r$, $s$ et $r^2 + s^2$ sont premiers entre eux deux à deux.",
        ],
        "difficulty": 5,
        "primary_level": "MP",
        "levels": ["MP", "MPI", "L3"],
        "topics": ["divisibilite-pgcd"],
    },
    {
        "title": "La série des inverses des nombres premiers diverge",
        "statement": r"""
On note $p_1 < p_2 < p_3 < \dots$ la suite des nombres premiers. On suppose par l'absurde que la série $\displaystyle\sum \frac{1}{p_k}$ converge.

1. Justifier qu'il existe un entier $K$ tel que $\displaystyle\sum_{k > K} \frac{1}{p_k} < \frac{1}{2}$.

Soit $N \geq 1$. On note $N_1$ le nombre d'entiers de $\{1, \dots, N\}$ divisibles par au moins un $p_k$ avec $k > K$, et $N_2$ le nombre des autres.

2. Montrer que $N_1 < \dfrac{N}{2}$.
3. Montrer que tout entier $n \geq 1$ s'écrit $n = a b^2$, où $a$ n'est divisible par le carré d'aucun nombre premier. En déduire que $N_2 \leq 2^K \sqrt{N}$.
4. Conclure en choisissant $N$.
""",
        "hints": [
            r"Pour 2, il y a au plus $\dfrac{N}{p}$ multiples de $p$ dans $\{1, \dots, N\}$.",
            r"Pour 3, si $n$ est compté dans $N_2$, alors $a$ est un produit de nombres premiers distincts choisis parmi $p_1, \dots, p_K$.",
            r"Pour 4, essayer $N = 4^{K+1}$.",
        ],
        "difficulty": 4,
        "primary_level": "MP",
        "levels": ["MP", "MPI", "MPSI", "MP2I", "L2", "L3"],
        "topics": ["divisibilite-pgcd", "series-numeriques"],
    },
    # ------------------------------------------------------------------ difficiles
    {
        "title": "Un théorème taubérien : réciproque partielle du théorème d'Abel",
        "statement": r"""
Soit $(a_n)_{n \in \N}$ une suite de nombres complexes telle que $n a_n \to 0$. On pose $f(x) = \displaystyle\sum_{n=0}^{+\infty} a_n x^n$.

1. Montrer que $f$ est définie sur $]-1, 1[$.
2. On note $S_N = \displaystyle\sum_{n=0}^{N} a_n$ et $x_N = 1 - \dfrac{1}{N}$ pour $N \geq 1$. Montrer que

$$|S_N - f(x_N)| \leq \frac{1}{N} \sum_{n=1}^{N} n |a_n| + \sum_{n = N+1}^{+\infty} |a_n| x_N^n.$$

3. Montrer que les deux termes du membre de droite tendent vers $0$.
4. On suppose que $f(x)$ tend vers un nombre complexe $S$ quand $x \to 1^-$. Montrer que la série $\sum a_n$ converge et a pour somme $S$.
5. Montrer par un exemple que l'hypothèse $n a_n \to 0$ ne peut pas être supprimée.
""",
        "hints": [
            r"Pour $x \in [0, 1]$, $1 - x^n = (1 - x)(1 + x + \dots + x^{n-1}) \leq n(1 - x)$.",
            r"Le premier terme est une moyenne de Cesàro. Pour le second, poser $\varepsilon_N = \displaystyle\sup_{n > N} n|a_n|$.",
            r"Pour 5, penser à une série géométrique.",
        ],
        "difficulty": 5,
        "primary_level": "MP",
        "levels": ["MP", "MPI", "L3"],
        "topics": ["series-entieres", "series-numeriques"],
    },
    {
        "title": "Le problème du scrutin et le principe de réflexion",
        "statement": r"""
Dans une élection, le candidat $A$ obtient $a$ voix et le candidat $B$ obtient $b$ voix, avec $a > b \geq 1$. On dépouille les bulletins un par un, dans un ordre tiré au hasard uniformément. On cherche la probabilité que $A$ soit strictement en tête pendant tout le dépouillement.

On note $n = a + b$, et on représente un dépouillement par un chemin qui part de $(0, 0)$, monte de $1$ à chaque bulletin pour $A$ et descend de $1$ à chaque bulletin pour $B$. Il arrive en $(n, a - b)$.

1. Combien y a-t-il de chemins ? Combien commencent par une montée ?
2. Montrer que les chemins qui vont de $(1, 1)$ à $(n, a - b)$ en touchant l'axe des abscisses sont aussi nombreux que tous les chemins qui vont de $(1, -1)$ à $(n, a - b)$.
3. En déduire que la probabilité cherchée est $\dfrac{a - b}{a + b}$.
4. Calculer cette probabilité pour $a = 6$ et $b = 4$.
""",
        "hints": [
            r"Un chemin est déterminé par la position de ses montées.",
            r"Pour 2, prendre le symétrique par rapport à l'axe de la partie du chemin située avant le premier passage en $0$.",
            r"$\displaystyle\binom{n-1}{a-1} = \frac{a}{n} \binom{n}{a}$ et $\displaystyle\binom{n-1}{a} = \frac{b}{n} \binom{n}{a}$.",
        ],
        "final_answer": "1/5",
        "difficulty": 4,
        "primary_level": "MPSI",
        "levels": ["MPSI", "MP2I", "MP", "MPI", "L2", "L3"],
        "topics": ["denombrement", "marches-aleatoires"],
    },
    {
        "title": "Inégalité de Hardy pour les séries",
        "statement": r"""
Soit $(a_n)_{n \geq 1}$ une suite de réels positifs telle que la série $\sum a_n^2$ converge. On pose, pour $n \geq 1$,

$$b_n = \frac{a_1 + a_2 + \dots + a_n}{n}, \qquad \text{et } b_0 = 0.$$

On veut montrer que la série $\sum b_n^2$ converge et que $\displaystyle\sum_{n=1}^{+\infty} b_n^2 \leq 4 \sum_{n=1}^{+\infty} a_n^2$.

1. Exprimer $a_n$ en fonction de $b_n$ et $b_{n-1}$, pour $n \geq 1$.
2. Montrer que, pour tout $n \geq 1$, $b_n^2 - 2 a_n b_n \leq (n - 1) b_{n-1}^2 - n b_n^2$.
3. En déduire que, pour tout $N \geq 1$, $\displaystyle\sum_{n=1}^{N} b_n^2 \leq 2 \sum_{n=1}^{N} a_n b_n$.
4. Conclure.
""",
        "hints": [
            r"$n b_n - (n-1) b_{n-1} = a_n$.",
            r"Pour 2, utiliser $2 b_n b_{n-1} \leq b_n^2 + b_{n-1}^2$.",
            r"Pour 4, appliquer l'inégalité de Cauchy-Schwarz.",
        ],
        "difficulty": 5,
        "primary_level": "MP",
        "levels": ["MP", "MPI", "L3"],
        "topics": ["series-numeriques"],
    },
    {
        "title": r"Tout sous-groupe fini du groupe multiplicatif d'un corps est cyclique",
        "statement": r"""
Soit $\K$ un corps commutatif et $G$ un sous-groupe fini de $(\K^*, \times)$, d'ordre $n$. Pour un diviseur $d$ de $n$, on note $\psi(d)$ le nombre d'éléments de $G$ d'ordre $d$. On rappelle que $\displaystyle\sum_{d \mid n} \varphi(d) = n$, où $\varphi$ est l'indicatrice d'Euler.

1. Montrer que $\displaystyle\sum_{d \mid n} \psi(d) = n$.
2. On suppose que $G$ contient un élément $x$ d'ordre $d$. Montrer que les racines de $X^d - 1$ dans $\K$ sont exactement les éléments du sous-groupe engendré par $x$. En déduire que $\psi(d) = \varphi(d)$.
3. Montrer que $\psi(d) = \varphi(d)$ pour tout diviseur $d$ de $n$, et conclure.
4. Application. Pour un nombre premier $p$, que peut-on dire du groupe $(\Z/p\Z)^*$ ?
""",
        "hints": [
            r"L'ordre d'un élément de $G$ divise $n$.",
            r"Un polynôme de degré $d$ a au plus $d$ racines dans un corps commutatif.",
            r"Pour 3, comparer les deux sommes : $\psi(d)$ vaut $0$ ou $\varphi(d)$.",
        ],
        "difficulty": 4,
        "primary_level": "L3",
        "levels": ["L3", "MP", "MPI", "M1"],
        "topics": ["groupes-anneaux", "polynomes"],
    },
    {
        "title": r"Matrices de trace nulle : diagonale nulle et commutateurs",
        "statement": r"""
Soit $\K = \R$ ou $\C$, et $A \in \mathcal{M}_n(\K)$ une matrice de trace nulle.

1. Soit $u$ un endomorphisme d'un espace vectoriel $E$ de dimension finie tel que, pour tout $x \in E$, la famille $(x, u(x))$ soit liée. Montrer que $u$ est une homothétie.
2. Montrer que $A$ est semblable à une matrice dont tous les coefficients diagonaux sont nuls.
3. Soit $D$ la matrice diagonale de coefficients $1, 2, \dots, n$. Montrer que l'application $N \mapsto DN - ND$ est une bijection de l'ensemble des matrices de diagonale nulle dans lui-même.
4. En déduire que les matrices de trace nulle sont exactement les matrices de la forme $MN - NM$, avec $M, N \in \mathcal{M}_n(\K)$.
""",
        "hints": [
            r"Pour 1, comparer les scalaires associés à deux vecteurs non colinéaires $x$ et $y$ en étudiant $x + y$.",
            r"Pour 2, raisonner par récurrence sur $n$. Si $A$ n'est pas scalaire, choisir une base qui commence par $(x, Ax)$.",
            r"Le coefficient $(i, j)$ de $DN - ND$ est $(i - j) n_{i,j}$.",
        ],
        "difficulty": 5,
        "primary_level": "MP",
        "levels": ["MP", "MPI", "PSI", "L3"],
        "topics": ["calcul-matriciel", "reduction"],
    },
    {
        "title": "Fonction de Takagi : continue partout, dérivable nulle part",
        "statement": r"""
Pour $x \in \R$, on note $d(x)$ la distance de $x$ à l'entier le plus proche, et

$$T(x) = \sum_{n=0}^{+\infty} \frac{d(2^n x)}{2^n}.$$

1. Montrer que $T$ est définie et continue sur $\R$.
2. Soit $f : \R \to \R$ une fonction dérivable en $x$. On considère deux suites $(u_k)$ et $(v_k)$ de limite $x$ telles que $u_k \leq x \leq v_k$ et $u_k < v_k$ pour tout $k$. Montrer que $\dfrac{f(v_k) - f(u_k)}{v_k - u_k} \to f'(x)$.
3. Soit $x \in \R$. On pose $u_k = \dfrac{\lfloor 2^k x \rfloor}{2^k}$ et $v_k = u_k + \dfrac{1}{2^k}$. Montrer que

$$\frac{T(v_k) - T(u_k)}{v_k - u_k} = \sum_{n=0}^{k-1} \varepsilon_n, \qquad \text{où } \varepsilon_n \in \{-1, 1\} \text{ ne dépend pas de } k.$$

4. En déduire que $T$ n'est dérivable en aucun point.
""",
        "hints": [
            r"Pour 1, $0 \leq d(x) \leq \frac{1}{2}$ : la série converge normalement.",
            r"Pour 2, écrire le quotient comme une moyenne pondérée des taux d'accroissement entre $u_k$ et $x$ et entre $x$ et $v_k$.",
            r"Pour 3, si $n \geq k$, alors $2^n u_k$ et $2^n v_k$ sont entiers. Si $n < k$, la fonction $y \mapsto d(2^n y)$ est affine sur $[u_k, v_k]$, de pente $\pm 2^n$.",
        ],
        "difficulty": 5,
        "primary_level": "L3",
        "levels": ["L3", "MP", "MPI"],
        "topics": ["suites-series-fonctions", "derivation"],
    },
    # ------------------------------------------------------------------ master
    {
        "title": r"Degré et groupe de Galois de $\Q(\sqrt{2}, \sqrt{3})$",
        "statement": r"""
On pose $L = \Q(\sqrt{2}, \sqrt{3})$.

1. Montrer que $\sqrt{3} \notin \Q(\sqrt{2})$. En déduire le degré $[L : \Q]$.
2. Justifier que l'extension $L / \Q$ est galoisienne.
3. Décrire les éléments de $\operatorname{Gal}(L / \Q)$ par leur action sur $\sqrt{2}$ et $\sqrt{3}$. À quel groupe usuel est-il isomorphe ?
4. Donner la liste des corps intermédiaires entre $\Q$ et $L$.
5. Montrer que $L = \Q(\sqrt{2} + \sqrt{3})$.
""",
        "hints": [
            r"Si $\sqrt{3} = a + b\sqrt{2}$ avec $a, b \in \Q$, élever au carré.",
            r"$L$ est le corps de décomposition de $(X^2 - 2)(X^2 - 3)$.",
            r"Pour 5, quels automorphismes fixent $\sqrt{2} + \sqrt{3}$ ?",
        ],
        "final_answer": "4",
        "difficulty": 3,
        "primary_level": "M1",
        "levels": ["M1", "L3"],
        "topics": ["groupes-anneaux", "polynomes"],
    },
    {
        "title": "Tout groupe d'ordre 15 est cyclique, par les théorèmes de Sylow",
        "statement": r"""
Soit $G$ un groupe d'ordre $15$.

1. Montrer que $G$ possède un unique sous-groupe $H$ d'ordre $3$ et un unique sous-groupe $K$ d'ordre $5$, et qu'ils sont distingués.
2. Montrer que $H \cap K = \{e\}$, puis que tout élément de $H$ commute avec tout élément de $K$.
3. En déduire que $G$ est isomorphe à $\Z/15\Z$.
4. Le même raisonnement fonctionne-t-il pour un groupe d'ordre $21$ ?
""",
        "hints": [
            r"Le nombre $n_p$ de $p$-sous-groupes de Sylow divise $|G|$ et vérifie $n_p \equiv 1 \pmod p$.",
            r"Pour 2, étudier le commutateur $hkh^{-1}k^{-1}$ avec $h \in H$ et $k \in K$.",
            r"Pour 3, quel est l'ordre du produit d'un élément d'ordre $3$ et d'un élément d'ordre $5$ qui commutent ?",
        ],
        "difficulty": 3,
        "primary_level": "M1",
        "levels": ["M1", "L3"],
        "topics": ["groupes-anneaux"],
    },
    {
        "title": r"Opérateur diagonal sur $\ell^2$ : norme et compacité",
        "statement": r"""
Soit $(\lambda_n)_{n \in \N}$ une suite bornée de nombres complexes. On définit $T : \ell^2(\N) \to \ell^2(\N)$ par $T\big((x_n)\big) = (\lambda_n x_n)$. On note $(e_n)$ la base hilbertienne canonique de $\ell^2(\N)$.

1. Montrer que $T$ est bien défini, linéaire et continu, et que $\|T\| = \displaystyle\sup_{n \in \N} |\lambda_n|$.
2. On suppose que $\lambda_n \to 0$. Montrer que $T$ est limite, en norme d'opérateur, d'opérateurs de rang fini. En déduire que $T$ est compact.
3. On suppose que $(\lambda_n)$ ne tend pas vers $0$. Montrer que $T$ n'est pas compact.
4. À quelle condition l'opérateur identité de $\ell^2(\N)$ est-il compact ? Relier ce résultat au théorème de Riesz.
""",
        "hints": [
            r"Pour 2, tronquer : garder les $N$ premiers coefficients.",
            r"Pour 3, extraire une sous-suite telle que $|\lambda_{n_k}| \geq \varepsilon$ et calculer $\|T e_{n_k} - T e_{n_l}\|$.",
        ],
        "difficulty": 3,
        "primary_level": "M1",
        "levels": ["M1", "M2"],
        "topics": ["analyse-fonctionnelle"],
    },
    {
        "title": r"Résoudre $xT = 0$ au sens des distributions",
        "statement": r"""
On note $\mathcal{D}(\R)$ l'espace des fonctions de classe $\mathcal{C}^\infty$ à support compact sur $\R$, et $\mathcal{D}'(\R)$ l'espace des distributions. On cherche les distributions $T \in \mathcal{D}'(\R)$ telles que $xT = 0$.

1. Vérifier que $x\delta_0 = 0$, où $\delta_0$ est la masse de Dirac en $0$.
2. Soit $\varphi \in \mathcal{D}(\R)$ telle que $\varphi(0) = 0$. Montrer qu'il existe $\psi \in \mathcal{D}(\R)$ telle que $\varphi(x) = x\psi(x)$ pour tout $x \in \R$.
3. Soit $T$ une distribution telle que $xT = 0$. Montrer que $T$ s'annule sur toutes les fonctions $\varphi \in \mathcal{D}(\R)$ telles que $\varphi(0) = 0$.
4. En déduire que les solutions sont les distributions $c\,\delta_0$, avec $c \in \C$.
5. Résoudre l'équation $xT = 1$, en admettant que $x \cdot \operatorname{vp}\left(\dfrac{1}{x}\right) = 1$.
""",
        "hints": [
            r"$\langle xT, \varphi \rangle = \langle T, x\varphi \rangle$.",
            r"Pour 2, poser $\psi(x) = \displaystyle\int_0^1 \varphi'(tx)\, \mathrm{d}t$.",
            r"Pour 4, fixer $\chi \in \mathcal{D}(\R)$ telle que $\chi(0) = 1$ et considérer $\varphi - \varphi(0)\chi$.",
        ],
        "difficulty": 3,
        "primary_level": "M2",
        "levels": ["M2", "M1"],
        "topics": ["analyse-fonctionnelle"],
    },
    {
        "title": r"Dérivée de $\ln|x|$ au sens des distributions : la valeur principale de $1/x$",
        "statement": r"""
1. Montrer que la fonction $x \mapsto \ln|x|$ définit une distribution sur $\R$.
2. Soit $\varphi \in \mathcal{D}(\R)$. Montrer que, pour tout $\varepsilon > 0$,

$$-\int_{|x| > \varepsilon} \ln|x|\, \varphi'(x)\, \mathrm{d}x = \ln(\varepsilon) \big(\varphi(\varepsilon) - \varphi(-\varepsilon)\big) + \int_{|x| > \varepsilon} \frac{\varphi(x)}{x}\, \mathrm{d}x.$$

3. En déduire que la limite

$$\left\langle \operatorname{vp}\left(\frac{1}{x}\right), \varphi \right\rangle = \lim_{\varepsilon \to 0^+} \int_{|x| > \varepsilon} \frac{\varphi(x)}{x}\, \mathrm{d}x$$

existe, et que la dérivée de $\ln|x|$ au sens des distributions est $\operatorname{vp}\left(\dfrac{1}{x}\right)$.
4. Montrer que $x \cdot \operatorname{vp}\left(\dfrac{1}{x}\right) = 1$.
5. Pourquoi la fonction $x \mapsto \dfrac{1}{x}$ ne définit-elle pas directement une distribution ?
""",
        "hints": [
            r"Une fonction localement intégrable définit une distribution.",
            r"Pour 2, intégrer par parties séparément sur $]-\infty, -\varepsilon]$ et sur $[\varepsilon, +\infty[$.",
            r"$\varphi(\varepsilon) - \varphi(-\varepsilon) = O(\varepsilon)$.",
        ],
        "difficulty": 3,
        "primary_level": "M2",
        "levels": ["M2", "M1"],
        "topics": ["analyse-fonctionnelle"],
    },
    {
        "title": "Variation quadratique du mouvement brownien",
        "statement": r"""
Soit $(B_s)_{s \geq 0}$ un mouvement brownien réel issu de $0$, et $t > 0$. Pour $n \geq 1$, on pose

$$Q_n = \sum_{k=1}^{n} \left(B_{kt/n} - B_{(k-1)t/n}\right)^2.$$

1. Calculer $E(Q_n)$.
2. Calculer $\operatorname{Var}(Q_n)$ en fonction de $t$ et $n$. On rappelle que si $X$ suit la loi $\mathcal{N}(0, \sigma^2)$, alors $E(X^4) = 3\sigma^4$.
3. En déduire que $Q_n \to t$ dans $L^2$.
4. Montrer que, presque sûrement, la trajectoire $s \mapsto B_s$ n'est pas à variation bornée sur $[0, t]$.
""",
        "hints": [
            r"Les accroissements sont indépendants, de loi $\mathcal{N}\left(0, \frac{t}{n}\right)$.",
            r"Pour 4, majorer $Q_n$ par le produit du plus grand accroissement et de la variation totale.",
            r"De la convergence $L^2$, on extrait une sous-suite qui converge presque sûrement.",
        ],
        "final_answer": "2*t^2/n",
        "difficulty": 4,
        "primary_level": "M2",
        "levels": ["M2", "M1"],
        "topics": ["probabilites", "theoremes-limites"],
    },
    {
        "title": "Ruine du joueur dans le cas biaisé, par une martingale",
        "statement": r"""
Soit $(X_i)_{i \geq 1}$ une suite de variables indépendantes telles que $P(X_i = 1) = \dfrac{2}{3}$ et $P(X_i = -1) = \dfrac{1}{3}$. On pose $S_0 = 0$ et $S_n = X_1 + \dots + X_n$. On note $T$ le premier instant où $S_n$ atteint $-1$ ou $2$.

1. Montrer que $M_n = 2^{-S_n}$ est une martingale pour la filtration naturelle.
2. Montrer que $T$ est fini presque sûrement.
3. Montrer que $E(M_T) = 1$.
4. En déduire la probabilité que la marche atteigne $2$ avant $-1$.
""",
        "hints": [
            r"Pour 1, calculer $E\left(2^{-X_1}\right)$.",
            r"Pour 2, tant que la marche n'est pas sortie, elle a une probabilité au moins égale à $\frac{4}{9}$ de sortir dans les deux pas suivants.",
            r"Pour 3, la martingale arrêtée $M_{n \wedge T}$ est bornée.",
        ],
        "final_answer": "4/7",
        "difficulty": 3,
        "primary_level": "M2",
        "levels": ["M2", "M1"],
        "topics": ["marches-aleatoires"],
    },
    {
        "title": "Équation de la chaleur : unicité et décroissance par l'énergie",
        "statement": r"""
Soit $u : [0, +\infty[ \, \times [0, 1] \to \R$ une fonction de classe $\mathcal{C}^2$ telle que

$$\frac{\partial u}{\partial t} = \frac{\partial^2 u}{\partial x^2}, \qquad u(t, 0) = u(t, 1) = 0 \text{ pour tout } t \geq 0.$$

On pose $\displaystyle E(t) = \frac{1}{2} \int_0^1 u(t, x)^2\, \mathrm{d}x$.

1. Montrer que $E$ est dérivable et que $\displaystyle E'(t) = -\int_0^1 \left(\frac{\partial u}{\partial x}(t, x)\right)^2 \mathrm{d}x$.
2. En déduire que, pour une donnée initiale fixée, le problème a au plus une solution de classe $\mathcal{C}^2$.
3. On admet l'inégalité de Poincaré : si $v \in \mathcal{C}^1([0, 1])$ vérifie $v(0) = v(1) = 0$, alors $\displaystyle\int_0^1 v'^2 \geq \pi^2 \int_0^1 v^2$. Montrer que $E(t) \leq E(0) e^{-2\pi^2 t}$ pour tout $t \geq 0$.
4. Trouver une solution non nulle pour laquelle cette inégalité est une égalité.
""",
        "hints": [
            r"Pour 1, dériver sous le signe intégral, remplacer $\frac{\partial u}{\partial t}$, puis intégrer par parties en $x$.",
            r"Pour 2, appliquer 1 à la différence de deux solutions.",
            r"Pour 4, chercher $u(t, x) = f(t) \sin(\pi x)$.",
        ],
        "difficulty": 3,
        "primary_level": "M2",
        "levels": ["M2", "M1"],
        "topics": ["analyse-fonctionnelle", "fonctions-plusieurs-variables"],
    },
]
