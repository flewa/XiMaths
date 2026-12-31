CORRIGES = {
    "Le centre d'un $p$-groupe n'est pas trivial": r"""
**1.** $G$ agit sur lui-même par $g \cdot x = g x g^{-1}$. Les orbites sont les classes de conjugaison, et le stabilisateur de $x$ est son centralisateur $C(x)$. L'orbite de $x$ a donc $[G : C(x)]$ éléments.

L'orbite de $x$ est réduite à $\{x\}$ si et seulement si $x$ commute avec tout élément de $G$, c'est-à-dire si $x \in Z(G)$. Les orbites forment une partition de $G$ : en comptant les éléments, on obtient l'équation aux classes.

**2.** Pour chaque $i$, $[G : C(x_i)]$ divise $|G| = p^n$ et n'est pas égal à $1$ : c'est un multiple de $p$. Comme $p$ divise aussi $|G|$, il divise $|Z(G)|$. Donc $|Z(G)| \geq p \geq 2$, et $Z(G) \neq \{e\}$.

**3.** On suppose $G / Z(G)$ engendré par la classe de $a$. Tout élément de $G$ s'écrit $a^k z$, avec $k \in \Z$ et $z \in Z(G)$. Pour deux tels éléments,

$$(a^k z)(a^l z') = a^{k+l} z z' = (a^l z')(a^k z).$$

Donc $G$ est abélien.

Soit $G$ d'ordre $p^2$. D'après la question 2, $|Z(G)|$ vaut $p$ ou $p^2$. S'il valait $p$, $G / Z(G)$ serait d'ordre $p$, donc cyclique, et $G$ serait abélien, d'où $Z(G) = G$ : c'est contradictoire. Donc $|Z(G)| = p^2$ : $G$ est abélien.
""",
    "Formule de Burnside : compter les colliers": r"""
**1.** On note $E = \{(g, x) \in G \times X : g \cdot x = x\}$. En comptant par $g$, $|E| = \displaystyle\sum_{g \in G} |\operatorname{Fix}(g)|$. En comptant par $x$, $|E| = \displaystyle\sum_{x \in X} |\operatorname{Stab}(x)|$.

La relation orbite-stabilisateur donne $|\operatorname{Stab}(x)| = \dfrac{|G|}{|O_x|}$, où $O_x$ est l'orbite de $x$. Donc

$$|E| = |G| \sum_{x \in X} \frac{1}{|O_x|}.$$

Dans cette somme, les éléments d'une même orbite $O$ contribuent pour $|O| \cdot \dfrac{1}{|O|} = 1$. La somme est donc le nombre d'orbites, d'où la formule.

**2.** $X$ est l'ensemble des $2^6$ coloriages des six places, et $G$ est le groupe des six rotations. Un coloriage est fixé par la rotation de $k$ crans si et seulement s'il est constant sur chaque cycle de cette rotation, qui en a $\operatorname{pgcd}(k, 6)$. Le nombre de points fixes est $2^{\operatorname{pgcd}(k, 6)}$ :

$$\begin{array}{c|cccccc} k & 0 & 1 & 2 & 3 & 4 & 5 \\ \hline |\operatorname{Fix}| & 64 & 2 & 4 & 8 & 4 & 2 \end{array}$$

Le nombre de colliers est $\dfrac{64 + 2 + 4 + 8 + 4 + 2}{6} = \dfrac{84}{6} = 14$.
""",
    r"Les sous-groupes du groupe symétrique $\mathfrak{S}_3$": r"""
**1.** $\mathfrak{S}_3$ a $6$ éléments : l'identité, d'ordre $1$ ; les transpositions $(1\ 2)$, $(1\ 3)$ et $(2\ 3)$, d'ordre $2$ ; les cycles $(1\ 2\ 3)$ et $(1\ 3\ 2)$, d'ordre $3$.

$(1\ 2)(1\ 3)$ envoie $1$ sur $3$, tandis que $(1\ 3)(1\ 2)$ envoie $1$ sur $2$ : le groupe n'est pas commutatif.

**2.** D'après le théorème de Lagrange, l'ordre d'un sous-groupe est $1$, $2$, $3$ ou $6$.

- Ordre $1$ : $\{\operatorname{Id}\}$.
- Ordre $2$ : il est engendré par un élément d'ordre $2$. Il y en a trois, $\{\operatorname{Id}, (1\ 2)\}$, $\{\operatorname{Id}, (1\ 3)\}$ et $\{\operatorname{Id}, (2\ 3)\}$.
- Ordre $3$ : il est cyclique, engendré par un élément d'ordre $3$. Il n'y en a qu'un, $\mathfrak{A}_3 = \{\operatorname{Id}, (1\ 2\ 3), (1\ 3\ 2)\}$.
- Ordre $6$ : $\mathfrak{S}_3$.

Il y a donc $6$ sous-groupes.

**3.** $\{\operatorname{Id}\}$ et $\mathfrak{S}_3$ sont distingués. $\mathfrak{A}_3$ l'est aussi : c'est le noyau de la signature. Les sous-groupes d'ordre $2$ ne le sont pas : conjuguer $(1\ 2)$ par $(1\ 3)$ donne $(3\ 2)$, qui n'est pas dans $\{\operatorname{Id}, (1\ 2)\}$. On raisonne de même pour les deux autres.
""",
    r"$(\Z/8\Z)^\times$ n'est pas cyclique, $(\Z/9\Z)^\times$ l'est": r"""
**1.** Les inversibles sont les classes des entiers premiers avec $8$ : $\overline{1}, \overline{3}, \overline{5}, \overline{7}$. Or $3^2 = 9$, $5^2 = 25$ et $7^2 = 49$ sont congrus à $1$ modulo $8$. Donc $\overline{1}$ est d'ordre $1$, et les trois autres sont d'ordre $2$.

Le groupe est d'ordre $4$ et n'a pas d'élément d'ordre $4$ : il n'est pas cyclique.

**2.** Les inversibles de $\Z/9\Z$ sont les classes de $1, 2, 4, 5, 7, 8$ : le groupe est d'ordre $6$. On calcule les puissances de $\overline{2}$ :

$$2^1 \equiv 2, \quad 2^2 \equiv 4, \quad 2^3 \equiv 8, \quad 2^4 \equiv 7, \quad 2^5 \equiv 5, \quad 2^6 \equiv 1 \pmod 9.$$

$\overline{2}$ est d'ordre $6$ : il engendre le groupe, qui est cyclique.
""",
    "Théorème de Cauchy pour les groupes finis, par la preuve de McKay": r"""
**1.** On choisit librement $g_1, \dots, g_{p-1}$ dans $G$. Alors $g_p$ est déterminé : $g_p = (g_1 \cdots g_{p-1})^{-1}$. Donc $|X| = |G|^{p-1}$.

**2.** Si $g_1 g_2 \cdots g_p = e$, on multiplie à gauche par $g_1^{-1}$ et à droite par $g_1$ : $g_2 \cdots g_p g_1 = e$. La permutation circulaire $\sigma$ envoie donc $X$ dans $X$. Comme $\sigma^p = \operatorname{Id}$, on définit une action de $\Z/p\Z$ sur $X$ par $\overline{k} \cdot x = \sigma^k(x)$.

**3.** Le cardinal d'une orbite divise $|\Z/p\Z| = p$, qui est premier : il vaut $1$ ou $p$. On note $f$ le nombre de points fixes et $m$ le nombre d'orbites à $p$ éléments. Alors $|G|^{p-1} = |X| = f + mp$. Comme $p$ divise $|G|$, il divise $f$.

**4.** Un point fixe est une famille constante $(g, g, \dots, g)$ telle que $g^p = e$. La famille $(e, \dots, e)$ en est un, donc $f \geq 1$. Comme $p$ divise $f$, $f \geq p \geq 2$ : il existe $g \neq e$ tel que $g^p = e$. L'ordre de $g$ divise $p$ et n'est pas $1$ : c'est $p$.
""",
    r"Le groupe alterné $\mathfrak{A}_n$ est engendré par les 3-cycles": r"""
**1.** $(a\ b\ c) = (a\ b)(b\ c)$ est le produit de deux transpositions : sa signature est $1$.

**2.** On compose de droite à gauche. Pour $(a\ b)(a\ c)$ :

$$a \mapsto c \mapsto c, \qquad c \mapsto a \mapsto b, \qquad b \mapsto b \mapsto a,$$

ce qui est le cycle $(a\ c\ b)$. Pour $(a\ b\ c)(b\ c\ d)$ :

$$a \mapsto a \mapsto b, \qquad b \mapsto c \mapsto a, \qquad c \mapsto d \mapsto d, \qquad d \mapsto b \mapsto c,$$

ce qui est $(a\ b)(c\ d)$.

**3.** Soit $\sigma \in \mathfrak{A}_n$. Comme les transpositions engendrent $\mathfrak{S}_n$ et que $\sigma$ est de signature $1$, $\sigma$ est le produit d'un nombre pair de transpositions. On les regroupe deux par deux. Chaque produit $\tau \tau'$ est de l'un des types suivants :

- $\tau = \tau'$ : le produit est l'identité ;
- $\tau$ et $\tau'$ ont un élément commun : c'est un 3-cycle ;
- $\tau$ et $\tau'$ ont des supports disjoints : c'est un produit de deux 3-cycles.

Donc $\sigma$ est un produit de 3-cycles. Avec la question 1, $\mathfrak{A}_n$ est engendré par les 3-cycles.
""",
    r"L'anneau $\Z[i]$ des entiers de Gauss est euclidien": r"""
**1.** $\Z[i]$ contient $1$, et il est stable par différence et par produit, car $(a + ib)(c + id) = (ac - bd) + i(ad + bc)$. De plus, $N(zw) = |z|^2 |w|^2 = N(z) N(w)$.

Si $z$ est inversible, $N(z) N(z^{-1}) = N(1) = 1$. Comme $N(z)$ et $N(z^{-1})$ sont des entiers naturels, $N(z) = 1$, donc $a^2 + b^2 = 1$ et $z \in \{1, -1, i, -i\}$. Ces quatre éléments sont inversibles. Il y en a donc $4$.

**2.** On écrit $\dfrac{z}{w} = x + iy$, avec $x, y \in \R$. On choisit des entiers $a$ et $b$ tels que $|x - a| \leq \dfrac{1}{2}$ et $|y - b| \leq \dfrac{1}{2}$. On pose $q = a + ib$ et $r = z - qw$, qui sont dans $\Z[i]$. Alors

$$N(r) = |w|^2 \left| \frac{z}{w} - q \right|^2 \leq N(w) \left( \frac{1}{4} + \frac{1}{4} \right) = \frac{N(w)}{2} < N(w).$$

**3.** Soit $I$ un idéal non nul. Soit $w \in I \setminus \{0\}$ de norme minimale. Pour $z \in I$, on écrit $z = qw + r$, avec $N(r) < N(w)$. Alors $r = z - qw \in I$, donc $r = 0$ par minimalité. Ainsi $I = (w)$. L'idéal nul est engendré par $0$.

**4.** $5 = (2 + i)(2 - i)$. Ces facteurs sont irréductibles : si $2 + i = zw$, alors $N(z) N(w) = 5$, qui est premier, donc $z$ ou $w$ est de norme $1$, c'est-à-dire inversible. On raisonne de même pour $2 - i$.
""",
    "Le corps à quatre éléments et les polynômes irréductibles sur le corps à deux éléments": r"""
**1.** Un polynôme de degré $2$ est irréductible si et seulement s'il n'a pas de racine. Les polynômes unitaires de degré $2$ sont $X^2$, $X^2 + 1$, $X^2 + X$ et $X^2 + X + 1$. Les trois premiers ont pour racine $0$, $1$ et $0$. Le dernier vaut $1$ en $0$ et en $1$ : il n'a pas de racine. C'est le seul irréductible.

**2.** $P = X^2 + X + 1$ est irréductible, donc l'idéal $(P)$ est maximal, et $K$ est un corps. Toute classe a un unique représentant de degré au plus $1$ : $K = \{0, 1, \alpha, \alpha + 1\}$. Comme $\alpha^2 = \alpha + 1$, les produits d'éléments non nuls sont

$$\begin{array}{c|ccc} \times & 1 & \alpha & \alpha + 1 \\ \hline 1 & 1 & \alpha & \alpha + 1 \\ \alpha & \alpha & \alpha + 1 & 1 \\ \alpha + 1 & \alpha + 1 & 1 & \alpha \end{array}$$

Les puissances de $\alpha$ sont $\alpha$, $\alpha^2 = \alpha + 1$ et $\alpha^3 = 1$ : $\alpha$ engendre $K^\times$, qui est cyclique d'ordre $3$.

**3.** Un polynôme de degré $3$ réductible a un facteur de degré $1$. Il est donc irréductible si et seulement s'il n'a pas de racine. Soit $Q = X^3 + aX^2 + bX + c$. $Q(0) = c \neq 0$ impose $c = 1$. $Q(1) = 1 + a + b + 1 = a + b \neq 0$ impose $a + b = 1$. Il y a donc $2$ polynômes : $X^3 + X + 1$ et $X^3 + X^2 + 1$.
""",
    "Critère d'Eisenstein et polynômes cyclotomiques d'indice premier": r"""
**1.** On suppose $P$ réductible dans $\Q[X]$. D'après le lemme admis, $P = QR$, avec $Q, R \in \Z[X]$ de degrés $k, l \geq 1$ et $k + l = n$. On réduit modulo $p$. Par hypothèse, $\overline{P} = \overline{a_n} X^n$, avec $\overline{a_n} \neq 0$. Donc

$$\overline{Q}\, \overline{R} = \overline{a_n} X^n \quad \text{dans } (\Z/p\Z)[X].$$

Comme $\Z/p\Z$ est un corps, l'unicité de la factorisation montre que $\overline{Q}$ et $\overline{R}$ sont de la forme $\overline{c} X^k$ et $\overline{d} X^l$. Les exposants sont bien $k$ et $l$, car le coefficient dominant de $P$, donc ceux de $Q$ et $R$, ne sont pas divisibles par $p$.

Comme $k, l \geq 1$, les termes constants de $Q$ et de $R$ sont divisibles par $p$. Leur produit $a_0$ est divisible par $p^2$, ce qui est contradictoire.

**2.** $(X - 1) \Phi_p(X) = X^p - 1$. On remplace $X$ par $X + 1$ :

$$X\, \Phi_p(X + 1) = (X + 1)^p - 1 = \sum_{k=1}^{p} \binom{p}{k} X^k.$$

On simplifie par $X$.

**3.** On applique le critère d'Eisenstein à $\Phi_p(X + 1)$, avec le nombre premier $p$.

- Le coefficient dominant est $\dbinom{p}{p} = 1$, non divisible par $p$.
- Pour $1 \leq k \leq p - 1$, $k \dbinom{p}{k} = p \dbinom{p - 1}{k - 1}$, et $p$ est premier avec $k$ : $p$ divise $\dbinom{p}{k}$.
- Le terme constant est $\dbinom{p}{1} = p$, non divisible par $p^2$.

Donc $\Phi_p(X + 1)$ est irréductible. Une factorisation $\Phi_p = QR$ donnerait $\Phi_p(X + 1) = Q(X + 1) R(X + 1)$, avec les mêmes degrés : $\Phi_p$ est irréductible aussi.
""",
    r"Intégrale de $1/(2 + \cos\theta)$ sur $[0, 2\pi]$ par les résidus": r"""
**1.** Pour $z = e^{i\theta}$, $\cos\theta = \dfrac{1}{2} \left( z + \dfrac{1}{z} \right)$ et $\mathrm{d}\theta = \dfrac{\mathrm{d}z}{iz}$. En notant $C$ le cercle unité,

$$I = \oint_C \frac{1}{2 + \frac{1}{2} \left( z + \frac{1}{z} \right)} \cdot \frac{\mathrm{d}z}{iz} = \frac{2}{i} \oint_C \frac{\mathrm{d}z}{z^2 + 4z + 1}.$$

**2.** Les pôles sont $-2 + \sqrt{3}$ et $-2 - \sqrt{3}$, simples. Leur produit vaut $1$ : seul $a = -2 + \sqrt{3}$ est à l'intérieur du cercle unité. Le résidu en $a$ est

$$\frac{1}{2a + 4} = \frac{1}{2\sqrt{3}}.$$

Le théorème des résidus donne

$$I = \frac{2}{i} \cdot 2i\pi \cdot \frac{1}{2\sqrt{3}} = \frac{2\pi}{\sqrt{3}}.$$
""",
    r"Théorème du point fixe de Banach et équation $\cos x = x$": r"""
**1.** Par récurrence, $d(x_{n+1}, x_n) = d(f(x_n), f(x_{n-1})) \leq k\, d(x_n, x_{n-1})$, donc $d(x_{n+1}, x_n) \leq k^n d(x_1, x_0)$. Pour $m > n$, l'inégalité triangulaire donne

$$d(x_m, x_n) \leq \sum_{j=n}^{m-1} d(x_{j+1}, x_j) \leq d(x_1, x_0) \sum_{j=n}^{+\infty} k^j = \frac{k^n}{1 - k}\, d(x_1, x_0).$$

Comme $k^n \to 0$, la suite $(x_n)$ est de Cauchy.

**2.** $E$ est complet, donc $(x_n)$ converge vers un point $a \in E$. L'application $f$ est lipschitzienne, donc continue. En passant à la limite dans $x_{n+1} = f(x_n)$, $a = f(a)$.

Si $b$ est un autre point fixe, $d(a, b) = d(f(a), f(b)) \leq k\, d(a, b)$, avec $k < 1$. Donc $d(a, b) = 0$ et $a = b$.

On fait tendre $m$ vers $+\infty$ dans la majoration de la question 1 : $d(x_n, a) \leq \dfrac{k^n}{1 - k}\, d(x_1, x_0)$.

**3.** On prend $E = [0, 1]$, fermé de $\R$, donc complet. Pour $x \in [0, 1]$, $\cos x \in [\cos 1, 1] \subset [0, 1]$. De plus, $|\cos' x| = \sin x \leq \sin 1 < 1$. D'après l'inégalité des accroissements finis, $\cos$ est $k$-lipschitzienne sur $[0, 1]$ avec $k = \sin 1$. Les questions précédentes donnent l'existence, l'unicité et la convergence. La solution est environ $0{,}739$.
""",
    "L'espace des fonctions continues sur $[0, 1]$ est complet pour la norme uniforme": r"""
**1.** Soit $x \in [0, 1]$. $|f_n(x) - f_m(x)| \leq \|f_n - f_m\|_\infty$ : la suite réelle $(f_n(x))$ est de Cauchy. Comme $\R$ est complet, elle converge.

**2.** Soit $\varepsilon > 0$. Il existe $N$ tel que, pour tous $n, m \geq N$ et tout $x \in [0, 1]$, $|f_n(x) - f_m(x)| \leq \varepsilon$. On fixe $n \geq N$ et $x$, et on fait tendre $m$ vers $+\infty$ : $|f_n(x) - f(x)| \leq \varepsilon$. L'entier $N$ ne dépend pas de $x$, donc

$$\sup_{x \in [0, 1]} |f_n(x) - f(x)| \leq \varepsilon \quad \text{pour tout } n \geq N.$$

La convergence est uniforme.

**3.** Une limite uniforme de fonctions continues est continue : $f \in E$. D'après la question 2, $\|f_n - f\|_\infty \to 0$, donc $(f_n)$ converge vers $f$ dans $E$. Toute suite de Cauchy de $E$ converge dans $E$ : $(E, \|\cdot\|_\infty)$ est complet.
""",
    r"L'espace des fonctions continues sur $[0, 1]$ n'est pas complet pour la norme $\|\cdot\|_1$": r"""
**1.** Soient $m \geq n \geq 3$. Les fonctions $f_n$ et $f_m$ sont à valeurs dans $[0, 1]$ et coïncident en dehors de $\left[ \dfrac{1}{2} - \dfrac{1}{n}, \dfrac{1}{2} \right]$. Donc

$$\|f_n - f_m\|_1 = \int_{\frac{1}{2} - \frac{1}{n}}^{\frac{1}{2}} |f_n(t) - f_m(t)|\,\mathrm{d}t \leq \frac{1}{n} \longrightarrow 0.$$

La suite est de Cauchy.

**2.** On suppose que $(f_n)$ converge vers $f \in E$ pour $\|\cdot\|_1$.

- Sur $\left[ \dfrac{1}{2}, 1 \right]$, $f_n = 1$, donc $\displaystyle\int_{1/2}^1 |1 - f(t)|\,\mathrm{d}t \leq \|f_n - f\|_1 \to 0$. Cette intégrale est nulle, et la fonction intégrée est continue et positive : $f = 1$ sur $\left[ \dfrac{1}{2}, 1 \right]$.
- Soit $\alpha \in \left] 0, \dfrac{1}{2} \right[$. Pour $\dfrac{1}{n} \leq \dfrac{1}{2} - \alpha$, $f_n = 0$ sur $[0, \alpha]$. Donc $\displaystyle\int_0^\alpha |f(t)|\,\mathrm{d}t = 0$ et $f = 0$ sur $[0, \alpha]$. Ceci vaut pour tout $\alpha < \dfrac{1}{2}$, donc $f = 0$ sur $\left[ 0, \dfrac{1}{2} \right[$.

La fonction $f$ n'est pas continue en $\dfrac{1}{2}$ : c'est contradictoire.

**3.** $(E, \|\cdot\|_1)$ n'est pas complet, alors que $(E, \|\cdot\|_\infty)$ l'est. Deux normes équivalentes ont les mêmes suites de Cauchy et les mêmes suites convergentes. Ces deux normes ne sont donc pas équivalentes.
""",
    r"Un ouvert connexe de $\R^n$ est connexe par arcs": r"""
**1.** Soit $x \in A$. Comme $U$ est ouvert, il existe $r > 0$ tel que $B(x, r) \subset U$. Tout point $y$ de cette boule est relié à $x$ par le segment $[x, y]$, contenu dans la boule, donc dans $U$. En joignant ce segment à un chemin de $a$ à $x$, on relie $a$ à $y$ dans $U$. Donc $B(x, r) \subset A$ : $A$ est ouvert.

**2.** Soit $x \in U \setminus A$, et soit $r > 0$ tel que $B(x, r) \subset U$. Si un point $y$ de cette boule était dans $A$, on pourrait relier $a$ à $y$, puis $y$ à $x$ par un segment, et $x$ serait dans $A$. C'est faux. Donc $B(x, r) \subset U \setminus A$ : $U \setminus A$ est ouvert.

**3.** $U$ est la réunion disjointe des ouverts $A$ et $U \setminus A$. Comme $U$ est connexe, l'un des deux est vide. Or $a \in A$, donc $U \setminus A = \varnothing$ et $A = U$ : tout point de $U$ est relié à $a$. Deux points quelconques de $U$ sont alors reliés en passant par $a$ : $U$ est connexe par arcs.
""",
    r"$\int_0^{+\infty} \frac{x}{e^x - 1} \, dx = \frac{\pi^2}{6}$ par intégration terme à terme": r"""
**1.** Pour $x > 0$, $e^{-x} \in \, ]0, 1[$. On reconnaît une série géométrique :

$$\sum_{n=1}^{+\infty} x e^{-nx} = x \cdot \frac{e^{-x}}{1 - e^{-x}} = \frac{x}{e^x - 1}.$$

**2.** Pour $n \geq 1$, la fonction $u_n : x \mapsto x e^{-nx}$ est continue, positive et intégrable sur $]0, +\infty[$. Une intégration par parties donne

$$\int_0^{+\infty} x e^{-nx}\,\mathrm{d}x = \left[ -\frac{x e^{-nx}}{n} \right]_0^{+\infty} + \frac{1}{n} \int_0^{+\infty} e^{-nx}\,\mathrm{d}x = \frac{1}{n^2}.$$

La série $\sum u_n$ converge simplement vers une fonction continue, et $\displaystyle\sum \int_0^{+\infty} |u_n| = \sum \frac{1}{n^2}$ converge. D'après le théorème d'intégration terme à terme, on peut échanger la somme et l'intégrale :

$$\int_0^{+\infty} \frac{x}{e^x - 1}\,\mathrm{d}x = \sum_{n=1}^{+\infty} \frac{1}{n^2}.$$

**3.** L'intégrale vaut $\dfrac{\pi^2}{6}$.
""",
    r"Limite de $\int_0^1 \frac{n x^{n-1}}{1 + x} \, dx$": r"""
**1.** Pour $x \in [0, 1[$, $n x^{n-1} \to 0$ par croissances comparées, donc l'intégrande tend vers $0$.

Le théorème ne s'applique pas. S'il existait une fonction intégrable dominant toutes les fonctions intégrées, la limite de $I_n$ serait l'intégrale de la limite simple, c'est-à-dire $0$. Or on va voir que cette limite est $\dfrac{1}{2}$ : la masse se concentre au voisinage de $1$.

**2.** On intègre par parties, avec $u(x) = \dfrac{1}{1 + x}$ et $v(x) = x^n$, de classe $\mathcal{C}^1$ sur $[0, 1]$ :

$$I_n = \left[ \frac{x^n}{1 + x} \right]_0^1 + \int_0^1 \frac{x^n}{(1 + x)^2}\,\mathrm{d}x = \frac{1}{2} + \int_0^1 \frac{x^n}{(1 + x)^2}\,\mathrm{d}x.$$

**3.** $0 \leq \displaystyle\int_0^1 \frac{x^n}{(1 + x)^2}\,\mathrm{d}x \leq \int_0^1 x^n\,\mathrm{d}x = \frac{1}{n + 1} \to 0$. Donc $I_n \to \dfrac{1}{2}$.
""",
    r"Le théorème de Fubini en défaut pour $\frac{x^2 - y^2}{(x^2 + y^2)^2}$ sur $[0, 1]^2$": r"""
**1.** On remarque que $\dfrac{\partial}{\partial y} \left( \dfrac{y}{x^2 + y^2} \right) = \dfrac{x^2 + y^2 - 2y^2}{(x^2 + y^2)^2} = f(x, y)$. Donc, pour $x \in \, ]0, 1]$,

$$\int_0^1 f(x, y)\,\mathrm{d}y = \left[ \frac{y}{x^2 + y^2} \right]_{y=0}^{y=1} = \frac{1}{1 + x^2}, \qquad \int_0^1 \frac{\mathrm{d}x}{1 + x^2} = \frac{\pi}{4}.$$

**2.** $f(y, x) = -f(x, y)$. En échangeant les noms des variables, on obtient $-\dfrac{\pi}{4}$.

**3.** Le théorème de Fubini suppose que $f$ est intégrable sur $]0, 1]^2$, c'est-à-dire que $\displaystyle\iint |f| < +\infty$. Si c'était le cas, les deux intégrales itérées seraient égales. Comme $\dfrac{\pi}{4} \neq -\dfrac{\pi}{4}$, $f$ n'est pas intégrable.

**Vérification directe.** Pour $x \in \, ]0, 1]$, $f(x, y) \geq 0$ si $y \leq x$, et $\displaystyle\int_0^x f(x, y)\,\mathrm{d}y = \frac{x}{2x^2} = \frac{1}{2x}$. Donc $\displaystyle\iint |f| \geq \int_0^1 \frac{\mathrm{d}x}{2x} = +\infty$.
""",
    "Borel-Cantelli : presque aucun réel n'est approché à $1/q^3$ près par une infinité de rationnels": r"""
**1.** Soit $x \in A_q$, et $p$ un entier associé. Comme $x \in [0, 1]$ et $\dfrac{1}{q^3} \leq \dfrac{1}{q}$, on a $-1 < p < q + 1$, donc $p \in \{0, 1, \dots, q\}$. Ainsi

$$A_q \subset \bigcup_{p=0}^{q} \left] \frac{p}{q} - \frac{1}{q^3}, \frac{p}{q} + \frac{1}{q^3} \right[, \qquad \lambda(A_q) \leq (q + 1) \cdot \frac{2}{q^3}.$$

**2.** L'ensemble des $x$ qui appartiennent à une infinité de $B_q$ est $B = \displaystyle\bigcap_{n \geq 1} \bigcup_{q \geq n} B_q$. Pour tout $n \geq 1$,

$$\lambda(B) \leq \lambda\left( \bigcup_{q \geq n} B_q \right) \leq \sum_{q=n}^{+\infty} \lambda(B_q).$$

C'est le reste d'une série convergente : il tend vers $0$. Donc $\lambda(B) = 0$.

**3.** $\dfrac{2(q + 1)}{q^3} \sim \dfrac{2}{q^2}$ : la série $\sum \lambda(A_q)$ converge. D'après la question 2, l'ensemble des $x \in [0, 1]$ qui appartiennent à une infinité de $A_q$ est de mesure nulle. Pour presque tout $x$, il n'y a donc qu'un nombre fini d'entiers $q$ pour lesquels l'inégalité a une solution $p$.
""",
    r"Classes de similitude des matrices nilpotentes $4 \times 4$": r"""
**1.** $J_k$ envoie $e_1$ sur $0$ et $e_i$ sur $e_{i-1}$ pour $i \geq 2$. Donc $J_k^j$ envoie $e_1, \dots, e_j$ sur $0$ et $e_i$ sur $e_{i-j}$ pour $i > j$. Si $j \leq k$, les images $e_1, \dots, e_{k-j}$ sont libres : le rang est $k - j$, et le noyau est de dimension $j$. Si $j > k$, $J_k^j = 0$ et le noyau est de dimension $k$. Dans tous les cas, la dimension est $\min(j, k)$.

**2.** On note $k_1, \dots, k_r$ les tailles des blocs. La dimension du noyau est invariante par similitude et s'additionne sur les blocs :

$$\dim \operatorname{Ker} N^j - \dim \operatorname{Ker} N^{j-1} = \sum_{i=1}^{r} \big( \min(j, k_i) - \min(j - 1, k_i) \big).$$

Chaque terme vaut $1$ si $k_i \geq j$, et $0$ sinon : la somme est le nombre de blocs de taille au moins $j$. Elle ne dépend que de $N$. Le nombre de blocs de taille exactement $j$, obtenu par différence, aussi.

**3.** Les classes de similitude correspondent aux listes de tailles, à l'ordre près, de somme $4$. Ce sont les partitions de l'entier $4$ :

$$4, \qquad 3 + 1, \qquad 2 + 2, \qquad 2 + 1 + 1, \qquad 1 + 1 + 1 + 1.$$

Il y a donc $5$ classes. La dernière est celle de la matrice nulle.
""",
    "Exponentielle de matrice : déterminant et trace": r"""
**1.** Un produit de matrices triangulaires supérieures est triangulaire supérieur, et ses coefficients diagonaux sont les produits des coefficients diagonaux. Donc $T^k$ est triangulaire supérieure, de coefficients diagonaux $t_{ii}^k$. Par combinaison linéaire et passage à la limite, $e^T$ est triangulaire supérieure, de coefficients diagonaux $\displaystyle\sum_{k=0}^{+\infty} \frac{t_{ii}^k}{k!} = e^{t_{ii}}$.

**2.** $(PTP^{-1})^k = P T^k P^{-1}$ pour tout $k$. Donc

$$\sum_{k=0}^{N} \frac{(PTP^{-1})^k}{k!} = P \left( \sum_{k=0}^{N} \frac{T^k}{k!} \right) P^{-1}.$$

L'application $M \mapsto PMP^{-1}$ est linéaire en dimension finie, donc continue : on fait tendre $N$ vers $+\infty$.

**3.** Toute matrice de $\mathcal{M}_n(\C)$ est trigonalisable : $A = PTP^{-1}$. Donc

$$\det(e^A) = \det(P e^T P^{-1}) = \det(e^T) = \prod_{i=1}^{n} e^{t_{ii}} = e^{\operatorname{tr} T} = e^{\operatorname{tr} A}.$$

Ce nombre n'est jamais nul : $e^A$ est inversible.

**4.** $\operatorname{tr} A = 1 + 4 = 5$, donc $\det(e^A) = e^5$.
""",
    "Solution maximale de $y' = y^2$, $y(0) = 1$ : explosion en temps fini": r"""
**1.** La fonction $(t, y) \mapsto y^2$ est de classe $\mathcal{C}^1$ sur $\R^2$. D'après le théorème de Cauchy-Lipschitz, le problème de Cauchy a une unique solution maximale, définie sur un intervalle ouvert contenant $0$.

**2.** La fonction nulle est solution de $y' = y^2$ sur $\R$. Si $y(t_0) = 0$ pour un $t_0 \in I$, alors, par unicité, $y$ serait nulle sur $I$. C'est faux, car $y(0) = 1$. Donc $y$ ne s'annule pas sur $I$.

On peut diviser par $y^2$ : $\left( -\dfrac{1}{y} \right)' = \dfrac{y'}{y^2} = 1$, donc $-\dfrac{1}{y(t)} = t + C$. En $0$, $C = -1$. Ainsi, pour $t \in I$,

$$y(t) = \frac{1}{1 - t}.$$

Cette expression impose $1 \notin I$, donc $I \subset \, ]{-\infty}, 1[$. Réciproquement, $t \mapsto \dfrac{1}{1 - t}$ est solution sur $]{-\infty}, 1[$. Par maximalité, $I = \, ]{-\infty}, 1[$.

**3.** $y(t) \to +\infty$ quand $t \to 1^-$ : la solution explose au temps $T = 1$. Pourtant, le second membre $y^2$ est défini partout. C'est sa croissance trop rapide qui empêche la solution d'exister pour tout $t$.
""",
    "Lemme de Grönwall et unicité des solutions": r"""
**1.** On pose $\psi(t) = a + b \displaystyle\int_0^t \varphi(s)\,\mathrm{d}s$. Comme $\varphi$ est continue, $\psi$ est de classe $\mathcal{C}^1$, avec $\psi(0) = a$ et

$$\psi'(t) = b \varphi(t) \leq b \psi(t), \qquad \text{car } b \geq 0 \text{ et } \varphi \leq \psi.$$

Donc $\left( e^{-bt} \psi(t) \right)' = e^{-bt} \big( \psi'(t) - b \psi(t) \big) \leq 0$ : la fonction $t \mapsto e^{-bt} \psi(t)$ est décroissante, et majorée par sa valeur en $0$, qui est $a$. Ainsi $\varphi(t) \leq \psi(t) \leq a e^{bt}$.

**2.** Soient $y_1$ et $y_2$ deux solutions telles que $y_1(0) = y_2(0)$. Pour $t \in [0, T]$, $y_i(t) = y_i(0) + \displaystyle\int_0^t f(s, y_i(s))\,\mathrm{d}s$. Par différence,

$$|y_1(t) - y_2(t)| \leq \int_0^t |f(s, y_1(s)) - f(s, y_2(s))|\,\mathrm{d}s \leq L \int_0^t |y_1(s) - y_2(s)|\,\mathrm{d}s.$$

On applique la question 1 à $\varphi = |y_1 - y_2|$, avec $a = 0$ et $b = L$ : $\varphi(t) \leq 0$ pour tout $t$. Donc $y_1 = y_2$.
""",
    r"Marche aléatoire simple sur $\Z$ : les retours en 0": r"""
**1.** $S_{2n} = 0$ si et seulement si, parmi les $2n$ pas, exactement $n$ valent $1$. Il y a $\dbinom{2n}{n}$ façons de choisir leurs positions, et chaque suite de pas a la probabilité $\dfrac{1}{2^{2n}}$. Donc $P(S_{2n} = 0) = \dbinom{2n}{n} \dfrac{1}{4^n}$. Pour $n = 2$, $P(S_4 = 0) = \dfrac{6}{16} = \dfrac{3}{8}$.

**2.** La formule de Stirling est $n! \sim \sqrt{2\pi n} \left( \dfrac{n}{e} \right)^n$. Donc

$$\binom{2n}{n} = \frac{(2n)!}{(n!)^2} \sim \frac{\sqrt{4\pi n} \left( \frac{2n}{e} \right)^{2n}}{2\pi n \left( \frac{n}{e} \right)^{2n}} = \frac{4^n}{\sqrt{\pi n}}.$$

Ainsi $P(S_{2n} = 0) \sim \dfrac{1}{\sqrt{\pi n}}$.

**3.** Les variables sont positives : on peut échanger espérance et somme. Le nombre moyen de passages en $0$ est

$$\sum_{n=0}^{+\infty} P(S_{2n} = 0).$$

Le terme général est équivalent à $\dfrac{1}{\sqrt{\pi n}}$, terme général d'une série divergente à termes positifs. Cette somme est donc infinie.
""",
    r"Marche aléatoire biaisée sur $\Z$ : nombre moyen de passages en 0": r"""
**1.** $S_{2n} = 0$ si et seulement si exactement $n$ pas valent $1$ et $n$ pas valent $-1$. Donc $P(S_{2n} = 0) = \dbinom{2n}{n} p^n q^n$. Comme $\dbinom{2n}{n} \leq \displaystyle\sum_{k=0}^{2n} \binom{2n}{k} = 4^n$, on obtient la majoration par $(4pq)^n$.

De plus, $1 - 4pq = (p + q)^2 - 4pq = (p - q)^2 > 0$, car $p \neq q$. Donc $4pq < 1$.

**2.** La série géométrique $\sum (4pq)^n$ converge, donc $\displaystyle\sum P(S_{2n} = 0)$ aussi. D'après le premier lemme de Borel-Cantelli, presque sûrement, seul un nombre fini des évènements $(S_{2n} = 0)$ est réalisé. Comme $S_n$ a la parité de $n$, la marche ne peut passer en $0$ qu'aux temps pairs : elle n'y passe qu'un nombre fini de fois.

**3.** Le nombre moyen de passages est $\displaystyle\sum_{n=0}^{+\infty} P(S_{2n} = 0) = \sum_{n=0}^{+\infty} \binom{2n}{n} (pq)^n$. Or, pour $|x| < \dfrac{1}{4}$, $\displaystyle\sum_{n=0}^{+\infty} \binom{2n}{n} x^n = \frac{1}{\sqrt{1 - 4x}}$. Avec $x = pq < \dfrac{1}{4}$, on obtient

$$\frac{1}{\sqrt{1 - 4pq}} = \frac{1}{|p - q|}.$$

Pour $p = \dfrac{2}{3}$, $|p - q| = \dfrac{1}{3}$ : le nombre moyen de passages est $3$.
""",
    "Loi de Cauchy : pas d'espérance, et une moyenne qui ne se stabilise pas": r"""
**1.** $f$ est positive et continue, et $\displaystyle\int_{-\infty}^{+\infty} \frac{\mathrm{d}x}{\pi(1 + x^2)} = \frac{1}{\pi} \left( \frac{\pi}{2} + \frac{\pi}{2} \right) = 1$. De plus,

$$P(X > 1) = \frac{1}{\pi} \big[ \arctan x \big]_1^{+\infty} = \frac{1}{\pi} \left( \frac{\pi}{2} - \frac{\pi}{4} \right) = \frac{1}{4}.$$

**2.** $X$ a une espérance si et seulement si $\displaystyle\int_\R |x| f(x)\,\mathrm{d}x$ converge. Or $\dfrac{x}{\pi(1 + x^2)} \sim \dfrac{1}{\pi x}$ en $+\infty$, qui n'est pas intégrable. Donc $X$ n'a pas d'espérance.

**3.** On note $\overline{X}_n$ la moyenne. Par indépendance, sa fonction caractéristique est, pour $t \in \R$,

$$E\left( e^{it \overline{X}_n} \right) = \prod_{k=1}^{n} E\left( e^{i \frac{t}{n} X_k} \right) = \left( e^{-|t|/n} \right)^n = e^{-|t|}.$$

La fonction caractéristique détermine la loi : $\overline{X}_n$ suit la loi de Cauchy, comme $X$. La moyenne reste donc aussi dispersée qu'une seule variable, quel que soit $n$.

La loi des grands nombres suppose que les variables ont une espérance. Ce n'est pas le cas ici.
""",
    "Somme de deux variables exponentielles indépendantes": r"""
**1.** Les variables sont positives et indépendantes. Pour $t \geq 0$, la densité de $S$ est le produit de convolution

$$f_S(t) = \int_0^t e^{-u} e^{-(t - u)}\,\mathrm{d}u = \int_0^t e^{-t}\,\mathrm{d}u = t e^{-t},$$

et $f_S(t) = 0$ pour $t < 0$.

**2.** Une primitive de $t e^{-t}$ est $-(t + 1) e^{-t}$. Donc $P(S \leq 1) = \left[ -(t + 1) e^{-t} \right]_0^1 = 1 - \dfrac{2}{e} \approx 0{,}26$.

**3. Avec $X$ et $Y$.** Chacune a pour espérance $1$ et pour variance $1$. Par linéarité, $E(S) = 2$. Par indépendance, $V(S) = 2$.

**Avec la densité.** Pour tout $n \in \N$, $\displaystyle\int_0^{+\infty} t^n e^{-t}\,\mathrm{d}t = n!$. Donc

$$E(S) = \int_0^{+\infty} t^2 e^{-t}\,\mathrm{d}t = 2, \qquad E(S^2) = \int_0^{+\infty} t^3 e^{-t}\,\mathrm{d}t = 6, \qquad V(S) = 6 - 4 = 2.$$
""",
    "Moments de la loi normale centrée réduite": r"""
**1.** Pour tout $n \in \N$, $x^2 \cdot |x|^n e^{-x^2/2} \to 0$ quand $x \to \pm\infty$, donc $x \mapsto |x|^n \varphi(x)$ est intégrable sur $\R$ : $X$ a des moments de tout ordre. Si $n$ est impair, $x \mapsto x^n \varphi(x)$ est une fonction impaire et intégrable, donc $E(X^n) = 0$.

**2.** On remarque que $\varphi'(x) = -x \varphi(x)$. On intègre par parties :

$$E(X^{2k+2}) = \int_\R x^{2k+1} \cdot x \varphi(x)\,\mathrm{d}x = \left[ -x^{2k+1} \varphi(x) \right]_{-\infty}^{+\infty} + (2k + 1) \int_\R x^{2k} \varphi(x)\,\mathrm{d}x.$$

Le crochet est nul, donc $E(X^{2k+2}) = (2k + 1) E(X^{2k})$.

**3.** $E(X^0) = 1$. Par récurrence,

$$E(X^{2k}) = 1 \cdot 3 \cdot 5 \cdots (2k - 1) = \frac{(2k)!}{2 \cdot 4 \cdots (2k)} = \frac{(2k)!}{2^k k!}.$$

En particulier, $E(X^6) = 1 \cdot 3 \cdot 5 = 15$.
""",
    "La convergence en probabilité n'entraîne pas la convergence presque sûre": r"""
**1.** Soit $\varepsilon \in \, ]0, 1[$. $P(|X_n| \geq \varepsilon) = P(X_n = 1) = \dfrac{1}{n} \to 0$. Pour $\varepsilon \geq 1$, cette probabilité est encore majorée par $\dfrac{1}{n}$. Donc $(X_n)$ converge en probabilité vers $0$.

**2.** Il s'agit de montrer que, pour tout $n$, $P\left( \displaystyle\bigcap_{k \geq n} \overline{A_k} \right) = 0$. Soit $m \geq n$. Par indépendance, et comme $1 - x \leq e^{-x}$,

$$P\left( \bigcap_{k=n}^{m} \overline{A_k} \right) = \prod_{k=n}^{m} (1 - P(A_k)) \leq \exp\left( -\sum_{k=n}^{m} P(A_k) \right) \xrightarrow[m \to +\infty]{} 0,$$

puisque la série diverge. L'évènement « seul un nombre fini des $A_k$ est réalisé » est la réunion, pour $n \geq 1$, des évènements $\displaystyle\bigcap_{k \geq n} \overline{A_k}$. C'est une réunion dénombrable d'évènements de probabilité nulle : il est de probabilité nulle.

**3.** On applique ce lemme deux fois.

- Les évènements $(X_n = 1)$ sont indépendants et $\displaystyle\sum \frac{1}{n} = +\infty$ : presque sûrement, $X_n = 1$ pour une infinité de $n$.
- Les évènements $(X_n = 0)$ sont indépendants et $\displaystyle\sum \left( 1 - \frac{1}{n} \right) = +\infty$ : presque sûrement, $X_n = 0$ pour une infinité de $n$.

Presque sûrement, la suite $(X_n)$ prend une infinité de fois les valeurs $0$ et $1$ : elle ne converge pas.
""",
    r"Indicatrice d'Euler : somme des $\varphi(d)$ sur les diviseurs $d$ de $n$": r"""
**1.** On pose $\delta = \dfrac{n}{d}$. Si $\operatorname{pgcd}(k, n) = \delta$, alors $k = \delta k'$ avec $1 \leq k' \leq d$. Comme $n = \delta d$, $\operatorname{pgcd}(\delta k', \delta d) = \delta \operatorname{pgcd}(k', d)$. Donc $\operatorname{pgcd}(k, n) = \delta$ si et seulement si $\operatorname{pgcd}(k', d) = 1$. L'application $k' \mapsto \delta k'$ est une bijection entre les entiers de $\{1, \dots, d\}$ premiers avec $d$ et les entiers cherchés. Il y en a $\varphi(d)$.

**2.** Tout entier $k \in \{1, \dots, n\}$ a un pgcd avec $n$, et un seul, de la forme $\dfrac{n}{d}$ où $d$ divise $n$. En classant les $n$ entiers selon ce pgcd, on obtient $\displaystyle\sum_{d \mid n} \varphi(d) = n$.

**3.** Un entier de $\{1, \dots, p^a\}$ n'est pas premier avec $p^a$ si et seulement s'il est multiple de $p$. Il y a $p^{a-1}$ tels multiples, donc $\varphi(p^a) = p^a - p^{a-1}$. Comme $1000 = 2^3 \times 5^3$,

$$\varphi(1000) = \varphi(8) \varphi(125) = (8 - 4)(125 - 25) = 400.$$
""",
    "Équation de Pell-Fermat $x^2 - 2y^2 = 1$": r"""
**1.** $3^2 - 2 \cdot 2^2 = 9 - 8 = 1$.

**2.** Si $x^2 - 2y^2 = 1$, alors

$$(3x + 4y)^2 - 2(2x + 3y)^2 = (9 - 8)x^2 + (24 - 24)xy + (16 - 18)y^2 = x^2 - 2y^2 = 1.$$

En partant de $(3, 2)$, on construit une suite de solutions. L'abscisse augmente strictement à chaque étape, car $3x + 4y > x$ : ces solutions sont distinctes, et il y en a une infinité.

**3.** À partir de $(3, 2)$, on obtient $(9 + 8, 6 + 6) = (17, 12)$. On vérifie qu'il n'y en a pas de plus petite. Comme $x^2 = 1 + 2y^2$, $x$ est impair. Pour $x = 5, 7, 9, 11, 13, 15$, $\dfrac{x^2 - 1}{2}$ vaut $12, 24, 40, 60, 84, 112$ : aucun n'est un carré. La plus petite solution avec $x > 3$ est donc $(17, 12)$, et $x = 17$.
""",
    "Le groupe des isométries du carré": r"""
**1.** La composée de deux isométries qui laissent $C$ invariant, et la réciproque d'une telle isométrie, laissent $C$ invariant : $D_4$ est un sous-groupe du groupe des isométries.

Soit $f \in D_4$. $f$ conserve les distances. Le diamètre de $C$ est la longueur de ses diagonales, et il n'est atteint que par les deux couples de sommets opposés. $f$ envoie donc une diagonale sur une diagonale : elle permute les sommets. Elle conserve les milieux, donc $f(O) = O$, le milieu commun des diagonales.

**2.** Une isométrie du plan qui fixe $O$ est une rotation de centre $O$ ou une réflexion d'axe passant par $O$.

- Les rotations d'angle $0$, $\dfrac{\pi}{2}$, $\pi$ et $\dfrac{3\pi}{2}$ laissent $C$ invariant. Une rotation envoie le sommet $A$ sur l'un des quatre sommets, ce qui détermine son angle : il n'y en a pas d'autre.
- Les réflexions par rapport aux deux diagonales et aux deux médiatrices des côtés laissent $C$ invariant. Une réflexion est déterminée par l'image de $A$, car son axe est la médiatrice de $[A f(A)]$, ou $(OA)$ si $f(A) = A$. Il y en a donc $4$ au plus, et on les a toutes.

$D_4$ est d'ordre $8$.

**3.** Soient $r$ la rotation d'angle $\dfrac{\pi}{2}$ et $s$ une réflexion de $D_4$. On sait que $s \circ r \circ s = r^{-1}$. Comme $r^{-1} \neq r$, $s \circ r \neq r \circ s$ : $D_4$ n'est pas commutatif.

À $f \in D_4$, on associe la permutation des quatre sommets qu'elle définit. C'est un morphisme de $D_4$ dans $\mathfrak{S}_4$. Il est injectif : une isométrie du plan qui fixe trois points non alignés est l'identité. Donc $D_4$ s'identifie à un sous-groupe d'ordre $8$ de $\mathfrak{S}_4$.
""",
}
