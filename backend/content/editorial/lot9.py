"""Neuvième lot : géométrie, arithmétique, exercices difficiles et master, avec leurs corrigés.

Chaque réponse finale et chaque valeur numérique des corrigés a été recalculée indépendamment
(SymPy).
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
        "correction": r"""
**1.** Le milieu de $[AB]$ est $(2, 0)$ et $\overrightarrow{AB} = (4, 0)$ est normal à la médiatrice, qui a donc pour équation

$$x = 2.$$

Le milieu de $[AC]$ est $\left(\frac{1}{2}, \frac{3}{2}\right)$ et $\overrightarrow{AC} = (1, 3)$ est normal à la médiatrice. Son équation est $\left(x - \frac{1}{2}\right) + 3\left(y - \frac{3}{2}\right) = 0$, soit

$$x + 3y = 5.$$

**2.** Le centre $\Omega$ est le point commun aux deux médiatrices : $x = 2$ et $3y = 3$, donc $\Omega(2, 1)$.

**3.** Le rayon est $\Omega A = \sqrt{2^2 + 1^2} = \sqrt{5}$.

**Vérification.** $\Omega B^2 = 2^2 + 1^2 = 5$ et $\Omega C^2 = 1^2 + 2^2 = 5$.
""",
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
        "correction": r"""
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
        "correction": r"""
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
        "correction": r"""
On note $R$ le rayon du cercle circonscrit : $OA = OB = OC = R$.

**1.** On a $\overrightarrow{AH} = \overrightarrow{OH} - \overrightarrow{OA} = \overrightarrow{OB} + \overrightarrow{OC}$, donc

$$\overrightarrow{AH} \cdot \overrightarrow{BC} = \left(\overrightarrow{OC} + \overrightarrow{OB}\right) \cdot \left(\overrightarrow{OC} - \overrightarrow{OB}\right) = OC^2 - OB^2 = 0.$$

Le point $H$ est donc sur la hauteur issue de $A$. Les trois sommets jouent le même rôle dans la définition de $H$ : il est aussi sur les hauteurs issues de $B$ et de $C$. Comme le triangle n'est pas aplati, ces hauteurs se coupent en un seul point, l'orthocentre, et c'est $H$.

**2.** Le centre de gravité vérifie $\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = 3\, \overrightarrow{OG}$. Donc $\overrightarrow{OH} = 3\, \overrightarrow{OG}$, et les points $O$, $G$ et $H$ sont alignés.

**3.** Si $O = G$, alors $\overrightarrow{OB} + \overrightarrow{OC} = -\overrightarrow{OA}$. En élevant au carré,

$$2R^2 + 2\, \overrightarrow{OB} \cdot \overrightarrow{OC} = R^2, \qquad \text{donc} \qquad \overrightarrow{OB} \cdot \overrightarrow{OC} = -\frac{R^2}{2}.$$

Alors $BC^2 = \left\|\overrightarrow{OC} - \overrightarrow{OB}\right\|^2 = 2R^2 - 2\, \overrightarrow{OB} \cdot \overrightarrow{OC} = 3R^2$. Le même calcul donne $CA^2 = AB^2 = 3R^2$ : le triangle est équilatéral.
""",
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
        "correction": r"""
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
        "correction": r"""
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
        "correction": r"""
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
        "correction": r"""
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
        "correction": r"""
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
        "correction": r"""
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
        "correction": r"""
