"""Corrigés de la banque de l'oral du CCINP, par numéro d'exercice (énoncés : ../ccinp.py).

Rédigés par XiMaths à partir des énoncés de la session 2027 : ce ne sont pas ceux que le concours
publie sur son site. Même licence que les énoncés, CC BY-NC-SA 3.0 FR.
"""

CORRIGES = {
    1: r"""
**1.** Non. Pour $n \in \N$, on pose $g_n : x \mapsto x^n$. Alors $\|g_n\|_\infty = 1$ et $\|g_n\|_1 = \dfrac{1}{n + 1}$. Le quotient $\dfrac{\|g_n\|_\infty}{\|g_n\|_1} = n + 1$ n'est pas majoré : les deux normes ne sont pas équivalentes.

**2.a.** $u$ est linéaire et, pour tout $f \in E$, $|u(f)| = |f(0)| \leqslant \|f\|_\infty$. Donc $u$ est continue.

**2.b.** $F = u^{-1}(\{0\})$ est l'image réciproque d'un fermé de $\R$ par une application continue : c'est un fermé de $E$ pour $\| \cdot \|_\infty$.

**3.a.** $f_n - c$ est nulle sur $\left[ \dfrac{1}{n}, 1 \right]$, donc

$$\|f_n - c\|_1 = \int_0^{1/n} (1 - nx)\,\mathrm{d}x = \left[ x - \frac{nx^2}{2} \right]_0^{1/n} = \frac{1}{2n}.$$

**3.b.** Pour tout $n \in \N^*$, $f_n$ est continue et $f_n(0) = 0$, donc $f_n \in F$. D'après la question précédente, $f_n \to c$ pour la norme $\| \cdot \|_1$. Donc $c \in \overline{F}$.

Or $c(0) = 1$, donc $c \notin F$. Ainsi $\overline{F} \neq F$ : $F$ n'est pas fermée pour $\| \cdot \|_1$.
""",
    2: r"""
**1.** On écrit $3x + 7 = 3(x + 1) + 4$. Donc $f(x) = \dfrac{3}{x + 1} + \dfrac{4}{(x + 1)^2}$.

**2.** Pour $|x| < 1$, $\dfrac{1}{1 + x} = \displaystyle\sum_{n=0}^{+\infty} (-1)^n x^n$. On dérive terme à terme sur l'intervalle ouvert de convergence, puis on change de signe :

$$\frac{1}{(1 + x)^2} = \sum_{n=1}^{+\infty} (-1)^{n+1} n x^{n-1} = \sum_{n=0}^{+\infty} (-1)^n (n + 1)x^n.$$

Donc $f$ est développable en série entière sur $]-1, 1[$, et

$$f(x) = \sum_{n=0}^{+\infty} (-1)^n(4n + 7)x^n.$$

**Domaine de validité.** Le rayon de convergence est $1$. Pour $x = \pm 1$, le terme général ne tend pas vers $0$, donc la série diverge. Ainsi $D = \,]-1, 1[$.

**3.a.** La fonction $g$ est de classe $\mathcal{C}^\infty$ sur $]-R, R[$, et on peut dériver terme à terme :

$$g^{(p)}(x) = \sum_{n=p}^{+\infty} n(n - 1) \cdots (n - p + 1)a_n x^{n-p}.$$

En $x = 0$, il ne reste que le terme $n = p$ : $g^{(p)}(0) = p!\,a_p$, donc $a_p = \dfrac{g^{(p)}(0)}{p!}$.

**3.b.** $f$ est de classe $\mathcal{C}^\infty$ au voisinage de $0$. La formule de Taylor-Young donne $f(x) = \displaystyle\sum_{p=0}^{3} \frac{f^{(p)}(0)}{p!}x^p + o(x^3)$. D'après 3.a, les coefficients sont ceux de la série entière :

$$f(x) = 7 - 11x + 15x^2 - 19x^3 + o(x^3).$$
""",
    3: r"""
**1.** Par récurrence immédiate sur $k$, $g^{(k)}(x) = 2^k e^{2x}$ pour $x \in \R$.

Pour $h$, on montre par récurrence que $h^{(k)}(x) = \dfrac{(-1)^k k!}{(1 + x)^{k+1}}$ pour $x \neq -1$. C'est vrai pour $k = 0$, et la dérivée de cette expression est $\dfrac{(-1)^k k! \times (-(k + 1))}{(1 + x)^{k+2}} = \dfrac{(-1)^{k+1}(k + 1)!}{(1 + x)^{k+2}}$.

**2.** $g$ et $h$ sont de classe $\mathcal{C}^\infty$ sur $\R \setminus \{-1\}$. D'après la formule de Leibniz,

$$f^{(n)}(x) = \sum_{k=0}^{n} \binom{n}{k} g^{(n-k)}(x)h^{(k)}(x) = n!\,e^{2x}\sum_{k=0}^{n} \frac{(-1)^k\,2^{n-k}}{(n - k)!\,(1 + x)^{k+1}}.$$

**3.** Soient $f$ et $g$ deux fonctions $n$ fois dérivables sur un intervalle $I$. On montre par récurrence sur $n$ que $fg$ est $n$ fois dérivable et que $(fg)^{(n)} = \displaystyle\sum_{k=0}^{n} \binom{n}{k}f^{(k)}g^{(n-k)}$.

**Initialisation.** C'est évident pour $n = 0$.

**Hérédité.** On suppose le résultat vrai au rang $n$, et $f$, $g$ dérivables $n + 1$ fois. La somme est alors dérivable, et

$$(fg)^{(n+1)} = \sum_{k=0}^{n} \binom{n}{k}\left( f^{(k+1)}g^{(n-k)} + f^{(k)}g^{(n+1-k)} \right).$$

On change d'indice dans la première partie :

$$(fg)^{(n+1)} = f^{(n+1)}g + \sum_{k=1}^{n} \left( \binom{n}{k - 1} + \binom{n}{k} \right)f^{(k)}g^{(n+1-k)} + fg^{(n+1)}.$$

On conclut avec la formule de Pascal, $\dbinom{n}{k - 1} + \dbinom{n}{k} = \dbinom{n + 1}{k}$.
""",
    4: r"""
**1.** Soit $f : [a, b] \to \R$, avec $a < b$. Si $f$ est continue sur $[a, b]$ et dérivable sur $]a, b[$, il existe $c \in \,]a, b[$ tel que $f(b) - f(a) = (b - a)f'(c)$.

**2.** On note $\ell$ la limite de $f'$ en $x_0$. Soit $h \neq 0$ tel que $x_0 + h \in [a, b]$. $f$ est continue sur le segment d'extrémités $x_0$ et $x_0 + h$, et dérivable à l'intérieur. Il existe donc $c_h$ strictement compris entre $x_0$ et $x_0 + h$ tel que

$$\frac{f(x_0 + h) - f(x_0)}{h} = f'(c_h).$$

Quand $h \to 0$, $c_h \to x_0$ par encadrement, avec $c_h \neq x_0$. Donc $f'(c_h) \to \ell$. Ainsi $f$ est dérivable en $x_0$ et $f'(x_0) = \ell$.

**3.** On considère $g(x) = x^2\sin\dfrac{1}{x}$ si $x \neq 0$, et $g(0) = 0$.

**$g$ est dérivable en $0$** : $\left| \dfrac{g(x) - g(0)}{x} \right| = \left| x\sin\dfrac{1}{x} \right| \leqslant |x| \to 0$, donc $g'(0) = 0$.

**$g'$ n'a pas de limite en $0$** : pour $x \neq 0$, $g'(x) = 2x\sin\dfrac{1}{x} - \cos\dfrac{1}{x}$. Le premier terme tend vers $0$. Si $g'$ avait une limite en $0$, $x \mapsto \cos\dfrac{1}{x}$ en aurait une aussi. Or, pour $x_n = \dfrac{1}{n\pi}$, qui tend vers $0$, $\cos\dfrac{1}{x_n} = (-1)^n$ n'a pas de limite.

L'implication est donc fausse.
""",
    5: r"""
**1.a.** Si $\alpha \leqslant 0$, $(\ln n)^{-\alpha} \geqslant 1$ pour $n \geqslant 3$, donc $u_n \geqslant \dfrac{1}{n}$. La série harmonique diverge, donc $\displaystyle\sum u_n$ diverge.

**1.b.** Si $\alpha > 0$, $f : x \mapsto \dfrac{1}{x(\ln x)^\alpha}$ est continue, positive et décroissante sur $[2, +\infty[$, comme inverse d'un produit de fonctions croissantes et strictement positives. Donc $\displaystyle\sum f(n)$ a la même nature que $\displaystyle\int_2^{+\infty} f$. Avec $t = \ln x$,

$$\int_2^X \frac{\mathrm{d}x}{x(\ln x)^\alpha} = \int_{\ln 2}^{\ln X} \frac{\mathrm{d}t}{t^\alpha}.$$

Cette intégrale a une limite finie quand $X \to +\infty$ si et seulement si $\alpha > 1$.

**Conclusion.** $\displaystyle\sum_{n \geqslant 2} \frac{1}{n(\ln n)^\alpha}$ converge si et seulement si $\alpha > 1$.

**2.** On cherche un équivalent du terme général $v_n$.

**Numérateur.** $\left( 1 + \dfrac{1}{n} \right)^n = \exp\left( n\ln\left( 1 + \dfrac{1}{n} \right) \right) = \exp\left( 1 - \dfrac{1}{2n} + o\left( \dfrac{1}{n} \right) \right) = e - \dfrac{e}{2n} + o\left( \dfrac{1}{n} \right)$. Donc $e - \left( 1 + \dfrac{1}{n} \right)^n \sim \dfrac{e}{2n}$. De plus, $e^{1/n} \to 1$.

**Dénominateur.** $\ln(n^2 + n) = 2\ln n + \ln\left( 1 + \dfrac{1}{n} \right) \sim 2\ln n$.

Ainsi $v_n \sim \dfrac{e}{8} \cdot \dfrac{1}{n(\ln n)^2}$, qui est positif. La série de Bertrand avec $\alpha = 2 > 1$ converge, donc $\displaystyle\sum v_n$ converge.
""",
    6: r"""
**1.** On choisit $q$ tel que $l < q < 1$, par exemple $q = \dfrac{1 + l}{2}$. Comme $\dfrac{u_{n+1}}{u_n} \to l < q$, il existe $N \in \N$ tel que

$$\forall n \geqslant N, \quad \frac{u_{n+1}}{u_n} \leqslant q.$$

Les $u_n$ sont strictement positifs, donc $u_{n+1} \leqslant qu_n$ pour $n \geqslant N$. Par récurrence, pour tout $n \geqslant N$,

$$0 < u_n \leqslant q^{n-N}u_N = \frac{u_N}{q^N}q^n.$$

La série géométrique $\displaystyle\sum q^n$ converge, car $0 < q < 1$. Par comparaison de séries à termes positifs, $\displaystyle\sum u_n$ converge.

**2.** On pose $u_n = \dfrac{n!}{n^n} > 0$. Alors

$$\frac{u_{n+1}}{u_n} = \frac{(n + 1)!}{(n + 1)^{n+1}} \cdot \frac{n^n}{n!} = \left( \frac{n}{n + 1} \right)^n = \exp\left( -n\ln\left( 1 + \frac{1}{n} \right) \right) \longrightarrow \frac{1}{e}.$$

Comme $\dfrac{1}{e} < 1$, la série $\displaystyle\sum \frac{n!}{n^n}$ converge.
""",
    7: r"""
**1.a.** Par définition, $\dfrac{u_n}{v_n} \to 1$. Il existe donc $N$ tel que, pour $n \geqslant N$, $v_n \neq 0$ et $\left| \dfrac{u_n}{v_n} - 1 \right| \leqslant \dfrac{1}{2}$. Alors $\dfrac{u_n}{v_n} \geqslant \dfrac{1}{2} > 0$ : $u_n$ et $v_n$ sont de même signe.

**1.b.** Pour $n \geqslant N$, comme $v_n \geqslant 0$, on obtient $\dfrac{1}{2}v_n \leqslant u_n \leqslant \dfrac{3}{2}v_n$. À partir du rang $N$, les deux séries sont à termes positifs.

- Si $\displaystyle\sum v_n$ converge, $u_n \leqslant \dfrac{3}{2}v_n$ montre que $\displaystyle\sum u_n$ converge.
- Si $\displaystyle\sum u_n$ converge, $v_n \leqslant 2u_n$ montre que $\displaystyle\sum v_n$ converge.

Les deux séries sont donc de même nature.

**2.** On note $w_n$ le terme général. Comme $|(-1)^n + i| = \sqrt{2}$, $\sin\left( \dfrac{1}{n} \right) \sim \dfrac{1}{n}$ et $\sqrt{n + 3} - 1 \sim \sqrt{n}$,

$$|w_n| \sim \frac{\sqrt{2}\,\ln n}{n^{3/2}}.$$

Or $n^{5/4} \cdot \dfrac{\ln n}{n^{3/2}} = \dfrac{\ln n}{n^{1/4}} \to 0$, donc $\dfrac{\ln n}{n^{3/2}} = o\left( \dfrac{1}{n^{5/4}} \right)$. Comme $\dfrac{5}{4} > 1$, la série $\displaystyle\sum \frac{\ln n}{n^{3/2}}$ converge. D'après la question 1.b, $\displaystyle\sum |w_n|$ converge.

La série $\displaystyle\sum w_n$ converge absolument, donc converge.
""",
    8: r"""
**1.a.** Pour tout $n$,

$$S_{2n+2} - S_{2n} = u_{2n+2} - u_{2n+1} \leqslant 0, \qquad S_{2n+3} - S_{2n+1} = u_{2n+2} - u_{2n+3} \geqslant 0,$$

et $S_{2n} - S_{2n+1} = u_{2n+1} \to 0$. Les suites $(S_{2n})$ et $(S_{2n+1})$ sont adjacentes : elles convergent vers une même limite $S$. Donc $(S_n)$ converge, c'est-à-dire $\displaystyle\sum (-1)^k u_k$ converge.

**1.b.** On note $R_n = S - S_n$. Pour tout $n$, $S_{2n+1} \leqslant S \leqslant S_{2n}$ et $S_{2n+1} \leqslant S \leqslant S_{2n+2}$. La somme $S$ est donc toujours comprise entre $S_n$ et $S_{n+1}$, et

$$|R_n| \leqslant |S_{n+1} - S_n| = u_{n+1}.$$

**2.a.**

- **Si $x < 0$**, $|f_n(x)| = \dfrac{e^{n|x|}}{n} \to +\infty$ : la série diverge grossièrement.
- **Si $x \geqslant 0$**, la suite $\left( \dfrac{e^{-nx}}{n} \right)_{n \geqslant 1}$ est positive, décroissante et de limite nulle. D'après la question 1.a, la série converge.

La série converge simplement sur $[0, +\infty[$, et diverge ailleurs.

**2.b.** Pour $x \geqslant 0$, la question 1.b donne

$$|R_n(x)| \leqslant \frac{e^{-(n+1)x}}{n + 1} \leqslant \frac{1}{n + 1}.$$

Ce majorant ne dépend pas de $x$ et tend vers $0$. La série converge uniformément sur $[0, +\infty[$.
""",
    9: r"""
**1.** $(g_n)$ converge uniformément vers $g$ sur $X$ si

$$\forall \varepsilon > 0, \ \exists N \in \N, \ \forall n \geqslant N, \ \forall x \in X, \quad |g_n(x) - g(x)| \leqslant \varepsilon.$$

Cela équivaut à dire que $g_n - g$ est bornée à partir d'un certain rang et que $\displaystyle\sup_{x \in X} |g_n(x) - g(x)| \to 0$.

**2.a.** $f_n(0) = \dfrac{n + 2}{n + 1} \to 1$. Pour $x \neq 0$, $|f_n(x)| \leqslant \dfrac{n + 2}{n + 1}e^{-nx^2} \to 0$. Donc $(f_n)$ converge simplement sur $\R$ vers la fonction $f$ telle que $f(0) = 1$ et $f(x) = 0$ pour $x \neq 0$.

**2.b.** Non. Les $f_n$ sont continues sur $[0, +\infty[$, mais $f$ n'est pas continue en $0$. Or une limite uniforme de fonctions continues est continue.

**2.c.** Oui. Pour $x \geqslant a$, $|f_n(x) - f(x)| = |f_n(x)| \leqslant \dfrac{n + 2}{n + 1}e^{-na^2}$. Ce majorant ne dépend pas de $x$ et tend vers $0$.

**2.d.** Non. On prend $x_n = \dfrac{1}{\sqrt{n}} \in \,]0, +\infty[$ :

$$|f_n(x_n) - f(x_n)| = \frac{n + 2}{n + 1}e^{-1}\cos(1) \longrightarrow \frac{\cos(1)}{e} \neq 0.$$

Donc $\displaystyle\sup_{x > 0} |f_n(x) - f(x)|$ ne tend pas vers $0$.
""",
    10: r"""
**1.** À $x \in [0, 1]$ fixé, $\dfrac{ne^x + xe^{-x}}{n + x} \to e^x$. Donc $(f_n)$ converge simplement sur $[0, 1]$ vers $f : x \mapsto (x^2 + 1)e^x$.

On calcule la différence :

$$f_n(x) - f(x) = (x^2 + 1)\frac{ne^x + xe^{-x} - (n + x)e^x}{n + x} = (x^2 + 1)\frac{x(e^{-x} - e^x)}{n + x}.$$

Pour $x \in [0, 1]$, $x^2 + 1 \leqslant 2$, $x \leqslant 1$, $|e^{-x} - e^x| \leqslant e$ et $n + x \geqslant n$. Donc, pour $n \geqslant 1$,

$$|f_n(x) - f(x)| \leqslant \frac{2e}{n}.$$

Ce majorant ne dépend pas de $x$ et tend vers $0$ : la convergence est uniforme sur $[0, 1]$.

**2.** Les $f_n$ sont continues et convergent uniformément vers $f$ sur le segment $[0, 1]$. On peut donc intervertir la limite et l'intégrale :

$$\lim_{n \to +\infty} \int_0^1 f_n(x)\,\mathrm{d}x = \int_0^1 (x^2 + 1)e^x\,\mathrm{d}x.$$

La fonction $x \mapsto (x^2 - 2x + 3)e^x$ est une primitive de $x \mapsto (x^2 + 1)e^x$, car $(x^2 - 2x + 3) + (2x - 2) = x^2 + 1$. La limite est donc

$$\big[ (x^2 - 2x + 3)e^x \big]_0^1 = 2e - 3.$$
""",
    11: r"""
**1.** On raisonne par l'absurde. Si $(f_n)$ convergeait uniformément vers $f$ sur $X$, on aurait

$$|f_n(x_n) - f(x_n)| \leqslant \sup_{x \in X} |f_n(x) - f(x)| \longrightarrow 0,$$

donc $f_n(x_n) - f(x_n) \to 0$, ce qui contredit l'hypothèse.

**2.a.** $f_n(0) = 0$. Pour $x \neq 0$, $|f_n(x)| \leqslant \dfrac{1}{1 + n^2x^2} \to 0$. Donc $(f_n)$ converge simplement sur $\R$ vers la fonction nulle.

**2.b. Sur $[a, +\infty[$, avec $a > 0$.** Pour $x \geqslant a$, $|f_n(x)| \leqslant \dfrac{1}{1 + n^2a^2}$. Ce majorant ne dépend pas de $x$ et tend vers $0$ : la convergence est uniforme.

**Sur $]0, +\infty[$.** On prend $x_n = \dfrac{1}{n}$ pour $n \geqslant 1$. Alors $f_n(x_n) - 0 = \dfrac{\sin(1)}{2}$, qui ne tend pas vers $0$. D'après la question 1, la convergence n'est pas uniforme.
""",
    12: r"""
**1.** Soit $\varepsilon > 0$. Comme la convergence est uniforme, il existe $N \in \N$ tel que

$$\forall x \in [a, b], \quad |f_N(x) - f(x)| \leqslant \varepsilon.$$

La fonction $f_N$ est continue en $x_0$ : il existe $\eta > 0$ tel que, pour tout $x \in [a, b]$ vérifiant $|x - x_0| \leqslant \eta$, $|f_N(x) - f_N(x_0)| \leqslant \varepsilon$. Pour un tel $x$,

$$|f(x) - f(x_0)| \leqslant |f(x) - f_N(x)| + |f_N(x) - f_N(x_0)| + |f_N(x_0) - f(x_0)| \leqslant 3\varepsilon.$$

Donc $f$ est continue en $x_0$.

**2.** La suite $(g_n)$ converge simplement sur $[0, 1]$ vers la fonction $g$ telle que $g(x) = 0$ si $x \in [0, 1[$, et $g(1) = 1$.

Chaque $g_n$ est continue en $1$, mais $g$ ne l'est pas. D'après la question 1, la convergence n'est pas uniforme sur $[0, 1]$.
""",
    13: r"""
**1.** Une partie $A$ de $E$ est compacte si, de toute suite d'éléments de $A$, on peut extraire une sous-suite qui converge vers un élément de $A$.

**2.** Soient $A$ compacte, et $(x_n)$ une suite d'éléments de $A$ qui converge vers $x \in E$. On peut en extraire une suite $(x_{\varphi(n)})$ qui converge vers un élément $a \in A$. Toute suite extraite d'une suite convergente a la même limite, donc $x = a \in A$. Ainsi $A$ est fermée.

**3.** On suppose $A$ compacte et non bornée. Pour tout $n \in \N$, il existe $x_n \in A$ tel que $\|x_n\| \geqslant n$. Pour toute extractrice $\varphi$, $\|x_{\varphi(n)}\| \geqslant \varphi(n) \geqslant n$, donc $(x_{\varphi(n)})$ n'est pas bornée, et elle diverge. C'est contradictoire. Donc $A$ est bornée.

**4.a.** L'application $N : P \mapsto \|P\|_1$ est continue, car elle est $1$-lipschitzienne : $\big| \|P\|_1 - \|Q\|_1 \big| \leqslant \|P - Q\|_1$. Comme $S(0, 1) = N^{-1}(\{1\})$, c'est l'image réciproque d'un fermé, donc un fermé. Elle est bornée par $1$.

**4.b.** Pour $m \neq n$, $\|X^n - X^m\|_1 = 1 + 1 = 2$.

La suite $(X^n)_{n \in \N}$ est à valeurs dans $S(0, 1)$. Si une suite extraite $(X^{\varphi(n)})$ convergeait, $\left\| X^{\varphi(n+1)} - X^{\varphi(n)} \right\|_1$ tendrait vers $0$. Or cette norme vaut toujours $2$. Aucune suite extraite ne converge, donc $S(0, 1)$ n'est pas compacte.
""",
    14: r"""
**1.** Comme limite uniforme de fonctions continues, $f$ est continue sur $[a, b]$, donc $\displaystyle\int_a^b f$ existe. De plus,

$$\left| \int_a^b f_n(x)\,\mathrm{d}x - \int_a^b f(x)\,\mathrm{d}x \right| \leqslant \int_a^b |f_n(x) - f(x)|\,\mathrm{d}x \leqslant (b - a)\sup_{[a, b]} |f_n - f| \longrightarrow 0.$$

**2.** On pose $S_n = \displaystyle\sum_{k=0}^{n} f_k$. Les $S_n$ sont continues, et la suite $(S_n)$ converge uniformément vers la somme $S$ de la série. D'après la question 1, $\displaystyle\int_a^b S_n \to \int_a^b S$. Par linéarité, $\displaystyle\int_a^b S_n = \sum_{k=0}^{n} \int_a^b f_k$. La série $\displaystyle\sum \int_a^b f_k$ converge donc, et a pour somme $\displaystyle\int_a^b S$.

**3.** Pour $x \in \left[ 0, \dfrac{1}{2} \right]$, $|x^n| \leqslant \dfrac{1}{2^n}$, terme général d'une série convergente. La série $\displaystyle\sum x^n$ converge normalement, donc uniformément, sur $\left[ 0, \dfrac{1}{2} \right]$. D'après la question 2,

$$\int_0^{1/2}\left( \sum_{n=0}^{+\infty} x^n \right)\mathrm{d}x = \sum_{n=0}^{+\infty} \int_0^{1/2} x^n\,\mathrm{d}x = \sum_{n=0}^{+\infty} \frac{1}{(n + 1)2^{n+1}} = \sum_{n=1}^{+\infty} \frac{1}{n2^n}.$$

Or $\displaystyle\sum_{n=0}^{+\infty} x^n = \frac{1}{1 - x}$, donc

$$\sum_{n=1}^{+\infty} \frac{1}{n2^n} = \int_0^{1/2} \frac{\mathrm{d}x}{1 - x} = \big[ -\ln(1 - x) \big]_0^{1/2} = \ln 2.$$
""",
    15: r"""
**1.** $\displaystyle\sum f_n$ converge normalement sur $X$ si chaque $f_n$ est bornée sur $X$ et si la série $\displaystyle\sum \|f_n\|_\infty$ converge, où $\|f_n\|_\infty = \displaystyle\sup_{x \in X} |f_n(x)|$.

$\displaystyle\sum f_n$ converge uniformément sur $X$ si la suite des sommes partielles converge uniformément sur $X$. Cela équivaut à : $\displaystyle\sum f_n$ converge simplement sur $X$, et la suite $(R_n)$ des restes converge uniformément vers $0$ sur $X$.

**2.** On suppose que $\displaystyle\sum f_n$ converge normalement. Pour tout $x \in X$, $|f_n(x)| \leqslant \|f_n\|_\infty$, donc $\displaystyle\sum f_n(x)$ converge absolument. La série converge simplement, et

$$\forall x \in X, \quad |R_n(x)| = \left| \sum_{k=n+1}^{+\infty} f_k(x) \right| \leqslant \sum_{k=n+1}^{+\infty} \|f_k\|_\infty.$$

Ce majorant ne dépend pas de $x$. Il tend vers $0$, comme reste d'une série convergente. La convergence est donc uniforme.

**3.** Oui. Pour $|z| \leqslant R$, $\left| \dfrac{n^2}{n!}z^n \right| \leqslant \dfrac{n^2R^n}{n!} = \alpha_n$. Or

$$\frac{\alpha_{n+1}}{\alpha_n} = \left( \frac{n + 1}{n} \right)^2\frac{R}{n + 1} \longrightarrow 0 < 1.$$

D'après la règle de d'Alembert, $\displaystyle\sum \alpha_n$ converge. La série converge normalement sur le disque fermé de rayon $R$, donc uniformément d'après la question 2.
""",
    16: r"""
**1.** Soit $x \in [0, 1]$. Quand $n \to +\infty$, $\ln\left( 1 + \dfrac{x}{n} \right) = \dfrac{x}{n} + O\left( \dfrac{1}{n^2} \right)$, donc $u_n(x) = O\left( \dfrac{1}{n^2} \right)$. La série $\displaystyle\sum u_n(x)$ converge absolument : $S$ est définie sur $[0, 1]$.

**2.a.** $S(1)$ est la limite, quand $n \to +\infty$, de

$$\sum_{k=1}^{n}\left( \ln\left( 1 + \frac{1}{k} \right) - \frac{1}{k} \right) = \sum_{k=1}^{n} \big( \ln(k + 1) - \ln k \big) - \sum_{k=1}^{n} \frac{1}{k} = \ln(n + 1) - \sum_{k=1}^{n} \frac{1}{k} = u_n.$$

Donc $(u_n)$ converge vers $S(1)$.

**2.b.** $\displaystyle\sum_{k=1}^{n} \frac{1}{k} = \ln(n + 1) - u_n$. La suite $(u_n)$ est bornée et $\ln(n + 1) \sim \ln n \to +\infty$, donc $\displaystyle\sum_{k=1}^{n} \frac{1}{k} \sim \ln n$.

**3.** On applique le théorème de dérivation terme à terme.

- $\displaystyle\sum u_n$ converge simplement sur $[0, 1]$, d'après la question 1.
- Chaque $u_n$ est de classe $\mathcal{C}^1$ sur $[0, 1]$, et $u_n'(x) = \dfrac{1}{n + x} - \dfrac{1}{n} = -\dfrac{x}{n(n + x)}$.
- Pour tout $x \in [0, 1]$, $|u_n'(x)| \leqslant \dfrac{1}{n^2}$. La série $\displaystyle\sum u_n'$ converge normalement, donc uniformément, sur $[0, 1]$.

Donc $S$ est de classe $\mathcal{C}^1$ sur $[0, 1]$, et $S'(x) = \displaystyle\sum_{n=1}^{+\infty} u_n'(x)$. En particulier,

$$S'(1) = -\sum_{n=1}^{+\infty} \frac{1}{n(n + 1)} = -\sum_{n=1}^{+\infty}\left( \frac{1}{n} - \frac{1}{n + 1} \right) = -1.$$
""",
    17: r"""
**1.** On note $S_n$ les sommes partielles et $S$ la somme de la série. Pour $n \geqslant 1$ et $x \in A$, $f_n(x) = S_n(x) - S_{n-1}(x)$, donc

$$|f_n(x)| \leqslant |S_n(x) - S(x)| + |S(x) - S_{n-1}(x)| \leqslant \sup_A |S_n - S| + \sup_A |S_{n-1} - S|.$$

Ce majorant ne dépend pas de $x$ et tend vers $0$, car la convergence est uniforme. Donc $(f_n)$ converge uniformément vers $0$ sur $A$.

**2. Convergence simple.** Pour $x = 0$, tous les termes sont nuls. Pour $x > 0$, $n^2f_n(x) = x^2n^3e^{-x\sqrt{n}} \to 0$ par croissances comparées. Donc $f_n(x) = o\left( \dfrac{1}{n^2} \right)$, et $\displaystyle\sum f_n(x)$ converge.

**Convergence uniforme.** Non. Pour $n \geqslant 1$, on prend $x_n = \dfrac{1}{\sqrt{n}}$ :

$$f_n(x_n) = n \cdot \frac{1}{n} \cdot e^{-1} = \frac{1}{e},$$

qui ne tend pas vers $0$. La suite $(f_n)$ ne converge donc pas uniformément vers $0$ sur $[0, +\infty[$. D'après la question 1, $\displaystyle\sum f_n$ ne converge pas uniformément sur $[0, +\infty[$.
""",
    18: r"""
**1.** C'est une série entière de rayon de convergence $1$.

- Pour $|x| < 1$, elle converge. Pour $|x| > 1$, elle diverge.
- Pour $x = 1$, $\displaystyle\sum \frac{(-1)^n}{n}$ converge, d'après le théorème des séries alternées.
- Pour $x = -1$, on obtient la série harmonique, qui diverge.

Donc $D = \,]-1, 1]$.

**2.a.** Oui. La somme d'une série entière est continue sur l'intervalle ouvert de convergence, donc $S$ est continue sur $]-1, 1[$. La question 2.c montre que la convergence est uniforme sur $[0, 1]$, et les $u_n$ sont continues. Donc $S$ est continue sur $[0, 1]$, en particulier en $1$. Ainsi $S$ est continue sur $D$.

**2.b. Convergence normale.** $\displaystyle\sup_{x \in D} |u_n(x)| = \frac{1}{n}$, terme général d'une série divergente. La convergence n'est pas normale sur $D$.

**Convergence uniforme.** On suppose que la série converge uniformément sur $D$. Chaque $u_n$ a une limite en $-1$, égale à $\dfrac{1}{n}$. D'après le théorème de la double limite, la série $\displaystyle\sum \frac{1}{n}$ convergerait, ce qui est faux. La convergence n'est pas uniforme sur $D$.

**2.c.** Pour $x \in [0, 1]$, la suite $\left( \dfrac{x^n}{n} \right)_{n \geqslant 1}$ est positive, décroissante et de limite nulle. D'après le théorème des séries alternées,

$$\forall x \in [0, 1], \quad |R_n(x)| \leqslant \frac{x^{n+1}}{n + 1} \leqslant \frac{1}{n + 1} \longrightarrow 0.$$

La convergence est uniforme sur $[0, 1]$.
""",
    19: r"""
**1.a.** Soit $\displaystyle\sum a_n x^n$ une série entière de rayon $R > 0$, et $f_n : x \mapsto a_n x^n$. Soit $r \in \,]0, R[$. On vérifie les hypothèses du théorème de dérivation sur $[-r, r]$.

- $\displaystyle\sum f_n$ converge simplement sur $[-r, r]$.
- Chaque $f_n$ est de classe $\mathcal{C}^1$, avec $f_n'(x) = na_n x^{n-1}$ pour $n \geqslant 1$.
- Pour $x \in [-r, r]$ et $n \geqslant 1$, $|f_n'(x)| \leqslant n|a_n|r^{n-1}$. La série $\displaystyle\sum na_n x^n$ a pour rayon $R > r$, donc $\displaystyle\sum n|a_n|r^{n-1}$ converge. La série $\displaystyle\sum f_n'$ converge normalement, donc uniformément, sur $[-r, r]$.

La somme est donc de classe $\mathcal{C}^1$ sur $[-r, r]$, et se dérive terme à terme. C'est vrai pour tout $r \in \,]0, R[$, donc sur $]-R, R[$.

**1.b.** Pour $|x| < 1$, $\dfrac{1}{1 - x} = \displaystyle\sum_{n=0}^{+\infty} x^n$. On dérive :

$$\forall x \in \,]-1, 1[, \quad \frac{1}{(1 - x)^2} = \sum_{n=1}^{+\infty} nx^{n-1} = \sum_{n=0}^{+\infty} (n + 1)x^n.$$

**2.a.** Pour $|z| < 1$, $\dfrac{1}{1 - z} = \displaystyle\sum_{n=0}^{+\infty} z^n$.

**2.b.** Soient $\displaystyle\sum a_n z^n$ et $\displaystyle\sum b_n z^n$ de rayons $R_a$ et $R_b$. Leur produit de Cauchy est la série entière $\displaystyle\sum c_n z^n$, avec $c_n = \displaystyle\sum_{k=0}^{n} a_k b_{n-k}$. Son rayon vérifie $R \geqslant \min(R_a, R_b)$ et, pour $|z| < \min(R_a, R_b)$,

$$\sum_{n=0}^{+\infty} c_n z^n = \left( \sum_{n=0}^{+\infty} a_n z^n \right)\left( \sum_{n=0}^{+\infty} b_n z^n \right).$$

**2.c.** On fait le produit de Cauchy de $\displaystyle\sum z^n$ par elle-même. Avec $a_k = b_k = 1$, $c_n = n + 1$. Donc, pour $|z| < 1$,

$$\frac{1}{(1 - z)^2} = \sum_{n=0}^{+\infty} (n + 1)z^n.$$
""",
    20: r"""
**1.** Le rayon de convergence de $\displaystyle\sum a_n z^n$ est $R = \sup\{r \geqslant 0 \mid (a_n r^n) \text{ est bornée}\} \in [0, +\infty]$.

**2.a.** Pour $z \neq 0$, on pose $u_n = \left| \dfrac{(n!)^2}{(2n)!}z^{2n+1} \right| > 0$. Alors

$$\frac{u_{n+1}}{u_n} = \frac{(n + 1)^2}{(2n + 2)(2n + 1)}|z|^2 = \frac{n + 1}{2(2n + 1)}|z|^2 \longrightarrow \frac{|z|^2}{4}.$$

D'après la règle de d'Alembert, la série converge absolument si $|z| < 2$, et diverge grossièrement si $|z| > 2$. Donc $R = 2$.

**2.b.** On pose $a_n = n^{(-1)^n}$. Pour $n \geqslant 1$, $\dfrac{1}{n} \leqslant a_n \leqslant n$. Les séries entières $\displaystyle\sum \frac{z^n}{n}$ et $\displaystyle\sum nz^n$ ont toutes les deux pour rayon $1$. Par comparaison, $R = 1$.

**2.c.** La suite $(\cos(n))$ est bornée, donc $R \geqslant 1$.

Elle ne tend pas vers $0$ : sinon, $\cos(2n) = 2\cos^2(n) - 1$ tendrait vers $-1$, alors que $(\cos(2n))$ est extraite de $(\cos(n))$. La série $\displaystyle\sum \cos(n)z^n$ diverge donc pour $z = 1$, et $R \leqslant 1$. Ainsi $R = 1$.
""",
    21: r"""
**1.** Le rayon de convergence de $\displaystyle\sum a_n z^n$ est $R = \sup\{r \geqslant 0 \mid (a_n r^n) \text{ est bornée}\} \in [0, +\infty]$.

**2.** La suite $(a_n \times 1^n)$ est bornée, donc $R \geqslant 1$. La série $\displaystyle\sum a_n z^n$ diverge pour $z = 1$. Or elle converge pour $|z| < R$, donc $R \leqslant 1$. Ainsi $R = 1$.

**3.** On pose $a_n = \left( \sqrt{n} \right)^{(-1)^n}\ln\left( 1 + \dfrac{1}{\sqrt{n}} \right)$ pour $n \geqslant 1$.

**$(a_n)$ est bornée.** Pour $x \geqslant 0$, $0 \leqslant \ln(1 + x) \leqslant x$. Comme $\left( \sqrt{n} \right)^{(-1)^n} \leqslant \sqrt{n}$, on obtient $0 \leqslant a_n \leqslant \sqrt{n} \cdot \dfrac{1}{\sqrt{n}} = 1$.

**$\displaystyle\sum a_n$ diverge.** Pour les indices pairs, $a_{2p} = \sqrt{2p}\,\ln\left( 1 + \dfrac{1}{\sqrt{2p}} \right) \to 1$. La suite $(a_n)$ ne tend pas vers $0$, donc la série diverge grossièrement.

D'après la question 2, le rayon de convergence est $1$.
""",
    22: r"""
**1.** On note $R_a$ et $R_b$ les rayons de $\displaystyle\sum a_n z^n$ et de $\displaystyle\sum b_n z^n$, et $R$ celui de $\displaystyle\sum (a_n + b_n)z^n$. Alors $R \geqslant \min(R_a, R_b)$, avec égalité si $R_a \neq R_b$.

**Inégalité.** Si $|z| < \min(R_a, R_b)$, les deux séries convergent absolument en $z$, donc leur somme aussi. Ainsi $R \geqslant \min(R_a, R_b)$.

**Égalité si $R_a < R_b$.** Soit $z$ tel que $R_a < |z| < R_b$. La série $\displaystyle\sum b_n z^n$ converge et $\displaystyle\sum a_n z^n$ diverge, donc $\displaystyle\sum (a_n + b_n)z^n$ diverge. Ainsi $R \leqslant |z|$ pour tous ces $z$, et $R \leqslant R_a$.

**2.** $\ln(1 + x) = \displaystyle\sum_{n=1}^{+\infty} \frac{(-1)^{n+1}}{n}x^n$ pour $|x| < 1$, de rayon $1$, et $\ln(1 - 2x) = -\displaystyle\sum_{n=1}^{+\infty} \frac{2^n}{n}x^n$ pour $|x| < \dfrac{1}{2}$, de rayon $\dfrac{1}{2}$. D'après la question 1, la somme a pour rayon $\dfrac{1}{2}$, et

$$\forall x \in \left] -\frac{1}{2}, \frac{1}{2} \right[, \quad f(x) = \sum_{n=1}^{+\infty} \frac{(-1)^{n+1} - 2^n}{n}x^n.$$

**En $x = \dfrac{1}{4}$**, la série converge, car $\dfrac{1}{4} < \dfrac{1}{2}$. La somme d'une série entière est continue sur l'intervalle ouvert de convergence, donc en $\dfrac{1}{4}$.

**En $x = \dfrac{1}{2}$**, $\displaystyle\sum \frac{(-1)^{n+1}}{n2^n}$ converge et $\displaystyle\sum \frac{1}{n}$ diverge : la série diverge.

**En $x = -\dfrac{1}{2}$**, le terme général est $-\dfrac{1}{n2^n} - \dfrac{(-1)^n}{n}$. Les deux séries convergent, la seconde d'après le théorème des séries alternées : la série converge.

**Continuité en $-\dfrac{1}{2}$.** Sur $\left[ -\dfrac{1}{2}, 0 \right]$, $\displaystyle\sum \frac{(-1)^{n+1}}{n}x^n$ converge normalement, car son terme général est majoré par $\dfrac{1}{n2^n}$. Et $\displaystyle\sum \frac{(2x)^n}{n}$ est une série alternée dont le reste est majoré par $\dfrac{|2x|^{n+1}}{n + 1} \leqslant \dfrac{1}{n + 1}$ : elle converge uniformément. La somme est donc continue sur $\left[ -\dfrac{1}{2}, 0 \right]$, en particulier en $-\dfrac{1}{2}$.
""",
    23: r"""
**1.** On note $\ell \in [0, +\infty]$ la limite de $\dfrac{|a_{n+1}|}{|a_n|}$. Pour $x \neq 0$,

$$\frac{|a_{n+1}x^{n+1}|}{|a_n x^n|} \longrightarrow \ell|x|.$$

D'après la règle de d'Alembert, la première série converge absolument si $\ell|x| < 1$ et diverge si $\ell|x| > 1$. Son rayon est donc $\dfrac{1}{\ell}$, avec les conventions $\dfrac{1}{0} = +\infty$ et $\dfrac{1}{+\infty} = 0$.

Pour la seconde, on pose $b_n = (n + 1)a_{n+1}$. Alors $\dfrac{|b_{n+1}|}{|b_n|} = \dfrac{n + 2}{n + 1} \cdot \dfrac{|a_{n+2}|}{|a_{n+1}|} \to \ell$. Son rayon est aussi $\dfrac{1}{\ell}$.

**2.** On suppose $R > 0$. Soit $r \in \,]0, R[$. On pose $f_n(x) = a_n x^n$ et on applique le théorème de dérivation terme à terme sur $[-r, r]$.

- $\displaystyle\sum f_n$ converge simplement sur $[-r, r]$, car $r < R$.
- Chaque $f_n$ est de classe $\mathcal{C}^1$, avec $f_0' = 0$ et $f_{n+1}'(x) = (n + 1)a_{n+1}x^n$ pour $n \in \N$.
- Pour $x \in [-r, r]$, $|f_{n+1}'(x)| \leqslant (n + 1)|a_{n+1}|r^n$. D'après la question 1, $\displaystyle\sum (n + 1)a_{n+1}x^n$ a pour rayon $R > r$, donc $\displaystyle\sum (n + 1)|a_{n+1}|r^n$ converge. Ainsi $\displaystyle\sum f_n'$ converge normalement, donc uniformément, sur $[-r, r]$.

La somme est donc de classe $\mathcal{C}^1$ sur $[-r, r]$, pour tout $r \in \,]0, R[$. Elle est de classe $\mathcal{C}^1$ sur $]-R, R[$.
""",
    24: r"""
**1.** Pour $x \neq 0$, on pose $u_n = \dfrac{|x|^n}{(2n)!}$. Alors $\dfrac{u_{n+1}}{u_n} = \dfrac{|x|}{(2n + 2)(2n + 1)} \to 0$. D'après la règle de d'Alembert, la série converge absolument pour tout $x$ : $R = +\infty$.

**2.** $\operatorname{ch}(x) = \displaystyle\sum_{n=0}^{+\infty} \frac{x^{2n}}{(2n)!}$, de rayon de convergence $+\infty$.

**3.a.**

- **Si $x \geqslant 0$**, $x^n = \left( \sqrt{x} \right)^{2n}$, donc $S(x) = \displaystyle\sum_{n=0}^{+\infty} \frac{\left( \sqrt{x} \right)^{2n}}{(2n)!} = \operatorname{ch}\sqrt{x}$.
- **Si $x < 0$**, $x^n = (-1)^n\left( \sqrt{-x} \right)^{2n}$, donc $S(x) = \displaystyle\sum_{n=0}^{+\infty} \frac{(-1)^n\left( \sqrt{-x} \right)^{2n}}{(2n)!} = \cos\sqrt{-x}$.

**3.b.** D'après 3.a, et comme $S(0) = 1 = f(0)$, $f = S$ sur $\R$. Or $S$ est la somme d'une série entière de rayon $+\infty$. Donc $f$ est de classe $\mathcal{C}^\infty$ sur $\R$.
""",
    25: r"""
**1.** Soit $n \in \N$. La fonction $f_n : t \mapsto \dfrac{1}{1 + t^2 + t^n e^{-t}}$ est continue sur $[0, +\infty[$, car son dénominateur est supérieur ou égal à $1$. Comme $t^n e^{-t} \geqslant 0$,

$$\forall t \geqslant 0, \quad 0 \leqslant f_n(t) \leqslant \frac{1}{1 + t^2},$$

et cette dernière fonction est intégrable sur $[0, +\infty[$. Donc $f_n$ est intégrable.

**2.** On applique le théorème de convergence dominée.

**Limite simple.** Soit $t \geqslant 0$.

- Si $t < 1$, $t^n \to 0$ et $f_n(t) \to \dfrac{1}{1 + t^2}$.
- Si $t = 1$, $f_n(1) = \dfrac{1}{2 + e^{-1}}$.
- Si $t > 1$, $t^n \to +\infty$ et $f_n(t) \to 0$.

La suite $(f_n)$ converge simplement sur $[0, +\infty[$ vers une fonction $f$ continue par morceaux.

**Domination.** Pour tout $n$, $|f_n(t)| \leqslant \dfrac{1}{1 + t^2}$, fonction intégrable sur $[0, +\infty[$ et indépendante de $n$.

**Conclusion.**

$$\lim_{n \to +\infty} u_n = \int_0^{+\infty} f(t)\,\mathrm{d}t = \int_0^1 \frac{\mathrm{d}t}{1 + t^2} = \frac{\pi}{4}.$$
""",
    26: r"""
**1.** La fonction $f_n : t \mapsto \dfrac{1}{(1 + t^2)^n}$ est continue et positive sur $[0, +\infty[$. En $+\infty$, $f_n(t) \sim \dfrac{1}{t^{2n}}$ avec $2n \geqslant 2 > 1$. Donc $f_n$ est intégrable, et $I_n$ est bien définie.

**2.a.** Pour $t \geqslant 0$, $1 + t^2 \geqslant 1$, donc $(1 + t^2)^{n+1} \geqslant (1 + t^2)^n$ et $f_{n+1}(t) \leqslant f_n(t)$. En intégrant, $I_{n+1} \leqslant I_n$ : la suite est décroissante.

**2.b.** On applique le théorème de convergence dominée.

- Pour $t > 0$, $1 + t^2 > 1$, donc $f_n(t) \to 0$. Pour $t = 0$, $f_n(0) = 1$. La limite simple est nulle sur $]0, +\infty[$, et continue par morceaux.
- Pour tout $n \geqslant 1$, $0 \leqslant f_n(t) \leqslant \dfrac{1}{1 + t^2}$, qui est intégrable sur $[0, +\infty[$.

Donc $I_n \to 0$.

**3.** Oui. La suite $(I_n)$ est positive, décroissante et de limite nulle. D'après le théorème des séries alternées, $\displaystyle\sum_{n \geqslant 1} (-1)^n I_n$ converge.
""",
    27: r"""
**1.** $f_n(0) = 1$. Pour $x \in \,]0, 1]$, $n^2x^2 \to +\infty$, donc $f_n(x) \to 0$. La suite $(f_n)$ converge simplement sur $[0, 1]$ vers la fonction $f$ telle que $f(0) = 1$ et $f(x) = 0$ pour $x \in \,]0, 1]$.

**2.** Oui. Pour $x \in [a, 1]$,

$$|f_n(x) - f(x)| = \frac{e^{-x}}{1 + n^2x^2} \leqslant \frac{1}{1 + n^2a^2}.$$

Ce majorant ne dépend pas de $x$ et tend vers $0$ : la convergence est uniforme sur $[a, 1]$.

**3.** Non. Les $f_n$ sont continues sur $[0, 1]$, mais $f$ n'est pas continue en $0$. Or une limite uniforme de fonctions continues est continue.

**4.** Pour $x \in [0, 1]$, $0 \leqslant f_n(x) \leqslant \dfrac{1}{1 + n^2x^2}$. Donc

$$0 \leqslant u_n \leqslant \int_0^1 \frac{\mathrm{d}x}{1 + n^2x^2} = \frac{\arctan(n)}{n} \leqslant \frac{\pi}{2n}.$$

Par encadrement, $u_n \to 0$.
""",
    28: r"""
**1.** La fonction $f : x \mapsto \dfrac{e^{-x}}{\sqrt{x^2 - 4}}$ est continue et positive sur $]2, +\infty[$.

- **En $2$.** $x^2 - 4 = (x - 2)(x + 2) \sim 4(x - 2)$, donc $f(x) \sim \dfrac{e^{-2}}{2} \cdot \dfrac{1}{(x - 2)^{1/2}}$. Comme $\dfrac{1}{2} < 1$, $f$ est intégrable sur $]2, 3]$.
- **En $+\infty$.** $f(x) \sim \dfrac{e^{-x}}{x} = o\left( \dfrac{1}{x^2} \right)$, donc $f$ est intégrable sur $[3, +\infty[$.

La fonction $f$ est intégrable sur $]2, +\infty[$.

**2.** La fonction $g : x \mapsto \dfrac{\ln x}{\sqrt{1 + x^{2a}}}$ est continue sur $]0, +\infty[$.

**En $0$.** $|g(x)| \sim |\ln x| = o\left( \dfrac{1}{\sqrt{x}} \right)$, donc $g$ est intégrable sur $]0, 1]$.

**En $+\infty$.** $g(x) \sim \dfrac{\ln x}{x^a}$.

- **Si $a > 1$**, on choisit $\gamma \in \,]1, a[$. Alors $x^\gamma \cdot \dfrac{\ln x}{x^a} = \dfrac{\ln x}{x^{a - \gamma}} \to 0$, donc $g(x) = o\left( \dfrac{1}{x^\gamma} \right)$ : $g$ est intégrable sur $[1, +\infty[$.
- **Si $a \leqslant 1$**, pour $x \geqslant e$, $\dfrac{\ln x}{x^a} \geqslant \dfrac{1}{x^a} \geqslant \dfrac{1}{x}$, qui n'est pas intégrable en $+\infty$ : $g$ n'est pas intégrable.

La fonction $g$ est intégrable sur $]0, +\infty[$ si et seulement si $a > 1$.
""",
    29: r"""
**1.** Soit $x > 0$. La fonction $t \mapsto e^{-t}t^{x-1}$ est continue et positive sur $]0, +\infty[$.

- **En $0$**, $f(x, t) \sim \dfrac{1}{t^{1-x}}$, avec $1 - x < 1$ : elle est intégrable sur $]0, 1]$.
- **En $+\infty$**, $t^2f(x, t) = e^{-t}t^{x+1} \to 0$, donc $f(x, t) = o\left( \dfrac{1}{t^2} \right)$ : elle est intégrable sur $[1, +\infty[$.

**2.** On intègre par parties, avec $u(t) = t^x$ et $v(t) = -e^{-t}$. Ces fonctions sont de classe $\mathcal{C}^1$ sur $]0, +\infty[$, et $t^x e^{-t}$ tend vers $0$ en $0$ et en $+\infty$. Donc

$$\Gamma(x + 1) = \int_0^{+\infty} t^x e^{-t}\,\mathrm{d}t = \big[ -t^x e^{-t} \big]_0^{+\infty} + x\int_0^{+\infty} t^{x-1}e^{-t}\,\mathrm{d}t = x\,\Gamma(x).$$

**3.** On applique le théorème de dérivation sous le signe intégrale.

- Pour tout $x > 0$, $t \mapsto f(x, t)$ est intégrable, d'après la question 1.
- $f$ a une dérivée partielle par rapport à $x$ : $\dfrac{\partial f}{\partial x}(x, t) = (\ln t)\,e^{-t}t^{x-1}$. Elle est continue en $x$, et continue par morceaux en $t$.
- **Domination.** Soit $[a, b] \subset \,]0, +\infty[$. Pour $x \in [a, b]$ et $t > 0$, $t^{x-1} \leqslant t^{a-1} + t^{b-1}$, donc

$$\left| \frac{\partial f}{\partial x}(x, t) \right| \leqslant \varphi(t) = |\ln t|\,e^{-t}\left( t^{a-1} + t^{b-1} \right).$$

La fonction $\varphi$ est intégrable sur $]0, +\infty[$. En effet, en $0$, $\varphi(t) = O\left( |\ln t|\,t^{a-1} \right) = o\left( \dfrac{1}{t^{1 - a/2}} \right)$, et en $+\infty$, $\varphi(t) = o\left( \dfrac{1}{t^2} \right)$.

Donc $\Gamma$ est de classe $\mathcal{C}^1$ sur tout segment de $]0, +\infty[$, donc sur $]0, +\infty[$, et

$$\Gamma'(x) = \int_0^{+\infty} (\ln t)\,e^{-t}t^{x-1}\,\mathrm{d}t.$$
""",
    30: r"""
**1.** Soient $A$ et $I$ deux intervalles de $\R$, et $f : A \times I \to \C$. On suppose que

- pour tout $x \in A$, $t \mapsto f(x, t)$ est continue par morceaux et intégrable sur $I$ ;
- $f$ a une dérivée partielle $\dfrac{\partial f}{\partial x}$, continue par rapport à $x$ et continue par morceaux par rapport à $t$ ;
- il existe $\varphi$ intégrable sur $I$ telle que $\left| \dfrac{\partial f}{\partial x}(x, t) \right| \leqslant \varphi(t)$ pour tout $(x, t) \in A \times I$.

Alors $F : x \mapsto \displaystyle\int_I f(x, t)\,\mathrm{d}t$ est de classe $\mathcal{C}^1$ sur $A$, et $F'(x) = \displaystyle\int_I \frac{\partial f}{\partial x}(x, t)\,\mathrm{d}t$.

**2.** On pose $u(x, t) = e^{-t^2}\cos(xt)$.

- Pour tout $x \in \R$, $t \mapsto u(x, t)$ est continue et $|u(x, t)| \leqslant e^{-t^2}$, intégrable sur $[0, +\infty[$.
- $\dfrac{\partial u}{\partial x}(x, t) = -te^{-t^2}\sin(xt)$ est continue en $x$ et en $t$.
- $\left| \dfrac{\partial u}{\partial x}(x, t) \right| \leqslant te^{-t^2}$, intégrable sur $[0, +\infty[$ et indépendante de $x$.

Donc $f$ est de classe $\mathcal{C}^1$ sur $\R$, et $f'(x) = -\displaystyle\int_0^{+\infty} te^{-t^2}\sin(xt)\,\mathrm{d}t$.

**3.a.** On intègre par parties. Une primitive de $t \mapsto -te^{-t^2}$ est $t \mapsto \dfrac{1}{2}e^{-t^2}$ :

$$f'(x) = \left[ \frac{1}{2}e^{-t^2}\sin(xt) \right]_0^{+\infty} - \frac{x}{2}\int_0^{+\infty} e^{-t^2}\cos(xt)\,\mathrm{d}t = -\frac{x}{2}f(x).$$

Donc $f$ est solution de $(E) : y' + \dfrac{x}{2}y = 0$.

**3.b.** Une primitive de $x \mapsto \dfrac{x}{2}$ est $x \mapsto \dfrac{x^2}{4}$. Les solutions de $(E)$ sont les fonctions $x \mapsto Ce^{-x^2/4}$, avec $C \in \R$.

En particulier, avec $f(0) = \displaystyle\int_0^{+\infty} e^{-t^2}\,\mathrm{d}t = \frac{\sqrt{\pi}}{2}$, on obtient $f(x) = \dfrac{\sqrt{\pi}}{2}e^{-x^2/4}$.
""",
    31: r"""
**1.** On linéarise : $\cos^4 x = \left( \dfrac{1 + \cos 2x}{2} \right)^2 = \dfrac{1}{4}\left( 1 + 2\cos 2x + \dfrac{1 + \cos 4x}{2} \right) = \dfrac{3}{8} + \dfrac{\cos 2x}{2} + \dfrac{\cos 4x}{8}$.

Une primitive est donc $x \mapsto \dfrac{3x}{8} + \dfrac{\sin 2x}{4} + \dfrac{\sin 4x}{32}$.

**2. Équation homogène.** Les solutions de $y'' + y = 0$ sont les $x \mapsto \lambda\cos x + \mu\sin x$, avec $(\lambda, \mu) \in \R^2$.

**Variation des constantes.** On cherche une solution $y = \lambda(x)\cos x + \mu(x)\sin x$, avec $\lambda$ et $\mu$ dérivables telles que

$$\begin{cases} \lambda'(x)\cos x + \mu'(x)\sin x = 0 \\ -\lambda'(x)\sin x + \mu'(x)\cos x = \cos^3 x. \end{cases}$$

On résout : $\lambda'(x) = -\sin x\cos^3 x$ et $\mu'(x) = \cos^4 x$. On peut prendre

$$\lambda(x) = \frac{\cos^4 x}{4}, \qquad \mu(x) = \frac{3x}{8} + \frac{\sin 2x}{4} + \frac{\sin 4x}{32}.$$

**Conclusion.** Les solutions sur $\R$ sont les fonctions

$$y : x \longmapsto \frac{\cos^5 x}{4} + \left( \frac{3x}{8} + \frac{\sin 2x}{4} + \frac{\sin 4x}{32} \right)\sin x + \alpha\cos x + \beta\sin x, \qquad (\alpha, \beta) \in \R^2.$$
""",
    32: r"""
**1.** Soit $y(x) = \displaystyle\sum_{n=0}^{+\infty} a_n x^n$, de rayon $R > 0$. Sur $]-R, R[$, on dérive terme à terme :

$$x^2y'' + 3xy' + y = \sum_{n=0}^{+\infty} \big( n(n - 1) + 3n + 1 \big)a_n x^n = \sum_{n=0}^{+\infty} (n + 1)^2 a_n x^n,$$

$$xy'' = \sum_{n=2}^{+\infty} n(n - 1)a_n x^{n-1} = \sum_{n=0}^{+\infty} (n + 1)n\,a_{n+1}x^n.$$

Par unicité du développement, $y$ est solution si et seulement si, pour tout $n \in \N$, $(n + 1)^2a_n = n(n + 1)a_{n+1}$, soit

$$na_{n+1} = (n + 1)a_n.$$

Pour $n = 0$, $a_0 = 0$. Pour $n \geqslant 1$, $\dfrac{a_{n+1}}{n + 1} = \dfrac{a_n}{n}$, donc $a_n = na_1$ pour tout $n$.

La série $\displaystyle\sum nx^n$ a pour rayon $1$. Les solutions développables en série entière sont donc, sur $]-1, 1[$,

$$y(x) = a_1\sum_{n=1}^{+\infty} nx^n = \frac{a_1x}{(1 - x)^2}, \qquad a_1 \in \R.$$

**2.** Non. Sur $]0, 1[$, $x(x - 1)$ ne s'annule pas. L'équation est linéaire, homogène, d'ordre $2$, à coefficients continus une fois divisée par $x(x - 1)$. D'après le théorème de Cauchy linéaire, ses solutions sur $]0, 1[$ forment un espace vectoriel de dimension $2$.

Soit $y$ une solution sur $]0, 1[$ qui est la restriction d'une fonction $f$ développable en série entière sur $]-1, 1[$. Les coefficients de $f$ vérifient la même relation, car une série entière nulle sur $]0, 1[$ a tous ses coefficients nuls. D'après la question 1, $y$ est donc proportionnelle à $x \mapsto \dfrac{x}{(1 - x)^2}$. Ces solutions forment une droite vectorielle, strictement incluse dans l'espace des solutions.
""",
    33: r"""
**1.** Sur $\R^2 \setminus \{(0, 0)\}$, $f$ est continue par opérations, car $x^2 + y^2 > 0$.

**En $(0, 0)$.** Comme $|xy| \leqslant \dfrac{x^2 + y^2}{2}$, pour $(x, y) \neq (0, 0)$,

$$|f(x, y) - f(0, 0)| \leqslant \frac{\sqrt{x^2 + y^2}}{2} \xrightarrow[(x, y) \to (0, 0)]{} 0.$$

Donc $f$ est continue sur $\R^2$.

**2.** Sur l'ouvert $\R^2 \setminus \{(0, 0)\}$, $f$ est de classe $\mathcal{C}^1$ par opérations. En particulier, elle y a des dérivées partielles.

**En $(0, 0)$.** Pour $t \neq 0$, $\dfrac{f(t, 0) - f(0, 0)}{t} = 0$ et $\dfrac{f(0, t) - f(0, 0)}{t} = 0$. Donc $\dfrac{\partial f}{\partial x}(0, 0) = \dfrac{\partial f}{\partial y}(0, 0) = 0$.

**3.** Non. Pour $(x, y) \neq (0, 0)$,

$$\frac{\partial f}{\partial x}(x, y) = \frac{y}{\sqrt{x^2 + y^2}} - \frac{x^2y}{(x^2 + y^2)^{3/2}} = \frac{y^3}{(x^2 + y^2)^{3/2}}.$$

Pour $t > 0$, $\dfrac{\partial f}{\partial x}(0, t) = 1$, qui ne tend pas vers $\dfrac{\partial f}{\partial x}(0, 0) = 0$ quand $t \to 0$. Donc $\dfrac{\partial f}{\partial x}$ n'est pas continue en $(0, 0)$, et $f$ n'est pas de classe $\mathcal{C}^1$ sur $\R^2$.
""",
    34: r"""
**1.** Un point $x \in E$ est adhérent à $A$ si toute boule ouverte de centre $x$ rencontre $A$ : $\forall r > 0$, $B(x, r) \cap A \neq \emptyset$. Cela équivaut à dire que tout voisinage de $x$ rencontre $A$.

**2. Sens direct.** Soit $x \in \overline{A}$. Pour tout $n \in \N$, il existe $x_n \in B\left( x, \dfrac{1}{n + 1} \right) \cap A$. Alors $\|x_n - x\| < \dfrac{1}{n + 1}$, donc $x_n \to x$.

**Réciproque.** Soit $(x_n)$ une suite d'éléments de $A$ qui converge vers $x$. Soit $r > 0$. À partir d'un certain rang, $\|x_n - x\| < r$, donc $x_n \in B(x, r) \cap A$. Ainsi $x \in \overline{A}$.

**3.** $A \subset \overline{A}$, donc $0_E \in \overline{A}$. Soient $x, y \in \overline{A}$ et $\lambda \in \R$. D'après la question 2, il existe des suites $(x_n)$ et $(y_n)$ d'éléments de $A$ qui convergent vers $x$ et $y$. Comme $A$ est un sous-espace vectoriel, $x_n + \lambda y_n \in A$. Or $x_n + \lambda y_n \to x + \lambda y$. Donc $x + \lambda y \in \overline{A}$ : $\overline{A}$ est un sous-espace vectoriel de $E$.

**4.** On munit $E \times E$ de la norme produit $\|(x, y)\| = \max(\|x\|, \|y\|)$. Une suite $(x_n, y_n)$ converge vers $(x, y)$ si et seulement si $x_n \to x$ et $y_n \to y$. On raisonne avec la question 2.

**$\overline{A \times B} \subset \overline{A} \times \overline{B}$.** Si $(x, y) \in \overline{A \times B}$, il existe une suite $(x_n, y_n)$ d'éléments de $A \times B$ qui converge vers $(x, y)$. Alors $x_n \to x$ et $y_n \to y$, avec $x_n \in A$ et $y_n \in B$. Donc $x \in \overline{A}$ et $y \in \overline{B}$.

**$\overline{A} \times \overline{B} \subset \overline{A \times B}$.** Si $x \in \overline{A}$ et $y \in \overline{B}$, il existe des suites $(x_n)$ de $A$ et $(y_n)$ de $B$ qui convergent vers $x$ et $y$. La suite $(x_n, y_n)$, à valeurs dans $A \times B$, converge vers $(x, y)$. Donc $(x, y) \in \overline{A \times B}$.
""",
    35: r"""
**1. P1 ⟹ P2.** On suppose $f$ continue en $a$. Soit $(x_n)$ une suite qui converge vers $a$, et $\varepsilon > 0$. Il existe $\eta > 0$ tel que, pour tout $x \in E$, $\|x - a\|_E \leqslant \eta$ entraîne $\|f(x) - f(a)\|_F \leqslant \varepsilon$. À partir d'un certain rang, $\|x_n - a\|_E \leqslant \eta$, donc $\|f(x_n) - f(a)\|_F \leqslant \varepsilon$. Ainsi $f(x_n) \to f(a)$.

**P2 ⟹ P1.** On montre la contraposée. On suppose que $f$ n'est pas continue en $a$ :

$$\exists \varepsilon > 0, \ \forall \eta > 0, \ \exists x \in E, \quad \|x - a\|_E \leqslant \eta \ \text{ et } \ \|f(x) - f(a)\|_F > \varepsilon.$$

Pour $n \in \N$, on choisit $\eta = \dfrac{1}{n + 1}$ : il existe $x_n$ tel que $\|x_n - a\|_E \leqslant \dfrac{1}{n + 1}$ et $\|f(x_n) - f(a)\|_F > \varepsilon$. La suite $(x_n)$ converge vers $a$, mais $(f(x_n))$ ne converge pas vers $f(a)$ : P2 est fausse.

**2.** Soit $x \in E$. Comme $A$ est dense dans $E$, il existe une suite $(x_n)$ d'éléments de $A$ qui converge vers $x$. Pour tout $n$, $f(x_n) = g(x_n)$. Comme $f$ et $g$ sont continues en $x$, la question 1 donne $f(x_n) \to f(x)$ et $g(x_n) \to g(x)$. Par unicité de la limite, $f(x) = g(x)$. Donc $f = g$.
""",
    36: r"""
**1.** On montre P1 ⟹ P2 ⟹ P3 ⟹ P1.

**P1 ⟹ P2.** C'est évident.

**P2 ⟹ P3.** On suppose $f$ continue en $0_E$. Comme $f(0_E) = 0_F$, avec $\varepsilon = 1$, il existe $\eta > 0$ tel que $\|y\|_E \leqslant \eta$ entraîne $\|f(y)\|_F \leqslant 1$. Soit $x \in E$ non nul. On pose $y = \dfrac{\eta}{\|x\|_E}x$, de norme $\eta$. Alors $\|f(y)\|_F = \dfrac{\eta}{\|x\|_E}\|f(x)\|_F \leqslant 1$, donc

$$\|f(x)\|_F \leqslant \frac{1}{\eta}\|x\|_E.$$

C'est vrai aussi pour $x = 0_E$. On prend $k = \dfrac{1}{\eta}$.

**P3 ⟹ P1.** Pour tout $(x, y) \in E^2$, par linéarité, $\|f(x) - f(y)\|_F = \|f(x - y)\|_F \leqslant k\|x - y\|_E$. Donc $f$ est lipschitzienne, et continue sur $E$.

**2.** $\varphi$ est linéaire, par linéarité de l'intégrale. Pour tout $f \in E$,

$$|\varphi(f)| \leqslant \int_0^1 |f(t)|\,\mathrm{d}t \leqslant \int_0^1 \|f\|_\infty\,\mathrm{d}t = \|f\|_\infty.$$

La propriété P3 est vérifiée avec $k = 1$ : $\varphi$ est continue.
""",
    37: r"""
**1.a. $N_\infty$.** Une fonction continue sur le segment $[0, 1]$ est bornée, donc $N_\infty(f)$ est un réel positif.

- Si $N_\infty(f) = 0$, alors $f = 0$.
- Pour $\lambda \in \R$, $N_\infty(\lambda f) = |\lambda|N_\infty(f)$.
- Pour tout $x \in [0, 1]$, $|f(x) + g(x)| \leqslant |f(x)| + |g(x)| \leqslant N_\infty(f) + N_\infty(g)$, donc $N_\infty(f + g) \leqslant N_\infty(f) + N_\infty(g)$.

**$N_1$.** $N_1(f) \geqslant 0$.

- Si $N_1(f) = 0$, la fonction $|f|$ est continue, positive et d'intégrale nulle : elle est nulle, donc $f = 0$.
- L'homogénéité vient de la linéarité de l'intégrale, et l'inégalité triangulaire de $|f + g| \leqslant |f| + |g|$.

**1.b.** Pour tout $f \in E$, $N_1(f) = \displaystyle\int_0^1 |f(t)|\,\mathrm{d}t \leqslant \int_0^1 N_\infty(f)\,\mathrm{d}t = N_\infty(f)$. Donc $k = 1$ convient.

**1.c.** Soit $\Omega$ un ouvert pour $N_1$, et $f \in \Omega$. Il existe $r > 0$ tel que la boule $\{g \in E \mid N_1(g - f) < r\}$ soit incluse dans $\Omega$. Si $N_\infty(g - f) < r$, alors $N_1(g - f) \leqslant N_\infty(g - f) < r$, donc $g \in \Omega$. La boule de centre $f$ et de rayon $r$ pour $N_\infty$ est incluse dans $\Omega$. Donc $\Omega$ est un ouvert pour $N_\infty$.

**2.** Pour $n \in \N$, on pose $f_n : x \mapsto x^n$. Alors $N_\infty(f_n) = 1$ et $N_1(f_n) = \dfrac{1}{n + 1} \to 0$. Il n'existe donc pas de réel $k'$ tel que $N_\infty(f) \leqslant k'N_1(f)$ pour tout $f \in E$. Les normes ne sont pas équivalentes.
""",
    38: r"""
**1.a.** $u$ est linéaire et $\R^n$ est de dimension finie. Toute application linéaire sur un espace de dimension finie est continue, et cela ne dépend pas de la norme, car toutes les normes de $\R^n$ sont équivalentes.

**1.b.** On note $a = (a_1, \dots, a_n)$. L'inégalité de Cauchy-Schwarz donne, pour tout $x \in \R^n$,

$$|u(x)| = \left| \sum_{i=1}^{n} a_i x_i \right| \leqslant \|a\|_2\|x\|_2.$$

Donc $|||u||| \leqslant \|a\|_2$. Pour $x = a$, qui est non nul, $u(a) = \displaystyle\sum_{i=1}^{n} a_i^2 = \|a\|_2^2$, donc $\dfrac{|u(a)|}{\|a\|_2} = \|a\|_2$. Ainsi

$$|||u||| = \|a\|_2 = \sqrt{\sum_{i=1}^{n} a_i^2}.$$

**2. Continuité.** Pour $f \in E$ et $x \in [0, 1]$, $|g(x)| \leqslant \displaystyle\int_0^x |f(t)|\,\mathrm{d}t \leqslant \|f\|_1$. En intégrant sur $[0, 1]$, $\|u(f)\|_1 \leqslant \|f\|_1$. Comme $u$ est linéaire, elle est continue, et $|||u||| \leqslant 1$.

**Calcul de la norme.** Pour $n \geqslant 1$, on prend $f_n(t) = ne^{-nt}$. Alors $\|f_n\|_1 = 1 - e^{-n}$, $u(f_n)(x) = 1 - e^{-nx}$, et

$$\|u(f_n)\|_1 = \int_0^1 (1 - e^{-nx})\,\mathrm{d}x = 1 - \frac{1 - e^{-n}}{n}.$$

Donc $|||u||| \geqslant \dfrac{\|u(f_n)\|_1}{\|f_n\|_1} \to 1$. Ainsi $|||u||| = 1$.
""",
    39: r"""
**1.a.** Pour tout $n \in \N$, $|x_n y_n| \leqslant \dfrac{1}{2}(x_n^2 + y_n^2)$. Les séries $\displaystyle\sum x_n^2$ et $\displaystyle\sum y_n^2$ convergent, donc $\displaystyle\sum x_n y_n$ converge absolument.

**1.b.** La suite nulle est dans $l^2$. Soient $x, y \in l^2$ et $\lambda \in \R$. Pour tout $n$,

$$(x_n + \lambda y_n)^2 = x_n^2 + 2\lambda x_n y_n + \lambda^2y_n^2.$$

Les trois séries convergent, d'après 1.a, donc $x + \lambda y \in l^2$. Ainsi $l^2$ est un sous-espace vectoriel de l'espace des suites réelles.

**2.** $\varphi$ est linéaire : $\varphi(x + \lambda y) = x_p + \lambda y_p$. Pour tout $x \in l^2$,

$$|\varphi(x)|^2 = x_p^2 \leqslant \sum_{n=0}^{+\infty} x_n^2 = \|x\|^2.$$

Donc $|\varphi(x)| \leqslant \|x\|$, et $\varphi$ est continue.

**3. Calcul de $F^\perp$.** Pour $p \in \N$, on note $e^{(p)}$ la suite dont tous les termes sont nuls, sauf celui d'indice $p$, qui vaut $1$. Alors $e^{(p)} \in F$. Si $x \in F^\perp$, $0 = (x | e^{(p)}) = x_p$ pour tout $p$, donc $x = 0$. Ainsi $F^\perp = \{0\}$.

**Comparaison.** $\left( F^\perp \right)^\perp = \{0\}^\perp = l^2$. Or $F \neq l^2$ : la suite $\left( \dfrac{1}{2^n} \right)$ est dans $l^2$, mais n'a aucun terme nul. Donc $F$ est strictement inclus dans $\left( F^\perp \right)^\perp$. L'égalité $F = \left( F^\perp \right)^\perp$, vraie en dimension finie, est fausse ici.
""",
    40: r"""
**1.a.** Par récurrence, $\|u^n\| \leqslant \|u\|^n$ pour tout $n \geqslant 1$. Comme $\|u\| < 1$, la série $\displaystyle\sum \|u\|^n$ converge, donc $\displaystyle\sum u^n$ converge absolument. Or $A$ est de dimension finie : toute série absolument convergente y converge.

**1.b.** Pour $N \in \N$, la somme est télescopique :

$$(e - u)\sum_{n=0}^{N} u^n = \left( \sum_{n=0}^{N} u^n \right)(e - u) = e - u^{N+1}.$$

On fait tendre $N$ vers $+\infty$. On a $\|u^{N+1}\| \leqslant \|u\|^{N+1} \to 0$. Les applications $x \mapsto (e - u)x$ et $x \mapsto x(e - u)$ sont linéaires sur un espace de dimension finie, donc continues. On obtient

$$(e - u)\sum_{n=0}^{+\infty} u^n = \left( \sum_{n=0}^{+\infty} u^n \right)(e - u) = e.$$

Donc $e - u$ est inversible, d'inverse $\displaystyle\sum_{n=0}^{+\infty} u^n$.

**2.** Soit $u \in A$. Pour $n \geqslant 1$, $\left\| \dfrac{u^n}{n!} \right\| \leqslant \dfrac{\|u\|^n}{n!}$, terme général de la série exponentielle, qui converge. La série $\displaystyle\sum \frac{u^n}{n!}$ converge absolument, donc converge, car $A$ est de dimension finie.
""",
    41: r"""
**1.** $C$ est fermé, comme image réciproque du fermé $\{13\}$ par l'application continue $(x, y) \mapsto x^2 + y^2$. Il est borné, car c'est un cercle. Donc $C$ est une partie compacte de $\R^2$. La fonction $f$ est polynomiale, donc continue : elle atteint un maximum et un minimum sur $C$.

**2.a.** On pose $g(x, y) = x^2 + y^2 - 13$, de sorte que $C$ est l'ensemble des zéros de $g$. Les fonctions $f$ et $g$ sont de classe $\mathcal{C}^1$ sur l'ouvert $\R^2$. En un point $(u, v)$ de $C$, $\nabla g(u, v) = (2u, 2v) \neq (0, 0)$. Si $f$ restreinte à $C$ a un extremum en $(u, v)$, le théorème d'optimisation sous une contrainte donne un réel $\lambda$ tel que $\nabla f(u, v) = \lambda\nabla g(u, v)$, soit

$$\begin{cases} 8u + 12v = 2\lambda u \\ 12u - 2v = 2\lambda v. \end{cases}$$

On divise par $2$ pour obtenir $(S)$.

**2.b.** $(S)$ s'écrit $\begin{pmatrix} 4 - \lambda & 6 \\ 6 & -1 - \lambda \end{pmatrix}\begin{pmatrix} u \\ v \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}$, avec $(u, v) \neq (0, 0)$. La matrice n'est donc pas inversible, et

$$0 = (4 - \lambda)(-1 - \lambda) - 36 = \lambda^2 - 3\lambda - 40 = (\lambda - 8)(\lambda + 5).$$

Donc $\lambda = 8$ ou $\lambda = -5$.

**3.**

- **Si $\lambda = 8$**, $(S)$ équivaut à $2u = 3v$. Avec $u^2 + v^2 = 13$, $(u, v) = (3, 2)$ ou $(-3, -2)$.
- **Si $\lambda = -5$**, $(S)$ équivaut à $3u + 2v = 0$. Avec $u^2 + v^2 = 13$, $(u, v) = (2, -3)$ ou $(-2, 3)$.

On calcule $f(3, 2) = f(-3, -2) = 36 + 72 - 4 = 104$ et $f(2, -3) = f(-2, 3) = 16 - 72 - 9 = -65$.

Le maximum et le minimum existent et sont atteints en ces points. Donc **le maximum de $f$ sur $C$ est $104$, et son minimum est $-65$**.
""",
    42: r"""
**1.** Sur $]0, +\infty[$, $(H)$ s'écrit $y' = \dfrac{3}{2x}y$. Une primitive de $x \mapsto \dfrac{3}{2x}$ est $x \mapsto \dfrac{3}{2}\ln x$. Les solutions sont les fonctions $x \mapsto Cx^{3/2}$, avec $C \in \R$.

**2.** On cherche une solution particulière de la forme $y = \alpha\sqrt{x}$. Alors $2xy' - 3y = \alpha\sqrt{x} - 3\alpha\sqrt{x} = -2\alpha\sqrt{x}$. On prend $\alpha = -\dfrac{1}{2}$.

Les solutions de $(E)$ sur $]0, +\infty[$ sont les fonctions $x \mapsto Cx^{3/2} - \dfrac{1}{2}\sqrt{x}$, avec $C \in \R$.

**3.** Non. Soit $y$ une solution de $(E)$ sur $[0, +\infty[$. Sa restriction à $]0, +\infty[$ est de la forme précédente. En prenant $x = 0$ dans $(E)$, $y(0) = 0$. Pour $x > 0$,

$$\frac{y(x) - y(0)}{x} = C\sqrt{x} - \frac{1}{2\sqrt{x}} \xrightarrow[x \to 0^+]{} -\infty.$$

Donc $y$ n'est pas dérivable en $0$ : c'est contradictoire.
""",
    43: r"""
**1.a.** On pose $f = \operatorname{Arctan}$ et $g(x) = \operatorname{Arctan}(x) - x$. Alors $g'(x) = -\dfrac{x^2}{1 + x^2} \leqslant 0$, nulle seulement en $0$. Donc $g$ est strictement décroissante, et $g(0) = 0$ : $g(x) < 0$ si $x > 0$, et $g(x) > 0$ si $x < 0$.

De plus, $\operatorname{Arctan}$ conserve le signe. Tous les $u_n$ ont donc le signe de $x_0$, et $u_{n+1} - u_n = g(u_n)$.

- Si $x_0 > 0$, $(u_n)$ est strictement décroissante.
- Si $x_0 < 0$, $(u_n)$ est strictement croissante.
- Si $x_0 = 0$, $(u_n)$ est constante, nulle.

**1.b.** Si $x_0 \geqslant 0$, $(u_n)$ est décroissante et minorée par $0$. Si $x_0 \leqslant 0$, elle est croissante et majorée par $0$. Dans tous les cas, elle converge vers un réel $\ell$. Comme $\operatorname{Arctan}$ est continue, $\ell = \operatorname{Arctan}(\ell)$, soit $g(\ell) = 0$. Donc $\ell = 0$.

**2. Analyse.** Soit $h$ une telle fonction, et $x \in \R$. On définit $(u_n)$ par $u_0 = x$ et $u_{n+1} = \operatorname{Arctan}(u_n)$. Pour tout $n$, $h(u_{n+1}) = h(\operatorname{Arctan} u_n) = h(u_n)$. Donc $h(u_n) = h(x)$ pour tout $n$. Comme $u_n \to 0$ et que $h$ est continue en $0$, $h(u_n) \to h(0)$. Ainsi $h(x) = h(0)$ : $h$ est constante.

**Synthèse.** Les fonctions constantes conviennent.

Les solutions sont les fonctions constantes sur $\R$.
""",
    44: r"""
**1.a.** Un point $x \in E$ appartient à $\overline{A}$ si et seulement s'il existe une suite d'éléments de $A$ qui converge vers $x$.

**1.b.** On suppose $A \subset B$. Soit $x \in \overline{A}$. Il existe une suite $(x_n)$ d'éléments de $A$ qui converge vers $x$. C'est aussi une suite d'éléments de $B$, donc $x \in \overline{B}$.

**2. $\overline{A} \cup \overline{B} \subset \overline{A \cup B}$.** $A \subset A \cup B$ et $B \subset A \cup B$. D'après 1.b, $\overline{A} \subset \overline{A \cup B}$ et $\overline{B} \subset \overline{A \cup B}$.

**$\overline{A \cup B} \subset \overline{A} \cup \overline{B}$.** Soit $x \in \overline{A \cup B}$, et $(x_n)$ une suite d'éléments de $A \cup B$ qui converge vers $x$. L'un des ensembles $\{n \in \N \mid x_n \in A\}$ et $\{n \in \N \mid x_n \in B\}$ est infini, par exemple le premier. On peut alors extraire de $(x_n)$ une suite d'éléments de $A$. Elle converge aussi vers $x$, donc $x \in \overline{A}$. Dans l'autre cas, $x \in \overline{B}$.

**3.a.** $A \cap B \subset A$ et $A \cap B \subset B$. D'après 1.b, $\overline{A \cap B} \subset \overline{A}$ et $\overline{A \cap B} \subset \overline{B}$.

**3.b.** Dans $E = \R$, on prend $A = [0, 1[$ et $B = \,]1, 2]$. Alors $A \cap B = \emptyset$, donc $\overline{A \cap B} = \emptyset$. Mais $\overline{A} \cap \overline{B} = [0, 1] \cap [1, 2] = \{1\}$.
""",
    45: r"""
**1.a.** Un point $x \in E$ appartient à $\overline{A}$ si et seulement s'il existe une suite d'éléments de $A$ qui converge vers $x$.

**1.b.** On suppose $A$ convexe. Soient $x, y \in \overline{A}$ et $t \in [0, 1]$. Il existe des suites $(x_n)$ et $(y_n)$ d'éléments de $A$ qui convergent vers $x$ et $y$. Comme $A$ est convexe, $tx_n + (1 - t)y_n \in A$ pour tout $n$. Or $tx_n + (1 - t)y_n \to tx + (1 - t)y$. Donc $tx + (1 - t)y \in \overline{A}$ : $\overline{A}$ est convexe.

**2.a.** On suppose $d_A(x) = 0$. Par définition de la borne inférieure, pour tout $n \in \N$, il existe $a_n \in A$ tel que $\|x - a_n\| < \dfrac{1}{n + 1}$. La suite $(a_n)$ d'éléments de $A$ converge vers $x$, donc $x \in \overline{A}$.

**2.b.** Soient $x, y \in A$ et $t \in [0, 1]$. On pose $z = tx + (1 - t)y$. Comme $x$ et $y$ sont dans $A$, $d_A(x) = d_A(y) = 0$. L'hypothèse donne

$$0 \leqslant d_A(z) \leqslant td_A(x) + (1 - t)d_A(y) = 0.$$

Donc $d_A(z) = 0$, et $z \in \overline{A}$ d'après 2.a. Comme $A$ est fermée, $\overline{A} = A$, donc $z \in A$. Ainsi $A$ est convexe.
""",
    46: r"""
**1.** On met $n$ en facteur, et on utilise $\sqrt{1 + h} = 1 + \dfrac{h}{2} - \dfrac{h^2}{8} + O(h^3)$ avec $h = \dfrac{1}{n} + \dfrac{1}{n^2}$ :

$$\sqrt{n^2 + n + 1} = n\left( 1 + \frac{1}{2n} + \frac{1}{2n^2} - \frac{1}{8n^2} + O\left( \frac{1}{n^3} \right) \right) = n + \frac{1}{2} + \frac{3}{8n} + O\left( \frac{1}{n^2} \right).$$

En multipliant par $\pi$, on obtient le résultat, avec $\alpha = \dfrac{3}{8}$.

**2.** On pose $u_n = \cos\left( \pi\sqrt{n^2 + n + 1} \right)$ et $\varepsilon_n = \dfrac{3\pi}{8n} + O\left( \dfrac{1}{n^2} \right)$. Alors

$$u_n = \cos\left( n\pi + \frac{\pi}{2} + \varepsilon_n \right) = (-1)^n\cos\left( \frac{\pi}{2} + \varepsilon_n \right) = (-1)^{n+1}\sin(\varepsilon_n) = \frac{(-1)^{n+1}3\pi}{8n} + O\left( \frac{1}{n^2} \right).$$

- $\displaystyle\sum \frac{(-1)^{n+1}}{n}$ converge, d'après le théorème des séries alternées.
- La série dont le terme général est le reste en $O\left( \dfrac{1}{n^2} \right)$ converge absolument.

Donc $\displaystyle\sum u_n$ converge.

**3.** Non. D'après le calcul précédent, $|u_n| \sim \dfrac{3\pi}{8n}$. La série harmonique diverge, donc $\displaystyle\sum |u_n|$ diverge.
""",
    47: r"""
**1.** On pose $t = 3x^2$. La série $\displaystyle\sum_{n \geqslant 1} \frac{t^n}{n}$ converge pour $0 \leqslant t < 1$ et diverge pour $t > 1$. Donc la série étudiée converge si $|x| < \dfrac{1}{\sqrt{3}}$, et diverge si $|x| > \dfrac{1}{\sqrt{3}}$ : $R = \dfrac{1}{\sqrt{3}}$.

Pour $|x| < \dfrac{1}{\sqrt{3}}$, comme $\displaystyle\sum_{n=1}^{+\infty} \frac{t^n}{n} = -\ln(1 - t)$,

$$\sum_{n=1}^{+\infty} \frac{3^n x^{2n}}{n} = -\ln(1 - 3x^2).$$

**2.** On sépare les termes pairs et les termes impairs.

- $\displaystyle\sum 4^n x^{2n} = \sum (4x^2)^n$ est géométrique : elle converge si et seulement si $|x| < \dfrac{1}{2}$, et sa somme est $\dfrac{1}{1 - 4x^2}$.
- $\displaystyle\sum 5^{n+1}x^{2n+1} = 5x\sum (5x^2)^n$ converge si et seulement si $|x| < \dfrac{1}{\sqrt{5}}$, pour $x \neq 0$, et sa somme est $\dfrac{5x}{1 - 5x^2}$.

Les rayons $\dfrac{1}{2}$ et $\dfrac{1}{\sqrt{5}}$ sont différents, donc le rayon de la somme est le plus petit : $R = \dfrac{1}{\sqrt{5}}$. Pour $|x| < \dfrac{1}{\sqrt{5}}$,

$$\sum_{n=0}^{+\infty} a_n x^n = \frac{1}{1 - 4x^2} + \frac{5x}{1 - 5x^2}.$$
""",
    48: r"""
**1.** Toute fonction continue sur un segment $[a, b]$, à valeurs dans $\R$ ou $\C$, est limite uniforme sur $[a, b]$ d'une suite de fonctions polynomiales.

**2.a.** $f$ est continue sur le segment $[0, 1]$, donc bornée. Pour tout $t \in [0, 1]$,

$$|P_n(t)f(t) - f^2(t)| = |f(t)||P_n(t) - f(t)| \leqslant \|f\|_\infty\|P_n - f\|_\infty.$$

Ce majorant ne dépend pas de $t$ et tend vers $0$. Donc $(P_nf)$ converge uniformément vers $f^2$ sur $[0, 1]$.

**2.b.** Les fonctions $P_nf$ sont continues et convergent uniformément vers $f^2$ sur le segment $[0, 1]$. On peut intervertir la limite et l'intégrale :

$$\int_0^1 f^2(t)\,\mathrm{d}t = \lim_{n \to +\infty} \int_0^1 P_n(t)f(t)\,\mathrm{d}t.$$

**2.c.** On écrit $P_n(t) = \displaystyle\sum_{k=0}^{d} c_k t^k$. Par linéarité et d'après l'hypothèse sur $f$,

$$\int_0^1 P_n(t)f(t)\,\mathrm{d}t = \sum_{k=0}^{d} c_k\int_0^1 t^k f(t)\,\mathrm{d}t = 0.$$

**3.** D'après 2.b et 2.c, $\displaystyle\int_0^1 f^2(t)\,\mathrm{d}t = 0$. La fonction $f^2$ est continue et positive sur $[0, 1]$, et son intégrale est nulle : elle est nulle. Donc $f = 0$ sur $[0, 1]$.
""",
    49: r"""
**1.a.** La série $\displaystyle\sum a_n$ converge, donc $a_n \to 0$. Une suite convergente est bornée. On peut aussi écrire $|a_n| \leqslant M$ pour tout $n$.

**1.b.** Soit $t \geqslant 0$. Pour tout $n \in \N$, $|f_n(t)| \leqslant M\dfrac{t^n}{n!}e^{-t}$. La série $\displaystyle\sum \frac{t^n}{n!}$ converge, donc $\displaystyle\sum f_n(t)$ converge absolument. La série de fonctions converge simplement sur $[0, +\infty[$.

**2.a.** $|f_n| = \dfrac{|a_n|}{n!}g_n$, donc $f_n$ est intégrable sur $[0, +\infty[$, et

$$\int_0^{+\infty} |f_n(t)|\,\mathrm{d}t = \frac{|a_n|}{n!} \times n! = |a_n|.$$

**2.b.** On applique le théorème d'intégration terme à terme sur $[0, +\infty[$.

- Chaque $f_n$ est continue et intégrable sur $[0, +\infty[$, d'après 2.a.
- $\displaystyle\sum f_n$ converge simplement, d'après 1.b, et sa somme $f$ est continue, ce qui est admis.
- $\displaystyle\sum \int_0^{+\infty} |f_n(t)|\,\mathrm{d}t = \sum |a_n|$ converge.

Donc $f$ est intégrable et

$$\int_0^{+\infty}\left( \sum_{n=0}^{+\infty} \frac{a_n t^n}{n!}e^{-t} \right)\mathrm{d}t = \sum_{n=0}^{+\infty} \frac{a_n}{n!}\int_0^{+\infty} t^n e^{-t}\,\mathrm{d}t = \sum_{n=0}^{+\infty} a_n.$$
""",
    50: r"""
**1.** On pose $f(x, t) = \dfrac{e^{-2t}}{x + t}$ pour $x > 0$ et $t \geqslant 0$. On applique le théorème de continuité sous le signe intégrale.

- Pour tout $x > 0$, $t \mapsto f(x, t)$ est continue sur $[0, +\infty[$.
- Pour tout $t \geqslant 0$, $x \mapsto f(x, t)$ est continue sur $]0, +\infty[$.
- **Domination.** Soit $a > 0$. Pour $x \geqslant a$ et $t \geqslant 0$, $0 \leqslant f(x, t) \leqslant \dfrac{e^{-2t}}{a}$, qui est intégrable sur $[0, +\infty[$ et indépendante de $x$.

Donc $F$ est définie et continue sur $[a, +\infty[$ pour tout $a > 0$, donc sur $]0, +\infty[$.

**2.** Pour $x > 0$, $xF(x) = \displaystyle\int_0^{+\infty} \frac{x}{x + t}e^{-2t}\,\mathrm{d}t$. À $t$ fixé, $\dfrac{x}{x + t} \to 1$ quand $x \to +\infty$. De plus, $0 \leqslant \dfrac{x}{x + t}e^{-2t} \leqslant e^{-2t}$, intégrable sur $[0, +\infty[$. D'après le théorème de convergence dominée,

$$xF(x) \xrightarrow[x \to +\infty]{} \int_0^{+\infty} e^{-2t}\,\mathrm{d}t = \frac{1}{2}.$$

**3.** Comme cette limite n'est pas nulle, $F(x) \underset{x \to +\infty}{\sim} \dfrac{1}{2x}$.
""",
    51: r"""
**1.** On pose $u_n = \dfrac{(2n)!}{(n!)^2 2^{4n}(2n + 1)} > 0$. Alors

$$\frac{u_{n+1}}{u_n} = \frac{(2n + 2)(2n + 1)}{(n + 1)^2} \cdot \frac{1}{16} \cdot \frac{2n + 1}{2n + 3} \longrightarrow \frac{4}{16} = \frac{1}{4} < 1.$$

D'après la règle de d'Alembert, la série converge.

**2.** On utilise le développement de $(1 + u)^\alpha$ avec $\alpha = -\dfrac{1}{2}$ et $u = -t$. Pour $|t| < 1$,

$$\frac{1}{\sqrt{1 - t}} = 1 + \sum_{n=1}^{+\infty} \frac{1 \times 3 \times \dots \times (2n - 1)}{2^n\,n!}t^n = \sum_{n=0}^{+\infty} \frac{(2n)!}{2^{2n}(n!)^2}t^n,$$

car $1 \times 3 \times \dots \times (2n - 1) = \dfrac{(2n)!}{2^n\,n!}$. Le rayon de convergence est $1$.

**3.** Pour $|x| < 1$, on prend $t = x^2$ : $\operatorname{Arcsin}'(x) = \dfrac{1}{\sqrt{1 - x^2}} = \displaystyle\sum_{n=0}^{+\infty} \frac{(2n)!}{2^{2n}(n!)^2}x^{2n}$. Cette série a pour rayon $1$. On intègre terme à terme, ce qui ne change pas le rayon, et $\operatorname{Arcsin}(0) = 0$ :

$$\forall x \in \,]-1, 1[, \quad \operatorname{Arcsin} x = \sum_{n=0}^{+\infty} \frac{(2n)!}{2^{2n}(n!)^2(2n + 1)}x^{2n+1}.$$

**4.** On prend $x = \dfrac{1}{2} \in \,]-1, 1[$. Comme $\left( \dfrac{1}{2} \right)^{2n+1} = \dfrac{1}{2} \cdot \dfrac{1}{2^{2n}}$,

$$\frac{\pi}{6} = \operatorname{Arcsin}\frac{1}{2} = \frac{1}{2}\sum_{n=0}^{+\infty} \frac{(2n)!}{(n!)^2 2^{4n}(2n + 1)}.$$

La somme cherchée est $\dfrac{\pi}{3}$.
""",
    52: r"""
**1.** $x^2 + y^2 - xy - \dfrac{1}{2}(x^2 + y^2) = \dfrac{1}{2}(x^2 - 2xy + y^2) = \dfrac{1}{2}(x - y)^2 \geqslant 0$.

**2.a.** Si $(x, y) \neq (0, 0)$, $x^2 + y^2 - xy \geqslant \dfrac{1}{2}(x^2 + y^2) > 0$ : le dénominateur ne s'annule pas. Donc $f$ est définie sur $\R^2$.

**2.b.** Sur $\R^2 \setminus \{(0, 0)\}$, $f$ est continue par opérations. Pour $(x, y) \neq (0, 0)$, comme $y^4 \leqslant (x^2 + y^2)^2$,

$$0 \leqslant f(x, y) \leqslant \frac{2y^4}{x^2 + y^2} \leqslant 2(x^2 + y^2) \xrightarrow[(x, y) \to (0, 0)]{} 0.$$

Donc $f$ est continue sur $\R^2$ si et seulement si $\alpha = 0$.

**3.a.** Sur l'ouvert $\R^2 \setminus \{(0, 0)\}$, $f$ est une fraction rationnelle dont le dénominateur ne s'annule pas : elle est de classe $\mathcal{C}^1$. On calcule

$$\frac{\partial f}{\partial x}(x, y) = \frac{-y^4(2x - y)}{(x^2 + y^2 - xy)^2}, \qquad \frac{\partial f}{\partial y}(x, y) = \frac{2y^5 - 3xy^4 + 4x^2y^3}{(x^2 + y^2 - xy)^2}.$$

**3.b.** Pour $t \neq 0$, $\dfrac{f(t, 0) - f(0, 0)}{t} = 0$ et $\dfrac{f(0, t) - f(0, 0)}{t} = \dfrac{t^4}{t^2 \cdot t} = t \to 0$. Donc $\dfrac{\partial f}{\partial x}(0, 0) = \dfrac{\partial f}{\partial y}(0, 0) = 0$.

**3.c.** Oui. Il reste à montrer que les dérivées partielles sont continues en $(0, 0)$. On pose $r = \sqrt{x^2 + y^2} > 0$. Alors $|x| \leqslant r$, $|y| \leqslant r$ et $(x^2 + y^2 - xy)^2 \geqslant \dfrac{r^4}{4}$. Donc

$$\left| \frac{\partial f}{\partial x}(x, y) \right| \leqslant \frac{r^4 \times 3r}{r^4/4} = 12r, \qquad \left| \frac{\partial f}{\partial y}(x, y) \right| \leqslant \frac{(2 + 3 + 4)r^5}{r^4/4} = 36r.$$

Ces majorants tendent vers $0$. Les dérivées partielles sont continues sur $\R^2$, donc $f$ est de classe $\mathcal{C}^1$ sur $\R^2$.
""",
    53: r"""
**1.a.** Pour $x = 0$, tous les termes sont nuls. Pour $x \neq 0$, $|f_n(x)| \leqslant \dfrac{|x|}{n^4x^4} = \dfrac{1}{n^4|x|^3}$, terme général d'une série de Riemann convergente. Donc $\displaystyle\sum f_n$ converge simplement sur $\R$.

**1.b.** Oui, dans les deux cas. Pour $x \geqslant a$, la majoration précédente donne $|f_n(x)| \leqslant \dfrac{1}{n^4a^3}$. Ce majorant ne dépend pas de $x$, et c'est le terme général d'une série convergente. La convergence est normale sur $[a, +\infty[$, donc aussi sur $[a, b]$.

**1.c.** Non. Pour $n \geqslant 1$, $f_n\left( \dfrac{1}{n} \right) = \dfrac{1}{n} \cdot \dfrac{1}{1 + 1} = \dfrac{1}{2n}$. Donc $\displaystyle\sup_{x \geqslant 0} |f_n(x)| \geqslant \frac{1}{2n}$, terme général d'une série divergente.

**2.** Chaque $f_n$ est continue. Pour tout $a > 0$, $\displaystyle\sum f_n$ converge normalement, donc uniformément, sur $[a, +\infty[$ : $f$ y est continue. Donc $f$ est continue sur $]0, +\infty[$. Comme les $f_n$ sont impaires, $f$ est impaire, et elle est continue aussi sur $]-\infty, 0[$. Ainsi $f$ est continue sur $\R^*$.

**3.** Pour $x > 0$, on additionne les majorations de 1.a :

$$0 \leqslant f(x) \leqslant \frac{1}{x^3}\sum_{n=1}^{+\infty} \frac{1}{n^4} \xrightarrow[x \to +\infty]{} 0.$$

Donc $\displaystyle\lim_{x \to +\infty} f(x) = 0$.
""",
    54: r"""
**1.** La suite nulle appartient à $E$. Si $u$ et $v$ convergent vers $0$ et si $\lambda \in \R$, alors $u + \lambda v$ converge vers $0$. Donc $E$ est un sous-espace vectoriel.

**2.a.** Une suite convergente est bornée, donc $\|u\|$ est un réel positif.

- Si $\|u\| = 0$, tous les $u_n$ sont nuls, donc $u = 0$.
- Pour $\lambda \in \R$, $\|\lambda u\| = \displaystyle\sup_{n \in \N} |\lambda||u_n| = |\lambda|\|u\|$.
- Pour tout $n \in \N$, $|u_n + v_n| \leqslant |u_n| + |v_n| \leqslant \|u\| + \|v\|$, donc $\|u + v\| \leqslant \|u\| + \|v\|$.

Donc $\| \cdot \|$ est une norme sur $E$.

**2.b.** Pour tout $n \in \N$, $\left| \dfrac{u_n}{2^{n+1}} \right| \leqslant \dfrac{\|u\|}{2^{n+1}}$, terme général d'une série géométrique convergente. La série converge absolument, donc converge.

**2.c.** $f$ est linéaire, par linéarité de la somme d'une série convergente. Pour tout $u \in E$,

$$|f(u)| \leqslant \sum_{n=0}^{+\infty} \frac{|u_n|}{2^{n+1}} \leqslant \|u\|\sum_{n=0}^{+\infty} \frac{1}{2^{n+1}} = \|u\|.$$

Une application linéaire qui vérifie $|f(u)| \leqslant \|u\|$ est continue. Donc $f$ est continue sur $E$.
""",
    55: r"""
**1.a.** La suite nulle appartient à $E$. Soient $u, v \in E$ et $\lambda \in \C$. On pose $w = u + \lambda v$. Pour tout $n$, en combinant les deux relations, $w_{n+2} = 2aw_{n+1} + 4(ia - 1)w_n$. Donc $w \in E$, et $E$ est un sous-espace vectoriel.

**1.b.** L'application $\Theta : u \in E \mapsto (u_0, u_1) \in \C^2$ est linéaire. Elle est bijective, car une suite de $E$ est déterminée de façon unique par $u_0$ et $u_1$, que l'on peut choisir librement. C'est un isomorphisme, donc $\dim E = 2$.

**2.** L'équation caractéristique est $r^2 - 2ar - 4(ia - 1) = 0$. Son discriminant réduit est

$$a^2 + 4(ia - 1) = a^2 + 4ia - 4 = (a + 2i)^2.$$

Les racines sont donc $a + (a + 2i) = 2(a + i)$ et $a - (a + 2i) = -2i$.

**Si $a \neq -2i$**, les racines sont distinctes, et $u_n = \alpha\big( 2(a + i) \big)^n + \beta(-2i)^n$. Les conditions $\alpha + \beta = 1$ et $2(a + i)\alpha - 2i\beta = 1$ donnent $\alpha(2a + 4i) = 1 + 2i$. Donc

$$u_n = \frac{1 + 2i}{2a + 4i}\big( 2(a + i) \big)^n + \frac{2a + 2i - 1}{2a + 4i}(-2i)^n.$$

Pour $a = -i$, la première racine est nulle, et la formule reste vraie avec la convention $0^0 = 1$.

**Si $a = -2i$**, $-2i$ est racine double, et $u_n = (\alpha + \beta n)(-2i)^n$. Les conditions donnent $\alpha = 1$ et $(1 + \beta)(-2i) = 1$, soit $\beta = \dfrac{i}{2} - 1$. Donc

$$u_n = \left( 1 + \left( \frac{i}{2} - 1 \right)n \right)(-2i)^n.$$
""",
    56: r"""
**1.** $f$ est de classe $\mathcal{C}^2$ sur l'ouvert $\R^2$, donc ses extrema locaux sont des points critiques.

$$\begin{cases} 6x^2 + 6y = 0 \\ 6x - 6y = 0 \end{cases} \iff \begin{cases} y = x \\ x^2 + x = 0. \end{cases}$$

Les points critiques sont $(0, 0)$ et $(-1, -1)$. La matrice hessienne est $H(x, y) = \begin{pmatrix} 12x & 6 \\ 6 & -6 \end{pmatrix}$.

- **En $(0, 0)$**, $\det H = -36 < 0$ : c'est un point col, pas un extremum.
- **En $(-1, -1)$**, $\det H = 72 - 36 = 36 > 0$ et $\operatorname{tr} H = -18 < 0$ : $f$ a un maximum local, de valeur $f(-1, -1) = 3$.

Le seul extremum local de $f$ est un maximum, $3$, atteint en $(-1, -1)$.

**2.** Non. $f(x, 0) = 2x^3 + 2$ tend vers $+\infty$ en $+\infty$ et vers $-\infty$ en $-\infty$.

**3.** $K$ est fermé et borné dans $\R^2$, donc compact, et $f$ est continue : $f$ a un maximum global sur $K$.

$f$ n'a pas de point critique dans l'ouvert $]0, 1[^2$. Le maximum est donc atteint sur le bord de $K$.

- $f(0, y) = 2 - 3y^2 \leqslant 2$.
- $f(x, 0) = 2x^3 + 2 \leqslant 4$.
- $f(1, y) = 4 + 6y - 3y^2$ est croissante sur $[0, 1]$, de maximum $f(1, 1) = 7$.
- $f(x, 1) = 2x^3 + 6x - 1$ est croissante sur $[0, 1]$, de maximum $f(1, 1) = 7$.

Le maximum global de $f$ sur $K$ est $7$, atteint en $(1, 1)$.
""",
    57: r"""
**1.a.** $\forall \varepsilon > 0$, $\exists \eta > 0$, $\forall (x, y) \in \R^2$, $\|(x, y)\| \leqslant \eta \implies |f(x, y) - f(0, 0)| \leqslant \varepsilon$, où $\| \cdot \|$ est une norme quelconque de $\R^2$.

**1.b.** $f$ est différentiable en $(0, 0)$ s'il existe une application linéaire $L : \R^2 \to \R$ telle que, au voisinage de $(0, 0)$,

$$f(h, k) = f(0, 0) + L(h, k) + o(\|(h, k)\|).$$

**2.a.** Sur $\R^2 \setminus \{(0, 0)\}$, $f$ est continue par opérations. Comme $|x^2 - y^2| \leqslant x^2 + y^2$, $|f(x, y)| \leqslant |xy| \to 0$ quand $(x, y) \to (0, 0)$. Donc $f$ est continue sur $\R^2$.

**2.b.** Sur l'ouvert $\R^2 \setminus \{(0, 0)\}$, $f$ est de classe $\mathcal{C}^1$ par opérations, et

$$\frac{\partial f}{\partial x}(x, y) = \frac{y(x^4 + 4x^2y^2 - y^4)}{(x^2 + y^2)^2}, \qquad \frac{\partial f}{\partial y}(x, y) = \frac{x(x^4 - 4x^2y^2 - y^4)}{(x^2 + y^2)^2}.$$

**En $(0, 0)$.** $f(t, 0) = f(0, t) = 0$, donc les dérivées partielles existent et sont nulles.

**Continuité en $(0, 0)$.** On a $x^4 + 4x^2y^2 + y^4 \leqslant 2(x^2 + y^2)^2$. Donc, pour $(x, y) \neq (0, 0)$,

$$\left| \frac{\partial f}{\partial x}(x, y) \right| \leqslant 2|y|, \qquad \left| \frac{\partial f}{\partial y}(x, y) \right| \leqslant 2|x|.$$

Ces majorants tendent vers $0$. Les dérivées partielles sont donc continues sur $\R^2$, et $f$ est de classe $\mathcal{C}^1$ sur $\R^2$.
""",
    58: r"""
**1.** $f$ est différentiable en $a$ s'il existe une application linéaire $L : E \to F$ telle que, au voisinage de $0_E$,

$$f(a + h) = f(a) + L(h) + o(\|h\|).$$

L'application $L$ est alors unique : c'est la différentielle de $f$ en $a$, notée $\mathrm{d}f(a)$.

**2.a.** On écrit $x = \displaystyle\sum_{i=1}^{n} x_i e_i$ et $y = \displaystyle\sum_{j=1}^{n} y_j e_j$. Par bilinéarité,

$$|B(x, y)| = \left| \sum_{i=1}^{n}\sum_{j=1}^{n} x_i y_j B(e_i, e_j) \right| \leqslant \left( \sum_{i=1}^{n}\sum_{j=1}^{n} |B(e_i, e_j)| \right)\|x\|_\infty\|y\|_\infty.$$

On prend $C = \displaystyle\sum_{i=1}^{n}\sum_{j=1}^{n} |B(e_i, e_j)|$.

**2.b.** Soit $(u_0, v_0) \in E \times E$. Pour $(h, k) \in E \times E$, on développe :

$$B(u_0 + h, v_0 + k) = B(u_0, v_0) + \big( B(u_0, k) + B(h, v_0) \big) + B(h, k).$$

- L'application $L : (h, k) \mapsto B(u_0, k) + B(h, v_0)$ est linéaire.
- D'après 2.a, $|B(h, k)| \leqslant C\|h\|_\infty\|k\|_\infty \leqslant C\|(h, k)\|^2$, donc $B(h, k) = o(\|(h, k)\|)$.

Donc $B$ est différentiable en $(u_0, v_0)$, et

$$\mathrm{d}B(u_0, v_0) : (h, k) \longmapsto B(u_0, k) + B(h, v_0).$$
""",
    59: r"""
**1.a.** $f$ est linéaire, et si $\deg P \leqslant n$, $\deg f(P) \leqslant n$ : $f$ est un endomorphisme de $E$. Si $P \in \operatorname{Ker} f$, $P = P'$. Si $P$ n'était pas nul, on aurait $\deg P' < \deg P$, ce qui est contradictoire. Donc $\operatorname{Ker} f = \{0\}$. Comme $E$ est de dimension finie, $f$ est bijectif.

**1.b.** Dans la base $(1, X, \dots, X^n)$, $f(X^k) = X^k - kX^{k-1}$. La matrice de $f$ est triangulaire supérieure, avec des $1$ sur la diagonale. Son déterminant vaut $1$, donc $f$ est bijectif.

**2.** On cherche $P$ tel que $P - P' = Q$. En dérivant, $P^{(k)} - P^{(k+1)} = Q^{(k)}$ pour tout $k \in \N$. On additionne pour $k$ de $0$ à $n$ : la somme est télescopique, et $P^{(n+1)} = 0$ car $\deg P \leqslant n$. Donc

$$P = \sum_{k=0}^{n} Q^{(k)}.$$

Comme $f$ est bijectif, l'équation a une unique solution, et c'est donc ce polynôme.

**3.** Non. D'après la matrice triangulaire de 1.b, $1$ est la seule valeur propre de $f$. Si $f$ était diagonalisable, on aurait $f = \operatorname{Id}$. Or $f(X) = X - 1 \neq X$.
""",
    60: r"""
**1.** Soit $M = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$. Alors $AM = \begin{pmatrix} a + 2c & b + 2d \\ 2(a + 2c) & 2(b + 2d) \end{pmatrix}$. Donc $M \in \operatorname{Ker} f$ si et seulement si $a = -2c$ et $b = -2d$, soit

$$M = c\begin{pmatrix} -2 & 0 \\ 1 & 0 \end{pmatrix} + d\begin{pmatrix} 0 & -2 \\ 0 & 1 \end{pmatrix}.$$

Ces deux matrices ne sont pas colinéaires : elles forment une base de $\operatorname{Ker} f$.

**2.** Non. $f$ est un endomorphisme d'un espace de dimension finie, et il n'est pas injectif. Il n'est donc pas surjectif.

**3.** D'après le théorème du rang, $\dim \operatorname{Im} f = 4 - 2 = 2$. Les matrices

$$f(E_{1,1}) = \begin{pmatrix} 1 & 0 \\ 2 & 0 \end{pmatrix}, \qquad f(E_{1,2}) = \begin{pmatrix} 0 & 1 \\ 0 & 2 \end{pmatrix}$$

sont dans $\operatorname{Im} f$ et ne sont pas colinéaires. Elles forment une base de $\operatorname{Im} f$.

**4.** Oui. On calcule $A^2 = 5A$. Soit $M \in \operatorname{Ker} f \cap \operatorname{Im} f$. Il existe $N$ tel que $M = AN$, et $0 = AM = A^2N = 5AN = 5M$. Donc $M = 0$, et la somme est directe. Comme $\dim \operatorname{Ker} f + \dim \operatorname{Im} f = 4 = \dim \mathcal{M}_2(\R)$, $\mathcal{M}_2(\R) = \operatorname{Ker} f \oplus \operatorname{Im} f$.
""",
    61: r"""
**1.** $\|A\| \geqslant 0$. Soient $A, B \in \mathcal{M}_n(\C)$ et $\lambda \in \C$.

- Si $\|A\| = 0$, tous les coefficients de $A$ sont nuls, donc $A = 0$.
- $\|\lambda A\| = \displaystyle\max_{i,j} |\lambda||a_{i,j}| = |\lambda|\|A\|$.
- Pour tous $i, j$, $|a_{i,j} + b_{i,j}| \leqslant |a_{i,j}| + |b_{i,j}| \leqslant \|A\| + \|B\|$, donc $\|A + B\| \leqslant \|A\| + \|B\|$.

**2.** Le coefficient d'indice $(i, j)$ de $AB$ est $c_{i,j} = \displaystyle\sum_{k=1}^{n} a_{i,k}b_{k,j}$. Donc

$$|c_{i,j}| \leqslant \sum_{k=1}^{n} |a_{i,k}||b_{k,j}| \leqslant n\|A\|\|B\|, \qquad \text{d'où} \qquad \|AB\| \leqslant n\|A\|\|B\|.$$

**Puissances.** On raisonne par récurrence sur $p$. Pour $p = 1$, c'est une égalité. Si $\|A^p\| \leqslant n^{p-1}\|A\|^p$, alors $\|A^{p+1}\| \leqslant n\|A^p\|\|A\| \leqslant n^p\|A\|^{p+1}$.

**3.** Pour $p \geqslant 1$,

$$\left\| \frac{A^p}{p!} \right\| \leqslant \frac{n^{p-1}\|A\|^p}{p!} \leqslant \frac{(n\|A\|)^p}{p!}.$$

C'est le terme général de la série exponentielle, qui converge. Donc $\displaystyle\sum \frac{A^p}{p!}$ est absolument convergente. Comme $\mathcal{M}_n(\C)$ est de dimension finie, elle est convergente.
""",
    62: r"""
**1.** L'hypothèse s'écrit $f \circ (f - \operatorname{Id}) = (f - \operatorname{Id}) \circ f = 2\operatorname{Id}$. Donc $f$ est bijectif, et $f^{-1} = \dfrac{1}{2}(f - \operatorname{Id})$.

**2.a.** $X^2 - X - 2 = (X + 1)(X - 2)$. Les polynômes $X + 1$ et $X - 2$ sont premiers entre eux. D'après le lemme des noyaux,

$$\operatorname{Ker}(f + \operatorname{Id}) \oplus \operatorname{Ker}(f - 2\operatorname{Id}) = \operatorname{Ker}(f^2 - f - 2\operatorname{Id}) = E.$$

**2.b. La somme est directe.** Si $x \in \operatorname{Ker}(f + \operatorname{Id}) \cap \operatorname{Ker}(f - 2\operatorname{Id})$, $f(x) = -x$ et $f(x) = 2x$, donc $3x = 0$ et $x = 0$.

**La somme est égale à $E$.** Pour tout $x \in E$,

$$x = \frac{1}{3}(f + \operatorname{Id})(x) - \frac{1}{3}(f - 2\operatorname{Id})(x).$$

Or $(f - 2\operatorname{Id}) \circ (f + \operatorname{Id}) = (f + \operatorname{Id}) \circ (f - 2\operatorname{Id}) = 0$. Le premier vecteur est donc dans $\operatorname{Ker}(f - 2\operatorname{Id})$, et le second dans $\operatorname{Ker}(f + \operatorname{Id})$.

**3.** $(f - 2\operatorname{Id}) \circ (f + \operatorname{Id}) = 0$, donc $\operatorname{Im}(f + \operatorname{Id}) \subset \operatorname{Ker}(f - 2\operatorname{Id})$. D'après le théorème du rang, puis la question 2,

$$\dim \operatorname{Im}(f + \operatorname{Id}) = \dim E - \dim \operatorname{Ker}(f + \operatorname{Id}) = \dim \operatorname{Ker}(f - 2\operatorname{Id}).$$

Une inclusion et l'égalité des dimensions donnent l'égalité.
""",
    63: r"""
**1.** On prend la rotation d'angle $\dfrac{\pi}{2}$ : $u(x_1, x_2) = (-x_2, x_1)$. Elle n'est pas nulle, et $(u(x) | x) = -x_2x_1 + x_1x_2 = 0$.

**2. i ⟹ ii.** Pour $(x, y) \in E^2$, comme $(u^*)^* = u$,

$$(u(x) | u(y)) = (x | u^* \circ u(y)) = (x | u \circ u^*(y)) = (u^*(x) | u^*(y)).$$

**ii ⟹ iii.** On prend $y = x$ : $\|u(x)\|^2 = \|u^*(x)\|^2$.

**iii ⟹ i.** On pose $w = u^* \circ u - u \circ u^*$. C'est un endomorphisme autoadjoint, car $(u^* \circ u)^* = u^* \circ u$ et $(u \circ u^*)^* = u \circ u^*$. Pour tout $x \in E$,

$$(w(x) | x) = (u^* \circ u(x) | x) - (u \circ u^*(x) | x) = \|u(x)\|^2 - \|u^*(x)\|^2 = 0.$$

On applique cette égalité à $x + y$ :

$$0 = (w(x + y) | x + y) = (w(x) | y) + (w(y) | x) = 2(w(x) | y),$$

car $w$ est autoadjoint. Donc $w(x)$ est orthogonal à tout $y \in E$, et $w(x) = 0$ pour tout $x$. Ainsi $w = 0$, c'est-à-dire $u^* \circ u = u \circ u^*$.
""",
    64: r"""
**1.** On a toujours $\operatorname{Im} f^2 \subset \operatorname{Im} f$. On suppose $E = \operatorname{Im} f \oplus \operatorname{Ker} f$. Soit $y = f(x) \in \operatorname{Im} f$. On écrit $x = f(z) + k$, avec $k \in \operatorname{Ker} f$. Alors $y = f^2(z) + f(k) = f^2(z) \in \operatorname{Im} f^2$. Donc $\operatorname{Im} f = \operatorname{Im} f^2$.

**2.a.** On a toujours $\operatorname{Im} f^2 \subset \operatorname{Im} f$ et $\operatorname{Ker} f \subset \operatorname{Ker} f^2$. L'égalité des images équivaut donc à $\operatorname{rg} f = \operatorname{rg} f^2$, et celle des noyaux à $\dim \operatorname{Ker} f = \dim \operatorname{Ker} f^2$. D'après le théorème du rang, $\operatorname{rg} f = n - \dim \operatorname{Ker} f$ et $\operatorname{rg} f^2 = n - \dim \operatorname{Ker} f^2$ : ces deux conditions sont équivalentes.

**2.b.** On suppose $\operatorname{Im} f = \operatorname{Im} f^2$. D'après 2.a, $\operatorname{Ker} f = \operatorname{Ker} f^2$. Soit $x \in \operatorname{Im} f \cap \operatorname{Ker} f$. On écrit $x = f(z)$. Alors $f^2(z) = f(x) = 0$, donc $z \in \operatorname{Ker} f^2 = \operatorname{Ker} f$ et $x = f(z) = 0$. La somme est directe, et $\dim \operatorname{Im} f + \dim \operatorname{Ker} f = n$. Donc $E = \operatorname{Im} f \oplus \operatorname{Ker} f$.

**3.** La démonstration de la question 1 n'utilise pas la dimension : la propriété 1 reste vraie.

Les autres sont fausses en général. On prend $E = \R[X]$.

- **Avec $f : P \mapsto P'$**, $\operatorname{Im} f = \operatorname{Im} f^2 = E$. Mais $\operatorname{Ker} f = \R_0[X]$ et $\operatorname{Ker} f^2 = \R_1[X]$ sont différents, et $\operatorname{Im} f \cap \operatorname{Ker} f = \R_0[X] \neq \{0\}$. L'implication « $\Longrightarrow$ » de 2.a et la propriété 2.b sont fausses.
- **Avec $f : P \mapsto XP$**, $\operatorname{Ker} f = \operatorname{Ker} f^2 = \{0\}$. Mais $X \in \operatorname{Im} f$ et $X \notin \operatorname{Im} f^2$. L'implication « $\Longleftarrow$ » de 2.a est fausse.
""",
    65: r"""
**1.** On écrit $P = \displaystyle\sum_{i=0}^{p} a_i X^i$ et $Q = \displaystyle\sum_{j=0}^{q} b_j X^j$. Alors $PQ = \displaystyle\sum_{i=0}^{p}\sum_{j=0}^{q} a_i b_j X^{i+j}$. Comme $u^{i+j} = u^i \circ u^j$ et que les $u^i$ sont linéaires,

$$(PQ)(u) = \sum_{i=0}^{p}\sum_{j=0}^{q} a_i b_j\,u^i \circ u^j = \left( \sum_{i=0}^{p} a_i u^i \right) \circ \left( \sum_{j=0}^{q} b_j u^j \right) = P(u) \circ Q(u).$$

**2.a.** Comme $PQ = QP$, la question 1 donne $P(u) \circ Q(u) = (PQ)(u) = (QP)(u) = Q(u) \circ P(u)$.

**2.b.** Si $P(u) = 0$, alors $(PQ)(u) = Q(u) \circ P(u) = Q(u) \circ 0 = 0$.

**3.** $\operatorname{tr} A = 1$ et $\det A = -2 + 2 = 0$. Donc $\chi_A = X^2 - X = X(X - 1)$. D'après le théorème de Cayley-Hamilton, $\chi_A$ annule $A$.

Or $R(0) = 0$ et $R(1) = 1 + 2 + 1 - 4 = 0$. Donc $X(X - 1)$ divise $R$. Plus précisément, $R = X(X - 1)(X^2 + 3X + 4)$. D'après 2.b, $R$ est un polynôme annulateur de $A$.
""",
    66: r"""
**1. Sens direct.** Soit $A \in S_n^+(\R)$, $\lambda$ une valeur propre de $A$ et $X \neq 0$ un vecteur propre associé. Alors $0 \leqslant X^T A X = \lambda X^T X = \lambda\|X\|^2$. Comme $\|X\|^2 > 0$, $\lambda \geqslant 0$.

**Réciproque.** On suppose $\operatorname{sp}(A) \subset [0, +\infty[$. D'après le théorème spectral, il existe une base orthonormée $(X_1, \dots, X_n)$ de vecteurs propres, associés aux valeurs propres $\lambda_1, \dots, \lambda_n$. Pour $X = \displaystyle\sum_{i=1}^{n} x_i X_i$,

$$X^T A X = \sum_{i=1}^{n} \lambda_i x_i^2 \geqslant 0.$$

Donc $A \in S_n^+(\R)$.

**2.** Soit $A \in S_n(\R)$. $A^2$ est symétrique, car $(A^2)^T = (A^T)^2 = A^2$. Pour toute colonne $X$, $X^T A^2 X = X^T A^T A X = \|AX\|^2 \geqslant 0$. Donc $A^2 \in S_n^+(\R)$.

**3.** D'après le théorème spectral, il existe $P \in O_n(\R)$ telle que $A = PDP^T$, avec $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. D'après la question 1, les $\lambda_i$ sont positifs. On pose

$$\Delta = \operatorname{diag}\left( \sqrt{\lambda_1}, \dots, \sqrt{\lambda_n} \right), \qquad B = P\Delta P^T.$$

Alors $B$ est symétrique, et ses valeurs propres $\sqrt{\lambda_i}$ sont positives. D'après la question 1, $B \in S_n^+(\R)$. Enfin, $B^2 = P\Delta P^T P\Delta P^T = P\Delta^2P^T = A$.
""",
    67: r"""
**Polynôme caractéristique.** On développe :

$$\chi_M = \begin{vmatrix} X & -a & -c \\ -b & X & -c \\ -b & a & X \end{vmatrix} = X(X^2 + ac) + a(-bX - bc) - c(-ab + bX) = X\big( X^2 - \delta \big),$$

avec $\delta = ab + bc - ac$.

**Si $\delta > 0$.** $\chi_M$ a trois racines réelles distinctes, $0$, $\sqrt{\delta}$ et $-\sqrt{\delta}$. $M$ est diagonalisable dans $\mathcal{M}_3(\R)$, donc aussi dans $\mathcal{M}_3(\C)$.

**Si $\delta < 0$.** $\chi_M$ n'est pas scindé sur $\R$ : $M$ n'est pas diagonalisable dans $\mathcal{M}_3(\R)$. Il a trois racines distinctes dans $\C$ : $M$ est diagonalisable dans $\mathcal{M}_3(\C)$.

**Si $\delta = 0$.** $\chi_M = X^3$ : la seule valeur propre est $0$. Si $M$ est diagonalisable, elle est semblable à la matrice nulle, donc $M = 0$. Ainsi, dans $\mathcal{M}_3(\R)$ comme dans $\mathcal{M}_3(\C)$, $M$ est diagonalisable si et seulement si $a = b = c = 0$.

**Conclusion.**

- $M$ est diagonalisable dans $\mathcal{M}_3(\R)$ si et seulement si $ab + bc - ac > 0$ ou $a = b = c = 0$.
- $M$ est diagonalisable dans $\mathcal{M}_3(\C)$ si et seulement si $ab + bc - ac \neq 0$ ou $a = b = c = 0$.
""",
    68: r"""
**1.a.** $A$ est une matrice symétrique réelle. D'après le théorème spectral, elle est diagonalisable.

**1.b.** Les trois colonnes de $A$ sont colinéaires et non nulles, donc $\operatorname{rg} A = 1$. Alors $\det A = 0$, et tous les mineurs d'ordre $2$ sont nuls. Donc

$$\chi_A = X^3 - (\operatorname{tr} A)X^2 + 0 \cdot X - \det A = X^3 - 3X^2 = X^2(X - 3).$$

Les valeurs propres sont $0$, double, et $3$, simple. D'après le théorème du rang, $\dim \operatorname{Ker} A = 3 - 1 = 2$. Le sous-espace propre associé à $3$ est de dimension $1$. La somme des dimensions est $3$, donc $A$ est diagonalisable.

**1.c.** On calcule $A^2 = 3A$. Le polynôme $X^2 - 3X = X(X - 3)$ annule $A$. Il est scindé à racines simples, donc $A$ est diagonalisable.

**2. Pour la valeur propre $3$.** Les colonnes de $A$ sont dans $\operatorname{Im} A = E_3(A)$, qui est dirigé par $(1, -1, 1)$.

**Pour la valeur propre $0$.** $\operatorname{Ker} A$ est le plan d'équation $x - y + z = 0$, orthogonal à $(1, -1, 1)$. On en choisit une base orthogonale : $(1, 1, 0)$ et $(-1, 1, 2)$.

On norme ces vecteurs. Dans la base orthonormée

$$\left( \frac{1}{\sqrt{3}}(1, -1, 1), \ \frac{1}{\sqrt{2}}(1, 1, 0), \ \frac{1}{\sqrt{6}}(-1, 1, 2) \right),$$

la matrice de $f$ est $\operatorname{diag}(3, 0, 0)$.
""",
    69: r"""
**1.** On calcule $\det A = -a(0 - a) + (a - 0) = a^2 + a = a(a + 1)$.

- Si $a \notin \{0, -1\}$, $A$ est inversible, et $\operatorname{rg} A = 3$.
- Si $a = 0$, $A = \begin{pmatrix} 0 & 0 & 1 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix}$, dont les deux dernières colonnes ne sont pas colinéaires : $\operatorname{rg} A = 2$.
- Si $a = -1$, $A = \begin{pmatrix} 0 & -1 & 1 \\ -1 & 0 & 1 \\ -1 & 1 & 0 \end{pmatrix}$, dont les deux premières colonnes ne sont pas colinéaires : $\operatorname{rg} A = 2$.

**2.** La somme des coefficients de chaque ligne est $a + 1$, donc $a + 1$ est valeur propre. On calcule

$$\chi_A = X^3 - (a^2 + a + 1)X - a(a + 1) = (X - a - 1)(X + 1)(X + a).$$

Les valeurs propres sont $a + 1$, $-1$ et $-a$.

**Si elles sont distinctes**, c'est-à-dire si $a \notin \left\{ -2, -\dfrac{1}{2}, 1 \right\}$, $A$ est diagonalisable.

**Si $a = 1$**, $A$ est symétrique réelle, donc diagonalisable.

**Si $a = -2$**, $-1$ est valeur propre double. La matrice $A + \mathrm{I}_3 = \begin{pmatrix} 1 & -2 & 1 \\ -2 & 1 & 1 \\ -2 & 1 & 1 \end{pmatrix}$ est de rang $2$, donc le sous-espace propre est de dimension $1 < 2$ : $A$ n'est pas diagonalisable.

**Si $a = -\dfrac{1}{2}$**, $\dfrac{1}{2}$ est valeur propre double. La matrice $A - \dfrac{1}{2}\mathrm{I}_3 = \begin{pmatrix} -\frac{1}{2} & -\frac{1}{2} & 1 \\ -\frac{1}{2} & -\frac{1}{2} & 1 \\ -\frac{1}{2} & 1 & -\frac{1}{2} \end{pmatrix}$ est de rang $2$ : $A$ n'est pas diagonalisable.

**Conclusion.** $A$ est diagonalisable si et seulement si $a \notin \left\{ -2, -\dfrac{1}{2} \right\}$.
""",
    70: r"""
**1.** $\chi_A = X^3 - 1$. Ses racines sont $1$, $j = e^{2i\pi/3}$ et $j^2$. Ces trois valeurs propres sont distinctes, donc $A$ est diagonalisable dans $\mathcal{M}_3(\C)$.

**Vecteurs propres.** Pour $\lambda \in \{1, j, j^2\}$ et $V = (x, y, z)$, $AV = \lambda V$ s'écrit $z = \lambda x$, $x = \lambda y$, $y = \lambda z$. Comme $\lambda^3 = 1$, cela équivaut à $z = \lambda x$ et $y = \lambda^2x$. Le sous-espace propre est la droite dirigée par $V_\lambda = (1, \lambda^2, \lambda)$ :

$$V_1 = (1, 1, 1), \qquad V_j = (1, j^2, j), \qquad V_{j^2} = (1, j, j^2).$$

**2.** Si $AV_\lambda = \lambda V_\lambda$, alors $A^2V_\lambda = \lambda^2V_\lambda$, donc

$$BV_\lambda = (a + b\lambda + c\lambda^2)V_\lambda.$$

$(V_1, V_j, V_{j^2})$ est donc une base de vecteurs propres de $B$ : $B$ est diagonalisable. Ses valeurs propres sont

$$\mu_1 = a + b + c, \qquad \mu_j = a + bj + cj^2, \qquad \mu_{j^2} = a + bj^2 + cj.$$

Si elles sont distinctes, les sous-espaces propres sont les droites dirigées par $V_1$, $V_j$ et $V_{j^2}$. Si certaines sont égales, le sous-espace propre est engendré par les vecteurs correspondants. Par exemple, si $b = c = 0$, $B = a\mathrm{I}_3$ et le seul sous-espace propre est $\C^3$.
""",
    71: r"""
**1.** $D$ est la droite dirigée par $d = (1, 2, 3)$. Comme $1 + 2 + 3 = 6 \neq 0$, $d \notin P$, donc $P \cap D = \{0\}$. De plus, $\dim P + \dim D = 2 + 1 = 3$. Donc $\R^3 = P \oplus D$.

**2.** On écrit $u = p(u) + \lambda d$, avec $p(u) \in P$. On applique la forme linéaire $(x, y, z) \mapsto x + y + z$ : $x + y + z = 6\lambda$. Donc

$$p(u) = u - \frac{x + y + z}{6}(1, 2, 3) = \left( \frac{5x - y - z}{6}, \ \frac{-x + 2y - z}{3}, \ \frac{-x - y + z}{2} \right).$$

La matrice de $p$ dans la base canonique est

$$\frac{1}{6}\begin{pmatrix} 5 & -1 & -1 \\ -2 & 4 & -2 \\ -3 & -3 & 3 \end{pmatrix}.$$

**3.** On réunit une base de $P$, dont les vecteurs sont invariants par $p$, et une base de $D$, dont les vecteurs sont envoyés sur $0$. Dans la base $\big( (1, -1, 0), (1, 0, -1), (1, 2, 3) \big)$, la matrice de $p$ est $\operatorname{diag}(1, 1, 0)$.
""",
    72: r"""
**1.** $\operatorname{Im} f = \operatorname{Vect}(f(e_1), \dots, f(e_n)) = \operatorname{Vect}(v)$. Donc $\operatorname{rg} f = 0$ si $v = 0$, et $\operatorname{rg} f = 1$ si $v \neq 0$.

**2. Si $v = 0$**, $f = 0$ est diagonalisable.

**Si $v \neq 0$**, $\dim \operatorname{Ker} f = n - 1$, donc $0$ est valeur propre, et sa multiplicité est au moins $n - 1$. On écrit $v = \displaystyle\sum_{i=1}^{n} v_i e_i$ et $s = \displaystyle\sum_{i=1}^{n} v_i$. Alors

$$f(v) = \sum_{i=1}^{n} v_i f(e_i) = s\,v.$$

- **Si $s \neq 0$**, $v$ est un vecteur propre associé à la valeur propre non nulle $s$. La somme des dimensions des sous-espaces propres est au moins $(n - 1) + 1 = n$ : $f$ est diagonalisable.
- **Si $s = 0$**, on a $\operatorname{tr} f = s = 0$. La somme des $n$ valeurs propres, dont $n - 1$ au moins sont nulles, est nulle : $0$ est la seule valeur propre. Si $f$ était diagonalisable, on aurait $f = 0$, ce qui est faux. $f$ n'est pas diagonalisable.

**Conclusion.** $f$ est diagonalisable si et seulement si $v = 0$ ou $f(v) \neq 0$, c'est-à-dire si la somme des coordonnées de $v$ dans $e$ n'est pas nulle.
""",
    73: r"""
**1.** $\chi_A = X^2 - X - 6 = (X - 3)(X + 2)$. Les valeurs propres sont $3$ et $-2$.

- $AV = 3V$ équivaut à $-x + y = 0$ : $E_3(A) = \operatorname{Vect}\big( (1, 1) \big)$.
- $AV = -2V$ équivaut à $4x + y = 0$ : $E_{-2}(A) = \operatorname{Vect}\big( (1, -4) \big)$.

**2.** On pose $D = \begin{pmatrix} 3 & 0 \\ 0 & -2 \end{pmatrix}$ et $N = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$. Alors $DN = \begin{pmatrix} 3a & 3b \\ -2c & -2d \end{pmatrix}$ et $ND = \begin{pmatrix} 3a & -2b \\ 3c & -2d \end{pmatrix}$. Donc $DN = ND$ si et seulement si $b = c = 0$ : les matrices qui commutent avec $D$ sont les matrices diagonales.

**Commutant de $A$.** D'après la question 1, $A = PDP^{-1}$, avec $P = \begin{pmatrix} 1 & 1 \\ 1 & -4 \end{pmatrix}$. Pour $M \in \mathcal{M}_2(\R)$, on pose $N = P^{-1}MP$. Alors

$$AM = MA \iff DN = ND \iff N \text{ est diagonale}.$$

L'ensemble $C(A)$ des matrices qui commutent avec $A$ est donc l'image de l'espace des matrices diagonales par l'isomorphisme $N \mapsto PNP^{-1}$ : il est de dimension $2$. Il contient $\mathrm{I}_2$ et $A$, qui ne sont pas colinéaires. Donc $C(A) = \operatorname{Vect}(\mathrm{I}_2, A)$.
""",
    74: r"""
**1.a.** $A$ est symétrique réelle, donc diagonalisable, d'après le théorème spectral.

**1.b.** En développant par rapport à la deuxième ligne, $\chi_A = (X - 1)\big( (X - 1)^2 - 4 \big) = (X - 1)(X - 3)(X + 1)$. Les valeurs propres sont $1$, $3$ et $-1$. On vérifie que

$$A\begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix} = \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix}, \qquad A\begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix} = 3\begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix}, \qquad A\begin{pmatrix} 1 \\ 0 \\ -1 \end{pmatrix} = -\begin{pmatrix} 1 \\ 0 \\ -1 \end{pmatrix}.$$

Ces trois vecteurs, associés à des valeurs propres distinctes, forment une base de vecteurs propres.

**2.** Le système s'écrit $X' = AX$. On note $V_1, V_2, V_3$ les vecteurs propres ci-dessus. Pour $t \in \R$, on écrit $X(t) = u_1(t)V_1 + u_2(t)V_2 + u_3(t)V_3$. Les fonctions $u_i$ sont dérivables, car ce sont des combinaisons linéaires de $x$, $y$ et $z$. Alors

$$X' = AX \iff \begin{cases} u_1' = u_1 \\ u_2' = 3u_2 \\ u_3' = -u_3 \end{cases} \iff \begin{cases} u_1(t) = \alpha e^t \\ u_2(t) = \beta e^{3t} \\ u_3(t) = \gamma e^{-t}. \end{cases}$$

Les solutions sont les fonctions

$$\begin{cases} x(t) = \beta e^{3t} + \gamma e^{-t} \\ y(t) = \alpha e^t \\ z(t) = \beta e^{3t} - \gamma e^{-t} \end{cases} \qquad (\alpha, \beta, \gamma) \in \R^3.$$
""",
    75: r"""
**1.** $\operatorname{tr} A = 2$ et $\det A = -3 + 4 = 1$, donc $\chi_A = X^2 - 2X + 1 = (X - 1)^2$. La seule valeur propre est $1$. Si $A$ était diagonalisable, on aurait $A = \mathrm{I}_2$, ce qui est faux.

**2.** $A - \mathrm{I}_2 = \begin{pmatrix} -2 & -4 \\ 1 & 2 \end{pmatrix}$. Son noyau est la droite d'équation $x + 2y = 0$. On prend $v_1 = (2, -1)$.

On cherche $v_2$ tel que $(f - \operatorname{Id})(v_2) = v_1$ : $v_2 = (-1, 0)$ convient. Les vecteurs $v_1$ et $v_2$ ne sont pas colinéaires, donc $(v_1, v_2)$ est une base de $\R^2$. Comme $f(v_1) = v_1$ et $f(v_2) = v_1 + v_2$, la matrice de $f$ dans cette base est $T = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ : $a = b = c = 1$.

**3.** On écrit $(x(t), y(t)) = u(t)v_1 + w(t)v_2$. Le système équivaut à

$$\begin{cases} u' = u + w \\ w' = w. \end{cases}$$

Donc $w(t) = \beta e^t$. L'équation $u' - u = \beta e^t$ a pour solutions $u(t) = (\alpha + \beta t)e^t$. On revient à $x$ et $y$ :

$$\begin{cases} x(t) = 2u(t) - w(t) = (2\alpha - \beta + 2\beta t)e^t \\ y(t) = -u(t) = -(\alpha + \beta t)e^t \end{cases} \qquad (\alpha, \beta) \in \R^2.$$
""",
    76: r"""
**1.a.** Pour tout $(x, y) \in E^2$, $|(x | y)| \leqslant \|x\|\|y\|$.

**Démonstration.** Si $y = 0$, c'est évident. Si $y \neq 0$, on pose, pour $\lambda \in \R$,

$$T(\lambda) = \|x + \lambda y\|^2 = \lambda^2\|y\|^2 + 2\lambda(x | y) + \|x\|^2 \geqslant 0.$$

C'est un trinôme du second degré qui reste positif. Son discriminant est donc négatif ou nul : $4(x | y)^2 - 4\|x\|^2\|y\|^2 \leqslant 0$.

**1.b.** Il y a égalité si et seulement si $x$ et $y$ sont colinéaires.

- Si $x = 0$ ou $y = 0$, il y a égalité. Si $x = \mu y$, $|(x | y)| = |\mu|\|y\|^2 = \|x\|\|y\|$.
- Réciproquement, on suppose qu'il y a égalité, avec $y \neq 0$. Le discriminant de $T$ est nul, donc $T$ a une racine $\lambda_0$ : $\|x + \lambda_0y\| = 0$, soit $x = -\lambda_0y$.

**2.** On munit $\mathcal{C}([a, b], \R)$ du produit scalaire $(g | h) = \displaystyle\int_a^b g(t)h(t)\,\mathrm{d}t$. Soit $f \in E$. On applique l'inégalité de Cauchy-Schwarz à $\sqrt{f}$ et $\dfrac{1}{\sqrt{f}}$, qui sont continues car $f > 0$ :

$$(b - a)^2 = \left( \int_a^b \sqrt{f(t)} \cdot \frac{1}{\sqrt{f(t)}}\,\mathrm{d}t \right)^2 \leqslant \int_a^b f(t)\,\mathrm{d}t \times \int_a^b \frac{1}{f(t)}\,\mathrm{d}t.$$

L'ensemble est non vide et minoré par $(b - a)^2$ : il a une borne inférieure $m \geqslant (b - a)^2$. Pour $f = 1$, le produit vaut $(b - a)^2$. Donc $m = (b - a)^2$, et c'est même un minimum.
""",
    77: r"""
**1.** Tout élément de $A$ est orthogonal à tout élément de $A^\perp$, donc $A \subset \left( A^\perp \right)^\perp$. Comme $E$ est de dimension finie, $E = A \oplus A^\perp$, et

$$\dim \left( A^\perp \right)^\perp = \dim E - \dim A^\perp = \dim A.$$

L'inclusion et l'égalité des dimensions donnent $\left( A^\perp \right)^\perp = A$.

**2.a. $(F + G)^\perp \subset F^\perp \cap G^\perp$.** $F \subset F + G$ et $G \subset F + G$. Un vecteur orthogonal à $F + G$ est donc orthogonal à $F$ et à $G$.

**$F^\perp \cap G^\perp \subset (F + G)^\perp$.** Soit $x \in F^\perp \cap G^\perp$. Tout élément de $F + G$ s'écrit $f + g$, avec $f \in F$ et $g \in G$, et $(x | f + g) = (x | f) + (x | g) = 0$. Donc $x \in (F + G)^\perp$.

**2.b.** On applique 2.a aux sous-espaces $F^\perp$ et $G^\perp$, puis la question 1 :

$$\left( F^\perp + G^\perp \right)^\perp = \left( F^\perp \right)^\perp \cap \left( G^\perp \right)^\perp = F \cap G.$$

On prend l'orthogonal des deux membres, et on utilise encore la question 1 : $F^\perp + G^\perp = (F \cap G)^\perp$.
""",
    78: r"""
**1.a.** L'identité de polarisation donne, pour $(x, y) \in E^2$, $(x | y) = \dfrac{1}{4}\left( \|x + y\|^2 - \|x - y\|^2 \right)$. Comme $u$ est linéaire et conserve la norme,

$$(u(x) | u(y)) = \frac{1}{4}\left( \|u(x + y)\|^2 - \|u(x - y)\|^2 \right) = \frac{1}{4}\left( \|x + y\|^2 - \|x - y\|^2 \right) = (x | y).$$

**1.b.** Si $u(x) = 0$, $\|x\| = \|u(x)\| = 0$, donc $x = 0$. Ainsi $u$ est injectif. Comme $E$ est de dimension finie, $u$ est bijectif.

**2.** On montre que $\mathcal{O}(E)$ est un sous-groupe de $(GL(E), \circ)$.

- D'après 1.b, $\mathcal{O}(E) \subset GL(E)$, et $\operatorname{Id} \in \mathcal{O}(E)$.
- Si $u, v \in \mathcal{O}(E)$, $\|u \circ v(x)\| = \|v(x)\| = \|x\|$ pour tout $x$. Donc $u \circ v \in \mathcal{O}(E)$.
- Si $u \in \mathcal{O}(E)$, pour tout $x \in E$, $\|x\| = \|u(u^{-1}(x))\| = \|u^{-1}(x)\|$. Donc $u^{-1} \in \mathcal{O}(E)$.

**3. Sens direct.** Si $u \in \mathcal{O}(E)$, la question 1.a donne $(u(e_i) | u(e_j)) = (e_i | e_j) = \delta_{i,j}$. La famille $(u(e_1), \dots, u(e_n))$ est orthonormée, donc libre, et a $n$ éléments : c'est une base orthonormée de $E$.

**Réciproque.** On suppose que $(u(e_1), \dots, u(e_n))$ est une base orthonormée. Pour $x = \displaystyle\sum_{i=1}^{n} x_i e_i$, $u(x) = \displaystyle\sum_{i=1}^{n} x_i u(e_i)$. Les deux bases sont orthonormées, donc

$$\|u(x)\|^2 = \sum_{i=1}^{n} x_i^2 = \|x\|^2.$$

Ainsi $u \in \mathcal{O}(E)$.
""",
    79: r"""
**1.** On montre la contraposée. On suppose $h \neq 0$ : il existe $x_0 \in [a, b]$ tel que $h(x_0) > 0$. Comme $h$ est continue en $x_0$, il existe un segment $[c, d] \subset [a, b]$ contenant $x_0$, avec $c < d$, sur lequel $h \geqslant \dfrac{h(x_0)}{2}$. Comme $h \geqslant 0$,

$$\int_a^b h(x)\,\mathrm{d}x \geqslant \int_c^d h(x)\,\mathrm{d}x \geqslant (d - c)\frac{h(x_0)}{2} > 0.$$

**2.** L'intégrale est bien définie, car $fg$ est continue sur un segment.

- **Symétrie** : $fg = gf$.
- **Bilinéarité** : elle vient de la linéarité de l'intégrale.
- **Positivité** : $(f | f) = \displaystyle\int_a^b f^2(x)\,\mathrm{d}x \geqslant 0$.
- **Caractère défini** : si $(f | f) = 0$, la fonction $f^2$ est continue, positive et d'intégrale nulle. D'après la question 1, $f^2 = 0$, donc $f = 0$.

**3.** On applique l'inégalité de Cauchy-Schwarz sur $[0, 1]$ aux fonctions $x \mapsto \sqrt{x}$ et $x \mapsto e^{-x}$ :

$$\int_0^1 \sqrt{x}\,e^{-x}\,\mathrm{d}x \leqslant \left( \int_0^1 x\,\mathrm{d}x \right)^{1/2}\left( \int_0^1 e^{-2x}\,\mathrm{d}x \right)^{1/2} = \sqrt{\frac{1}{2}}\sqrt{\frac{1 - e^{-2}}{2}} = \frac{\sqrt{1 - e^{-2}}}{2}.$$
""",
    80: r"""
**1.** L'intégrale est bien définie, et l'application est symétrique et bilinéaire, par linéarité de l'intégrale. Pour $f \in E$, $(f | f) = \displaystyle\frac{1}{2\pi}\int_0^{2\pi} f^2(t)\,\mathrm{d}t \geqslant 0$. Si $(f | f) = 0$, $f^2$ est continue, positive et d'intégrale nulle sur $[0, 2\pi]$, donc $f$ est nulle sur $[0, 2\pi]$. Comme $f$ est $2\pi$-périodique, $f = 0$ sur $\R$.

**2.** Pour tout $x$, $u(x) = \sin^2 x = \dfrac{1}{2} - \dfrac{1}{2}\cos(2x)$.

On décompose $u = -\dfrac{1}{2}g + h$, où $h$ est la fonction constante égale à $\dfrac{1}{2}$.

- $-\dfrac{1}{2}g \in F$.
- $h \in F^\perp$, car $(h | f) = \displaystyle\frac{1}{4\pi}\int_0^{2\pi} \cos t\,\mathrm{d}t = 0$ et $(h | g) = \displaystyle\frac{1}{4\pi}\int_0^{2\pi} \cos(2t)\,\mathrm{d}t = 0$.

Le projeté orthogonal de $u$ sur $F$ est donc la fonction $x \mapsto -\dfrac{1}{2}\cos(2x)$.
""",
    81: r"""
**1.** $\begin{pmatrix} a & b \\ -b & a \end{pmatrix} = a\,\mathrm{I}_2 + bK$, avec $K = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$. Donc $\mathcal{F} = \operatorname{Vect}(\mathrm{I}_2, K)$ est un sous-espace vectoriel. Les matrices $\mathrm{I}_2$ et $K$ ne sont pas colinéaires : $(\mathrm{I}_2, K)$ est une base de $\mathcal{F}$.

**2.** Pour $M = \begin{pmatrix} x & y \\ z & t \end{pmatrix}$, $\varphi(\mathrm{I}_2, M) = x + t$ et $\varphi(K, M) = y - z$. Donc $M \in \mathcal{F}^\perp$ si et seulement si $t = -x$ et $z = y$. Une base de $\mathcal{F}^\perp$ est

$$\left( \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}, \ \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} \right).$$

**3.** On décompose $J = \mathrm{I}_2 + \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, avec $\mathrm{I}_2 \in \mathcal{F}$ et $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} \in \mathcal{F}^\perp$. Le projeté orthogonal de $J$ sur $\mathcal{F}^\perp$ est donc $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$.

**4.** La distance de $J$ à $\mathcal{F}$ est la norme de $J - p_{\mathcal{F}}(J)$, c'est-à-dire du projeté de $J$ sur $\mathcal{F}^\perp$ :

$$d(J, \mathcal{F}) = \left\| \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} \right\| = \sqrt{0 + 1 + 1 + 0} = \sqrt{2}.$$
""",
    82: r"""
**1.** L'application est symétrique, car le produit des réels est commutatif, et bilinéaire. Pour $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$, $(A | A) = a^2 + b^2 + c^2 + d^2 \geqslant 0$. Cette somme est nulle si et seulement si $a = b = c = d = 0$, c'est-à-dire $A = 0$. C'est donc un produit scalaire.

**2.** On décompose $A$ :

$$A = \underbrace{\begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}}_{= Y_0} + \underbrace{\begin{pmatrix} 0 & 0 \\ -1 & 0 \end{pmatrix}}_{= Z}.$$

- $Y_0$ est triangulaire supérieure, donc $Y_0 \in F$.
- $Z$ est orthogonale à $F$ : pour $T = \begin{pmatrix} \alpha & \beta \\ 0 & \gamma \end{pmatrix} \in F$, $(Z | T) = (-1) \times 0 = 0$.

$Y_0$ est donc le projeté orthogonal de $A$ sur $F$, et

$$d(A, F) = \|A - Y_0\| = \|Z\| = \sqrt{(-1)^2} = 1.$$
""",
    83: r"""
**1.** Soit $x \neq 0$ tel que $u(v(x)) = \lambda x$. On pose $y = v(x)$. Alors $u(y) = \lambda x \neq 0$, car $\lambda \neq 0$ et $x \neq 0$. Donc $y \neq 0$. De plus,

$$v \circ u(y) = v(\lambda x) = \lambda v(x) = \lambda y.$$

Donc $\lambda$ est valeur propre de $v \circ u$.

**2.** Pour $P \in \R[X]$, $u \circ v(P) = \displaystyle\int_1^X P' = P - P(1)$ et $v \circ u(P) = \left( \displaystyle\int_1^X P \right)' = P$.

Donc $\operatorname{Ker}(u \circ v) = \R_0[X]$, l'ensemble des polynômes constants, et $\operatorname{Ker}(v \circ u) = \{0\}$.

Ainsi $0$ est valeur propre de $u \circ v$, mais pas de $v \circ u$. Le résultat de la question 1 est faux pour $\lambda = 0$.

**3.** On suppose $E$ de dimension finie. Un endomorphisme a $0$ pour valeur propre si et seulement s'il n'est pas injectif, c'est-à-dire si son déterminant est nul. Or

$$\det(u \circ v) = \det(u)\det(v) = \det(v \circ u).$$

Donc, si $0$ est valeur propre de $u \circ v$, il l'est aussi de $v \circ u$.
""",
    84: r"""
**1.** Un argument de $z \in \C^*$ est un réel $\theta$ tel que $z = |z|e^{i\theta}$.

**2.** Si $z^n = 1$, alors $|z|^n = 1$ et $|z| = 1$. On écrit $z = e^{i\theta}$. Alors

$$z^n = 1 \iff e^{in\theta} = 1 \iff \exists k \in \Z, \ \theta = \frac{2k\pi}{n}.$$

Les nombres $\omega_k = e^{2ik\pi/n}$ ne dépendent que de la classe de $k$ modulo $n$. Pour $k \in [\![0, n - 1]\!]$, ils sont distincts, car leurs arguments $\dfrac{2k\pi}{n}$ sont distincts dans $[0, 2\pi[$. L'équation a donc exactement $n$ solutions, les $\omega_k$ pour $k \in [\![0, n - 1]\!]$.

**3.** $z = i$ n'est pas solution, car $(2i)^n \neq 0$. Pour $z \neq i$, l'équation équivaut à

$$\left( \frac{z + i}{z - i} \right)^n = 1 \iff \exists k \in [\![0, n - 1]\!], \ z + i = \omega_k(z - i) \iff \exists k \in [\![0, n - 1]\!], \ z(\omega_k - 1) = i(\omega_k + 1).$$

Pour $k = 0$, $\omega_0 = 1$ et l'équation devient $0 = 2i$ : il n'y a pas de solution. Pour $k \in [\![1, n - 1]\!]$, $\omega_k \neq 1$. On factorise par $e^{ik\pi/n}$ :

$$z_k = i\,\frac{\omega_k + 1}{\omega_k - 1} = i\,\frac{2\cos\left( \frac{k\pi}{n} \right)}{2i\sin\left( \frac{k\pi}{n} \right)} = \frac{\cos\left( \frac{k\pi}{n} \right)}{\sin\left( \frac{k\pi}{n} \right)}.$$

Les solutions sont les $n - 1$ nombres $z_k$, pour $k \in [\![1, n - 1]\!]$, et ce sont des réels.
""",
    85: r"""
**1.a.** $P(X) = \displaystyle\sum_{k=0}^{n} \frac{P^{(k)}(a)}{k!}(X - a)^k$.

**1.b.** Dire que $a$ est racine d'ordre $r$ signifie qu'il existe $Q \in \R[X]$ tel que $P = (X - a)^rQ$ et $Q(a) \neq 0$.

**Réciproque.** On suppose $P^{(k)}(a) = 0$ pour $k \leqslant r - 1$, et $P^{(r)}(a) \neq 0$. Alors $r \leqslant n$, et la formule de Taylor donne $P = (X - a)^rQ$, avec

$$Q = \sum_{k=r}^{n} \frac{P^{(k)}(a)}{k!}(X - a)^{k-r}, \qquad Q(a) = \frac{P^{(r)}(a)}{r!} \neq 0.$$

**Sens direct.** On suppose $P = (X - a)^rQ$, avec $Q(a) \neq 0$. On décompose $Q$ dans la base des $(X - a)^i$ : $Q = \displaystyle\sum_{i=0}^{n-r} q_i(X - a)^i$, avec $q_0 = Q(a) \neq 0$. Donc $P = \displaystyle\sum_{i=0}^{n-r} q_i(X - a)^{r+i}$. Par unicité de la décomposition de $P$ dans la base $\big( (X - a)^k \big)_{0 \leqslant k \leqslant n}$, $\dfrac{P^{(k)}(a)}{k!} = 0$ pour $k < r$, et $\dfrac{P^{(r)}(a)}{r!} = q_0 \neq 0$.

**2.** $P' = 5X^4 + 2aX + b$ et $P'' = 20X^3 + 2a$. D'après la question 1, $1$ est racine double si et seulement si $P(1) = P'(1) = 0$ et $P''(1) \neq 0$ :

$$\begin{cases} 1 + a + b = 0 \\ 5 + 2a + b = 0 \end{cases} \iff \begin{cases} a = -4 \\ b = 3. \end{cases}$$

On a bien $P''(1) = 20 - 8 = 12 \neq 0$. Alors $P = X^5 - 4X^2 + 3X$, et

$$P = X(X - 1)^2(X^2 + 2X + 3).$$

Le discriminant de $X^2 + 2X + 3$ est $-8 < 0$ : c'est la factorisation dans $\R[X]$.
""",
    86: r"""
**1.** D'après le théorème de Bézout, il existe des entiers $u, v, u', v'$ tels que $pu + av = 1$ et $pu' + bv' = 1$. On multiplie ces égalités :

$$1 = (pu + av)(pu' + bv') = p(puu' + ubv' + avu') + (ab)(vv').$$

D'après le théorème de Bézout, $p \wedge (ab) = 1$.

**2.a.** Pour $k \in [\![1, p - 1]\!]$, $\dbinom{p}{k}k! = p(p - 1) \cdots (p - k + 1)$, donc $p$ divise $\dbinom{p}{k}k!$.

Comme $p$ est premier, il est premier avec chacun des entiers $1, 2, \dots, k$, car $k < p$. D'après la question 1, par récurrence, $p \wedge k! = 1$. D'après le lemme de Gauss, $p$ divise $\dbinom{p}{k}$.

**2.b.** On raisonne par récurrence sur $n$. Pour $n = 0$, $0^p = 0$. On suppose $n^p \equiv n \mod p$. D'après la formule du binôme,

$$(n + 1)^p = n^p + \sum_{k=1}^{p-1} \binom{p}{k}n^k + 1 \equiv n^p + 1 \equiv n + 1 \mod p,$$

d'après 2.a, puis l'hypothèse de récurrence.

**2.c.** D'après 2.b, $p$ divise $n^p - n = n(n^{p-1} - 1)$. Si $p$ ne divise pas $n$, $p \wedge n = 1$ car $p$ est premier. D'après le lemme de Gauss, $p$ divise $n^{p-1} - 1$, c'est-à-dire $n^{p-1} \equiv 1 \mod p$.
""",
    87: r"""
**1.** On considère l'application linéaire $\Phi : P \in \R_n[X] \mapsto \big( P(a_0), \dots, P(a_n) \big) \in \R^{n+1}$.

**$\Phi$ est injective.** Si $\Phi(P) = 0$, $P$ a $n + 1$ racines distinctes et est de degré au plus $n$, donc $P = 0$.

Comme $\dim \R_n[X] = n + 1 = \dim \R^{n+1}$, $\Phi$ est bijective. Le $(n + 1)$-uplet $(b_0, \dots, b_n)$ a donc un unique antécédent.

**2.** $L_k$ s'annule en les $n$ réels distincts $a_i$, pour $i \neq k$, et $\deg L_k \leqslant n$. Donc $L_k = \lambda\displaystyle\prod_{i \neq k} (X - a_i)$, avec $\lambda \in \R$. La condition $L_k(a_k) = 1$ détermine $\lambda$ :

$$L_k = \prod_{\substack{0 \leqslant i \leqslant n \\ i \neq k}} \frac{X - a_i}{a_k - a_i}.$$

**3.** Soit $p \in [\![0, n]\!]$. On pose $P = \displaystyle\sum_{k=0}^{n} a_k^p L_k$. Alors $\deg P \leqslant n$ et, pour tout $i \in [\![0, n]\!]$, $P(a_i) = \displaystyle\sum_{k=0}^{n} a_k^p L_k(a_i) = a_i^p$. Le polynôme $X^p$ vérifie les mêmes conditions, car $p \leqslant n$. D'après l'unicité de la question 1, $P = X^p$.
""",
    88: r"""
**1.** Soit $\lambda$ une valeur propre de $u$, et $x \neq 0$ tel que $u(x) = \lambda x$. Par récurrence, $u^k(x) = \lambda^kx$ pour tout $k \in \N$. Par combinaison linéaire, $P(u)(x) = P(\lambda)x$. Comme $P(u) = 0$ et $x \neq 0$, $P(\lambda) = 0$.

**2.a.** $\operatorname{tr}(A) = 0$. Pour $M \in E$, $\operatorname{tr}(u(M)) = \operatorname{tr}(M) + \operatorname{tr}(M)\operatorname{tr}(A) = \operatorname{tr}(M)$. Donc

$$u^2(M) = u(M) + \operatorname{tr}(u(M))A = M + 2\operatorname{tr}(M)A = 2u(M) - M.$$

Ainsi $u^2 - 2u + \operatorname{Id} = 0$.

**2.b.** Non.

**Avec la question 1.** D'après 2.a, les valeurs propres de $u$ sont racines de $(X - 1)^2$, donc la seule valeur propre possible est $1$. Si $u$ était diagonalisable, on aurait $u = \operatorname{Id}$. Or $u(\mathrm{I}_n) = \mathrm{I}_n + nA \neq \mathrm{I}_n$.

**Sans la question 1.** On résout $u(M) = \lambda M$, soit $(\lambda - 1)M = \operatorname{tr}(M)A$.

- Si $\lambda \neq 1$, on prend la trace : $(\lambda - 1)\operatorname{tr}(M) = 0$, donc $\operatorname{tr}(M) = 0$, puis $M = 0$. $\lambda$ n'est pas valeur propre.
- Si $\lambda = 1$, comme $A \neq 0$, la condition est $\operatorname{tr}(M) = 0$. Le sous-espace propre est le noyau de la trace, de dimension $n^2 - 1$.

La somme des dimensions des sous-espaces propres est $n^2 - 1 < \dim E$ : $u$ n'est pas diagonalisable.
""",
    89: r"""
**1.** On factorise par l'exponentielle de l'angle moitié :

$$z^k - 1 = e^{2ik\pi/n} - 1 = e^{ik\pi/n}\left( e^{ik\pi/n} - e^{-ik\pi/n} \right) = 2i\sin\left( \frac{k\pi}{n} \right)e^{ik\pi/n} = 2\sin\left( \frac{k\pi}{n} \right)e^{i\left( \frac{k\pi}{n} + \frac{\pi}{2} \right)}.$$

Pour $k \in [\![1, n - 1]\!]$, $\dfrac{k\pi}{n} \in \,]0, \pi[$, donc $\sin\left( \dfrac{k\pi}{n} \right) > 0$. Le module de $z^k - 1$ est $2\sin\left( \dfrac{k\pi}{n} \right)$, et un argument est $\dfrac{k\pi}{n} + \dfrac{\pi}{2}$.

**2.** Le terme $k = 0$ est nul, et $\sin 0 = 0$. Donc

$$S = 2\sum_{k=0}^{n-1} \sin\left( \frac{k\pi}{n} \right) = 2\operatorname{Im}\left( \sum_{k=0}^{n-1} e^{ik\pi/n} \right).$$

Comme $e^{i\pi/n} \neq 1$, la somme géométrique vaut

$$\frac{1 - e^{i\pi}}{1 - e^{i\pi/n}} = \frac{2}{-2i\sin\left( \frac{\pi}{2n} \right)e^{i\pi/(2n)}} = \frac{i\,e^{-i\pi/(2n)}}{\sin\left( \frac{\pi}{2n} \right)}.$$

Sa partie imaginaire est $\dfrac{\cos\left( \frac{\pi}{2n} \right)}{\sin\left( \frac{\pi}{2n} \right)}$. Donc $S = \dfrac{2}{\tan\frac{\pi}{2n}}$.
""",
    90: r"""
**1.** $\Phi$ est linéaire. Si $\Phi(P) = 0$, $P$ a trois racines distinctes et est de degré au plus $2$, donc $P = 0$. Ainsi $\Phi$ est injective. Comme $\dim \K_2[X] = 3 = \dim \K^3$, c'est un isomorphisme.

**2.a.** $\Phi^{-1}$ est un isomorphisme : l'image $(L_1, L_2, L_3)$ de la base $(e_1, e_2, e_3)$ est une base de $\K_2[X]$.

**2.b.** $\Phi(L_1) = e_1$ signifie que $L_1(a_1) = 1$ et $L_1(a_2) = L_1(a_3) = 0$. Comme $\deg L_1 \leqslant 2$, $L_1 = \lambda(X - a_2)(X - a_3)$, et $L_1(a_1) = 1$ donne $\lambda$. De même pour les autres :

$$L_1 = \frac{(X - a_2)(X - a_3)}{(a_1 - a_2)(a_1 - a_3)}, \qquad L_2 = \frac{(X - a_1)(X - a_3)}{(a_2 - a_1)(a_2 - a_3)}, \qquad L_3 = \frac{(X - a_1)(X - a_2)}{(a_3 - a_1)(a_3 - a_2)}.$$

**3.** On écrit $P = \lambda_1L_1 + \lambda_2L_2 + \lambda_3L_3$. En évaluant en $a_k$, $P(a_k) = \lambda_k$. Les coordonnées de $P$ sont donc $\big( P(a_1), P(a_2), P(a_3) \big)$.

**4.** On prend $a_1 = 0$, $a_2 = 1$ et $a_3 = 2$. D'après la question 3,

$$P = 1 \cdot L_1 + 3L_2 + 1 \cdot L_3 = \frac{(X - 1)(X - 2)}{2} - 3X(X - 2) + \frac{X(X - 1)}{2} = -2X^2 + 4X + 1.$$

On vérifie : $P(0) = 1$, $P(1) = 3$ et $P(2) = 1$.
""",
    91: r"""
**1.** $\operatorname{tr} A = 3$. La somme des mineurs principaux d'ordre $2$ est $2 - 1 + 2 = 3$. $\det A = -2 \times (0 - 1) + (-1) \times (-2 + 3) = 1$. Donc $\chi_A = X^3 - 3X^2 + 3X - 1 = (X - 1)^3$, et la seule valeur propre de $A$ est $1$.

**2.** $\det A = 1 \neq 0$, donc $A$ est inversible. Si $A$ était diagonalisable, elle serait semblable à $\mathrm{I}_3$, donc égale à $\mathrm{I}_3$, ce qui est faux. $A$ n'est pas diagonalisable.

**3.** On calcule

$$A - \mathrm{I}_3 = \begin{pmatrix} -1 & 2 & -1 \\ -1 & 2 & -1 \\ -1 & 2 & -1 \end{pmatrix}, \qquad (A - \mathrm{I}_3)^2 = 0.$$

Le polynôme $(X - 1)^2$ annule $A$, donc le polynôme minimal $\pi_A$ le divise. Or $X - 1$ n'annule pas $A$, car $A \neq \mathrm{I}_3$. Donc $\pi_A = (X - 1)^2$.

**4.** On écrit $X^n = (X - 1)^2Q + \alpha(X - 1) + \beta$. En $X = 1$, $\beta = 1$. En dérivant, puis en prenant $X = 1$, $\alpha = n$. Le reste est donc $n(X - 1) + 1$. On l'applique à $A$ :

$$A^n = \mathrm{I}_3 + n(A - \mathrm{I}_3) = \begin{pmatrix} 1 - n & 2n & -n \\ -n & 1 + 2n & -n \\ -n & 2n & 1 - n \end{pmatrix}.$$
""",
    92: r"""
**1.** Pour $A = (a_{i,j})$ et $B = (b_{i,j})$, $\langle A, B \rangle = \operatorname{tr}(A^T B) = \displaystyle\sum_{j=1}^{n}\sum_{i=1}^{n} a_{i,j}b_{i,j}$. Cette application est symétrique et bilinéaire. De plus, $\langle A, A \rangle = \displaystyle\sum_{i,j} a_{i,j}^2 \geqslant 0$, et cette somme n'est nulle que si $A = 0$. C'est donc un produit scalaire sur $E$.

**2.a. Intersection.** Si $M \in S_n(\R) \cap A_n(\R)$, $M = M^T = -M$, donc $M = 0$.

**Somme.** Pour tout $M \in E$,

$$M = \frac{M + M^T}{2} + \frac{M - M^T}{2}.$$

La première matrice est symétrique, et la seconde est antisymétrique. Donc $E = S_n(\R) \oplus A_n(\R)$.

**2.b. $S_n(\R) \subset A_n(\R)^\perp$.** Soient $S$ symétrique et $T$ antisymétrique. Alors $\langle T, S \rangle = \operatorname{tr}(T^T S) = -\operatorname{tr}(TS)$, et $\langle S, T \rangle = \operatorname{tr}(S^T T) = \operatorname{tr}(ST) = \operatorname{tr}(TS)$. Par symétrie du produit scalaire, ces deux nombres sont égaux, donc nuls.

**$A_n(\R)^\perp \subset S_n(\R)$.** Soit $M \in A_n(\R)^\perp$. On écrit $M = S + T$, avec $S \in S_n(\R)$ et $T \in A_n(\R)$. Alors $0 = \langle M, T \rangle = \langle S, T \rangle + \langle T, T \rangle = \|T\|^2$. Donc $T = 0$, et $M = S \in S_n(\R)$.

**3.** $F$ a pour base les matrices élémentaires $E_{i,i}$, pour $1 \leqslant i \leqslant n$. Pour $M = (m_{i,j}) \in E$, $\langle E_{i,i}, M \rangle = m_{i,i}$. Donc $F^\perp$ est l'ensemble des matrices dont tous les coefficients diagonaux sont nuls.
""",
    93: r"""
**1.** Soit $x \in \operatorname{Im} u \cap \operatorname{Ker} u$. On écrit $x = u(y)$. Alors $u^2(y) = u(x) = 0$, donc $u^3(y) = 0$. L'hypothèse donne $u(y) = -u^2(y) - u^3(y) = 0$, soit $x = 0$. La somme est directe. D'après le théorème du rang, $\dim \operatorname{Im} u + \dim \operatorname{Ker} u = n$. Donc $\operatorname{Im} u \oplus \operatorname{Ker} u = E$.

**2.a.** Si $P, Q \in \R[X]$ sont premiers entre eux, alors $\operatorname{Ker}\big( (PQ)(u) \big) = \operatorname{Ker}\big( P(u) \big) \oplus \operatorname{Ker}\big( Q(u) \big)$.

**2.b.** $X^3 + X^2 + X = X(X^2 + X + 1)$. Les polynômes $X$ et $X^2 + X + 1$ sont premiers entre eux, car $0$ n'est pas racine du second. D'après le lemme des noyaux,

$$E = \operatorname{Ker} u \oplus \operatorname{Ker}(u^2 + u + \operatorname{Id}).$$

Donc $\dim \operatorname{Ker}(u^2 + u + \operatorname{Id}) = n - \dim \operatorname{Ker} u = \dim \operatorname{Im} u$. De plus, $(u^2 + u + \operatorname{Id}) \circ u = 0$, donc $\operatorname{Im} u \subset \operatorname{Ker}(u^2 + u + \operatorname{Id})$. L'inclusion et l'égalité des dimensions donnent l'égalité.

**3.** Toute valeur propre de $u$ est une racine réelle du polynôme annulateur $X(X^2 + X + 1)$. Le discriminant de $X^2 + X + 1$ est $-3 < 0$, donc la seule racine réelle est $0$. Comme $u$ n'est pas bijectif et que $E$ est de dimension finie, $u$ n'est pas injectif : $0$ est valeur propre. La seule valeur propre de $u$ est $0$.
""",
    94: r"""
**1.** On suppose que $x$ est une solution. Il existe $k, l \in \Z$ tels que $x = 5 + 6k$ et $x = 4 + 8l$. La première égalité montre que $x$ est impair, et la seconde que $x$ est pair. C'est contradictoire.

**2.a.** Deux entiers relatifs $a$ et $b$ sont premiers entre eux si et seulement s'il existe $(u, v) \in \Z^2$ tel que $au + bv = 1$.

**2.b.** Si $ab | c$, il est évident que $a | c$ et $b | c$.

Réciproquement, on suppose $c = ak$ et $c = bl$, avec $k, l \in \Z$. D'après le théorème de Bézout, il existe $u, v \in \Z$ tels que $au + bv = 1$. On multiplie par $c$ :

$$c = auc + bvc = au(bl) + bv(ak) = ab(ul + vk).$$

Donc $ab | c$.

**3.a.** On remarque que $6 - 17 = 5 - 16 = 4 - 15 = -11$. Donc $x_0 = -11$ est solution.

**3.b.** Un entier $x$ est solution si et seulement si $17$, $16$ et $15$ divisent $x - x_0$.

- $17$ et $16$ sont premiers entre eux. D'après 2.b, $17$ et $16$ divisent $x - x_0$ si et seulement si $17 \times 16 = 272$ divise $x - x_0$.
- $272 = 2^4 \times 17$ et $15 = 3 \times 5$ sont premiers entre eux. D'après 2.b, $272$ et $15$ divisent $x - x_0$ si et seulement si $272 \times 15 = 4080$ divise $x - x_0$.

Les solutions de $(S)$ sont donc les entiers $x_0 + 4080k$, soit $-11 + 4080k$, avec $k \in \Z$.
""",
    95: r"""
**1.a.** On répète $5$ fois, de façon indépendante, l'expérience « tirer une boule », dont la probabilité de succès « la boule est blanche » est $\dfrac{2}{10} = \dfrac{1}{5}$. Donc $X$ suit la loi binomiale $\mathcal{B}\left( 5, \dfrac{1}{5} \right)$ :

$$\forall k \in [\![0, 5]\!], \quad P(X = k) = \binom{5}{k}\left( \frac{1}{5} \right)^k\left( \frac{4}{5} \right)^{5-k}, \qquad E(X) = 1, \qquad V(X) = 5 \times \frac{1}{5} \times \frac{4}{5} = \frac{4}{5}.$$

**1.b.** Le joueur tire $X$ boules blanches et $5 - X$ boules noires, donc $Y = 2X - 3(5 - X) = 5X - 15$. Ainsi $Y(\Omega) = \{5k - 15 \mid k \in [\![0, 5]\!]\}$, et

$$\forall k \in [\![0, 5]\!], \quad P(Y = 5k - 15) = P(X = k) = \binom{5}{k}\left( \frac{1}{5} \right)^k\left( \frac{4}{5} \right)^{5-k}.$$

De plus, $E(Y) = 5E(X) - 15 = -10$ et $V(Y) = 25V(X) = 20$.

**2.a.** Les $\dbinom{10}{5} = 252$ tirages simultanés sont équiprobables. Comme il n'y a que deux boules blanches, $X(\Omega) = \{0, 1, 2\}$, et $P(X = k) = \dfrac{\binom{2}{k}\binom{8}{5-k}}{\binom{10}{5}}$. Donc

$$P(X = 0) = \frac{56}{252} = \frac{2}{9}, \qquad P(X = 1) = \frac{2 \times 70}{252} = \frac{5}{9}, \qquad P(X = 2) = \frac{56}{252} = \frac{2}{9}.$$

**2.b.** On a encore $Y = 5X - 15$. Donc $Y(\Omega) = \{-15, -10, -5\}$, et

$$P(Y = -15) = \frac{2}{9}, \qquad P(Y = -10) = \frac{5}{9}, \qquad P(Y = -5) = \frac{2}{9}.$$
""",
    96: r"""
**1.** Pour $t \in \,]-1, 1[$ et $n \in \N$, $|p_n t^n| \leqslant p_n$, et la série $\displaystyle\sum p_n$ converge. Donc $\displaystyle\sum p_n t^n$ converge absolument, et $G_X(t)$ est définie.

**2.a.** Soit $t \in \,]-1, 1[$. Les séries $\displaystyle\sum P(X_1 = n)t^n$ et $\displaystyle\sum P(X_2 = n)t^n$ convergent absolument. Leur produit de Cauchy est donc convergent, et

$$G_{X_1}(t)G_{X_2}(t) = \sum_{n=0}^{+\infty}\left( \sum_{k=0}^{n} P(X_1 = k)P(X_2 = n - k) \right)t^n.$$

Par indépendance, $\displaystyle\sum_{k=0}^{n} P(X_1 = k)P(X_2 = n - k) = \sum_{k=0}^{n} P(X_1 = k, X_2 = n - k) = P(S = n)$, car ces évènements sont incompatibles et ont pour réunion $(S = n)$. On obtient $G_{X_1}(t)G_{X_2}(t) = G_S(t)$.

**2.b.** D'après le théorème de transfert, $G_X(t) = E(t^X)$. Les variables $X_1$ et $X_2$ sont indépendantes, donc $t^{X_1}$ et $t^{X_2}$ aussi, et elles ont une espérance finie. Donc

$$G_S(t) = E(t^{X_1 + X_2}) = E(t^{X_1}t^{X_2}) = E(t^{X_1})E(t^{X_2}) = G_{X_1}(t)G_{X_2}(t).$$

**3.** On note $X_i$ le numéro tiré au $i$-ième tirage. Les $X_i$ sont indépendantes, de même loi : $P(X_i = 0) = \dfrac{1}{4}$, $P(X_i = 1) = \dfrac{1}{2}$, $P(X_i = 2) = \dfrac{1}{4}$. Donc

$$G_{X_i}(t) = \frac{1}{4} + \frac{t}{2} + \frac{t^2}{4} = \left( \frac{1 + t}{2} \right)^2, \qquad G_{S_n}(t) = \left( \frac{1 + t}{2} \right)^{2n} = \sum_{k=0}^{2n} \binom{2n}{k}\frac{t^k}{2^{2n}}.$$

Par unicité du développement en série entière, $P(S_n = k) = \dbinom{2n}{k}\dfrac{1}{2^{2n}}$ pour $k \in [\![0, 2n]\!]$. Ainsi $S_n$ suit la loi binomiale $\mathcal{B}\left( 2n, \dfrac{1}{2} \right)$.
""",
    97: r"""
**1.** On rappelle que $\displaystyle\sum_{k=0}^{+\infty} \frac{x^k}{k!} = e^x$ et $\displaystyle\sum_{k=0}^{+\infty} \frac{kx^k}{k!} = xe^x$. Pour $j \in \N$,

$$P(X = j) = \sum_{k=0}^{+\infty} P\big( (X, Y) = (j, k) \big) = \frac{1}{e\,j!\,2^j}\sum_{k=0}^{+\infty} \frac{(j + k)}{k!}\left( \frac{1}{2} \right)^k = \frac{1}{e\,j!\,2^j}\left( je^{1/2} + \frac{1}{2}e^{1/2} \right).$$

Donc

$$\forall j \in \N, \quad P(X = j) = \frac{j + \frac{1}{2}}{\sqrt{e}\,2^j\,j!}.$$

La loi du couple est symétrique en $j$ et $k$, donc $Y$ a la même loi que $X$.

**Indépendance.** Non. $P\big( (X, Y) = (0, 0) \big) = 0$, alors que $P(X = 0)P(Y = 0) = \left( \dfrac{1}{2\sqrt{e}} \right)^2 \neq 0$.

**2.** D'après le théorème de transfert, il s'agit de montrer que la famille positive $\left( 2^{j+k}P\big( (X, Y) = (j, k) \big) \right)_{(j, k)} = \left( \dfrac{j + k}{e\,j!\,k!} \right)_{(j, k)}$ est sommable. On calcule sa somme :

$$\frac{1}{e}\sum_{j=0}^{+\infty}\sum_{k=0}^{+\infty} \frac{j + k}{j!\,k!} = \frac{1}{e}\sum_{j=0}^{+\infty} \frac{1}{j!}\left( je + e \right) = \sum_{j=0}^{+\infty} \frac{j + 1}{j!} = e + e = 2e.$$

Elle est finie, donc $E\left[ 2^{X+Y} \right]$ existe et vaut $2e$.
""",
    98: r"""
**1.** On répète $n$ fois, de façon indépendante, la même expérience, de probabilité de succès $p$. $X$ compte le nombre de succès : $X$ suit la loi binomiale $\mathcal{B}(n, p)$.

**2.a.** Sachant $(X = i)$, le standardiste rappelle $n - i$ correspondants, dans les mêmes conditions. La loi de $Y$ sachant $(X = i)$ est donc $\mathcal{B}(n - i, p)$ :

$$P(Y = k | X = i) = \binom{n - i}{k}p^k(1 - p)^{n-i-k} \ \text{ si } 0 \leqslant k \leqslant n - i, \qquad P(Y = k | X = i) = 0 \ \text{ sinon}.$$

**2.b.** On pose $q = 1 - p$. $Z(\Omega) \subset [\![0, n]\!]$. Pour $k \in [\![0, n]\!]$, la formule des probabilités totales donne

$$P(Z = k) = \sum_{i=0}^{k} P(X = i)P(Y = k - i | X = i) = \sum_{i=0}^{k} \binom{n}{i}p^iq^{n-i}\binom{n - i}{k - i}p^{k-i}q^{n-k}.$$

Avec l'égalité de l'indication,

$$P(Z = k) = \binom{n}{k}p^kq^{n-k}\sum_{i=0}^{k} \binom{k}{i}q^{n-i} = \binom{n}{k}p^kq^{2(n-k)}\sum_{i=0}^{k} \binom{k}{i}q^{k-i} = \binom{n}{k}\big( p(1 + q) \big)^k\left( q^2 \right)^{n-k}.$$

Or $p(1 + q) = (1 - q)(1 + q) = 1 - q^2$. Donc $Z$ suit la loi binomiale $\mathcal{B}(n, 1 - q^2) = \mathcal{B}\big( n, p(2 - p) \big)$.

**2.c.** $E(Z) = np(2 - p)$ et $V(Z) = np(2 - p)(1 - p)^2$.
""",
    99: r"""
**1.** Soit $X$ une variable aléatoire telle que $X^2$ a une espérance finie. Pour tout $a > 0$,

$$P(|X - E(X)| \geqslant a) \leqslant \frac{V(X)}{a^2}.$$

**2.** Par linéarité, $E\left( \dfrac{S_n}{n} \right) = E(Y_1)$. Les $Y_k$ sont indépendantes et de même loi, donc

$$V\left( \frac{S_n}{n} \right) = \frac{1}{n^2}\sum_{k=1}^{n} V(Y_k) = \frac{V(Y_1)}{n}.$$

On applique l'inégalité de Bienaymé-Tchebychev à $\dfrac{S_n}{n}$.

**3.** Pour $i \geqslant 1$, on pose $Y_i = 1$ si la $i$-ième boule est rouge, et $Y_i = 0$ sinon. Les tirages se font avec remise, donc les $Y_i$ sont indépendantes. Elles suivent la loi de Bernoulli de paramètre $\dfrac{2}{5} = 0{,}4$. Donc $E(Y_1) = 0{,}4$ et $V(Y_1) = 0{,}4 \times 0{,}6 = 0{,}24$.

La proportion de boules rouges après $n$ tirages est $\dfrac{S_n}{n}$. On prend $a = 0{,}05$ dans la question 2 :

$$P\left( \left| \frac{S_n}{n} - 0{,}4 \right| \geqslant 0{,}05 \right) \leqslant \frac{0{,}24}{n \times 0{,}0025} = \frac{96}{n}.$$

Donc $P\left( 0{,}35 < \dfrac{S_n}{n} < 0{,}45 \right) \geqslant 1 - \dfrac{96}{n}$. Il suffit que $\dfrac{96}{n} \leqslant 0{,}05$, c'est-à-dire $n \geqslant 1920$.

La garantie est obtenue à partir de $1920$ tirages.
""",
    100: r"""
**1.** On cherche $R(x) = \dfrac{\alpha}{x} + \dfrac{\beta}{x + 1} + \dfrac{\gamma}{x + 2}$. On multiplie par $x$, par $x + 1$, puis par $x + 2$, et on évalue en $0$, $-1$ et $-2$ :

$$R(x) = \frac{1}{2x} - \frac{1}{x + 1} + \frac{1}{2(x + 2)}.$$

**2.** On écrit $R(n) = \dfrac{1}{2}\left( \dfrac{1}{n} - \dfrac{1}{n + 1} \right) - \dfrac{1}{2}\left( \dfrac{1}{n + 1} - \dfrac{1}{n + 2} \right)$. Les deux sommes sont télescopiques :

$$\sum_{n=1}^{+\infty} R(n) = \frac{1}{2} \times 1 - \frac{1}{2} \times \frac{1}{2} = \frac{1}{4}.$$

La somme des probabilités vaut $1$, donc $\dfrac{\lambda}{4} = 1$, et $\lambda = 4$.

**3.** Pour $n \geqslant 1$, $nP(X = n) = \dfrac{4}{(n + 1)(n + 2)} = 4\left( \dfrac{1}{n + 1} - \dfrac{1}{n + 2} \right)$. La série à termes positifs $\displaystyle\sum nP(X = n)$ converge, donc $X$ a une espérance finie, et

$$E(X) = 4\sum_{n=1}^{+\infty}\left( \frac{1}{n + 1} - \frac{1}{n + 2} \right) = 4 \times \frac{1}{2} = 2.$$

**4.** Non. $n^2P(X = n) = \dfrac{4n}{(n + 1)(n + 2)} \sim \dfrac{4}{n}$, terme général d'une série divergente. Donc $X^2$ n'a pas d'espérance finie, et $X$ n'admet pas de variance.
""",
    101: r"""
**1.a.** $(A_n, B_n, C_n)$ est un système complet d'évènements. D'après la formule des probabilités totales,

$$a_{n+1} = P(A_{n+1} | A_n)a_n + P(A_{n+1} | B_n)b_n + P(A_{n+1} | C_n)c_n = 0 \times a_n + \frac{1}{2}b_n + \frac{1}{2}c_n.$$

L'animal quitte toujours le point où il se trouve, et choisit l'un des deux autres avec la probabilité $\dfrac{1}{2}$. Si l'un des évènements est de probabilité nulle, le terme correspondant est nul, et la formule reste vraie.

**1.b.** De même, $b_{n+1} = \dfrac{1}{2}a_n + \dfrac{1}{2}c_n$ et $c_{n+1} = \dfrac{1}{2}a_n + \dfrac{1}{2}b_n$.

**2.a.** $A$ est symétrique réelle, donc diagonalisable.

**2.b.** $A + \dfrac{1}{2}\mathrm{I}_3$ est la matrice dont tous les coefficients valent $\dfrac{1}{2}$. Elle est de rang $1$, donc non inversible : $-\dfrac{1}{2}$ est valeur propre. Le sous-espace propre associé est le plan d'équation $x + y + z = 0$, qui a pour base $\big( (1, -1, 0), (1, 0, -1) \big)$.

**2.c.** La somme des coefficients de chaque ligne vaut $1$, donc $1$ est valeur propre, avec le vecteur propre $(1, 1, 1)$. On prend

$$P = \begin{pmatrix} 1 & 1 & 1 \\ 1 & -1 & 0 \\ 1 & 0 & -1 \end{pmatrix}, \qquad D = \begin{pmatrix} 1 & 0 & 0 \\ 0 & -\frac{1}{2} & 0 \\ 0 & 0 & -\frac{1}{2} \end{pmatrix}.$$

**3.** On pose $X_n = \begin{pmatrix} a_n \\ b_n \\ c_n \end{pmatrix}$. La question 1 s'écrit $X_{n+1} = AX_n$. Comme l'animal est en $A$ à l'instant initial, $X_0 = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}$. Par récurrence, $X_n = A^nX_0$. Or $A = PDP^{-1}$, donc

$$X_n = PD^nP^{-1}X_0, \qquad D^n = \operatorname{diag}\left( 1, \left( -\frac{1}{2} \right)^n, \left( -\frac{1}{2} \right)^n \right).$$

Il suffit de calculer $P^{-1}$, puis d'effectuer le produit.
""",
    102: r"""
**1.** $P(X_i \leqslant n) = \displaystyle\sum_{k=1}^{n} pq^{k-1} = p\,\frac{1 - q^n}{1 - q} = 1 - q^n$. Donc $P(X_i > n) = q^n$.

**2.a.** Le minimum est strictement supérieur à $n$ si et seulement si toutes les variables le sont. Par indépendance,

$$P(Y > n) = P\left( \bigcap_{i=1}^{N} (X_i > n) \right) = \prod_{i=1}^{N} P(X_i > n) = q^{nN}.$$

Donc $P(Y \leqslant n) = 1 - q^{nN}$. Cette formule est encore vraie pour $n = 0$. Pour $n \in \N^*$,

$$P(Y = n) = P(Y \leqslant n) - P(Y \leqslant n - 1) = q^{(n-1)N} - q^{nN} = \left( q^N \right)^{n-1}\left( 1 - q^N \right).$$

**2.b.** On reconnaît la loi géométrique de paramètre $1 - q^N$, qui est bien dans $]0, 1[$. Donc

$$E(Y) = \frac{1}{1 - q^N}.$$
""",
    103: r"""
**1.a.** $X_1 + X_2$ est à valeurs dans $\N$. Pour $n \in \N$, par indépendance,

$$P(X_1 + X_2 = n) = \sum_{k=0}^{n} P(X_1 = k)P(X_2 = n - k) = \sum_{k=0}^{n} e^{-\lambda_1}\frac{\lambda_1^k}{k!}e^{-\lambda_2}\frac{\lambda_2^{n-k}}{(n - k)!}.$$

On fait apparaître les coefficients binomiaux :

$$P(X_1 + X_2 = n) = \frac{e^{-(\lambda_1 + \lambda_2)}}{n!}\sum_{k=0}^{n} \binom{n}{k}\lambda_1^k\lambda_2^{n-k} = e^{-(\lambda_1 + \lambda_2)}\frac{(\lambda_1 + \lambda_2)^n}{n!}.$$

Donc $X_1 + X_2$ suit la loi de Poisson de paramètre $\lambda_1 + \lambda_2$.

**1.b.** L'espérance et la variance d'une loi de Poisson sont égales à son paramètre. Donc $E(X_1 + X_2) = V(X_1 + X_2) = \lambda_1 + \lambda_2$.

**2.** Soit $k \in \N$. La formule des probabilités totales, avec le système complet d'évènements $(Y = m)_{m \in \N}$, donne

$$P(X = k) = \sum_{m=k}^{+\infty} P(X = k | Y = m)P(Y = m) = \sum_{m=k}^{+\infty} \binom{m}{k}p^k(1 - p)^{m-k}e^{-\lambda}\frac{\lambda^m}{m!}.$$

On simplifie $\dbinom{m}{k}\dfrac{1}{m!} = \dfrac{1}{k!\,(m - k)!}$ et on pose $l = m - k$ :

$$P(X = k) = e^{-\lambda}\frac{(\lambda p)^k}{k!}\sum_{l=0}^{+\infty} \frac{\big( \lambda(1 - p) \big)^l}{l!} = e^{-\lambda}\frac{(\lambda p)^k}{k!}e^{\lambda(1-p)} = e^{-\lambda p}\frac{(\lambda p)^k}{k!}.$$

Donc $X$ suit la loi de Poisson de paramètre $\lambda p$.
""",
    104: r"""
**1.** Comme $n \geqslant 3$, il peut y avoir $0$, $1$ ou $2$ compartiments vides. Ils ne peuvent pas être tous vides. Donc $X(\Omega) = \{0, 1, 2\}$.

**2.a.** Chaque boule va dans l'un des $3$ compartiments : il y a $3^n$ répartitions équiprobables. $(X = 2)$ signifie que toutes les boules sont dans le même compartiment, ce qui fait $3$ répartitions. Donc

$$P(X = 2) = \frac{3}{3^n} = \frac{1}{3^{n-1}}.$$

**2.b.** $(X = 1)$ signifie qu'exactement un compartiment est vide. Il y a $3$ choix pour ce compartiment, puis $2^n - 2$ façons de répartir les boules dans les deux autres sans en laisser un vide. Donc

$$P(X = 1) = \frac{3(2^n - 2)}{3^n} = \frac{2^n - 2}{3^{n-1}}, \qquad P(X = 0) = 1 - P(X = 1) - P(X = 2) = 1 - \frac{2^n - 1}{3^{n-1}}.$$

**3.a.** $E(X) = P(X = 1) + 2P(X = 2) = \dfrac{2^n - 2 + 2}{3^{n-1}} = 3\left( \dfrac{2}{3} \right)^n$.

**3.b.** $E(X) \to 0$ quand $n \to +\infty$. Quand le nombre de boules devient grand, il n'y a en moyenne presque plus de compartiment vide. Comme $P(X \geqslant 1) \leqslant E(X)$, la probabilité qu'un compartiment reste vide tend vers $0$.
""",
    105: r"""
**1.** Soit $(A_i)_{i \in I}$ un système complet d'évènements, avec $I$ fini ou dénombrable et $P(A_i) > 0$. Soit $B$ un évènement tel que $P(B) > 0$. Pour tout $j \in I$,

$$P(A_j | B) = \frac{P(B | A_j)P(A_j)}{\displaystyle\sum_{i \in I} P(B | A_i)P(A_i)}.$$

**Démonstration.** $P(A_j | B) = \dfrac{P(A_j \cap B)}{P(B)} = \dfrac{P(B | A_j)P(A_j)}{P(B)}$. Comme $(A_i)_{i \in I}$ est un système complet, la formule des probabilités totales donne $P(B) = \displaystyle\sum_{i \in I} P(B | A_i)P(A_i)$.

**2.a.** On note $T$ l'évènement « le dé est pipé » et $S$ l'évènement « on obtient $6$ ». Alors $P(T) = \dfrac{25}{100} = \dfrac{1}{4}$, $P(S | T) = \dfrac{1}{2}$ et $P(S | \overline{T}) = \dfrac{1}{6}$. D'après la formule de Bayes,

$$P(T | S) = \frac{\frac{1}{2} \times \frac{1}{4}}{\frac{1}{2} \times \frac{1}{4} + \frac{1}{6} \times \frac{3}{4}} = \frac{\frac{1}{8}}{\frac{1}{8} + \frac{1}{8}} = \frac{1}{2}.$$

**2.b.** On note $S_n$ l'évènement « on obtient $n$ fois le $6$ ». Pour un dé donné, les lancers sont indépendants, donc $P(S_n | T) = \left( \dfrac{1}{2} \right)^n$ et $P(S_n | \overline{T}) = \left( \dfrac{1}{6} \right)^n$. Donc

$$p_n = \frac{\left( \frac{1}{2} \right)^n \times \frac{1}{4}}{\left( \frac{1}{2} \right)^n \times \frac{1}{4} + \left( \frac{1}{6} \right)^n \times \frac{3}{4}} = \frac{1}{1 + 3\left( \frac{1}{3} \right)^n} = \frac{1}{1 + \frac{1}{3^{n-1}}}.$$

**2.c.** $p_n \to 1$. Si l'on n'obtient que des $6$ au cours d'un grand nombre de lancers, le dé est presque sûrement pipé.
""",
    106: r"""
**1.** On a toujours $U \geqslant V$. Soit $(m, n) \in \N^2$.

- **Si $m < n$**, $P\big( (U = m) \cap (V = n) \big) = 0$.
- **Si $m = n$**, $(U = n) \cap (V = n) = (X = n) \cap (Y = n)$, de probabilité $p^2q^{2n}$.
- **Si $m > n$**, l'évènement est la réunion disjointe de $(X = m) \cap (Y = n)$ et de $(X = n) \cap (Y = m)$. Sa probabilité est $2p^2q^{m+n}$.

**2.** Soit $m \in \N$. On additionne sur $n \in [\![0, m]\!]$ :

$$P(U = m) = p^2q^{2m} + 2p^2q^m\sum_{n=0}^{m-1} q^n = p^2q^{2m} + 2p^2q^m\,\frac{1 - q^m}{1 - q} = pq^m\big( 2 - (1 + q)q^m \big),$$

car $1 - q = p$ et $p - 2 = -(1 + q)$.

**3.** $W(\Omega) = \N^*$. Pour $n \in \N^*$,

$$P(W = n) = P(V = n - 1) = p(1 + q)q^{2(n-1)} = (1 - q^2)\left( q^2 \right)^{n-1},$$

car $p(1 + q) = (1 - q)(1 + q)$. Donc $W$ suit la loi géométrique de paramètre $1 - q^2$. On en déduit

$$E(V) = E(W) - 1 = \frac{1}{1 - q^2} - 1 = \frac{q^2}{1 - q^2}.$$

**4.** Non. $P\big( (U = 0) \cap (V = 1) \big) = 0$, alors que $P(U = 0) = p^2 > 0$ et $P(V = 1) = pq^2(1 + q) > 0$.
""",
    107: r"""
**1.** Les deux urnes sont choisies avec la probabilité $\dfrac{1}{2}$. D'après la formule des probabilités totales,

$$p_1 = \frac{1}{2} \times \frac{2}{5} + \frac{1}{2} \times \frac{4}{7} = \frac{1}{5} + \frac{2}{7} = \frac{17}{35}.$$

**2.** Soit $n \in \N^*$. Si $B_n$ est réalisé, le tirage suivant se fait dans $U_1$. Sinon, il se fait dans $U_2$. D'après la formule des probabilités totales, avec le système complet $(B_n, \overline{B_n})$,

$$p_{n+1} = P(B_{n+1} | B_n)p_n + P(B_{n+1} | \overline{B_n})(1 - p_n) = \frac{2}{5}p_n + \frac{4}{7}(1 - p_n) = -\frac{6}{35}p_n + \frac{4}{7}.$$

**3.** La suite $(p_n)$ est arithmético-géométrique. On cherche $\ell$ tel que $\ell = -\dfrac{6}{35}\ell + \dfrac{4}{7}$ : $\dfrac{41}{35}\ell = \dfrac{20}{35}$, donc $\ell = \dfrac{20}{41}$. La suite $(p_n - \ell)$ est géométrique de raison $-\dfrac{6}{35}$, et $p_1 - \ell = \dfrac{17}{35} - \dfrac{20}{41} = -\dfrac{3}{1435}$. Donc, pour tout $n \in \N^*$,

$$p_n = \frac{20}{41} - \frac{3}{1435}\left( -\frac{6}{35} \right)^{n-1}.$$
""",
    108: r"""
**1.** Pour $i \in \N$, $P(X = i) = \displaystyle\sum_{j=0}^{+\infty} \frac{1}{e\,2^{i+1}j!} = \frac{1}{e\,2^{i+1}} \times e = \frac{1}{2^{i+1}}$.

Pour $j \in \N$, $P(Y = j) = \displaystyle\sum_{i=0}^{+\infty} \frac{1}{e\,2^{i+1}j!} = \frac{1}{e\,j!}\sum_{i=0}^{+\infty} \frac{1}{2^{i+1}} = \frac{1}{e\,j!}$.

**2.a.** $1 + X$ est à valeurs dans $\N^*$. Pour $n \in \N^*$, $P(1 + X = n) = P(X = n - 1) = \dfrac{1}{2^n} = \dfrac{1}{2}\left( \dfrac{1}{2} \right)^{n-1}$. Donc $1 + X$ suit la loi géométrique de paramètre $\dfrac{1}{2}$, d'espérance $2$ et de variance $\dfrac{1 - \frac{1}{2}}{\left( \frac{1}{2} \right)^2} = 2$. Ainsi

$$E(X) = 2 - 1 = 1, \qquad V(X) = V(1 + X) = 2.$$

**2.b.** $Y$ suit la loi de Poisson de paramètre $1$, donc $E(Y) = V(Y) = 1$.

**3.** Oui. Pour tout $(i, j) \in \N^2$,

$$P(X = i)P(Y = j) = \frac{1}{2^{i+1}} \times \frac{1}{e\,j!} = P\big( (X = i) \cap (Y = j) \big).$$

**4.** L'évènement $(X = Y)$ est la réunion disjointe des $(X = i) \cap (Y = i)$, pour $i \in \N$. Donc

$$P(X = Y) = \sum_{i=0}^{+\infty} \frac{1}{e\,2^{i+1}i!} = \frac{1}{2e}\sum_{i=0}^{+\infty} \frac{1}{i!}\left( \frac{1}{2} \right)^i = \frac{1}{2e} \times \sqrt{e} = \frac{1}{2\sqrt{e}}.$$
""",
    109: r"""
**1.** Il n'y a que deux boules noires, donc $X(\Omega) = \{1, 2, 3\}$. On note $B_i$ l'évènement « la $i$-ième boule tirée est blanche ». D'après la formule des probabilités composées,

$$P(X = 1) = P(B_1) = \frac{n}{n + 2},$$

$$P(X = 2) = P(\overline{B_1})P(B_2 | \overline{B_1}) = \frac{2}{n + 2} \times \frac{n}{n + 1} = \frac{2n}{(n + 1)(n + 2)},$$

$$P(X = 3) = P(\overline{B_1})P(\overline{B_2} | \overline{B_1}) = \frac{2}{n + 2} \times \frac{1}{n + 1} = \frac{2}{(n + 1)(n + 2)}.$$

**2.** L'urne contient $n + 2$ boules, dont deux sont numérotées $1$ : une blanche et une noire. On s'intéresse à la paire des rangs de ces deux boules. Les $\dbinom{n + 2}{2} = \dfrac{(n + 1)(n + 2)}{2}$ paires possibles sont équiprobables.

$Y$ est le plus petit de ces deux rangs, donc $Y(\Omega) = [\![1, n + 1]\!]$. L'évènement $(Y = k)$ signifie que le plus petit rang est $k$. L'autre rang est alors l'un des $n + 2 - k$ entiers de $[\![k + 1, n + 2]\!]$. Donc

$$\forall k \in [\![1, n + 1]\!], \quad P(Y = k) = \frac{2(n + 2 - k)}{(n + 1)(n + 2)}.$$
""",
    110: r"""
**1.a.** Pour $t \in [-1, 1]$ et $n \in \N$, $|t^nP(X = n)| \leqslant P(X = n)$, et la série $\displaystyle\sum P(X = n)$ converge. Donc $\displaystyle\sum t^nP(X = n)$ converge absolument sur $[-1, 1]$. Ainsi $R_X \geqslant 1$ et $[-1, 1] \subset D_{G_X}$.

D'après le théorème de transfert, pour tout $t \in [-1, 1]$, $G_X(t) = E(t^X)$.

**1.b.** $G_X$ est la somme d'une série entière de rayon $R_X \geqslant 1 > 0$. Elle est de classe $\mathcal{C}^\infty$ sur $]-R_X, R_X[$, et ses coefficients sont ceux de sa série de Taylor en $0$. Donc

$$\forall k \in \N, \quad P(X = k) = \frac{G_X^{(k)}(0)}{k!}.$$

**2.a.** Pour $t \in \R$, $\displaystyle\sum t^nP(X = n) = e^{-\lambda}\sum \frac{(\lambda t)^n}{n!}$, qui converge pour tout $t$. Donc $D_{G_X} = \R$, et

$$\forall t \in \R, \quad G_X(t) = e^{-\lambda}e^{\lambda t} = e^{\lambda(t-1)}.$$

**2.b.** Soit $t \in [-1, 1]$. Les variables $X$ et $Y$ sont indépendantes, donc $t^X$ et $t^Y$ aussi. D'après 1.a,

$$G_{X+Y}(t) = E(t^Xt^Y) = E(t^X)E(t^Y) = e^{\lambda_1(t-1)}e^{\lambda_2(t-1)} = e^{(\lambda_1 + \lambda_2)(t-1)}.$$

C'est la fonction génératrice de la loi de Poisson de paramètre $\lambda_1 + \lambda_2$. D'après 1.b, la fonction génératrice détermine la loi. Donc $X + Y$ suit la loi de Poisson de paramètre $\lambda_1 + \lambda_2$.
""",
    111: r"""
**1.** Les termes de la famille sont positifs. On additionne d'abord sur $k$, à $n$ fixé. D'après la formule du binôme, $\displaystyle\sum_{k=0}^{n} \binom{n}{k} = 2^n$, donc

$$\sum_{k=0}^{+\infty} P\big( (X = k) \cap (Y = n) \big) = \left( \frac{1}{2} \right)^np(1 - p)^n\sum_{k=0}^{n} \binom{n}{k} = p(1 - p)^n.$$

Puis $\displaystyle\sum_{n=0}^{+\infty} p(1 - p)^n = p \times \frac{1}{1 - (1 - p)} = 1$. La famille est sommable, de somme $1$ : c'est une distribution de probabilités.

**2.a.** D'après le calcul précédent, $P(Y = n) = p(1 - p)^n$ pour tout $n \in \N$.

**2.b.** $1 + Y$ est à valeurs dans $\N^*$, et $P(1 + Y = n) = P(Y = n - 1) = p(1 - p)^{n-1}$ pour $n \in \N^*$. C'est la loi géométrique de paramètre $p$.

**2.c.** $E(Y) = E(1 + Y) - 1 = \dfrac{1}{p} - 1 = \dfrac{1 - p}{p}$.

**3.** Soit $k \in \N$. On pose $x = \dfrac{1 - p}{2} \in \,]0, 1[$. Avec le résultat admis,

$$P(X = k) = \sum_{n=k}^{+\infty} \binom{n}{k}p\,x^n = p\,x^k\sum_{n=k}^{+\infty} \binom{n}{k}x^{n-k} = \frac{p\,x^k}{(1 - x)^{k+1}}.$$

Comme $1 - x = \dfrac{1 + p}{2}$,

$$\forall k \in \N, \quad P(X = k) = \frac{2p}{1 + p}\left( \frac{1 - p}{1 + p} \right)^k.$$
""",
    112: r"""
**1.** On compte les couples selon le cardinal $k$ de $B$. Il y a $\dbinom{n}{k}$ parties $B$ à $k$ éléments, et chacune a $2^k$ parties $A$. D'après la formule du binôme,

$$a = \sum_{k=0}^{n} \binom{n}{k}2^k = (2 + 1)^n = 3^n.$$

**2.** $A \cap B = \emptyset$ si et seulement si $A \subset \overline{B}$, où $\overline{B}$ est le complémentaire de $B$ dans $E$. L'application $(A, B) \mapsto (A, \overline{B})$ est une bijection entre les couples cherchés et ceux de la question 1. Donc $b = a = 3^n$.

**3.** Si $A$, $B$ et $C$ sont deux à deux disjoints et de réunion $E$, alors $A \cap B = \emptyset$ et $C = \overline{A \cup B}$. Réciproquement, si $A \cap B = \emptyset$, le triplet $\big( A, B, \overline{A \cup B} \big)$ convient. Le triplet est donc déterminé par le couple $(A, B)$ de la question 2 : $c = b = 3^n$.

On peut aussi remarquer que choisir un tel triplet revient à ranger chacun des $n$ éléments de $E$ dans l'une des trois parties, ce qui donne $3^n$ choix.
""",
}
