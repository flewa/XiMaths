"""Onzième lot : oraux des Mines et de Centrale, algèbre et réduction.

Énoncés seuls : les solutions viennent des membres. Les lots 11, 12 et 13 reprennent un même
recueil de 154 énoncés (l'un d'eux y figure deux fois). Corrigés au passage dans ce lot :

- majoration du produit des nombres premiers : fausse pour $n = 0$, il faut $n \\geq 1$ ;
- somme alternée d'inverses : $p \\geq 1$ ;
- polynômes à valeurs entières : $P(n) - \\lfloor P(n) \\rfloor$ tend vers $0$, pas vers $1$ ;
- Gauss-Lucas : le degré doit être au moins $2$ ;
- $T_{ij}(\\lambda)$ comme commutateur : $n \\geq 2$ ;
- bicommutant : la dernière question suppose le résultat connu pour $f_1$ et $f_2$.
"""

from .oraux import oral

EXERCISES = [
    # ------------------------------------------------------------------ groupes, anneaux, arithmétique
    oral(
        r"Le groupe des polynômes en une matrice nilpotente de terme constant 1", "Mines", 2024, 2, "groupes-anneaux reduction",
        r"""
Soit $N \in \mathcal{M}_n(\C)$ nilpotente. Montrer que

$$G = \{P(N) \mid P \in \C[X] \text{ et } P(0) = 1\}$$

est un sous-groupe de $\mathrm{GL}_n(\C)$.
""",
        r"Un élément de $G$ s'écrit $I_n + M$, où $M$ est un polynôme en $N$ sans terme constant : que dire de $M$ ?",
        r"Si $M^n = 0$, calculer $(I_n + M)\left(I_n - M + M^2 - \cdots + (-1)^{n-1} M^{n-1}\right)$.",
    ),
    oral(
        r"Deux matrices qui engendrent $SL_2(\Z)$", "Centrale", None, 4, "groupes-anneaux calcul-matriciel divisibilite-pgcd",
        r"""
Soit $SL_2(\Z)$ l'ensemble des matrices de $\mathcal{M}_2(\Z)$ de déterminant $1$.

1. Vérifier que $SL_2(\Z)$ est un groupe pour la multiplication matricielle.
2. Montrer que les matrices
   $$\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} \quad \text{et} \quad \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$$
   engendrent ce groupe.
""",
        r"Quel est l'effet, sur les lignes de $M$, de la multiplication à gauche par chacune de ces deux matrices et par leurs inverses ?",
        r"Appliquer l'algorithme d'Euclide à la première colonne pour se ramener à une matrice triangulaire.",
    ),
    oral(
        r"Les faux nombres premiers et leurs facteurs", "Centrale", 2024, 4, "congruences groupes-anneaux",
        r"""
Un entier $n \geqslant 2$ est un *faux premier* s'il n'est pas premier et si, pour tout $a \in \Z$ premier à $n$, $a^{n-1} \equiv 1 \pmod n$.

1. Montrer que, si $n$ est un faux premier, alors $n$ est impair.
2. On suppose que $n = \displaystyle\prod_{i=1}^{r} p_i$ où $r \geqslant 2$ et où les $p_i$ sont des nombres premiers impairs distincts tels que, pour tout $i \in [\![1, r]\!]$, $p_i - 1$ divise $n - 1$. Montrer que $n$ est un faux premier.
3. On admet que, pour tout nombre premier impair $p$ et tout $\nu \in \N^*$, le groupe multiplicatif $(\Z/p^{\nu}\Z)^{\times}$ est cyclique. En déduire la réciproque de la question précédente.
""",
        r"Pour la question 1, prendre $a = -1$.",
        r"Pour la question 3, choisir par le théorème chinois un entier $a$ premier à $n$ dont la classe engendre $(\Z/p^{\nu}\Z)^{\times}$ : son ordre $p^{\nu - 1}(p - 1)$ divise $n - 1$.",
    ),
    oral(
        r"Coefficients binomiaux et produit des nombres premiers jusqu'à $2n + 1$", "Centrale", 2023, 3, "divisibilite-pgcd denombrement",
        r"""
Pour $n \in \N^*$, on note $\mathcal{P}(n)$ l'ensemble des nombres premiers inférieurs ou égaux à $n$ et $P_n = \displaystyle\prod_{p \in \mathcal{P}(n)} p$.

1. Montrer que, pour tout $n \geqslant 2$, $\dfrac{4^n}{2\sqrt{n}} < \dbinom{2n}{n} < 4^n$.
2. Montrer que, pour tout $n \geqslant 1$, $\dbinom{2n+1}{n} < 4^n$.
3. Montrer que, pour tout $n \geqslant 1$, $P_{2n+1} < 4^n P_{n+1}$.
""",
        r"Pour la question 2, le coefficient $\binom{2n+1}{n}$ apparaît deux fois dans le développement de $(1 + 1)^{2n+1}$.",
        r"Pour la question 3, quels nombres premiers divisent $\binom{2n+1}{n} = \dfrac{(2n+1)!}{n!\,(n+1)!}$ ?",
    ),
    oral(
        r"Caractères d'un groupe abélien fini : prolongement depuis un sous-groupe", "Centrale", 2025, 4, "groupes-anneaux nombres-complexes",
        r"""
Soit $G$ un groupe fini d'ordre $n$. On appelle caractère de $G$ tout morphisme de groupes $\chi$ de $G$ vers $\C^*$. On note $\widehat{G}$ l'ensemble des caractères de $G$.

1. Montrer que $\widehat{G}$ est un groupe pour la multiplication, et que les éléments de $\widehat{G}$ sont à valeurs dans le groupe $\mathbb{U}_n$ des racines $n$-ièmes de l'unité.
2. On suppose dans cette question que $G$ est cyclique. Montrer que $G$ est isomorphe à $\Z/n\Z$ et que $\widehat{G}$ est isomorphe à $G$.
3. On suppose dans cette question que $G$ est abélien. Montrer que, si $H$ est un sous-groupe de $G$ et $\xi \in \widehat{H}$, il existe $\chi \in \widehat{G}$ tel que $\chi_{|H} = \xi$.
""",
        r"Pour la question 2, un caractère d'un groupe cyclique est déterminé par l'image d'un générateur.",
        r"Pour la question 3, prolonger d'abord $\xi$ au sous-groupe engendré par $H$ et un élément $x \notin H$, à l'aide du plus petit $k \geqslant 1$ tel que $x^k \in H$.",
    ),
    oral(
        r"Toute fraction entre 0 et 1 est une somme alternée d'inverses d'entiers", "Mines", 2025, 3, "divisibilite-pgcd sommes-recurrence",
        r"""
Soient $p, q$ deux entiers naturels non nuls, premiers entre eux, tels que $p < q$. Montrer qu'il existe un entier $n \geqslant 1$ et une liste strictement croissante $(a_1, \dots, a_n) \in (\N^*)^n$ telle que

$$\frac{p}{q} = \sum_{k=1}^{n} \frac{(-1)^{k-1}}{a_k} \qquad \text{et} \qquad a_1 \leqslant \left\lfloor \frac{q}{p} \right\rfloor.$$
""",
        r"Prendre $a_1 = \left\lfloor \dfrac{q}{p} \right\rfloor$ et calculer $\dfrac{1}{a_1} - \dfrac{p}{q}$ : que dire de son numérateur ?",
        r"Raisonner par récurrence forte sur $p$.",
    ),
    oral(
        r"Théorème de Cauchy-Davenport : cardinal de $A + B$ dans un corps", "Mines", 2025, 5, "groupes-anneaux polynomes congruences",
        r"""
Soient $\K$ un corps et $A, B$ deux parties finies non vides de $\K$. On note $m = \operatorname{card}(A)$, $n = \operatorname{card}(B)$ et $C = \{a + b \mid (a, b) \in A \times B\}$.

1. Pour $\K = \R$, montrer que $\operatorname{card}(C) \geqslant m + n - 1$.
2. Montrer le même résultat pour $\K = \C$. On pourra utiliser l'ordre lexicographique sur $\C$.
3. Dans la suite, $\K = \Z/p\Z$ où $p$ est premier, et on veut montrer que $\operatorname{card}(C) \geqslant \min(p, m + n - 1)$. On suppose par l'absurde que $\operatorname{card}(C) = m + n - q$ avec $q \geqslant 2$ et $m + n - q < p$. Montrer qu'il existe $f : A \to \Z/p\Z$ et $g : B \to \Z/p\Z$ telles que :
   - pour tout $k \in \{0, \dots, m - 2\}$, $\displaystyle\sum_{a \in A} f(a) a^k = 0$, et $\displaystyle\sum_{a \in A} f(a) a^{m-1} = 1$ ;
   - pour tout $k \in \{0, \dots, n - 1\} \setminus \{n + 1 - q\}$, $\displaystyle\sum_{b \in B} g(b) b^k = 0$, et $\displaystyle\sum_{b \in B} g(b) b^{n+1-q} = 1$.
4. Conclure en calculant de deux manières différentes
   $$Q = \sum_{(a, b) \in A \times B} f(a) g(b) \prod_{c \in C} (a + b - c).$$
""",
        r"Pour la question 3, les conditions sur $f$ forment un système linéaire dont la matrice est de Vandermonde.",
        r"Pour la question 4, développer le produit en monômes $a^i b^j$ avec $i + j \leqslant m + n - q$ : lesquels contribuent à la somme ?",
    ),
    oral(
        r"Ordre d'un produit et exposant d'un groupe commutatif fini", "Centrale", 2023, 3, "groupes-anneaux polynomes",
        r"""
1. Soit $G$ un groupe commutatif fini. Si $a$ et $b$ sont deux éléments de $G$ d'ordres premiers entre eux, quel est l'ordre de $ab$ ?
2. Soit $G$ un groupe commutatif fini. Montrer qu'il existe un élément de $G$ dont l'ordre est le ppcm des ordres des éléments de $G$.
3. Soit $p$ un nombre premier. Montrer que le groupe $\mathbb{F}_p^*$ est cyclique.
""",
        r"Pour la question 2, construire pour chaque nombre premier $\ell$ un élément dont l'ordre est la plus grande puissance de $\ell$ possible.",
        r"Pour la question 3, si $d$ est ce ppcm, tous les éléments de $\mathbb{F}_p^*$ sont racines de $X^d - 1$.",
    ),
    oral(
        r"Radical d'un idéal", "Mines", 2023, 2, "groupes-anneaux divisibilite-pgcd",
        r"""
Soit $A$ un anneau commutatif. Si $I$ est un idéal de $A$, on note $R(I) = \{x \in A \mid \exists n \in \N^*, \ x^n \in I\}$.

1. Montrer que $R(I)$ est un idéal de $A$ contenant $I$.
2. Soient $I$ et $J$ deux idéaux de $A$. Montrer que
   $$R(I \cap J) = R(I) \cap R(J) \qquad \text{et} \qquad R(I) + R(J) \subset R(I + J).$$
3. Dans cette question, $A = \Z$. Montrer que les entiers $n \geqslant 1$ tels que $R(n\Z) = n\Z$ sont ceux dont la décomposition en facteurs premiers ne comporte aucun exposant supérieur ou égal à $2$.
""",
        r"Pour la somme, développer $(x + y)^{n + m}$ par la formule du binôme quand $x^n \in I$ et $y^m \in I$.",
        r"Pour la question 3, à quelle condition sur ses facteurs premiers un entier $x$ a-t-il une puissance divisible par $n$ ?",
    ),
    oral(
        r"Inversibles de l'anneau $\Z[\alpha]$, où $\alpha$ est le nombre d'or", "Centrale", 2018, 4, "groupes-anneaux",
        r"""
Soient $\alpha > \beta$ les deux racines réelles de $P = X^2 - X - 1$. On pose $A = \{x + \alpha y \mid (x, y) \in \Z^2\}$ et $\sigma : x + \alpha y \in A \mapsto x + \beta y$.

1. Montrer que $A$ est un anneau et que $\sigma$ est un automorphisme de $A$. Expliciter $\sigma^{-1}$.
2. On note $U$ l'ensemble des inversibles de $A$ et $N : z \in A \mapsto z\,\sigma(z)$. Montrer que, si $z \in A$, alors $z \in U$ si et seulement si $|N(z)| = 1$.
3. Soit $V = U \cap \,]1, +\infty[$. Montrer que, si $x + \alpha y \in V$ avec $(x, y) \in \Z^2$, alors $x \geqslant 0$ et $y \geqslant 1$.
4. En déduire que $V = \{\alpha^n \mid n \in \N^*\}$.
""",
        r"Pour la question 2, vérifier que $N$ est à valeurs dans $\Z$ et que $N(zz') = N(z)N(z')$.",
        r"Pour la question 3, si $z \in V$ alors $|\sigma(z)| < 1$ : exprimer $y$ et $x$ à l'aide de $z$ et de $\sigma(z)$.",
        r"Pour la question 4, encadrer $z$ entre deux puissances consécutives de $\alpha$.",
    ),
    oral(
        r"Produit des $Q(\zeta)$ sur les racines $n$-ièmes de l'unité", "Mines", 2024, 3, "polynomes nombres-complexes",
        r"""
Soit $n$ un entier $\geqslant 2$. On pose $Q = 1 + 2X + \cdots + nX^{n-1}$. Calculer

$$\prod_{\zeta \in \mathbb{U}_n} Q(\zeta),$$

où $\mathbb{U}_n$ désigne le groupe des racines $n$-ièmes de l'unité.
""",
        r"Calculer $(1 - X)\,Q$, puis l'évaluer en une racine $n$-ième de l'unité $\zeta \neq 1$.",
        r"Le produit des $1 - \zeta$ pour $\zeta \neq 1$ est la valeur en $1$ de $\dfrac{X^n - 1}{X - 1}$.",
        answer="(-1)^(n-1)*n^(n-1)*(n+1)/2",
    ),
    oral(
        r"Entiers de la forme $au + bv$ avec $u$ et $v$ positifs", "Mines", 2024, 2, "divisibilite-pgcd",
        r"""
Soient $a$ et $b$ dans $\N^*$. Montrer que $a$ et $b$ sont premiers entre eux si et seulement si, pour tout entier $n \geqslant ab$, il existe $u, v \in \N$ tels que $au + bv = n$.
""",
        r"Pour le sens direct, partir d'une solution dans $\Z^2$ et choisir celle pour laquelle $0 \leqslant u < b$.",
        r"Pour la réciproque, appliquer l'hypothèse à deux entiers consécutifs.",
    ),
    oral(
        r"Polynômes à valeurs entières et base des $\frac{1}{k!}X(X - 1)\cdots(X - k + 1)$", "Mines", 2023, 4, "polynomes",
        r"""
On pose $B_0 = 1$ et, pour tout $k \in \N^*$, $B_k = \dfrac{1}{k!} X(X - 1) \cdots (X - k + 1)$.

1. Montrer que, pour tout $N \in \N$, la famille $(B_0, \dots, B_N)$ est une base de $\R_N[X]$.
2. Soit $P \in \R[X]$. Montrer que, si $P(\N) \subset \Z$, alors $P(\Z) \subset \Z$.
3. Soit $P \in \R[X]$. Montrer que, si $\exp(2i\pi P(n)) \xrightarrow[n \to +\infty]{} 1$, alors $P(\Z) \subset \Z$.
4. Soit $P \in \R[X]$. Montrer que, si $P(n) - \lfloor P(n) \rfloor \xrightarrow[n \to +\infty]{} 0$, alors $P(\Z) \subset \Z$.
""",
        r"Calculer $B_k(X + 1) - B_k(X)$ pour $k \geqslant 1$.",
        r"Pour la question 3, raisonner par récurrence sur le degré, en passant de $P$ à $P(X + 1) - P(X)$.",
    ),
    oral(
        r"Un groupe commutatif de cardinal $pq$ est cyclique", "Mines", 2023, 2, "groupes-anneaux",
        r"""
Soit $G$ un groupe commutatif de cardinal $pq$, où $p$ et $q$ sont deux nombres premiers distincts.

1. Montrer que $G$ est cyclique.
2. Trouver un contre-exemple dans le cas où $G$ n'est pas commutatif.
""",
        r"Quels sont les ordres possibles d'un élément de $G$ ? Que se passe-t-il si tous les éléments autres que le neutre sont d'ordre $p$ ?",
        r"Pour la question 2, chercher un groupe non commutatif de cardinal $6$.",
    ),
    oral(
        r"Les inversibles de $\Z[i]$", "Mines", 2023, 1, "groupes-anneaux nombres-complexes",
        r"""
On pose $\Z[i] = \{a + ib \mid (a, b) \in \Z^2\}$. Montrer que $\Z[i]$ est un anneau intègre et déterminer ses inversibles.
""",
        r"Si $z$ est inversible dans $\Z[i]$, que dire de l'entier $|z|^2$ ?",
    ),
    oral(
        r"Un groupe fini dont tout élément est d'ordre 1 ou 2", "Mines", 2016, 2, "groupes-anneaux",
        r"""
Soit $(G, \cdot)$ un groupe fini dont tout élément est d'ordre $1$ ou $2$. Montrer que le cardinal de $G$ est une puissance de $2$.
""",
        r"Montrer d'abord que $G$ est commutatif.",
        r"On peut munir $G$ d'une structure d'espace vectoriel sur $\Z/2\Z$, ou ajouter les générateurs un par un.",
    ),
    oral(
        r"Le PGCD de $P(0), P(1), \dots, P(n)$ divise toutes les valeurs de $P$", "Centrale", 2012, 3, "polynomes divisibilite-pgcd",
        r"""
Soit $P \in \Z[X]$ de degré $n$ et $d$ le PGCD de $P(0), P(1), \dots, P(n)$. Montrer que, pour tout $k \in \Z$, $d$ divise $P(k)$.
""",
        r"Décomposer $P$ dans la base des polynômes $\dfrac{X(X - 1) \cdots (X - k + 1)}{k!}$.",
        r"Les coordonnées de $P$ dans cette base s'expriment en fonction de $P(0), \dots, P(n)$ avec des coefficients entiers.",
    ),
    oral(
        r"Racine de grande multiplicité d'un polynôme à coefficients rationnels", "Centrale", 2024, 3, "polynomes groupes-anneaux",
        r"""
1. Soit $I$ un idéal de $\Q[X]$ distinct de $\{0\}$. Montrer qu'il existe un polynôme $\mu \in \Q[X]$ tel que $I = \mu\,\Q[X]$.
2. Soit $\lambda \in \C$. Montrer que $I_{\lambda} = \{P \in \Q[X] \mid P(\lambda) = 0\}$ est un idéal de $\Q[X]$.
3. Soit $P \in \Q[X]$ irréductible. Montrer que les racines complexes de $P$ sont simples.
4. Soient $P \in \Q[X]$ non nul et $\lambda \in \C$ une racine de $P$ de multiplicité $m > \dfrac{\deg P}{2}$. Montrer que $\lambda \in \Q$.
""",
        r"Pour la question 3, considérer le PGCD de $P$ et de $P'$ dans $\Q[X]$.",
        r"Pour la question 4, soit $\mu$ le générateur de $I_{\lambda}$ : avec quel exposant $\mu$ divise-t-il $P$ ?",
    ),
    oral(
        r"Théorème de Gauss-Lucas : les racines de $P'$ et celles de $P$", "Mines", 2025, 3, "polynomes nombres-complexes",
        r"""
Pour une partie finie $I = \{x_1, \dots, x_n\}$ de cardinal $n$ d'un $\R$-espace vectoriel $E$, on note

$$\operatorname{Conv}(I) = \left\{\sum_{k=1}^{n} \lambda_k x_k \ \middle|\ (\lambda_1, \dots, \lambda_n) \in (\R^+)^n, \ \sum_{k=1}^{n} \lambda_k = 1\right\}.$$

Pour $P \in \C[X]$ non nul, on note $\mathcal{Z}(P)$ l'ensemble de ses racines complexes. Soit $P \in \C[X]$ de degré au moins $2$.

1. Écrire la décomposition en éléments simples de $\dfrac{P'}{P}$.
2. Montrer que $\operatorname{Conv}(\mathcal{Z}(P')) \subset \operatorname{Conv}(\mathcal{Z}(P))$.
3. Soit $H$ un demi-plan fermé de $\C$ contenant au moins une racine de $P'$. Montrer que $H$ contient au moins une racine de $P$. Démontrer ensuite que $P(H) = \C$.
""",
        r"Pour la question 2, si $P'(z) = 0$ et $P(z) \neq 0$, prendre le conjugué de $\dfrac{P'(z)}{P(z)} = 0$ et écrire $\dfrac{1}{z - z_k} = \dfrac{\overline{z - z_k}}{|z - z_k|^2}$.",
        r"Pour la fin de la question 3, appliquer le début au polynôme $P - w$, où $w \in \C$.",
    ),
    # ------------------------------------------------------------------ algèbre linéaire
    oral(
        r"Applications linéaires telles que $uvu = u$ et $vuv = v$", "Mines", 2024, 3, "applications-lineaires",
        r"""
Soient $E$ et $F$ deux $\K$-espaces vectoriels de dimension finie.

1. Soient $u \in \mathcal{L}(E, F)$ et $v \in \mathcal{L}(F, E)$ tels que $uvu = u$ et $vuv = v$. Montrer que $E = \ker u \oplus \operatorname{Im} v$.
2. Soient $u \in \mathcal{L}(E, F)$, $E_1$ un supplémentaire de $\ker u$ dans $E$ et $F_1$ un supplémentaire de $\operatorname{Im} u$ dans $F$. Montrer qu'il existe un unique $v \in \mathcal{L}(F, E)$ tel que $\ker v = F_1$, $\operatorname{Im} v = E_1$, $uvu = u$ et $vuv = v$.
""",
        r"Pour la question 1, que dire de $vu$ ? Comparer son noyau et son image à $\ker u$ et $\operatorname{Im} v$.",
        r"Pour la question 2, $u$ induit un isomorphisme de $E_1$ sur $\operatorname{Im} u$.",
    ),
    oral(
        r"Rang d'une matrice par blocs et dimension d'un espace de matrices de rang au plus $p$", "Mines", 2022, 4, "applications-lineaires calcul-matriciel",
        r"""
Soient $n, p \in \N$ avec $1 \leqslant p < n$.

1. Soit $M = \begin{pmatrix} A & B \\ C & D \end{pmatrix} \in \mathcal{M}_n(\R)$ avec $A \in \mathrm{GL}_p(\R)$. Montrer que $\begin{pmatrix} X \\ Y \end{pmatrix} \mapsto Y$ définit un isomorphisme de $\ker M$ sur $\ker(D - CA^{-1}B)$.
2. En déduire que $\operatorname{rg}(M) = p$ si et seulement si $D = CA^{-1}B$.
3. Soit $V$ un sous-espace vectoriel de $\mathcal{M}_n(\R)$ tel que $\max\{\operatorname{rg}(M) \mid M \in V\} = p$. On veut montrer que $\dim V \leqslant np$. Pourquoi peut-on supposer, sans perte de généralité, que $\begin{pmatrix} I_p & 0 \\ 0 & 0 \end{pmatrix}$ appartient à $V$ ? On fait cette hypothèse dans la suite.
4. Soit $W = \left\{\begin{pmatrix} 0 & B \\ B^{\top} & A \end{pmatrix} \ \middle|\ A \in \mathcal{M}_{n-p}(\R), \ B \in \mathcal{M}_{p, n-p}(\R)\right\}$. Montrer que $V \cap W = \{0\}$.
5. Conclure.
""",
        r"Pour la question 4, si $M \in V \cap W$, que dire du rang de $\lambda \begin{pmatrix} I_p & 0 \\ 0 & 0 \end{pmatrix} + M$ pour $\lambda \neq 0$ ?",
        r"Appliquer la question 2 pour chaque $\lambda \neq 0$ : la matrice $A$ ne dépend pas de $\lambda$.",
    ),
    oral(
        r"Rang de $u + v$ inversible quand $u \circ v = 0$", "Mines", 2024, 2, "applications-lineaires",
        r"""
Soit $E$ un $\K$-espace vectoriel de dimension finie. Soient $u, v \in \mathcal{L}(E)$.

1. Montrer que $\operatorname{rg} u + \operatorname{rg} v - \dim E \leqslant \operatorname{rg}(u \circ v) \leqslant \min(\operatorname{rg} u, \operatorname{rg} v)$.
2. On suppose que $u \circ v = 0$ et $u + v \in \mathrm{GL}(E)$. Montrer que $\operatorname{rg} u + \operatorname{rg} v = \dim E$, que $\operatorname{Im} v = \ker u$ et que $E = \ker u \oplus \operatorname{Im} u$.
""",
        r"Pour la question 1, appliquer le théorème du rang à la restriction de $u$ à $\operatorname{Im} v$.",
        r"Pour la question 2, comparer $\operatorname{Im}(u + v)$ et $\operatorname{Im} u + \operatorname{Im} v$.",
    ),
    oral(
        r"Le groupe engendré par une transposition et un cycle, en matrices", "Mines", 2021, 3, "groupes-anneaux reduction calcul-matriciel",
        r"""
Soient $n \geqslant 3$ un entier, $A = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, $B = \begin{pmatrix} A & 0 \\ 0 & I_{n-2} \end{pmatrix}$ et $C$ la matrice de permutation associée au $n$-cycle $(1\ 2\ \dots\ n)$.

1. Quel est le sous-groupe $G$ de $\mathrm{GL}_n(\R)$ engendré par $B$ et $C$ ?
2. Quels sont les éléments de $G$ diagonalisables sur $\R$ ?
""",
        r"Conjuguer la transposition $(1\ 2)$ par les puissances du cycle : quelles transpositions obtient-on ?",
        r"Pour la question 2, une matrice de permutation $M$ vérifie $M^k = I_n$ pour un certain $k \geqslant 1$ : quelles sont ses valeurs propres réelles possibles ?",
    ),
    oral(
        r"Sous-espaces stables d'un endomorphisme nilpotent de rang $n - 1$", "Mines", 2024, 3, "applications-lineaires reduction",
        r"""
Soient $E$ un espace vectoriel de dimension $n$ et $u \in \mathcal{L}(E)$ nilpotent de rang $n - 1$. Montrer que $u$ admet exactement $n + 1$ sous-espaces stables.
""",
        r"Montrer que $\dim \ker u^k = k$ pour tout $k \in [\![0, n]\!]$.",
        r"Si $F$ est stable et de dimension $k$, l'endomorphisme induit par $u$ sur $F$ est nilpotent : que vaut sa puissance $k$-ième ?",
    ),
    oral(
        r"Résoudre $x + \lambda u(x) = b$ quand $u^n = \mathrm{id}$", "Mines", 2023, 2, "applications-lineaires reduction",
        r"""
Soient $n \in \N^*$, $E$ un $\R$-espace vectoriel de dimension finie et $u \in \mathcal{L}(E)$ tel que $u^n = \mathrm{id}$. Pour $b \in E$ et $\lambda \in \R$, résoudre l'équation $x + \lambda u(x) = b$ d'inconnue $x \in E$.
""",
        r"Écrire $x = b - \lambda u(x)$ et réinjecter cette égalité $n$ fois.",
        r"Quand $(-\lambda)^n = 1$, l'endomorphisme $\mathrm{id} + \lambda u$ peut ne pas être inversible : utiliser que $u$ annule un polynôme à racines complexes simples.",
    ),
    oral(
        r"Morphismes continus de $\mathrm{GL}_n(\R)$ dans $\R_+^*$", "Centrale", 2018, 4, "calcul-matriciel groupes-anneaux determinants",
        r"""
Soit $n \geqslant 2$. Pour $\lambda \in \R$ et $i, j \in [\![1, n]\!]$ avec $i \neq j$, on pose $T_{ij}(\lambda) = I_n + \lambda E_{ij}$.

1. Montrer que $T_{ij}(\lambda)$ est inversible et donner son inverse.
2. Déterminer les morphismes continus du groupe $(\R_+^*, \times)$ dans lui-même.
3. Montrer qu'il existe $A, B \in \mathrm{GL}_n(\R)$ telles que $T_{ij}(\lambda) = ABA^{-1}B^{-1}$. On pourra chercher $A$ sous la forme d'une matrice de dilatation.
4. En déduire les morphismes continus du groupe $\mathrm{GL}_n(\R)$ dans $(\R_+^*, \times)$.
""",
        r"Pour la question 2, se ramener par le logarithme aux morphismes continus de $(\R, +)$.",
        r"Pour la question 4, que vaut un tel morphisme sur les matrices $T_{ij}(\lambda)$ ? Utiliser la réduction d'une matrice inversible par opérations élémentaires.",
    ),
    oral(
        r"Dimension de l'espace des matrices $M$ telles que $AMB = 0$", "Mines", 2019, 2, "applications-lineaires calcul-matriciel",
        r"""
Soient $n \in \N^*$, $A$ et $B$ dans $\mathcal{M}_n(\R)$ et $E = \{M \in \mathcal{M}_n(\R) \mid AMB = 0\}$. Montrer que $E$ est un sous-espace vectoriel de $\mathcal{M}_n(\R)$ et en calculer la dimension.
""",
        r"Remplacer $A$ et $B$ par des matrices équivalentes $\begin{pmatrix} I_r & 0 \\ 0 & 0 \end{pmatrix}$ et $\begin{pmatrix} I_s & 0 \\ 0 & 0 \end{pmatrix}$ : la dimension change-t-elle ?",
    ),
    oral(
        r"Inverse d'une matrice de Vandermonde par interpolation", "Mines", 2024, 3, "determinants polynomes",
        r"""
Soient $n \in \N^*$ et $x_1 < x_2 < \cdots < x_n$ des réels. On note $V = \left(x_i^{j-1}\right)_{1 \leqslant i, j \leqslant n}$.

1. Calculer le déterminant de la matrice $V$.
2. Montrer que $V$ est inversible et calculer son inverse.
""",
        r"Pour la question 2, interpréter $V$ comme une matrice de passage dans $\R_{n-1}[X]$.",
        r"Quelles sont les coordonnées de $X^{j-1}$ dans la base des polynômes de Lagrange associés à $x_1, \dots, x_n$ ?",
    ),
    oral(
        r"Rendre une matrice inversible en ajoutant $\pm 1$ sur la diagonale", "Mines", 2024, 3, "determinants",
        r"""
Soit $A \in \mathcal{M}_n(\R)$. Montrer qu'il existe une matrice diagonale $D \in \mathcal{M}_n(\R)$, à coefficients diagonaux dans $\{-1, 1\}$, telle que $A + D$ soit inversible.
""",
        r"Raisonner par récurrence sur $n$, en choisissant d'abord les $n - 1$ premiers coefficients.",
        r"Comment varie $\det(A + D)$ quand on change seulement le dernier coefficient de $D$ ?",
    ),
    oral(
        r"Indépendance de formes linéaires et déterminant $\det(f_i(x_j))$", "Mines", 2024, 3, "applications-lineaires determinants",
        r"""
Soient $E$ un $\C$-espace vectoriel et $f_1, \dots, f_p$ des formes linéaires sur $E$. Montrer que les propriétés suivantes sont équivalentes :

- (i) la famille $(f_1, \dots, f_p)$ est libre ;
- (ii) l'application $\varphi : x \mapsto (f_1(x), \dots, f_p(x))$ est surjective de $E$ sur $\C^p$ ;
- (iii) il existe $x_1, \dots, x_p \in E$ tels que $\det\left(\left(f_i(x_j)\right)_{1 \leqslant i, j \leqslant p}\right) \neq 0$.
""",
        r"Si $\varphi$ n'est pas surjective, son image est contenue dans un hyperplan de $\C^p$ : écrire l'équation de cet hyperplan.",
    ),
    oral(
        r"Matrices à diagonale impaire et problème des $2p + 1$ masses", "Mines", 2025, 4, "determinants congruences",
        r"""
1. Soit $A \in \mathcal{M}_n(\Z)$ dont tous les coefficients diagonaux sont impairs et les autres pairs. Montrer que $A$ est inversible dans $\mathcal{M}_n(\R)$.
2. Est-ce encore le cas si on suppose les coefficients diagonaux pairs et les autres impairs ?
3. On dispose de $2p + 1$ masses telles que, dès qu'on en enlève une, les $2p$ masses restantes peuvent être réparties en deux ensembles de cardinal $p$ et de même masse. Montrer que les $2p + 1$ masses sont toutes égales.
""",
        r"Calculer le déterminant modulo $2$. Pour la question 2, distinguer selon la parité de $n$.",
        r"Pour la question 3, traduire l'hypothèse par un système linéaire dont la matrice a des $0$ sur la diagonale et des $\pm 1$ ailleurs, puis étudier son rang.",
    ),
    oral(
        r"Formes linéaires telles que $f(AB) = f(BA)$ et endomorphismes d'algèbre", "Mines", 2023, 3, "calcul-matriciel applications-lineaires",
        r"""
Soit $\K = \R$ ou $\C$.

1. Soit $f \in \mathcal{L}(\mathcal{M}_n(\K), \K)$ vérifiant $f(AB) = f(BA)$ pour tous $A, B \in \mathcal{M}_n(\K)$. Montrer que $f$ est proportionnelle à la trace.
2. Soit $g \in \mathcal{L}(\mathcal{M}_n(\K))$ un endomorphisme d'algèbre. Montrer que $\operatorname{tr} \circ g = \operatorname{tr}$.
""",
        r"Pour la question 1, appliquer l'hypothèse à des matrices élémentaires $E_{ij}$ et $E_{kl}$.",
        r"Pour la question 2, appliquer la question 1 à $\operatorname{tr} \circ g$ et déterminer le coefficient avec $g(I_n) = I_n$.",
    ),
    oral(
        r"Rang de la comatrice et équation $\operatorname{Com}(A) = A$", "Centrale", 2021, 3, "determinants calcul-matriciel",
        r"""
Soient $n \geqslant 3$ et $A \in \mathcal{M}_n(\R)$.

1. Montrer que $\operatorname{Com}(A)^{\top} A = \det(A) I_n$.
2. Déterminer le rang de $\operatorname{Com}(A)$ en fonction de celui de $A$.
3. Résoudre l'équation $\operatorname{Com}(A) = A$ dans $\mathcal{M}_n(\R)$.
""",
        r"Pour la question 2, distinguer les cas $\operatorname{rg} A = n$, $\operatorname{rg} A = n - 1$ et $\operatorname{rg} A \leqslant n - 2$.",
        r"Pour la question 3, on obtient $A^{\top} A = \det(A) I_n$ : prendre la trace, puis le déterminant.",
    ),
    oral(
        r"Moyenne sur un groupe fini et supplémentaire stable (théorème de Maschke)", "Centrale", 2024, 4, "applications-lineaires groupes-anneaux",
        r"""
Soient $E$ un espace vectoriel réel de dimension finie, $G$ un sous-groupe fini de $\mathrm{GL}(E)$,

$$p = \frac{1}{|G|} \sum_{g \in G} g \qquad \text{et} \qquad V^G = \{x \in E \mid \forall g \in G, \ g(x) = x\}.$$

1. Montrer que, si $h \in G$, l'application $g \in G \mapsto h \circ g \in G$ est une bijection de $G$ sur lui-même, puis que $p$ est un projecteur.
2. Montrer que $\dim(V^G) = \dfrac{1}{|G|} \displaystyle\sum_{g \in G} \operatorname{tr}(g)$.
3. Montrer que tout sous-espace $V$ de $E$ stable par tous les éléments de $G$ admet un supplémentaire stable par tous les éléments de $G$.
""",
        r"Pour la question 2, déterminer l'image de $p$ et utiliser la trace d'un projecteur.",
        r"Pour la question 3, partir d'un projecteur $q$ de $E$ sur $V$ et considérer $\dfrac{1}{|G|} \displaystyle\sum_{g \in G} g \circ q \circ g^{-1}$.",
    ),
    # ------------------------------------------------------------------ réduction
    oral(
        r"Réduction d'une matrice bordée par une colonne $Y$ et sa transposée", "Centrale", 2025, 3, "reduction",
        r"""
Soient $n \geqslant 3$, $Y$ une colonne non nulle de $\C^{n-1}$, $z \in \C$ et $\alpha = Y^{\top} Y \in \C$. On pose $A = \begin{pmatrix} 0 & Y \\ Y^{\top} & z \end{pmatrix} \in \mathcal{M}_n(\C)$.

1. Montrer que $\chi_A$ s'écrit $X^{n-2}(X - \lambda)(X - \mu)$. Calculer $\lambda + \mu$ et $\lambda^2 + \mu^2$, et en déduire $\chi_A$ en fonction de $\alpha$, $z$ et $n$.
2. Discuter du rang de $A^2$. Déterminer le polynôme minimal de $A$ selon que $\alpha$ est nul ou non.
""",
        r"Quel est le rang de $A$ ? Pour $\lambda + \mu$ et $\lambda^2 + \mu^2$, calculer $\operatorname{tr} A$ et $\operatorname{tr} A^2$.",
        r"Attention : $Y$ est complexe, donc $\alpha$ peut être nul alors que $Y$ ne l'est pas.",
    ),
    oral(
        r"Diagonaliser l'endomorphisme $M \mapsto M + \operatorname{tr}(AM)B$", "Mines", 2023, 2, "reduction",
        r"""
Soient $A, B \in \mathcal{M}_n(\R)$ non nulles et $f : M \in \mathcal{M}_n(\R) \mapsto M + \operatorname{tr}(AM)B$.

1. Déterminer un polynôme de degré $2$ annulateur de $f$.
2. Étudier la diagonalisabilité de $f$.
""",
        r"Poser $g = f - \mathrm{id}$, qui est de rang $1$, et calculer $g^2$.",
        r"Distinguer les cas $\operatorname{tr}(AB) = 0$ et $\operatorname{tr}(AB) \neq 0$.",
    ),
    oral(
        r"Matrice réelle diagonalisable sur $\C$ : forme réduite sur $\R$", "Mines", 2024, 3, "reduction",
        r"""
Soit $A \in \mathcal{M}_n(\R)$ diagonalisable sur $\C$. Montrer que $A$ est semblable sur $\R$ à une matrice diagonale par blocs dont les blocs diagonaux sont soit de taille $1$, soit de la forme $\begin{pmatrix} a & -b \\ b & a \end{pmatrix}$ avec $(a, b) \in \R \times \R^*$.
""",
        r"Les valeurs propres non réelles sont deux à deux conjuguées, et les sous-espaces propres aussi.",
        r"Si $X = U + iV$ est un vecteur propre pour $a + ib$, avec $U$ et $V$ réels, calculer $AU$ et $AV$.",
    ),
    oral(
        r"Théorème de Kronecker : polynômes entiers dont les racines sont de module au plus 1", "Centrale", 2024, 4, "polynomes reduction",
        r"""
Soient $n \in \N^*$ et $S_n$ l'ensemble des polynômes unitaires de degré $n$ à coefficients dans $\Z$ dont toutes les racines complexes ont un module majoré par $1$. Soit $P = X^n + a_{n-1}X^{n-1} + \cdots + a_0 \in S_n$. On note $z_1, \dots, z_n$ les racines de $P$, éventuellement confondues.

1. Rappeler les relations entre coefficients et racines pour un polynôme complexe.
2. Montrer que, pour tout $k \in [\![0, n-1]\!]$, $|a_k| \leqslant \dbinom{n}{k}$. En déduire que $S_n$ est fini.
3. Montrer que $P$ est le polynôme caractéristique de la matrice
   $$\begin{pmatrix} 0 & \cdots & 0 & -a_0 \\ 1 & \ddots & \vdots & -a_1 \\ & \ddots & 0 & \vdots \\ 0 & & 1 & -a_{n-1} \end{pmatrix}.$$
4. Montrer que, pour tout $p \in \N$, il existe $Q_p \in S_n$ tel que, pour tout $i \in [\![1, n]\!]$, $Q_p(z_i^p) = 0$.
5. Conclure que les racines non nulles de $P$ sont de module $1$.
""",
        r"Pour la question 4, considérer le polynôme caractéristique de la puissance $p$-ième de la matrice.",
        r"Pour la question 5, les $z_i^p$, pour $p \in \N$, ne prennent qu'un nombre fini de valeurs.",
    ),
    oral(
        r"Diagonalisabilité d'une matrice par blocs construite avec $A$ et $I_n$", "Mines", 2025, 3, "reduction",
        r"""
Soit $A \in \mathcal{M}_n(\R)$. On pose $B = \begin{pmatrix} A & A \\ 0 & I_n \end{pmatrix}$.

1. Étudier le rang de $B - I_{2n}$.
2. Étudier la diagonalisabilité de $B$.
""",
        r"Pour la question 1, retrancher les colonnes du premier bloc à celles du second.",
        r"Pour la question 2, comparer la multiplicité de $1$ dans $\chi_B$ à la dimension de $\ker(B - I_{2n})$.",
    ),
    oral(
        r"Symétries à coefficients entiers et conjugaison dans $\mathrm{GL}_2(\Z)$", "Centrale", 2024, 4, "groupes-anneaux calcul-matriciel reduction",
        r"""
Pour $a \in \Z$, on pose $S_a = \begin{pmatrix} 1 & a \\ 0 & -1 \end{pmatrix}$ et $T_a = \begin{pmatrix} 1 & a \\ 0 & 1 \end{pmatrix}$.

1. Donner le lien entre l'inverse d'une matrice carrée inversible et sa comatrice.
2. On note $\mathrm{GL}_2(\Z)$ l'ensemble des matrices de $\mathcal{M}_2(\Z)$ inversibles et dont l'inverse est à coefficients dans $\Z$. Montrer que $\mathrm{GL}_2(\Z)$ est un groupe et que $S_a, T_a \in \mathrm{GL}_2(\Z)$ pour tout $a \in \Z$.
3. Que vaut $T_b S_a T_b^{-1}$ pour $a, b \in \Z$ ?
4. Soit $M \in \mathcal{M}_2(\Z)$ de polynôme caractéristique $X^2 - 1$. Montrer qu'il existe $P \in \mathrm{GL}_2(\Z)$ tel que $M = PS_0P^{-1}$ ou $M = PS_1P^{-1}$.
""",
        r"Pour la question 4, $M$ a un vecteur propre pour la valeur propre $1$ à coordonnées entières premières entre elles : le compléter en une base de $\Z^2$ avec le théorème de Bézout.",
        r"Conclure en choisissant $b$ dans la question 3 selon la parité de $a$.",
    ),
    oral(
        r"$P(A) = P(B)$ avec $P$ injective et $A$, $B$ diagonalisables", "Mines", 2025, 3, "reduction polynomes",
        r"""
Soit $P \in \R[X]$ dont la fonction polynomiale associée est injective sur $\R$. Soient $A, B \in \mathcal{M}_n(\R)$ diagonalisables vérifiant $P(A) = P(B)$. Montrer que $A = B$.
""",
        r"Construire par interpolation un polynôme $Q$ tel que $Q(P(x)) = x$ pour toute valeur propre $x$ de $A$ ou de $B$.",
    ),
    oral(
        r"Valeurs propres communes et équation $AC = CB$", "Mines", 2024, 4, "reduction calcul-matriciel",
        r"""
Soient $A, B \in \mathcal{M}_n(\K)$.

1. On suppose que $A$ et $B$ admettent une valeur propre commune $\lambda$. Montrer qu'il existe $C \in \mathcal{M}_n(\K)$ non nulle telle que $AC = CB = \lambda C$.
2. On suppose qu'il existe $C \in \mathcal{M}_n(\K)$ non nulle telle que $AC = CB$, et on note $r$ le rang de $C$. Montrer que $\chi_A$ et $\chi_B$ admettent un diviseur commun de degré $r$.
3. Étudier la réciproque.
""",
        r"Pour la question 1, chercher $C$ de rang $1$, sous la forme $XY^{\top}$.",
        r"Pour la question 2, écrire $C = P \begin{pmatrix} I_r & 0 \\ 0 & 0 \end{pmatrix} Q$ avec $P$ et $Q$ inversibles, et découper $P^{-1}AP$ et $QBQ^{-1}$ en blocs.",
    ),
    oral(
        r"Éléments propres de $P \mapsto (X^2 - 1)P' - 2(nX - a)P$", "Mines", 2021, 3, "reduction polynomes",
        r"""
Soient $n \in \N^*$, $E = \R_{2n}[X]$, $a \in \R \setminus \Z$ et

$$\Phi_a : P \in E \mapsto (X^2 - 1)P' - 2(nX - a)P.$$

Montrer que $\Phi_a$ est un endomorphisme de $E$. Déterminer ses valeurs propres et ses vecteurs propres.
""",
        r"Un vecteur propre $P$ vérifie $\dfrac{P'}{P} = \dfrac{2nX - 2a + \lambda}{X^2 - 1}$ : décomposer en éléments simples.",
        r"Chercher $P$ sous la forme $(X - 1)^i (X + 1)^{2n - i}$, puis compter les valeurs propres obtenues.",
    ),
    oral(
        r"Un sous-groupe de $\mathrm{GL}_n(\C)$ d'exposant fini, par la trace", "Mines", 2021, 4, "reduction groupes-anneaux",
        r"""
1. Soit $M \in \mathcal{M}_n(\C)$. Montrer que $M$ est nilpotente si et seulement si, pour tout $k \in \N^*$, $\operatorname{tr}(M^k) = 0$.
2. Soient $G$ un sous-groupe de $\mathrm{GL}_n(\C)$ et $N \in \N^*$ tels que $M^N = I_n$ pour tout $M \in G$, et $(M_1, \dots, M_p)$ une base de $\operatorname{Vect}(G)$ formée d'éléments de $G$. Montrer que l'application $A \in G \mapsto (\operatorname{tr}(AM_1), \dots, \operatorname{tr}(AM_p))$ est injective. Qu'en déduit-on sur $G$ ?
""",
        r"Pour la question 1, regrouper les valeurs propres non nulles distinctes et reconnaître un système de Vandermonde.",
        r"Pour la question 2, si $A$ et $B$ ont la même image, montrer que $AB^{-1} - I_n$ est nilpotente. Or $AB^{-1}$ est diagonalisable.",
    ),
    oral(
        r"Traces nulles jusqu'à l'ordre $n - 1$ : la matrice est diagonalisable", "Mines", 2025, 3, "reduction",
        r"""
Soit $A \in \mathcal{M}_n(\C)$ telle que $\operatorname{tr}(A^n) \neq 0$ et, pour tout $k \in [\![1, n-1]\!]$, $\operatorname{tr}(A^k) = 0$. Montrer que $A$ est diagonalisable.
""",
        r"Montrer que $A$ a $n$ valeurs propres non nulles distinctes, en écrivant les traces avec les valeurs propres distinctes et leurs multiplicités.",
        r"On peut aussi montrer, par les relations de Newton, que $\chi_A = X^n - c$ avec $c \neq 0$.",
    ),
    oral(
        r"Valeurs propres d'une matrice stochastique", "Centrale", 2024, 3, "reduction",
        r"""
Soit $M \in \mathcal{M}_n(\R)$ à coefficients positifs et telle que la somme des coefficients de chaque ligne vaut $1$.

1. Montrer que $1$ est valeur propre de $M$, puis que toute valeur propre complexe $\lambda$ de $M$ vérifie $|\lambda| \leqslant 1$.
2. On suppose que tous les coefficients diagonaux de $M$ sont strictement positifs. Montrer que $1$ est la seule valeur propre de $M$ de module $1$.
3. Montrer que $\ker(M - I_n)^2 = \ker(M - I_n)$.
""",
        r"Pour la question 2, écrire la ligne de $MX = \lambda X$ où $|x_i|$ est maximal, et majorer $|\lambda - m_{ii}|$.",
        r"Pour la question 3, si $(M - I_n)^2 X = 0$, exprimer $M^k X$ en fonction de $k$ et remarquer que la suite $(M^k X)$ est bornée.",
    ),
    oral(
        r"Racine carrée d'une matrice complexe inversible", "Centrale", 2023, 5, "reduction polynomes",
        r"""
On se place dans $\mathcal{M}_n(\C)$.

1. Montrer que toute matrice est trigonalisable sur $\C$.
2. Soient $\alpha_1, \dots, \alpha_n \in \C$ et $D = \operatorname{Diag}(\alpha_1, \dots, \alpha_n)$. Montrer qu'il existe un polynôme $f$ tel que, pour tout $i \in [\![1, n]\!]$, $f(\alpha_i)^2 = \alpha_i$. En déduire que $f(D)^2 = D$.
3. On considère la suite $(c_k)$ définie par $c_0 = 1$ et, pour tout $k \in \N$, $c_{k+1} = \displaystyle\sum_{i=0}^{k} c_i c_{k-i}$, et le polynôme $\phi = \displaystyle\sum_{k=0}^{n-1} c_k X^{k+1}$. Déterminer le reste de la division euclidienne de $\phi^2$ par $X^n$.
4. Trouver un polynôme $g$ tel que, pour toute matrice nilpotente $N \in \mathcal{M}_n(\C)$, on ait $g(N)^2 = I_n + N$.
5. Soit $A$ une matrice inversible. Montrer qu'il existe $R \in \C[A]$ telle que $R^2 = A$.
""",
        r"Pour la question 4, développer $(1 - 2\phi)^2$ modulo $X^n$.",
        r"Pour la question 5, utiliser la décomposition $A = D + N$ de Dunford, où $D$ et $N$ sont des polynômes en $A$, et écrire $A = D(I_n + D^{-1}N)$.",
    ),
    oral(
        r"Série des $\operatorname{tr}(A^k)/k$ et polynôme caractéristique", "Centrale", 2025, 4, "reduction series-numeriques",
        r"""
Soient $A \in \mathcal{M}_n(\C)$ et $\rho(A) = \displaystyle\max_{\lambda \in \operatorname{Sp}(A)} |\lambda|$.

1. Justifier que $\rho(A)$ est bien défini. Montrer que les valeurs propres de $A$ sont les racines de $\chi_A$.
2. On pose $P_A(X) = X^n \chi_A\left(\dfrac{1}{X}\right)$. Calculer la décomposition en éléments simples de $\dfrac{P_A'}{P_A}$.
3. On suppose que $\rho(A) \leqslant 1$ et que $1 \notin \operatorname{Sp}(A)$. Montrer que la série $\displaystyle\sum \frac{\operatorname{tr}(A^k)}{k}$ converge et que
   $$\sum_{k=1}^{+\infty} \frac{\operatorname{tr}(A^k)}{k} = -\int_0^1 \frac{P_A'(t)}{P_A(t)}\,\mathrm{d}t.$$
""",
        r"Si $\lambda_1, \dots, \lambda_n$ sont les valeurs propres comptées avec multiplicité, $P_A = \displaystyle\prod_{i=1}^{n} (1 - \lambda_i X)$.",
        r"Pour la question 3, il suffit d'étudier $\displaystyle\sum_{k \geqslant 1} \frac{\lambda^k}{k}$ pour $|\lambda| \leqslant 1$ et $\lambda \neq 1$ : écrire $\dfrac{1}{k} = \displaystyle\int_0^1 t^{k-1}\,\mathrm{d}t$ dans les sommes partielles.",
    ),
    oral(
        r"Bicommutant d'un endomorphisme", "Centrale", 2023, 5, "reduction",
        r"""
Soient $E$ un $\K$-espace vectoriel de dimension finie $n$ et $f$ un endomorphisme de $E$. Pour toute partie $A \subset \mathcal{L}(E)$, on note $\mathcal{C}(A) = \{u \in \mathcal{L}(E) \mid \forall v \in A, \ u \circ v = v \circ u\}$. L'objectif de l'exercice est d'étudier $\mathcal{B}(f) = \mathcal{C}(\mathcal{C}(\{f\}))$.

1. Montrer que $\mathcal{B}(f)$ est une $\K$-algèbre contenant $\K[f]$.
2. On suppose $f$ nilpotent d'indice $n$. Montrer que $\mathcal{B}(f) = \K[f]$.
3. Soient $G_1, G_2$ deux sous-espaces supplémentaires de $E$ stables par $f$. On note $f_i$ l'endomorphisme induit par $f$ sur $G_i$, et on suppose que $\mathcal{B}(f_i) = \K[f_i]$ pour $i \in \{1, 2\}$ et que les polynômes minimaux $\pi_{f_1}$ et $\pi_{f_2}$ sont premiers entre eux. Montrer que $\mathcal{B}(f) = \K[f]$.
""",
        r"Pour la question 2, choisir $x$ tel que $(x, f(x), \dots, f^{n-1}(x))$ soit une base de $E$.",
        r"Pour la question 3, un élément de $\mathcal{B}(f)$ commute avec les projecteurs associés à $E = G_1 \oplus G_2$. Recoller ensuite deux polynômes par le théorème chinois.",
    ),
]
