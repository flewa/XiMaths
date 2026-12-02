"""Huitième lot : licence 3, avec quelques passerelles vers la MP.

Groupes, anneaux et corps finis, topologie des espaces métriques et des espaces de
fonctions, intégrale de Lebesgue, réduction, équations différentielles non linéaires,
marches aléatoires et lois à densité. Chaque réponse finale a été recalculée
indépendamment (SymPy).
"""

EXERCISES = [
    # ------------------------------------------------------------------ groupes
    {
        "title": r"Le centre d'un $p$-groupe n'est pas trivial",
        "statement": (
            r"Soit $p$ un nombre premier et $G$ un groupe fini d'ordre $p^n$, avec $n \geq 1$. On note $Z(G)$ son centre."
            "\n\n"
            r"1. Faire agir $G$ sur lui-même par conjugaison et écrire l'équation aux classes : $\displaystyle |G| = |Z(G)| + \sum_{i=1}^{r} [G : C(x_i)]$, où les $x_i$ représentent les classes de conjugaison non réduites à un élément et $C(x_i)$ est le centralisateur de $x_i$."
            "\n"
            r"2. En déduire que $p$ divise $|Z(G)|$, donc que $Z(G) \neq \{e\}$."
            "\n"
            r"3. Montrer que si $G / Z(G)$ est cyclique, alors $G$ est abélien. En déduire que tout groupe d'ordre $p^2$ est abélien."
        ),
        "hints": [
            r"La classe de conjugaison de $x$ a $[G : C(x)]$ éléments, et elle est réduite à $\{x\}$ si et seulement si $x \in Z(G)$.",
            r"Pour 2, chaque indice $[G : C(x_i)]$ est une puissance de $p$ différente de $1$.",
            r"Pour 3, si $gZ(G)$ engendre $G/Z(G)$, tout élément s'écrit $g^k z$ avec $z \in Z(G)$ ; deux tels éléments commutent.",
        ],
        "difficulty": 3,
        "primary_level": "L3",
        "levels": ["L3", "M1"],
        "topics": ["algebre", "groupes-anneaux"],
    },
    {
        "title": "Formule de Burnside : compter les colliers",
        "statement": (
            r"Soit $G$ un groupe fini qui agit sur un ensemble fini $X$. Pour $g \in G$, on note $\operatorname{Fix}(g) = \{x \in X : g \cdot x = x\}$."
            "\n\n"
            r"1. En comptant de deux façons les couples $(g, x)$ tels que $g \cdot x = x$, montrer que le nombre d'orbites est $\displaystyle \frac{1}{|G|} \sum_{g \in G} |\operatorname{Fix}(g)|$."
            "\n"
            r"2. On forme des colliers de $6$ perles, chacune noire ou blanche. Deux colliers qui se déduisent l'un de l'autre par une rotation sont considérés comme identiques. Combien y a-t-il de colliers différents ?"
        ),
        "hints": [
            r"Pour 1, $\displaystyle \sum_{x \in X} |\operatorname{Stab}(x)| = \sum_{x \in X} \frac{|G|}{|\operatorname{Orb}(x)|}$, et chaque orbite contribue pour $|G|$.",
            r"Pour 2, le groupe $\Z/6\Z$ agit sur les $2^6$ coloriages. La rotation de $k$ crans fixe $2^{\operatorname{pgcd}(k, 6)}$ coloriages.",
        ],
        "final_answer": "14",
        "difficulty": 3,
        "primary_level": "L3",
        "levels": ["L3", "M1"],
        "topics": ["algebre", "groupes-anneaux", "denombrement"],
    },
    {
        "title": r"Les sous-groupes du groupe symétrique $\mathfrak{S}_3$",
        "statement": (
            r"1. Lister les éléments de $\mathfrak{S}_3$ et leurs ordres. Montrer que $\mathfrak{S}_3$ n'est pas commutatif."
            "\n"
            r"2. Déterminer tous les sous-groupes de $\mathfrak{S}_3$. Combien y en a-t-il ?"
            "\n"
            r"3. Lesquels sont distingués ?"
        ),
        "hints": [
            r"Par le théorème de Lagrange, un sous-groupe a pour ordre $1$, $2$, $3$ ou $6$.",
            r"Un groupe d'ordre $2$ ou $3$ est cyclique, engendré par un élément de cet ordre.",
            r"Pour 3, conjuguer une transposition par une autre transposition.",
        ],
        "final_answer": "6",
        "difficulty": 1,
        "primary_level": "L2",
        "levels": ["L2", "L3", "MPSI", "MP2I", "MP", "MPI"],
        "topics": ["algebre", "groupes-anneaux"],
    },
    {
        "title": r"$(\Z/8\Z)^\times$ n'est pas cyclique, $(\Z/9\Z)^\times$ l'est",
        "statement": (
            r"1. Déterminer les éléments inversibles de $\Z/8\Z$ et leurs ordres. Le groupe $(\Z/8\Z)^\times$ est-il cyclique ?"
            "\n"
            r"2. Déterminer l'ordre de $\overline{2}$ dans le groupe $(\Z/9\Z)^\times$. Ce groupe est-il cyclique ?"
        ),
        "hints": [
            r"$\overline{k}$ est inversible dans $\Z/n\Z$ si et seulement si $\operatorname{pgcd}(k, n) = 1$.",
            r"Dans $\Z/8\Z$, $3^2$, $5^2$ et $7^2$ valent tous $\overline{1}$.",
            r"$(\Z/9\Z)^\times$ a $\varphi(9) = 6$ éléments : calculer les puissances successives de $2$ modulo $9$.",
        ],
        "final_answer": "6",
        "difficulty": 2,
        "primary_level": "L3",
        "levels": ["L2", "L3", "MP", "MPI"],
        "topics": ["algebre", "groupes-anneaux", "arithmetique", "congruences"],
    },
    {
        "title": "Théorème de Cauchy pour les groupes finis, par la preuve de McKay",
        "statement": (
            r"Soit $G$ un groupe fini et $p$ un nombre premier qui divise $|G|$. On pose $X = \{(g_1, \dots, g_p) \in G^p : g_1 g_2 \cdots g_p = e\}$."
            "\n\n"
            r"1. Montrer que $|X| = |G|^{p-1}$."
            "\n"
            r"2. Montrer que si $(g_1, \dots, g_p) \in X$, alors $(g_2, \dots, g_p, g_1) \in X$. En déduire une action de $\Z/p\Z$ sur $X$ par permutation circulaire."
            "\n"
            r"3. Montrer que les orbites ont $1$ ou $p$ éléments, et que le nombre de points fixes est divisible par $p$."
            "\n"
            r"4. En déduire que $G$ contient un élément d'ordre $p$."
        ),
        "hints": [
            r"Pour 1, $g_1, \dots, g_{p-1}$ se choisissent librement et déterminent $g_p$.",
            r"Pour 2, $g_2 \cdots g_p = g_1^{-1}$.",
            r"Pour 3, le cardinal d'une orbite divise $p$. Les points fixes sont les $(g, \dots, g)$ avec $g^p = e$ ; il y en a au moins un, $(e, \dots, e)$.",
        ],
        "difficulty": 4,
        "primary_level": "L3",
        "levels": ["L3", "M1"],
        "topics": ["algebre", "groupes-anneaux"],
    },
    {
        "title": r"Le groupe alterné $\mathfrak{A}_n$ est engendré par les 3-cycles",
        "statement": (
            r"Soit $n \geq 3$."
            "\n\n"
            r"1. Montrer que tout 3-cycle appartient à $\mathfrak{A}_n$."
            "\n"
            r"2. Soit $a, b, c, d$ des éléments distincts de $\{1, \dots, n\}$. Vérifier que $(a \ b)(a \ c) = (a \ c \ b)$ et que $(a \ b)(c \ d) = (a \ b \ c)(b \ c \ d)$."
            "\n"
            r"3. En déduire que $\mathfrak{A}_n$ est engendré par les 3-cycles."
        ),
        "hints": [
            r"Un 3-cycle est le produit de deux transpositions.",
            r"Pour 2, calculer l'image de chaque élément, en appliquant d'abord la permutation de droite.",
            r"Pour 3, tout élément de $\mathfrak{A}_n$ est un produit d'un nombre pair de transpositions : les regrouper deux par deux.",
        ],
        "difficulty": 2,
        "primary_level": "L3",
        "levels": ["L2", "L3", "MPSI", "MP2I", "MP", "MPI"],
        "topics": ["algebre", "groupes-anneaux"],
    },
    # ------------------------------------------------------------------ anneaux et corps
    {
        "title": r"L'anneau $\Z[i]$ des entiers de Gauss est euclidien",
        "statement": (
            r"On note $\Z[i] = \{a + ib : a, b \in \Z\}$ et $N(z) = |z|^2$ pour $z \in \Z[i]$."
            "\n\n"
            r"1. Montrer que $\Z[i]$ est un sous-anneau de $\C$ et que $N(zw) = N(z) N(w)$. Combien $\Z[i]$ a-t-il d'éléments inversibles ?"
            "\n"
            r"2. Soit $z, w \in \Z[i]$ avec $w \neq 0$. Montrer qu'il existe $q, r \in \Z[i]$ tels que $z = qw + r$ et $N(r) < N(w)$."
            "\n"
            r"3. En déduire que tout idéal de $\Z[i]$ est principal."
            "\n"
            r"4. Factoriser $5$ dans $\Z[i]$."
        ),
        "hints": [
            r"Pour 1, si $zz' = 1$, alors $N(z) N(z') = 1$ avec des entiers naturels : $N(z) = 1$.",
            r"Pour 2, choisir $q$ le plus proche de $\dfrac{z}{w}$ dans le réseau $\Z[i]$ : $\left|\dfrac{z}{w} - q\right|^2 \leq \dfrac{1}{4} + \dfrac{1}{4}$.",
            r"Pour 3, dans un idéal non nul, prendre un élément non nul de norme minimale.",
        ],
        "final_answer": "4",
        "difficulty": 3,
        "primary_level": "L3",
        "levels": ["L3", "M1"],
        "topics": ["algebre", "groupes-anneaux"],
    },
    {
        "title": "Le corps à quatre éléments et les polynômes irréductibles sur le corps à deux éléments",
        "statement": (
            r"On note $\mathbb{F}_2 = \Z/2\Z$."
            "\n\n"
            r"1. Montrer que $X^2 + X + 1$ est le seul polynôme unitaire irréductible de degré $2$ sur $\mathbb{F}_2$."
            "\n"
            r"2. Montrer que $K = \mathbb{F}_2[X] / (X^2 + X + 1)$ est un corps à $4$ éléments. On note $\alpha$ la classe de $X$ : écrire la table de multiplication de $K$, et vérifier que $K^\times$ est cyclique engendré par $\alpha$."
            "\n"
            r"3. Combien y a-t-il de polynômes unitaires irréductibles de degré $3$ sur $\mathbb{F}_2$ ?"
        ),
        "hints": [
            r"Un polynôme de degré $2$ ou $3$ est irréductible si et seulement s'il n'a pas de racine.",
            r"Pour 2, le quotient de $\K[X]$ par l'idéal engendré par un polynôme irréductible est un corps ; ses éléments sont les classes de $0$, $1$, $X$, $X + 1$. On a $\alpha^2 = \alpha + 1$.",
            r"Pour 3, un polynôme $X^3 + aX^2 + bX + c$ sans racine a $c = 1$ et $1 + a + b + c = 1$.",
        ],
        "final_answer": "2",
        "difficulty": 2,
        "primary_level": "L3",
        "levels": ["L3", "M1"],
        "topics": ["algebre", "polynomes", "groupes-anneaux"],
    },
    {
        "title": "Critère d'Eisenstein et polynômes cyclotomiques d'indice premier",
        "statement": (
            r"1. (Critère d'Eisenstein) Soit $P = a_n X^n + \dots + a_0 \in \Z[X]$ et $p$ un nombre premier tel que $p \nmid a_n$, $p \mid a_k$ pour $0 \leq k < n$, et $p^2 \nmid a_0$. On admet le lemme de Gauss : si $P$ est réductible dans $\Q[X]$, il est le produit de deux polynômes de $\Z[X]$ de degrés au moins $1$. Montrer que $P$ est irréductible dans $\Q[X]$."
            "\n"
            r"2. Soit $p$ premier et $\Phi_p = X^{p-1} + X^{p-2} + \dots + X + 1$. Montrer que $\displaystyle \Phi_p(X + 1) = \sum_{k=1}^{p} \binom{p}{k} X^{k-1}$."
            "\n"
            r"3. En déduire que $\Phi_p$ est irréductible dans $\Q[X]$."
        ),
        "hints": [
            r"Pour 1, écrire $P = QR$ dans $\Z[X]$ et réduire modulo $p$ : $\overline{a_n} X^n = \overline{Q} \, \overline{R}$ dans $(\Z/p\Z)[X]$, donc $\overline{Q}$ et $\overline{R}$ sont des monômes.",
            r"Les coefficients constants de $Q$ et $R$ sont alors tous deux divisibles par $p$, donc $p^2 \mid a_0$.",
            r"Pour 2, $\Phi_p(X) = \dfrac{X^p - 1}{X - 1}$. Pour 3, $p$ divise $\dbinom{p}{k}$ pour $1 \leq k \leq p - 1$.",
        ],
        "difficulty": 3,
        "primary_level": "L3",
        "levels": ["L3", "M1"],
        "topics": ["algebre", "polynomes"],
    },
    # ------------------------------------------------------------------ analyse complexe
    {
        "title": r"Intégrale de $1/(2 + \cos\theta)$ sur $[0, 2\pi]$ par les résidus",
        "statement": (
            r"On veut calculer $\displaystyle I = \int_0^{2\pi} \frac{\mathrm{d}\theta}{2 + \cos \theta}$."
            "\n\n"
            r"1. En posant $z = e^{i\theta}$, écrire $I$ comme l'intégrale d'une fraction rationnelle sur le cercle unité, parcouru une fois dans le sens direct."
            "\n"
            r"2. Calculer $I$ par le théorème des résidus."
        ),
        "hints": [
            r"$\cos \theta = \dfrac{1}{2}\left(z + \dfrac{1}{z}\right)$ et $\mathrm{d}\theta = \dfrac{\mathrm{d}z}{iz}$, d'où $I = \displaystyle \oint \frac{2 \, \mathrm{d}z}{i(z^2 + 4z + 1)}$.",
            r"Les pôles sont $-2 \pm \sqrt{3}$ ; seul $-2 + \sqrt{3}$ est dans le disque unité.",
        ],
        "final_answer": "2*pi/sqrt(3)",
        "difficulty": 2,
        "primary_level": "L3",
        "levels": ["L3", "M1"],
        "topics": ["analyse", "calcul-integral"],
    },
    # ------------------------------------------------------------------ topologie
    {
        "title": r"Théorème du point fixe de Banach et équation $\cos x = x$",
        "statement": (
            r"Soit $(E, d)$ un espace métrique complet et $f : E \to E$ une application $k$-lipschitzienne avec $0 \leq k < 1$."
            "\n\n"
            r"1. Soit $x_0 \in E$ et $x_{n+1} = f(x_n)$. Montrer que $d(x_{n+1}, x_n) \leq k^n d(x_1, x_0)$, puis que $(x_n)$ est de Cauchy."
            "\n"
            r"2. En déduire que $f$ a un unique point fixe $a$, et que $d(x_n, a) \leq \dfrac{k^n}{1 - k} d(x_1, x_0)$."
            "\n"
            r"3. Montrer que l'équation $\cos x = x$ a une unique solution dans $[0, 1]$, et que la suite $x_{n+1} = \cos x_n$ y converge pour tout $x_0 \in [0, 1]$."
        ),
        "hints": [
            r"Pour $p > n$, $d(x_p, x_n) \leq \displaystyle \sum_{j=n}^{p-1} k^j d(x_1, x_0) \leq \frac{k^n}{1 - k} d(x_1, x_0)$.",
            r"La limite est un point fixe par continuité de $f$ ; deux points fixes $a, b$ vérifient $d(a, b) \leq k \, d(a, b)$.",
            r"Pour 3, $\cos$ envoie $[0, 1]$ dans $[\cos 1, 1] \subset [0, 1]$, et $|\cos'| \leq \sin 1 < 1$ sur $[0, 1]$.",
        ],
        "difficulty": 2,
        "primary_level": "L3",
        "levels": ["L3", "MP", "MPI"],
        "topics": ["topologie", "espaces-metriques"],
    },
    {
        "title": r"L'espace des fonctions continues sur $[0, 1]$ est complet pour la norme uniforme",
        "statement": (
            r"On note $E = \mathcal{C}([0, 1], \R)$, muni de $\|f\|_\infty = \sup_{[0, 1]} |f|$. Soit $(f_n)$ une suite de Cauchy de $E$."
            "\n\n"
            r"1. Montrer que, pour tout $x \in [0, 1]$, la suite $(f_n(x))$ converge. On note $f(x)$ sa limite."
            "\n"
            r"2. Montrer que $(f_n)$ converge uniformément vers $f$ sur $[0, 1]$."
            "\n"
            r"3. En déduire que $f$ est continue, et que $(E, \|\cdot\|_\infty)$ est complet."
        ),
        "hints": [
            r"Pour 1, $|f_n(x) - f_m(x)| \leq \|f_n - f_m\|_\infty$ et $\R$ est complet.",
            r"Pour 2, fixer $\varepsilon$ et $N$ tels que $|f_n(x) - f_m(x)| \leq \varepsilon$ pour $n, m \geq N$ et tout $x$, puis faire tendre $m$ vers $+\infty$.",
            r"Une limite uniforme de fonctions continues est continue.",
        ],
        "difficulty": 2,
        "primary_level": "L3",
        "levels": ["L3", "MP", "MPI"],
        "topics": ["topologie", "espaces-vectoriels-normes"],
    },
    {
        "title": r"L'espace des fonctions continues sur $[0, 1]$ n'est pas complet pour la norme $\|\cdot\|_1$",
        "statement": (
            r"On munit $E = \mathcal{C}([0, 1], \R)$ de la norme $\|f\|_1 = \displaystyle \int_0^1 |f(t)| \, \mathrm{d}t$. Pour $n \geq 3$, soit $f_n$ la fonction nulle sur $\left[0, \dfrac{1}{2} - \dfrac{1}{n}\right]$, égale à $1$ sur $\left[\dfrac{1}{2}, 1\right]$ et affine entre les deux."
            "\n\n"
            r"1. Montrer que $(f_n)$ est une suite de Cauchy pour $\|\cdot\|_1$."
            "\n"
            r"2. Montrer que $(f_n)$ ne converge vers aucun élément de $E$ pour $\|\cdot\|_1$."
            "\n"
            r"3. Que peut-on en déduire sur les normes $\|\cdot\|_1$ et $\|\cdot\|_\infty$ sur $E$ ?"
        ),
        "hints": [
            r"Pour $m \geq n$, $f_m - f_n$ est nulle hors de $\left[\dfrac{1}{2} - \dfrac{1}{n}, \dfrac{1}{2}\right]$ et bornée par $1$ : $\|f_m - f_n\|_1 \leq \dfrac{1}{n}$.",
            r"Si $\|f_n - f\|_1 \to 0$ avec $f$ continue, alors $\displaystyle \int_0^{1/2 - \varepsilon} |f| = 0$ et $\displaystyle \int_{1/2}^1 |f - 1| = 0$ pour tout $\varepsilon > 0$.",
            r"Pour 3, comparer avec l'exercice où $E$ est complet pour $\|\cdot\|_\infty$.",
        ],
        "difficulty": 3,
        "primary_level": "L3",
        "levels": ["L3", "MP", "MPI"],
        "topics": ["topologie", "espaces-vectoriels-normes"],
    },
    {
        "title": r"Un ouvert connexe de $\R^n$ est connexe par arcs",
        "statement": (
            r"Soit $U$ un ouvert connexe non vide de $\R^n$ et $a \in U$. On note $A$ l'ensemble des points de $U$ que l'on peut relier à $a$ par un chemin continu contenu dans $U$."
            "\n\n"
            r"1. Montrer que $A$ est un ouvert de $\R^n$."
            "\n"
            r"2. Montrer que $U \setminus A$ est un ouvert de $\R^n$."
            "\n"
            r"3. En déduire que $U$ est connexe par arcs."
        ),
        "hints": [
            r"Une boule est convexe : tout point d'une boule incluse dans $U$ se relie à son centre par un segment.",
            r"Si $x \in U$ et $B(x, r) \subset U$, les points de la boule sont tous dans $A$ ou tous hors de $A$.",
            r"$U = A \cup (U \setminus A)$ est une partition en deux ouverts, avec $a \in A$.",
        ],
        "difficulty": 2,
        "primary_level": "L3",
        "levels": ["L3", "M1"],
        "topics": ["topologie", "espaces-metriques"],
    },
    # ------------------------------------------------------------------ intégration
    {
        "title": r"$\int_0^{+\infty} \frac{x}{e^x - 1} \, dx = \frac{\pi^2}{6}$ par intégration terme à terme",
        "statement": (
            r"1. Montrer que, pour $x > 0$, $\displaystyle \frac{x}{e^x - 1} = \sum_{n=1}^{+\infty} x e^{-nx}$."
            "\n"
            r"2. En justifiant l'échange de la somme et de l'intégrale, montrer que $\displaystyle \int_0^{+\infty} \frac{x}{e^x - 1} \, \mathrm{d}x = \sum_{n=1}^{+\infty} \frac{1}{n^2}$."
            "\n"
            r"3. En admettant que $\displaystyle \sum_{n \geq 1} \frac{1}{n^2} = \frac{\pi^2}{6}$, donner la valeur de l'intégrale."
        ),
        "hints": [
            r"Pour 1, une série géométrique de raison $e^{-x} \in \, ]0, 1[$.",
            r"Pour 2, les fonctions $x \mapsto x e^{-nx}$ sont positives : le théorème de convergence monotone (ou d'intégration terme à terme pour une série de fonctions positives) s'applique.",
            r"$\displaystyle \int_0^{+\infty} x e^{-nx} \, \mathrm{d}x = \frac{1}{n^2}$ par intégration par parties.",
        ],
        "final_answer": "pi^2/6",
        "difficulty": 2,
        "primary_level": "L3",
        "levels": ["L3", "MP", "MPI", "PSI"],
        "topics": ["analyse", "integration-lebesgue"],
    },
    {
        "title": r"Limite de $\int_0^1 \frac{n x^{n-1}}{1 + x} \, dx$",
        "statement": (
            r"Pour $n \geq 1$, on pose $\displaystyle I_n = \int_0^1 \frac{n x^{n-1}}{1 + x} \, \mathrm{d}x$."
            "\n\n"
            r"1. Vérifier que l'intégrande tend vers $0$ en tout point de $[0, 1[$. Peut-on appliquer directement le théorème de convergence dominée ?"
            "\n"
            r"2. Par une intégration par parties, montrer que $\displaystyle I_n = \frac{1}{2} + \int_0^1 \frac{x^n}{(1 + x)^2} \, \mathrm{d}x$."
            "\n"
            r"3. En déduire la limite de $(I_n)$."
        ),
        "hints": [
            r"Pour 1, $\displaystyle \int_0^1 n x^{n-1} \, \mathrm{d}x = 1$ pour tout $n$ : la masse se concentre près de $1$, et aucune fonction intégrable ne domine les $n x^{n-1}$.",
            r"Pour 2, dériver $\dfrac{1}{1 + x}$ et intégrer $n x^{n-1}$ en $x^n$.",
            r"Pour 3, $0 \leq \displaystyle \int_0^1 \frac{x^n}{(1 + x)^2} \, \mathrm{d}x \leq \frac{1}{n + 1}$.",
        ],
        "final_answer": "1/2",
        "difficulty": 2,
        "primary_level": "L3",
        "levels": ["L2", "L3", "MP", "MPI", "PSI"],
        "topics": ["analyse", "integration-lebesgue"],
    },
    {
        "title": r"Le théorème de Fubini en défaut pour $\frac{x^2 - y^2}{(x^2 + y^2)^2}$ sur $[0, 1]^2$",
        "statement": (
            r"Pour $(x, y) \in \, ]0, 1]^2$, on pose $f(x, y) = \dfrac{x^2 - y^2}{(x^2 + y^2)^2}$."
            "\n\n"
            r"1. Pour $x \in \, ]0, 1]$ fixé, calculer $\displaystyle \int_0^1 f(x, y) \, \mathrm{d}y$, puis $\displaystyle \int_0^1 \left(\int_0^1 f(x, y) \, \mathrm{d}y\right) \mathrm{d}x$."
            "\n"
            r"2. En déduire, sans nouveau calcul, $\displaystyle \int_0^1 \left(\int_0^1 f(x, y) \, \mathrm{d}x\right) \mathrm{d}y$."
            "\n"
            r"3. Pourquoi cela ne contredit-il pas le théorème de Fubini ? Montrer que $f$ n'est pas intégrable sur $]0, 1]^2$."
        ),
        "hints": [
            r"$\dfrac{\partial}{\partial y}\left(\dfrac{y}{x^2 + y^2}\right) = \dfrac{x^2 - y^2}{(x^2 + y^2)^2}$.",
            r"$f(y, x) = -f(x, y)$.",
            r"Pour 3, le théorème de Fubini demande $\displaystyle \iint |f| < +\infty$ ; en coordonnées polaires, $|f| = \dfrac{|\cos 2\theta|}{r^2}$ et $\displaystyle \int_0 \frac{r \, \mathrm{d}r}{r^2}$ diverge.",
        ],
        "final_answer": "pi/4",
        "difficulty": 3,
        "primary_level": "L3",
        "levels": ["L3", "M1"],
        "topics": ["analyse", "integration-lebesgue"],
    },
    {
        "title": r"Borel-Cantelli : presque aucun réel n'est approché à $1/q^3$ près par une infinité de rationnels",
        "statement": (
            r"On note $\lambda$ la mesure de Lebesgue. Pour $q \geq 1$, soit $A_q$ l'ensemble des $x \in [0, 1]$ pour lesquels il existe un entier $p$ tel que $\left|x - \dfrac{p}{q}\right| < \dfrac{1}{q^3}$."
            "\n\n"
            r"1. Montrer que $\lambda(A_q) \leq \dfrac{2(q + 1)}{q^3}$."
            "\n"
            r"2. (Lemme de Borel-Cantelli) Soit $(B_q)$ des parties mesurables telles que $\sum \lambda(B_q) < +\infty$. Montrer que l'ensemble des $x$ qui appartiennent à une infinité de $B_q$ est de mesure nulle."
            "\n"
            r"3. En déduire que, pour presque tout $x \in [0, 1]$, il n'y a qu'un nombre fini d'entiers $q \geq 1$ pour lesquels l'inégalité $\left|x - \dfrac{p}{q}\right| < \dfrac{1}{q^3}$ a une solution $p \in \Z$."
        ),
        "hints": [
            r"Pour 1, seuls les entiers $p \in \{0, \dots, q\}$ peuvent convenir, et chacun fournit un intervalle de longueur au plus $\dfrac{2}{q^3}$.",
            r"Pour 2, l'ensemble considéré est $\displaystyle \bigcap_{N \geq 1} \bigcup_{q \geq N} B_q$, de mesure au plus $\displaystyle \sum_{q \geq N} \lambda(B_q)$ pour tout $N$.",
        ],
        "difficulty": 3,
        "primary_level": "L3",
        "levels": ["L3", "M1"],
        "topics": ["analyse", "integration-lebesgue"],
    },
    # ------------------------------------------------------------------ réduction
    {
        "title": r"Classes de similitude des matrices nilpotentes $4 \times 4$",
        "statement": (
            r"On admet le théorème de réduction de Jordan des nilpotents : toute matrice nilpotente $N \in \mathcal{M}_n(\K)$ est semblable à une matrice diagonale par blocs dont les blocs sont des blocs de Jordan $J_k$ (taille $k$, des $1$ juste au-dessus de la diagonale, des $0$ ailleurs)."
            "\n\n"
            r"1. Montrer que $\dim \operatorname{Ker} J_k^j = \min(j, k)$."
            "\n"
            r"2. En déduire que le nombre de blocs de taille au moins $j$ est $\dim \operatorname{Ker} N^j - \dim \operatorname{Ker} N^{j-1}$, et donc que les tailles des blocs ne dépendent que de $N$."
            "\n"
            r"3. Combien y a-t-il de classes de similitude de matrices nilpotentes dans $\mathcal{M}_4(\K)$ ?"
        ),
        "hints": [
            r"$J_k$ envoie le $i$-ième vecteur de base sur le $(i - 1)$-ième et le premier sur $0$ : $J_k^j$ tue les $\min(j, k)$ premiers vecteurs.",
            r"Le noyau d'une matrice diagonale par blocs est la somme des noyaux des blocs.",
            r"Pour 3, les classes correspondent aux façons d'écrire $4$ comme somme d'entiers strictement positifs, sans tenir compte de l'ordre.",
        ],
        "final_answer": "5",
        "difficulty": 3,
        "primary_level": "L3",
        "levels": ["L3", "M1"],
        "topics": ["algebre-lineaire", "reduction"],
    },
    {
        "title": "Exponentielle de matrice : déterminant et trace",
        "statement": (
            r"Pour $A \in \mathcal{M}_n(\C)$, on note $\displaystyle e^A = \sum_{k=0}^{+\infty} \frac{A^k}{k!}$."
            "\n\n"
            r"1. Si $T$ est triangulaire supérieure, montrer que $e^T$ est triangulaire supérieure, de coefficients diagonaux $e^{t_{ii}}$."
            "\n"
            r"2. Montrer que $e^{PTP^{-1}} = P e^T P^{-1}$ pour toute matrice inversible $P$."
            "\n"
            r"3. En déduire que $\det\left(e^A\right) = e^{\operatorname{tr} A}$, et que $e^A$ est toujours inversible."
            "\n"
            r"4. Calculer $\det\left(e^A\right)$ pour $A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$."
        ),
        "hints": [
            r"Les puissances d'une matrice triangulaire supérieure sont triangulaires supérieures, de diagonale $(t_{ii}^k)$.",
            r"$(PTP^{-1})^k = P T^k P^{-1}$, et l'application $M \mapsto PMP^{-1}$ est linéaire et continue.",
            r"Toute matrice complexe est trigonalisable.",
        ],
        "final_answer": "exp(5)",
        "difficulty": 2,
        "primary_level": "L3",
        "levels": ["L3", "MP", "MPI"],
        "topics": ["algebre-lineaire", "reduction"],
    },
    # ------------------------------------------------------------------ équations différentielles
    {
        "title": r"Solution maximale de $y' = y^2$, $y(0) = 1$ : explosion en temps fini",
        "statement": (
            r"On considère le problème de Cauchy $y' = y^2$, $y(0) = 1$."
            "\n\n"
            r"1. Justifier qu'il a une unique solution maximale $y$, définie sur un intervalle ouvert $I$ contenant $0$."
            "\n"
            r"2. Montrer que $y$ ne s'annule pas sur $I$, puis déterminer $y$ et $I$."
            "\n"
            r"3. En quel temps $T > 0$ la solution explose-t-elle ?"
        ),
        "hints": [
            r"$(t, y) \mapsto y^2$ est de classe $\mathcal{C}^1$ : appliquer le théorème de Cauchy-Lipschitz.",
            r"Si $y$ s'annulait en un point, elle coïnciderait avec la solution nulle par unicité, ce qui contredit $y(0) = 1$.",
            r"Sur $I$, $\left(-\dfrac{1}{y}\right)' = 1$, d'où $y(t) = \dfrac{1}{1 - t}$.",
        ],
        "final_answer": "1",
        "difficulty": 2,
        "primary_level": "L3",
        "levels": ["L2", "L3"],
        "topics": ["analyse", "equations-differentielles"],
    },
    {
        "title": "Lemme de Grönwall et unicité des solutions",
        "statement": (
            r"1. Soit $\varphi : [0, T] \to \R_+$ continue, et $a, b \geq 0$ tels que $\displaystyle \varphi(t) \leq a + b \int_0^t \varphi(s) \, \mathrm{d}s$ pour tout $t \in [0, T]$. Montrer que $\varphi(t) \leq a e^{bt}$ pour tout $t \in [0, T]$."
            "\n"
            r"2. Soit $f : [0, T] \times \R \to \R$ continue et $L$-lipschitzienne en sa seconde variable. Montrer que deux solutions de $y' = f(t, y)$ sur $[0, T]$ qui ont la même valeur en $0$ sont égales."
        ),
        "hints": [
            r"Poser $\psi(t) = a + b \displaystyle \int_0^t \varphi(s) \, \mathrm{d}s$ : $\psi' = b\varphi \leq b\psi$, donc $t \mapsto \psi(t) e^{-bt}$ est décroissante.",
            r"Pour 2, appliquer 1 à $\varphi = |y - z|$ avec $a = 0$ et $b = L$, à partir de $\displaystyle y(t) - z(t) = \int_0^t \big(f(s, y(s)) - f(s, z(s))\big) \, \mathrm{d}s$.",
        ],
        "difficulty": 3,
        "primary_level": "L3",
        "levels": ["L3", "M1"],
        "topics": ["analyse", "equations-differentielles"],
    },
    # ------------------------------------------------------------------ probabilités
    {
        "title": r"Marche aléatoire simple sur $\Z$ : les retours en 0",
        "statement": (
            r"Soit $(X_k)$ des variables indépendantes valant $1$ ou $-1$ avec probabilité $\dfrac{1}{2}$, et $S_n = X_1 + \dots + X_n$, avec $S_0 = 0$."
            "\n\n"
            r"1. Montrer que $P(S_{2n} = 0) = \dbinom{2n}{n} \dfrac{1}{4^n}$, et calculer $P(S_4 = 0)$."
            "\n"
            r"2. À l'aide de la formule de Stirling, montrer que $P(S_{2n} = 0) \sim \dfrac{1}{\sqrt{\pi n}}$."
            "\n"
            r"3. En déduire que le nombre moyen de passages en $0$, $\displaystyle E\left(\sum_{n \geq 0} \mathbf{1}_{\{S_{2n} = 0\}}\right)$, est infini."
        ),
        "hints": [
            r"$S_{2n} = 0$ si et seulement si exactement $n$ des $2n$ pas valent $+1$.",
            r"$n! \sim \sqrt{2\pi n} \left(\dfrac{n}{e}\right)^n$, donc $\dbinom{2n}{n} \sim \dfrac{4^n}{\sqrt{\pi n}}$.",
            r"Pour 3, échanger espérance et somme (termes positifs) et comparer à la série de Riemann $\sum \dfrac{1}{\sqrt{n}}$.",
        ],
        "final_answer": "3/8",
        "difficulty": 2,
        "primary_level": "L3",
        "levels": ["L3", "MP", "MPI"],
        "topics": ["probabilites", "marches-aleatoires"],
    },
    {
        "title": r"Marche aléatoire biaisée sur $\Z$ : nombre moyen de passages en 0",
        "statement": (
            r"Soit $p \in \, ]0, 1[$ avec $p \neq \dfrac{1}{2}$, et $q = 1 - p$. Soit $(X_k)$ des variables indépendantes valant $1$ avec probabilité $p$ et $-1$ avec probabilité $q$, et $S_n = X_1 + \dots + X_n$, $S_0 = 0$."
            "\n\n"
            r"1. Montrer que $P(S_{2n} = 0) = \dbinom{2n}{n} (pq)^n \leq (4pq)^n$, et que $4pq < 1$."
            "\n"
            r"2. En déduire, par le lemme de Borel-Cantelli, que presque sûrement la marche ne passe qu'un nombre fini de fois en $0$."
            "\n"
            r"3. Montrer que le nombre moyen de passages en $0$ (le passage au temps $0$ compris) vaut $\dfrac{1}{\sqrt{1 - 4pq}} = \dfrac{1}{|p - q|}$, et donner sa valeur pour $p = \dfrac{2}{3}$."
        ),
        "hints": [
            r"$\dbinom{2n}{n} \leq 4^n$, et $4pq = 1 - (p - q)^2$.",
            r"Pour 3, utiliser le développement $\displaystyle \sum_{n \geq 0} \binom{2n}{n} u^n = \frac{1}{\sqrt{1 - 4u}}$ pour $|u| < \dfrac{1}{4}$.",
        ],
        "final_answer": "3",
        "difficulty": 3,
        "primary_level": "L3",
        "levels": ["L3", "M1"],
        "topics": ["probabilites", "marches-aleatoires"],
    },
    {
        "title": "Loi de Cauchy : pas d'espérance, et une moyenne qui ne se stabilise pas",
        "statement": (
            r"Soit $X$ une variable aléatoire de densité $f(x) = \dfrac{1}{\pi(1 + x^2)}$ sur $\R$."
            "\n\n"
            r"1. Vérifier que $f$ est une densité, et calculer $P(X > 1)$."
            "\n"
            r"2. Montrer que $X$ n'a pas d'espérance."
            "\n"
            r"3. On admet que la fonction caractéristique de $X$ est $t \mapsto e^{-|t|}$. Soit $X_1, \dots, X_n$ indépendantes de même loi que $X$. Montrer que $\dfrac{X_1 + \dots + X_n}{n}$ suit la loi de Cauchy. Pourquoi cela ne contredit-il pas la loi des grands nombres ?"
        ),
        "hints": [
            r"Une primitive de $f$ est $\dfrac{1}{\pi} \arctan$.",
            r"$\dfrac{|x|}{\pi(1 + x^2)} \sim \dfrac{1}{\pi |x|}$ en $\pm\infty$ : la fonction n'est pas intégrable.",
            r"La fonction caractéristique de la moyenne est $\left(e^{-|t|/n}\right)^n$.",
        ],
        "final_answer": "1/4",
        "difficulty": 2,
        "primary_level": "L3",
        "levels": ["L3", "M1"],
        "topics": ["probabilites", "variables-a-densite"],
    },
    {
        "title": "Somme de deux variables exponentielles indépendantes",
        "statement": (
            r"Soit $X$ et $Y$ deux variables aléatoires indépendantes de loi exponentielle de paramètre $1$, et $S = X + Y$."
            "\n\n"
            r"1. Montrer que $S$ a pour densité $t \mapsto t e^{-t}$ sur $[0, +\infty[$."
            "\n"
            r"2. Calculer $P(S \leq 1)$."
            "\n"
            r"3. Calculer $E(S)$ et $V(S)$ de deux façons."
        ),
        "hints": [
            r"La densité de la somme est le produit de convolution $\displaystyle h(t) = \int_{-\infty}^{+\infty} f(x) f(t - x) \, \mathrm{d}x$, avec $f(x) = e^{-x}$ pour $x \geq 0$ et $0$ sinon.",
            r"Pour $t \geq 0$, l'intégrande est non nul seulement pour $0 \leq x \leq t$, et y vaut $e^{-t}$.",
            r"$\displaystyle \int_0^1 t e^{-t} \, \mathrm{d}t$ s'obtient par intégration par parties.",
        ],
        "final_answer": "1 - 2/e",
        "difficulty": 2,
        "primary_level": "L2",
        "levels": ["L2", "L3", "ECG2", "BCPST2"],
        "topics": ["probabilites", "variables-a-densite"],
    },
    {
        "title": "Moments de la loi normale centrée réduite",
        "statement": (
            r"Soit $X$ une variable aléatoire de loi normale $\mathcal{N}(0, 1)$, de densité $\varphi(x) = \dfrac{1}{\sqrt{2\pi}} e^{-x^2/2}$."
            "\n\n"
            r"1. Montrer que $X$ admet des moments de tout ordre, et que ses moments d'ordre impair sont nuls."
            "\n"
            r"2. Par une intégration par parties, montrer que $E\left(X^{2k+2}\right) = (2k + 1) E\left(X^{2k}\right)$ pour tout $k \in \N$."
            "\n"
            r"3. En déduire $E\left(X^{2k}\right) = \dfrac{(2k)!}{2^k k!}$, puis la valeur de $E\left(X^6\right)$."
        ),
        "hints": [
            r"$x^m \varphi(x) = o\left(\dfrac{1}{x^2}\right)$ en $\pm\infty$, et $x \mapsto x^{2k+1} \varphi(x)$ est impaire.",
            r"Écrire $x^{2k+2} \varphi(x) = x^{2k+1} \cdot x\varphi(x)$, avec $x\varphi(x) = -\varphi'(x)$.",
        ],
        "final_answer": "15",
        "difficulty": 2,
        "primary_level": "L2",
        "levels": ["L2", "L3", "ECG2", "BCPST2"],
        "topics": ["probabilites", "variables-a-densite"],
    },
    {
        "title": "La convergence en probabilité n'entraîne pas la convergence presque sûre",
        "statement": (
            r"Soit $(X_n)_{n \geq 1}$ des variables aléatoires indépendantes, $X_n$ suivant la loi de Bernoulli de paramètre $\dfrac{1}{n}$."
            "\n\n"
            r"1. Montrer que $(X_n)$ converge en probabilité vers $0$."
            "\n"
            r"2. (Second lemme de Borel-Cantelli) Soit $(A_n)$ des événements indépendants tels que $\sum P(A_n) = +\infty$. Montrer que presque sûrement une infinité d'entre eux sont réalisés."
            "\n"
            r"3. En déduire que, presque sûrement, $(X_n)$ ne converge pas."
        ),
        "hints": [
            r"Pour $0 < \varepsilon < 1$, $P(|X_n| > \varepsilon) = \dfrac{1}{n}$.",
            r"Pour 2, majorer $\displaystyle P\left(\bigcap_{n=N}^{M} \overline{A_n}\right) = \prod_{n=N}^{M} \big(1 - P(A_n)\big)$ par $\exp\left(-\displaystyle \sum_{n=N}^{M} P(A_n)\right)$.",
            r"Pour 3, presque sûrement $X_n = 1$ pour une infinité de $n$ ; et $\sum P(X_n = 0)$ diverge aussi.",
        ],
        "difficulty": 3,
        "primary_level": "L3",
        "levels": ["L3", "M1"],
        "topics": ["probabilites", "theoremes-limites"],
    },
    # ------------------------------------------------------------------ arithmétique
    {
        "title": r"Indicatrice d'Euler : somme des $\varphi(d)$ sur les diviseurs $d$ de $n$",
        "statement": (
            r"Pour $n \geq 1$, on note $\varphi(n)$ le nombre d'entiers $k \in \{1, \dots, n\}$ premiers avec $n$."
            "\n\n"
            r"1. Pour un diviseur $d$ de $n$, montrer que le nombre d'entiers $k \in \{1, \dots, n\}$ tels que $\operatorname{pgcd}(k, n) = \dfrac{n}{d}$ est $\varphi(d)$."
            "\n"
            r"2. En déduire que $\displaystyle \sum_{d \mid n} \varphi(d) = n$."
            "\n"
            r"3. Calculer $\varphi(p^a)$ pour $p$ premier, puis, en admettant que $\varphi(mn) = \varphi(m)\varphi(n)$ si $m$ et $n$ sont premiers entre eux, calculer $\varphi(1000)$."
        ),
        "hints": [
            r"Pour 1, $\operatorname{pgcd}(k, n) = \dfrac{n}{d}$ si et seulement si $k = \dfrac{n}{d} j$ avec $1 \leq j \leq d$ et $\operatorname{pgcd}(j, d) = 1$.",
            r"Pour 2, classer les entiers de $1$ à $n$ selon leur pgcd avec $n$.",
            r"$\varphi(p^a) = p^a - p^{a-1}$ et $1000 = 2^3 \cdot 5^3$.",
        ],
        "final_answer": "400",
        "difficulty": 2,
        "primary_level": "L2",
        "levels": ["L2", "L3", "MP", "MPI"],
        "topics": ["arithmetique", "divisibilite-pgcd"],
    },
    {
        "title": r"Équation de Pell-Fermat $x^2 - 2y^2 = 1$",
        "statement": (
            r"On cherche les couples d'entiers naturels $(x, y)$ tels que $x^2 - 2y^2 = 1$."
            "\n\n"
            r"1. Vérifier que $(3, 2)$ est solution."
            "\n"
            r"2. Montrer que si $(x, y)$ est solution, alors $(3x + 4y, 2x + 3y)$ l'est aussi. En déduire qu'il y a une infinité de solutions."
            "\n"
            r"3. Donner la plus petite solution $(x, y)$ avec $x > 3$. Que vaut $x$ ?"
        ),
        "hints": [
            r"$(x + y\sqrt{2})(3 + 2\sqrt{2}) = (3x + 4y) + (2x + 3y)\sqrt{2}$, et la norme $x^2 - 2y^2$ est multiplicative.",
            r"Pour 3, on peut vérifier à la main qu'aucun $y \in \{3, \dots, 11\}$ ne convient.",
        ],
        "final_answer": "17",
        "difficulty": 2,
        "primary_level": "L2",
        "levels": ["L1", "L2", "L3", "MPSI", "MP2I"],
        "topics": ["arithmetique", "divisibilite-pgcd"],
    },
    {
        "title": "Le groupe des isométries du carré",
        "statement": (
            r"Soit $C$ un carré du plan euclidien, de centre $O$, et $D_4$ l'ensemble des isométries du plan qui laissent $C$ globalement invariant."
            "\n\n"
            r"1. Montrer que $D_4$ est un groupe, que ses éléments fixent $O$ et permutent les sommets de $C$."
            "\n"
            r"2. Montrer que $D_4$ est formé de $4$ rotations et de $4$ réflexions. Quel est l'ordre de $D_4$ ?"
            "\n"
            r"3. Montrer que $D_4$ n'est pas commutatif, et qu'il s'identifie à un sous-groupe de $\mathfrak{S}_4$."
        ),
        "hints": [
            r"Une isométrie qui conserve $C$ conserve l'ensemble de ses sommets, donc leur isobarycentre $O$.",
            r"Une isométrie affine fixant $O$ est déterminée par l'image de deux sommets consécutifs, qui doivent rester consécutifs.",
            r"Composer, dans les deux ordres, la rotation d'angle $\dfrac{\pi}{2}$ et une réflexion.",
        ],
        "final_answer": "8",
        "difficulty": 2,
        "primary_level": "L2",
        "levels": ["L2", "L3", "MPSI", "MP2I"],
        "topics": ["algebre", "groupes-anneaux", "geometrie", "geometrie-plan-espace"],
    },
]
