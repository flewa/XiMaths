"""Douzième lot : oraux des Mines et de Centrale, espaces euclidiens et topologie.

Même recueil que le lot 11. Corrigés au passage dans ce lot :

- endomorphisme normal : l'hypothèse est $A^\\top A = A A^\\top$ (le recueil répétait $A^\\top A$) ;
- matrice tridiagonale : la plus petite valeur propre est inférieure ou égale à $k - 1$, pas supérieure,
  et il faut $n \\geq 2$ ;
- projection sur un convexe : la caractérisation porte sur $y$, pas sur $p(x)$ ;
- rayon spectral : c'est le maximum des modules des valeurs propres ;
- maximum de $\\operatorname{tr}(M^\\top U)$ sur le groupe orthogonal : la conclusion attendue est précisée.
"""

from .oraux import oral

EXERCISES = [
    # ------------------------------------------------------------------ espaces euclidiens
    oral(
        r"Quand deux rotations de l'espace commutent-elles ?", "Mines", 2025, 3, "espaces-euclidiens geometrie-plan-espace",
        r"""
Soit $(E, \langle \cdot, \cdot \rangle)$ un espace euclidien de dimension $3$. Soient $f, g \in SO(E)$.

1. On suppose qu'il existe $x \in E \setminus \{0\}$ tel que $f(x) = g(x) = x$. Montrer que $f$ et $g$ commutent.
2. On suppose que $f$ et $g$ commutent. Montrer que l'une des deux propositions suivantes est vraie :
   - il existe $x \in E \setminus \{0\}$ tel que $f(x) = g(x) = x$ ;
   - $f$ et $g$ sont des symétries orthogonales par rapport à deux droites orthogonales entre elles.
""",
        r"Pour la question 1, étudier les endomorphismes induits par $f$ et $g$ sur le plan $x^{\perp}$.",
        r"Pour la question 2, si $f \neq \mathrm{id}$, son axe est stable par $g$ : que peut valoir $g$ sur cet axe ?",
    ),
    oral(
        r"$\|x\|^2 = \sum \langle x, e_k \rangle^2$ : une base orthonormée", "Mines", 2012, 2, "espaces-euclidiens",
        r"""
Soient $(E, \langle \cdot, \cdot \rangle)$ un espace euclidien de dimension $n$, $p \leqslant n$ et $(e_1, \dots, e_p)$ une famille de vecteurs de $E$. On suppose que, pour tout $x \in E$, $\|x\|^2 = \displaystyle\sum_{k=1}^{p} \langle x, e_k \rangle^2$.

1. Montrer que $E = \operatorname{Vect}(e_1, \dots, e_p)$ et que $p = n$. Montrer que $\|e_i\| \leqslant 1$ pour tout $i$.
2. Soit $i \in [\![1, n]\!]$. Montrer que $e_i$ est orthogonal à tous les $e_k$ pour $k \neq i$, puis que $\|e_i\| = 1$. En déduire que $(e_1, \dots, e_n)$ est une base orthonormée.
""",
        r"Pour la première partie, prendre $x$ orthogonal à tous les $e_k$.",
        r"Pour la question 2, appliquer l'hypothèse à un vecteur non nul orthogonal à tous les $e_k$ avec $k \neq i$ : que vaut alors $\|e_i\|$ ?",
    ),
    oral(
        r"Méthode des moindres carrés : $A^\top A x = A^\top b$", "Mines", 2025, 2, "espaces-euclidiens",
        r"""
On munit $\R^n$ et $\R^p$ de leur structure euclidienne canonique. Soient $A \in \mathcal{M}_{n,p}(\R)$ avec $n \geqslant p$ et $b \in \R^n$. On suppose que $\operatorname{rg}(A) = p$.

1. Montrer que la fonction $f : x \in \R^p \mapsto \|Ax - b\|_2$ admet un minimum sur $\R^p$, atteint en un unique $x_0 \in \R^p$.
2. Montrer que $x_0$ est l'unique solution de $A^{\top} A x = A^{\top} b$.
""",
        r"Le vecteur $Ax$ décrit un sous-espace vectoriel de $\R^n$ : interpréter le minimum comme une distance.",
        r"Traduire que $Ax_0 - b$ est orthogonal à toutes les colonnes de $A$.",
    ),
    oral(
        r"Un sous-espace fermé de $\R[X]$ différent de son double orthogonal", "Centrale", 2018, 3, "espaces-euclidiens espaces-vectoriels-normes",
        r"""
Soit $\varphi : (P, Q) \in \R[X]^2 \mapsto P(0)Q(0) + \displaystyle\int_0^1 P(t)Q(t)\,\mathrm{d}t$.

1. Montrer que $\varphi$ est un produit scalaire. On se place désormais dans l'espace préhilbertien $(\R[X], \varphi)$.
2. Soit $F$ un sous-espace vectoriel de $\R[X]$. Montrer que $\overline{F} \subset (F^{\perp})^{\perp}$.
3. On pose $F = \{Q \in \R[X] \mid Q(0) = 0\}$. Montrer que l'inclusion précédente est stricte.
""",
        r"Pour la question 3, déterminer $F^{\perp}$ en testant l'orthogonalité avec $XP$, où $P \in F^{\perp}$.",
        r"L'application $Q \mapsto Q(0)$ est-elle continue pour la norme associée à $\varphi$ ?",
    ),
    oral(
        r"Transformation de Cayley d'une matrice orthogonale", "Centrale", 2024, 4, "espaces-euclidiens determinants",
        r"""
Soit $n \in \N^*$. On note $\Omega = \{M \in \mathcal{M}_n(\R) \mid I_n + M \in \mathrm{GL}_n(\R)\}$.

1. Montrer que $(\mathcal{O}_n(\R), \times)$ est un groupe.
2. Montrer que $\mathcal{A}_n(\R) \subset \Omega$.
3. On pose $f : M \in \Omega \mapsto (I_n - M)(I_n + M)^{-1}$. Montrer que, pour tout $M \in \mathcal{O}_n(\R) \cap \Omega$, $f(M) \in \mathcal{A}_n(\R)$ et $f(f(M)) = M$.
4. Montrer que, pour tout $M \in \mathcal{M}_n(\R)$, il existe une matrice diagonale $J$ à coefficients diagonaux dans $\{-1, 1\}$ telle que $\det(M + J) \neq 0$.
5. Soit $M \in \mathcal{O}_n(\R)$. Montrer qu'il existe une matrice diagonale $J$ à coefficients diagonaux dans $\{-1, 1\}$ et $A \in \mathcal{A}_n(\R)$ telles que $M = Jf(A)$.
""",
        r"Pour la question 2, si $AX = -X$ avec $A$ antisymétrique, calculer $X^{\top} A X$.",
        r"Pour la question 4, faire une récurrence sur $n$ et comparer deux déterminants.",
        r"Pour la question 5, remarquer que $M + J = J(JM + I_n)$.",
    ),
    oral(
        r"Polynômes d'Hermite : série génératrice et orthogonalité", "Centrale", 2021, 3, "series-entieres espaces-euclidiens polynomes",
        r"""
1. Montrer qu'il existe une unique suite $(H_n)_{n \in \N}$ de polynômes telle que
   $$\forall (x, t) \in \R^2, \quad \exp\left(xt - \frac{t^2}{2}\right) = \sum_{n=0}^{+\infty} H_n(x) t^n.$$
2. Montrer que, pour tout $n \geqslant 1$, $H_n' = H_{n-1}$ et $(n + 1)H_{n+1} = XH_n - H_{n-1}$.
3. Montrer que les $H_n$ forment une base orthogonale de $\R[X]$ pour le produit scalaire
   $$(P, Q) \mapsto \int_{-\infty}^{+\infty} P(x)Q(x)e^{-x^2/2}\,\mathrm{d}x.$$
""",
        r"Pour la question 1, faire le produit de Cauchy des séries de $e^{xt}$ et de $e^{-t^2/2}$.",
        r"Pour la question 3, vérifier que $(n+1)H_{n+1}(x) e^{-x^2/2}$ est l'opposé de la dérivée de $H_n(x) e^{-x^2/2}$, puis intégrer par parties.",
    ),
    oral(
        r"Matrices normales de taille 3", "Mines", 2024, 3, "espaces-euclidiens reduction",
        r"""
Soit $A \in \mathcal{M}_n(\R)$ telle que $A^{\top} A = A A^{\top}$.

1. Montrer que, si $F$ est un sous-espace de $\R^n$ stable par $A$, alors $F^{\perp}$ est stable par $A^{\top}$.
2. On suppose $n = 3$. Montrer que $A$ est soit diagonalisable, soit semblable à une matrice de la forme
   $$\begin{pmatrix} \lambda & 0 & 0 \\ 0 & \alpha & \beta \\ 0 & -\beta & \alpha \end{pmatrix} \quad \text{avec } \beta \neq 0.$$
""",
        r"Montrer que $\|AX\| = \|A^{\top} X\|$ pour tout $X$, et en déduire que $A$ et $A^{\top}$ ont les mêmes vecteurs propres.",
        r"Pour $n = 3$, $A$ a une valeur propre réelle : se ramener à une matrice normale de taille $2$ dans le plan orthogonal.",
    ),
    oral(
        r"Valeurs propres de $(1 - t)A + tB$ pour deux matrices symétriques", "Mines", 2025, 2, "espaces-euclidiens reduction",
        r"""
Soient $A, B \in \mathcal{S}_n(\R)$. Montrer que, si un intervalle $I$ de $\R$ contient toutes les valeurs propres de $A$ et de $B$, alors $I$ contient également les valeurs propres de $(1 - t)A + tB$ pour tout $t \in [0, 1]$.
""",
        r"Encadrer $X^{\top} A X$ à l'aide de la plus petite et de la plus grande valeur propre de $A$.",
    ),
    oral(
        r"Différentielle de la distance à un sous-espace", "Centrale", 2023, 3, "espaces-euclidiens fonctions-plusieurs-variables",
        r"""
Soient $(E, \langle \cdot, \cdot \rangle)$ un espace préhilbertien réel et $F$ un sous-espace vectoriel de dimension finie de $E$.

1. Pour tout $x \in E$, exprimer la projection orthogonale de $x$ sur $F$ à l'aide d'une base orthonormale de $F$. Justifier la formule.
2. On définit la fonction $d_F : E \setminus F \to \R$, $x \mapsto d(x, F)$. Montrer que $d_F$ est différentiable, et calculer sa différentielle.
""",
        r"Si $p$ est la projection orthogonale sur $F$, $d_F(x) = \|x - p(x)\|$.",
        r"Différentier d'abord $x \mapsto \|x - p(x)\|^2$, puis composer avec la racine carrée.",
    ),
    oral(
        r"Minimum de $\int_0^{+\infty} (x^3 + ax^2 + bx + c)^2 e^{-2x}\,\mathrm{d}x$", "Mines", 2021, 3, "espaces-euclidiens integrales-generalisees",
        r"""
Soit $f : \R^3 \to \R$ la fonction définie par

$$f(a, b, c) = \int_0^{+\infty} \left(x^3 + ax^2 + bx + c\right)^2 e^{-2x}\,\mathrm{d}x.$$

Justifier l'existence de $f$ et trouver son minimum.
""",
        r"Interpréter $f(a, b, c)$ comme le carré d'une distance dans $\R[X]$, pour un produit scalaire bien choisi.",
        r"Se ramener au poids $e^{-x}$ par un changement de variable, puis chercher un polynôme unitaire de degré $3$ orthogonal à $\R_2[X]$ parmi les $e^x \left(x^3 e^{-x}\right)^{(3)}$, à une constante près.",
        answer="9/32",
    ),
    oral(
        r"Inégalité de Hilbert pour les matrices $\left(\frac{1}{i + j + 1}\right)$", "Centrale", 2017, 4, "espaces-euclidiens reduction calcul-integral",
        r"""
Soit $(a_0, \dots, a_n) \in \R^{n+1}$.

1. Pour $p$ et $q$ dans $\Z$, calculer $\displaystyle\int_{-\pi}^{\pi} e^{i(p - q)\theta}\,\mathrm{d}\theta$.
2. Montrer que, pour tout $P \in \R[X]$, $\displaystyle\int_0^{\pi} P(e^{i\theta})e^{i\theta}\,\mathrm{d}\theta = i\int_{-1}^{1} P(t)\,\mathrm{d}t$.
3. Montrer que $\displaystyle\sum_{0 \leqslant i, j \leqslant n} \frac{a_i a_j}{i + j + 1} \leqslant \pi \sum_{k=0}^{n} a_k^2$.
4. Soit $H = (h_{ij})_{0 \leqslant i, j \leqslant n}$ avec $h_{ij} = \dfrac{1}{i + j + 1}$. Montrer que $H$ est diagonalisable et que $\operatorname{Sp} H \subset \,]0, \pi[$.
""",
        r"Pour la question 3, poser $Q = \displaystyle\sum_{k=0}^{n} a_k X^k$, reconnaître $\displaystyle\int_0^1 Q(t)^2\,\mathrm{d}t$ et le majorer par $\displaystyle\int_{-1}^{1} Q(t)^2\,\mathrm{d}t$.",
        r"Appliquer la question 2 à $P = Q^2$, puis la question 1 pour calculer $\displaystyle\int_{-\pi}^{\pi} |Q(e^{i\theta})|^2\,\mathrm{d}\theta$.",
    ),
    oral(
        r"Trouver un endomorphisme $u$ avec $u(x_0) = a$ et $u^*(x_0) = b$", "Mines", 2024, 3, "espaces-euclidiens applications-lineaires",
        r"""
Soit $(a, b, x_0)$ une famille libre d'un espace euclidien $E$. Trouver une condition nécessaire et suffisante pour qu'il existe un endomorphisme $u$ de $E$ tel que $u(x_0) = a$ et $u^*(x_0) = b$.
""",
        r"Calculer $\langle u(x_0), x_0 \rangle$ de deux façons.",
        r"Pour la réciproque, écrire la matrice de $u$ dans une base orthonormée dont le premier vecteur est colinéaire à $x_0$.",
    ),
    oral(
        r"$n + 1$ vecteurs unitaires de même produit scalaire négatif", "Centrale", 2024, 3, "espaces-euclidiens",
        r"""
Soit $E$ un espace euclidien de dimension $n \geqslant 1$.

1. Montrer que, pour tout hyperplan $H$ de $E$, il existe $a \in E$ tel que $H = \operatorname{Vect}(a)^{\perp}$.
2. Soit $(x_0, \dots, x_n)$ une famille de vecteurs unitaires de $E$ telle que $\langle x_i, x_j \rangle = \alpha$ pour tous $i \neq j$, où $\alpha$ est un réel strictement négatif fixé. Déterminer $\alpha$.
3. Montrer l'existence d'une telle famille.
""",
        r"Pour la question 2, la famille $(x_0, \dots, x_n)$ est liée : prendre le produit scalaire d'une relation de dépendance avec chaque $x_i$.",
        r"Pour la question 3, raisonner par récurrence sur la dimension, ou projeter la base canonique de $\R^{n+1}$ sur un hyperplan bien choisi.",
    ),
    oral(
        r"Plus grande valeur propre de la matrice de Hilbert", "Centrale", 2025, 3, "espaces-euclidiens reduction",
        r"""
L'espace $\R^n$ est muni de sa structure euclidienne canonique.

1. Soit $f : [a, b] \to \R$ une fonction continue, positive et telle que $\displaystyle\int_a^b f = 0$. Montrer que $f$ est nulle.
2. Montrer que la matrice $M_n = \left(\dfrac{1}{i + j - 1}\right)_{1 \leqslant i, j \leqslant n}$ est symétrique définie positive.
3. On note $\lambda_{\min}$ (resp. $\lambda_{\max}$) la plus petite (resp. la plus grande) valeur propre de $M_n$. Montrer que $\lambda_{\min}\|x\|^2 \leqslant x^{\top} M_n x \leqslant \lambda_{\max}\|x\|^2$ pour tout $x \in \R^n$.
4. On note $F$ le sous-espace propre de $M_n$ associé à $\lambda_{\max}$. Montrer que, si $x \in F$, toutes les coordonnées de $x$ sont de même signe.
5. Déterminer $\dim F$.
""",
        r"Pour la question 2, $\dfrac{1}{i + j - 1} = \displaystyle\int_0^1 t^{i+j-2}\,\mathrm{d}t$.",
        r"Pour la question 4, comparer $x^{\top} M_n x$ et $|x|^{\top} M_n |x|$, où $|x|$ est le vecteur des valeurs absolues des coordonnées de $x$.",
        r"Pour la question 5, deux vecteurs non nuls de $F$ peuvent-ils être orthogonaux ?",
    ),
    oral(
        r"L'opérateur de différence $u \mapsto (u_{n+1} - u_n)$ sur les suites", "Mines", 2023, 4, "reduction espaces-euclidiens series-numeriques",
        r"""
Soient $E$ le $\R$-espace vectoriel des suites réelles et $D : u \in E \mapsto (u_{n+1} - u_n)_{n \in \N}$.

1. Vérifier que $D$ est un endomorphisme de $E$. Est-il injectif ? Surjectif ?
2. Donner les éléments propres de l'endomorphisme $D$.
3. Soit $F$ l'espace des suites réelles de carré sommable. Montrer que $F$ est stable par $D$.
4. On munit $F$ de son produit scalaire usuel. Décrire l'ensemble
   $$H = \left\{\frac{\langle u, D(u) \rangle}{\|u\|^2} \ \middle|\ u \in F \setminus \{0\}\right\}.$$
""",
        r"Pour la question 4, se ramener à $\displaystyle\sum u_n u_{n+1}$ et l'encadrer avec l'inégalité de Cauchy-Schwarz. Les bornes sont-elles atteintes ?",
        r"Tester les suites géométriques $u_n = q^n$ avec $|q| < 1$.",
    ),
    oral(
        r"Endomorphismes du plan qui conservent $xx' - yy'$", "Mines", 2018, 3, "groupes-anneaux reduction calcul-matriciel",
        r"""
On pose $E = \R^2$. Si $f \in \mathcal{L}(E)$, on note $M_f$ la matrice de $f$ dans la base canonique. Soit $B : E \times E \to \R$ l'application qui à $u = (x, y)$ et $v = (x', y')$ associe $B(u, v) = xx' - yy'$. On pose

$$G = \{f \in \mathcal{L}(E) \mid \forall (u, v) \in E \times E, \ B(f(u), f(v)) = B(u, v)\}.$$

1. Montrer que $G$ est un sous-groupe de $(\mathrm{GL}(E), \circ)$.
2. On pose $A = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$. Soit $f \in \mathcal{L}(E)$. Montrer que $f \in G$ si et seulement si $M_f^{\top} A M_f = A$.
3. Décrire l'ensemble $\{M_f \mid f \in G\}$ avec un ou plusieurs paramètres.
4. Soit $f \in G$. Étudier si $f$ est diagonalisable.
""",
        r"Pour la question 3, la relation $a^2 - c^2 = 1$ se paramètre par $a = \pm\operatorname{ch} t$, $c = \operatorname{sh} t$.",
        r"Pour la question 4, distinguer selon le signe du déterminant.",
    ),
    oral(
        r"Exponentielle d'un endomorphisme antisymétrique de $\R^3$", "Mines", None, 3, "espaces-euclidiens reduction geometrie-plan-espace",
        r"""
On munit $\R^3$ de sa structure euclidienne orientée canonique.

1. Soient $a \in \R^3$ et $f : x \mapsto a \wedge x$. Caractériser $g = \exp(f)$.
2. Soit $u \in \mathcal{L}(\R^3)$ antisymétrique. Caractériser $v = \exp(u)$.
""",
        r"Écrire la matrice de $f$ dans une base orthonormée directe dont le premier vecteur est $\dfrac{a}{\|a\|}$.",
        r"Calculer $\exp \begin{pmatrix} 0 & -\theta \\ \theta & 0 \end{pmatrix}$.",
    ),
    oral(
        r"Valeurs propres extrêmes d'une matrice tridiagonale", "Mines", 2024, 2, "reduction espaces-euclidiens",
        r"""
Soient $n \geqslant 2$ et $k$ un réel fixé. On pose

$$A = \begin{pmatrix} k & 1 & 0 & \cdots & 0 \\ 1 & \ddots & \ddots & \ddots & \vdots \\ 0 & \ddots & \ddots & \ddots & 0 \\ \vdots & \ddots & \ddots & \ddots & 1 \\ 0 & \cdots & 0 & 1 & k \end{pmatrix} \in \mathcal{M}_n(\R).$$

Montrer que $\displaystyle\max_{\lambda \in \operatorname{Sp} A} \lambda \geqslant k + 1$ et $\displaystyle\min_{\lambda \in \operatorname{Sp} A} \lambda \leqslant k - 1$.
""",
        r"Pour une matrice symétrique, $X^{\top} A X \leqslant \lambda_{\max}\|X\|^2$ : choisir un vecteur $X$ simple, avec deux coordonnées non nulles.",
    ),
    oral(
        r"Matrices circulantes de taille 3 et rotations", "Mines", 2023, 3, "espaces-euclidiens geometrie-plan-espace polynomes",
        r"""
Soient $a, b, c \in \R$ et $A(a, b, c) = \begin{pmatrix} a & b & c \\ c & a & b \\ b & c & a \end{pmatrix}$.

1. Montrer que $A(a, b, c) \in SO_3(\R)$ si et seulement si $a, b, c$ sont les racines, comptées avec multiplicité, d'un polynôme $X^3 - X^2 + t$, où $t$ appartient à un intervalle $I$ que l'on déterminera.
2. Déterminer une droite et un plan stables par $A(a, b, c)$.
3. Si $A(a, b, c) \in SO_3(\R)$, caractériser l'endomorphisme canoniquement associé.
""",
        r"Traduire l'orthogonalité des lignes, et factoriser le déterminant par $a + b + c$.",
        r"Pour l'intervalle $I$, étudier la fonction $x \mapsto x^2 - x^3$.",
    ),
    oral(
        r"L'ordre $A \preceq B$ sur les matrices symétriques", "Centrale", 2023, 4, "espaces-euclidiens espaces-vectoriels-normes",
        r"""
Pour $(A, B) \in \mathcal{S}_n(\R)^2$, on note $A \preceq B$ si $B - A \in \mathcal{S}_n^+(\R)$.

1. Montrer que l'on définit ainsi une relation d'ordre sur $\mathcal{S}_n(\R)$.
2. Montrer qu'une partie de $\mathcal{S}_n(\R)$ est bornée si et seulement si elle est majorée et minorée pour $\preceq$.
3. Montrer que toute suite croissante majorée pour $\preceq$ converge.
4. Soient $A$ et $B$ dans $\mathcal{S}_n^{++}(\R)$. Montrer que $A \preceq B \implies B^{-1} \preceq A^{-1}$.
""",
        r"Pour la question 3, étudier les suites réelles $\left(x^{\top} A_k x\right)_k$, puis retrouver les coefficients de $A_k$.",
        r"Pour la question 4, traiter d'abord le cas $B = I_n$, puis s'y ramener à l'aide d'une racine carrée de $B$.",
    ),
    oral(
        r"Endomorphismes de la forme $v \circ v^* - v^* \circ v$", "Centrale", None, 5, "espaces-euclidiens reduction",
        r"""
Soient $E$ un espace euclidien de dimension $n \geqslant 2$ et $u \in \mathcal{L}(E)$.

1. On suppose que $u = v \circ v^* - v^* \circ v$ pour un certain $v \in \mathcal{L}(E)$. Montrer que $u$ est autoadjoint et que $\operatorname{tr} u = 0$.
2. On suppose que $n = 2$ et que $u$ est autoadjoint de trace nulle. Montrer qu'il existe une base orthonormée de $E$ dans laquelle la matrice de $u$ s'écrit $\begin{pmatrix} 0 & \alpha \\ \alpha & 0 \end{pmatrix}$. En déduire qu'il existe $v \in \mathcal{L}(E)$ tel que $u = v \circ v^* - v^* \circ v$.
3. On revient à $n$ quelconque et on suppose que $u$ est autoadjoint de trace nulle. Montrer qu'il existe $e$ unitaire tel que $\langle e, u(e) \rangle = 0$. En déduire qu'il existe une base orthonormée de $E$ dans laquelle la matrice de $u$ est $\begin{pmatrix} 0 & L \\ L^{\top} & B \end{pmatrix}$, où $L \in \mathcal{M}_{1,n-1}(\R)$ et $B \in \mathcal{M}_{n-1}(\R)$.
4. Montrer qu'il existe $v \in \mathcal{L}(E)$ tel que $u = v \circ v^* - v^* \circ v$.
""",
        r"Pour la question 3, faire la somme des $\langle e_i, u(e_i) \rangle$ sur une base orthonormée de vecteurs propres, ou utiliser la connexité de la sphère unité.",
        r"Pour la question 4, itérer la question 3 pour obtenir une base orthonormée où la diagonale de $u$ est nulle. Chercher ensuite $v = d + w$, avec $d$ diagonal dans cette base et $w$ antisymétrique.",
    ),
    oral(
        r"Réduction de la matrice $AB^\top + BA^\top$", "Mines", 2024, 3, "reduction espaces-euclidiens",
        r"""
Soit $n \geqslant 3$. Soient $A, B \in \R^n$ deux colonnes non colinéaires. On pose $M = AB^{\top} + BA^{\top}$.

1. Montrer que $M$ est diagonalisable.
2. Déterminer $\operatorname{rg} M$.
3. Déterminer les valeurs propres et les sous-espaces propres de $M$.
""",
        r"L'image de $M$ est contenue dans $\operatorname{Vect}(A, B)$ : écrire la matrice de l'endomorphisme induit sur ce plan.",
        r"Chercher les vecteurs propres sous la forme $\|B\|A \pm \|A\|B$.",
    ),
    oral(
        r"Maximum de $\operatorname{tr}(M^\top U)$ sur le groupe orthogonal", "Centrale", 2025, 4, "espaces-euclidiens fonctions-plusieurs-variables",
        r"""
1. Énoncer le théorème spectral. Définir l'ensemble $\mathcal{S}_n^+(\R)$ et montrer qu'une matrice symétrique réelle est dans $\mathcal{S}_n^+(\R)$ si et seulement si son spectre est positif.
2. On fixe $M \in \mathcal{M}_n(\R)$ et on pose $\varphi : U \in \mathcal{O}_n(\R) \mapsto \operatorname{tr}(M^{\top} U)$. Montrer que $\varphi$ admet un maximum, atteint en une matrice $U_0 \in \mathcal{O}_n(\R)$.
3. On fixe $A \in \mathcal{A}_n(\R)$ et on pose $\psi : t \in \R \mapsto \varphi(\exp(tA)U_0)$. Montrer que $\psi$ est bien définie, continue, et dérivable en $0$. Donner deux expressions de $\psi'(0)$.
4. En déduire que $S = MU_0^{\top}$ est symétrique, puis qu'elle est positive. Conclure que $M$ est le produit d'une matrice symétrique positive et d'une matrice orthogonale.
""",
        r"Pour la question 4, si $\operatorname{tr}(BA) = 0$ pour toute matrice antisymétrique $A$, que dire de $B$ ?",
        r"Pour la positivité, si $S$ avait une valeur propre strictement négative de vecteur propre unitaire $e$, comparer $\varphi(U_0)$ et $\varphi\left((I_n - 2ee^{\top})U_0\right)$.",
    ),
    # ------------------------------------------------------------------ espaces vectoriels normés, topologie
    oral(
        r"Comparer les normes $|P(a)| + \max|P'|$ sur $\R[X]$", "Mines", 2025, 3, "espaces-vectoriels-normes",
        r"""
Pour $a \in \R$ et $P \in \R[X]$, on pose $N_a(P) = |P(a)| + \max\{|P'(x)| \mid x \in [-1, 1]\}$.

1. Justifier que $N_a$ est une norme sur $\R[X]$.
2. Pour $a, b \in \R$, les normes $N_a$ et $N_b$ sont-elles équivalentes ?
""",
        r"Si $a$ et $b$ sont dans $[-1, 1]$, majorer $|P(a) - P(b)|$ par l'inégalité des accroissements finis.",
        r"Si $a \notin [-1, 1]$, que devient $\dfrac{a^k}{k}$ quand $k \to +\infty$ ?",
    ),
    oral(
        r"Différentielle de $X \mapsto \operatorname{tr}(X^2)$ et inégalité des accroissements finis", "Mines", 2025, 2, "fonctions-plusieurs-variables espaces-vectoriels-normes",
        r"""
On munit $E = \mathcal{M}_n(\R)$ d'une norme sous-multiplicative $\|\cdot\|$.

1. Montrer qu'il existe $C \in \R^+$ tel que, pour tout $X \in E$, $|\operatorname{tr} X| \leqslant C\|X\|$.
2. Montrer que $g : X \mapsto X^2$ est différentiable sur $E$ et calculer sa différentielle.
3. Montrer que $f : X \mapsto \operatorname{tr}(X^2)$ est différentiable sur $E$ et calculer sa différentielle.
4. Montrer que, pour tous $A, B \in E$, $\left|\operatorname{tr}(A^2) - \operatorname{tr}(B^2)\right| \leqslant 2C\max(\|A\|, \|B\|)\,\|A - B\|$.
""",
        r"Développer $(X + H)^2$ : attention, $X$ et $H$ ne commutent pas forcément.",
        r"Pour la question 4, étudier $t \mapsto f(B + t(A - B))$ sur $[0, 1]$.",
    ),
    oral(
        r"La jauge d'un convexe compact symétrique est une norme", "Centrale", 2025, 4, "espaces-vectoriels-normes",
        r"""
Soient $E$ un $\R$-espace vectoriel de dimension finie et $C$ un convexe compact d'intérieur non vide de $E$, symétrique par rapport à $0$. Pour $x \in E$, on pose

$$j_C(x) = \inf\left\{\lambda \in \R_+^* \ \middle|\ \frac{x}{\lambda} \in C\right\},$$

en convenant que $\inf \varnothing = +\infty$.

1. Rappeler la définition d'une norme.
2. Montrer que $j_C$ est à valeurs réelles, positive et homogène, puis que $j_C(x) = 0$ si et seulement si $x = 0$.
3. Montrer que $x \in C$ si et seulement si $j_C(x) \in [0, 1]$.
4. Montrer que, pour tous $x, y \in E$, $j_C(x + y) \leqslant j_C(x) + j_C(y)$.
5. On munit $E$ d'une norme. Montrer l'existence de $f : E \to E$ continue, bijective, telle que $f(C) = \overline{B}(0, 1)$ et $f(C \setminus \mathring{C}) = S(0, 1)$.
""",
        r"Pour la question 2, montrer que $0$ est intérieur à $C$.",
        r"Pour la question 4, soit $\varepsilon > 0$ : poser $x' = \dfrac{x}{j_C(x) + \varepsilon}$, $y' = \dfrac{y}{j_C(y) + \varepsilon}$ et $t = \dfrac{j_C(x) + \varepsilon}{j_C(x) + j_C(y) + 2\varepsilon}$.",
        r"Pour la question 5, chercher $f(x)$ colinéaire à $x$.",
    ),
    oral(
        r"Normes subordonnées sur l'espace des fonctions de classe $C^n$", "Centrale", 2025, 4, "espaces-vectoriels-normes derivation",
        r"""
Pour $n \in \N$, soit $E_n = \mathcal{C}^n([-1, 1], \C)$. Si $f \in E_n$, on pose $\pi_n(f) = \displaystyle\max_{k \in [\![0, n]\!]} \|f^{(k)}\|_{\infty}$.

1. Montrer que $\pi_n$ est une norme sur $E_n$, puis calculer $\pi_n(x \mapsto x^n)$.
2. Si $f \in E_n$, on pose $A_n(f) : x \in [-1, 1] \mapsto xf(x)$. Montrer que $A_n$ est un endomorphisme de $E_n$, continu pour $\pi_n$, et de norme subordonnée $n + 1$.
3. On suppose $n \in \N^*$. Si $f \in E_n$, on pose $B_n(f) : x \in [-1, 1] \mapsto \displaystyle\int_0^1 f'(xt)\,\mathrm{d}t$. Montrer que $B_n$ est une application linéaire de $E_n$ dans $E_{n-1}$. Montrer que $B_n$ est continue pour les normes $\pi_n$ et $\pi_{n-1}$, et de norme subordonnée $1$.
""",
        r"Pour la question 2, utiliser la formule de Leibniz, puis chercher une fonction dont toutes les dérivées sont égales.",
        r"Pour la question 3, dériver sous le signe intégral.",
    ),
    oral(
        r"Deux normes sur l'espace des suites bornées", "Centrale", 2021, 3, "espaces-vectoriels-normes",
        r"""
On note $E$ le $\R$-espace vectoriel des suites réelles bornées. Pour $u \in E$, on note $N_{\infty}(u) = \displaystyle\sup_{n \in \N} |u_n|$ et $N(u) = \displaystyle\sum_{n=0}^{+\infty} \frac{|u_n|}{2^n}$.

1. Montrer que $N_{\infty}$ et $N$ sont des normes sur $E$. Sont-elles équivalentes ?
2. On munit désormais $E$ de la norme $N_{\infty}$. Montrer que l'ensemble des suites nulles à partir d'un certain rang est d'intérieur vide. Quelle est son adhérence ?
3. Déterminer l'intérieur et l'adhérence de l'ensemble des suites à valeurs strictement positives.
""",
        r"Pour la question 1, tester la suite dont tous les termes sont nuls sauf celui de rang $k$.",
        r"Pour la question 3, la suite de terme général $\dfrac{1}{n + 1}$ est-elle intérieure à cet ensemble ?",
    ),
    oral(
        r"Projection sur un convexe compact d'un espace euclidien", "Centrale", 2024, 3, "espaces-euclidiens espaces-vectoriels-normes",
        r"""
1. Énoncer et démontrer le théorème des bornes atteintes.
2. Soient $C$ une partie convexe compacte non vide d'un espace euclidien $E$ et $x \in E$. Montrer l'existence et l'unicité d'un vecteur $p(x) \in C$ tel que $d(x, C) = \|x - p(x)\|$.
3. Soit $y \in C$. Montrer que $y = p(x)$ si et seulement si, pour tout $c \in C$, $\langle x - y, c - y \rangle \leqslant 0$.
4. Montrer que l'application $p$ ainsi définie est continue.
""",
        r"Pour l'unicité, utiliser le milieu de deux solutions et l'identité du parallélogramme.",
        r"Pour la question 3, développer $\|x - (y + t(c - y))\|^2$ pour $t \in [0, 1]$.",
        r"Pour la question 4, appliquer la question 3 en $x$ et en $x'$, puis additionner les deux inégalités.",
    ),
    oral(
        r"L'ensemble des matrices de rang $p$ : connexité, adhérence, intérieur", "Centrale", 2021, 4, "espaces-vectoriels-normes applications-lineaires",
        r"""
Soient $n \in \N^*$ et $p \in \{0, \dots, n\}$. On note $R_p$ l'ensemble des matrices de $\mathcal{M}_n(\C)$ de rang $p$.

1. Soient $M, N \in \mathcal{M}_n(\C)$. Montrer que $M$ et $N$ sont de même rang si et seulement s'il existe $P, Q \in \mathrm{GL}_n(\C)$ telles que $M = PNQ$.
2. Soit $F$ une partie finie de $\C$. Montrer que $\C \setminus F$ est connexe par arcs.
3. Montrer que $R_p$ est connexe par arcs.
4. Déterminer l'adhérence et l'intérieur de $R_p$.
""",
        r"Pour la question 3, montrer d'abord que $\mathrm{GL}_n(\C)$ est connexe par arcs, en étudiant $z \mapsto \det((1 - z)A + zB)$.",
        r"Pour la question 4, le rang est au moins $r$ si et seulement si un déterminant extrait d'ordre $r$ est non nul.",
    ),
    oral(
        r"Lemme de Riesz et sphère unité en dimension infinie", "Centrale", 2023, 4, "espaces-vectoriels-normes",
        r"""
Soit $(E, \|\cdot\|)$ un espace vectoriel normé. Pour $A \subset E$ non vide et $x \in E$, on note $d(x, A) = \inf\{\|x - a\| \mid a \in A\}$.

1. On suppose $A$ fermé. Soit $x \in E$. Montrer que $d(x, A) = 0$ si et seulement si $x \in A$.
2. Soient $F \subsetneq E$ un sous-espace vectoriel fermé de $E$ et $\delta \in \,]0, 1[$. Montrer qu'il existe $x \in E$ unitaire vérifiant $d(x, F) \geqslant \delta$.
3. On suppose $E$ de dimension infinie et on admet que les sous-espaces vectoriels de dimension finie sont fermés. Montrer que la sphère unité n'est pas un compact de $E$.
""",
        r"Pour la question 2, partir de $y \notin F$ et d'un $f \in F$ tel que $\|y - f\| \leqslant \dfrac{d(y, F)}{\delta}$.",
        r"Pour la question 3, construire une suite de vecteurs unitaires dont les distances deux à deux sont minorées.",
    ),
    oral(
        r"Les sous-groupes discrets de $\C^*$", "Centrale", 2019, 5, "groupes-anneaux espaces-vectoriels-normes nombres-complexes",
        r"""
Soit $G$ un sous-groupe de $(\C^*, \times)$ tel que, pour tout $g \in G$, il existe un voisinage $V$ de $g$ dans $\C^*$ tel que $V \cap G = \{g\}$.

1. Montrer que, pour tout compact $K$ de $\C^*$, $G \cap K$ est fini.
2. On note $\mathbb{U}$ le groupe des nombres complexes de module $1$. Montrer que $G \cap \mathbb{U}$ est cyclique.
3. On suppose que $G$ n'est pas contenu dans $\mathbb{U}$. Soit $\Lambda = \{z \in G \mid |z| > 1\}$. Montrer que $\Lambda$ contient un élément de module minimal. En déduire $G$.
""",
        r"Pour la question 1, si $(g_n)$ est une suite injective d'éléments de $G \cap K$ qui converge dans $\C^*$, que dire de $\dfrac{g_{n+1}}{g_n}$ ?",
        r"Pour la question 3, soit $z_0$ un élément de $\Lambda$ de module minimal : diviser un élément de $G$ par une puissance bien choisie de $z_0$.",
    ),
    oral(
        r"Rayon spectral et limite de $N(A^k)^{1/k}$", "Centrale", 2024, 4, "reduction espaces-vectoriels-normes",
        r"""
Si $A \in \mathcal{M}_n(\C)$, on pose $\rho(A) = \max\{|\lambda| \mid \lambda \in \operatorname{Sp}(A)\}$. On munit $\C^n$ d'une norme $\|\cdot\|$ et $\mathcal{M}_n(\C)$ de la norme d'opérateur associée $|\!|\!|\cdot|\!|\!|$.

1. L'application $A \mapsto \rho(A)$ est-elle une norme ?
2. Soit $A \in \mathcal{M}_n(\C)$. Montrer que, pour tout $k \in \N^*$, $\rho(A) \leqslant |\!|\!|A^k|\!|\!|^{1/k}$.
3. Montrer que, pour toute norme $N$ sur $\mathcal{M}_n(\C)$, $N(A^k)^{1/k} \xrightarrow[k \to +\infty]{} \rho(A)$.
""",
        r"Pour la question 3, soit $\varepsilon > 0$ : que peut-on dire des puissances de $\dfrac{A}{\rho(A) + \varepsilon}$ ?",
        r"Les normes sur $\mathcal{M}_n(\C)$ sont équivalentes, et $c^{1/k} \to 1$ pour tout $c > 0$.",
    ),
    oral(
        r"L'ensemble des polynômes unitaires scindés est fermé", "Centrale", 2023, 4, "espaces-vectoriels-normes polynomes",
        r"""
Soient $(E, N)$ et $(E', N')$ deux espaces vectoriels normés. Soit $d \in \N^*$. Pour $P = p_0 + p_1 X + \cdots + p_d X^d \in \R_d[X]$, on pose $\|P\| = \max(|p_0|, \dots, |p_d|)$.

1. Vérifier que l'application $\|\cdot\|$ est une norme sur $\R_d[X]$.
2. Soit $(y_n)_{n \in \N}$ une suite d'éléments de $E$ convergeant vers $\ell \in E$. Montrer que l'ensemble $Y = \{y_n \mid n \in \N\} \cup \{\ell\}$ est compact.
3. Soit $f : E \to E'$ continue telle que, pour tout compact $K$ de $E'$, $f^{-1}(K)$ soit un compact de $E$. Montrer que, si $F$ est un fermé de $E$, alors $f(F)$ est un fermé de $E'$.
4. Soit $P \in \R_d[X]$ un polynôme unitaire. Montrer que, si $x \in \R$ est une racine de $P$ telle que $|x| > 1$, alors $|x| \leqslant \|P\| + 1$. En déduire que l'ensemble des polynômes de degré $d$, unitaires et scindés sur $\R$, est fermé dans $\R_d[X]$.
""",
        r"Pour la question 3, appliquer la question 2 à une suite convergente d'éléments de $f(F)$.",
        r"Pour la question 4, considérer l'application $(x_1, \dots, x_d) \in \R^d \mapsto \displaystyle\prod_{i=1}^{d} (X - x_i)$.",
    ),
    oral(
        r"Norme d'une forme linéaire continue et distance à son noyau", "Mines", 2025, 4, "espaces-vectoriels-normes",
        r"""
Soient $(E, \|\cdot\|)$ un espace vectoriel normé et $f$ une forme linéaire continue non nulle sur $E$. On note $\|f\|_{\mathrm{op}}$ sa norme subordonnée et on fixe $x_0 \in E$ tel que $f(x_0) \neq 0$.

1. Montrer que $\|f\|_{\mathrm{op}} = \dfrac{|f(x_0)|}{d(x_0, \ker f)}$.
2. Montrer que les deux énoncés suivants sont équivalents :
   - il existe $a \in E$ tel que $\|a\| = 1$ et $\|f\|_{\mathrm{op}} = |f(a)|$ ;
   - il existe $y \in \ker f$ tel que $d(x_0, \ker f) = \|x_0 - y\|$.
3. On munit l'espace $E = \mathcal{C}^0([-1, 1], \R)$ de la norme $\|\cdot\|_{\infty}$, et on définit $\Phi : u \in E \mapsto \displaystyle\int_0^1 u(t)\,\mathrm{d}t - \int_{-1}^0 u(t)\,\mathrm{d}t$. Montrer que $\Phi$ est une forme linéaire continue, et calculer $\|\Phi\|_{\mathrm{op}}$.
""",
        r"Tout vecteur $x$ tel que $f(x) \neq 0$ s'écrit $x = \lambda(x_0 - y)$ avec $y \in \ker f$.",
        r"Pour la question 3, approcher la fonction signe par des fonctions continues.",
    ),
    oral(
        r"Les normes $\sup_{[-1, 1]} |PQ|$ sur $\R[X]$", "Mines", 2024, 3, "espaces-vectoriels-normes polynomes",
        r"""
Soit $Q \in \R[X]$ non nul. Pour $P \in \R[X]$, on pose $\|P\|_Q = \displaystyle\sup_{x \in [-1, 1]} |P(x)Q(x)|$.

1. Montrer que $\|\cdot\|_Q$ est une norme sur $\R[X]$.
2. On suppose que $Q$ n'a pas de racine dans $[-1, 1]$. Montrer que $\|\cdot\|_Q$ est équivalente à $\|\cdot\|_1$, la norme associée au polynôme constant égal à $1$.
3. Soit $c \in [-1, 1]$ une racine de $Q$. Trouver $P \in \R[X]$ tel que $P(c) = 1$, $P'(c) = 0$ et, pour tout $x \in [-1, 1] \setminus \{c\}$, $0 \leqslant P(x) < 1$.
4. Montrer que $\|P^n\|_Q \to 0$ quand $n \to +\infty$.
5. À quelle condition sur $Q$ les normes $\|\cdot\|_Q$ et $\|\cdot\|_1$ sont-elles équivalentes ?
""",
        r"Pour la question 3, chercher $P$ de degré $2$, de la forme $1 - k(X - c)^2$.",
        r"Pour la question 4, séparer un petit voisinage de $c$, où $|Q|$ est petit, et le reste du segment, où $P$ est majoré par une constante strictement inférieure à $1$.",
    ),
    oral(
        r"Un sous-espace de fonctions continues où $\|f\|_\infty \leqslant C\|f\|_2$", "Mines", 2023, 4, "espaces-vectoriels-normes espaces-euclidiens",
        r"""
On munit l'espace $E = \mathcal{C}^0([0, 1], \R)$ du produit scalaire défini par $\langle f, g \rangle = \displaystyle\int_0^1 f(t)g(t)\,\mathrm{d}t$ et de la norme associée $\|\cdot\|_2$. Soit $F$ un sous-espace de $E$ tel qu'il existe une constante $C \in \R$ telle que, pour tout $f \in F$, $\|f\|_{\infty} \leqslant C\|f\|_2$.

1. Montrer que $F \neq E$.
2. Soit $(f_1, \dots, f_n)$ une famille orthonormale de $F$. Montrer que, pour tous $a_1, \dots, a_n \in \R$,
   $$\left\|\sum_{i=1}^{n} a_i f_i\right\|_{\infty} \leqslant C\sqrt{\sum_{i=1}^{n} a_i^2}.$$
3. En déduire que $F$ est de dimension finie, majorée par $C^2$.
""",
        r"Pour la question 3, fixer $x \in [0, 1]$ et choisir $a_i = f_i(x)$.",
        r"Intégrer ensuite l'inégalité obtenue entre $0$ et $1$.",
    ),
]
