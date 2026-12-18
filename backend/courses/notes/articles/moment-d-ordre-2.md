---
titre: Moment d'ordre 2 : définition, variance et lois usuelles
programmes: MP, MPI, L2
ordre: 2
notion: variables-aleatoires-discretes
titre_seo: Moment d'ordre 2 : définition, calcul et lois usuelles
description: Moment d'ordre 2 E(X²) : existence, lien avec la variance, calcul pour les lois usuelles (binomiale, Poisson, géométrique, exponentielle, normale).
---

## Le problème

Soit $X$ une variable aléatoire réelle. On dit que $X$ **admet un moment d'ordre 2** si $X^2$ est d'espérance finie, c'est-à-dire $E(X^2) < +\infty$ ; on note alors $X \in L^2$. Le nombre $E(X^2)$ est le **moment d'ordre 2** de $X$.

- Si $X$ est discrète, d'après la formule de transfert, $X$ admet un moment d'ordre 2 si et seulement si la famille $\big( x^2 \, P(X = x) \big)_{x \in X(\Omega)}$ est sommable, et alors $E(X^2) = \displaystyle\sum_{x \in X(\Omega)} x^2 \, P(X = x)$.
- Si $X$ a une densité $f$, $X$ admet un moment d'ordre 2 si et seulement si $\displaystyle\int_{-\infty}^{+\infty} x^2 f(x) \, \mathrm{d}x$ converge, et $E(X^2)$ vaut cette intégrale.

Deux questions reviennent dans les exercices : $X$ admet-elle un moment d'ordre 2 ? Que vaut-il ? La réponse passe presque toujours par la variance.

## La méthode

**1. Un moment d'ordre 2 donne une espérance finie.** Pour tout réel $x$, $(\lvert x \rvert - 1)^2 \geq 0$ donne $\lvert x \rvert \leq \dfrac{1 + x^2}{2}$. Donc $\lvert X \rvert \leq \dfrac{1 + X^2}{2}$, et si $X^2$ est d'espérance finie, $X$ aussi, avec
$$E(\lvert X \rvert) \leq \frac{1 + E(X^2)}{2}.$$
Ce résultat figure au programme de deuxième année de classe préparatoire (MP, MPI), qui ne traite que les variables discrètes ; les lois à densité de l'exemple corrigé relèvent de la licence (L2).

**2. Le lien avec la variance (formule de König-Huygens).** Si $X \in L^2$, on pose $m = E(X)$, qui existe d'après le point 1. La variance est $V(X) = E\big( (X - m)^2 \big)$, le moment d'ordre 2 de $X - m$ : on l'appelle aussi **moment centré** d'ordre 2. En développant $(X - m)^2 = X^2 - 2mX + m^2$, somme de variables d'espérance finie, la linéarité donne $V(X) = E(X^2) - 2m^2 + m^2$, soit
$$E(X^2) = V(X) + E(X)^2.$$
En pratique, on calcule donc $E(X^2)$ à partir de l'espérance et de la variance, ou l'inverse.

**3. Pour une variable à valeurs entières : passer par $E\big( X(X - 1) \big)$.** Pour les lois de Poisson, géométrique ou binomiale, la somme $\sum k(k - 1) \, P(X = k)$ se calcule mieux que $\sum k^2 \, P(X = k)$, car $k(k - 1)$ se simplifie avec $k!$ ou se reconnaît comme une dérivée seconde. Comme $X^2 = X(X - 1) + X$, $X \in L^2$ si et seulement si $X(X - 1)$ est d'espérance finie (lorsque $X$ l'est), et
$$E(X^2) = E\big( X(X - 1) \big) + E(X).$$

