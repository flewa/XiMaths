CORRIGES = {
    r"Valeur exacte de $\cos(2\pi/5)$ par les racines cinquièmes de l'unité": r"""
**1.** $\omega \neq 1$ et $\omega^5 = 1$. C'est une somme géométrique :

$$1 + \omega + \omega^2 + \omega^3 + \omega^4 = \frac{1 - \omega^5}{1 - \omega} = 0.$$

**2.** D'après la question 1, $a + b = -1$. On développe le produit, en utilisant $\omega^5 = 1$ :

$$ab = (\omega + \omega^4)(\omega^2 + \omega^3) = \omega^3 + \omega^4 + \omega^6 + \omega^7 = \omega^3 + \omega^4 + \omega + \omega^2 = -1.$$

**3.** Comme $\omega^4 = \omega^{-1} = \overline{\omega}$, on a $a = \omega + \overline{\omega} = 2 \cos \dfrac{2\pi}{5}$.

D'après la question 2, $a$ et $b$ sont les racines de $X^2 + X - 1$, c'est-à-dire $\dfrac{-1 + \sqrt{5}}{2}$ et $\dfrac{-1 - \sqrt{5}}{2}$. Or $0 < \dfrac{2\pi}{5} < \dfrac{\pi}{2}$, donc $a > 0$. Ainsi $a = \dfrac{\sqrt{5} - 1}{2}$, et

$$\cos \frac{2\pi}{5} = \frac{\sqrt{5} - 1}{4}.$$
""",
    r"Solutions de l'équation $z^6 = \overline{z}$": r"""
$z = 0$ est solution. On suppose maintenant $z \neq 0$.

**Le module.** Si $z^6 = \overline{z}$, alors $|z|^6 = |z|$, donc $|z|^5 = 1$ et $|z| = 1$.

**L'argument.** On multiplie l'équation par $z$ : $z^7 = z \overline{z} = |z|^2 = 1$.

**Réciproque.** Si $z^7 = 1$, alors $|z| = 1$, donc $\overline{z} = \dfrac{1}{z}$, et $z^6 = \dfrac{z^7}{z} = \dfrac{1}{z} = \overline{z}$.

Les solutions sont donc $0$ et les sept racines septièmes de l'unité, $e^{2ik\pi/7}$ pour $k \in \{0, 1, \dots, 6\}$. Il y en a $8$.
""",
    r"Somme des $\binom{n}{k} \cos(k\theta)$": r"""
**1.** $S_n$ est la partie réelle d'une somme que l'on calcule avec la formule du binôme :

$$S_n = \operatorname{Re} \sum_{k=0}^{n} \binom{n}{k} e^{ik\theta} = \operatorname{Re} \left( 1 + e^{i\theta} \right)^n.$$

On factorise par l'angle moitié : $1 + e^{i\theta} = e^{i\theta/2} \left( e^{-i\theta/2} + e^{i\theta/2} \right) = 2 \cos\left(\dfrac{\theta}{2}\right) e^{i\theta/2}$. Donc

$$S_n = \operatorname{Re} \left( 2^n \cos^n\left(\frac{\theta}{2}\right) e^{in\theta/2} \right) = 2^n \cos^n\left(\frac{\theta}{2}\right) \cos\left(\frac{n\theta}{2}\right).$$

**2.** On prend $n = 6$ et $\theta = \dfrac{\pi}{3}$ :

$$2^6 \cos^6\left(\frac{\pi}{6}\right) \cos(\pi) = -64 \left( \frac{\sqrt{3}}{2} \right)^6 = -64 \cdot \frac{27}{64} = -27.$$
""",
    r"Limite de $(\cos x)^{1/x^2}$ en 0": r"""
Au voisinage de $0$, $\cos x > 0$, et

$$(\cos x)^{1/x^2} = \exp\left( \frac{\ln(\cos x)}{x^2} \right).$$

Quand $x \to 0$, $\cos x \to 1$, donc $\ln(\cos x) \sim \cos x - 1 \sim -\dfrac{x^2}{2}$. Ainsi

$$\frac{\ln(\cos x)}{x^2} \xrightarrow[x \to 0]{} -\frac{1}{2}.$$

L'exponentielle est continue : la limite cherchée est $e^{-1/2} = \dfrac{1}{\sqrt{e}}$.
""",
    r"Développement limité de $\arcsin x$ à l'ordre 5": r"""
**1.** Au voisinage de $0$, on a $(1 + u)^\alpha = 1 + \alpha u + \dfrac{\alpha(\alpha - 1)}{2} u^2 + o(u^2)$. Avec $\alpha = -\dfrac{1}{2}$ et $u = -x^2$, qui tend vers $0$ :

$$\frac{1}{\sqrt{1 - x^2}} = 1 + \frac{1}{2} x^2 + \frac{3}{8} x^4 + o(x^4).$$

En effet $\dfrac{\alpha(\alpha-1)}{2} = \dfrac{1}{2} \cdot \left(-\dfrac{1}{2}\right) \cdot \left(-\dfrac{3}{2}\right) = \dfrac{3}{8}$.

**2.** La fonction $\arcsin$ est dérivable sur $]-1, 1[$, et sa dérivée est $x \mapsto \dfrac{1}{\sqrt{1 - x^2}}$. Un développement limité de la dérivée s'intègre terme à terme, en ajoutant la valeur de la fonction en $0$. Comme $\arcsin 0 = 0$ :

$$\arcsin x = x + \frac{x^3}{6} + \frac{3}{40} x^5 + o(x^5).$$

**3.** Le coefficient de $x^5$ est $\dfrac{3}{40}$.

**À retenir.** On intègre un développement limité sans précaution, mais on ne le dérive pas en général : l'ordre des calculs compte.
""",
    "Le nombre e est irrationnel": r"""
**1.** $u_{n+1} - u_n = \dfrac{1}{(n + 1)!} > 0$ : $(u_n)$ est strictement croissante. Ensuite,

$$v_{n+1} - v_n = \frac{1}{(n + 1)!} + \frac{1}{(n + 1)(n + 1)!} - \frac{1}{n \cdot n!} = \frac{n(n + 1) + n - (n + 1)^2}{n(n + 1)(n + 1)!} = \frac{-1}{n(n + 1)(n + 1)!} < 0.$$

$(v_n)$ est strictement décroissante. Enfin, $v_n - u_n = \dfrac{1}{n \cdot n!} \to 0$. Les deux suites sont adjacentes.

**2.** Comme les suites sont strictement monotones, $u_n < e < v_n$ pour tout $n \geq 1$. On suppose $e = \dfrac{p}{q}$, et on multiplie par $q!$ l'encadrement écrit pour $n = q$ :

$$q!\, u_q < q!\, \frac{p}{q} < q!\, u_q + \frac{1}{q}.$$

Or $q!\, u_q = \displaystyle\sum_{k=0}^{q} \frac{q!}{k!}$ est un entier, et $q!\, \dfrac{p}{q} = (q - 1)!\, p$ aussi. Leur différence est donc un entier strictement compris entre $0$ et $\dfrac{1}{q} \leq 1$. Un tel entier n'existe pas : $e$ est irrationnel.
""",
    "Lemme de Cesàro et suite $u_{n+1} = u_n + 1/u_n$": r"""
**1.** Soit $\varepsilon > 0$. Il existe $N \in \N^*$ tel que, pour tout $k \geq N$, $|a_k - \ell| \leq \dfrac{\varepsilon}{2}$. Pour $n > N$,

$$\left| \frac{1}{n} \sum_{k=0}^{n-1} a_k - \ell \right| = \left| \frac{1}{n} \sum_{k=0}^{n-1} (a_k - \ell) \right| \leq \frac{1}{n} \sum_{k=0}^{N-1} |a_k - \ell| + \frac{1}{n} \sum_{k=N}^{n-1} \frac{\varepsilon}{2} \leq \frac{C}{n} + \frac{\varepsilon}{2},$$

où $C = \displaystyle\sum_{k=0}^{N-1} |a_k - \ell|$ ne dépend pas de $n$. Pour $n$ assez grand, $\dfrac{C}{n} \leq \dfrac{\varepsilon}{2}$, et la différence est majorée par $\varepsilon$.

**2.** Par récurrence, $u_n$ est bien défini et $u_n \geq 1$. Donc $u_{n+1} - u_n = \dfrac{1}{u_n} > 0$ : $(u_n)$ est croissante.

Si elle était majorée, elle convergerait vers un réel $\ell \geq 1$. En passant à la limite dans la relation, on aurait $\ell = \ell + \dfrac{1}{\ell}$, ce qui est impossible. Donc $u_n \to +\infty$.

**3.** On élève la relation au carré :

$$u_{n+1}^2 - u_n^2 = 2 + \frac{1}{u_n^2} \xrightarrow[n \to +\infty]{} 2.$$

On applique le lemme de Cesàro à cette suite. La somme est télescopique :

$$\frac{1}{n} \sum_{k=0}^{n-1} (u_{k+1}^2 - u_k^2) = \frac{u_n^2 - u_0^2}{n} \longrightarrow 2.$$

Comme $\dfrac{u_0^2}{n} \to 0$, on obtient $\dfrac{u_n^2}{n} \to 2$. Puisque $u_n > 0$, $u_n \sim \sqrt{2n}$.
""",
    "Moyenne arithmético-géométrique de deux réels": r"""
**1.** Par récurrence, $a_n$ et $b_n$ sont strictement positifs. Pour tout $n$,

$$a_{n+1} - b_{n+1} = \frac{a_n + b_n - 2\sqrt{a_n b_n}}{2} = \frac{\left(\sqrt{a_n} - \sqrt{b_n}\right)^2}{2} \geq 0.$$

Comme $b_0 < a_0$, on a donc $b_n \leq a_n$ pour tout $n \in \N$. On en déduit $a_{n+1} = \dfrac{a_n + b_n}{2} \leq a_n$ et $b_{n+1} = \sqrt{a_n b_n} \geq \sqrt{b_n^2} = b_n$.

**2.** Comme $b_{n+1} \geq b_n$,

$$a_{n+1} - b_{n+1} \leq a_{n+1} - b_n = \frac{a_n - b_n}{2}.$$

Par récurrence, $0 \leq a_n - b_n \leq \dfrac{a_0 - b_0}{2^n}$, donc $a_n - b_n \to 0$. De plus, $(a_n)$ est décroissante et $(b_n)$ est croissante : les deux suites sont adjacentes. Elles convergent vers une même limite, la moyenne arithmético-géométrique de $a_0$ et $b_0$.

**3.** L'égalité a été établie à la question 1. On utilise la quantité conjuguée :

$$\sqrt{a_n} - \sqrt{b_n} = \frac{a_n - b_n}{\sqrt{a_n} + \sqrt{b_n}}, \qquad \text{avec} \qquad \left(\sqrt{a_n} + \sqrt{b_n}\right)^2 \geq \left(2\sqrt{b_0}\right)^2 = 4b_0,$$

car $a_n \geq b_n \geq b_0$. Donc

$$a_{n+1} - b_{n+1} = \frac{\left(\sqrt{a_n} - \sqrt{b_n}\right)^2}{2} \leq \frac{(a_n - b_n)^2}{8 b_0}.$$

L'écart est à peu près élevé au carré à chaque étape : le nombre de décimales exactes double.
""",
    "Une fonction continue et injective sur un intervalle est strictement monotone": r"""
Soient $a < b$ et $c < d$ quatre points de $I$. On montre que $f(b) - f(a)$ et $f(d) - f(c)$ sont de même signe.

Pour $t \in [0, 1]$, on pose

$$x(t) = (1 - t)a + tc, \qquad y(t) = (1 - t)b + td, \qquad g(t) = f(y(t)) - f(x(t)).$$

Comme $I$ est un intervalle, $x(t)$ et $y(t)$ sont dans $I$, et $g$ est bien définie. Elle est continue, par composition.

Pour tout $t \in [0, 1]$, $y(t) - x(t) = (1 - t)(b - a) + t(d - c) > 0$, donc $x(t) \neq y(t)$. Par injectivité de $f$, $g(t) \neq 0$.

La fonction $g$ est continue sur $[0, 1]$ et ne s'annule pas. D'après le théorème des valeurs intermédiaires, elle garde un signe constant. Donc $g(0) = f(b) - f(a)$ et $g(1) = f(d) - f(c)$ sont de même signe.

**Conclusion.** Le signe de $f(b) - f(a)$ est le même pour tous les couples $a < b$ de $I$. S'il est positif, $f$ est strictement croissante. S'il est négatif, $f$ est strictement décroissante.
""",
    "Théorème de la corde universelle": r"""
**1.** Pour $x \in \left[0, \dfrac{1}{2}\right]$, on pose $g(x) = f\left(x + \dfrac{1}{2}\right) - f(x)$. La fonction $g$ est continue. Comme $f(1) = f(0)$,

$$g(0) = f\left(\tfrac{1}{2}\right) - f(0) \qquad \text{et} \qquad g\left(\tfrac{1}{2}\right) = f(1) - f\left(\tfrac{1}{2}\right) = -g(0).$$

$g(0)$ et $g\left(\frac{1}{2}\right)$ sont de signes opposés, ou nuls. D'après le théorème des valeurs intermédiaires, $g$ s'annule en un point $x$, et $f\left(x + \dfrac{1}{2}\right) = f(x)$.

**2.** Pour $x \in \left[0, 1 - \dfrac{1}{n}\right]$, on pose $g(x) = f\left(x + \dfrac{1}{n}\right) - f(x)$. La fonction $g$ est continue, et une somme télescopique donne

$$\sum_{k=0}^{n-1} g\left( \frac{k}{n} \right) = \sum_{k=0}^{n-1} \left( f\left( \frac{k + 1}{n} \right) - f\left( \frac{k}{n} \right) \right) = f(1) - f(0) = 0.$$

Si l'un des termes est nul, c'est terminé. Sinon, comme leur somme est nulle, l'un est strictement positif et un autre strictement négatif. D'après le théorème des valeurs intermédiaires, $g$ s'annule entre ces deux points.
""",
    "Théorème de Darboux : une dérivée vérifie la propriété des valeurs intermédiaires": r"""
**1.** $f$ est dérivable, donc continue sur le segment $[a, b]$ : elle y atteint son minimum en un point $c$.

- Ce n'est pas $a$. En effet, $\dfrac{f(x) - f(a)}{x - a} \to f'(a) < 0$ quand $x \to a$. Il existe donc $x > a$ tel que $f(x) < f(a)$.
- Ce n'est pas $b$. En effet, $\dfrac{f(x) - f(b)}{x - b} \to f'(b) > 0$ quand $x \to b$. Il existe donc $x < b$ tel que $f(x) < f(b)$, car $x - b < 0$.

Donc $c \in \, ]a, b[$. En un extremum intérieur, la dérivée s'annule : $f'(c) = 0$.

**2.** Si $y = f'(a)$ ou $y = f'(b)$, on prend $c = a$ ou $c = b$. Sinon, on pose $g(x) = f(x) - yx$, qui est dérivable, de dérivée $g' = f' - y$.

- Si $f'(a) < y < f'(b)$, alors $g'(a) < 0 < g'(b)$. La question 1 donne $c \in \, ]a, b[$ tel que $g'(c) = 0$, c'est-à-dire $f'(c) = y$.
- Si $f'(b) < y < f'(a)$, on applique la question 1 à $-g$.

**3.** Non. Si $F$ était dérivable sur $\R$ avec $F'(x) = \lfloor x \rfloor$ pour tout $x$, on aurait $F'(0) = 0$ et $F'(1) = 1$. D'après la question 2, $F'$ prendrait la valeur $\dfrac{1}{2}$. Or la partie entière ne prend que des valeurs entières.
""",
    r"Si $f'$ tend vers $\ell$ en $+\infty$, alors $f(x)/x$ aussi": r"""
Soit $\varepsilon > 0$. Il existe $A > 0$ tel que, pour tout $x \geq A$, $|f'(x) - \ell| \leq \dfrac{\varepsilon}{2}$.

Soit $x > A$. D'après le théorème des accroissements finis, il existe $c \in \, ]A, x[$ tel que $f(x) - f(A) = f'(c)(x - A)$. Donc

$$\frac{f(x)}{x} - \ell = \frac{f(A) + f'(c)(x - A) - \ell x}{x} = \frac{f(A) - \ell A}{x} + \big(f'(c) - \ell\big)\, \frac{x - A}{x}.$$

Comme $c \geq A$ et $0 \leq \dfrac{x - A}{x} \leq 1$, le second terme est majoré par $\dfrac{\varepsilon}{2}$ en valeur absolue :

$$\left| \frac{f(x)}{x} - \ell \right| \leq \frac{|f(A) - \ell A|}{x} + \frac{\varepsilon}{2}.$$

Le nombre $A$ est fixé, donc le premier terme tend vers $0$ quand $x \to +\infty$. Pour $x$ assez grand, il est inférieur à $\dfrac{\varepsilon}{2}$, et la différence est majorée par $\varepsilon$. Ainsi $\dfrac{f(x)}{x} \to \ell$.
""",
    r"Équation $\arctan x + \arctan 2x = \pi/4$": r"""
**1.** La fonction $g : x \mapsto \arctan x + \arctan(2x)$ est continue et strictement croissante sur $\R$, comme somme de deux fonctions qui le sont. Elle tend vers $-\pi$ en $-\infty$ et vers $\pi$ en $+\infty$. Elle est donc bijective de $\R$ sur $]{-\pi}, \pi[$, et prend une fois et une seule la valeur $\dfrac{\pi}{4}$.

De plus, $g(0) = 0 < \dfrac{\pi}{4}$ : la solution est strictement positive.

**2.** Soit $x > 0$ la solution. On pose $\alpha = \arctan x$ et $\beta = \arctan(2x)$. Comme $\alpha + \beta = \dfrac{\pi}{4}$, la formule d'addition de la tangente donne

$$1 = \tan(\alpha + \beta) = \frac{x + 2x}{1 - 2x^2}, \qquad \text{donc} \qquad 2x^2 + 3x - 1 = 0.$$

Les racines sont $\dfrac{-3 + \sqrt{17}}{4}$ et $\dfrac{-3 - \sqrt{17}}{4}$. Une seule est positive. Comme on sait que la solution existe, c'est elle :

$$x = \frac{\sqrt{17} - 3}{4}.$$
""",
    r"$\sqrt{2} + \sqrt{3}$ est irrationnel": r"""
**1.** On a $a^2 = 2 + 2\sqrt{6} + 3 = 5 + 2\sqrt{6}$. Donc $(a^2 - 5)^2 = 24$, soit $a^4 - 10a^2 + 1 = 0$. Le polynôme

$$P = X^4 - 10X^2 + 1$$

est unitaire, de degré $4$, à coefficients entiers, et $P(a) = 0$.

**2.** Soit $Q = X^n + c_{n-1} X^{n-1} + \dots + c_1 X + c_0$ à coefficients entiers, avec $n \geq 1$, et $r = \dfrac{u}{v}$ une racine rationnelle, avec $u \in \Z$, $v \geq 1$ et $u$ et $v$ premiers entre eux. On multiplie $Q(r) = 0$ par $v^n$ :

$$u^n = -v \left(c_{n-1} u^{n-1} + c_{n-2} u^{n-2} v + \dots + c_0 v^{n-1}\right).$$

Donc $v$ divise $u^n$. Comme $v$ est premier avec $u$, il l'est avec $u^n$, et $v = 1$ : $r = u$ est un entier.

On écrit alors $c_0 = -u\left(u^{n-1} + c_{n-1} u^{n-2} + \dots + c_1\right)$ : $u$ divise $c_0$.

**3.** Si $a$ était rationnel, ce serait d'après 2 un entier qui divise $1$, donc $1$ ou $-1$. Or $P(1) = P(-1) = -8 \neq 0$. Donc $a$ est irrationnel.
""",
    "Théorème de Cantor : pas de surjection de $E$ sur l'ensemble de ses parties": r"""
**1.** On suppose qu'il existe $a \in E$ tel que $f(a) = A$. On se demande si $a \in A$.

- Si $a \in A$, alors, par définition de $A$, $a \notin f(a) = A$. C'est contradictoire.
- Si $a \notin A$, alors $a \notin f(a)$, donc $a \in A$ par définition de $A$. C'est contradictoire aussi.

Donc $A$ n'a pas d'antécédent par $f$.

**2.** Soit $f : E \to \mathcal{P}(E)$ une application quelconque. La partie $A$ associée à $f$ n'est pas dans l'image de $f$ : $f$ n'est pas surjective.

**3.** Si $\mathcal{P}(\N)$ était dénombrable, il existerait une bijection de $\N$ sur $\mathcal{P}(\N)$, donc une surjection. C'est impossible d'après la question 2, avec $E = \N$.
""",
    "Parties sans deux entiers consécutifs": r"""
**1.** On énumère les parties qui conviennent.

- $n = 1$ : $\varnothing$, $\{1\}$. Donc $a_1 = 2$.
- $n = 2$ : $\varnothing$, $\{1\}$, $\{2\}$. Donc $a_2 = 3$.
- $n = 3$ : $\varnothing$, $\{1\}$, $\{2\}$, $\{3\}$, $\{1, 3\}$. Donc $a_3 = 5$.

**2.** On classe les parties de $\{1, \dots, n + 2\}$ qui conviennent selon qu'elles contiennent $n + 2$ ou non.

- Celles qui ne contiennent pas $n + 2$ sont les parties de $\{1, \dots, n + 1\}$ qui conviennent : il y en a $a_{n+1}$.
- Celles qui contiennent $n + 2$ ne contiennent pas $n + 1$. Elles s'écrivent $B \cup \{n + 2\}$, où $B$ est une partie de $\{1, \dots, n\}$ qui convient, et toute telle partie $B$ donne une solution : il y en a $a_n$.

Donc $a_{n+2} = a_{n+1} + a_n$.

**3.** On calcule de proche en proche, à partir de $a_1 = 2$ et $a_2 = 3$ :

$$2, \ 3, \ 5, \ 8, \ 13, \ 21, \ 34, \ 55, \ 89, \ 144.$$

Donc $a_{10} = 144$.
""",
    "Dérangements : permutations sans point fixe": r"""
**1.** Les permutations qui ont au moins un point fixe forment la réunion des $A_i$. Pour $i_1 < \dots < i_k$, une permutation de $A_{i_1} \cap \dots \cap A_{i_k}$ fixe ces $k$ éléments et permute librement les $n - k$ autres : cette intersection a $(n - k)!$ éléments. Il y a $\dbinom{n}{k}$ choix des indices. La formule du crible donne

$$\operatorname{card}\left( \bigcup_{i=1}^{n} A_i \right) = \sum_{k=1}^{n} (-1)^{k+1} \binom{n}{k} (n - k)! = \sum_{k=1}^{n} (-1)^{k+1} \frac{n!}{k!}.$$

On passe au complémentaire dans l'ensemble des $n!$ permutations :

$$d_n = n! - \sum_{k=1}^{n} (-1)^{k+1} \frac{n!}{k!} = n! \sum_{k=0}^{n} \frac{(-1)^k}{k!}.$$

**2.** On remplace $n$ par $5$ :

$$d_5 = 120 \left( 1 - 1 + \frac{1}{2} - \frac{1}{6} + \frac{1}{24} - \frac{1}{120} \right) = 60 - 20 + 5 - 1 = 44.$$

**3.** On reconnaît les sommes partielles de la série exponentielle en $-1$ :

$$\frac{d_n}{n!} = \sum_{k=0}^{n} \frac{(-1)^k}{k!} \xrightarrow[n \to +\infty]{} e^{-1} \approx 0{,}37.$$
""",
    "Formule de Vandermonde et somme des carrés des coefficients binomiaux": r"""
**1.** L'ensemble des boules a $a + b$ éléments : il a $\dbinom{a + b}{n}$ parties à $n$ éléments.

On compte autrement, selon le nombre $k$ de boules rouges de la partie, avec $0 \leq k \leq n$. On choisit $k$ boules rouges parmi $a$, puis $n - k$ boules bleues parmi $b$ : cela fait $\dbinom{a}{k} \dbinom{b}{n - k}$ parties. Ce produit est nul quand le choix est impossible. En sommant sur $k$, on obtient la formule.

**2.** On prend $a = b = n$. Comme $\dbinom{n}{n - k} = \dbinom{n}{k}$,

$$\sum_{k=0}^{n} \binom{n}{k}^2 = \sum_{k=0}^{n} \binom{n}{k} \binom{n}{n - k} = \binom{2n}{n}.$$

**3.** Pour $n = 8$, la somme vaut $\dbinom{16}{8} = 12\,870$.
""",
    "Reste de la division euclidienne de $X^{100}$ par $X^2 - 3X + 2$": r"""
On écrit la division euclidienne : il existe $Q \in \R[X]$ tel que

$$X^{100} = (X^2 - 3X + 2)\, Q + aX + b.$$

Le diviseur se factorise : $X^2 - 3X + 2 = (X - 1)(X - 2)$. On évalue en ses deux racines, où le premier terme s'annule :

$$\begin{cases} a + b = 1 & (X = 1) \\ 2a + b = 2^{100} & (X = 2). \end{cases}$$

Par différence, $a = 2^{100} - 1$, puis $b = 1 - a = 2 - 2^{100}$.
""",
    "Polynômes de Tchebychev": r"""
**1. Existence.** On pose $T_0 = 1$, $T_1 = X$ et $T_{n+2} = 2X T_{n+1} - T_n$. On montre par récurrence double que $T_n(\cos \theta) = \cos(n\theta)$. C'est vrai pour $n = 0$ et $n = 1$. Si c'est vrai aux rangs $n$ et $n + 1$, alors

$$T_{n+2}(\cos \theta) = 2 \cos \theta \cos((n + 1)\theta) - \cos(n\theta) = \cos((n + 2)\theta),$$

car $\cos((n + 2)\theta) + \cos(n\theta) = 2 \cos((n + 1)\theta) \cos \theta$.

**Unicité.** Si $P$ et $Q$ conviennent, ils prennent la même valeur en tout $\cos \theta$, donc sur $[-1, 1]$. Le polynôme $P - Q$ a une infinité de racines : il est nul.

**2.** On montre par récurrence double que, pour $n \geq 1$, $T_n$ est de degré $n$ et de coefficient dominant $2^{n-1}$. C'est vrai pour $T_1 = X$ et $T_2 = 2X^2 - 1$. Si c'est vrai aux rangs $n$ et $n + 1$, le terme dominant de $T_{n+2}$ est celui de $2X T_{n+1}$, soit $2 \cdot 2^n X^{n+2} = 2^{n+1} X^{n+2}$.

**3.** Pour $k \in \{0, \dots, n - 1\}$, on pose $\theta_k = \dfrac{(2k + 1)\pi}{2n} \in \, ]0, \pi[$. Alors $T_n(\cos \theta_k) = \cos\left( k\pi + \dfrac{\pi}{2} \right) = 0$.

La fonction $\cos$ est strictement décroissante sur $[0, \pi]$ : les $n$ réels $\cos \theta_k$ sont deux à deux distincts et dans $]{-1}, 1[$. Comme $T_n$ est de degré $n$, ce sont toutes ses racines, et elles sont simples.

**4.** Le coefficient dominant de $T_{10}$ est $2^9 = 512$.
""",
    r"Le polynôme dérivé d'un polynôme scindé sur $\R$ est scindé": r"""
On note $\alpha_1 < \dots < \alpha_r$ les racines réelles distinctes de $P$, et $m_1, \dots, m_r \geq 1$ leurs multiplicités. Comme $P$ est scindé sur $\R$,

$$m_1 + \dots + m_r = n.$$

On compte les racines réelles de $P'$, avec multiplicité.

**Les racines multiples de $P$.** Pour chaque $i$, $\alpha_i$ est racine de $P'$ de multiplicité $m_i - 1$ (ce n'est pas une racine si $m_i = 1$). Cela fait au total

$$\sum_{i=1}^{r} (m_i - 1) = n - r \text{ racines.}$$

**Les racines données par le théorème de Rolle.** Pour $1 \leq i \leq r - 1$, la fonction $P$ est dérivable sur $[\alpha_i, \alpha_{i+1}]$ et s'annule aux deux bornes. Il existe donc $\beta_i \in \, ]\alpha_i, \alpha_{i+1}[$ tel que $P'(\beta_i) = 0$. Ces $r - 1$ réels sont distincts entre eux, et distincts des $\alpha_i$.

**Conclusion.** On a trouvé au moins $(n - r) + (r - 1) = n - 1$ racines réelles de $P'$, comptées avec multiplicité. Or $P'$ est de degré $n - 1$ : il n'en a pas d'autre, et il est scindé sur $\R$.
""",
    "Endomorphisme nilpotent d'indice maximal": r"""
**1.** Soient $\lambda_0, \dots, \lambda_{n-1}$ des scalaires, non tous nuls, tels que $\displaystyle\sum_{k=0}^{n-1} \lambda_k u^k(x) = 0$. Soit $p$ le plus petit indice tel que $\lambda_p \neq 0$. On applique $u^{n-1-p}$ :

$$\lambda_p u^{n-1}(x) + \sum_{k=p+1}^{n-1} \lambda_k u^{n-1-p+k}(x) = 0.$$

Pour $k \geq p + 1$, l'exposant est au moins $n$, et $u^n = 0$ : la somme est nulle. Il reste $\lambda_p u^{n-1}(x) = 0$, donc $\lambda_p = 0$, ce qui est contradictoire.

La famille est libre. Elle a $n$ vecteurs dans un espace de dimension $n$ : c'est une base.

**2.** $u$ envoie chaque vecteur de la base sur le suivant, et le dernier sur $u^n(x) = 0$. La matrice est

$$\begin{pmatrix} 0 & & & \\ 1 & 0 & & \\ & \ddots & \ddots & \\ & & 1 & 0 \end{pmatrix}.$$

**3.** Les $n - 1$ premières colonnes forment une famille libre, et la dernière est nulle : $\operatorname{rg} u = n - 1$.
""",
    r"Noyau et image supplémentaires : $\operatorname{Ker} u = \operatorname{Ker} u^2$": r"""
On a toujours $\operatorname{Ker} u \subset \operatorname{Ker} u^2$ et $\operatorname{Im} u^2 \subset \operatorname{Im} u$. Chacune de ces inclusions est donc une égalité si et seulement si les dimensions sont égales.

**(i) $\iff$ (ii).** Le théorème du rang, appliqué à $u$ et à $u^2$, donne

$$\dim \operatorname{Ker} u + \operatorname{rg} u = \dim E = \dim \operatorname{Ker} u^2 + \operatorname{rg} u^2.$$

Donc $\dim \operatorname{Ker} u = \dim \operatorname{Ker} u^2$ si et seulement si $\operatorname{rg} u = \operatorname{rg} u^2$.

**(i) $\implies$ (iii).** Soit $y \in \operatorname{Ker} u \cap \operatorname{Im} u$. Il existe $x \in E$ tel que $y = u(x)$, et $u(y) = u^2(x) = 0$. Donc $x \in \operatorname{Ker} u^2 = \operatorname{Ker} u$, et $y = u(x) = 0$. L'intersection est réduite à $\{0\}$. D'après le théorème du rang, la somme des dimensions est $\dim E$ : ces espaces sont supplémentaires.

**(iii) $\implies$ (ii).** Soit $y \in \operatorname{Im} u$, avec $y = u(x)$. D'après (iii), $x = k + u(z)$, avec $k \in \operatorname{Ker} u$ et $z \in E$. Alors $y = u(k) + u^2(z) = u^2(z) \in \operatorname{Im} u^2$. Donc $\operatorname{Im} u \subset \operatorname{Im} u^2$, et l'autre inclusion est toujours vraie.
""",
    "Inégalité de Sylvester sur le rang d'une composée": r"""
**1.** Soit $w$ la restriction de $v$ à $\operatorname{Im} u$. Son image est $v(\operatorname{Im} u) = \operatorname{Im}(v \circ u)$. Son noyau est l'ensemble des $y \in \operatorname{Im} u$ tels que $v(y) = 0$, c'est-à-dire $\operatorname{Ker} v \cap \operatorname{Im} u$. Le théorème du rang donne

$$\operatorname{rg} u = \dim(\operatorname{Ker} v \cap \operatorname{Im} u) + \operatorname{rg}(v \circ u).$$

**2. Majoration.** D'après la question 1, $\operatorname{rg}(v \circ u) \leq \operatorname{rg} u$. De plus, $\operatorname{Im}(v \circ u) \subset \operatorname{Im} v$, donc $\operatorname{rg}(v \circ u) \leq \operatorname{rg} v$.

**Minoration.** $\operatorname{Ker} v \cap \operatorname{Im} u \subset \operatorname{Ker} v$, et le théorème du rang appliqué à $v$ donne $\dim \operatorname{Ker} v = \dim F - \operatorname{rg} v$. Donc

$$\operatorname{rg}(v \circ u) = \operatorname{rg} u - \dim(\operatorname{Ker} v \cap \operatorname{Im} u) \geq \operatorname{rg} u - (\dim F - \operatorname{rg} v) = \operatorname{rg} u + \operatorname{rg} v - \dim F.$$
""",
    "Déterminant de Vandermonde": r"""
**1.** On raisonne par récurrence sur $n \geq 2$. Pour $n = 2$, $V(x_1, x_2) = \begin{vmatrix} 1 & x_1 \\ 1 & x_2 \end{vmatrix} = x_2 - x_1$.

On suppose la formule vraie au rang $n - 1 \geq 2$. Si deux des $x_i$ sont égaux, la matrice a deux lignes égales, et les deux membres sont nuls. On suppose donc les $x_i$ deux à deux distincts, et on pose

$$P(X) = V(x_1, \dots, x_{n-1}, X).$$

En développant par rapport à la dernière ligne, on voit que $P$ est un polynôme de degré au plus $n - 1$, dont le coefficient de $X^{n-1}$ est $V(x_1, \dots, x_{n-1})$. De plus, $P(x_i) = 0$ pour $i \leq n - 1$, car la matrice a alors deux lignes égales. Le polynôme $P$ a donc $n - 1$ racines distinctes, et

$$P(X) = V(x_1, \dots, x_{n-1}) \prod_{i=1}^{n-1} (X - x_i).$$

On évalue en $x_n$ et on applique l'hypothèse de récurrence :

$$V(x_1, \dots, x_n) = \prod_{1 \leq i < j \leq n-1} (x_j - x_i) \cdot \prod_{i=1}^{n-1} (x_n - x_i) = \prod_{1 \leq i < j \leq n} (x_j - x_i).$$

**2.** La matrice est inversible si et seulement si ce produit est non nul, c'est-à-dire si et seulement si les $x_i$ sont deux à deux distincts.

**3.** $V(1, 2, 3, 4) = (2 - 1)(3 - 1)(4 - 1)(3 - 2)(4 - 2)(4 - 3) = 1 \cdot 2 \cdot 3 \cdot 1 \cdot 2 \cdot 1 = 12$.
""",
    "Déterminant tridiagonal : 2 sur la diagonale, −1 à côté": r"""
**1.** $D_1 = 2$ et $D_2 = \begin{vmatrix} 2 & -1 \\ -1 & 2 \end{vmatrix} = 3$.

**2.** On développe $D_{n+2}$ par rapport à sa première colonne, dont les seuls coefficients non nuls sont $2$ et $-1$ :

$$D_{n+2} = 2 D_{n+1} - (-1)\, \Delta,$$

où $\Delta$ est le déterminant obtenu en supprimant la deuxième ligne et la première colonne. La première ligne de $\Delta$ est $(-1, 0, \dots, 0)$. En développant par rapport à cette ligne, $\Delta = -D_n$. Donc $D_{n+2} = 2D_{n+1} - D_n$.

**3.** On en déduit $D_{n+2} - D_{n+1} = D_{n+1} - D_n$ : la suite $(D_n)$ est arithmétique, de raison $D_2 - D_1 = 1$. Donc $D_n = 2 + (n - 1) = n + 1$ pour tout $n \geq 1$, et $D_{20} = 21$.
""",
    "Les matrices qui commutent avec toutes les autres": r"""
Soit $A = (a_{ij})$ une matrice qui commute avec toutes les autres. On l'applique aux matrices élémentaires $E_{ij}$, dont le seul coefficient non nul est un $1$ en ligne $i$, colonne $j$, avec $i \neq j$.

- $A E_{ij}$ a pour colonne $j$ la colonne $i$ de $A$, et ses autres colonnes sont nulles.
- $E_{ij} A$ a pour ligne $i$ la ligne $j$ de $A$, et ses autres lignes sont nulles.

On compare les coefficients de ces deux matrices égales dans la colonne $j$. En ligne $k \neq i$, on obtient $a_{ki} = 0$. En ligne $i$, on obtient $a_{ii} = a_{jj}$.

Ceci est vrai pour tous $i \neq j$ : les coefficients hors de la diagonale sont nuls, et les coefficients diagonaux sont égaux. Donc $A = \lambda I_n$, avec $\lambda \in \K$.

Réciproquement, pour tout $\lambda \in \K$, $(\lambda I_n) M = \lambda M = M (\lambda I_n)$. Les matrices cherchées sont exactement les matrices $\lambda I_n$, avec $\lambda \in \K$, appelées matrices scalaires.
""",
    "Il n'existe pas de matrices $A$ et $B$ telles que $AB - BA = I_n$": r"""
**1.** On écrit les coefficients diagonaux des deux produits, puis on échange les sommes :

$$\operatorname{tr}(AB) = \sum_{i=1}^{n} \sum_{k=1}^{n} a_{ik} b_{ki} = \sum_{k=1}^{n} \sum_{i=1}^{n} b_{ki} a_{ik} = \operatorname{tr}(BA).$$

**2.** Si $AB - BA = I_n$, on prend la trace des deux membres. Par linéarité et d'après la question 1, le premier membre donne $\operatorname{tr}(AB) - \operatorname{tr}(BA) = 0$, et le second $\operatorname{tr}(I_n) = n$. On aurait $n = 0$, ce qui est impossible.

**3.** Pour tout $P \in \R[X]$,

$$(D \circ M - M \circ D)(P) = (XP)' - XP' = P + XP' - XP' = P.$$

Donc $D \circ M - M \circ D = \operatorname{Id}$. Il n'y a pas de contradiction : $\R[X]$ est de dimension infinie. La question 2 utilise la trace, qui n'est définie que pour les endomorphismes d'un espace de dimension finie.
""",
    r"Intégrale de $\ln(1 + \tan x)$ sur $[0, \pi/4]$": r"""
On pose $x = \dfrac{\pi}{4} - t$, donc $\mathrm{d}x = -\mathrm{d}t$. Les bornes $0$ et $\dfrac{\pi}{4}$ s'échangent :

$$I = \int_0^{\pi/4} \ln\left( 1 + \tan\left( \frac{\pi}{4} - t \right) \right) \mathrm{d}t.$$

La formule de soustraction de la tangente donne

$$1 + \tan\left( \frac{\pi}{4} - t \right) = 1 + \frac{1 - \tan t}{1 + \tan t} = \frac{2}{1 + \tan t}.$$

Donc

$$I = \int_0^{\pi/4} \big( \ln 2 - \ln(1 + \tan t) \big)\,\mathrm{d}t = \frac{\pi}{4} \ln 2 - I.$$

Ainsi $2I = \dfrac{\pi}{4} \ln 2$, et

$$I = \frac{\pi \ln 2}{8}.$$
""",
    r"Limite de $\frac{1}{n} \left( \frac{(2n)!}{n!} \right)^{1/n}$ par une somme de Riemann": r"""
**1.** $\dfrac{(2n)!}{n!} = (n + 1)(n + 2) \cdots (2n) = \displaystyle\prod_{k=1}^{n} (n + k)$. Donc

$$\ln u_n = \frac{1}{n} \sum_{k=1}^{n} \ln(n + k) - \ln n = \frac{1}{n} \sum_{k=1}^{n} \big( \ln(n + k) - \ln n \big) = \frac{1}{n} \sum_{k=1}^{n} \ln\left( 1 + \frac{k}{n} \right).$$

**2.** C'est une somme de Riemann de la fonction $x \mapsto \ln(1 + x)$, continue sur $[0, 1]$. Donc

$$\ln u_n \longrightarrow \int_0^1 \ln(1 + x)\,\mathrm{d}x = \Big[ (1 + x) \ln(1 + x) - x \Big]_0^1 = 2 \ln 2 - 1.$$

L'exponentielle est continue : $u_n \to e^{2 \ln 2 - 1} = \dfrac{4}{e}$.
""",
    "Équation différentielle $(1 + x^2) y' + xy = 1$": r"""
**1. Équation homogène.** $(1 + x^2) y' + xy = 0$ s'écrit $y' = -\dfrac{x}{1 + x^2}\, y$. Une primitive de $\dfrac{x}{1 + x^2}$ est $\dfrac{1}{2} \ln(1 + x^2)$. Les solutions sont donc $x \mapsto \dfrac{C}{\sqrt{1 + x^2}}$, avec $C \in \R$.

**Solution particulière.** On cherche $y(x) = \dfrac{C(x)}{\sqrt{1 + x^2}}$, avec $C$ dérivable. En reportant dans l'équation, il reste

$$(1 + x^2)\, \frac{C'(x)}{\sqrt{1 + x^2}} = 1, \qquad \text{soit} \qquad C'(x) = \frac{1}{\sqrt{1 + x^2}}.$$

On prend $C(x) = \ln\left( x + \sqrt{1 + x^2} \right)$. Les solutions sur $\R$ sont donc

$$y(x) = \frac{\ln\left( x + \sqrt{1 + x^2} \right) + C}{\sqrt{1 + x^2}}, \qquad C \in \R.$$

**2.** $y(0) = C$, donc $C = 0$. Pour cette solution,

$$y(1) = \frac{\ln\left( 1 + \sqrt{2} \right)}{\sqrt{2}}.$$
""",
    r"Raccordement des solutions de $xy' - 2y = 0$ sur $\R$": r"""
**1.** Sur $]0, +\infty[$, l'équation équivaut à $y' = \dfrac{2}{x} y$. Une primitive de $x \mapsto \dfrac{2}{x}$ est $x \mapsto 2 \ln x$, et $e^{2 \ln x} = x^2$. Les solutions sont les fonctions $x \mapsto A x^2$, avec $A \in \R$.

Sur $]-\infty, 0[$, on fait de même avec $x \mapsto 2 \ln |x|$ : les solutions sont les fonctions $x \mapsto B x^2$, avec $B \in \R$.

**2.** *Analyse.* Soit $y$ une solution sur $\R$. D'après la question 1, il existe $A$ et $B$ tels que $y(x) = A x^2$ pour $x > 0$ et $y(x) = B x^2$ pour $x < 0$. L'équation prise en $x = 0$ donne $-2y(0) = 0$, soit $y(0) = 0$.

*Synthèse.* Soient $A, B \in \R$ et

$$y(x) = \begin{cases} A x^2 & \text{si } x \geq 0, \\ B x^2 & \text{si } x < 0. \end{cases}$$

Cette fonction est dérivable sur $\R^*$. En $0$, le taux d'accroissement $\dfrac{y(x) - y(0)}{x}$ vaut $Ax$ ou $Bx$ : il tend vers $0$, donc $y$ est dérivable en $0$ et $y'(0) = 0$. Elle vérifie l'équation pour $x \neq 0$ d'après la question 1, et en $0$ car $0 \cdot y'(0) - 2y(0) = 0$.

Les solutions sur $\R$ sont donc exactement ces fonctions, pour tous les couples $(A, B)$.

**3.** L'application qui envoie $(A, B)$ sur la solution correspondante est linéaire et bijective de $\R^2$ sur l'espace des solutions. Cet espace est donc de dimension $2$.

**Remarque.** Pour une équation $y' = a(x) y$ avec $a$ continue sur un intervalle, on trouverait la dimension $1$. Ici, le coefficient $x$ devant $y'$ s'annule en $0$, et les deux morceaux se choisissent librement.
""",
    "Urne de Pólya : la couleur de la deuxième boule": r"""
On note $R_1$ et $R_2$ les évènements « la première boule est rouge » et « la deuxième boule est rouge ».

**1.** $P(R_1) = \dfrac{3}{8}$. Après un premier tirage rouge, l'urne contient $4$ rouges sur $9$ boules. Après un premier tirage bleu, elle en contient $3$ sur $9$. D'après la formule des probabilités totales,

$$P(R_2) = \frac{3}{8} \cdot \frac{4}{9} + \frac{5}{8} \cdot \frac{3}{9} = \frac{12 + 15}{72} = \frac{3}{8}.$$

La deuxième boule a la même probabilité d'être rouge que la première.

**2.** D'après la formule de Bayes,

$$P(R_1 \mid R_2) = \frac{P(R_1)\, P(R_2 \mid R_1)}{P(R_2)} = \frac{\frac{3}{8} \cdot \frac{4}{9}}{\frac{3}{8}} = \frac{4}{9}.$$
""",
    "Nombre de points fixes d'une permutation aléatoire": r"""
**1.** Pour $i \in \{1, \dots, n\}$, on note $X_i$ la variable égale à $1$ si $\sigma(i) = i$, et à $0$ sinon. Alors $X = X_1 + \dots + X_n$.

Il y a $(n - 1)!$ permutations qui fixent $i$, donc $P(X_i = 1) = \dfrac{(n - 1)!}{n!} = \dfrac{1}{n}$. Par linéarité,

$$E(X) = \sum_{i=1}^{n} \frac{1}{n} = 1.$$

**2.** On calcule $E(X^2)$. Pour $i \neq j$, $X_i X_j$ vaut $1$ si $\sigma$ fixe $i$ et $j$, donc $E(X_i X_j) = \dfrac{(n - 2)!}{n!} = \dfrac{1}{n(n - 1)}$. De plus, $X_i^2 = X_i$. Ainsi

$$E(X^2) = \sum_{i=1}^{n} E(X_i) + \sum_{i \neq j} E(X_i X_j) = 1 + n(n - 1) \cdot \frac{1}{n(n - 1)} = 2,$$

et $V(X) = E(X^2) - E(X)^2 = 2 - 1 = 1$. Ni l'espérance ni la variance ne dépendent de $n$.
""",
}
