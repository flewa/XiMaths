CORRIGES = {
    "L'adhérence d'un sous-espace vectoriel ; un hyperplan est fermé ou dense": r"""
**1.** On a $0 \in F \subset \overline{F}$. Soient $x, y \in \overline{F}$ et $\lambda$ un scalaire. Il existe des suites $(x_n)$ et $(y_n)$ d'éléments de $F$ qui convergent vers $x$ et $y$. Pour tout $n$, $x_n + \lambda y_n \in F$, et

$$x_n + \lambda y_n \xrightarrow[n \to +\infty]{} x + \lambda y.$$

Donc $x + \lambda y \in \overline{F}$ : c'est un sous-espace vectoriel de $E$.

**2.** Montrons d'abord que les seuls sous-espaces de $E$ qui contiennent l'hyperplan $F$ sont $F$ et $E$. Soit $G$ un sous-espace qui contient $F$, avec $G \neq F$, et soit $a \in G \setminus F$. Comme $F$ est un hyperplan et $a \notin F$, on a $E = F \oplus \operatorname{Vect}(a) \subset G$, donc $G = E$.

D'après la question 1, $\overline{F}$ est un sous-espace qui contient $F$. Deux cas sont possibles :

- $\overline{F} = F$, et $F$ est fermé ;
- $\overline{F} = E$, et $F$ est dense dans $E$.

**3.** On prend $E = \R[X]$ avec la norme $\|P\| = \displaystyle\sup_{x \in [0, 1]} |P(x)|$, et

$$F = \{P \in E : P(2) = 0\}.$$

C'est le noyau de la forme linéaire non nulle $P \mapsto P(2)$, donc un hyperplan. On pose $P_n = 1 - \left(\dfrac{X}{2}\right)^n$ pour $n \geq 1$. Alors $P_n(2) = 0$, donc $P_n \in F$, et

$$\|P_n - 1\| = \sup_{x \in [0, 1]} \left(\frac{x}{2}\right)^n = \frac{1}{2^n} \to 0.$$

Le polynôme constant $1$ est donc dans $\overline{F}$, mais pas dans $F$ : $F$ n'est pas fermé. D'après la question 2, il est dense.
""",
    "Une forme linéaire est continue si et seulement si son noyau est fermé": r"""
**Si $\varphi$ est continue**, $\ker \varphi = \varphi^{-1}(\{0\})$ est l'image réciproque d'un fermé par une application continue : il est fermé.

**Si $\varphi$ n'est pas continue**, on montre que $\ker \varphi$ n'est pas fermé. L'application linéaire $\varphi$ n'est pas bornée sur la boule unité : pour tout $n \geq 1$, il existe $x_n \in E$ tel que $\|x_n\| \leq 1$ et $|\varphi(x_n)| \geq n$.

Comme $\varphi \neq 0$, il existe $a \in E$ tel que $\varphi(a) = 1$. On pose

$$y_n = a - \frac{x_n}{\varphi(x_n)}.$$

Alors $\varphi(y_n) = 1 - 1 = 0$, donc $y_n \in \ker \varphi$. De plus, $\|y_n - a\| = \dfrac{\|x_n\|}{|\varphi(x_n)|} \leq \dfrac{1}{n}$, donc $y_n \to a$.

Or $\varphi(a) = 1$, donc $a \notin \ker \varphi$. Une suite d'éléments de $\ker \varphi$ converge vers un point qui n'y est pas : $\ker \varphi$ n'est pas fermé.
""",
    "Théorème de Heine : continue sur un compact, donc uniformément continue": r"""
**1.** On raisonne par l'absurde. Si $f$ n'est pas uniformément continue, il existe $\varepsilon > 0$ et, pour tout $n \geq 1$, des points $x_n, y_n \in K$ tels que

$$d(x_n, y_n) \leq \frac{1}{n} \qquad \text{et} \qquad \delta(f(x_n), f(y_n)) > \varepsilon.$$

Comme $K$ est compact, il existe une sous-suite $(x_{\varphi(n)})$ qui converge vers un point $a \in K$. Alors

$$d(y_{\varphi(n)}, a) \leq d(y_{\varphi(n)}, x_{\varphi(n)}) + d(x_{\varphi(n)}, a) \longrightarrow 0,$$

donc $(y_{\varphi(n)})$ converge aussi vers $a$. Par continuité de $f$ en $a$, $f(x_{\varphi(n)})$ et $f(y_{\varphi(n)})$ tendent vers $f(a)$, donc $\delta(f(x_{\varphi(n)}), f(y_{\varphi(n)})) \to 0$. C'est contradictoire, puisque cette distance reste supérieure à $\varepsilon$.

**2.** La fonction $f : x \mapsto \sin(x^2)$ est continue et bornée sur $\R$. On pose $x_n = \sqrt{2n\pi}$ et $y_n = \sqrt{2n\pi + \frac{\pi}{2}}$. Alors

$$y_n - x_n = \frac{\pi/2}{y_n + x_n} \longrightarrow 0, \qquad \text{mais} \qquad f(y_n) - f(x_n) = 1.$$

Elle n'est donc pas uniformément continue.
""",
    "Point fixe sur un compact : $d(f(x), f(y)) < d(x, y)$ suffit": r"""
**1. Existence.** L'hypothèse montre que $f$ est $1$-lipschitzienne, donc continue. La fonction $g : x \mapsto d(x, f(x))$ est continue sur le compact non vide $K$ : elle atteint son minimum en un point $a$. Si $f(a) \neq a$, alors

$$g(f(a)) = d\big(f(a), f(f(a))\big) < d(a, f(a)) = g(a),$$

ce qui contredit la minimalité. Donc $f(a) = a$.

**Unicité.** Si $a \neq b$ étaient deux points fixes, on aurait $d(a, b) = d(f(a), f(b)) < d(a, b)$, ce qui est absurde.

**2.** On pose $\delta_n = d(x_n, a)$. Comme $\delta_{n+1} = d(f(x_n), f(a)) \leq \delta_n$, la suite $(\delta_n)$ est décroissante et positive : elle converge vers $\delta \geq 0$.

Par compacité, une sous-suite $(x_{\varphi(n)})$ converge vers un point $y \in K$. Par continuité de la distance et de $f$,

$$d(y, a) = \lim \delta_{\varphi(n)} = \delta, \qquad d(f(y), f(a)) = \lim \delta_{\varphi(n) + 1} = \delta.$$

Donc $d(f(y), f(a)) = d(y, a)$, ce qui impose $y = a$. Ainsi $\delta = 0$, c'est-à-dire $x_n \to a$.

**3.** On prend $K = \R$, qui est complet, et $f(x) = \sqrt{1 + x^2}$. Pour tout $t \in \R$, $|f'(t)| = \dfrac{|t|}{\sqrt{1 + t^2}} < 1$. D'après le théorème des accroissements finis, $|f(x) - f(y)| < |x - y|$ pour $x \neq y$. Pourtant, $f(x) > x$ pour tout $x \in \R$ : $f$ n'a pas de point fixe.
""",
    r"$\R$ et $\R^2$ ne sont pas homéomorphes": r"""
**1.** Soit $p \in \R^2$, et soient $A$ et $B$ deux points distincts de $\R^2 \setminus \{p\}$. Si $p$ n'est pas sur le segment $[AB]$, ce segment relie $A$ à $B$ dans $\R^2 \setminus \{p\}$.

Sinon, on choisit un point $C$ hors de la droite $(AB)$. Le segment $[AC]$ ne rencontre la droite $(AB)$ qu'en $A$, donc il ne contient pas $p$. De même pour $[CB]$. Le chemin formé de $[AC]$ puis de $[CB]$ convient.

**2.** On suppose qu'il existe un homéomorphisme $h : \R \to \R^2$. Sa restriction à $\R \setminus \{0\}$ est un homéomorphisme sur $\R^2 \setminus \{h(0)\}$. Ce dernier est connexe par arcs, donc connexe, d'après la question 1. Mais $\R \setminus \{0\}$ n'est pas connexe : il est la réunion disjointe des deux ouverts non vides $]{-\infty}, 0[$ et $]0, +\infty[$. C'est contradictoire.

**3.** Non, par le même raisonnement. Si on retire le point $\frac{1}{2}$ au segment $[0, 1]$, il reste un ensemble qui n'est pas connexe. Mais si on retire un point $(\cos\theta_0, \sin\theta_0)$ au cercle, il reste l'image de l'intervalle $]\theta_0, \theta_0 + 2\pi[$ par l'application continue $\theta \mapsto (\cos\theta, \sin\theta)$, qui est connexe.
""",
    r"$\mathrm{GL}_n(\R)$ est un ouvert dense de $\mathcal{M}_n(\R)$": r"""
**1.** $\mathrm{GL}_n(\R) = \det^{-1}(\R^*)$. Le déterminant est une fonction polynomiale des coefficients, donc continue, et $\R^*$ est un ouvert de $\R$. Donc $\mathrm{GL}_n(\R)$ est un ouvert.

**2.** Soit $A \in \mathcal{M}_n(\R)$. La fonction $t \mapsto \det(A + t I_n)$ est polynomiale, de degré $n$ : elle n'a qu'un nombre fini de racines. Il existe donc $\alpha > 0$ tel qu'elle ne s'annule pas sur $]0, \alpha[$. Pour $k > \dfrac{1}{\alpha}$, la matrice $A_k = A + \dfrac{1}{k} I_n$ est inversible, et $A_k \to A$. Donc $\mathrm{GL}_n(\R)$ est dense.

**3. Si $A$ est inversible**, $AB = A(BA)A^{-1}$ : les matrices $AB$ et $BA$ sont semblables, donc elles ont le même polynôme caractéristique.

**Cas général.** On fixe $B \in \mathcal{M}_n(\R)$ et $\lambda \in \R$. La fonction

$$A \mapsto \det(\lambda I_n - AB) - \det(\lambda I_n - BA)$$

est continue, et nulle sur $\mathrm{GL}_n(\R)$. Cette partie est dense, donc la fonction est nulle sur $\mathcal{M}_n(\R)$. Ainsi $\chi_{AB}(\lambda) = \chi_{BA}(\lambda)$ pour tout $\lambda \in \R$ : ces deux polynômes sont égaux.
""",
    "Théorème de Riesz : la boule unité n'est compacte qu'en dimension finie": r"""
**1.** Soit $a \in E \setminus F$. Comme $F$ est fermé, $\delta = d(a, F)$ est strictement positif. Comme $2\delta > \delta$, il existe $b \in F$ tel que $\delta \leq \|a - b\| \leq 2\delta$. On pose

$$u = \frac{a - b}{\|a - b\|}, \qquad \text{de norme } 1.$$

Soit $x \in F$. Le vecteur $b + \|a - b\|\, x$ appartient à $F$, donc

$$\|u - x\| = \frac{\big\|a - \big(b + \|a - b\|\, x\big)\big\|}{\|a - b\|} \geq \frac{\delta}{2\delta} = \frac{1}{2}.$$

En prenant la borne inférieure sur $x \in F$, $d(u, F) \geq \dfrac{1}{2}$.

**2.** On construit la suite par récurrence. On choisit $u_0$ de norme $1$. Si $u_0, \dots, u_n$ sont construits, on pose $F_n = \operatorname{Vect}(u_0, \dots, u_n)$. Ce sous-espace est de dimension finie, donc fermé, et il est distinct de $E$, qui est de dimension infinie. La question 1 donne $u_{n+1}$ de norme $1$ tel que $d(u_{n+1}, F_n) \geq \dfrac{1}{2}$.

Si $m < n$, alors $u_m \in F_{n-1}$ et $\|u_n - u_m\| \geq d(u_n, F_{n-1}) \geq \dfrac{1}{2}$.

**3.** *Si $E$ est de dimension finie,* la boule unité fermée est fermée et bornée, donc compacte.

*Si $E$ est de dimension infinie,* on prend la suite $(u_n)$ de la question 2, qui est dans la boule unité. Deux termes distincts d'une suite extraite sont toujours à distance au moins $\dfrac{1}{2}$ : aucune suite extraite n'est de Cauchy, donc aucune ne converge. La boule unité fermée n'est pas compacte.
""",
    "Théorème de Banach-Steinhaus par le théorème de Baire": r"""
**1.** Pour $i \in I$, l'application $x \mapsto \|T_i(x)\|$ est continue sur $E$. L'ensemble

$$A_n = \bigcap_{i \in I} \{x \in E : \|T_i(x)\| \leq n\}$$

est donc une intersection de fermés : il est fermé.

Soit $x \in E$. Par hypothèse, $\sup_i \|T_i(x)\|$ est fini : il est majoré par un entier $n$, et $x \in A_n$. Ainsi $E = \displaystyle\bigcup_{n \in \N} A_n$.

L'espace $E$ est complet et non vide. D'après le théorème de Baire, une réunion dénombrable de fermés d'intérieur vide est d'intérieur vide. Comme la réunion des $A_n$ est $E$, l'un d'eux, noté $A_N$, est d'intérieur non vide.

**2.** Il existe $a \in E$ et $r > 0$ tels que la boule fermée de centre $a$ et de rayon $r$ soit incluse dans $A_N$.

Soit $x \in E$ avec $\|x\| \leq 1$. Les vecteurs $a$ et $a + rx$ sont dans $A_N$. Pour tout $i \in I$,

$$r \|T_i(x)\| = \|T_i(a + rx) - T_i(a)\| \leq \|T_i(a + rx)\| + \|T_i(a)\| \leq 2N.$$

Donc $\|T_i\| \leq \dfrac{2N}{r}$ pour tout $i$, et $\displaystyle\sup_{i \in I} \|T_i\| \leq \frac{2N}{r} < +\infty$.

**3.** *Linéarité.* Pour $x, y \in E$ et $\lambda$ scalaire, on passe à la limite dans $T_n(x + \lambda y) = T_n(x) + \lambda T_n(y)$ : on obtient $T(x + \lambda y) = T(x) + \lambda T(y)$.

*Continuité.* Pour tout $x \in E$, la suite $(T_n(x))$ converge, donc elle est bornée. La question 2 s'applique : $M = \displaystyle\sup_n \|T_n\|$ est fini. Alors, pour tous $x \in E$ et $n \in \N$,

$$\|T_n(x)\| \leq M \|x\|,$$

et, en faisant tendre $n$ vers l'infini, $\|T(x)\| \leq M\|x\|$. L'application linéaire $T$ est donc continue.
""",
    "Une infinité de nombres premiers congrus à 3 modulo 4": r"""
**1.** Soit $n \geq 2$ avec $n \equiv 3 \pmod 4$. L'entier $n$ est impair, donc ses facteurs premiers aussi : chacun est congru à $1$ ou à $3$ modulo $4$. S'ils étaient tous congrus à $1$, leur produit $n$ serait congru à $1$ modulo $4$. Ce n'est pas le cas : l'un d'eux est congru à $3$ modulo $4$.

**2.** On suppose qu'il n'y a qu'un nombre fini de nombres premiers congrus à $3$ modulo $4$, notés $p_1, \dots, p_r$. Cette liste n'est pas vide, car elle contient $3$. On pose

$$N = 4 p_1 p_2 \cdots p_r - 1.$$

Alors $N \geq 11$ et $N \equiv -1 \equiv 3 \pmod 4$. D'après la question 1, $N$ a un diviseur premier congru à $3$ modulo $4$ : c'est l'un des $p_i$. Ce $p_i$ divise $N$ et $4 p_1 \cdots p_r$, donc il divise leur différence, $1$. C'est absurde.

Il existe donc une infinité de nombres premiers congrus à $3$ modulo $4$.
""",
    r"Théorème de Wilson : $(p-1)! \equiv -1$ modulo $p$": r"""
**1.** $x^2 \equiv 1 \pmod p$ signifie que $p$ divise $(x - 1)(x + 1)$. Comme $p$ est premier, il divise $x - 1$ ou $x + 1$. Avec $1 \leq x \leq p - 1$, on obtient $x = 1$ ou $x = p - 1$. Réciproquement, ces deux entiers conviennent.

**2.** Si $p = 2$, $(p - 1)! = 1 \equiv -1 \pmod 2$. On suppose $p \geq 3$.

Tout $x \in \{1, \dots, p - 1\}$ a un inverse modulo $p$ et un seul dans ce même ensemble. D'après la question 1, seuls $1$ et $p - 1$ sont leur propre inverse. Les autres se groupent par paires $\{x, x^{-1}\}$, dont le produit est congru à $1$. Donc

$$(p - 1)! \equiv 1 \times (p - 1) \equiv -1 \pmod p.$$

**3.** Soit $d$ un diviseur de $n$ tel que $1 \leq d < n$. Alors $d \leq n - 1$, donc $d$ divise $(n - 1)!$. De plus, $d$ divise $n$, qui divise $(n - 1)! + 1$. Donc $d$ divise la différence, $1$, et $d = 1$.

Le seul diviseur positif de $n$ autre que $n$ est $1$ : $n$ est premier.
""",
    "Théorème chinois : un système de trois congruences": r"""
**Deux premières congruences.** $x = 5k + 2$. On veut $5k + 2 \equiv 3 \ [7]$, soit $5k \equiv 1 \ [7]$. Comme $3 \times 5 = 15 \equiv 1 \ [7]$, on multiplie par $3$ : $k \equiv 3 \ [7]$. Donc $k = 7m + 3$, et $x = 35m + 17$.

**Troisième congruence.** On veut $35m + 17 \equiv 4 \ [9]$. Comme $35 \equiv -1$ et $17 \equiv -1$ modulo $9$, cela s'écrit $-m - 1 \equiv 4 \ [9]$, soit $m \equiv -5 \equiv 4 \ [9]$. Donc $m = 9j + 4$, et

$$x = 35(9j + 4) + 17 = 315j + 157, \qquad j \in \Z.$$

Tous ces raisonnements se remontent : les solutions sont exactement les entiers $157 + 315j$, avec $j \in \Z$. Le plus petit entier naturel est $157$.

**Vérification.** $157 = 5 \times 31 + 2 = 7 \times 22 + 3 = 9 \times 17 + 4$. Que les solutions soient définies modulo $5 \times 7 \times 9 = 315$ est le théorème chinois, ces entiers étant premiers entre eux deux à deux.
""",
    "$n^{13} - n$ est divisible par 2730": r"""
On décompose $2730 = 2 \times 3 \times 5 \times 7 \times 13$. Ces nombres premiers sont distincts : il suffit de montrer que chacun divise $n^{13} - n$.

Soit $p$ l'un d'eux. On remarque que $p - 1 \in \{1, 2, 4, 6, 12\}$ divise toujours $12$. On écrit $12 = (p - 1) m$.

- Si $p$ divise $n$, il divise $n^{13} - n$.
- Sinon, d'après le petit théorème de Fermat, $n^{p-1} \equiv 1 \pmod p$. Donc $n^{12} = (n^{p-1})^m \equiv 1 \pmod p$, et $n^{13} \equiv n \pmod p$.

Dans les deux cas, $p$ divise $n^{13} - n$. Comme $2$, $3$, $5$, $7$ et $13$ sont premiers entre eux deux à deux, leur produit $2730$ divise $n^{13} - n$.
""",
    "Les nombres de Fermat sont premiers entre eux deux à deux": r"""
**1.** Pour $n \geq 1$, on factorise une différence de deux carrés :

$$F_n - 2 = 2^{2^n} - 1 = \left( 2^{2^{n-1}} - 1 \right) \left( 2^{2^{n-1}} + 1 \right) = (F_{n-1} - 2)\, F_{n-1}.$$

On conclut par récurrence. Pour $n = 1$, $F_1 - 2 = 3 = F_0$. Si $F_{n-1} - 2 = F_0 \cdots F_{n-2}$, alors $F_n - 2 = F_0 \cdots F_{n-2} F_{n-1}$.

**2.** Soit $m < n$, et soit $d$ un diviseur positif commun à $F_m$ et $F_n$. D'après la question 1, $F_m$ divise $F_n - 2$, donc $d$ aussi. Ainsi $d$ divise $F_n - (F_n - 2) = 2$. Or $F_n$ est impair, donc $d$ est impair, et $d = 1$.

**3.** Pour tout $n$, $F_n \geq 3$ a au moins un diviseur premier $p_n$. Pour $m \neq n$, $F_m$ et $F_n$ sont premiers entre eux, donc $p_m \neq p_n$. Les nombres premiers $p_0, p_1, p_2, \dots$ sont deux à deux distincts : il y en a une infinité.
""",
    "Nombre de zéros à la fin de $100!$ (formule de Legendre)": r"""
**1.** L'exposant de $p$ dans $n! = 1 \times 2 \times \dots \times n$ est la somme des exposants de $p$ dans les entiers $m \in \{1, \dots, n\}$.

Si l'exposant de $p$ dans $m$ est $\alpha$, alors $m$ est divisible par $p, p^2, \dots, p^\alpha$, et pas par les puissances suivantes : $\alpha$ est le nombre d'entiers $k \geq 1$ tels que $p^k$ divise $m$. On compte donc les couples $(m, k)$ tels que $p^k$ divise $m$, en sommant d'abord sur $m$. Pour $k$ fixé, il y a $\left\lfloor \dfrac{n}{p^k} \right\rfloor$ multiples de $p^k$ entre $1$ et $n$. L'exposant cherché est

$$\sum_{k \geq 1} \left\lfloor \frac{n}{p^k} \right\rfloor,$$

somme dont les termes sont nuls dès que $p^k > n$.

**2.** Le nombre de zéros est le plus grand entier $r$ tel que $10^r = 2^r 5^r$ divise $100!$ : c'est le plus petit des exposants de $2$ et de $5$. D'après la question 1,

- l'exposant de $5$ est $\left\lfloor \dfrac{100}{5} \right\rfloor + \left\lfloor \dfrac{100}{25} \right\rfloor = 20 + 4 = 24$ ;
- l'exposant de $2$ est au moins $\left\lfloor \dfrac{100}{2} \right\rfloor = 50$.

L'écriture de $100!$ se termine donc par $24$ zéros.
""",
    "Un nombre premier congru à 1 modulo 4 est somme de deux carrés": r"""
**1.** On pose $m = \dfrac{p-1}{2}$, qui est un entier pair car $p \equiv 1 \pmod 4$. On regroupe les facteurs de $(p-1)!$ en deux moitiés :

$$(p-1)! = \prod_{k=1}^{m} k \cdot \prod_{k=1}^{m} (p - k) \equiv m! \cdot (-1)^m\, m! = a^2 \pmod p.$$

D'après le théorème de Wilson, $a^2 \equiv -1 \pmod p$.

**2.** On pose $s = \lfloor \sqrt{p} \rfloor$. Il y a $(s+1)^2$ couples $(x, y)$, et $s + 1 > \sqrt{p}$, donc $(s+1)^2 > p$. Comme il n'y a que $p$ classes modulo $p$, le principe des tiroirs donne deux couples distincts $(x, y)$ et $(x', y')$ tels que $x - ay \equiv x' - ay' \pmod p$.

**3.** On pose $u = x - x'$ et $v = y - y'$. Alors $u \equiv av \pmod p$, donc

$$u^2 + v^2 \equiv (a^2 + 1) v^2 \equiv 0 \pmod p.$$

Les couples sont distincts, donc $u^2 + v^2 > 0$. De plus $|u| \leq s$ et $|v| \leq s$. Comme $p$ est premier, ce n'est pas un carré, et $s < \sqrt{p}$. Ainsi

$$0 < u^2 + v^2 \leq 2s^2 < 2p.$$

Le seul multiple de $p$ strictement compris entre $0$ et $2p$ est $p$ : donc $u^2 + v^2 = p$.

**4.** Non. Modulo $4$, un carré est congru à $0$ ou à $1$. Une somme de deux carrés est donc congrue à $0$, $1$ ou $2$, jamais à $3$.
""",
    "Distance entre deux droites non coplanaires de l'espace": r"""
**1.** On calcule $\overrightarrow{AB} = (-1, 1, 1)$ et

$$\vec{u} \wedge \vec{v} = (1, 1, 0) \wedge (0, 1, 1) = (1, -1, 1).$$

Alors $\det(\overrightarrow{AB}, \vec{u}, \vec{v}) = \overrightarrow{AB} \cdot (\vec{u} \wedge \vec{v}) = -1 - 1 + 1 = -1$. Ce déterminant n'est pas nul : les droites ne sont pas coplanaires.

**2.** On écrit $H_1 = (1 + s,\, s,\, 0)$ et $H_2 = (0,\, 1 + t,\, 1 + t)$, avec $s, t \in \R$. Alors

$$\overrightarrow{H_1 H_2} = (-1 - s,\ 1 + t - s,\ 1 + t).$$

Les conditions d'orthogonalité donnent

$$\overrightarrow{H_1 H_2} \cdot \vec{u} = t - 2s = 0 \qquad \text{et} \qquad \overrightarrow{H_1 H_2} \cdot \vec{v} = 2 + 2t - s = 0.$$

On remplace $t$ par $2s$ : $2 + 3s = 0$, d'où $s = -\dfrac{2}{3}$ et $t = -\dfrac{4}{3}$. Les points cherchés sont

$$H_1 = \left(\frac{1}{3}, -\frac{2}{3}, 0\right), \qquad H_2 = \left(0, -\frac{1}{3}, -\frac{1}{3}\right).$$

**3.** On trouve $\overrightarrow{H_1 H_2} = \left(-\dfrac{1}{3}, \dfrac{1}{3}, -\dfrac{1}{3}\right)$, de norme $\dfrac{\sqrt{3}}{3}$.

C'est bien la plus petite distance. Si $M_1 \in D_1$ et $M_2 \in D_2$, le vecteur $\overrightarrow{M_1 M_2} = \overrightarrow{M_1 H_1} + \overrightarrow{H_1 H_2} + \overrightarrow{H_2 M_2}$ est la somme de $\overrightarrow{H_1 H_2}$ et d'un vecteur $\vec{w}$ du plan engendré par $\vec{u}$ et $\vec{v}$, qui lui est orthogonal. Le théorème de Pythagore donne

$$M_1 M_2^2 = H_1 H_2^2 + \|\vec{w}\|^2 \geq H_1 H_2^2.$$

La distance entre $D_1$ et $D_2$ est donc $\dfrac{\sqrt{3}}{3}$.
""",
    "Projeté orthogonal et symétrique d'un point par rapport à un plan": r"""
Le vecteur $\vec{n} = (1, 2, -2)$ est normal à $P$, et $\|\vec{n}\|^2 = 1 + 4 + 4 = 9$.

**1.** $H$ est l'intersection de $P$ et de la droite passant par $A$ et dirigée par $\vec{n}$. On écrit $H = (2 + t, 3 + 2t, -2 - 2t)$ et on reporte dans l'équation de $P$ :

$$(2 + t) + 2(3 + 2t) - 2(-2 - 2t) = 12 + 9t = 3, \qquad \text{donc} \qquad t = -1.$$

Ainsi $H = (1, 1, 0)$. On vérifie que $1 + 2 - 0 = 3$.

**2.** $H$ est le milieu de $[AA']$, donc $A' = 2H - A = (2 - 2, 2 - 3, 0 + 2) = (0, -1, 2)$.

**3.** La distance de $A$ à $P$ est $AH = |t| \cdot \|\vec{n}\| = 3$.
""",
    r"Similitude directe $z \mapsto (1+i)z + 2 - i$ : centre, rapport, angle": r"""
**1.** $f(z) = z$ équivaut à $iz + 2 - i = 0$, soit $z = \dfrac{-(2 - i)}{i} = i(2 - i) = 1 + 2i$. L'unique point fixe est $\omega = 1 + 2i$.

**2.** Comme $\omega = (1 + i)\omega + 2 - i$, on soustrait cette égalité à $f(z) = (1 + i)z + 2 - i$ :

$$f(z) - \omega = (1 + i)(z - \omega).$$

Or $1 + i = \sqrt{2}\, e^{i\pi/4}$. Donc $f$ est la similitude directe de centre $\omega$, de rapport $\sqrt{2}$ et d'angle $\dfrac{\pi}{4}$.

**3.** Une similitude de rapport $\sqrt{2}$ transforme un cercle de rayon $1$ en un cercle de rayon $\sqrt{2}$, dont le centre est l'image du centre. Comme $f(0) = 2 - i$, l'image est le cercle de centre $2 - i$ et de rayon $\sqrt{2}$.
""",
    r"Longueur et aire de la cardioïde $\rho = 1 + \cos\theta$": r"""
**1.** $\rho(-\theta) = \rho(\theta)$ : la courbe est symétrique par rapport à l'axe des abscisses. On l'étudie sur $[0, \pi]$, où $\rho$ décroît de $2$ à $0$. Elle part du point $(2, 0)$, passe par $(0, 1)$ pour $\theta = \dfrac{\pi}{2}$, et arrive à l'origine pour $\theta = \pi$, avec une tangente horizontale. La symétrie donne l'autre moitié : c'est une courbe en forme de cœur, avec un point de rebroussement à l'origine.

**2.** L'aire est

$$\frac{1}{2} \int_{-\pi}^{\pi} \rho(\theta)^2\,\mathrm{d}\theta = \frac{1}{2} \int_{-\pi}^{\pi} (1 + 2\cos\theta + \cos^2\theta)\,\mathrm{d}\theta = \frac{1}{2} (2\pi + 0 + \pi) = \frac{3\pi}{2}.$$

**3.** $\rho'(\theta) = -\sin\theta$, donc

$$\rho^2 + \rho'^2 = 1 + 2\cos\theta + \cos^2\theta + \sin^2\theta = 2(1 + \cos\theta) = 4\cos^2\frac{\theta}{2}.$$

Pour $\theta \in [-\pi, \pi]$, $\cos \dfrac{\theta}{2} \geq 0$. La longueur est

$$\int_{-\pi}^{\pi} 2\cos\frac{\theta}{2}\,\mathrm{d}\theta = \left[ 4\sin\frac{\theta}{2} \right]_{-\pi}^{\pi} = 8.$$
""",
    "Cercle orthoptique d'une ellipse": r"""
**1.** Les abscisses des points communs à la droite et à $\mathcal{E}$ vérifient, après multiplication par $a^2 b^2$,

$$(a^2 m^2 + b^2)\, x^2 + 2a^2 m p\, x + a^2 (p^2 - b^2) = 0.$$

La droite est tangente à l'ellipse si et seulement si cette équation a une racine double. Son discriminant réduit est

$$a^4 m^2 p^2 - a^2 (p^2 - b^2)(a^2 m^2 + b^2) = a^2 b^2 (a^2 m^2 + b^2 - p^2).$$

La condition est donc $p^2 = a^2 m^2 + b^2$.

**2.** Les tangentes verticales de $\mathcal{E}$ sont $x = \pm a$ : elles ne passent pas par $M$, car $x_0^2 \neq a^2$. Une droite de pente $m$ passant par $M$ a pour ordonnée à l'origine $p = y_0 - m x_0$. D'après la question 1, elle est tangente si et seulement si $(y_0 - m x_0)^2 = a^2 m^2 + b^2$, c'est-à-dire

$$(x_0^2 - a^2)\, m^2 - 2x_0 y_0\, m + y_0^2 - b^2 = 0.$$

**3. Cas $x_0^2 \neq a^2$.** Deux droites de pentes $m_1$ et $m_2$ sont perpendiculaires si et seulement si $m_1 m_2 = -1$. Le produit des racines de l'équation précédente est $\dfrac{y_0^2 - b^2}{x_0^2 - a^2}$. S'il vaut $-1$, il est négatif : le discriminant est strictement positif et les racines sont réelles et distinctes. Le point $M$ convient donc si et seulement si $y_0^2 - b^2 = a^2 - x_0^2$, soit $x_0^2 + y_0^2 = a^2 + b^2$.

**Cas $x_0^2 = a^2$.** La tangente verticale $x = x_0$ passe par $M$. Les seules tangentes perpendiculaires à une tangente verticale sont $y = \pm b$. Par ailleurs, une seule autre tangente passe par $M$ : le point convient si et seulement si $y_0^2 = b^2$, ce qui équivaut encore à $x_0^2 + y_0^2 = a^2 + b^2$.

L'ensemble cherché est bien le cercle d'équation $x^2 + y^2 = a^2 + b^2$.
""",
    "Hélice circulaire : longueur, courbure et torsion": r"""
On pose $c = \sqrt{a^2 + b^2}$.

**1.** $M'(t) = (-a\sin t, a\cos t, b)$, donc $\|M'(t)\| = \sqrt{a^2 + b^2} = c$. La longueur est $\displaystyle\int_0^{2\pi} c\,\mathrm{d}t = 2\pi\sqrt{a^2 + b^2}$.

**2.** On note $s$ l'abscisse curviligne : $\dfrac{\mathrm{d}s}{\mathrm{d}t} = c$. Le vecteur tangent unitaire est

$$\vec{T} = \frac{1}{c}(-a\sin t, \ a\cos t, \ b), \qquad \frac{\mathrm{d}\vec{T}}{\mathrm{d}s} = \frac{1}{c} \frac{\mathrm{d}\vec{T}}{\mathrm{d}t} = \frac{a}{c^2}(-\cos t, \ -\sin t, \ 0).$$

Le vecteur normal est le vecteur unitaire de même direction et de même sens, et $\vec{B} = \vec{T} \wedge \vec{N}$ :

$$\vec{N} = (-\cos t, \ -\sin t, \ 0), \qquad \vec{B} = \frac{1}{c}(b\sin t, \ -b\cos t, \ a).$$

**3.** La courbure est définie par $\dfrac{\mathrm{d}\vec{T}}{\mathrm{d}s} = \kappa \vec{N}$ : $\kappa = \dfrac{a}{a^2 + b^2}$.

Avec la convention $\dfrac{\mathrm{d}\vec{B}}{\mathrm{d}s} = -\tau \vec{N}$, on calcule

$$\frac{\mathrm{d}\vec{B}}{\mathrm{d}s} = \frac{1}{c^2}(b\cos t, \ b\sin t, \ 0) = -\frac{b}{c^2}\, \vec{N}, \qquad \text{donc} \qquad \tau = \frac{b}{a^2 + b^2}.$$

La courbure et la torsion ne dépendent pas de $t$.
""",
    "Théorème de Cayley-Hamilton par densité des matrices diagonalisables": r"""
**1.** On écrit $A = P D P^{-1}$, avec $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Les $\lambda_i$ sont les racines de $\chi_A$. Donc

$$\chi_A(A) = P\, \chi_A(D)\, P^{-1} = P \operatorname{diag}\big(\chi_A(\lambda_1), \dots, \chi_A(\lambda_n)\big) P^{-1} = 0.$$

**2.** Soit $A \in \mathcal{M}_n(\C)$. Elle est trigonalisable : $A = P T P^{-1}$, avec $T$ triangulaire supérieure de coefficients diagonaux $t_1, \dots, t_n$. Pour $\varepsilon > 0$, on pose

$$A_\varepsilon = P \big( T + \varepsilon \operatorname{diag}(1, 2, \dots, n) \big) P^{-1}.$$

Les valeurs propres de $A_\varepsilon$ sont les $t_i + i\varepsilon$ (ici, $i$ est l'indice). Pour $i \neq j$, l'égalité $t_i + i\varepsilon = t_j + j\varepsilon$ n'a lieu que pour une valeur de $\varepsilon$ au plus. Pour $\varepsilon$ assez petit, les valeurs propres sont donc deux à deux distinctes, et $A_\varepsilon$ est diagonalisable. Or $A_\varepsilon \to A$ quand $\varepsilon \to 0$.

**3.** Les coefficients de $\chi_A$ sont des fonctions polynomiales des coefficients de $A$. L'application $A \mapsto \chi_A(A)$ est donc continue sur $\mathcal{M}_n(\C)$. Elle est nulle sur une partie dense, d'après les questions 1 et 2 : elle est nulle partout.

Une matrice réelle est aussi une matrice complexe, avec le même polynôme caractéristique : le résultat est vrai dans $\mathcal{M}_n(\R)$.
""",
    "Théorème de Weierstrass par les polynômes de Bernstein": r"""
**1.** Soit $x \in [0, 1]$, et soit $X$ une variable de loi binomiale $\mathcal{B}(n, x)$. Alors $P(X = k) = \dbinom{n}{k} x^k (1 - x)^{n-k}$, $E(X) = nx$ et $V(X) = nx(1 - x)$. D'après le théorème de transfert, la somme est

$$E\left[ \left( \frac{X}{n} - x \right)^2 \right] = V\left( \frac{X}{n} \right) = \frac{nx(1 - x)}{n^2} = \frac{x(1 - x)}{n}.$$

**2.** On note $p_k = \dbinom{n}{k} x^k (1 - x)^{n-k}$, de sorte que $\displaystyle\sum_{k=0}^{n} p_k = 1$. Alors

$$|B_n(f)(x) - f(x)| = \left| \sum_{k=0}^{n} \left( f\left( \tfrac{k}{n} \right) - f(x) \right) p_k \right| \leq \sum_{k=0}^{n} \left| f\left( \tfrac{k}{n} \right) - f(x) \right| p_k.$$

- Les indices tels que $\left| \frac{k}{n} - x \right| \leq \delta$ contribuent pour au plus $\varepsilon \displaystyle\sum p_k \leq \varepsilon$.
- Pour les autres, $\left| f\left( \frac{k}{n} \right) - f(x) \right| \leq 2\|f\|_\infty$ et $1 \leq \dfrac{1}{\delta^2} \left( \dfrac{k}{n} - x \right)^2$. D'après la question 1, leur contribution est au plus

$$\frac{2\|f\|_\infty}{\delta^2} \cdot \frac{x(1 - x)}{n} \leq \frac{\|f\|_\infty}{2n\delta^2},$$

car $x(1 - x) \leq \dfrac{1}{4}$.

**3.** Soit $\varepsilon > 0$. D'après le théorème de Heine, $f$ est uniformément continue sur $[0, 1]$ : il existe $\delta > 0$ comme à la question 2, et il ne dépend pas de $x$. Pour $n$ assez grand, $\dfrac{\|f\|_\infty}{2n\delta^2} \leq \varepsilon$. Donc, pour tout $x \in [0, 1]$, $|B_n(f)(x) - f(x)| \leq 2\varepsilon$.

Les fonctions $B_n(f)$ sont polynomiales, et elles convergent uniformément vers $f$ sur $[0, 1]$.
""",
    "Décomposition de Dunford : existence et unicité": r"""
**1.** On écrit $\chi_u = \displaystyle\prod_{i=1}^{r} (X - \lambda_i)^{m_i}$, avec les $\lambda_i$ distincts. D'après le théorème de Cayley-Hamilton et le lemme des noyaux,

$$E = F_1 \oplus \dots \oplus F_r, \qquad F_i = \operatorname{Ker}(u - \lambda_i \operatorname{Id})^{m_i}.$$

On note $p_i$ la projection sur $F_i$ parallèlement aux autres. On pose $d = \displaystyle\sum_{i=1}^{r} \lambda_i p_i$ et $n = u - d$.

- $d$ est diagonalisable : sur $F_i$, c'est $\lambda_i \operatorname{Id}$.
- $F_i$ est stable par $u$ et par $d$, donc par $n$. Sur $F_i$, $n = u - \lambda_i \operatorname{Id}$, donc $n^{m_i} = 0$. Ainsi $n$ est nilpotent.
- Sur chaque $F_i$, $d$ est une homothétie, donc elle commute avec $n$. Ainsi $d \circ n = n \circ d$ sur $E$.

**2.** On pose $Q_i = \displaystyle\prod_{j \neq i} (X - \lambda_j)^{m_j}$. Ces polynômes sont premiers entre eux dans leur ensemble. D'après le théorème de Bézout, il existe $U_1, \dots, U_r$ tels que $\displaystyle\sum_{i=1}^{r} U_i Q_i = 1$. On pose $q_i = (U_i Q_i)(u)$.

Si $j \neq i$, $(X - \lambda_j)^{m_j}$ divise $Q_i$, donc $q_i$ est nul sur $F_j$. Comme $\displaystyle\sum_i q_i = \operatorname{Id}$, $q_i$ est l'identité sur $F_i$. Donc $q_i = p_i$ : chaque $p_i$ est un polynôme en $u$. Par conséquent, $d$ et $n = u - d$ aussi.

**3.** Soit $(d', n')$ un autre couple qui convient. $d'$ commute avec $n'$, donc avec $u = d' + n'$, donc avec tout polynôme en $u$, en particulier avec $d$. De même, $n'$ commute avec $n$. On écrit

$$d - d' = n' - n.$$

- $d$ et $d'$ sont diagonalisables et commutent : ils sont diagonalisables dans une même base, donc $d - d'$ est diagonalisable.
- $n$ et $n'$ sont nilpotents et commutent : la formule du binôme montre que $n' - n$ est nilpotent.

Un endomorphisme diagonalisable et nilpotent est nul, car sa seule valeur propre est $0$. Donc $d = d'$ et $n = n'$.
""",
    r"Irrationalité de $\pi$ (preuve de Niven)": r"""
**1.** Pour $x \in \, ]0, \pi[$, $0 < bx < b\pi = a$, donc $P_n(x) > 0$, et $\sin x > 0$. La fonction intégrée est continue, positive et non nulle : $I_n > 0$. De plus, sur $[0, \pi]$, $0 \leq x(a - bx) \leq \pi a$, donc

$$0 < I_n \leq \pi\, \frac{(\pi a)^n}{n!} \xrightarrow[n \to +\infty]{} 0.$$

**2.** On développe $x^n (a - bx)^n = \displaystyle\sum_{j=n}^{2n} c_j x^j$, où les $c_j$ sont des entiers. Alors $P_n^{(k)}(0) = \dfrac{k!}{n!} c_k$ si $n \leq k \leq 2n$, et $0$ sinon. Pour $k \geq n$, $\dfrac{k!}{n!}$ est un entier, donc $P_n^{(k)}(0) \in \Z$.

Comme $a = b\pi$, on a $a - b(\pi - x) = bx$, et

$$P_n(\pi - x) = \frac{(\pi - x)^n (bx)^n}{n!} = \frac{x^n (b\pi - bx)^n}{n!} = P_n(x).$$

En dérivant $k$ fois, $P_n^{(k)}(\pi) = (-1)^k P_n^{(k)}(0) \in \Z$.

**3.** Deux intégrations par parties donnent, pour tout polynôme $P$,

$$\int_0^{\pi} P(x)\sin x\,\mathrm{d}x = P(0) + P(\pi) - \int_0^{\pi} P''(x)\sin x\,\mathrm{d}x.$$

On recommence avec $P''$, puis $P^{(4)}$, et ainsi de suite. Comme $P_n$ est de degré $2n$, sa dérivée d'ordre $2n + 2$ est nulle, et

$$I_n = \sum_{k=0}^{n} (-1)^k \left( P_n^{(2k)}(0) + P_n^{(2k)}(\pi) \right).$$

D'après la question 2, $I_n$ est un entier, pour tout $n \geq 1$.

**Conclusion.** $I_n$ est un entier strictement positif, donc $I_n \geq 1$ pour tout $n$. Mais $I_n \to 0$ : c'est absurde. Donc $\pi$ est irrationnel.
""",
}
