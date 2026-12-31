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
}