**4. Inégalité de Cauchy-Schwarz.** Si $X$ et $Y$ sont dans $L^2$, alors $XY$ est d'espérance finie et $E(XY)^2 \leq E(X^2) \, E(Y^2)$. D'abord $\lvert XY \rvert \leq \dfrac{X^2 + Y^2}{2}$, qui vient de $(\lvert X \rvert - \lvert Y \rvert)^2 \geq 0$. Ensuite, pour tout réel $t$, $E\big( (X + tY)^2 \big) = E(X^2) + 2t \, E(XY) + t^2 E(Y^2) \geq 0$. Si $E(Y^2) > 0$, ce trinôme en $t$ garde un signe constant, donc son discriminant $4 E(XY)^2 - 4 E(X^2) E(Y^2)$ est négatif ou nul. Si $E(Y^2) = 0$, la fonction affine $t \mapsto E(X^2) + 2t \, E(XY)$ reste positive sur $\R$, donc $E(XY) = 0$. Avec $Y = 1$, on retrouve $E(X)^2 \leq E(X^2)$. La majoration $2 \lvert XY \rvert \leq X^2 + Y^2$ donne aussi $(X + Y)^2 \leq 2X^2 + 2Y^2$ : $L^2$ est stable par somme, donc c'est un espace vectoriel. Et comme $XY$ est d'espérance finie, la covariance $\operatorname{Cov}(X, Y) = E(XY) - E(X) E(Y)$ est bien définie.

## Exemple corrigé

Les moments d'ordre 2 des lois usuelles. On note $q = 1 - p$, avec $p \in [0, 1]$ pour les lois de Bernoulli et binomiale, et $p \in \,]0, 1]$ pour la loi géométrique.

**Loi de Bernoulli $\mathcal{B}(p)$.** $X^2 = X$ car $X$ vaut $0$ ou $1$, donc $E(X^2) = p$.

**Loi binomiale $\mathcal{B}(n, p)$.** $E(X) = np$ et $V(X) = npq$, donc $E(X^2) = npq + n^2 p^2 = np(1 - p + np)$. Pour $n = 10$ et $p = \frac{1}{2}$ : $E(X^2) = 2{,}5 + 25 = 27{,}5$.

**Loi de Poisson $\mathcal{P}(\lambda)$, $\lambda > 0$.** Les termes $k = 0$ et $k = 1$ sont nuls, puis on décale l'indice :
$$E\big( X(X - 1) \big) = \sum_{k = 2}^{+\infty} k(k - 1) \, e^{-\lambda} \frac{\lambda^k}{k!} = \lambda^2 e^{-\lambda} \sum_{k = 2}^{+\infty} \frac{\lambda^{k - 2}}{(k - 2)!} = \lambda^2 e^{-\lambda} e^{\lambda} = \lambda^2.$$
Avec $E(X) = \lambda$ : $E(X^2) = \lambda^2 + \lambda$, et $V(X) = \lambda^2 + \lambda - \lambda^2 = \lambda$.

