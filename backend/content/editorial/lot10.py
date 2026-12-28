"""Dixième lot : les points du programme de première année que rien ne couvrait encore, et la
statistique descriptive des BCPST et des ECG.

Pas de corrigé : les solutions viennent des membres. Chaque réponse finale a été recalculée
indépendamment (SymPy), et chaque affirmation à démontrer vérifiée sur des exemples.
"""

PREPA_1 = ["MPSI", "MP2I", "PCSI", "PTSI"]

EXERCISES = [
    # ------------------------------------------------------------------ logique
    {
        "title": "Nier une phrase écrite avec des quantificateurs",
        "statement": r"""
Soit $f : \R \to \R$ une fonction. On considère les trois phrases suivantes.

- $(a)$ : $\exists\, M \in \R, \ \forall x \in \R, \ f(x) \leqslant M$.
- $(b)$ : $\forall x \in \R, \ \exists\, y \in \R, \ f(y) > f(x)$.
- $(c)$ : $\forall (x, y) \in \R^2, \ x \leqslant y \implies f(x) \leqslant f(y)$.

1. Dire en français, sans quantificateur, ce que signifie chacune de ces phrases.
2. Écrire leur négation avec des quantificateurs.
3. Donner une fonction qui vérifie à la fois $(a)$ et $(b)$.
4. Une fonction qui ne vérifie pas $(c)$ est-elle toujours décroissante ?
""",
        "hints": [
            r"Que devient chaque quantificateur quand on nie une phrase, et que devient $P \implies Q$ ?",
            r"Pour la question 3, chercher une fonction majorée qui n'a pas de maximum.",
        ],
        "difficulty": 1,
        "primary_level": "L1",
        "levels": ["L1", *PREPA_1, "BCPST1", "ECG1", "BL1"],
        "topics": ["ensembles-applications"],
    },
    {
        "title": "L'ordre des quantificateurs change-t-il le sens ?",
        "statement": r"""
Pour une propriété $P(x, y)$ portant sur deux réels $x$ et $y$, on considère les deux phrases

$$A : \ \forall x \in \R, \ \exists\, y \in \R, \ P(x, y) \qquad \text{et} \qquad B : \ \exists\, y \in \R, \ \forall x \in \R, \ P(x, y).$$

1. Dire si $A$ est vraie, puis si $B$ est vraie, dans chacun des cas suivants.
   - $P(x, y)$ : $x + y = 0$ ;
   - $P(x, y)$ : $xy = 0$ ;
   - $P(x, y)$ : $xy = 1$.
2. Montrer que, quelle que soit la propriété $P$, si $B$ est vraie, alors $A$ est vraie.
3. Une suite $(u_n)_{n \in \N}$ est majorée si $\exists\, M \in \R, \ \forall n \in \N, \ u_n \leqslant M$. Quelles suites vérifient la phrase $\forall n \in \N, \ \exists\, M \in \R, \ u_n \leqslant M$ ?
""",
        "hints": [
            r"Dans $A$, le réel $y$ peut-il dépendre de $x$ ? Et dans $B$ ?",
            r"Pour montrer que $A$ est fausse, un seul réel $x$ suffit.",
        ],
        "difficulty": 1,
        "primary_level": "MPSI",
        "levels": ["L1", *PREPA_1, "BCPST1", "ECG1", "BL1"],
        "topics": ["ensembles-applications"],
    },
    {
        "title": "Analyse et synthèse : les fonctions telles que $2f(x) + f(1 - x) = x^2$",
        "statement": r"""
On cherche toutes les fonctions $f : \R \to \R$ telles que

$$\forall x \in \R, \quad 2f(x) + f(1 - x) = x^2.$$

1. On suppose qu'une telle fonction $f$ existe. En remplaçant $x$ par $1 - x$, obtenir une seconde relation entre $f(x)$ et $f(1 - x)$, puis déterminer $f(x)$.
2. La fonction trouvée convient-elle ? Conclure.
3. Que devient ce raisonnement si l'on remplace la relation par $f(x) + f(1 - x) = x^2$ ?
""",
        "hints": [
            r"À quoi est égal $1 - (1 - x)$ ?",
            r"Les deux relations forment un système de deux équations dont les inconnues sont $f(x)$ et $f(1 - x)$.",
        ],
        "final_answer": "(x^2 + 2x - 1)/3",
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": ["L1", *PREPA_1, "ECG1", "BL1"],
        "topics": ["ensembles-applications"],
    },
    # ------------------------------------------------------------------ interpolation
    {
        "title": "Le polynôme de degré au plus 2 qui passe par trois points",
        "statement": r"""
On cherche les polynômes $P \in \R[X]$ tels que $P(-1) = 4$, $P(1) = 2$ et $P(2) = 7$.

1. Déterminer un polynôme $L_0$ de degré $2$ tel que $L_0(-1) = 1$ et $L_0(1) = L_0(2) = 0$. Écrire de même les polynômes $L_1$ et $L_2$ associés à $1$ et à $2$.
2. En déduire, sans résoudre de système, un polynôme $P$ de degré au plus $2$ qui convient, et le développer.
3. Montrer que c'est le seul de degré au plus $2$.
4. Décrire tous les polynômes de $\R[X]$ qui conviennent.
""",
        "hints": [
            r"Quels sont les facteurs de $L_0$, puisqu'il s'annule en $1$ et en $2$ ?",
            r"Combien de racines a la différence de deux solutions ?",
        ],
        "final_answer": "2x^2 - x + 1",
        "difficulty": 1,
        "primary_level": "MPSI",
        "levels": ["L1", "MPSI", "MP2I", "L2"],
        "topics": ["polynomes"],
    },
    {
        "title": r"Polynômes de Lagrange : la somme $\sum a_i^k L_i$",
        "statement": r"""
Soient $n \in \N$ et $a_0, a_1, \dots, a_n$ des réels deux à deux distincts. Pour $i \in \{0, \dots, n\}$, on pose

$$L_i = \prod_{\substack{0 \leqslant j \leqslant n \\ j \neq i}} \frac{X - a_j}{a_i - a_j}.$$

1. Montrer que $(L_0, \dots, L_n)$ est une base de $\R_n[X]$. Quelles sont les coordonnées d'un polynôme $P$ dans cette base ?
2. Calculer $\displaystyle\sum_{i=0}^{n} a_i^k L_i$ pour $k \in \{0, \dots, n\}$.
3. Montrer que $\displaystyle\sum_{i=0}^{n} a_i^{n+1} L_i = X^{n+1} - \prod_{i=0}^{n} (X - a_i)$.
4. En déduire la valeur de $\displaystyle\sum_{i=0}^{n} a_i^{n+1} L_i(0)$.
""",
        "hints": [
            r"Que vaut $L_i(a_j)$ ?",
            r"Pour la question 3, quel est le degré du membre de droite, et quelles sont ses valeurs en $a_0, \dots, a_n$ ?",
        ],
        "difficulty": 3,
        "primary_level": "MPSI",
        "levels": ["L1", "MPSI", "MP2I", "L2"],
        "topics": ["polynomes", "applications-lineaires"],
    },
    # ------------------------------------------------------------------ sous-espaces vectoriels
    {
        "title": "Sous-espace vectoriel ou non ?",
        "statement": r"""
1. Parmi les parties suivantes de $\R^3$, lesquelles sont des sous-espaces vectoriels ?
   - $F_1 = \{(x, y, z) \in \R^3 \mid x + 2y - z = 0\}$ ;
   - $F_2 = \{(x, y, z) \in \R^3 \mid x + 2y - z = 1\}$ ;
   - $F_3 = \{(x, y, z) \in \R^3 \mid x + 2y - z \geqslant 0\}$ ;
   - $F_4 = \{(x, y, z) \in \R^3 \mid (x + 2y - z)(x - y) = 0\}$.
2. Même question, dans l'espace des suites réelles, pour l'ensemble des suites convergentes, celui des suites de limite $1$ et celui des suites croissantes.
3. Soient $F$ et $G$ deux sous-espaces vectoriels d'un espace vectoriel $E$. Montrer que $F \cup G$ est un sous-espace vectoriel si et seulement si $F \subset G$ ou $G \subset F$.
""",
        "hints": [
            r"Quel vecteur appartient à tous les sous-espaces vectoriels ?",
            r"$F_4$ est la réunion de deux plans : que donne la somme d'un vecteur de l'un et d'un vecteur de l'autre ?",
            r"Pour la question 3, raisonner par l'absurde avec $x \in F \setminus G$ et $y \in G \setminus F$. Où se trouve $x + y$ ?",
        ],
        "difficulty": 1,
        "primary_level": "L1",
        "levels": ["L1", *PREPA_1, "ECG1", "BL1"],
        "topics": ["applications-lineaires"],
    },
    {
        "title": r"Intersection et somme de deux sous-espaces de $\R^4$",
        "statement": r"""
Dans $\R^4$, on considère

$$F = \{(x, y, z, t) \in \R^4 \mid x + y + z = 0 \ \text{ et } \ x = t\} \qquad \text{et} \qquad G = \operatorname{Vect}\big((1, 1, 1, 1), (1, -1, 0, 1)\big).$$

1. Donner une base de $F$ et sa dimension.
2. Déterminer $F \cap G$.
3. En déduire la dimension de $F + G$, puis une équation de $F + G$.
4. $F$ et $G$ sont-ils supplémentaires dans $\R^4$ ? Déterminer un supplémentaire de $F$.
""",
        "hints": [
            r"À quelle condition sur $a$ et $b$ le vecteur $a(1, 1, 1, 1) + b(1, -1, 0, 1)$ est-il dans $F$ ?",
            r"Formule de Grassmann : $\dim(F + G) = \dim F + \dim G - \dim(F \cap G)$.",
            r"Quelle équation simple les vecteurs de $F$ et ceux de $G$ vérifient-ils tous ?",
        ],
        "final_answer": "3",
        "difficulty": 2,
        "primary_level": "PCSI",
        "levels": ["L1", *PREPA_1],
        "topics": ["applications-lineaires"],
    },
    {
        "title": "Fonctions paires et fonctions impaires sont supplémentaires",
        "statement": r"""
Soit $E$ l'espace vectoriel des fonctions de $\R$ dans $\R$. On note $\mathcal{P}$ l'ensemble des fonctions paires et $\mathcal{I}$ celui des fonctions impaires.

1. Montrer que $\mathcal{P}$ et $\mathcal{I}$ sont des sous-espaces vectoriels de $E$ et que $\mathcal{P} \cap \mathcal{I} = \{0\}$.
2. Soit $f \in E$. Déterminer la seule fonction paire $p$ et la seule fonction impaire $i$ possibles telles que $f = p + i$, puis conclure que $E = \mathcal{P} \oplus \mathcal{I}$.
3. Quelle est la décomposition de $x \mapsto e^x$ ? de $x \mapsto \cos(x + 1)$ ?
4. Si $f$ est dérivable, comment se décompose $f'$ ?
""",
        "hints": [
            r"Si $f = p + i$, que vaut $f(-x)$ ?",
            r"Chercher $p(x)$ et $i(x)$ en fonction de $f(x)$ et de $f(-x)$.",
        ],
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": ["L1", *PREPA_1],
        "topics": ["applications-lineaires", "fonctions-usuelles"],
    },
    # ------------------------------------------------------------------ projecteurs et symétries
    {
        "title": "Projection ou symétrie ? La reconnaître à sa matrice",
        "statement": r"""
On considère les matrices

$$A = \begin{pmatrix} 2 & -2 \\ 1 & -1 \end{pmatrix}, \qquad B = \begin{pmatrix} 3 & -4 \\ 2 & -3 \end{pmatrix}, \qquad C = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}.$$

1. Calculer $A^2$, $B^2$ et $C^2$.
2. L'une de ces matrices est celle d'une projection de $\R^2$. Déterminer la droite sur laquelle on projette et la direction de la projection.
3. Une autre est celle d'une symétrie. Déterminer sur quelle droite et parallèlement à laquelle.
4. Quelle relation y a-t-il entre $A$ et $B$ ? L'expliquer géométriquement.
""",
        "hints": [
            r"Quelle égalité caractérise les projections ? Et les symétries ?",
            r"Une projection a pour vecteurs invariants ceux de son image, et sa direction est son noyau.",
        ],
        "difficulty": 1,
        "primary_level": "PTSI",
        "levels": ["L1", *PREPA_1],
        "topics": ["applications-lineaires", "calcul-matriciel"],
    },
    {
        "title": r"Projection sur un plan de $\R^3$ parallèlement à une droite",
        "statement": r"""
Dans $\R^3$, on considère le plan $P$ d'équation $x + y - z = 0$ et la droite $D$ engendrée par $d = (1, 1, 1)$.

1. Montrer que $\R^3 = P \oplus D$.
2. Soit $v = (x, y, z)$. Déterminer le réel $\lambda$ tel que $v - \lambda d \in P$. En déduire l'expression de la projection $p$ sur $P$ parallèlement à $D$.
3. Écrire la matrice de $p$ dans la base canonique, et vérifier qu'elle est égale à son carré.
4. Écrire la matrice de la symétrie par rapport à $P$ parallèlement à $D$.
5. Sans calcul, donner la trace de la matrice de $p$ et le déterminant de celle de la symétrie.
""",
        "hints": [
            r"Le vecteur $d$ vérifie-t-il l'équation de $P$ ?",
            r"Pour tout vecteur $v$, le vecteur $p(v)$ est le milieu de $v$ et de son symétrique $s(v)$.",
            r"Dans une base formée de deux vecteurs de $P$ et de $d$, quelles sont les matrices de $p$ et de $s$ ?",
        ],
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": ["L1", *PREPA_1],
        "topics": ["applications-lineaires", "calcul-matriciel"],
    },
    {
        "title": "À quelle condition la somme de deux projecteurs est-elle un projecteur ?",
        "statement": r"""
Soient $E$ un espace vectoriel réel, et $p$ et $q$ deux projecteurs de $E$.

1. Montrer que $p + q$ est un projecteur si et seulement si $p \circ q + q \circ p = 0$.
2. On suppose $p \circ q + q \circ p = 0$. En composant par $p$ à gauche, puis à droite, montrer que $p \circ q = q \circ p$. En déduire que $p \circ q = q \circ p = 0$.
3. On suppose toujours que $p + q$ est un projecteur. Montrer que

$$\operatorname{Im}(p + q) = \operatorname{Im} p \oplus \operatorname{Im} q \qquad \text{et} \qquad \operatorname{Ker}(p + q) = \operatorname{Ker} p \cap \operatorname{Ker} q.$$

4. Donner deux projecteurs de $\R^2$ dont la somme n'est pas un projecteur.
""",
        "hints": [
            r"Développer $(p + q) \circ (p + q)$. Que deviennent $p \circ p$ et $q \circ q$ ?",
            r"Pour l'image, si $x \in \operatorname{Im} p$, que vaut $q(x)$ ?",
        ],
        "difficulty": 3,
        "primary_level": "MPSI",
        "levels": ["L1", *PREPA_1, "L2"],
        "topics": ["applications-lineaires"],
    },
    # ------------------------------------------------------------------ formes linéaires, hyperplans
    {
        "title": r"Équation d'un hyperplan de $\R^4$ donné par une base",
        "statement": r"""
Dans $\R^4$, on pose $a = (1, 1, 0, 0)$, $b = (0, 1, 1, 0)$, $c = (0, 0, 1, 1)$ et $H = \operatorname{Vect}(a, b, c)$.

1. Montrer que $H$ est un hyperplan de $\R^4$.
2. Déterminer une forme linéaire $\varphi$ sur $\R^4$, non nulle, telle que $H = \operatorname{Ker} \varphi$. En déduire une équation de $H$.
3. Pour quelle valeur du réel $m$ le vecteur $(1, 2, 3, m)$ appartient-il à $H$ ?
4. Soit $u \in \R^4$. Montrer que $\R^4 = H \oplus \operatorname{Vect}(u)$ si et seulement si $\varphi(u) \neq 0$.
""",
        "hints": [
            r"Si $\varphi(x, y, z, t) = \alpha x + \beta y + \gamma z + \delta t$, que donnent $\varphi(a) = 0$, $\varphi(b) = 0$ et $\varphi(c) = 0$ ?",
            r"Pour la question 4, comparer les dimensions et chercher $H \cap \operatorname{Vect}(u)$.",
        ],
        "final_answer": "2",
        "difficulty": 1,
        "primary_level": "MPSI",
        "levels": ["L1", "MPSI", "MP2I"],
        "topics": ["applications-lineaires"],
    },
    {
        "title": "L'intégrale d'un polynôme à partir de trois de ses valeurs",
        "statement": r"""
1. Montrer que l'application $\varphi : P \mapsto \displaystyle\int_0^1 P(t)\,dt$ est une forme linéaire sur $\R_2[X]$.
2. Montrer qu'il existe un unique triplet $(a, b, c)$ de réels tel que

$$\forall P \in \R_2[X], \quad \int_0^1 P(t)\,dt = a\,P(0) + b\,P\left(\tfrac{1}{2}\right) + c\,P(1),$$

et le déterminer.
3. La formule est-elle encore vraie pour tout polynôme de degré $3$ ? de degré $4$ ?
""",
        "hints": [
            r"Pour que l'égalité soit vraie sur $\R_2[X]$, sur quels polynômes suffit-il de la vérifier ?",
            r"Écrire l'égalité pour $1$, $X$ et $X^2$ donne trois équations d'inconnues $a$, $b$ et $c$.",
            r"La réponse attendue est la valeur de $b$.",
        ],
        "final_answer": "2/3",
        "difficulty": 2,
        "primary_level": "PCSI",
        "levels": ["L1", *PREPA_1, "L2"],
        "topics": ["applications-lineaires", "polynomes", "calcul-integral"],
    },
    {
        "title": "Deux formes linéaires de même noyau sont proportionnelles",
        "statement": r"""
Soit $E$ un espace vectoriel réel, et soient $\varphi$ et $\psi$ deux formes linéaires non nulles sur $E$.

1. Soit $u \in E$ tel que $\varphi(u) \neq 0$. Montrer que tout vecteur $x$ de $E$ s'écrit $x = h + \lambda u$, avec $h \in \operatorname{Ker} \varphi$ et $\lambda \in \R$, et exprimer $\lambda$ en fonction de $\varphi(x)$.
2. On suppose $\operatorname{Ker} \varphi = \operatorname{Ker} \psi$. Montrer qu'il existe $k \in \R^*$ tel que $\psi = k \varphi$.
3. On suppose seulement $\operatorname{Ker} \varphi \subset \operatorname{Ker} \psi$. La conclusion reste-t-elle vraie ?
4. On suppose que $E$ est de dimension finie $n \geqslant 2$ et que $\operatorname{Ker} \varphi \neq \operatorname{Ker} \psi$. Quelle est la dimension de $\operatorname{Ker} \varphi \cap \operatorname{Ker} \psi$ ?
""",
        "hints": [
            r"Pour quel réel $\lambda$ a-t-on $\varphi(x - \lambda u) = 0$ ?",
            r"Appliquer $\psi$ à l'égalité $x = h + \lambda u$.",
            r"Pour la question 4, que vaut $\operatorname{Ker} \varphi + \operatorname{Ker} \psi$ ?",
        ],
        "difficulty": 3,
        "primary_level": "MPSI",
        "levels": ["L1", "MPSI", "MP2I", "L2"],
        "topics": ["applications-lineaires"],
    },
    # ------------------------------------------------------------------ changement de base
    {
        "title": "Changer de base pour calculer les puissances d'une matrice",
        "statement": r"""
Soit $f$ l'endomorphisme de $\R^2$ dont la matrice dans la base canonique est $A = \begin{pmatrix} 4 & -2 \\ 1 & 1 \end{pmatrix}$. On pose $u = (1, 1)$ et $v = (2, 1)$.

1. Montrer que $(u, v)$ est une base de $\R^2$. Écrire la matrice de passage $P$ de la base canonique à la base $(u, v)$, et calculer $P^{-1}$.
2. Calculer $f(u)$ et $f(v)$. Quelle est la matrice $D$ de $f$ dans la base $(u, v)$ ?
3. Quelle relation y a-t-il entre $A$, $D$ et $P$ ? En déduire $A^n$ pour tout $n \in \N$.

La réponse attendue est le coefficient de $A^n$ situé sur la première ligne et dans la première colonne.
""",
        "hints": [
            r"Que contiennent les colonnes de la matrice de passage ?",
            r"Si $A = P D P^{-1}$, que reste-t-il de $A^2 = P D P^{-1} P D P^{-1}$ ?",
        ],
        "final_answer": "2*3^n - 2^n",
        "difficulty": 2,
        "primary_level": "PCSI",
        "levels": ["L1", *PREPA_1],
        "topics": ["calcul-matriciel", "applications-lineaires"],
    },
    {
        "title": r"Coordonnées d'un polynôme dans la base $(1, X - 1, (X - 1)^2)$",
        "statement": r"""
On note $\mathcal{B} = (1, X, X^2)$ et $\mathcal{B}' = (1, X - 1, (X - 1)^2)$.

1. Montrer que $\mathcal{B}'$ est une base de $\R_2[X]$, et écrire la matrice de passage $P$ de $\mathcal{B}$ à $\mathcal{B}'$.
2. Déterminer $P^{-1}$ sans calcul d'inverse, en écrivant $X = (X - 1) + 1$.
3. Donner les coordonnées de $2X^2 - 3X + 5$ dans la base $\mathcal{B}'$, d'abord avec $P^{-1}$, puis avec la formule de Taylor.
4. Montrer que la dérivation $Q \mapsto Q'$ a la même matrice dans les deux bases.
""",
        "hints": [
            r"Faut-il multiplier par $P$ ou par $P^{-1}$ pour passer des anciennes coordonnées aux nouvelles ?",
            r"Pour un polynôme $Q$ de degré au plus $2$, $Q = Q(1) + Q'(1)(X - 1) + \dfrac{Q''(1)}{2}(X - 1)^2$.",
        ],
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": ["L1", *PREPA_1],
        "topics": ["calcul-matriciel", "polynomes"],
    },
    {
        "title": "Matrices semblables ou non ?",
        "statement": r"""
Deux matrices $A$ et $B$ de $\mathcal{M}_2(\R)$ sont semblables s'il existe une matrice inversible $P$ telle que $B = P^{-1} A P$.

1. Montrer que deux matrices semblables ont la même trace, le même déterminant et le même rang.
2. Dans chaque cas, les deux matrices sont-elles semblables ?
   - $\begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}$ et $\begin{pmatrix} 1 & 0 \\ 0 & 3 \end{pmatrix}$ ;
   - $\begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}$ et $\begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$ ;
   - $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ et $\begin{pmatrix} 1 & 5 \\ 0 & 1 \end{pmatrix}$ ;
   - $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ et $\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$.
3. Deux matrices qui ont la même trace, le même déterminant et le même rang sont-elles toujours semblables ?
""",
        "hints": [
            r"Deux matrices sont semblables si elles représentent le même endomorphisme : dans quelle base la matrice change-t-elle comme on le souhaite ?",
            r"Quelles sont les matrices semblables à $I_2$ ?",
        ],
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": ["L1", *PREPA_1],
        "topics": ["calcul-matriciel"],
    },
    # ------------------------------------------------------------------ prolongement par continuité
    {
        "title": "Prolongement par continuité en 0 : quand est-ce possible ?",
        "statement": r"""
Chacune des fonctions suivantes est définie sur $]0, 1]$. Peut-on la prolonger par continuité en $0$ ? Si oui, préciser la valeur à lui donner en $0$.

1. $f(x) = \dfrac{\sqrt{1 + x} - \sqrt{1 - x}}{x}$
2. $g(x) = \dfrac{1 - \cos x}{x^2}$
3. $h(x) = \sin\left(\dfrac{1}{x}\right)$
4. $k(x) = x \sin\left(\dfrac{1}{x}\right)$
5. $\ell(x) = \dfrac{1}{x} - \dfrac{1}{\sin x}$
""",
        "hints": [
            r"À quelle condition sur la limite de $f$ en $0$ le prolongement existe-t-il ?",
            r"Pour $f$, multiplier par la quantité conjuguée. Pour $h$, comparer les suites $\dfrac{1}{2n\pi}$ et $\dfrac{1}{2n\pi + \pi/2}$.",
        ],
        "difficulty": 1,
        "primary_level": "PTSI",
        "levels": ["L1", *PREPA_1, "BCPST1"],
        "topics": ["limites-continuite"],
    },
    {
        "title": r"$x \ln x$ et $x^2 \ln x$ : prolongées en 0, sont-elles dérivables ?",
        "statement": r"""
On considère les fonctions $f : x \mapsto x \ln x$ et $g : x \mapsto x^2 \ln x$, définies sur $]0, +\infty[$.

1. Montrer que $f$ et $g$ se prolongent par continuité en $0$. On note encore $f$ et $g$ les fonctions prolongées.
2. $f$ est-elle dérivable en $0$ ? Que peut-on dire de sa courbe en ce point ?
3. Montrer que $g$ est dérivable en $0$, puis qu'elle est de classe $\mathcal{C}^1$ sur $[0, +\infty[$.
4. $g$ est-elle deux fois dérivable en $0$ ?
""",
        "hints": [
            r"Quelle est la limite de $x \ln x$ en $0$ ?",
            r"Pour la dérivabilité en $0$, revenir au taux d'accroissement $\dfrac{f(x) - f(0)}{x}$.",
        ],
        "difficulty": 2,
        "primary_level": "PCSI",
        "levels": ["L1", *PREPA_1, "BCPST1", "ECG1", "BL1"],
        "topics": ["limites-continuite", "derivation"],
    },
    # ------------------------------------------------------------------ continuité uniforme
    {
        "title": r"Uniformément continue ou non : $\sqrt{x}$, $x^2$, $1/x$ et $\sin(x^2)$",
        "statement": r"""
1. Écrire avec des quantificateurs qu'une fonction $f : I \to \R$ est continue sur l'intervalle $I$, puis qu'elle est uniformément continue sur $I$. Quelle est la différence ?
2. Montrer que, pour tous $x, y \geqslant 0$, $\left|\sqrt{x} - \sqrt{y}\right| \leqslant \sqrt{|x - y|}$. En déduire que $x \mapsto \sqrt{x}$ est uniformément continue sur $[0, +\infty[$. Est-elle lipschitzienne ?
3. Montrer que $x \mapsto x^2$ n'est pas uniformément continue sur $\R$, mais qu'elle l'est sur tout segment.
4. La fonction $x \mapsto 1/x$ est-elle uniformément continue sur $]0, 1]$ ? sur $[1, +\infty[$ ?
5. Une fonction continue et bornée sur $\R$ est-elle toujours uniformément continue ? Penser à $x \mapsto \sin(x^2)$.
""",
        "hints": [
            r"Dans laquelle des deux phrases le réel $\eta$ peut-il dépendre du point ?",
            r"Pour montrer qu'une fonction n'est pas uniformément continue, il suffit de deux suites $(x_n)$ et $(y_n)$ telles que $x_n - y_n \to 0$ mais $f(x_n) - f(y_n) \not\to 0$.",
        ],
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": ["L1", "MPSI", "MP2I", "L2"],
        "topics": ["limites-continuite"],
    },
    {
        "title": r"Continue sur $[0, +\infty[$ avec une limite finie : uniformément continue",
        "statement": r"""
Soit $f : [0, +\infty[ \to \R$ une fonction continue qui admet une limite finie $\ell$ en $+\infty$.

1. Soit $\varepsilon > 0$. Montrer qu'il existe $A \geqslant 0$ tel que, pour tous $x, y \geqslant A$, $|f(x) - f(y)| \leqslant \varepsilon$.
2. Quel théorème s'applique à $f$ sur le segment $[0, A + 1]$ ?
3. En déduire que $f$ est uniformément continue sur $[0, +\infty[$.
4. La réciproque est-elle vraie ?
""",
        "hints": [
            r"De combien $f(x)$ et $f(y)$ s'écartent-ils chacun de $\ell$ quand $x$ et $y$ sont grands ?",
            r"Pourquoi prendre le segment $[0, A + 1]$ plutôt que $[0, A]$ ? Penser au cas où $x < A < y$.",
        ],
        "difficulty": 3,
        "primary_level": "MPSI",
        "levels": ["L1", "MPSI", "MP2I", "L2"],
        "topics": ["limites-continuite"],
    },
    # ------------------------------------------------------------------ formules de Taylor
    {
        "title": r"Combien de termes pour calculer $e$ à $10^{-6}$ près ?",
        "statement": r"""
Pour $n \in \N$, on pose $S_n = \displaystyle\sum_{k=0}^{n} \frac{1}{k!}$.

1. Écrire la formule de Taylor avec reste intégral pour la fonction exponentielle, entre $0$ et $1$, à l'ordre $n$.
2. En admettant que $e \leqslant 3$, en déduire que $0 \leqslant e - S_n \leqslant \dfrac{3}{(n + 1)!}$.
3. Quel est le plus petit entier $n$ pour lequel cette majoration garantit que $S_n$ est une valeur approchée de $e$ à $10^{-6}$ près ?
""",
        "hints": [
            r"Quelles sont les dérivées successives de l'exponentielle en $0$ ?",
            r"Le reste est $\displaystyle\int_0^1 \frac{(1 - t)^n}{n!}\, e^t\,dt$. Par quoi majorer $e^t$ sur $[0, 1]$ ?",
        ],
        "final_answer": "9",
        "difficulty": 2,
        "primary_level": "PCSI",
        "levels": ["L1", *PREPA_1],
        "topics": ["calcul-integral", "derivation"],
    },
    {
        "title": r"$\ln 2 = 1 - \frac{1}{2} + \frac{1}{3} - \cdots$ par la formule de Taylor avec reste intégral",
        "statement": r"""
1. Calculer la dérivée $k$-ième de $f : x \mapsto \ln(1 + x)$ sur $]{-1}, +\infty[$, pour $k \geqslant 1$.
2. Écrire la formule de Taylor avec reste intégral pour $f$ entre $0$ et $1$, à l'ordre $n \geqslant 1$, et montrer que

$$\ln 2 = \sum_{k=1}^{n} \frac{(-1)^{k+1}}{k} + (-1)^n \int_0^1 \frac{(1 - t)^n}{(1 + t)^{n+1}}\,dt.$$

3. En déduire que $\left| \ln 2 - \displaystyle\sum_{k=1}^{n} \frac{(-1)^{k+1}}{k} \right| \leqslant \dfrac{1}{n + 1}$, puis conclure.
4. L'inégalité de Taylor-Lagrange aurait-elle suffi ?
""",
        "hints": [
            r"Conjecturer la dérivée $k$-ième à partir des trois premières, puis raisonner par récurrence.",
            r"Sur $[0, 1]$, à quel nombre comparer $\dfrac{1}{(1 + t)^{n+1}}$ ?",
        ],
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": ["L1", *PREPA_1, "L2"],
        "topics": ["calcul-integral", "series-numeriques"],
    },
    {
        "title": r"Si $f$ et $f''$ sont bornées, alors $f'$ l'est aussi",
        "statement": r"""
Soit $f : \R \to \R$ une fonction de classe $\mathcal{C}^2$. On suppose qu'il existe des réels $M_0$ et $M_2$ strictement positifs tels que, pour tout $x \in \R$, $|f(x)| \leqslant M_0$ et $|f''(x)| \leqslant M_2$.

1. Soient $x \in \R$ et $h > 0$. En appliquant l'inégalité de Taylor-Lagrange entre $x$ et $x + h$, puis entre $x$ et $x - h$, montrer que

$$2h\,|f'(x)| \leqslant 2 M_0 + h^2 M_2.$$

2. En déduire que $f'$ est bornée.
3. Pour quel réel $h$ la majoration de $|f'(x)|$ obtenue est-elle la meilleure ? En déduire que $|f'(x)| \leqslant \sqrt{2 M_0 M_2}$.
4. Comparer cette majoration à la réalité pour $f = \sin$.
""",
        "hints": [
            r"Que vaut la différence $f(x + h) - f(x - h)$, à un reste près ?",
            r"Étudier la fonction $h \mapsto \dfrac{M_0}{h} + \dfrac{h M_2}{2}$ sur $]0, +\infty[$.",
        ],
        "difficulty": 4,
        "primary_level": "MPSI",
        "levels": ["L1", *PREPA_1, "L2"],
        "topics": ["derivation"],
    },
    # ------------------------------------------------------------------ séries alternées
    {
        "title": r"Série alternée des $(-1)^{n+1}/n^3$ : une valeur approchée à $10^{-3}$ près",
        "statement": r"""
On considère la série de terme général $u_n = \dfrac{(-1)^{n+1}}{n^3}$, pour $n \geqslant 1$. On note $S$ sa somme et $S_n$ ses sommes partielles.

1. Énoncer le théorème des séries alternées, et vérifier qu'il s'applique ici. Aurait-on pu justifier la convergence autrement ?
2. Rappeler la majoration de $|S - S_n|$ que donne ce théorème.
3. Quel est le plus petit entier $n$ pour lequel cette majoration garantit que $S_n$ est une valeur approchée de $S$ à $10^{-3}$ près ?
4. Pour cet entier $n$, $S_n$ est-elle une valeur approchée par défaut ou par excès ?
""",
        "hints": [
            r"Quelles sont les trois hypothèses du théorème des séries alternées ?",
            r"Le reste est majoré en valeur absolue par le premier terme négligé, dont il a le signe.",
        ],
        "final_answer": "9",
        "difficulty": 1,
        "primary_level": "MPSI",
        "levels": ["L1", "MPSI", "MP2I", "L2"],
        "topics": ["series-numeriques"],
    },
    {
        "title": "Une série dont les termes changent de signe et tendent vers 0, mais qui diverge",
        "statement": r"""
Pour $n \geqslant 2$, on pose $u_n = \dfrac{(-1)^n}{\sqrt{n} + (-1)^n}$.

1. Montrer que $u_n$ tend vers $0$, que le signe de $u_n$ est celui de $(-1)^n$, et que $u_n \sim \dfrac{(-1)^n}{\sqrt{n}}$.
2. Montrer que, pour tout $n \geqslant 2$, $\quad u_n = \dfrac{(-1)^n \sqrt{n}}{n - 1} - \dfrac{1}{n - 1}$.
3. Quelle est la nature de la série $\sum u_n$ ? Et celle de la série $\sum \dfrac{(-1)^n}{\sqrt{n}}$ ?
4. Quelle hypothèse du théorème des séries alternées n'est pas vérifiée par $\sum u_n$ ? Pourquoi l'équivalent de la question 1 ne permet-il pas de conclure ?
""",
        "hints": [
            r"Pour la question 2, multiplier le numérateur et le dénominateur par $\sqrt{n} - (-1)^n$.",
            r"La fonction $x \mapsto \dfrac{\sqrt{x}}{x - 1}$ est-elle monotone sur $[2, +\infty[$ ?",
        ],
        "difficulty": 3,
        "primary_level": "MPSI",
        "levels": ["L1", "MPSI", "MP2I", "L2"],
        "topics": ["series-numeriques"],
    },
    # ------------------------------------------------------------------ familles sommables
    {
        "title": r"Une famille indexée par $\N^2$, sommée de deux façons",
        "statement": r"""
Pour $(p, q) \in \N^2$, on pose $u_{p,q} = \dfrac{1}{2^{p+q}}$.

1. Montrer que la famille $(u_{p,q})_{(p,q) \in \N^2}$ est sommable et calculer sa somme $S$ avec le théorème de Fubini.
2. Pour $n \in \N$, combien y a-t-il de couples $(p, q) \in \N^2$ tels que $p + q = n$ ?
3. En sommant par paquets selon la valeur de $p + q$, exprimer $S$ comme la somme d'une série.
4. En déduire la somme de la série $\displaystyle\sum_{n \geqslant 0} \frac{n}{2^n}$.

La réponse attendue est la valeur de $S$.
""",
        "hints": [
            r"Les termes sont positifs : quelles opérations peut-on faire sans se poser de question ?",
            r"$\dfrac{1}{2^{p+q}} = \dfrac{1}{2^p} \times \dfrac{1}{2^q}$, et $\displaystyle\sum_{q=0}^{+\infty} \frac{1}{2^q} = 2$.",
        ],
        "final_answer": "4",
        "difficulty": 1,
        "primary_level": "MPSI",
        "levels": ["MPSI", "MP2I", "L2"],
        "topics": ["series-numeriques"],
    },
    {
        "title": "Changer l'ordre de sommation peut changer la somme",
        "statement": r"""
Pour $(p, q) \in \N^2$, on pose

$$u_{p,q} = \begin{cases} 1 & \text{si } q = p, \\ -1 & \text{si } q = p + 1, \\ 0 & \text{sinon.} \end{cases}$$

1. Écrire les premières lignes et les premières colonnes du tableau des $u_{p,q}$.
2. Calculer $\displaystyle\sum_{p=0}^{+\infty} \left( \sum_{q=0}^{+\infty} u_{p,q} \right)$ et $\displaystyle\sum_{q=0}^{+\infty} \left( \sum_{p=0}^{+\infty} u_{p,q} \right)$.
3. Pourquoi ce résultat ne contredit-il pas le théorème de Fubini ?
4. Que se passerait-il si tous les $u_{p,q}$ étaient positifs ?
""",
        "hints": [
            r"Dans chaque ligne, combien y a-t-il de termes non nuls ? Et dans chaque colonne ?",
            r"La famille $(|u_{p,q}|)$ est-elle sommable ?",
        ],
        "difficulty": 2,
        "primary_level": "MP2I",
        "levels": ["MPSI", "MP2I", "L2"],
        "topics": ["series-numeriques"],
    },
    {
        "title": r"Somme des $\zeta(n) - 1$",
        "statement": r"""
Pour tout entier $n \geqslant 2$, on pose $\zeta(n) = \displaystyle\sum_{k=1}^{+\infty} \frac{1}{k^n}$.

1. Pour $k \geqslant 2$, calculer $\displaystyle\sum_{n=2}^{+\infty} \frac{1}{k^n}$.
2. Montrer que la famille $\left( \dfrac{1}{k^n} \right)_{k \geqslant 2,\, n \geqslant 2}$ est sommable et calculer sa somme.
3. En déduire que la série $\displaystyle\sum_{n \geqslant 2} \big(\zeta(n) - 1\big)$ converge et donner sa somme.
4. Calculer de même $\displaystyle\sum_{n=2}^{+\infty} (-1)^n \big(\zeta(n) - 1\big)$, en justifiant l'interversion.

La réponse attendue est la somme de la question 3.
""",
        "hints": [
            r"Que représente $\zeta(n) - 1$, écrit comme une somme ?",
            r"$\dfrac{1}{k(k - 1)} = \dfrac{1}{k - 1} - \dfrac{1}{k}$.",
        ],
        "final_answer": "1",
        "difficulty": 3,
        "primary_level": "MPSI",
        "levels": ["MPSI", "MP2I", "L2"],
        "topics": ["series-numeriques"],
    },
    # ------------------------------------------------------------------ deux variables
    {
        "title": r"Plan tangent à la surface $z = x e^{xy}$",
        "statement": r"""
On considère la fonction $f$ définie sur $\R^2$ par $f(x, y) = x\,e^{xy}$.

1. Justifier que $f$ est de classe $\mathcal{C}^1$ sur $\R^2$ et calculer ses dérivées partielles.
2. Écrire le développement limité à l'ordre $1$ de $f$ au point $(1, 0)$.
3. En déduire une équation du plan tangent à la surface $z = f(x, y)$ au point $(1, 0, 1)$.
4. Sans calculatrice, donner une valeur approchée de $f(1{,}1\,;\, -0{,}05)$.

La réponse attendue est l'expression de $z$, en fonction de $x$ et de $y$, dans l'équation du plan tangent.
""",
        "hints": [
            r"Pour calculer $\dfrac{\partial f}{\partial x}$, quelle variable reste constante ?",
            r"Le plan tangent a pour équation $z = f(a, b) + \dfrac{\partial f}{\partial x}(a, b)(x - a) + \dfrac{\partial f}{\partial y}(a, b)(y - b)$.",
        ],
        "final_answer": "x + y",
        "difficulty": 1,
        "primary_level": "PTSI",
        "levels": ["L1", *PREPA_1, "L2"],
        "topics": ["fonctions-plusieurs-variables"],
    },
    {
        "title": "Le gradient est orthogonal aux lignes de niveau",
        "statement": r"""
Soit $f(x, y) = x^2 + xy + y^2$. On note $\Gamma$ l'ensemble des points $(x, y)$ de $\R^2$ tels que $f(x, y) = 3$.

1. Calculer le gradient de $f$ en tout point. En quel point s'annule-t-il ?
2. Soit $\gamma : t \mapsto (x(t), y(t))$ un arc de classe $\mathcal{C}^1$, défini sur un intervalle ouvert $I$, tel que $f(x(t), y(t)) = 3$ pour tout $t \in I$. Montrer que $\gamma'(t)$ est orthogonal au gradient de $f$ au point $\gamma(t)$.
3. En déduire une équation de la tangente à $\Gamma$ au point $(1, 1)$.
4. Vérifier que cette droite ne rencontre $\Gamma$ qu'au point $(1, 1)$.
""",
        "hints": [
            r"Quelle est la dérivée de $t \mapsto f(x(t), y(t))$ ?",
            r"Règle de la chaîne : cette dérivée est le produit scalaire du gradient et de $\gamma'(t)$.",
        ],
        "difficulty": 2,
        "primary_level": "PCSI",
        "levels": ["L1", *PREPA_1, "L2"],
        "topics": ["fonctions-plusieurs-variables"],
    },
    {
        "title": r"Les fonctions telles que $\frac{\partial f}{\partial x} = \frac{\partial f}{\partial y}$",
        "statement": r"""
On cherche les fonctions $f : \R^2 \to \R$ de classe $\mathcal{C}^1$ telles que $\dfrac{\partial f}{\partial x} = \dfrac{\partial f}{\partial y}$ en tout point de $\R^2$.

1. Donner deux exemples de telles fonctions, dont une qui n'est pas affine.
2. Soit $f$ une solution. On pose $g(u, v) = f\left( \dfrac{u + v}{2}, \dfrac{u - v}{2} \right)$. Calculer $\dfrac{\partial g}{\partial v}$.
3. En déduire toutes les solutions.
4. Déterminer la solution telle que $f(x, 0) = \sin x$ pour tout $x \in \R$.
""",
        "hints": [
            r"Que valent $u$ et $v$ en fonction de $x = \dfrac{u + v}{2}$ et de $y = \dfrac{u - v}{2}$ ?",
            r"Une fonction de $(u, v)$ dont la dérivée partielle par rapport à $v$ est nulle sur $\R^2$ ne dépend que de $u$.",
        ],
        "final_answer": "sin(x + y)",
        "difficulty": 3,
        "primary_level": "MPSI",
        "levels": ["L1", *PREPA_1, "L2"],
        "topics": ["fonctions-plusieurs-variables"],
    },
    # ------------------------------------------------------------------ couples de variables aléatoires
    {
        "title": "Un couple de variables aléatoires donné par un tableau",
        "statement": r"""
La loi d'un couple $(X, Y)$ de variables aléatoires est donnée par le tableau suivant, où figurent les probabilités $P(X = i, Y = j)$.

$$\begin{array}{c|ccc} & Y = 0 & Y = 1 & Y = 2 \\[0.5ex] \hline \rule{0pt}{3.2ex} X = 0 & \tfrac{1}{6} & \tfrac{1}{6} & \tfrac{1}{6} \\[1.6ex] X = 1 & \tfrac{1}{12} & \tfrac{1}{4} & \tfrac{1}{6} \end{array}$$

1. Vérifier que ce tableau définit bien une loi de probabilité, puis déterminer les lois marginales de $X$ et de $Y$.
2. $X$ et $Y$ sont-elles indépendantes ?
3. Déterminer la loi de $Y$ sachant $(X = 1)$.
4. Calculer la covariance de $X$ et $Y$.
5. Construire un autre tableau, avec les mêmes lois marginales, pour lequel $X$ et $Y$ sont indépendantes.
""",
        "hints": [
            r"Comment lit-on $P(X = 1)$ dans le tableau ?",
            r"Pour montrer que deux variables ne sont pas indépendantes, une seule case du tableau suffit.",
            r"$\operatorname{Cov}(X, Y) = E(XY) - E(X)E(Y)$, et presque tous les termes de $E(XY)$ sont nuls.",
        ],
        "final_answer": "1/24",
        "difficulty": 1,
        "primary_level": "PCSI",
        "levels": ["L1", *PREPA_1, "L2", "BCPST2", "ECG2", "BL2"],
        "topics": ["variables-aleatoires-discretes"],
    },
    {
        "title": "Le plus grand et le plus petit de deux dés",
        "statement": r"""
On lance deux dés équilibrés à six faces. On note $U$ et $V$ leurs résultats, $M = \max(U, V)$ et $m = \min(U, V)$.

1. Pour $k \in \{1, \dots, 6\}$, calculer $P(M \leqslant k)$. En déduire la loi de $M$ et son espérance.
2. Que vaut $M + m$ ? En déduire l'espérance de $m$.
3. Déterminer la loi du couple $(M, m)$. Les variables $M$ et $m$ sont-elles indépendantes ?
4. Que vaut $M \times m$ ? En déduire la covariance de $M$ et $m$. Son signe est-il surprenant ?
""",
        "hints": [
            r"À quelle condition sur $U$ et sur $V$ a-t-on $M \leqslant k$ ?",
            r"$P(M = k) = P(M \leqslant k) - P(M \leqslant k - 1)$.",
            r"$U$ et $V$ sont indépendantes : que vaut $E(UV)$ ?",
        ],
        "final_answer": "1225/1296",
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": ["L1", *PREPA_1, "L2", "BCPST2", "ECG2", "BL2"],
        "topics": ["variables-aleatoires-discretes"],
    },
    # ------------------------------------------------------------------ inégalités probabilistes
    {
        "title": "S'écarter de 200 piles en 400 lancers",
        "statement": r"""
On lance $400$ fois une pièce équilibrée, et on note $X$ le nombre de piles obtenus.

1. Quelle est la loi de $X$ ? Donner son espérance et sa variance.
2. À l'aide de l'inégalité de Bienaymé-Tchebychev, majorer la probabilité que $X$ s'écarte de $200$ d'au moins $30$.
3. Comparer les lois de $X$ et de $400 - X$. En déduire une majoration de $P(X \geqslant 230)$ deux fois meilleure.
4. Que donne l'inégalité pour un écart d'au moins $10$ ? Commenter.

La réponse attendue est le majorant de la question 2.
""",
        "hints": [
            r"Que vaut la variance d'une variable de loi binomiale de paramètres $n$ et $p$ ?",
            r"$P\big(|X - E(X)| \geqslant \varepsilon\big) \leqslant \dfrac{V(X)}{\varepsilon^2}$.",
        ],
        "final_answer": "1/9",
        "difficulty": 1,
        "primary_level": "PCSI",
        "levels": ["L1", *PREPA_1, "L2", "BCPST2", "ECG2", "BL2"],
        "topics": ["theoremes-limites", "variables-aleatoires-discretes"],
    },
    {
        "title": "Trois majorations d'une même probabilité",
        "statement": r"""
Un élève répond au hasard aux $10$ questions d'un vrai ou faux. On note $X$ le nombre de ses bonnes réponses.

1. Calculer la valeur exacte de $P(X \geqslant 9)$.
2. Quelle majoration de cette probabilité obtient-on avec l'inégalité de Markov ?
3. Et avec l'inégalité de Bienaymé-Tchebychev ?
4. Classer les trois nombres obtenus. À quoi servent ces inégalités, puisqu'elles sont si peu précises ici ?

La réponse attendue est la valeur exacte de la question 1.
""",
        "hints": [
            r"Combien y a-t-il de façons d'avoir exactement $9$ bonnes réponses ? et $10$ ?",
            r"Si $X \geqslant 9$, de combien $X$ s'écarte-t-elle au moins de son espérance ?",
        ],
        "final_answer": "11/1024",
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": ["L1", *PREPA_1, "L2", "BCPST2", "ECG2", "BL2"],
        "topics": ["theoremes-limites", "variables-aleatoires-discretes"],
    },
    # ------------------------------------------------------------------ statistique descriptive
    {
        "title": "Moyenne ou médiane : les sept salaires d'une entreprise",
        "statement": r"""
Les salaires mensuels des sept personnes d'une petite entreprise sont, en euros :

$$1\,500, \quad 1\,600, \quad 1\,650, \quad 1\,700, \quad 1\,800, \quad 1\,900, \quad 10\,850.$$

1. Calculer la moyenne et la médiane de cette série. Combien de personnes gagnent moins que la moyenne ?
2. Le plus haut salaire double. Que deviennent la moyenne et la médiane ?
3. On revient aux salaires de départ. Que deviennent la moyenne, la médiane et l'étendue si chaque personne reçoit $100$ euros de plus ? Et si chaque salaire augmente de $2\,\%$ ?
4. Quel indicateur choisir pour décrire le salaire d'une personne ordinaire de cette entreprise ? Et pour calculer le total des salaires à verser ?

La réponse attendue est la moyenne de la question 1.
""",
        "hints": [
            r"Pour la médiane, combien de valeurs laisse-t-on de chaque côté ?",
            r"Si $y_i = a x_i + b$ avec $a > 0$, la moyenne et la médiane se transforment de la même façon.",
        ],
        "final_answer": "3000",
        "difficulty": 1,
        "primary_level": "ECG1",
        "levels": ["ECG1", "BCPST1", "L1"],
        "topics": ["statistique-descriptive"],
    },
    {
        "title": "Médiane, quartiles et variance à partir d'un tableau d'effectifs",
        "statement": r"""
On a compté le nombre d'œufs dans $50$ nids de mésanges.

$$\begin{array}{l|ccccccc} \text{Œufs} & 0 & 1 & 2 & 3 & 4 & 5 & 6 \\ \hline \text{Nids} & 3 & 7 & 12 & 14 & 9 & 4 & 1 \end{array}$$

1. Dresser le tableau des effectifs cumulés, puis celui des fréquences cumulées.
2. Déterminer le mode et la médiane de cette série.
3. Déterminer le premier et le troisième quartile, puis tracer la boîte à moustaches.
4. Calculer la moyenne et la variance de cette série.

La réponse attendue est la variance.
""",
        "hints": [
            r"Combien de nids ont $2$ œufs ou moins ? Où se trouvent alors le $25$-ième et le $26$-ième ?",
            r"Le premier quartile est la plus petite valeur pour laquelle la fréquence cumulée atteint au moins $25\,\%$.",
            r"La variance est la moyenne des carrés moins le carré de la moyenne.",
        ],
        "final_answer": "1.93",
        "difficulty": 1,
        "primary_level": "BCPST1",
        "levels": ["BCPST1", "ECG1", "L1"],
        "topics": ["statistique-descriptive"],
    },
    {
        "title": "Formule de Koenig-Huygens et changement d'unité",
        "statement": r"""
Soit $(x_1, \dots, x_n)$ une série statistique, de moyenne $\overline{x}$ et de variance $s_x^2 = \dfrac{1}{n} \displaystyle\sum_{i=1}^{n} (x_i - \overline{x})^2$.

1. Montrer que $s_x^2 = \dfrac{1}{n} \displaystyle\sum_{i=1}^{n} x_i^2 - \overline{x}^2$.
2. Soient $a$ et $b$ deux réels, et $y_i = a x_i + b$. Exprimer $\overline{y}$, $s_y^2$ et l'écart type $s_y$ en fonction de $\overline{x}$ et de $s_x$.
3. Pendant un mois, la température moyenne a été de $15$ degrés Celsius, avec un écart type de $4$ degrés. Quels sont la moyenne et l'écart type en degrés Fahrenheit, sachant que $F = 1{,}8\,C + 32$ ?
4. Montrer que, pour tout réel $m$, $\dfrac{1}{n} \displaystyle\sum_{i=1}^{n} (x_i - m)^2 = s_x^2 + (\overline{x} - m)^2$. Pour quelle valeur de $m$ cette quantité est-elle la plus petite ?

La réponse attendue est l'écart type en degrés Fahrenheit.
""",
        "hints": [
            r"Que vaut $\displaystyle\sum_{i=1}^{n} (x_i - \overline{x})$ ?",
            r"Ajouter $32$ à toutes les températures change-t-il leur dispersion ?",
        ],
        "final_answer": "7.2",
        "difficulty": 2,
        "primary_level": "ECG1",
        "levels": ["ECG1", "BCPST1", "L1"],
        "topics": ["statistique-descriptive"],
    },
    {
        "title": "Réunir deux groupes : la variance totale n'est pas la moyenne des variances",
        "statement": r"""
Un devoir a été donné à deux groupes. Dans le premier, $20$ étudiants ont une moyenne de $12$ et une variance de $4$. Dans le second, $30$ étudiants ont une moyenne de $10$ et une variance de $9$.

1. Calculer la moyenne des $50$ étudiants. Est-ce la moyenne de $12$ et de $10$ ?
2. Pour chaque groupe, calculer la moyenne des carrés des notes.
3. En déduire la variance des $50$ notes.
4. Vérifier que cette variance est la somme de deux termes : la moyenne des variances des groupes, et la variance des moyennes des groupes, chacune pondérée par les effectifs.
5. À quelle condition le second terme est-il nul ?

La réponse attendue est la variance des $50$ notes.
""",
        "hints": [
            r"Quelle est la somme des notes de chaque groupe ?",
            r"D'après la formule de Koenig-Huygens, la moyenne des carrés est la variance plus le carré de la moyenne.",
        ],
        "final_answer": "7.96",
        "difficulty": 2,
        "primary_level": "ECG1",
        "levels": ["ECG1", "BCPST1", "L1"],
        "topics": ["statistique-descriptive"],
    },
    {
        "title": "Covariance, corrélation et droite de régression pour cinq points",
        "statement": r"""
On mesure deux grandeurs $x$ et $y$ sur cinq échantillons.

$$\begin{array}{c|ccccc} x_i & 1 & 2 & 3 & 4 & 5 \\ \hline y_i & 2 & 3 & 5 & 6 & 9 \end{array}$$

1. Placer le nuage de points et son point moyen $(\overline{x}, \overline{y})$.
2. Calculer les variances de $x$ et de $y$, puis la covariance $s_{xy}$.
3. Calculer le coefficient de corrélation $r_{xy}$. Un ajustement affine paraît-il justifié ?
4. Déterminer l'équation $y = ax + b$ de la droite de régression de $y$ en $x$, et vérifier qu'elle passe par le point moyen.
5. Quelle valeur de $y$ prévoit-elle pour $x = 3{,}5$ ? Peut-on s'en servir pour $x = 50$ ?

La réponse attendue est la pente $a$.
""",
        "hints": [
            r"Pourquoi est-il commode de calculer d'abord les écarts $x_i - \overline{x}$ et $y_i - \overline{y}$ ?",
            r"$a = \dfrac{s_{xy}}{s_x^2}$ et $b = \overline{y} - a\,\overline{x}$.",
        ],
        "final_answer": "1.7",
        "difficulty": 1,
        "primary_level": "BCPST1",
        "levels": ["BCPST1", "ECG2", "L1"],
        "topics": ["statistique-descriptive"],
    },
    {
        "title": "Le coefficient de corrélation est compris entre −1 et 1",
        "statement": r"""
Soient $(x_1, \dots, x_n)$ et $(y_1, \dots, y_n)$ deux séries statistiques de variances non nulles. Pour $t \in \R$, on note $V(t)$ la variance de la série $(t x_i + y_i)_{1 \leqslant i \leqslant n}$.

1. Montrer que $V(t) = s_x^2\, t^2 + 2 s_{xy}\, t + s_y^2$.
2. Quel est le signe de $V(t)$ ? En déduire que $s_{xy}^2 \leqslant s_x^2 s_y^2$, puis que $-1 \leqslant r_{xy} \leqslant 1$.
3. Montrer que $|r_{xy}| = 1$ si et seulement si les points $(x_i, y_i)$ sont alignés.
4. Calculer $r_{xy}$ pour les cinq points d'abscisses $-2, -1, 0, 1, 2$ de la courbe $y = x^2$. Un coefficient de corrélation nul signifie-t-il qu'il n'y a aucun lien entre $x$ et $y$ ?
""",
        "hints": [
            r"Que sait-on du discriminant d'un trinôme du second degré qui ne change pas de signe ?",
            r"Que signifie une variance nulle pour les valeurs d'une série ?",
        ],
        "difficulty": 2,
        "primary_level": "BCPST1",
        "levels": ["BCPST1", "ECG2", "L1"],
        "topics": ["statistique-descriptive"],
    },
    {
        "title": "Ajuster une décroissance exponentielle en passant au logarithme",
        "statement": r"""
On suit la concentration $y$ d'un médicament dans le sang, en milligrammes par litre, en fonction du temps $t$, en heures. Le nuage des points $(t_i, y_i)$ n'est pas rectiligne. On pose $z_i = \ln y_i$, et on obtient, après arrondi :

$$\begin{array}{c|cccc} t_i & 0 & 1 & 2 & 3 \\ \hline z_i & 4{,}1 & 3{,}4 & 2{,}9 & 2{,}0 \end{array}$$

1. Pourquoi ce changement de variable est-il naturel si l'on pense que $y$ est de la forme $C e^{-kt}$ ?
2. Déterminer la droite de régression de $z$ en $t$.
3. En déduire des valeurs de $C$ et de $k$. Au bout de combien de temps la concentration est-elle divisée par $2$ ?
4. Cette méthode rend-elle minimale la somme des carrés des écarts $y_i - C e^{-k t_i}$ ?

La réponse attendue est la pente de la droite de la question 2.
""",
        "hints": [
            r"Si $y = C e^{-kt}$, que vaut $\ln y$ en fonction de $t$ ?",
            r"Commencer par les moyennes $\overline{t}$ et $\overline{z}$, puis les écarts à ces moyennes.",
        ],
        "final_answer": "-0.68",
        "difficulty": 2,
        "primary_level": "BCPST1",
        "levels": ["BCPST1", "ECG2", "L1"],
        "topics": ["statistique-descriptive", "fonctions-usuelles"],
    },
    {
        "title": "Pourquoi la droite de régression est celle des moindres carrés",
        "statement": r"""
Soient $(x_1, \dots, x_n)$ et $(y_1, \dots, y_n)$ deux séries statistiques, avec $s_x^2 \neq 0$. Pour $(a, b) \in \R^2$, on pose

$$S(a, b) = \frac{1}{n} \sum_{i=1}^{n} (y_i - a x_i - b)^2.$$

1. En considérant la série $(y_i - a x_i)$, montrer que $S(a, b) = (\overline{y} - a\overline{x} - b)^2 + s_y^2 - 2a s_{xy} + a^2 s_x^2$.
2. En déduire que

$$S(a, b) = (\overline{y} - a\overline{x} - b)^2 + s_x^2 \left( a - \frac{s_{xy}}{s_x^2} \right)^2 + s_y^2 \left( 1 - r_{xy}^2 \right),$$

où $r_{xy}$ est le coefficient de corrélation, et où l'on suppose $s_y^2 \neq 0$.
3. Pour quel couple $(a, b)$ la quantité $S(a, b)$ est-elle minimale ? Quel est ce minimum ?
4. Que mesure le nombre $r_{xy}^2$ ?
""",
        "hints": [
            r"Quelle est la moyenne de la série $(y_i - a x_i)$ ? Et sa variance ?",
            r"Pour la question 2, mettre un trinôme en $a$ sous forme canonique.",
        ],
        "difficulty": 3,
        "primary_level": "BCPST1",
        "levels": ["BCPST1", "ECG2", "L1"],
        "topics": ["statistique-descriptive"],
    },
]
