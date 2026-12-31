CORRIGES = {
    "Nier une phrase écrite avec des quantificateurs": r"""
**1.** $(a)$ : $f$ est majorée. $(b)$ : aucune valeur de $f$ n'est la plus grande, autrement dit $f$ n'a pas de maximum. $(c)$ : $f$ est croissante.

**2.** On échange $\forall$ et $\exists$, puis on nie la propriété finale.

- $\text{non } (a)$ : $\forall M \in \R, \ \exists\, x \in \R, \ f(x) > M$.
- $\text{non } (b)$ : $\exists\, x \in \R, \ \forall y \in \R, \ f(y) \leqslant f(x)$.
- $\text{non } (c)$ : $\exists\, (x, y) \in \R^2, \ x \leqslant y \ \text{ et } \ f(x) > f(y)$.

La négation de $P \implies Q$ est « $P$ et non $Q$ » : ce n'est pas une implication.

**3.** La fonction $\arctan$ convient. Elle est majorée par $\dfrac{\pi}{2}$, d'où $(a)$. Elle est strictement croissante : pour tout réel $x$, le réel $y = x + 1$ vérifie $\arctan y > \arctan x$, d'où $(b)$.

**4.** Non. Soit $f : x \mapsto x^2$. Elle ne vérifie pas $(c)$, car $-1 \leqslant 0$ et $f(-1) > f(0)$. Elle n'est pas décroissante non plus, car $0 \leqslant 1$ et $f(0) < f(1)$.

Ne pas être croissante, c'est décroître entre deux points au moins, pas partout.
""",
    "L'ordre des quantificateurs change-t-il le sens ?": r"""
**1.** Dans $A$, le réel $y$ peut dépendre de $x$. Dans $B$, le même $y$ doit convenir à tous les $x$.

- $x + y = 0$. $A$ est vraie : pour $x$ donné, $y = -x$ convient. $B$ est fausse : un tel $y$ vérifierait $0 + y = 0$ et $1 + y = 0$, donc $y = 0$ et $y = -1$.
- $xy = 0$. $B$ est vraie avec $y = 0$, et $A$ aussi, avec le même $y$.
- $xy = 1$. $A$ est fausse : pour $x = 0$, aucun réel $y$ ne vérifie $0 \cdot y = 1$. $B$ est fausse pour la même raison.

**2.** On suppose $B$ vraie : il existe $y_0 \in \R$ tel que $P(x, y_0)$ soit vraie pour tout $x \in \R$.

Soit $x \in \R$. En prenant $y = y_0$, la propriété $P(x, y)$ est vraie. Donc $A$ est vraie.

**3.** Toutes les suites réelles. Pour $n$ donné, $M = u_n$ convient. Cette phrase ne dit donc rien de la suite : c'est l'ordre des quantificateurs qui donne son sens au mot « majorée ».
""",
    "Analyse et synthèse : les fonctions telles que $2f(x) + f(1 - x) = x^2$": r"""
**1. Analyse.** On suppose que $f$ convient. Soit $x \in \R$. On écrit la relation en $x$, puis en $1 - x$ :

$$\begin{cases} 2f(x) + f(1 - x) = x^2 \\ f(x) + 2f(1 - x) = (1 - x)^2. \end{cases}$$

On élimine $f(1 - x)$ en retranchant la seconde ligne au double de la première :

$$3f(x) = 2x^2 - (1 - x)^2 = x^2 + 2x - 1.$$

Donc, si $f$ existe, $f(x) = \dfrac{x^2 + 2x - 1}{3}$ pour tout $x \in \R$.

**2. Synthèse.** Soit $f$ cette fonction. Pour tout $x \in \R$,

$$2f(x) + f(1 - x) = \frac{2x^2 + 4x - 2 + (1 - x)^2 + 2(1 - x) - 1}{3} = \frac{3x^2}{3} = x^2.$$

La fonction convient. Il y a donc une solution et une seule : $f : x \mapsto \dfrac{x^2 + 2x - 1}{3}$.

**3.** On suppose que $f$ vérifie $f(x) + f(1 - x) = x^2$ pour tout $x$. En remplaçant $x$ par $1 - x$, on obtient $f(1 - x) + f(x) = (1 - x)^2$, donc $x^2 = (1 - x)^2$ pour tout $x \in \R$. C'est faux pour $x = 0$.

Aucune fonction ne convient. L'analyse montre ici qu'il n'y a pas de solution, et la synthèse n'a plus d'objet.
""",
    "Le polynôme de degré au plus 2 qui passe par trois points": r"""
**1.** $L_0$ s'annule en $1$ et en $2$ : $L_0 = \lambda (X - 1)(X - 2)$, et $L_0(-1) = 6\lambda = 1$. On procède de même pour les deux autres :

$$L_0 = \frac{(X - 1)(X - 2)}{6}, \qquad L_1 = -\frac{(X + 1)(X - 2)}{2}, \qquad L_2 = \frac{(X + 1)(X - 1)}{3}.$$

**2.** On pose $P = 4L_0 + 2L_1 + 7L_2$. En $-1$, seul $L_0$ est non nul, et il vaut $1$ : $P(-1) = 4$. De même, $P(1) = 2$ et $P(2) = 7$. On développe :

$$P = \tfrac{2}{3}(X^2 - 3X + 2) - (X^2 - X - 2) + \tfrac{7}{3}(X^2 - 1) = 2X^2 - X + 1.$$

**3.** Soit $Q \in \R_2[X]$ un autre polynôme qui convient. Alors $P - Q$ est de degré au plus $2$ et a trois racines distinctes, $-1$, $1$ et $2$. Il est donc nul, et $Q = P$.

**4.** Un polynôme $Q$ convient si et seulement si $Q - P$ s'annule en $-1$, $1$ et $2$, c'est-à-dire si $(X + 1)(X - 1)(X - 2)$ divise $Q - P$. Les solutions sont les polynômes

$$2X^2 - X + 1 + (X + 1)(X - 1)(X - 2)\, R, \qquad R \in \R[X].$$
""",
    r"Polynômes de Lagrange : la somme $\sum a_i^k L_i$": r"""
On remarque d'abord que, pour tous $i, k \in \{0, \dots, n\}$, $L_i(a_k) = 1$ si $k = i$, et $L_i(a_k) = 0$ sinon. De plus, $\deg L_i = n$.

**1.** Soient $\lambda_0, \dots, \lambda_n$ des réels tels que $\displaystyle\sum_{i=0}^{n} \lambda_i L_i = 0$. En évaluant en $a_k$, il reste $\lambda_k = 0$, et ceci pour tout $k$. La famille est libre. Elle a $n + 1$ éléments dans $\R_n[X]$, de dimension $n + 1$ : c'est une base.

Soit $P \in \R_n[X]$, de coordonnées $(\lambda_0, \dots, \lambda_n)$. En évaluant en $a_k$, on obtient $P(a_k) = \lambda_k$. Ainsi

$$P = \sum_{i=0}^{n} P(a_i)\, L_i.$$

**2.** Pour $k \in \{0, \dots, n\}$, on applique cette formule à $P = X^k$, qui est dans $\R_n[X]$ :

$$\sum_{i=0}^{n} a_i^k L_i = X^k.$$

**3.** On pose $Q = X^{n+1} - \displaystyle\prod_{i=0}^{n} (X - a_i)$. Les termes de degré $n + 1$ se compensent : $Q \in \R_n[X]$. Pour tout $i$, $Q(a_i) = a_i^{n+1}$. La question 1 donne donc $\displaystyle\sum_{i=0}^{n} a_i^{n+1} L_i = Q$.

**4.** On évalue en $0$ :

$$\sum_{i=0}^{n} a_i^{n+1} L_i(0) = -\prod_{i=0}^{n} (-a_i) = (-1)^n \prod_{i=0}^{n} a_i.$$
""",
    "Sous-espace vectoriel ou non ?": r"""
**1.**

- $F_1$ est un sous-espace vectoriel : c'est le noyau de la forme linéaire $(x, y, z) \mapsto x + 2y - z$.
- $F_2$ n'en est pas un : il ne contient pas le vecteur nul.
- $F_3$ n'en est pas un : $(0, 0, -1) \in F_3$, mais son opposé $(0, 0, 1)$ n'y est pas, car $0 + 0 - 1 < 0$.
- $F_4$ n'en est pas un. Les vecteurs $(1, 0, 1)$ et $(1, 1, 0)$ y sont, le premier annulant $x + 2y - z$ et le second $x - y$. Leur somme $(2, 1, 1)$ donne $(2 + 2 - 1)(2 - 1) = 3 \neq 0$. $F_4$ est la réunion de deux plans.

**2.** Les suites convergentes forment un sous-espace vectoriel : la suite nulle converge, et si $(u_n)$ et $(v_n)$ convergent, $(\lambda u_n + \mu v_n)$ converge aussi.

Les suites de limite $1$ n'en forment pas un : la suite nulle n'en est pas une.

Les suites croissantes n'en forment pas un : $(n)$ est croissante, mais $(-n)$ ne l'est pas.

**3.** Si $F \subset G$, alors $F \cup G = G$ est un sous-espace vectoriel. De même si $G \subset F$.

Réciproquement, on suppose que $F \cup G$ est un sous-espace vectoriel et que $F \not\subset G$. Il existe donc $x \in F$ tel que $x \notin G$. On montre que $G \subset F$.

Soit $y \in G$. Les vecteurs $x$ et $y$ sont dans $F \cup G$, donc $x + y$ aussi.

- Si $x + y \in G$, alors $x = (x + y) - y \in G$, ce qui est exclu.
- Donc $x + y \in F$, et $y = (x + y) - x \in F$.

Ainsi $G \subset F$.
""",
    r"Intersection et somme de deux sous-espaces de $\R^4$": r"""
**1.** $(x, y, z, t) \in F$ si et seulement si $z = -x - y$ et $t = x$, c'est-à-dire

$$(x, y, z, t) = x\,(1, 0, -1, 1) + y\,(0, 1, -1, 0).$$

Ces deux vecteurs ne sont pas colinéaires : ils forment une base de $F$, et $\dim F = 2$.

**2.** Soit $v = \alpha (1, 1, 1, 1) + \beta (1, -1, 0, 1) = (\alpha + \beta, \alpha - \beta, \alpha, \alpha + \beta)$ un vecteur de $G$. La condition $x = t$ est vérifiée, et $x + y + z = 3\alpha$. Donc $v \in F$ si et seulement si $\alpha = 0$ :

$$F \cap G = \operatorname{Vect}\big((1, -1, 0, 1)\big).$$

**3.** Les deux vecteurs qui engendrent $G$ ne sont pas colinéaires, donc $\dim G = 2$. La formule de Grassmann donne

$$\dim(F + G) = 2 + 2 - 1 = 3.$$

Tous les vecteurs de $F$ et de $G$ vérifient $x = t$. Donc $F + G$ est inclus dans l'hyperplan d'équation $x = t$, qui est aussi de dimension $3$ : ils sont égaux. Une équation de $F + G$ est $x - t = 0$.

**4.** Non : $F \cap G \neq \{0\}$.

Pour obtenir un supplémentaire de $F$, on complète une base de $F$ en une base de $\R^4$. Le vecteur $(1, 1, 1, 1)$ n'est pas dans $F$ : avec lui, on engendre l'espace $F + G$, de dimension $3$. Le vecteur $(0, 0, 0, 1)$ n'est pas dans $F + G$, car il ne vérifie pas $x = t$. Ainsi

$$\R^4 = F \oplus \operatorname{Vect}\big((1, 1, 1, 1), (0, 0, 0, 1)\big).$$
""",
    "Fonctions paires et fonctions impaires sont supplémentaires": r"""
**1.** La fonction nulle est paire et impaire. Soient $f, g \in \mathcal{P}$ et $\lambda, \mu \in \R$. Pour tout $x$, $(\lambda f + \mu g)(-x) = \lambda f(x) + \mu g(x)$ : la fonction $\lambda f + \mu g$ est paire. On montre de même que $\mathcal{I}$ est un sous-espace vectoriel.

Soit $f \in \mathcal{P} \cap \mathcal{I}$. Pour tout $x$, $f(x) = f(-x) = -f(x)$, donc $f(x) = 0$. Ainsi $\mathcal{P} \cap \mathcal{I} = \{0\}$.

**2. Analyse.** On suppose $f = p + i$, avec $p$ paire et $i$ impaire. Pour tout $x \in \R$,

$$f(x) = p(x) + i(x) \qquad \text{et} \qquad f(-x) = p(x) - i(x).$$

Par somme et par différence, les seules fonctions possibles sont

$$p(x) = \frac{f(x) + f(-x)}{2} \qquad \text{et} \qquad i(x) = \frac{f(x) - f(-x)}{2}.$$

**Synthèse.** La fonction $p$ ainsi définie est paire, $i$ est impaire, et $p + i = f$. Toute fonction $f \in E$ s'écrit donc d'une manière et d'une seule comme somme d'une fonction paire et d'une fonction impaire : $E = \mathcal{P} \oplus \mathcal{I}$.

**3.** Pour $x \mapsto e^x$, on obtient $p(x) = \dfrac{e^x + e^{-x}}{2} = \operatorname{ch} x$ et $i(x) = \dfrac{e^x - e^{-x}}{2} = \operatorname{sh} x$.

Pour $x \mapsto \cos(x + 1)$, la formule d'addition donne la décomposition directement :

$$\cos(x + 1) = \underbrace{\cos 1 \, \cos x}_{\text{paire}} \; \underbrace{- \sin 1 \, \sin x}_{\text{impaire}}.$$

**4.** D'après leurs expressions, $p$ et $i$ sont dérivables, et $f' = p' + i'$. En dérivant $p(-x) = p(x)$, on obtient $-p'(-x) = p'(x)$ : la fonction $p'$ est impaire. En dérivant $i(-x) = -i(x)$, on obtient $i'(-x) = i'(x)$ : la fonction $i'$ est paire.

La partie paire de $f'$ est donc $i'$, et sa partie impaire est $p'$.
""",
    "Projection ou symétrie ? La reconnaître à sa matrice": r"""
**1.** On calcule

$$A^2 = \begin{pmatrix} 2 & -2 \\ 1 & -1 \end{pmatrix} = A, \qquad B^2 = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} = I_2, \qquad C^2 = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}.$$

**2.** $A^2 = A$ : $A$ est la matrice d'une projection $p$. On projette sur $\operatorname{Im} p$, parallèlement à $\operatorname{Ker} p$.

- Les colonnes de $A$ sont $(2, 1)$ et $(-2, -1)$ : $\operatorname{Im} p = \operatorname{Vect}\big((2, 1)\big)$.
- $p(x, y) = 0$ si et seulement si $x = y$ : $\operatorname{Ker} p = \operatorname{Vect}\big((1, 1)\big)$.

**3.** $B^2 = I_2$ : $B$ est la matrice d'une symétrie $s$. On cherche les vecteurs invariants, puis ceux que $s$ change en leur opposé.

- $s(x, y) = (x, y)$ si et seulement si $x = 2y$ : c'est la droite $\operatorname{Vect}\big((2, 1)\big)$.
- $s(x, y) = -(x, y)$ si et seulement si $x = y$ : c'est la droite $\operatorname{Vect}\big((1, 1)\big)$.

$s$ est la symétrie par rapport à $\operatorname{Vect}\big((2, 1)\big)$, parallèlement à $\operatorname{Vect}\big((1, 1)\big)$. La matrice $C$ n'est celle ni d'une projection ni d'une symétrie, puisque $C^2 \neq C$ et $C^2 \neq I_2$.

**4.** On vérifie que $B = 2A - I_2$. Géométriquement, $p$ et $s$ sont associées aux deux mêmes droites. Pour tout vecteur $v$, le projeté $p(v)$ est le milieu de $v$ et de son symétrique $s(v)$ :

$$p(v) = \frac{v + s(v)}{2}, \qquad \text{donc} \qquad s = 2p - \operatorname{Id}.$$
""",
    r"Projection sur un plan de $\R^3$ parallèlement à une droite": r"""
**1.** $P$ est le noyau d'une forme linéaire non nulle, donc $\dim P = 2$, et $\dim D = 1$. Un vecteur $\lambda d$ de $D$ est dans $P$ si et seulement si $\lambda + \lambda - \lambda = 0$, c'est-à-dire $\lambda = 0$. Donc $P \cap D = \{0\}$. Comme $\dim P + \dim D = 3$, on a $\R^3 = P \oplus D$.

**2.** $v - \lambda d = (x - \lambda, y - \lambda, z - \lambda)$ est dans $P$ si et seulement si

$$(x - \lambda) + (y - \lambda) - (z - \lambda) = 0, \qquad \text{c'est-à-dire} \qquad \lambda = x + y - z.$$

La décomposition de $v$ est alors $v = (v - \lambda d) + \lambda d$, et

$$p(v) = v - (x + y - z)\, d = (-y + z, \ -x + z, \ -x - y + 2z).$$

**3.** On lit la matrice sur cette expression :

$$M = \begin{pmatrix} 0 & -1 & 1 \\ -1 & 0 & 1 \\ -1 & -1 & 2 \end{pmatrix}, \qquad \text{et le calcul donne } M^2 = M.$$

**4.** La symétrie $s$ vérifie $s = 2p - \operatorname{Id}$. Sa matrice est

$$2M - I_3 = \begin{pmatrix} -1 & -2 & 2 \\ -2 & -1 & 2 \\ -2 & -2 & 3 \end{pmatrix}.$$

**5.** On se place dans une base formée de deux vecteurs de $P$ et de $d$. La matrice de $p$ y est diagonale, de coefficients $1, 1, 0$, et celle de $s$ est diagonale, de coefficients $1, 1, -1$. La trace et le déterminant ne dépendent pas de la base : la trace de $M$ vaut $2$, et le déterminant de la matrice de $s$ vaut $-1$.
""",
    "À quelle condition la somme de deux projecteurs est-elle un projecteur ?": r"""
**1.** Comme $p^2 = p$ et $q^2 = q$,

$$(p + q)^2 = p^2 + p \circ q + q \circ p + q^2 = (p + q) + (p \circ q + q \circ p).$$

Donc $(p + q)^2 = p + q$ si et seulement si $p \circ q + q \circ p = 0$.

**2.** On compose l'égalité $p \circ q + q \circ p = 0$ par $p$ à gauche, puis à droite :

$$p \circ q + p \circ q \circ p = 0 \qquad \text{et} \qquad p \circ q \circ p + q \circ p = 0.$$

Par différence, $p \circ q = q \circ p$. L'égalité de départ devient $2\, p \circ q = 0$, donc $p \circ q = q \circ p = 0$.

**3. Image.** On a toujours $\operatorname{Im}(p + q) \subset \operatorname{Im} p + \operatorname{Im} q$. Réciproquement, soit $x \in \operatorname{Im} p$. Alors $x = p(x)$ et $q(x) = q(p(x)) = 0$, donc $(p + q)(x) = x$ et $x \in \operatorname{Im}(p + q)$. De même, $\operatorname{Im} q \subset \operatorname{Im}(p + q)$. Ainsi $\operatorname{Im}(p + q) = \operatorname{Im} p + \operatorname{Im} q$.

La somme est directe : si $x \in \operatorname{Im} p \cap \operatorname{Im} q$, alors $x = p(x)$ et $x = q(x)$, donc $x = p(q(x)) = 0$.

**Noyau.** L'inclusion $\operatorname{Ker} p \cap \operatorname{Ker} q \subset \operatorname{Ker}(p + q)$ est claire. Réciproquement, soit $x$ tel que $p(x) + q(x) = 0$. En appliquant $p$, on obtient $p(x) + p(q(x)) = p(x) = 0$, puis $q(x) = 0$. Donc $x \in \operatorname{Ker} p \cap \operatorname{Ker} q$.

**4.** On prend $p = q = \operatorname{Id}$. Alors $p + q = 2 \operatorname{Id}$, et $(2 \operatorname{Id})^2 = 4 \operatorname{Id} \neq 2 \operatorname{Id}$.
""",
    r"Équation d'un hyperplan de $\R^4$ donné par une base": r"""
**1.** Soient $\alpha, \beta, \gamma$ des réels tels que $\alpha a + \beta b + \gamma c = 0$, c'est-à-dire $(\alpha, \alpha + \beta, \beta + \gamma, \gamma) = 0$. Alors $\alpha = \gamma = 0$, puis $\beta = 0$. La famille $(a, b, c)$ est libre, donc $\dim H = 3 = 4 - 1$ : $H$ est un hyperplan.

**2.** On cherche $\varphi(x, y, z, t) = \alpha x + \beta y + \gamma z + \delta t$ qui s'annule sur $a$, $b$ et $c$ : $\alpha + \beta = 0$, $\beta + \gamma = 0$ et $\gamma + \delta = 0$. En prenant $\alpha = 1$, on obtient

$$\varphi(x, y, z, t) = x - y + z - t.$$

Par construction, $H \subset \operatorname{Ker} \varphi$. Ces deux espaces sont de dimension $3$, donc $H = \operatorname{Ker} \varphi$. Une équation de $H$ est $x - y + z - t = 0$.

**3.** $(1, 2, 3, m) \in H$ si et seulement si $1 - 2 + 3 - m = 0$, c'est-à-dire $m = 2$.

**4.** Si $\varphi(u) = 0$, alors $u \in H$. La somme $H + \operatorname{Vect}(u)$ est égale à $H$, donc différente de $\R^4$.

Si $\varphi(u) \neq 0$, un vecteur $\lambda u$ de $H$ vérifie $\lambda \varphi(u) = 0$, donc $\lambda = 0$. Ainsi $H \cap \operatorname{Vect}(u) = \{0\}$. Comme $\dim H + \dim \operatorname{Vect}(u) = 3 + 1 = 4$, on a $\R^4 = H \oplus \operatorname{Vect}(u)$.
""",
    "L'intégrale d'un polynôme à partir de trois de ses valeurs": r"""
**1.** $\varphi$ est à valeurs réelles, et elle est linéaire par linéarité de l'intégrale.

**2.** Les deux membres de l'égalité sont linéaires en $P$. Elle est donc vraie pour tout $P \in \R_2[X]$ si et seulement si elle est vraie pour les vecteurs de la base $(1, X, X^2)$ :

$$\begin{cases} a + b + c = 1 \\ \frac{1}{2} b + c = \frac{1}{2} \\ \frac{1}{4} b + c = \frac{1}{3}. \end{cases}$$

En retranchant la troisième ligne à la deuxième, $\frac{1}{4} b = \frac{1}{6}$, donc $b = \frac{2}{3}$. On en tire $c = \frac{1}{6}$, puis $a = \frac{1}{6}$. Le système a une solution et une seule :

$$\int_0^1 P(t)\,dt = \frac{1}{6} P(0) + \frac{2}{3} P\left(\tfrac{1}{2}\right) + \frac{1}{6} P(1).$$

C'est la formule de Simpson.

**3.** Pour $P = X^3$, l'intégrale vaut $\frac{1}{4}$, et le second membre $\frac{2}{3} \cdot \frac{1}{8} + \frac{1}{6} = \frac{1}{4}$. Par linéarité, la formule reste vraie pour tout polynôme de degré $3$.

Pour $P = X^4$, l'intégrale vaut $\frac{1}{5}$, et le second membre $\frac{2}{3} \cdot \frac{1}{16} + \frac{1}{6} = \frac{5}{24}$. La formule est fausse en degré $4$.
""",
    "Deux formes linéaires de même noyau sont proportionnelles": r"""
**1.** On cherche $\lambda$ tel que $x - \lambda u \in \operatorname{Ker} \varphi$, c'est-à-dire $\varphi(x) - \lambda \varphi(u) = 0$. Comme $\varphi(u) \neq 0$, cela impose et permet

$$\lambda = \frac{\varphi(x)}{\varphi(u)}, \qquad h = x - \frac{\varphi(x)}{\varphi(u)}\, u \in \operatorname{Ker} \varphi.$$

**2.** Soit $x \in E$, écrit comme à la question 1. Le vecteur $h$ est dans $\operatorname{Ker} \varphi = \operatorname{Ker} \psi$, donc $\psi(h) = 0$ et

$$\psi(x) = \lambda\, \psi(u) = \frac{\psi(u)}{\varphi(u)}\, \varphi(x).$$

Ainsi $\psi = k \varphi$, avec $k = \dfrac{\psi(u)}{\varphi(u)}$, qui ne dépend pas de $x$. Comme $\psi$ n'est pas nulle, $k \neq 0$.

**3.** Oui. La question 2 n'utilise que $\psi(h) = 0$ pour $h \in \operatorname{Ker} \varphi$, donc seulement l'inclusion $\operatorname{Ker} \varphi \subset \operatorname{Ker} \psi$. On a encore $\psi = k \varphi$ avec $k \neq 0$, et les deux noyaux sont en fait égaux.

**4.** Les deux noyaux sont des hyperplans, de dimension $n - 1$. Leur somme contient strictement $\operatorname{Ker} \varphi$ : sinon, $\operatorname{Ker} \psi \subset \operatorname{Ker} \varphi$, et ces espaces de même dimension seraient égaux. La somme est donc de dimension $n$. La formule de Grassmann donne

$$\dim(\operatorname{Ker} \varphi \cap \operatorname{Ker} \psi) = (n - 1) + (n - 1) - n = n - 2.$$
""",
    "Changer de base pour calculer les puissances d'une matrice": r"""
**1.** $u$ et $v$ ne sont pas colinéaires : $(u, v)$ est une base de $\R^2$. Les colonnes de $P$ sont les coordonnées de $u$ et de $v$, et $\det P = -1$ :

$$P = \begin{pmatrix} 1 & 2 \\ 1 & 1 \end{pmatrix}, \qquad P^{-1} = \begin{pmatrix} -1 & 2 \\ 1 & -1 \end{pmatrix}.$$

**2.** $f(u) = (4 - 2, 1 + 1) = (2, 2) = 2u$ et $f(v) = (8 - 2, 2 + 1) = (6, 3) = 3v$. Dans la base $(u, v)$, la matrice de $f$ est

$$D = \begin{pmatrix} 2 & 0 \\ 0 & 3 \end{pmatrix}.$$

**3.** La formule de changement de base donne $D = P^{-1} A P$, donc $A = P D P^{-1}$. Par récurrence, $A^n = P D^n P^{-1}$ pour tout $n \in \N$ : c'est vrai pour $n = 0$, et si c'est vrai au rang $n$, alors $A^{n+1} = P D^n P^{-1} P D P^{-1} = P D^{n+1} P^{-1}$. Ainsi

$$A^n = \begin{pmatrix} 2^n & 2 \cdot 3^n \\ 2^n & 3^n \end{pmatrix} \begin{pmatrix} -1 & 2 \\ 1 & -1 \end{pmatrix} = \begin{pmatrix} 2 \cdot 3^n - 2^n & 2^{n+1} - 2 \cdot 3^n \\ 3^n - 2^n & 2^{n+1} - 3^n \end{pmatrix}.$$

Le coefficient demandé est $2 \cdot 3^n - 2^n$. Pour $n = 1$, on retrouve $6 - 2 = 4$.
""",
    "Coordonnées d'un polynôme dans la base $(1, X - 1, (X - 1)^2)$": r"""
**1.** Les trois polynômes de $\mathcal{B}'$ ont des degrés différents, $0$, $1$ et $2$ : ils forment une famille libre de trois vecteurs dans $\R_2[X]$, de dimension $3$, donc une base. Les colonnes de $P$ sont les coordonnées dans $\mathcal{B}$ de $1$, de $X - 1$ et de $(X - 1)^2 = 1 - 2X + X^2$ :

$$P = \begin{pmatrix} 1 & -1 & 1 \\ 0 & 1 & -2 \\ 0 & 0 & 1 \end{pmatrix}.$$

**2.** $P^{-1}$ est la matrice de passage de $\mathcal{B}'$ à $\mathcal{B}$. On écrit donc $1$, $X$ et $X^2$ dans $\mathcal{B}'$ :

$$X = 1 + (X - 1), \qquad X^2 = \big((X - 1) + 1\big)^2 = 1 + 2(X - 1) + (X - 1)^2,$$

$$P^{-1} = \begin{pmatrix} 1 & 1 & 1 \\ 0 & 1 & 2 \\ 0 & 0 & 1 \end{pmatrix}.$$

**3.** Les coordonnées de $Q = 2X^2 - 3X + 5$ dans $\mathcal{B}$ sont $(5, -3, 2)$. Dans $\mathcal{B}'$, ce sont

$$P^{-1} \begin{pmatrix} 5 \\ -3 \\ 2 \end{pmatrix} = \begin{pmatrix} 4 \\ 1 \\ 2 \end{pmatrix}, \qquad \text{donc} \qquad Q = 4 + (X - 1) + 2(X - 1)^2.$$

La formule de Taylor en $1$ donne le même résultat : $Q(1) = 4$, $Q'(1) = 4 - 3 = 1$ et $\dfrac{Q''(1)}{2} = 2$.

**4.** Dans $\mathcal{B}$, les dérivées de $1, X, X^2$ sont $0, 1, 2X$. Dans $\mathcal{B}'$, celles de $1, X - 1, (X - 1)^2$ sont $0, 1, 2(X - 1)$. Dans les deux cas, la matrice est

$$\begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 2 \\ 0 & 0 & 0 \end{pmatrix}.$$
""",
    "Matrices semblables ou non ?": r"""
**1.** Soit $B = P^{-1} A P$.

- Trace : pour toutes matrices carrées, $\operatorname{tr}(MN) = \operatorname{tr}(NM)$. Donc $\operatorname{tr}(P^{-1} \cdot AP) = \operatorname{tr}(AP \cdot P^{-1}) = \operatorname{tr} A$.
- Déterminant : $\det B = \dfrac{1}{\det P} \cdot \det A \cdot \det P = \det A$.
- Rang : multiplier par une matrice inversible, à gauche ou à droite, ne change pas le rang.

**2.**

- Non : les traces sont $3$ et $4$.
- Oui : ce sont les matrices d'un même endomorphisme, dans la base canonique $(e_1, e_2)$ et dans la base $(e_2, e_1)$. On peut prendre $P = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$.
- Oui : avec $P = \begin{pmatrix} 1 & 0 \\ 0 & 5 \end{pmatrix}$,

$$P^{-1} \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} P = \begin{pmatrix} 1 & 0 \\ 0 & \frac{1}{5} \end{pmatrix} \begin{pmatrix} 1 & 5 \\ 0 & 5 \end{pmatrix} = \begin{pmatrix} 1 & 5 \\ 0 & 1 \end{pmatrix}.$$

- Non : pour toute matrice inversible $P$, $P^{-1} I_2 P = I_2$. Seule $I_2$ est semblable à $I_2$.

**3.** Non. Dans le dernier cas, les deux matrices ont pour trace $2$, pour déterminant $1$ et pour rang $2$, et elles ne sont pas semblables. Ces trois nombres servent à prouver que deux matrices ne sont pas semblables, jamais l'inverse.
""",
    "Prolongement par continuité en 0 : quand est-ce possible ?": r"""
**1.** On multiplie par la quantité conjuguée : pour $x \in \,]0, 1]$,

$$f(x) = \frac{(1 + x) - (1 - x)}{x \left(\sqrt{1 + x} + \sqrt{1 - x}\right)} = \frac{2}{\sqrt{1 + x} + \sqrt{1 - x}} \xrightarrow[x \to 0]{} 1.$$

$f$ se prolonge par continuité en posant $f(0) = 1$.

**2.** Comme $1 - \cos x = 2 \sin^2 \dfrac{x}{2}$,

$$g(x) = \frac{1}{2} \left(\frac{\sin(x/2)}{x/2}\right)^2 \xrightarrow[x \to 0]{} \frac{1}{2}.$$

$g$ se prolonge en posant $g(0) = \dfrac{1}{2}$.

**3.** On considère deux suites de limite $0$ : $x_n = \dfrac{1}{2n\pi}$ et $y_n = \dfrac{1}{2n\pi + \pi/2}$, pour $n \geqslant 1$. Alors $h(x_n) = 0$ et $h(y_n) = 1$. La fonction $h$ n'a donc pas de limite en $0$ : elle ne se prolonge pas par continuité.

**4.** Pour tout $x \in \,]0, 1]$, $|k(x)| \leqslant x$. Donc $k(x) \to 0$, et $k$ se prolonge en posant $k(0) = 0$.

**5.** On réduit au même dénominateur : $\ell(x) = \dfrac{\sin x - x}{x \sin x}$. Pour $x \geqslant 0$, on sait que $0 \leqslant x - \sin x \leqslant \dfrac{x^3}{6}$. Donc, pour $x \in \,]0, 1]$,

$$|\ell(x)| \leqslant \frac{x^2}{6 \sin x} = \frac{x}{6} \cdot \frac{x}{\sin x} \xrightarrow[x \to 0]{} 0.$$

$\ell$ se prolonge en posant $\ell(0) = 0$, alors que $\dfrac{1}{x}$ et $\dfrac{1}{\sin x}$ tendent toutes deux vers $+\infty$.
""",
    r"$x \ln x$ et $x^2 \ln x$ : prolongées en 0, sont-elles dérivables ?": r"""
**1.** Par croissances comparées, $x \ln x \to 0$ et $x^2 \ln x \to 0$ quand $x \to 0^+$. On prolonge donc $f$ et $g$ en posant $f(0) = g(0) = 0$.

**2.** Le taux d'accroissement de $f$ en $0$ est, pour $x > 0$,

$$\frac{f(x) - f(0)}{x} = \ln x \xrightarrow[x \to 0^+]{} -\infty.$$

$f$ n'est pas dérivable en $0$. Sa courbe a une demi-tangente verticale à l'origine, dirigée vers le bas.

**3.** Pour $x > 0$, $\dfrac{g(x) - g(0)}{x} = x \ln x \to 0$ : $g$ est dérivable en $0$, et $g'(0) = 0$.

Sur $]0, +\infty[$, $g$ est de classe $\mathcal{C}^1$ comme produit, avec $g'(x) = 2x \ln x + x$. De plus, $g'(x) \to 0 = g'(0)$ quand $x \to 0^+$ : $g'$ est continue en $0$. Donc $g$ est de classe $\mathcal{C}^1$ sur $[0, +\infty[$.

**4.** Non. Pour $x > 0$,

$$\frac{g'(x) - g'(0)}{x} = 2 \ln x + 1 \xrightarrow[x \to 0^+]{} -\infty.$$
""",
    r"Uniformément continue ou non : $\sqrt{x}$, $x^2$, $1/x$ et $\sin(x^2)$": r"""
**1.** $f$ est continue sur $I$ si

$$\forall x \in I, \ \forall \varepsilon > 0, \ \exists\, \delta > 0, \ \forall y \in I, \ |x - y| \leqslant \delta \implies |f(x) - f(y)| \leqslant \varepsilon,$$

et uniformément continue sur $I$ si

$$\forall \varepsilon > 0, \ \exists\, \delta > 0, \ \forall (x, y) \in I^2, \ |x - y| \leqslant \delta \implies |f(x) - f(y)| \leqslant \varepsilon.$$

Dans le premier cas, $\delta$ peut dépendre de $x$. Dans le second, le même $\delta$ convient à tous les points de $I$.

**2.** On peut supposer $x \geqslant y \geqslant 0$. Alors $\sqrt{xy} \geqslant y$, donc

$$\left(\sqrt{x} - \sqrt{y}\right)^2 = x + y - 2\sqrt{xy} \leqslant x + y - 2y = x - y.$$

On prend la racine carrée : $\left|\sqrt{x} - \sqrt{y}\right| \leqslant \sqrt{|x - y|}$. Pour $\varepsilon > 0$, le réel $\delta = \varepsilon^2$ convient donc à tous $x, y \geqslant 0$ : la racine carrée est uniformément continue.

Elle n'est pas lipschitzienne : pour $x > 0$, $\dfrac{\left|\sqrt{x} - \sqrt{0}\right|}{|x - 0|} = \dfrac{1}{\sqrt{x}}$ n'est pas majoré au voisinage de $0$.

**3.** On pose $x_n = n$ et $y_n = n + \dfrac{1}{n}$, pour $n \geqslant 1$. Alors $|x_n - y_n| = \dfrac{1}{n} \to 0$, mais $y_n^2 - x_n^2 = 2 + \dfrac{1}{n^2} \geqslant 2$. Pour $\varepsilon = 1$, aucun $\delta$ ne convient : la fonction carré n'est pas uniformément continue sur $\R$.

Sur un segment, elle est continue, donc uniformément continue d'après le théorème de Heine.

**4.** Sur $]0, 1]$, non : $x_n = \dfrac{1}{n}$ et $y_n = \dfrac{1}{n + 1}$ vérifient $|x_n - y_n| \to 0$, mais $\left|\dfrac{1}{x_n} - \dfrac{1}{y_n}\right| = 1$.

Sur $[1, +\infty[$, oui : $\left|\dfrac{1}{x} - \dfrac{1}{y}\right| = \dfrac{|x - y|}{xy} \leqslant |x - y|$. La fonction y est $1$-lipschitzienne.

**5.** Non. La fonction $x \mapsto \sin(x^2)$ est continue et bornée. On pose $x_n = \sqrt{2n\pi}$ et $y_n = \sqrt{2n\pi + \frac{\pi}{2}}$. Alors

$$y_n - x_n = \frac{\pi/2}{y_n + x_n} \longrightarrow 0, \qquad \text{mais} \qquad \sin(y_n^2) - \sin(x_n^2) = 1.$$
""",
    r"Continue sur $[0, +\infty[$ avec une limite finie : uniformément continue": r"""
**1.** Comme $f(x) \to \ell$, il existe $A \geqslant 0$ tel que, pour tout $x \geqslant A$, $|f(x) - \ell| \leqslant \dfrac{\varepsilon}{2}$. Pour $x, y \geqslant A$,

$$|f(x) - f(y)| \leqslant |f(x) - \ell| + |\ell - f(y)| \leqslant \varepsilon.$$

**2.** $f$ est continue sur le segment $[0, A + 1]$. D'après le théorème de Heine, elle y est uniformément continue : il existe $\delta > 0$ tel que, pour tous $x, y \in [0, A + 1]$, $|x - y| \leqslant \delta$ entraîne $|f(x) - f(y)| \leqslant \varepsilon$.

**3.** On pose $\eta = \min(\delta, 1)$. Soient $x, y \geqslant 0$ tels que $|x - y| \leqslant \eta$.

- Si $x$ et $y$ sont dans $[0, A + 1]$, la question 2 donne $|f(x) - f(y)| \leqslant \varepsilon$.
- Sinon, l'un des deux est strictement supérieur à $A + 1$. Comme $|x - y| \leqslant 1$, l'autre est supérieur à $A$. Tous deux sont donc dans $[A, +\infty[$, et la question 1 donne $|f(x) - f(y)| \leqslant \varepsilon$.

Le réel $\eta$ ne dépend que de $\varepsilon$ : $f$ est uniformément continue sur $[0, +\infty[$. Le segment va jusqu'à $A + 1$, et pas seulement jusqu'à $A$, pour qu'aucun couple ne soit à cheval sur les deux cas.

**4.** Non. La fonction $x \mapsto x$ est uniformément continue sur $[0, +\infty[$ et n'a pas de limite finie. Même bornée, une fonction uniformément continue peut ne pas avoir de limite : c'est le cas de $\cos$, qui est $1$-lipschitzienne.
""",
    "Combien de termes pour calculer $e$ à $10^{-6}$ près ?": r"""
**1.** La fonction exponentielle est de classe $\mathcal{C}^\infty$ et toutes ses dérivées valent $1$ en $0$. À l'ordre $n$, entre $0$ et $1$,

$$e = \sum_{k=0}^{n} \frac{1}{k!} + \int_0^1 \frac{(1 - t)^n}{n!}\, e^t \,dt = S_n + \int_0^1 \frac{(1 - t)^n}{n!}\, e^t \,dt.$$

**2.** Pour $t \in [0, 1]$, $0 \leqslant e^t \leqslant e \leqslant 3$. Donc

$$0 \leqslant e - S_n \leqslant 3 \int_0^1 \frac{(1 - t)^n}{n!}\,dt = \frac{3}{(n + 1)!}.$$

**3.** La majoration garantit la précision voulue si et seulement si $\dfrac{3}{(n + 1)!} \leqslant 10^{-6}$, c'est-à-dire $(n + 1)! \geqslant 3\,000\,000$. Or $9! = 362\,880$ et $10! = 3\,628\,800$. Le plus petit entier est donc $n = 9$ :

$$S_9 = 1 + 1 + \frac{1}{2!} + \dots + \frac{1}{9!} \approx 2{,}718282.$$
""",
    r"$\ln 2 = 1 - \frac{1}{2} + \frac{1}{3} - \cdots$ par la formule de Taylor avec reste intégral": r"""
**1.** $f'(x) = (1 + x)^{-1}$. Par récurrence sur $k \geqslant 1$, on obtient, pour tout $x > -1$,

$$f^{(k)}(x) = \frac{(-1)^{k-1}\,(k - 1)!}{(1 + x)^k}.$$

En effet, si la formule est vraie au rang $k$, on dérive : $f^{(k+1)}(x) = \dfrac{(-1)^{k-1}\,(k - 1)! \cdot (-k)}{(1 + x)^{k+1}} = \dfrac{(-1)^k\, k!}{(1 + x)^{k+1}}$.

**2.** $f$ est de classe $\mathcal{C}^\infty$ sur $[0, 1]$, $f(0) = 0$, et $\dfrac{f^{(k)}(0)}{k!} = \dfrac{(-1)^{k-1}}{k}$ pour $k \geqslant 1$. La formule de Taylor avec reste intégral, entre $0$ et $1$, donne

$$\ln 2 = \sum_{k=1}^{n} \frac{(-1)^{k-1}}{k} + \int_0^1 \frac{(1 - t)^n}{n!} \cdot \frac{(-1)^n\, n!}{(1 + t)^{n+1}}\,dt.$$

Comme $(-1)^{k-1} = (-1)^{k+1}$, c'est la formule demandée.

**3.** Pour $t \in [0, 1]$, $(1 + t)^{n+1} \geqslant 1$. Donc

$$\left| \ln 2 - \sum_{k=1}^{n} \frac{(-1)^{k+1}}{k} \right| = \int_0^1 \frac{(1 - t)^n}{(1 + t)^{n+1}}\,dt \leqslant \int_0^1 (1 - t)^n\,dt = \frac{1}{n + 1}.$$

Ce majorant tend vers $0$ : la série converge, et $\displaystyle\sum_{k=1}^{+\infty} \frac{(-1)^{k+1}}{k} = \ln 2$.

**4.** Oui. Sur $[0, 1]$, $\left|f^{(n+1)}(t)\right| = \dfrac{n!}{(1 + t)^{n+1}} \leqslant n!$. L'inégalité de Taylor-Lagrange majore alors l'erreur par $\dfrac{n!}{(n + 1)!} = \dfrac{1}{n + 1}$, soit la même majoration.
""",
    "Si $f$ et $f''$ sont bornées, alors $f'$ l'est aussi": r"""
**1.** $f$ est de classe $\mathcal{C}^2$ et $|f''| \leqslant M_2$. L'inégalité de Taylor-Lagrange à l'ordre $1$ donne

$$\left|f(x + h) - f(x) - h f'(x)\right| \leqslant \frac{h^2}{2} M_2 \qquad \text{et} \qquad \left|f(x - h) - f(x) + h f'(x)\right| \leqslant \frac{h^2}{2} M_2.$$

On écrit $2h f'(x)$ à l'aide de ces deux quantités :

$$2h f'(x) = \big(f(x + h) - f(x - h)\big) - \big(f(x + h) - f(x) - h f'(x)\big) + \big(f(x - h) - f(x) + h f'(x)\big).$$

Par l'inégalité triangulaire, $2h\,|f'(x)| \leqslant 2M_0 + h^2 M_2$.

**2.** Pour $h = 1$, on obtient $|f'(x)| \leqslant M_0 + \dfrac{M_2}{2}$. Ce majorant ne dépend pas de $x$ : $f'$ est bornée.

**3.** Pour tout $h > 0$, $|f'(x)| \leqslant \varphi(h)$, avec $\varphi(h) = \dfrac{M_0}{h} + \dfrac{h M_2}{2}$. On étudie $\varphi$ sur $]0, +\infty[$ :

$$\varphi'(h) = -\frac{M_0}{h^2} + \frac{M_2}{2},$$

qui est négatif puis positif, et s'annule en $h_0 = \sqrt{\dfrac{2M_0}{M_2}}$. La meilleure majoration est donc

$$|f'(x)| \leqslant \varphi(h_0) = \sqrt{\frac{M_0 M_2}{2}} + \sqrt{\frac{M_0 M_2}{2}} = \sqrt{2 M_0 M_2}.$$

**4.** Pour $f = \sin$, on peut prendre $M_0 = M_2 = 1$. On obtient $|\cos x| \leqslant \sqrt{2}$, alors que la meilleure borne est $1$. La majoration est du bon ordre de grandeur, mais elle n'est pas atteinte ici.
""",
    "Série alternée des $(-1)^{n+1}/n^3$ : une valeur approchée à $10^{-3}$ près": r"""
**1.** **Théorème.** Si $(a_n)$ est une suite décroissante de limite nulle, la série $\sum (-1)^n a_n$ converge.

Ici, $a_n = \dfrac{1}{n^3}$ est décroissante et tend vers $0$ : la série converge. On pouvait aussi remarquer que $|u_n| = \dfrac{1}{n^3}$ est le terme général d'une série de Riemann convergente, d'exposant $3 > 1$ : la série converge absolument.

**2.** Le reste est majoré, en valeur absolue, par le premier terme négligé : $|S - S_n| \leqslant \dfrac{1}{(n + 1)^3}$.

**3.** $\dfrac{1}{(n + 1)^3} \leqslant 10^{-3}$ si et seulement si $n + 1 \geqslant 10$. Le plus petit entier est $n = 9$.

**4.** Le reste $S - S_9$ est du signe de son premier terme, $u_{10} = -\dfrac{1}{1000}$ : il est négatif. Donc $S \leqslant S_9$, et $S_9$ est une valeur approchée par excès.
""",
    "Une série dont les termes changent de signe et tendent vers 0, mais qui diverge": r"""
**1.** Pour $n \geqslant 2$, $\sqrt{n} + (-1)^n \geqslant \sqrt{2} - 1 > 0$ : $u_n$ est bien défini et a le signe de $(-1)^n$. De plus,

$$u_n = \frac{(-1)^n}{\sqrt{n}} \cdot \frac{1}{1 + \frac{(-1)^n}{\sqrt{n}}} \sim \frac{(-1)^n}{\sqrt{n}}, \qquad \text{donc} \qquad u_n \to 0.$$

**2.** On multiplie par la quantité conjuguée. Comme $\big(\sqrt{n} + (-1)^n\big)\big(\sqrt{n} - (-1)^n\big) = n - 1$,

$$u_n = \frac{(-1)^n \big(\sqrt{n} - (-1)^n\big)}{n - 1} = \frac{(-1)^n \sqrt{n}}{n - 1} - \frac{1}{n - 1}.$$

**3.** On pose $a_n = \dfrac{\sqrt{n}}{n - 1}$, et $\varphi(x) = \dfrac{\sqrt{x}}{x - 1}$ pour $x > 1$. On calcule

$$\varphi'(x) = -\frac{x + 1}{2\sqrt{x}\,(x - 1)^2} < 0.$$

La suite $(a_n)$ est donc décroissante, et elle tend vers $0$. D'après le théorème des séries alternées, $\sum (-1)^n a_n$ converge. Or $\sum \dfrac{1}{n - 1}$ diverge, c'est la série harmonique. Une série convergente moins une série divergente : $\sum u_n$ diverge.

La série $\sum \dfrac{(-1)^n}{\sqrt{n}}$, elle, converge d'après le théorème des séries alternées, car $\dfrac{1}{\sqrt{n}}$ décroît vers $0$.

**4.** La suite $(|u_n|)$ n'est pas décroissante. Si $n$ est pair,

$$|u_n| = \frac{1}{\sqrt{n} + 1} < \frac{1}{\sqrt{n + 1} - 1} = |u_{n+1}|.$$

Quant à l'équivalent, il permet de comparer deux séries dont les termes gardent un signe constant. Ici, le signe change : deux termes généraux équivalents peuvent donner une série convergente et une série divergente, et cet exercice en est un exemple.
""",
    r"Une famille indexée par $\N^2$, sommée de deux façons": r"""
**1.** Les $u_{p,q}$ sont positifs : le théorème de Fubini s'applique dans $[0, +\infty]$. Pour $p$ fixé,

$$\sum_{q=0}^{+\infty} \frac{1}{2^{p+q}} = \frac{1}{2^p} \cdot \frac{1}{1 - \frac{1}{2}} = \frac{2}{2^p}, \qquad \text{puis} \qquad S = \sum_{p=0}^{+\infty} \frac{2}{2^p} = 4.$$

La somme est finie : la famille est sommable, et $S = 4$.

**2.** $p$ prend l'une des valeurs $0, 1, \dots, n$, et $q = n - p$ est alors déterminé. Il y a $n + 1$ couples.

**3.** On note $I_n = \{(p, q) \in \N^2 \mid p + q = n\}$. Les $I_n$ forment une partition de $\N^2$. Par sommation par paquets,

$$S = \sum_{n=0}^{+\infty} \ \sum_{(p, q) \in I_n} \frac{1}{2^n} = \sum_{n=0}^{+\infty} \frac{n + 1}{2^n}.$$

**4.** Comme $\displaystyle\sum_{n=0}^{+\infty} \frac{1}{2^n} = 2$,

$$\sum_{n=0}^{+\infty} \frac{n}{2^n} = S - 2 = 2.$$
""",
    "Changer l'ordre de sommation peut changer la somme": r"""
**1.** La ligne $p$ contient $1$ sur la diagonale, puis $-1$ juste à droite :

$$\begin{array}{c|ccccc} & q = 0 & q = 1 & q = 2 & q = 3 & \cdots \\ \hline p = 0 & 1 & -1 & 0 & 0 & \cdots \\ p = 1 & 0 & 1 & -1 & 0 & \cdots \\ p = 2 & 0 & 0 & 1 & -1 & \cdots \\ \vdots & \vdots & \vdots & \vdots & \vdots & \ddots \end{array}$$

**2. Par lignes.** Chaque ligne contient un $1$ et un $-1$ : sa somme est nulle. Donc

$$\sum_{p=0}^{+\infty} \left( \sum_{q=0}^{+\infty} u_{p,q} \right) = 0.$$

**Par colonnes.** La colonne $0$ ne contient que $u_{0,0} = 1$. Pour $q \geqslant 1$, la colonne $q$ contient $u_{q,q} = 1$ et $u_{q-1,q} = -1$ : sa somme est nulle. Donc

$$\sum_{q=0}^{+\infty} \left( \sum_{p=0}^{+\infty} u_{p,q} \right) = 1.$$

**3.** Le théorème de Fubini demande que la famille soit sommable. Or, pour chaque $p$, $\displaystyle\sum_{q=0}^{+\infty} |u_{p,q}| = 2$. La somme de ces nombres sur $p \in \N$ est infinie : la famille n'est pas sommable.

**4.** Pour une famille à termes positifs, on peut toujours sommer par lignes ou par colonnes : les deux résultats sont égaux, finis ou infinis.
""",
    r"Somme des $\zeta(n) - 1$": r"""
**1.** Pour $k \geqslant 2$, c'est une série géométrique de raison $\dfrac{1}{k} \in \,]0, 1[$ :

$$\sum_{n=2}^{+\infty} \frac{1}{k^n} = \frac{1}{k^2} \cdot \frac{1}{1 - \frac{1}{k}} = \frac{1}{k(k - 1)}.$$

**2.** La famille est à termes positifs. D'après le théorème de Fubini, sa somme est

$$\sum_{k=2}^{+\infty} \frac{1}{k(k - 1)} = \sum_{k=2}^{+\infty} \left( \frac{1}{k - 1} - \frac{1}{k} \right) = 1,$$

par télescopage, car $\dfrac{1}{k} \to 0$. Cette somme est finie : la famille est sommable, de somme $1$.

**3.** On somme dans l'autre ordre. Pour $n \geqslant 2$ fixé, $\displaystyle\sum_{k=2}^{+\infty} \frac{1}{k^n} = \zeta(n) - 1$. Le théorème de Fubini donne donc

$$\sum_{n=2}^{+\infty} \big(\zeta(n) - 1\big) = 1.$$

**4.** La famille $\left( \dfrac{(-1)^n}{k^n} \right)_{k \geqslant 2,\, n \geqslant 2}$ est sommable, puisque ses valeurs absolues forment la famille précédente. On peut donc intervertir les sommes :

$$\sum_{n=2}^{+\infty} (-1)^n \big(\zeta(n) - 1\big) = \sum_{k=2}^{+\infty} \sum_{n=2}^{+\infty} \left( -\frac{1}{k} \right)^n = \sum_{k=2}^{+\infty} \frac{1}{k^2} \cdot \frac{1}{1 + \frac{1}{k}} = \sum_{k=2}^{+\infty} \frac{1}{k(k + 1)}.$$

Par télescopage, cette somme vaut $\displaystyle\sum_{k=2}^{+\infty} \left( \frac{1}{k} - \frac{1}{k + 1} \right) = \frac{1}{2}$.
""",
    "Plan tangent à la surface $z = x e^{xy}$": r"""
**1.** $f$ est le produit et la composée de fonctions de classe $\mathcal{C}^1$ (polynômes et exponentielle) : elle est de classe $\mathcal{C}^1$ sur $\R^2$. Pour tout $(x, y)$,

$$\frac{\partial f}{\partial x}(x, y) = (1 + xy)\, e^{xy}, \qquad \frac{\partial f}{\partial y}(x, y) = x^2 e^{xy}.$$

**2.** $f(1, 0) = 1$, $\dfrac{\partial f}{\partial x}(1, 0) = 1$ et $\dfrac{\partial f}{\partial y}(1, 0) = 1$. Quand $(h, k) \to (0, 0)$,

$$f(1 + h, k) = 1 + h + k + o\big(\|(h, k)\|\big).$$

**3.** On garde la partie affine, avec $h = x - 1$ et $k = y$ : $z = 1 + (x - 1) + y$. Une équation du plan tangent est

$$z = x + y.$$

**4.** Le point $(1{,}1\,;\, -0{,}05)$ est proche de $(1, 0)$. On remplace la surface par son plan tangent : $f(1{,}1\,;\, -0{,}05) \approx 1{,}1 - 0{,}05 = 1{,}05$. La valeur exacte est $1{,}1\, e^{-0{,}055} \approx 1{,}041$.
""",
    "Le gradient est orthogonal aux lignes de niveau": r"""
**1.** Pour tout $(x, y)$, $\nabla f(x, y) = (2x + y, \ x + 2y)$. Il est nul si et seulement si $y = -2x$ et $x = -2y = 4x$, donc seulement en $(0, 0)$.

**2.** La fonction $t \mapsto f(x(t), y(t))$ est constante, donc de dérivée nulle. La règle de la chaîne donne, pour tout $t \in I$,

$$\frac{\partial f}{\partial x}(\gamma(t))\, x'(t) + \frac{\partial f}{\partial y}(\gamma(t))\, y'(t) = 0, \qquad \text{c'est-à-dire} \qquad \langle \nabla f(\gamma(t)), \gamma'(t) \rangle = 0.$$

**3.** Au voisinage de $(1, 1)$, on peut résoudre $f(x, y) = 3$ en $y$ : $y = \dfrac{-x + \sqrt{12 - 3x^2}}{2}$, qui vaut $1$ pour $x = 1$. $\Gamma$ y est donc un arc de classe $\mathcal{C}^1$, de vecteur dérivé non nul, auquel la question 2 s'applique.

La tangente en $(1, 1)$ est la droite passant par ce point et orthogonale à $\nabla f(1, 1) = (3, 3)$ :

$$3(x - 1) + 3(y - 1) = 0, \qquad \text{soit} \qquad x + y = 2.$$

**4.** On remplace $y$ par $2 - x$ dans l'équation de $\Gamma$ :

$$x^2 + x(2 - x) + (2 - x)^2 = 3 \iff x^2 - 2x + 1 = 0 \iff (x - 1)^2 = 0.$$

La seule solution est $x = 1$, d'où $y = 1$. La racine double traduit la tangence.
""",
    r"Les fonctions telles que $\frac{\partial f}{\partial x} = \frac{\partial f}{\partial y}$": r"""
**1.** $(x, y) \mapsto x + y$ convient, et $(x, y) \mapsto (x + y)^2$ aussi, puisque ses deux dérivées partielles valent $2(x + y)$.

**2.** La règle de la chaîne donne, au point $(u, v)$,

$$\frac{\partial g}{\partial v}(u, v) = \frac{1}{2}\, \frac{\partial f}{\partial x}\left( \frac{u + v}{2}, \frac{u - v}{2} \right) - \frac{1}{2}\, \frac{\partial f}{\partial y}\left( \frac{u + v}{2}, \frac{u - v}{2} \right) = 0.$$

**3. Analyse.** Pour $u$ fixé, $v \mapsto g(u, v)$ a une dérivée nulle sur $\R$ : elle est constante. On pose $\varphi(u) = g(u, 0)$, qui est de classe $\mathcal{C}^1$. Alors $g(u, v) = \varphi(u)$ pour tout $(u, v)$.

Pour $(x, y) \in \R^2$, on prend $u = x + y$ et $v = x - y$, de sorte que $x = \dfrac{u + v}{2}$ et $y = \dfrac{u - v}{2}$. On obtient $f(x, y) = \varphi(x + y)$.

**Synthèse.** Si $\varphi : \R \to \R$ est de classe $\mathcal{C}^1$, la fonction $f : (x, y) \mapsto \varphi(x + y)$ est de classe $\mathcal{C}^1$, et ses deux dérivées partielles valent $\varphi'(x + y)$. Les solutions sont donc exactement les fonctions $(x, y) \mapsto \varphi(x + y)$, avec $\varphi$ de classe $\mathcal{C}^1$ sur $\R$.

**4.** $f(x, 0) = \varphi(x) = \sin x$. La solution cherchée est $f : (x, y) \mapsto \sin(x + y)$.
""",
    "Un couple de variables aléatoires donné par un tableau": r"""
**1.** Les six nombres sont positifs, et leur somme vaut $\frac{3}{6} + \left( \frac{1}{12} + \frac{3}{12} + \frac{2}{12} \right) = 1$. On obtient les lois marginales en sommant les lignes, puis les colonnes :

$$P(X = 0) = P(X = 1) = \tfrac{1}{2} ; \qquad P(Y = 0) = \tfrac{1}{4}, \quad P(Y = 1) = \tfrac{5}{12}, \quad P(Y = 2) = \tfrac{1}{3}.$$

**2.** Non : $P(X = 0, Y = 0) = \frac{1}{6}$, alors que $P(X = 0)\, P(Y = 0) = \frac{1}{8}$.

**3.** On divise la ligne $X = 1$ par $P(X = 1) = \frac{1}{2}$ :

$$P(Y = 0 \mid X = 1) = \tfrac{1}{6}, \qquad P(Y = 1 \mid X = 1) = \tfrac{1}{2}, \qquad P(Y = 2 \mid X = 1) = \tfrac{1}{3}.$$

**4.** $E(X) = \frac{1}{2}$ et $E(Y) = \frac{5}{12} + \frac{2}{3} = \frac{13}{12}$. Dans $E(XY)$, seuls comptent les cas où $X = 1$ :

$$E(XY) = 1 \cdot \tfrac{1}{4} + 2 \cdot \tfrac{1}{6} = \tfrac{7}{12}, \qquad \operatorname{Cov}(X, Y) = \tfrac{7}{12} - \tfrac{1}{2} \cdot \tfrac{13}{12} = \tfrac{1}{24}.$$

**5.** Pour l'indépendance, chaque case doit être le produit des deux marges :

$$\begin{array}{c|ccc} & Y = 0 & Y = 1 & Y = 2 \\[0.5ex] \hline \rule{0pt}{3.2ex} X = 0 & \tfrac{1}{8} & \tfrac{5}{24} & \tfrac{1}{6} \\[1.6ex] X = 1 & \tfrac{1}{8} & \tfrac{5}{24} & \tfrac{1}{6} \end{array}$$

Les lois marginales ne suffisent donc pas à connaître la loi du couple.
""",
    "Le plus grand et le plus petit de deux dés": r"""
**1.** $(M \leqslant k)$ signifie que les deux dés donnent au plus $k$. Par indépendance, $P(M \leqslant k) = \dfrac{k^2}{36}$, puis

$$P(M = k) = P(M \leqslant k) - P(M \leqslant k - 1) = \frac{k^2 - (k - 1)^2}{36} = \frac{2k - 1}{36}.$$

$$E(M) = \frac{1}{36} \sum_{k=1}^{6} (2k^2 - k) = \frac{2 \cdot 91 - 21}{36} = \frac{161}{36}.$$

**2.** L'un des deux nombres est le maximum, l'autre le minimum : $M + m = U + V$. Comme $E(U + V) = 7$,

$$E(m) = 7 - \frac{161}{36} = \frac{91}{36}.$$

**3.** Soient $i, j \in \{1, \dots, 6\}$.

- Si $i > j$, $(M = i, m = j)$ est réalisé par les deux issues $(i, j)$ et $(j, i)$ : sa probabilité est $\frac{2}{36} = \frac{1}{18}$.
- Si $i = j$, il est réalisé par la seule issue $(i, i)$ : sa probabilité est $\frac{1}{36}$.
- Si $i < j$, il est impossible.

$M$ et $m$ ne sont pas indépendantes : $P(M = 1, m = 2) = 0$, alors que $P(M = 1) \neq 0$ et $P(m = 2) \neq 0$.

**4.** De même, $M \times m = U \times V$. Par indépendance de $U$ et $V$, $E(Mm) = E(U) E(V) = \left( \dfrac{7}{2} \right)^2 = \dfrac{49}{4}$. Donc

$$\operatorname{Cov}(M, m) = \frac{49}{4} - \frac{161}{36} \cdot \frac{91}{36} = \frac{15876 - 14651}{1296} = \frac{1225}{1296}.$$

Le signe positif est attendu : quand le minimum est grand, le maximum l'est aussi.
""",
    "S'écarter de 200 piles en 400 lancers": r"""
**1.** Les lancers sont indépendants et ont chacun une chance sur deux de donner pile : $X$ suit la loi binomiale $\mathcal{B}\left( 400, \frac{1}{2} \right)$. Donc

$$E(X) = 200, \qquad V(X) = 400 \cdot \tfrac{1}{2} \cdot \tfrac{1}{2} = 100.$$

**2.** L'inégalité de Bienaymé-Tchebychev donne

$$P(|X - 200| \geqslant 30) \leqslant \frac{V(X)}{30^2} = \frac{100}{900} = \frac{1}{9}.$$

**3.** $400 - X$ est le nombre de faces. La pièce étant équilibrée, il a la même loi que $X$. Donc

$$P(X \geqslant 230) = P(400 - X \geqslant 230) = P(X \leqslant 170).$$

Les évènements $(X \geqslant 230)$ et $(X \leqslant 170)$ sont incompatibles, de réunion $(|X - 200| \geqslant 30)$. Ainsi $2 P(X \geqslant 230) \leqslant \dfrac{1}{9}$, et $P(X \geqslant 230) \leqslant \dfrac{1}{18}$.

**4.** Pour un écart d'au moins $10$, le majorant est $\dfrac{100}{100} = 1$ : l'inégalité ne dit rien. Elle n'apporte une information que pour un écart supérieur à l'écart type, ici $10$.
""",
    "Trois majorations d'une même probabilité": r"""
$X$ suit la loi binomiale $\mathcal{B}\left( 10, \frac{1}{2} \right)$, donc $E(X) = 5$ et $V(X) = \dfrac{5}{2}$.

**1.** On compte les réponses favorables :

$$P(X \geqslant 9) = \binom{10}{9} \frac{1}{2^{10}} + \binom{10}{10} \frac{1}{2^{10}} = \frac{11}{1024} \approx 0{,}011.$$

**2.** $X$ est positive. L'inégalité de Markov donne $P(X \geqslant 9) \leqslant \dfrac{E(X)}{9} = \dfrac{5}{9} \approx 0{,}56$.

**3.** L'évènement $(X \geqslant 9)$ est inclus dans $(|X - 5| \geqslant 4)$. Donc

$$P(X \geqslant 9) \leqslant P(|X - 5| \geqslant 4) \leqslant \frac{V(X)}{4^2} = \frac{5}{32} \approx 0{,}16.$$

Comme $X$ et $10 - X$ ont la même loi, on peut même diviser ce majorant par $2$ : $P(X \geqslant 9) \leqslant \dfrac{5}{64}$.

**4.** $\dfrac{11}{1024} < \dfrac{5}{32} < \dfrac{5}{9}$. Plus on utilise d'information sur $X$ (son espérance, puis sa variance, puis sa loi), plus le résultat est précis.

Ces inégalités servent quand on ne connaît pas la loi de $X$, ou qu'elle est trop compliquée. Elles sont vraies pour toutes les lois : c'est ce qui permet de démontrer la loi faible des grands nombres.
""",
    "Moyenne ou médiane : les sept salaires d'une entreprise": r"""
**1.** La somme des salaires est $21\,000$ euros : la moyenne est $\dfrac{21\,000}{7} = 3\,000$ euros. La série est rangée et compte sept valeurs : la médiane est la quatrième, $1\,700$ euros.

Six personnes sur sept gagnent moins que la moyenne.

**2.** Le plus haut salaire devient $21\,700$ euros, et la somme $31\,850$ euros. La moyenne passe à $4\,550$ euros. La médiane reste $1\,700$ euros : la quatrième valeur n'a pas changé.

**3.** Avec $100$ euros de plus pour chacun, la moyenne devient $3\,100$ euros et la médiane $1\,800$ euros. L'étendue ne change pas : $10\,850 - 1\,500 = 9\,350$ euros.

Avec une hausse de $2\,\%$, tout est multiplié par $1{,}02$ : la moyenne devient $3\,060$ euros, la médiane $1\,734$ euros et l'étendue $9\,537$ euros.

**4.** La médiane décrit mieux le salaire d'une personne ordinaire : elle n'est pas tirée vers le haut par un seul salaire très élevé. Pour le total à verser, il faut la moyenne : ce total est le produit de la moyenne par l'effectif, $7 \times 3\,000 = 21\,000$ euros. La médiane ne permet pas de le retrouver.
""",
    "Médiane, quartiles et variance à partir d'un tableau d'effectifs": r"""
**1.** On additionne les effectifs de gauche à droite, puis on divise par $50$ :

$$\begin{array}{l|ccccccc} \text{Œufs} & 0 & 1 & 2 & 3 & 4 & 5 & 6 \\ \hline \text{Effectifs cumulés} & 3 & 10 & 22 & 36 & 45 & 49 & 50 \\ \text{Fréquences cumulées} & 0{,}06 & 0{,}20 & 0{,}44 & 0{,}72 & 0{,}90 & 0{,}98 & 1 \end{array}$$

**2.** Le plus grand effectif est $14$, pour $3$ œufs : le mode est $3$. Il y a $50$ valeurs : la médiane est la moyenne de la $25$ᵉ et de la $26$ᵉ. D'après les effectifs cumulés, toutes deux valent $3$. La médiane est $3$.

**3.** Le premier quartile est la plus petite valeur dont la fréquence cumulée atteint $0{,}25$ : $Q_1 = 2$. Le troisième est celle qui atteint $0{,}75$ : $Q_3 = 4$.

La boîte va de $2$ à $4$, avec un trait à la médiane, $3$. Les moustaches vont jusqu'au minimum, $0$, et au maximum, $6$.

**4.** La moyenne est

$$\overline{x} = \frac{0 \cdot 3 + 1 \cdot 7 + 2 \cdot 12 + 3 \cdot 14 + 4 \cdot 9 + 5 \cdot 4 + 6 \cdot 1}{50} = \frac{135}{50} = 2{,}7.$$

La moyenne des carrés est $\dfrac{7 + 48 + 126 + 144 + 100 + 36}{50} = \dfrac{461}{50} = 9{,}22$. D'après la formule de Koenig-Huygens,

$$s_x^2 = 9{,}22 - 2{,}7^2 = 9{,}22 - 7{,}29 = 1{,}93.$$
""",
    "Formule de Koenig-Huygens et changement d'unité": r"""
**1.** On développe le carré :

$$s_x^2 = \frac{1}{n} \sum_{i=1}^{n} \left( x_i^2 - 2 \overline{x}\, x_i + \overline{x}^2 \right) = \frac{1}{n} \sum_{i=1}^{n} x_i^2 - 2 \overline{x} \cdot \overline{x} + \overline{x}^2 = \frac{1}{n} \sum_{i=1}^{n} x_i^2 - \overline{x}^2.$$

**2.** Par linéarité de la somme, $\overline{y} = a \overline{x} + b$. Donc $y_i - \overline{y} = a (x_i - \overline{x})$, et

$$s_y^2 = a^2 s_x^2, \qquad s_y = |a|\, s_x.$$

Ajouter une constante ne change pas la dispersion.

**3.** On applique la question 2 avec $a = 1{,}8$ et $b = 32$. La moyenne est $1{,}8 \times 15 + 32 = 59$ degrés Fahrenheit, et l'écart type $1{,}8 \times 4 = 7{,}2$ degrés Fahrenheit.

**4.** La série $(x_i - m)$ a pour moyenne $\overline{x} - m$ et pour variance $s_x^2$, d'après la question 2. La question 1, appliquée à cette série, donne

$$s_x^2 = \frac{1}{n} \sum_{i=1}^{n} (x_i - m)^2 - (\overline{x} - m)^2,$$

d'où la formule. Cette quantité est la plus petite quand $(\overline{x} - m)^2$ est nul, c'est-à-dire pour $m = \overline{x}$. Elle vaut alors $s_x^2$.
""",
    "Réunir deux groupes : la variance totale n'est pas la moyenne des variances": r"""
**1.** La somme des notes est $20 \times 12 + 30 \times 10 = 540$. La moyenne est $\dfrac{540}{50} = 10{,}8$. Ce n'est pas $11$, la moyenne de $12$ et de $10$ : le second groupe est plus nombreux, et compte davantage.

**2.** La formule de Koenig-Huygens s'écrit : moyenne des carrés $=$ variance $+$ carré de la moyenne.

- Premier groupe : $4 + 12^2 = 148$.
- Second groupe : $9 + 10^2 = 109$.

**3.** La moyenne des carrés des $50$ notes est $\dfrac{20 \times 148 + 30 \times 109}{50} = \dfrac{6\,230}{50} = 124{,}6$. La variance est donc

$$124{,}6 - 10{,}8^2 = 124{,}6 - 116{,}64 = 7{,}96.$$

**4.** La moyenne des variances est $\dfrac{20 \times 4 + 30 \times 9}{50} = 7$. La variance des moyennes est

$$\frac{20 \times (12 - 10{,}8)^2 + 30 \times (10 - 10{,}8)^2}{50} = \frac{28{,}8 + 19{,}2}{50} = 0{,}96.$$

On retrouve $7 + 0{,}96 = 7{,}96$.

**5.** Le second terme est une somme de carrés affectés de coefficients strictement positifs. Il est nul si et seulement si les deux groupes ont la même moyenne.
""",
    "Covariance, corrélation et droite de régression pour cinq points": r"""
**1.** $\overline{x} = 3$ et $\overline{y} = \dfrac{25}{5} = 5$. Le point moyen est $(3, 5)$. Les cinq points sont presque alignés.

**2.** Avec la formule de Koenig-Huygens,

$$s_x^2 = \frac{55}{5} - 3^2 = 2, \qquad s_y^2 = \frac{155}{5} - 5^2 = 6, \qquad s_{xy} = \frac{92}{5} - 3 \times 5 = 3{,}4.$$

**3.** $r_{xy} = \dfrac{3{,}4}{\sqrt{2} \sqrt{6}} \approx 0{,}98$. Ce nombre est proche de $1$ et le nuage est allongé : un ajustement affine est justifié.

**4.** La pente est $a = \dfrac{s_{xy}}{s_x^2} = 1{,}7$, et $b = \overline{y} - a \overline{x} = 5 - 5{,}1 = -0{,}1$. La droite de régression est

$$y = 1{,}7\,x - 0{,}1.$$

Pour $x = 3$, on trouve $y = 5{,}1 - 0{,}1 = 5$ : elle passe par le point moyen.

**5.** Pour $x = 3{,}5$, la droite prévoit $y = 5{,}95 - 0{,}1 = 5{,}85$. Pour $x = 50$, on ne peut pas s'en servir : cette valeur est très loin des mesures, faites entre $1$ et $5$. Rien ne dit que la relation reste affine jusque-là.
""",
    "Le coefficient de corrélation est compris entre −1 et 1": r"""
**1.** La moyenne de la série $(t x_i + y_i)$ est $t \overline{x} + \overline{y}$. Donc

$$V(t) = \frac{1}{n} \sum_{i=1}^{n} \big( t (x_i - \overline{x}) + (y_i - \overline{y}) \big)^2 = s_x^2\, t^2 + 2 s_{xy}\, t + s_y^2.$$

**2.** $V(t)$ est une variance : elle est positive pour tout $t \in \R$. C'est un trinôme en $t$, car $s_x^2 \neq 0$, et il ne change pas de signe. Son discriminant est donc négatif ou nul :

$$4 s_{xy}^2 - 4 s_x^2 s_y^2 \leqslant 0, \qquad \text{d'où} \qquad s_{xy}^2 \leqslant s_x^2 s_y^2.$$

On prend la racine carrée et on divise par $s_x s_y > 0$ : $|r_{xy}| = \dfrac{|s_{xy}|}{s_x s_y} \leqslant 1$.

**3.** $|r_{xy}| = 1$ si et seulement si le discriminant est nul, donc, puisqu'il n'est jamais strictement positif, si et seulement si $V$ s'annule en un réel $t_0$.

Une variance est nulle si et seulement si la série est constante. Donc $V(t_0) = 0$ signifie qu'il existe $c \in \R$ tel que $y_i = -t_0 x_i + c$ pour tout $i$ : les points sont alignés. Réciproquement, si les points sont alignés, la droite n'est pas verticale, car $s_x^2 \neq 0$. On a alors $y_i = a x_i + b$ pour tout $i$, et $V(-a) = 0$.

**4.** Les abscisses ont pour moyenne $0$, et les ordonnées sont $4, 1, 0, 1, 4$. Donc

$$s_{xy} = \frac{-8 - 1 + 0 + 1 + 8}{5} - 0 = 0, \qquad r_{xy} = 0.$$

Pourtant, $y$ est déterminé par $x$. Un coefficient de corrélation nul signifie qu'il n'y a pas de tendance affine, pas qu'il n'y a aucun lien.
""",
    "Ajuster une décroissance exponentielle en passant au logarithme": r"""
**1.** Si $y = C e^{-kt}$, avec $C > 0$, alors $z = \ln y = \ln C - kt$. Les points $(t_i, z_i)$ sont alors alignés, et un ajustement affine donne $k$ et $\ln C$.

**2.** On calcule $\overline{t} = 1{,}5$ et $\overline{z} = \dfrac{12{,}4}{4} = 3{,}1$, puis

$$s_t^2 = \frac{0 + 1 + 4 + 9}{4} - 1{,}5^2 = 1{,}25, \qquad s_{tz} = \frac{0 + 3{,}4 + 5{,}8 + 6}{4} - 1{,}5 \times 3{,}1 = 3{,}8 - 4{,}65 = -0{,}85.$$

La pente est $\dfrac{-0{,}85}{1{,}25} = -0{,}68$, et l'ordonnée à l'origine $3{,}1 + 0{,}68 \times 1{,}5 = 4{,}12$. La droite est

$$z = -0{,}68\,t + 4{,}12.$$

**3.** On identifie : $k = 0{,}68$ par heure et $C = e^{4{,}12} \approx 62$ milligrammes par litre.

La concentration est divisée par $2$ au bout d'un temps $T$ tel que $e^{-kT} = \dfrac{1}{2}$, soit $T = \dfrac{\ln 2}{k} \approx 1{,}02$ heure, un peu plus d'une heure.

**4.** Non. Elle rend minimale la somme des carrés des écarts entre les logarithmes, $\displaystyle\sum_i (z_i - \ln C + k t_i)^2$. Les écarts sur $y$ n'y ont pas le même poids : une petite concentration compte autant qu'une grande. Minimiser $\displaystyle\sum_i (y_i - C e^{-k t_i})^2$ donnerait d'autres valeurs de $C$ et de $k$.
""",
    "Pourquoi la droite de régression est celle des moindres carrés": r"""
**1.** Soit $z_i = y_i - a x_i$. Sa moyenne est $\overline{z} = \overline{y} - a \overline{x}$. La moyenne des $(z_i - b)^2$ est la variance de $z$ plus $(\overline{z} - b)^2$ :

$$S(a, b) = s_z^2 + (\overline{y} - a \overline{x} - b)^2.$$

De plus, $z_i - \overline{z} = (y_i - \overline{y}) - a (x_i - \overline{x})$. En développant le carré et en prenant la moyenne, $s_z^2 = s_y^2 - 2a s_{xy} + a^2 s_x^2$, d'où la formule.

**2.** On met le trinôme en $a$ sous forme canonique :

$$a^2 s_x^2 - 2a s_{xy} + s_y^2 = s_x^2 \left( a - \frac{s_{xy}}{s_x^2} \right)^2 + s_y^2 - \frac{s_{xy}^2}{s_x^2}.$$

Comme $r_{xy}^2 = \dfrac{s_{xy}^2}{s_x^2 s_y^2}$, le dernier terme est $\dfrac{s_{xy}^2}{s_x^2} = r_{xy}^2 s_y^2$. On obtient la formule demandée.

**3.** Les deux premiers termes sont des carrés, positifs, et le troisième ne dépend ni de $a$ ni de $b$. La somme est minimale si et seulement si les deux carrés sont nuls :

$$a = \frac{s_{xy}}{s_x^2}, \qquad b = \overline{y} - a \overline{x}.$$

C'est la droite de régression de $y$ en $x$. Le minimum vaut $s_y^2 (1 - r_{xy}^2)$.

**4.** Sans tenir compte de $x$, l'écart quadratique moyen est la variance $s_y^2$. Avec la droite, il reste $s_y^2 (1 - r_{xy}^2)$. Le nombre $r_{xy}^2$ est donc la part de la variance de $y$ que l'ajustement affine explique : elle vaut $1$ si les points sont alignés, et $0$ si la droite n'apporte rien.
""",
}