**Loi géométrique $\mathcal{G}(p)$ sur $\N^*$, $P(X = k) = q^{k - 1} p$.** En dérivant deux fois $\sum_{k \geq 0} x^k = \frac{1}{1 - x}$ sur $]{-}1, 1[$, on obtient $\sum_{k \geq 2} k(k - 1) x^{k - 2} = \frac{2}{(1 - x)^3}$. Donc
$$E\big( X(X - 1) \big) = \sum_{k = 2}^{+\infty} k(k - 1) \, q^{k - 1} p = pq \cdot \frac{2}{(1 - q)^3} = \frac{2q}{p^2}.$$
Avec $E(X) = \frac{1}{p}$ : $E(X^2) = \dfrac{2q}{p^2} + \dfrac{1}{p} = \dfrac{2 - p}{p^2}$, et $V(X) = \dfrac{2 - p}{p^2} - \dfrac{1}{p^2} = \dfrac{1 - p}{p^2}$. Pour un dé, nombre de lancers jusqu'au premier six ($p = \frac{1}{6}$) : $E(X^2) = 66$, $E(X) = 6$, $V(X) = 30$.

**Loi uniforme sur $[a, b]$, $a < b$.** $E(X^2) = \dfrac{1}{b - a} \displaystyle\int_a^b x^2 \, \mathrm{d}x = \dfrac{b^3 - a^3}{3(b - a)} = \dfrac{a^2 + ab + b^2}{3}$. Sur $[0, 1]$ : $\frac{1}{3}$, et $V(X) = \frac{1}{3} - \frac{1}{4} = \frac{1}{12}$.

**Loi exponentielle $\mathcal{E}(\lambda)$, $\lambda > 0$.** Une intégration par parties sur $[0, A]$, puis $A \to +\infty$, donne
$$E(X^2) = \int_0^{+\infty} x^2 \lambda e^{-\lambda x} \, \mathrm{d}x = \Big[ -x^2 e^{-\lambda x} \Big]_0^{+\infty} + 2 \int_0^{+\infty} x e^{-\lambda x} \, \mathrm{d}x = \frac{2}{\lambda} E(X) = \frac{2}{\lambda^2},$$
et $V(X) = \frac{2}{\lambda^2} - \frac{1}{\lambda^2} = \frac{1}{\lambda^2}$.

**Loi normale.** Si $Z$ suit $\mathcal{N}(0, 1)$, de densité $\varphi(x) = \frac{1}{\sqrt{2\pi}} e^{-x^2/2}$, on a $\varphi'(x) = -x \varphi(x)$, et une intégration par parties sur $[-A, A]$ donne
$$E(Z^2) = \int_{-\infty}^{+\infty} x \cdot x \varphi(x) \, \mathrm{d}x = \Big[ -x \varphi(x) \Big]_{-\infty}^{+\infty} + \int_{-\infty}^{+\infty} \varphi(x) \, \mathrm{d}x = 0 + 1 = 1,$$
la dernière intégrale valant $1$ d'après l'[intégrale de Gauss](/demonstrations/integrale-de-gauss). Par ailleurs $E(Z) = 0$, car $x \varphi(x)$ est impaire et intégrable sur $\R$. Si $X$ suit $\mathcal{N}(m, \sigma^2)$ avec $\sigma > 0$, alors $Z = \frac{X - m}{\sigma}$ suit $\mathcal{N}(0, 1)$ et $X = m + \sigma Z$, donc $E(X^2) = m^2 + 2m\sigma E(Z) + \sigma^2 E(Z^2) = m^2 + \sigma^2$.

## Pièges

- **$E(X^2)$ n'est pas $E(X)^2$.** La différence est la variance, positive ou nulle : $E(X)^2 \leq E(X^2)$, avec égalité si et seulement si $X$ est presque sûrement constante. Pour un dé équilibré, $E(X^2) = \frac{91}{6}$ alors que $E(X)^2 = \frac{49}{4}$.
- **Une espérance finie ne donne pas de moment d'ordre 2.** Soit $X$ à valeurs dans $\N^*$ avec $P(X = n) = \dfrac{4}{n(n + 1)(n + 2)}$. C'est une loi, car $\dfrac{2}{n(n + 1)(n + 2)} = \dfrac{1}{n(n + 1)} - \dfrac{1}{(n + 1)(n + 2)}$ et la somme télescopique vaut $\frac{1}{2}$. Alors $E(X) = \displaystyle\sum_{n = 1}^{+\infty} \frac{4}{(n + 1)(n + 2)} = 2$, mais $n^2 P(X = n) = \dfrac{4n}{(n + 1)(n + 2)} \sim \dfrac{4}{n}$ : la série diverge et $E(X^2) = +\infty$.
- **Moment d'ordre 2 ou moment centré d'ordre 2.** Selon les textes, « moment d'ordre 2 » désigne $E(X^2)$ ou, plus rarement, la variance $E\big( (X - E(X))^2 \big)$. Les deux coïncident seulement si $E(X) = 0$.
- **Une loi peut n'avoir aucun moment.** La loi de Cauchy, de densité $\frac{1}{\pi(1 + x^2)}$, n'a ni espérance ni moment d'ordre 2 : $\frac{\lvert x \rvert}{\pi(1 + x^2)} \sim \frac{1}{\pi \lvert x \rvert}$ en $\pm\infty$, qui n'est pas intégrable ; et sans espérance, pas de moment d'ordre 2, d'après le point 1.
- **La variance d'une somme demande des moments d'ordre 2.** La formule $V(X + Y) = V(X) + V(Y) + 2 \operatorname{Cov}(X, Y)$ suppose $X, Y \in L^2$. De même, la [loi faible des grands nombres](/demonstrations/loi-faible-des-grands-nombres) du programme, démontrée par l'inégalité de Bienaymé-Tchebychev, suppose les $X_n$ dans $L^2$.

Voir aussi : [Espaces probabilisés et variables aléatoires discrètes](/rappels/variables-aleatoires-discretes), [Lois à densité et théorèmes limites](/rappels/probabilites-densite-convergences) et l'[inégalité de Cauchy-Schwarz](/demonstrations/inegalite-de-cauchy-schwarz).