**1.** Comme $z$ est de classe $\mathcal{C}^1$ et $2\pi$-périodique, une intégration par parties donne $c_n(z') = i n c_n$. La formule de Parseval pour la fonction continue $z'$ s'écrit

$$\sum_{n \in \Z} n^2 |c_n|^2 = \frac{1}{2\pi} \int_0^{2\pi} |z'(t)|^2\, \mathrm{d}t = 1.$$

**2.** La formule de Parseval, appliquée au produit scalaire de $z$ et $z'$, donne

$$\int_0^{2\pi} \overline{z(t)}\, z'(t)\, \mathrm{d}t = 2\pi \sum_{n \in \Z} \overline{c_n} \cdot i n c_n = 2 i \pi \sum_{n \in \Z} n |c_n|^2.$$

En prenant la moitié de la partie imaginaire, $A = \pi \displaystyle\sum_{n \in \Z} n |c_n|^2$.

**3.** Pour tout $n \in \Z$, $n \leq n^2$. Donc

$$A = \pi \sum_{n \in \Z} n |c_n|^2 \leq \pi \sum_{n \in \Z} n^2 |c_n|^2 = \pi.$$

L'égalité a lieu si et seulement si $(n^2 - n)|c_n|^2 = 0$ pour tout $n$, c'est-à-dire $c_n = 0$ dès que $n \notin \{0, 1\}$. Alors, comme $z$ est continue et de classe $\mathcal{C}^1$, elle est la somme de sa série de Fourier :

$$z(t) = c_0 + c_1 e^{it}, \qquad \text{avec } |c_1| = 1 \text{ d'après la question 1.}$$

C'est le cercle de centre $c_0$ et de rayon $1$. Réciproquement, ce cercle a une aire égale à $\pi$.

**4.** Une homothétie de rapport $\dfrac{2\pi}{L}$ ramène à la longueur $2\pi$, et multiplie l'aire par $\dfrac{4\pi^2}{L^2}$. Pour une courbe de longueur $L$ qui entoure l'aire $A$,

$$4\pi A \leq L^2,$$

avec égalité seulement pour les cercles. À longueur donnée, le cercle entoure la plus grande aire.
""",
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
        "correction": r"""
**1.** On écrit $\sqrt{n} = \dfrac{a}{b}$, avec $a, b \in \N^*$ premiers entre eux. Alors $a^2 = n b^2$, donc $b$ divise $a^2$. Comme $b$ est premier avec $a$, il est premier avec $a^2$. Un entier qui divise $a^2$ et qui est premier avec lui vaut $1$ : donc $b = 1$ et $n = a^2$.

**2.** Pour $n \geq 1$,

$$n^2 < n(n+1) < (n+1)^2.$$

L'entier $n(n+1)$ est strictement compris entre deux carrés consécutifs : ce n'est pas un carré parfait. D'après 1, $\sqrt{n(n+1)}$ est irrationnel.

**3.** On pose $x = \sqrt{n} + \sqrt{n+1}$. Alors

$$x^2 = 2n + 1 + 2\sqrt{n(n+1)}, \qquad \text{donc} \qquad \sqrt{n(n+1)} = \frac{x^2 - 2n - 1}{2}.$$

Si $x$ était rationnel, $\sqrt{n(n+1)}$ le serait aussi, ce qui contredit la question 2. Donc $x$ est irrationnel.
""",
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
        "correction": r"""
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
        "correction": r"""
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
        "correction": r"""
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
        "correction": r"""
**1.** $561 = 3 \times 11 \times 17$.

**2.** Soit $a$ premier avec $561$. Il n'est divisible ni par $3$, ni par $11$, ni par $17$. Le petit théorème de Fermat s'applique à chacun de ces nombres premiers :

- $a^2 \equiv 1 \pmod 3$ et $560 = 2 \times 280$, donc $a^{560} \equiv 1 \pmod 3$ ;
- $a^{10} \equiv 1 \pmod{11}$ et $560 = 10 \times 56$, donc $a^{560} \equiv 1 \pmod{11}$ ;
- $a^{16} \equiv 1 \pmod{17}$ et $560 = 16 \times 35$, donc $a^{560} \equiv 1 \pmod{17}$.

**3.** Les nombres $3$, $11$ et $17$ divisent $a^{560} - 1$ et sont premiers entre eux deux à deux. Leur produit $561$ le divise donc aussi : $a^{560} \equiv 1 \pmod{561}$.

Pourtant $561$ n'est pas premier. La réciproque du petit théorème de Fermat est fausse, même si l'on demande la congruence pour **tous** les entiers $a$ premiers avec $n$.

**4.** Soit $a$ premier avec $n$, et $i \in \{1, \dots, r\}$. Alors $p_i$ ne divise pas $a$, donc $a^{p_i - 1} \equiv 1 \pmod{p_i}$. Comme $n - 1$ est un multiple de $p_i - 1$, on obtient $a^{n-1} \equiv 1 \pmod{p_i}$. Les $p_i$ sont des nombres premiers distincts : leur produit $n$ divise $a^{n-1} - 1$.
""",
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
        "correction": r"""
**1.** Comme $a^2 \equiv -1 \pmod p$, l'entier $p$ ne divise pas $a$. Le petit théorème de Fermat donne $a^{p-1} \equiv 1 \pmod p$. Mais aussi

$$a^{p-1} = (a^2)^{(p-1)/2} \equiv (-1)^{(p-1)/2} \pmod p.$$

Donc $(-1)^{(p-1)/2} \equiv 1 \pmod p$. Comme $p > 2$, on a $-1 \not\equiv 1 \pmod p$ : l'exposant $\dfrac{p-1}{2}$ est donc pair, et $p \equiv 1 \pmod 4$.

**2.** Si $p \leq n$, alors $p$ divise $n!$, donc $p$ divise $(n!)^2 + 1 - (n!)^2 = 1$, ce qui est impossible. Donc $p > n \geq 2$, et $p$ est impair.

L'entier $a = n!$ vérifie $a^2 \equiv -1 \pmod p$. D'après 1, $p \equiv 1 \pmod 4$.

**3.** Pour tout $n \geq 2$, l'entier $(n!)^2 + 1 \geq 2$ admet un diviseur premier. D'après 2, il existe donc un nombre premier congru à $1$ modulo $4$ et strictement plus grand que $n$. L'ensemble de ces nombres premiers n'est pas majoré : il est infini.
""",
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
        "correction": r"""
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
        "correction": r"""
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
        "correction": r"""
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
        "correction": r"""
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
        "correction": r"""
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
        "correction": r"""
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
        "correction": r"""
**1.** D'après le théorème de Lagrange, l'ordre de chaque élément de $G$ divise $n$. On range les $n$ éléments de $G$ selon leur ordre : $\displaystyle\sum_{d \mid n} \psi(d) = n$.

**2.** On note $\langle x \rangle$ le sous-groupe engendré par $x$. Il a $d$ éléments, et chacun vérifie $y^d = 1$ : ce sont $d$ racines distinctes de $X^d - 1$ dans $\K$. Comme $\K$ est un corps commutatif, ce polynôme de degré $d$ a au plus $d$ racines. Les racines sont donc exactement les éléments de $\langle x \rangle$.

Un élément de $G$ d'ordre $d$ est une racine de $X^d - 1$, donc il est dans $\langle x \rangle$. Or $\langle x \rangle$ est cyclique d'ordre $d$ : il contient exactement $\varphi(d)$ éléments d'ordre $d$. Donc $\psi(d) = \varphi(d)$.

**3.** D'après 2, pour chaque diviseur $d$ de $n$, $\psi(d)$ vaut $0$ ou $\varphi(d)$. Dans tous les cas, $\psi(d) \leq \varphi(d)$. Or

$$\sum_{d \mid n} \psi(d) = n = \sum_{d \mid n} \varphi(d).$$

Toutes les inégalités sont donc des égalités. En particulier $\psi(n) = \varphi(n) \geq 1$ : le groupe $G$ contient un élément d'ordre $n$, donc il est cyclique.

**4.** $\Z/p\Z$ est un corps commutatif fini : le groupe $(\Z/p\Z)^*$ est cyclique, d'ordre $p - 1$. Il existe donc un entier $g$ dont les puissances donnent toutes les classes non nulles modulo $p$.
""",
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
        "correction": r"""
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
        "correction": r"""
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
        "correction": r"""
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
        "correction": r"""
**1.** On note $n_p$ le nombre de $p$-sous-groupes de Sylow de $G$.

- $n_3$ divise $5$ et $n_3 \equiv 1 \pmod 3$ : parmi $1$ et $5$, seul $1$ convient.
- $n_5$ divise $3$ et $n_5 \equiv 1 \pmod 5$ : parmi $1$ et $3$, seul $1$ convient.

Il y a donc un unique sous-groupe $H$ d'ordre $3$ et un unique sous-groupe $K$ d'ordre $5$. Pour $g \in G$, $gHg^{-1}$ est un sous-groupe d'ordre $3$, donc il est égal à $H$ : $H$ est distingué. De même pour $K$.

**2.** L'ordre de $H \cap K$ divise $3$ et $5$ : il vaut $1$, et $H \cap K = \{e\}$.

Soient $h \in H$ et $k \in K$. Comme $K$ est distingué, $hkh^{-1} \in K$, donc $hkh^{-1}k^{-1} \in K$. Comme $H$ est distingué, $kh^{-1}k^{-1} \in H$, donc $hkh^{-1}k^{-1} \in H$. Ce commutateur est dans $H \cap K = \{e\}$, donc $hk = kh$.

**3.** Les groupes $H$ et $K$ sont d'ordre premier, donc cycliques. Soient $h$ un générateur de $H$, d'ordre $3$, et $k$ un générateur de $K$, d'ordre $5$. Ils commutent et leurs ordres sont premiers entre eux : l'ordre de $hk$ est $3 \times 5 = 15$. Donc $G$ est cyclique, engendré par $hk$, et isomorphe à $\Z/15\Z$.

**4.** Non. Pour $|G| = 21 = 3 \times 7$, on a bien $n_7 = 1$, mais $n_3$ divise $7$ et $7 \equiv 1 \pmod 3$ : $n_3$ peut valoir $1$ ou $7$. Il existe d'ailleurs un groupe non abélien d'ordre $21$, formé des applications $x \mapsto ax + b$ de $\Z/7\Z$ dans lui-même avec $a \in \{1, 2, 4\}$ et $b \in \Z/7\Z$.
""",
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
        "correction": r"""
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
        "correction": r"""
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
        "correction": r"""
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
        "correction": r"""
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
        "correction": r"""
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
        "correction": r"""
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
        "difficulty": 3,
        "primary_level": "M2",
        "levels": ["M2", "M1"],
        "topics": ["analyse-fonctionnelle", "fonctions-plusieurs-variables"],
    },
]
