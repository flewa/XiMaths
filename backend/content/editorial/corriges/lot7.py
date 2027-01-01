CORRIGES = {
    r"Constante d'Euler : convergence de $H_n - \ln n$": r"""
**1.** On développe en puissances de $\dfrac{1}{n}$ :

$$u_{n+1} - u_n = \frac{1}{n + 1} - \ln\left( 1 + \frac{1}{n} \right) = \left( \frac{1}{n} - \frac{1}{n^2} \right) - \left( \frac{1}{n} - \frac{1}{2n^2} \right) + o\left( \frac{1}{n^2} \right) \sim -\frac{1}{2n^2}.$$

**2.** La série de terme général $\dfrac{1}{n^2}$ converge et est à termes positifs. Par comparaison, la série de terme général $u_{n+1} - u_n$ converge absolument. Elle est télescopique : sa somme partielle est $u_{n} - u_1$. Donc $(u_n)$ converge.

**3.** Pour $n \geq 1$,

$$\sum_{k=n+1}^{2n} \frac{1}{k} = H_{2n} - H_n = \ln(2n) + u_{2n} - \ln n - u_n = \ln 2 + (u_{2n} - u_n).$$

Comme $u_{2n}$ et $u_n$ tendent tous deux vers $\gamma$, la limite est $\ln 2$.
""",
    r"Nature de la série de terme général $\sin\left(\pi\sqrt{n^2 + 1}\right)$": r"""
On fait apparaître la partie entière $n$ de $\sqrt{n^2 + 1}$. Avec la quantité conjuguée,

$$\sqrt{n^2 + 1} = n + \alpha_n, \qquad \alpha_n = \frac{1}{\sqrt{n^2 + 1} + n}.$$

Donc $u_n = \sin(n\pi + \pi \alpha_n) = (-1)^n \sin(\pi \alpha_n)$.

**Convergence.** La suite $(\alpha_n)$ est décroissante et tend vers $0$. Pour $n \geq 1$, $0 < \pi \alpha_n \leq \dfrac{\pi}{\sqrt{2} + 1} < \dfrac{\pi}{2}$. Le sinus est croissant sur $\left[ 0, \dfrac{\pi}{2} \right]$ : la suite $(\sin(\pi \alpha_n))_{n \geq 1}$ est positive, décroissante et de limite nulle. D'après le théorème des séries alternées, $\sum u_n$ converge.

**Convergence absolue.** $\alpha_n \sim \dfrac{1}{2n}$, donc $|u_n| = \sin(\pi \alpha_n) \sim \dfrac{\pi}{2n}$, terme général d'une série divergente. La série ne converge pas absolument.
""",
    r"Série entière $\sum \binom{2n}{n} x^n$ : rayon et somme": r"""
**1.** On pose $a_n = \dbinom{2n}{n}$. Alors

$$\frac{a_{n+1}}{a_n} = \frac{(2n + 2)(2n + 1)}{(n + 1)^2} = \frac{2(2n + 1)}{n + 1} \longrightarrow 4.$$

Donc $R = \dfrac{1}{4}$.

**2.** Pour $|u| < 1$, $(1 + u)^{-1/2} = \displaystyle\sum_{n=0}^{+\infty} \frac{\left( -\frac{1}{2} \right) \left( -\frac{3}{2} \right) \cdots \left( -\frac{2n - 1}{2} \right)}{n!} u^n$. On prend $u = -4x$, avec $|x| < \dfrac{1}{4}$. Le coefficient de $x^n$ est

$$\frac{(-1)^n\, 1 \cdot 3 \cdots (2n - 1)}{2^n\, n!}\, (-4)^n = \frac{2^n\, 1 \cdot 3 \cdots (2n - 1)}{n!}.$$

Or $1 \cdot 3 \cdots (2n - 1) = \dfrac{(2n)!}{2 \cdot 4 \cdots (2n)} = \dfrac{(2n)!}{2^n\, n!}$. Le coefficient est donc $\dfrac{(2n)!}{(n!)^2} = \dbinom{2n}{n}$, ce qui prouve la formule.

**3.** $\dfrac{1}{8} < \dfrac{1}{4}$, donc $\displaystyle\sum_{n=0}^{+\infty} \binom{2n}{n} \frac{1}{8^n} = \frac{1}{\sqrt{1 - \frac{1}{2}}} = \sqrt{2}$.
""",
    r"Somme de la série entière $\sum x^{3n}/(3n)!$ par les racines cubiques de l'unité": r"""
**1.** Pour $x \in \R$, les termes $\dfrac{|x|^{3n}}{(3n)!}$ sont des termes de la série exponentielle $\displaystyle\sum \frac{|x|^k}{k!}$, qui converge. Donc la série converge absolument.

**2.** Si $3$ divise $k$, $j^k = 1$ et la somme vaut $3$. Sinon, $j^k \neq 1$, et la somme géométrique vaut $\dfrac{1 - j^{3k}}{1 - j^k} = 0$, car $j^3 = 1$.

**3.** On additionne trois séries exponentielles, absolument convergentes :

$$e^x + e^{jx} + e^{j^2 x} = \sum_{k=0}^{+\infty} \frac{1 + j^k + j^{2k}}{k!}\, x^k = \sum_{n=0}^{+\infty} \frac{3}{(3n)!}\, x^{3n} = 3 S(x).$$

De plus, $j = -\dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$ et $j^2 = \overline{j}$. Donc $e^{jx}$ et $e^{j^2 x}$ sont conjugués, et

$$e^{jx} + e^{j^2 x} = 2 \operatorname{Re}\left( e^{jx} \right) = 2 e^{-x/2} \cos \frac{\sqrt{3}\, x}{2}.$$

On obtient $S(x) = \dfrac{1}{3} \left( e^x + 2 e^{-x/2} \cos \dfrac{\sqrt{3}\, x}{2} \right)$.
""",
    "Solution développable en série entière de $4xy'' + 2y' - y = 0$": r"""
**1.** On suppose que $y(x) = \displaystyle\sum_{n=0}^{+\infty} a_n x^n$ est solution sur un intervalle $]-R, R[$, avec $R > 0$. On dérive terme à terme :

$$4x y''(x) = \sum_{n=0}^{+\infty} 4(n + 1) n\, a_{n+1} x^n, \qquad 2y'(x) = \sum_{n=0}^{+\infty} 2(n + 1) a_{n+1} x^n.$$

L'équation donne, par unicité du développement, $\big( 4n(n + 1) + 2(n + 1) \big) a_{n+1} = a_n$, soit

$$(2n + 2)(2n + 1)\, a_{n+1} = a_n.$$

Comme $a_0 = y(0) = 1$, on obtient par récurrence $a_n = \dfrac{1}{(2n)!}$.

**2.** $\dfrac{a_{n+1}}{a_n} \to 0$ : le rayon de convergence est $+\infty$. Les calculs précédents se remontent, donc la somme est bien solution sur $\R$. Pour $x \geq 0$,

$$y(x) = \sum_{n=0}^{+\infty} \frac{(\sqrt{x})^{2n}}{(2n)!} = \operatorname{ch}(\sqrt{x}).$$

**3.** $y(1) = \operatorname{ch} 1 = \dfrac{e + e^{-1}}{2}$.
""",
    r"Rayon de convergence de $\sum \frac{n!}{n^n} x^n$": r"""
**1.** On pose $a_n = \dfrac{n!}{n^n}$. Alors

$$\frac{a_{n+1}}{a_n} = \frac{(n + 1)!}{(n + 1)^{n+1}} \cdot \frac{n^n}{n!} = \left( \frac{n}{n + 1} \right)^n = \left( 1 + \frac{1}{n} \right)^{-n} \longrightarrow \frac{1}{e}.$$

Donc $R = e$.

**2.** Pour $x = e$, le terme général est $\dfrac{n!\, e^n}{n^n}$. La formule de Stirling donne

$$\frac{n!\, e^n}{n^n} \sim \sqrt{2\pi n} \longrightarrow +\infty.$$

Le terme général ne tend pas vers $0$ : la série diverge grossièrement.
""",
    r"Intégrale de Frullani : $\int_0^{+\infty} \frac{e^{-x} - e^{-2x}}{x} \, dx$": r"""
**1.** La fonction est continue et positive sur $]0, +\infty[$. En $0$, $e^{-x} - e^{-2x} = x + o(x)$, donc elle se prolonge par continuité par la valeur $1$. En $+\infty$, elle est majorée par $e^{-x}$ pour $x \geq 1$. L'intégrale converge.

**2.** Les deux intégrales $\displaystyle\int_\varepsilon^{+\infty} \frac{e^{-x}}{x}\,\mathrm{d}x$ et $\displaystyle\int_\varepsilon^{+\infty} \frac{e^{-2x}}{x}\,\mathrm{d}x$ convergent : on peut les séparer. Dans la seconde, on pose $u = 2x$ :

$$\int_\varepsilon^{+\infty} \frac{e^{-2x}}{x}\,\mathrm{d}x = \int_{2\varepsilon}^{+\infty} \frac{e^{-u}}{u}\,\mathrm{d}u.$$

Par différence, il reste $\displaystyle\int_\varepsilon^{2\varepsilon} \frac{e^{-x}}{x}\,\mathrm{d}x$.

**3.** Pour $x \in [\varepsilon, 2\varepsilon]$, $e^{-2\varepsilon} \leq e^{-x} \leq e^{-\varepsilon}$. Comme $\displaystyle\int_\varepsilon^{2\varepsilon} \frac{\mathrm{d}x}{x} = \ln 2$,

$$e^{-2\varepsilon} \ln 2 \leq \int_\varepsilon^{2\varepsilon} \frac{e^{-x}}{x}\,\mathrm{d}x \leq e^{-\varepsilon} \ln 2.$$

On fait tendre $\varepsilon$ vers $0$ : $I = \ln 2$.
""",
    r"Intégrale de $\frac{\ln x}{1 + x^2}$ sur $]0, +\infty[$": r"""
**Convergence.** La fonction est continue sur $]0, +\infty[$.

- En $0$, $\dfrac{\ln x}{1 + x^2} \sim \ln x$, qui est intégrable sur $]0, 1]$.
- En $+\infty$, $x^{3/2} \cdot \dfrac{\ln x}{1 + x^2} \to 0$, donc la fonction est négligeable devant $\dfrac{1}{x^{3/2}}$, intégrable sur $[1, +\infty[$.

L'intégrale converge.

**Calcul.** L'application $t \mapsto \dfrac{1}{t}$ est une bijection de classe $\mathcal{C}^1$, strictement décroissante, de $]0, +\infty[$ sur lui-même. Avec $x = \dfrac{1}{t}$ et $\mathrm{d}x = -\dfrac{\mathrm{d}t}{t^2}$, les bornes s'échangent, ce qui compense le signe :

$$I = \int_0^{+\infty} \frac{\ln(1/t)}{1 + \frac{1}{t^2}} \cdot \frac{\mathrm{d}t}{t^2} = -\int_0^{+\infty} \frac{\ln t}{1 + t^2}\,\mathrm{d}t = -I.$$

Donc $2I = 0$, et $I = 0$.
""",
    r"Intégrale de $\ln(\sin t)$ sur $]0, \pi/2]$": r"""
**1.** La fonction $t \mapsto \ln(\sin t)$ est continue sur $]0, \frac{\pi}{2}]$. Pour $t \to 0^+$, on écrit

$$\ln(\sin t) = \ln t + \ln\left(\frac{\sin t}{t}\right).$$

Le second terme tend vers $0$, et $\ln$ est intégrable sur $\left]0, \frac{\pi}{2}\right]$. L'intégrale $I$ converge donc.

Le changement de variable $u = \dfrac{\pi}{2} - t$, affine donc sans danger pour la convergence, donne

$$I = \int_0^{\pi/2} \ln\left(\sin\left(\frac{\pi}{2} - u\right)\right) \mathrm{d}u = \int_0^{\pi/2} \ln(\cos u)\, \mathrm{d}u = J.$$

**2.** Pour $t \in \left]0, \frac{\pi}{2}\right[$, $\ln(\sin t) + \ln(\cos t) = \ln\left(\dfrac{\sin 2t}{2}\right) = \ln(\sin 2t) - \ln 2$. Donc

$$I + J = \int_0^{\pi/2} \ln(\sin 2t)\, \mathrm{d}t - \frac{\pi}{2} \ln 2.$$

On pose $u = 2t$ :

$$\int_0^{\pi/2} \ln(\sin 2t)\, \mathrm{d}t = \frac{1}{2} \int_0^{\pi} \ln(\sin u)\, \mathrm{d}u.$$

Comme $\sin(\pi - u) = \sin u$, les intégrales sur $\left]0, \frac{\pi}{2}\right]$ et sur $\left[\frac{\pi}{2}, \pi\right[$ sont égales : cette dernière expression vaut $\dfrac{1}{2} \cdot 2I = I$.

Ainsi $I + J = I - \dfrac{\pi}{2} \ln 2$. Avec $I = J$, on obtient

$$I = -\frac{\pi \ln 2}{2}.$$
""",
    r"Intégrale $\int_0^1 \frac{t^x - 1}{\ln t} \, dt$ par dérivation sous l'intégrale": r"""
**1.** On pose $h(x, t) = \dfrac{t^x - 1}{\ln t}$ pour $t \in \, ]0, 1[$, fonction continue en $t$.

- En $1$ : $t^x - 1 = e^{x \ln t} - 1 \sim x \ln t$, donc $h(x, t) \to x$.
- En $0$ : pour $t \leq \dfrac{1}{e}$, $|\ln t| \geq 1$, donc $|h(x, t)| \leq t^x + 1$, qui est intégrable sur $\left]0, \dfrac{1}{e}\right]$ car $x > -1$.

Donc $F$ est définie sur $]-1, +\infty[$.

**2.** $\dfrac{\partial h}{\partial x}(x, t) = \dfrac{t^x \ln t}{\ln t} = t^x$, qui est continue en $x$. Soit $a > -1$. Pour tout $x \geq a$ et tout $t \in \, ]0, 1[$, $0 \leq t^x \leq t^a$, et $t \mapsto t^a$ est intégrable sur $]0, 1[$. D'après le théorème de dérivation sous l'intégrale, $F$ est de classe $\mathcal{C}^1$ sur $[a, +\infty[$, pour tout $a > -1$, donc sur $]-1, +\infty[$, et

$$F'(x) = \int_0^1 t^x\,\mathrm{d}t = \frac{1}{x + 1}.$$

**3.** $F(0) = 0$, donc $F(x) = \ln(1 + x)$ pour tout $x > -1$. En particulier, $F(3) = \ln 4$.
""",
    r"Comportement en $+\infty$ de $\int_0^{+\infty} \frac{e^{-t}}{x + t} \, dt$": r"""
**1. Définie.** Pour $x > 0$, $0 \leq \dfrac{e^{-t}}{x + t} \leq \dfrac{e^{-t}}{x}$, qui est intégrable.

**Continue.** Soit $a > 0$. Pour $x \geq a$, $0 \leq \dfrac{e^{-t}}{x + t} \leq \dfrac{e^{-t}}{a}$, qui est intégrable et ne dépend pas de $x$. De plus, $x \mapsto \dfrac{e^{-t}}{x + t}$ est continue. D'après le théorème de continuité sous l'intégrale, $F$ est continue sur $[a, +\infty[$, pour tout $a > 0$.

**Décroissante.** Si $0 < x \leq y$, $\dfrac{e^{-t}}{y + t} \leq \dfrac{e^{-t}}{x + t}$ pour tout $t \geq 0$. On intègre : $F(y) \leq F(x)$.

**2.** Comme $\displaystyle\int_0^{+\infty} e^{-t}\,\mathrm{d}t = 1$,

$$0 \leq 1 - xF(x) = \int_0^{+\infty} e^{-t} \left( 1 - \frac{x}{x + t} \right) \mathrm{d}t = \int_0^{+\infty} \frac{t e^{-t}}{x + t}\,\mathrm{d}t \leq \frac{1}{x} \int_0^{+\infty} t e^{-t}\,\mathrm{d}t = \frac{1}{x}.$$

Donc $xF(x) \to 1$, et $F(x) \sim \dfrac{1}{x}$ en $+\infty$.
""",
    r"La fonction zêta de Riemann sur $]1, +\infty[$": r"""
**1.** Soit $a > 1$. Pour tout $s \geq a$, $0 \leq \dfrac{1}{n^s} \leq \dfrac{1}{n^a}$, terme général d'une série convergente qui ne dépend pas de $s$. La série converge normalement sur $[a, +\infty[$. Les fonctions $s \mapsto \dfrac{1}{n^s}$ sont continues, donc $\zeta$ est continue sur $[a, +\infty[$, pour tout $a > 1$, donc sur $]1, +\infty[$.

**3.** On traite cette question avant la 2. Soit $s > 1$. La fonction $t \mapsto t^{-s}$ est décroissante, donc, pour $n \geq 1$,

$$\frac{1}{(n + 1)^s} \leq \int_n^{n+1} \frac{\mathrm{d}t}{t^s} \leq \frac{1}{n^s}.$$

On somme sur $n \geq 1$, avec $\displaystyle\int_1^{+\infty} \frac{\mathrm{d}t}{t^s} = \frac{1}{s - 1}$ :

$$\zeta(s) - 1 \leq \frac{1}{s - 1} \leq \zeta(s).$$

C'est l'encadrement demandé. En multipliant par $s - 1 > 0$, $1 \leq (s - 1) \zeta(s) \leq s$. Donc $(s - 1) \zeta(s) \to 1$ quand $s \to 1^+$, et $\zeta(s) \sim \dfrac{1}{s - 1}$.

**2.** Le premier terme de la série vaut $1$, donc $1 \leq \zeta(s) \leq 1 + \dfrac{1}{s - 1}$. Donc $\zeta(s) \to 1$ quand $s \to +\infty$.
""",
    r"Série $\sum \frac{(-1)^n}{n + x}$ : convergence uniforme mais pas normale": r"""
**1.** Soit $x \geq 0$. La suite $\left( \dfrac{1}{n + x} \right)_{n \geq 1}$ est décroissante et tend vers $0$. D'après le théorème des séries alternées, $\sum f_n(x)$ converge.

**2.** Le même théorème majore le reste par le premier terme négligé. Pour tout $x \geq 0$ et tout $n \geq 1$,

$$|R_n(x)| = \left| \sum_{k=n+1}^{+\infty} f_k(x) \right| \leq \frac{1}{n + 1 + x} \leq \frac{1}{n + 1}.$$

Ce majorant ne dépend pas de $x$ et tend vers $0$ : la convergence est uniforme sur $[0, +\infty[$.

**3.** Non. $\displaystyle\sup_{x \geq 0} |f_n(x)| = \frac{1}{n}$, atteint en $x = 0$, et la série harmonique diverge.

**4.** Les fonctions $f_n$ sont continues sur $[0, +\infty[$, et la série converge uniformément : sa somme est continue sur $[0, +\infty[$.
""",
    r"Constantes optimales entre les normes 1, 2 et infinie sur $\R^n$": r"""
**1.** Soit $x \in \R^n$.

- $\|x\|_\infty^2 = \displaystyle\max_i x_i^2 \leq \sum x_i^2 = \|x\|_2^2$.
- $\|x\|_1^2 = \displaystyle\sum_i x_i^2 + \sum_{i \neq j} |x_i| |x_j| \geq \|x\|_2^2$.
- D'après l'inégalité de Cauchy-Schwarz, $\|x\|_1 = \displaystyle\sum 1 \cdot |x_i| \leq \sqrt{n}\, \|x\|_2$.
- $\|x\|_2^2 \leq n \|x\|_\infty^2$, donc $\sqrt{n}\, \|x\|_2 \leq n \|x\|_\infty$.

**2.** Il suffit de trouver, pour chaque inégalité, un vecteur non nul qui donne l'égalité.

- Pour $e_1 = (1, 0, \dots, 0)$, $\|e_1\|_\infty = \|e_1\|_2 = \|e_1\|_1 = 1$ : les deux premières inégalités sont des égalités.
- Pour $u = (1, 1, \dots, 1)$, $\|u\|_1 = n$, $\|u\|_2 = \sqrt{n}$ et $\|u\|_\infty = 1$ : les deux dernières sont des égalités.

**3.** D'après les questions 1 et 2, la plus petite constante est $\sqrt{n} = \sqrt{9} = 3$.
""",
    "Norme subordonnée à la norme infinie : la plus grande somme en ligne": r"""
On pose $M = \displaystyle\max_{1 \leq i \leq n} \sum_{j=1}^{n} |a_{ij}|$.

**1. Majoration.** Soit $x$ tel que $\|x\|_\infty \leq 1$. Pour tout $i$,

$$|(Ax)_i| = \left| \sum_{j=1}^{n} a_{ij} x_j \right| \leq \sum_{j=1}^{n} |a_{ij}|\, |x_j| \leq \sum_{j=1}^{n} |a_{ij}| \leq M.$$

Donc $\|Ax\|_\infty \leq M$, et $\|A\| \leq M$.

**La valeur est atteinte.** Soit $i_0$ une ligne pour laquelle la somme vaut $M$. On définit $x$ par $x_j = 1$ si $a_{i_0 j} \geq 0$, et $x_j = -1$ sinon. Alors $\|x\|_\infty = 1$, et $(Ax)_{i_0} = \displaystyle\sum_j |a_{i_0 j}| = M$. Donc $\|A\| \geq M$.

**2.** Les sommes en ligne sont $1 + 2 = 3$ et $3 + 4 = 7$ : $\|A\| = 7$.
""",
    "Polynôme caractéristique d'une matrice compagnon": r"""
**1.** On montre par récurrence sur $n \geq 2$ que

$$\Delta_n(a_0, \dots, a_{n-1}) = \det(X I_n - C) = \begin{vmatrix} X & & & a_0 \\ -1 & \ddots & & \vdots \\ & \ddots & X & a_{n-2} \\ & & -1 & X + a_{n-1} \end{vmatrix}$$

est égal à $X^n + a_{n-1} X^{n-1} + \dots + a_1 X + a_0$.

*Initialisation.* Pour $n = 2$, $X(X + a_1) + a_0 = X^2 + a_1 X + a_0$.

*Hérédité.* Soit $n \geq 3$. On développe selon la première ligne, dont les seuls coefficients non nuls sont $X$ (colonne $1$) et $a_0$ (colonne $n$).

- Le mineur associé à $X$ est $\Delta_{n-1}(a_1, \dots, a_{n-1})$.
- Le mineur associé à $a_0$ est un déterminant triangulaire supérieur d'ordre $n - 1$ dont la diagonale est formée de $-1$ : il vaut $(-1)^{n-1}$.

Donc

$$\Delta_n = X\, \Delta_{n-1}(a_1, \dots, a_{n-1}) + (-1)^{n+1} (-1)^{n-1} a_0 = X \left(X^{n-1} + a_{n-1} X^{n-2} + \dots + a_1\right) + a_0 = P.$$

**2.** Soit $\lambda$ une valeur propre de $C$. Dans $C - \lambda I_n$, on supprime la première ligne et la dernière colonne. Il reste une matrice triangulaire supérieure d'ordre $n - 1$, avec des $1$ sur la diagonale : elle est inversible. Donc

$$\operatorname{rg}(C - \lambda I_n) \geq n - 1,$$

et $\dim \ker(C - \lambda I_n) \leq 1$. Comme $\lambda$ est valeur propre, cette dimension vaut exactement $1$.

**3.** La matrice $C$ est diagonalisable si et seulement si son polynôme caractéristique est scindé sur $\K$ et si la dimension de chaque sous-espace propre est égale à la multiplicité de la valeur propre.

D'après 1, le polynôme caractéristique est $P$. D'après 2, toutes ces dimensions valent $1$. La condition s'écrit donc : $P$ est scindé, et toutes ses racines sont de multiplicité $1$.
""",
    "Transposition des matrices : valeurs propres, trace et déterminant": r"""
**1.** $(M^\top)^\top = M$, donc $T \circ T = \operatorname{Id}$. Le polynôme $X^2 - 1 = (X - 1)(X + 1)$ annule $T$. Il est scindé à racines simples : $T$ est diagonalisable, et ses valeurs propres sont parmi $1$ et $-1$.

**2.**

- $T(M) = M$ signifie que $M$ est symétrique : le sous-espace propre associé à $1$ est $\mathcal{S}_n(\R)$, de dimension $\dfrac{n(n + 1)}{2}$.
- $T(M) = -M$ signifie que $M$ est antisymétrique : le sous-espace propre associé à $-1$ est $\mathcal{A}_n(\R)$, de dimension $\dfrac{n(n - 1)}{2}$.

**3.** La trace est la somme des valeurs propres comptées avec leur multiplicité, et le déterminant est leur produit :

$$\operatorname{tr} T = \frac{n(n + 1)}{2} - \frac{n(n - 1)}{2} = n, \qquad \det T = (-1)^{n(n-1)/2}.$$

Pour $n = 3$, $\det T = (-1)^3 = -1$.
""",
    "Rayon spectral et convergence de $A^k$ vers 0": r"""
**Condition nécessaire.** On suppose $A^k \to 0$. Soit $\lambda$ une valeur propre de $A$ et $X \neq 0$ un vecteur propre associé. Alors $A^k X = \lambda^k X$, et $A^k X \to 0$. Donc $|\lambda|^k \|X\| \to 0$, c'est-à-dire $|\lambda| < 1$.

**Condition suffisante.** On suppose que toutes les valeurs propres de $A$ sont de module strictement inférieur à $1$. D'après la décomposition de Dunford, $A = D + N$, avec $D$ diagonalisable de mêmes valeurs propres que $A$, $N$ nilpotente et $DN = ND$. Comme $N^n = 0$, la formule du binôme donne, pour $k \geq n$,

$$A^k = \sum_{j=0}^{n-1} \binom{k}{j} D^{k-j} N^j.$$

La somme a $n$ termes, nombre qui ne dépend pas de $k$ : il suffit de montrer que chacun tend vers $0$. On écrit $D = P \operatorname{diag}(\lambda_1, \dots, \lambda_n) P^{-1}$. Alors

$$\binom{k}{j} D^{k-j} = P \operatorname{diag}\left( \binom{k}{j} \lambda_1^{k-j}, \dots, \binom{k}{j} \lambda_n^{k-j} \right) P^{-1}.$$

Or $\dbinom{k}{j} \leq k^j$ et $|\lambda_i| < 1$. Par croissances comparées, $\dbinom{k}{j} \lambda_i^{k-j} \to 0$ quand $k \to +\infty$. Donc $A^k \to 0$.
""",
    "Maximum de la forme quadratique $2xy + 2yz + 2zx$ sur la sphère unité": r"""
**1.** Les termes croisés se partagent en deux : $A = \begin{pmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{pmatrix}$.

**2.** $A + I_3$ est la matrice dont tous les coefficients valent $1$, de rang $1$. Donc $-1$ est valeur propre, et son sous-espace propre est le plan $x + y + z = 0$. De plus, $A(1, 1, 1)^\top = 2(1, 1, 1)^\top$ : $2$ est valeur propre, de sous-espace propre la droite dirigée par $(1, 1, 1)$. Une base orthonormée de vecteurs propres est

$$e_1 = \frac{1}{\sqrt{3}}(1, 1, 1), \qquad e_2 = \frac{1}{\sqrt{2}}(1, -1, 0), \qquad e_3 = \frac{1}{\sqrt{6}}(1, 1, -2).$$

**3.** Pour $X = x_1 e_1 + x_2 e_2 + x_3 e_3$ avec $x_1^2 + x_2^2 + x_3^2 = 1$,

$$q(X) = 2x_1^2 - x_2^2 - x_3^2 = 3x_1^2 - 1.$$

Comme $0 \leq x_1^2 \leq 1$, on a $-1 \leq q(X) \leq 2$.

- Le maximum est $2$, atteint pour $x_1 = \pm 1$, c'est-à-dire aux deux points $\pm \dfrac{1}{\sqrt{3}}(1, 1, 1)$.
- Le minimum est $-1$, atteint pour $x_1 = 0$, c'est-à-dire en tout point du cercle où le plan $x + y + z = 0$ coupe la sphère.
""",
    "Matrice de Gram et distance à un sous-espace": r"""
**1.** On note $G = G(x_1, \dots, x_p)$. Pour $T = (t_1, \dots, t_p) \in \R^p$,

$$T^\top G T = \sum_{i, j} t_i t_j \langle x_i, x_j \rangle = \left\| \sum_{i=1}^{p} t_i x_i \right\|^2 \geq 0.$$

$G$ est symétrique et positive : ses valeurs propres sont positives, et son déterminant, qui est leur produit, aussi.

**Cas d'égalité.** Si $\det G = 0$, il existe $T \neq 0$ tel que $GT = 0$. Alors $T^\top G T = 0$, donc $\displaystyle\sum t_i x_i = 0$ : la famille est liée. Réciproquement, si $\displaystyle\sum t_j x_j = 0$ avec $T \neq 0$, alors la $i$-ième coordonnée de $GT$ est $\left\langle x_i, \displaystyle\sum_j t_j x_j \right\rangle = 0$. Donc $GT = 0$ et $\det G = 0$.

**2.** On note $y = \displaystyle\sum_{j=1}^{p} \alpha_j x_j$ le projeté orthogonal de $x$ sur $F$, et $z = x - y$, orthogonal à $F$. Alors $d(x, F) = \|z\|$.

Dans $G(x_1, \dots, x_p, x)$, on retranche à la dernière colonne la combinaison des autres de coefficients $\alpha_j$, puis on fait de même avec les lignes. Le déterminant ne change pas. Par bilinéarité, cela revient à remplacer $x$ par $x - y = z$. Comme $\langle x_i, z \rangle = 0$ pour tout $i$,

$$\det G(x_1, \dots, x_p, x) = \det G(x_1, \dots, x_p, z) = \begin{vmatrix} G & 0 \\ 0 & \|z\|^2 \end{vmatrix} = \|z\|^2 \det G.$$

La famille est libre, donc $\det G \neq 0$ : on divise, et on obtient la formule.
""",
    "Inégalité de Hadamard sur le déterminant": r"""
**1.** Les colonnes $C_1, \dots, C_n$ forment une base de $\R^n$. Le procédé de Gram-Schmidt donne une base orthonormée $(e_1, \dots, e_n)$ telle que, pour tout $j$,

$$\operatorname{Vect}(e_1, \dots, e_j) = \operatorname{Vect}(C_1, \dots, C_j) \qquad \text{et} \qquad \langle e_j, C_j \rangle > 0.$$

On note $Q$ la matrice de colonnes $e_1, \dots, e_n$, qui est orthogonale, et $r_{ij} = \langle e_i, C_j \rangle$. Alors $C_j = \displaystyle\sum_{i=1}^{n} r_{ij} e_i$, c'est-à-dire $A = QR$. Comme $C_j \in \operatorname{Vect}(e_1, \dots, e_j)$, $r_{ij} = 0$ pour $i > j$ : $R$ est triangulaire supérieure, avec $r_{jj} > 0$.

**2.** Si $A$ n'est pas inversible, $\det A = 0$ et l'inégalité est vraie. Sinon, $|\det Q| = 1$, donc

$$|\det A| = \det R = \prod_{j=1}^{n} r_{jj} = \prod_{j=1}^{n} \langle e_j, C_j \rangle \leq \prod_{j=1}^{n} \|C_j\|,$$

d'après l'inégalité de Cauchy-Schwarz, car $\|e_j\| = 1$.

**3. Si $A$ est inversible**, tous les facteurs sont strictement positifs. Il y a égalité si et seulement si $\langle e_j, C_j \rangle = \|C_j\|$ pour tout $j$, c'est-à-dire si chaque $C_j$ est colinéaire à $e_j$. Cela équivaut à dire que les colonnes de $A$ sont deux à deux orthogonales.

**Si $A$ n'est pas inversible**, le membre de gauche est nul : il y a égalité si et seulement si l'une des colonnes est nulle.
""",
    r"La fonction $\frac{xy}{x^2 + y^2}$ : dérivées partielles en 0 mais pas de continuité": r"""
**1.** Pour $x \neq 0$, $\dfrac{f(x, 0) - f(0, 0)}{x} = 0$. Donc $\dfrac{\partial f}{\partial x}(0, 0) = 0$. Par symétrie, $\dfrac{\partial f}{\partial y}(0, 0) = 0$.

**2.** Pour $t \neq 0$, $f(t, t) = \dfrac{t^2}{2t^2} = \dfrac{1}{2}$. La limite est $\dfrac{1}{2}$, différente de $f(0, 0) = 0$. Donc $f$ n'est pas continue en $(0, 0)$.

Avoir des dérivées partielles en un point n'entraîne donc pas la continuité en ce point : ces dérivées ne renseignent que sur deux directions.

**3.** Sur $\R^2 \setminus \{(0, 0)\}$, qui est ouvert, $f$ est le quotient de deux fonctions polynomiales dont le dénominateur ne s'annule pas : elle est de classe $\mathcal{C}^1$. Aucun ouvert plus grand ne convient, puisque $f$ n'est pas continue en $(0, 0)$.
""",
    "Équation des ondes et changement de variables": r"""
**1.** L'application $(x, t) \mapsto (x + ct, x - ct)$ est une bijection linéaire de $\R^2$ sur $\R^2$, et $g$ est de classe $\mathcal{C}^2$. On dérive deux fois $f(x, t) = g(x + ct, x - ct)$. En notant toutes les dérivées de $g$ au point $(x + ct, x - ct)$ et avec le théorème de Schwarz,

$$\frac{\partial^2 f}{\partial x^2} = \frac{\partial^2 g}{\partial u^2} + 2 \frac{\partial^2 g}{\partial u\, \partial v} + \frac{\partial^2 g}{\partial v^2}, \qquad \frac{\partial^2 f}{\partial t^2} = c^2 \left( \frac{\partial^2 g}{\partial u^2} - 2 \frac{\partial^2 g}{\partial u\, \partial v} + \frac{\partial^2 g}{\partial v^2} \right).$$

Donc $\dfrac{\partial^2 f}{\partial t^2} - c^2 \dfrac{\partial^2 f}{\partial x^2} = -4c^2 \dfrac{\partial^2 g}{\partial u\, \partial v}$. Comme $c \neq 0$ et que $(u, v)$ décrit $\R^2$, $f$ est solution si et seulement si $\dfrac{\partial^2 g}{\partial u\, \partial v} = 0$ sur $\R^2$.

**2.** On suppose $\dfrac{\partial}{\partial u} \left( \dfrac{\partial g}{\partial v} \right) = 0$. Alors $\dfrac{\partial g}{\partial v}$ ne dépend que de $v$ : $\dfrac{\partial g}{\partial v}(u, v) = h(v)$, avec $h$ de classe $\mathcal{C}^1$. Soit $\psi$ une primitive de $h$, de classe $\mathcal{C}^2$. La fonction $(u, v) \mapsto g(u, v) - \psi(v)$ a une dérivée partielle nulle par rapport à $v$ : elle ne dépend que de $u$. On la note $\varphi(u)$, de classe $\mathcal{C}^2$ car $\varphi(u) = g(u, 0) - \psi(0)$. Ainsi $g(u, v) = \varphi(u) + \psi(v)$, et

$$f(x, t) = \varphi(x + ct) + \psi(x - ct).$$

Réciproquement, si $\varphi$ et $\psi$ sont de classe $\mathcal{C}^2$, la fonction $g(u, v) = \varphi(u) + \psi(v)$ vérifie $\dfrac{\partial^2 g}{\partial u\, \partial v} = 0$, donc $f$ est solution.
""",
    "Probabilité qu'une variable de Poisson soit paire": r"""
**1.** On somme sur les valeurs paires :

$$P(X \text{ est pair}) = \sum_{k=0}^{+\infty} e^{-\lambda} \frac{\lambda^{2k}}{(2k)!} = e^{-\lambda} \operatorname{ch} \lambda = \frac{1 + e^{-2\lambda}}{2}.$$

**2.** Pour $\lambda = 1$, on obtient $\dfrac{1 + e^{-2}}{2} \approx 0{,}57$. Cette probabilité est supérieure à $\dfrac{1}{2}$, et c'est vrai pour tout $\lambda > 0$, car $e^{-2\lambda} > 0$. Elle tend vers $\dfrac{1}{2}$ quand $\lambda \to +\infty$.
""",
    "Minimum de deux variables géométriques indépendantes": r"""
**1.** $P(X > n) = (1 - p)^n$ : les $n$ premières épreuves ont échoué. De même, $P(Y > n) = (1 - q)^n$. Le minimum est supérieur à $n$ si et seulement si $X$ et $Y$ le sont. Par indépendance,

$$P(Z > n) = P(X > n) P(Y > n) = \big( (1 - p)(1 - q) \big)^n.$$

**2.** On pose $s = (1 - p)(1 - q) \in \, ]0, 1[$. Pour $n \geq 1$,

$$P(Z = n) = P(Z > n - 1) - P(Z > n) = s^{n-1} - s^n = s^{n-1}(1 - s).$$

Donc $Z$ suit la loi géométrique de paramètre $1 - s = p + q - pq$.

**3.** Pour $p = q = \dfrac{1}{2}$, le paramètre est $1 - \dfrac{1}{4} = \dfrac{3}{4}$, et $E(Z) = \dfrac{4}{3}$.
""",
    "Amincissement d'une loi de Poisson": r"""
**Loi du couple $(S, N - S)$.** Soient $k, l \in \N$. L'évènement $(S = k, N - S = l)$ est $(N = k + l, S = k)$. Donc

$$P(S = k, N - S = l) = e^{-\lambda} \frac{\lambda^{k+l}}{(k + l)!} \cdot \binom{k + l}{k} p^k (1 - p)^l = \left( e^{-\lambda p} \frac{(\lambda p)^k}{k!} \right) \left( e^{-\lambda(1 - p)} \frac{(\lambda(1 - p))^l}{l!} \right),$$

car $e^{-\lambda} = e^{-\lambda p} e^{-\lambda(1 - p)}$.

**1.** On somme sur $l \in \N$. Le second facteur a pour somme $1$ : c'est une loi de Poisson. Il reste $P(S = k) = e^{-\lambda p} \dfrac{(\lambda p)^k}{k!}$. Donc $S$ suit la loi de Poisson de paramètre $\lambda p$.

**2.** De même, en sommant sur $k$, $N - S$ suit la loi de Poisson de paramètre $\lambda(1 - p)$. La formule du couple s'écrit alors $P(S = k, N - S = l) = P(S = k) P(N - S = l)$ pour tous $k, l$ : les variables sont indépendantes.

**3.** $S$ suit la loi de Poisson de paramètre $1$, donc $P(S = 0) = e^{-1} \approx 0{,}37$.
""",
    "Loi des événements rares : de la loi binomiale à la loi de Poisson": r"""
On fixe $k \in \N$. Pour $n \geq k$,

$$P(X_n = k) = \binom{n}{k} p_n^k (1 - p_n)^{n-k} = \frac{n(n - 1) \cdots (n - k + 1)}{n^k} \cdot \frac{(n p_n)^k}{k!} \cdot (1 - p_n)^{-k} \cdot (1 - p_n)^n.$$

On étudie chaque facteur quand $n \to +\infty$. On remarque que $p_n = \dfrac{n p_n}{n} \to 0$.

- $\dfrac{n(n - 1) \cdots (n - k + 1)}{n^k} \to 1$ : c'est un produit de $k$ facteurs qui tendent vers $1$.
- $(n p_n)^k \to \lambda^k$ et $(1 - p_n)^{-k} \to 1$.
- $(1 - p_n)^n = \exp\big( n \ln(1 - p_n) \big)$. Comme $p_n \to 0$, $n \ln(1 - p_n) \sim -n p_n \to -\lambda$, donc $(1 - p_n)^n \to e^{-\lambda}$.

Par produit, $P(X_n = k) \to e^{-\lambda} \dfrac{\lambda^k}{k!}$.
""",
    r"Développement asymptotique des solutions de $\tan x = x$": r"""
**1.** On pose $g(x) = \tan x - x$ sur $I_n = \left] n\pi - \dfrac{\pi}{2}, n\pi + \dfrac{\pi}{2} \right[$. Alors $g'(x) = \tan^2 x \geq 0$, et $g'$ ne s'annule qu'en $n\pi$ : $g$ est strictement croissante. Elle est continue et tend vers $-\infty$ et $+\infty$ aux bornes. Elle s'annule donc une fois et une seule, en $x_n$. De plus, $g(n\pi) = -n\pi < 0$, donc $x_n > n\pi$.

**2.** $x_n - n\pi \in \left] 0, \dfrac{\pi}{2} \right[$ et $\tan(x_n - n\pi) = \tan x_n = x_n$. Donc $x_n - n\pi = \arctan x_n$.

Comme $x_n > 0$, $\arctan x_n = \dfrac{\pi}{2} - \arctan \dfrac{1}{x_n}$. Or $x_n \sim n\pi$, car $n\pi < x_n < n\pi + \dfrac{\pi}{2}$. Donc $\arctan \dfrac{1}{x_n} \sim \dfrac{1}{x_n} \sim \dfrac{1}{n\pi}$, et

$$x_n = n\pi + \frac{\pi}{2} - \frac{1}{n\pi} + o\left( \frac{1}{n} \right).$$

**3.** On en déduit $n\left( x_n - n\pi - \dfrac{\pi}{2} \right) = -\dfrac{1}{\pi} + o(1)$ : la limite est $-\dfrac{1}{\pi}$.
""",
    r"Morphismes de groupes de $\Z/12\Z$ dans $\Z/18\Z$": r"""
**1.** Pour $k \in \Z$, $\overline{k} = k \cdot \overline{1}$, donc $f(\overline{k}) = k f(\overline{1}) = \overline{ka}$ : $f$ est déterminé par $\overline{a}$. De plus, $n \cdot \overline{1} = \overline{0}$ dans $\Z/n\Z$, donc $n f(\overline{1}) = \overline{na} = \overline{0}$ dans $\Z/m\Z$, c'est-à-dire $na \equiv 0 \ [m]$.

**2.** On suppose $na \equiv 0 \ [m]$ et on pose $f(\overline{k}) = \overline{ka}$. Il faut vérifier que cela ne dépend pas du représentant $k$. Si $k' = k + qn$, alors $k'a = ka + q\,na \equiv ka \ [m]$. L'application est donc bien définie, et $f(\overline{k} + \overline{l}) = \overline{(k + l)a} = f(\overline{k}) + f(\overline{l})$ : c'est un morphisme.

**3.** On compte les $\overline{a} \in \Z/18\Z$ tels que $18$ divise $12a$. Cela équivaut à : $3$ divise $2a$, donc $3$ divise $a$, d'après le lemme de Gauss. Ce sont $\overline{0}, \overline{3}, \overline{6}, \overline{9}, \overline{12}, \overline{15}$. Il y a $6$ morphismes.
""",
    r"Série de Fourier de $|\sin x|$ et somme des $1/(4n^2 - 1)^2$": r"""
**1.** $f$ est paire, donc $b_m = 0$. Pour $m \geq 0$, $a_m = \dfrac{2}{\pi} \displaystyle\int_0^\pi \sin x \cos(mx)\,\mathrm{d}x$. On utilise $2 \sin x \cos(mx) = \sin((m + 1)x) - \sin((m - 1)x)$.

- La valeur moyenne est $\dfrac{a_0}{2} = \dfrac{1}{\pi} \displaystyle\int_0^\pi \sin x\,\mathrm{d}x = \frac{2}{\pi}$.
- Si $m$ est impair, $m - 1$ et $m + 1$ sont pairs et les deux intégrales sont nulles : $a_m = 0$.
- Si $m = 2n$ avec $n \geq 1$,

$$a_{2n} = \frac{1}{\pi} \left( \frac{2}{2n + 1} - \frac{2}{2n - 1} \right) = -\frac{4}{\pi} \cdot \frac{1}{4n^2 - 1}.$$

$f$ est continue et de classe $\mathcal{C}^1$ par morceaux. D'après le théorème de Dirichlet, elle est égale à la somme de sa série de Fourier en tout point : c'est la formule demandée.

**2.** En $x = 0$, $0 = \dfrac{2}{\pi} - \dfrac{4}{\pi} \displaystyle\sum_{n=1}^{+\infty} \frac{1}{4n^2 - 1}$, donc $\displaystyle\sum_{n=1}^{+\infty} \frac{1}{4n^2 - 1} = \frac{1}{2}$.

**3.** L'égalité de Parseval s'écrit $\dfrac{1}{2\pi} \displaystyle\int_{-\pi}^{\pi} \sin^2 x\,\mathrm{d}x = \left( \frac{a_0}{2} \right)^2 + \frac{1}{2} \sum_{m \geq 1} a_m^2$, soit

$$\frac{1}{2} = \frac{4}{\pi^2} + \frac{8}{\pi^2} \sum_{n=1}^{+\infty} \frac{1}{(4n^2 - 1)^2}.$$

Donc $\displaystyle\sum_{n=1}^{+\infty} \frac{1}{(4n^2 - 1)^2} = \frac{\pi^2}{8} \left( \frac{1}{2} - \frac{4}{\pi^2} \right) = \frac{\pi^2 - 8}{16}$.
""",
    r"Série de Fourier de $x(\pi - x)$ et somme des $(-1)^k/(2k + 1)^3$": r"""
**1.** Sur $[0, \pi]$, $f$ est polynomiale. Par imparité, $f$ est continue sur $[-\pi, 0]$, et les deux expressions se raccordent en $0$, car $f(0) = 0$. En $\pi$, $f(\pi) = 0$ et $f(-\pi) = -f(\pi) = 0$ : le prolongement périodique est continu sur $\R$.

Comme $f$ est impaire, $b_n = \dfrac{2}{\pi} \displaystyle\int_0^\pi x(\pi - x) \sin(nx)\,\mathrm{d}x$. Deux intégrations par parties, où les termes de bord sont nuls, donnent

$$\int_0^\pi x(\pi - x) \sin(nx)\,\mathrm{d}x = \frac{1}{n} \int_0^\pi (\pi - 2x) \cos(nx)\,\mathrm{d}x = \frac{2}{n^2} \int_0^\pi \sin(nx)\,\mathrm{d}x = \frac{2(1 - (-1)^n)}{n^3}.$$

Donc $b_n = 0$ si $n$ est pair, et $b_n = \dfrac{8}{\pi n^3}$ si $n$ est impair.

**2.** $f$ est continue sur $\R$ et de classe $\mathcal{C}^1$ par morceaux. D'après le théorème de Dirichlet, sa série de Fourier converge vers $f$ en tout point : pour $x \in [0, \pi]$,

$$x(\pi - x) = \frac{8}{\pi} \sum_{k=0}^{+\infty} \frac{\sin((2k + 1)x)}{(2k + 1)^3}.$$

**3.** En $x = \dfrac{\pi}{2}$, $\sin\left( k\pi + \dfrac{\pi}{2} \right) = (-1)^k$, donc $\dfrac{\pi^2}{4} = \dfrac{8}{\pi} \displaystyle\sum_{k=0}^{+\infty} \frac{(-1)^k}{(2k + 1)^3}$. Ainsi

$$\sum_{k=0}^{+\infty} \frac{(-1)^k}{(2k + 1)^3} = \frac{\pi^3}{32}.$$
""",
    "Série de Fourier de l'exponentielle et somme des $1/(1 + n^2)$": r"""
**1.** Pour $n \in \Z$,

$$c_n = \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{(1 - in)x}\,\mathrm{d}x = \frac{1}{2\pi} \cdot \frac{e^{(1 - in)\pi} - e^{-(1 - in)\pi}}{1 - in}.$$

Comme $e^{\pm in\pi} = (-1)^n$,

$$c_n = \frac{(-1)^n \operatorname{sh} \pi}{\pi (1 - in)} = \frac{(-1)^n \operatorname{sh} \pi}{\pi} \cdot \frac{1 + in}{1 + n^2}.$$

**2.** $f$ est de classe $\mathcal{C}^1$ par morceaux. En $\pi$, elle a pour limites $e^\pi$ à gauche et $e^{-\pi}$ à droite. Le théorème de Dirichlet donne

$$\lim_{N \to +\infty} \sum_{n=-N}^{N} c_n e^{in\pi} = \frac{e^\pi + e^{-\pi}}{2} = \operatorname{ch} \pi.$$

Or $c_n e^{in\pi} = \dfrac{\operatorname{sh} \pi}{\pi} \cdot \dfrac{1 + in}{1 + n^2}$. Dans la somme de $-N$ à $N$, les termes en $\dfrac{in}{1 + n^2}$ se compensent deux à deux. Donc

$$\frac{\operatorname{sh} \pi}{\pi} \sum_{n \in \Z} \frac{1}{1 + n^2} = \operatorname{ch} \pi, \qquad \text{soit} \qquad \sum_{n \in \Z} \frac{1}{1 + n^2} = \frac{\pi \operatorname{ch} \pi}{\operatorname{sh} \pi}.$$

**3.** Le terme $n = 0$ vaut $1$, et les termes $n$ et $-n$ sont égaux :

$$\sum_{n=1}^{+\infty} \frac{1}{1 + n^2} = \frac{1}{2} \left( \frac{\pi \operatorname{ch} \pi}{\operatorname{sh} \pi} - 1 \right) \approx 1{,}08.$$
""",
}
