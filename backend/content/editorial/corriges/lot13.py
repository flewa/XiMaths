CORRIGES = {
    r"Limite de $\sum \sin\left(\frac{k}{n}\right) \sin\left(\frac{k}{n^2}\right)$": r"""
**On linéarise le second sinus.** Pour $1 \leqslant k \leqslant n$, $0 \leqslant \dfrac{k}{n^2} \leqslant \dfrac{1}{n}$. Pour $t \geqslant 0$, $|\sin t - t| \leqslant \dfrac{t^3}{6}$, donc

$$\left| \sin\left( \frac{k}{n^2} \right) - \frac{k}{n^2} \right| \leqslant \frac{1}{6n^3}.$$

En multipliant par $\sin\left( \dfrac{k}{n} \right)$, de valeur absolue au plus $1$, puis en sommant sur $k$,

$$\left| u_n - \sum_{k=1}^{n} \frac{k}{n^2} \sin\left( \frac{k}{n} \right) \right| \leqslant n \cdot \frac{1}{6n^3} = \frac{1}{6n^2} \longrightarrow 0.$$

**On reconnaît une somme de Riemann.** La fonction $x \mapsto x \sin x$ est continue sur $[0, 1]$, donc

$$\sum_{k=1}^{n} \frac{k}{n^2} \sin\left( \frac{k}{n} \right) = \frac{1}{n} \sum_{k=1}^{n} \frac{k}{n} \sin\left( \frac{k}{n} \right) \longrightarrow \int_0^1 x \sin x\,\mathrm{d}x = \big[ -x \cos x + \sin x \big]_0^1.$$

La limite de $(u_n)$ est donc $\sin 1 - \cos 1$.
""",
    r"Équivalent de $f$ quand $f(x)\int_0^x f$ a une limite non nulle": r"""
On pose $F(x) = \displaystyle\int_0^x f(t)\,\mathrm{d}t$. Comme $f$ est continue, $F$ est de classe $\mathcal{C}^1$, et l'hypothèse s'écrit $(F^2)'(x) = 2f(x)F(x) \to 2\ell$.

**Équivalent de $F^2$.** On intègre : $F(x)^2 = \displaystyle\int_0^x 2f(t)F(t)\,\mathrm{d}t$. Comme l'intégrande tend vers $2\ell \neq 0$, et que $\displaystyle\int_0^x 2\ell\,\mathrm{d}t$ tend vers l'infini, l'intégration des relations de comparaison donne

$$F(x)^2 \underset{x \to +\infty}{\sim} 2\ell x.$$

En particulier, $\ell > 0$, car $F^2 \geqslant 0$.

**Équivalent de $F$.** Pour $x$ assez grand, $F(x) \neq 0$. $F$ est continue, donc de signe constant $\varepsilon \in \{-1, 1\}$ au voisinage de $+\infty$. Ainsi $F(x) \sim \varepsilon \sqrt{2\ell x}$.

**Conclusion.** $f(x) = \dfrac{f(x)F(x)}{F(x)} \sim \dfrac{\ell}{\varepsilon\sqrt{2\ell x}}$, c'est-à-dire

$$f(x) \underset{x \to +\infty}{\sim} \varepsilon \sqrt{\frac{\ell}{2x}}.$$

Les deux signes sont possibles : si $f$ vérifie l'hypothèse, $-f$ aussi, avec le même $\ell$.
""",
    "Somme d'arctangentes et suite $a_{n+1} = 4a_n - a_{n-1}$": r"""
**1.** On pose $d_n = a_n^2 - a_{n-1}a_{n+1}$. Pour $n = 1$, $d_1 = 1 - 0 = 1$. Pour $n \geqslant 1$,

$$d_{n+1} = a_{n+1}^2 - a_n(4a_{n+1} - a_n) = a_{n+1}(a_{n+1} - 4a_n) + a_n^2 = -a_{n+1}a_{n-1} + a_n^2 = d_n.$$

Donc $d_n = 1$ pour tout $n \geqslant 1$.

**2.** Par récurrence, $a_{n+1} - a_n = 3a_n - a_{n-1} \geqslant 2a_n > 0$ : la suite est strictement croissante, et $a_n > 0$ pour $n \geqslant 1$. On pose $\theta_k = \arctan\left( \dfrac{a_k}{a_{k+1}} \right) \in \left[ 0, \dfrac{\pi}{2} \right[$. Pour $k \geqslant 1$,

$$\tan(\theta_k - \theta_{k-1}) = \frac{\dfrac{a_k}{a_{k+1}} - \dfrac{a_{k-1}}{a_k}}{1 + \dfrac{a_{k-1}}{a_{k+1}}} = \frac{a_k^2 - a_{k-1}a_{k+1}}{a_k(a_{k+1} + a_{k-1})} = \frac{1}{4a_k^2}.$$

Comme $\theta_k - \theta_{k-1} \in \left] -\dfrac{\pi}{2}, \dfrac{\pi}{2} \right[$, $\arctan\left( \dfrac{1}{4a_k^2} \right) = \theta_k - \theta_{k-1}$. La somme est télescopique, et $\theta_0 = 0$ :

$$S_n = \arctan\left( \frac{a_n}{a_{n+1}} \right).$$

**3.** L'équation caractéristique $r^2 = 4r - 1$ a pour racines $2 \pm \sqrt{3}$. Avec $a_0 = 0$ et $a_1 = 1$, $a_n = \dfrac{(2 + \sqrt{3})^n - (2 - \sqrt{3})^n}{2\sqrt{3}}$. Comme $0 < 2 - \sqrt{3} < 1$, $\dfrac{a_n}{a_{n+1}} \to \dfrac{1}{2 + \sqrt{3}} = 2 - \sqrt{3}$. Or

$$\tan \frac{\pi}{12} = \tan\left( \frac{\pi}{3} - \frac{\pi}{4} \right) = \frac{\sqrt{3} - 1}{1 + \sqrt{3}} = 2 - \sqrt{3}.$$

Donc $S_n \to \dfrac{\pi}{12}$.
""",
    r"Nature de la série des restes de $\sum (-1)^k/\sqrt{k}$": r"""
**1.** La fonction $\varphi : x \mapsto \dfrac{1}{\sqrt{x}}$ est convexe sur $\R_+^*$, car $\varphi''(x) = \dfrac{3}{4}x^{-5/2} > 0$. Comme $x + 1$ est le milieu de $x$ et $x + 2$, $\varphi(x + 1) \leqslant \dfrac{\varphi(x) + \varphi(x + 2)}{2}$.

**2.** La suite $\left( \dfrac{1}{\sqrt{k}} \right)$ est décroissante et tend vers $0$. D'après le théorème des séries alternées, $\displaystyle\sum \frac{(-1)^k}{\sqrt{k}}$ converge, et $R_n$ est bien défini.

**3.** On écrit $R_n = (-1)^n r_n$, avec $r_n = \displaystyle\sum_{j=0}^{+\infty} \frac{(-1)^j}{\sqrt{n + j}}$. On montre que le théorème des séries alternées s'applique à $\displaystyle\sum (-1)^n r_n$.

- **Encadrement.** Une série alternée a le signe de son premier terme, et sa valeur absolue est majorée par celle de ce terme : $0 \leqslant r_n \leqslant \dfrac{1}{\sqrt{n}}$. Donc $r_n \to 0$.
- **Décroissance.** On pose $\delta_k = \dfrac{1}{\sqrt{k}} - \dfrac{1}{\sqrt{k + 1}} > 0$. Alors

$$r_n - r_{n+1} = \sum_{j=0}^{+\infty} (-1)^j \delta_{n+j}.$$

D'après la question 1, $\delta_k - \delta_{k+1} \geqslant 0$. De plus, $\delta_k \to 0$. C'est donc encore une somme alternée, du signe de son premier terme : $r_n - r_{n+1} \geqslant 0$.

La série $\displaystyle\sum R_n$ converge.
""",
    r"Convexité par l'inégalité $f\left(\frac{x + y}{2}\right) \leqslant \frac{1}{y - x}\int_x^y f$": r"""
Pour $x < y$, on pose $m = \dfrac{x + y}{2}$ et $h = \dfrac{y - x}{2}$. En posant $t = m + s$ puis en regroupant $s$ et $-s$,

$$\frac{1}{y - x}\int_x^y f(t)\,\mathrm{d}t = \frac{1}{2h}\int_{-h}^{h} f(m + s)\,\mathrm{d}s = \frac{1}{h}\int_0^h \frac{f(m + s) + f(m - s)}{2}\,\mathrm{d}s.$$

**Si $f$ est convexe**, $\dfrac{f(m + s) + f(m - s)}{2} \geqslant f(m)$. En intégrant, on obtient l'inégalité.

**Réciproquement**, on suppose l'inégalité vraie, et $f$ non convexe. Il existe $a < b$ tels que le graphe de $f$ passe strictement au-dessus de la corde sur $[a, b]$ en au moins un point. On note $L$ la fonction affine qui coïncide avec $f$ en $a$ et en $b$, et $g = f - L$. Alors

- $g$ est continue, $g(a) = g(b) = 0$, et $M = \displaystyle\max_{[a, b]} g > 0$ ;
- $g$ vérifie la même inégalité que $f$, car il y a égalité pour les fonctions affines.

Soit $c$ le plus petit point de $[a, b]$ où $g$ prend la valeur $M$. On a $c \in \,]a, b[$. Soit $h > 0$ tel que $[c - h, c + h] \subset [a, b]$. L'inégalité entre $c - h$ et $c + h$ donne

$$M = g(c) \leqslant \frac{1}{2h}\int_{c-h}^{c+h} g(t)\,\mathrm{d}t, \qquad \text{donc} \qquad \int_{c-h}^{c+h} (M - g(t))\,\mathrm{d}t \leqslant 0.$$

La fonction $M - g$ est continue et positive sur cet intervalle : elle y est nulle. Donc $g(c - h) = M$, ce qui contredit la minimalité de $c$. Ainsi $f$ est convexe.
""",
    "L'équation fonctionnelle $f(x) + f(y) = f(x + y + xy)$": r"""
On remarque que $1 + x + y + xy = (1 + x)(1 + y)$.

**1.** On calcule $1 + x_n = \dfrac{2n^2 + 5n + 3}{(n + 2)(2n + 1)} = \dfrac{(n + 1)(2n + 3)}{(n + 2)(2n + 1)}$ et $1 + y_n = \dfrac{2n + 1}{n + 1}$. Donc

$$1 + x_n + y_n + x_n y_n = \frac{2n + 3}{n + 2} = 1 + \frac{n + 1}{n + 2}, \qquad \text{soit} \qquad x_n + y_n + x_n y_n = y_{n+1}.$$

La relation $(*)$ donne $f(x_n) = f(y_{n+1}) - f(y_n)$. La somme est télescopique : $\displaystyle\sum_{n=0}^{N} f(x_n) = f(y_{N+1}) - f(y_0)$. Or $y_0 = 0$, et $f(0) = 0$ en prenant $x = y = 0$ dans $(*)$. Comme $y_N \to 1$ et que $f$ est continue, la série converge et

$$\sum_{n=0}^{+\infty} f(x_n) = f(1).$$

**2.** Pour $x \in I$ fixé, on intègre $(*)$ par rapport à $y$ sur $[0, 1]$, puis on pose $u = x + (1 + x)y$ :

$$f(x) + \int_0^1 f(y)\,\mathrm{d}y = \int_0^1 f\big( x + (1 + x)y \big)\,\mathrm{d}y = \frac{1}{1 + x}\int_x^{1 + 2x} f(u)\,\mathrm{d}u.$$

Comme $f$ est continue, le membre de droite est une fonction dérivable de $x$. Donc $f$ est dérivable.

**3.** On dérive $(*)$ par rapport à $y$, puis on prend $y = 0$ : $f'(0) = (1 + x)f'(x)$. En posant $c = f'(0)$, $f'(x) = \dfrac{c}{1 + x}$. Comme $f(0) = 0$, $f(x) = c\ln(1 + x)$.

Réciproquement, ces fonctions sont continues et vérifient $(*)$, car $\ln\big( (1 + x)(1 + y) \big) = \ln(1 + x) + \ln(1 + y)$. Les solutions sont les $x \mapsto c\ln(1 + x)$, avec $c \in \R$.
""",
    r"Somme des inverses des nombres premiers jusqu'à $n$ : terme en $\ln(\ln n)$": r"""
**1.** Soient $(u_n)$ une suite réelle et $(v_n)$ une suite positive.

- Si $\displaystyle\sum v_n$ converge et $u_n = O(v_n)$, alors $\displaystyle\sum u_n$ converge et $\displaystyle\sum_{k=n+1}^{+\infty} u_k = O\left( \sum_{k=n+1}^{+\infty} v_k \right)$.
- Si $\displaystyle\sum v_n$ diverge et $u_n = O(v_n)$, alors $\displaystyle\sum_{k=0}^{n} u_k = O\left( \sum_{k=0}^{n} v_k \right)$.

Les mêmes énoncés sont vrais avec $o$ et avec $\sim$.

**2.** Le logarithme est croissant, donc $\displaystyle\int_{k-1}^{k} \ln t\,\mathrm{d}t \leqslant \ln k \leqslant \int_k^{k+1} \ln t\,\mathrm{d}t$. En sommant, $\displaystyle\int_1^n \ln t\,\mathrm{d}t \leqslant \sum_{k=1}^{n} \ln k \leqslant \int_1^n \ln t\,\mathrm{d}t + \ln n$. Or $\displaystyle\int_1^n \ln t\,\mathrm{d}t = n\ln n - n + 1$.

**3.** $A$ est constante, égale à $A(j)$, sur $[j, j + 1[$. Donc

$$\int_2^n b'(t)A(t)\,\mathrm{d}t = \sum_{j=2}^{n-1} A(j)\big( b(j + 1) - b(j) \big) = \sum_{j=3}^{n} A(j - 1)b(j) - \sum_{j=2}^{n-1} A(j)b(j).$$

En posant $A(1) = 0$, on obtient $A(n)b(n) - \displaystyle\int_2^n b'(t)A(t)\,\mathrm{d}t = \sum_{j=2}^{n} \big( A(j) - A(j - 1) \big)b(j) = \sum_{j=2}^{n} a_j b(j)$.

**4.** On applique la question 3 avec $a_k = \dfrac{\ln k}{k}$ si $k$ est premier, $a_k = 0$ sinon, et $b(t) = \dfrac{1}{\ln t}$. Alors $A(t) = \ln t + R(t)$ et $b'(t) = -\dfrac{1}{t(\ln t)^2}$. Donc

$$\sum_{p \in \mathcal{P},\, p \leqslant n} \frac{1}{p} = \frac{\ln n + R(n)}{\ln n} + \int_2^n \frac{\ln t + R(t)}{t(\ln t)^2}\,\mathrm{d}t.$$

On conclut avec $\displaystyle\int_2^n \frac{\mathrm{d}t}{t\ln t} = \ln(\ln n) - \ln(\ln 2)$.

**5.** Soit $M$ un majorant de $|R|$. Comme $\dfrac{1}{t(\ln t)^2}$ a pour primitive $-\dfrac{1}{\ln t}$, l'intégrale $\displaystyle\int_2^{+\infty} \frac{R(t)}{t(\ln t)^2}\,\mathrm{d}t$ converge absolument, et

$$\left| \int_n^{+\infty} \frac{R(t)}{t(\ln t)^2}\,\mathrm{d}t \right| \leqslant \frac{M}{\ln n}.$$

De plus, $\dfrac{R(n)}{\ln n} = O\left( \dfrac{1}{\ln n} \right)$. Le résultat s'ensuit, avec $C = 1 - \ln(\ln 2) + \displaystyle\int_2^{+\infty} \frac{R(t)}{t(\ln t)^2}\,\mathrm{d}t$.
""",
    r"Somme de la série de terme général $\frac{(-1)^n}{n} \left\lfloor \frac{\ln n}{\ln 2} \right\rfloor$": r"""
**1.** La série converge absolument. Pour $n \geqslant 2$, $\displaystyle\sum_{k=n}^{+\infty} \frac{1}{k^2} \leqslant \int_{n-1}^{+\infty} \frac{\mathrm{d}t}{t^2} = \frac{1}{n - 1}$, donc $\displaystyle\sum_{k=n}^{+\infty} u_k = O\left( \frac{1}{n} \right)$.

**2.** On note $H_n = \displaystyle\sum_{k=1}^{n} \frac{1}{k}$ et $w_n = H_n - \ln n$. Alors $w_n - w_{n-1} = \dfrac{1}{n} + \ln\left( 1 - \dfrac{1}{n} \right) = O\left( \dfrac{1}{n^2} \right)$. Donc $(w_n)$ converge vers un réel $\gamma$, et $w_n - \gamma = -\displaystyle\sum_{k=n+1}^{+\infty} (w_k - w_{k-1}) = O\left( \frac{1}{n} \right)$ d'après la question 1.

**3.** Pour $2^p \leqslant n < 2^{p+1}$, $\left\lfloor \dfrac{\ln n}{\ln 2} \right\rfloor = p$. On pose $B_p = \displaystyle\sum_{n=1}^{2^p - 1} \frac{(-1)^n}{n}$ et $S_N = \displaystyle\sum_{n=2}^{N} u_n$. Alors

$$S_{2^P - 1} = \sum_{p=1}^{P-1} p(B_{p+1} - B_p) = (P - 1)B_P - \sum_{p=1}^{P-1} B_p.$$

**Calcul de $B_p$.** On sépare les termes pairs : $\displaystyle\sum_{n=1}^{2m} \frac{(-1)^n}{n} = 2\sum_{j=1}^{m} \frac{1}{2j} - H_{2m} = H_m - H_{2m}$. Avec $m = 2^{p-1}$, $B_p = H_{2^{p-1}} - H_{2^p} - \dfrac{1}{2^p}$. D'après la question 2, $B_p + \ln 2 = O\left( \dfrac{1}{2^p} \right)$.

**Limite de $S_{2^P - 1}$.** On écrit $S_{2^P - 1} = (P - 1)(B_P + \ln 2) - \displaystyle\sum_{p=1}^{P-1} (B_p + \ln 2)$. Le premier terme tend vers $0$. Pour le second, la somme est télescopique :

$$\sum_{p=1}^{K} (B_p + \ln 2) = (1 - H_{2^K}) - \left( 1 - \frac{1}{2^K} \right) + K\ln 2 = -\left( H_{2^K} - \ln 2^K \right) + \frac{1}{2^K} \longrightarrow -\gamma.$$

Donc $S_{2^P - 1} \to \gamma$.

**Toutes les sommes partielles.** Si $2^P \leqslant N < 2^{P+1}$, $S_N - S_{2^P - 1} = P\displaystyle\sum_{n=2^P}^{N} \frac{(-1)^n}{n}$. Cette somme alternée est majorée par son premier terme, donc $|S_N - S_{2^P - 1}| \leqslant \dfrac{P}{2^P} \to 0$.

La série converge, et $\displaystyle\sum_{n=2}^{+\infty} u_n = \gamma$.
""",
    "Suites équiréparties et critère de Weyl": r"""
Pour $f : [0, 1] \to \C$, on note $M_n(f) = \dfrac{1}{n}\displaystyle\sum_{k=1}^{n} f(u_k)$. L'équirépartition s'écrit $M_n(\mathbf{1}_{]\alpha, \beta[}) \to \beta - \alpha$.

**1. Densité.** Soient $\alpha < \beta$ dans $[0, 1]$. La limite $\beta - \alpha$ est strictement positive, donc $]\alpha, \beta[$ contient des termes de la suite.

**Divergence.** Si $u_n \to \ell$, on choisit $\alpha < \beta$ dans $[0, 1]$ tels que $\ell \notin [\alpha, \beta]$. L'intervalle $]\alpha, \beta[$ ne contient qu'un nombre fini de termes, donc $M_n(\mathbf{1}_{]\alpha, \beta[}) \to 0 \neq \beta - \alpha$ : c'est contradictoire.

**2. (i) ⟹ (ii).** Pour $c \in [0, 1]$, les intervalles $]0, c[$ et $]c, 1[$ ont des proportions de limites $c$ et $1 - c$, de somme $1$. Donc $M_n(\mathbf{1}_{\{c\}}) \to 0$. Par linéarité, $M_n(\varphi) \to \displaystyle\int_0^1 \varphi$ pour toute fonction $\varphi$ en escalier.

Soient $f$ continue à valeurs réelles et $\varepsilon > 0$. Il existe $\varphi$ en escalier telle que $|f - \varphi| \leqslant \varepsilon$ sur $[0, 1]$. Alors

$$\left| M_n(f) - \int_0^1 f \right| \leqslant 2\varepsilon + \left| M_n(\varphi) - \int_0^1 \varphi \right| \leqslant 3\varepsilon \quad \text{pour } n \text{ assez grand}.$$

Pour $f$ à valeurs complexes, on sépare parties réelle et imaginaire.

**(ii) ⟹ (iii).** On prend $f(t) = e^{2\pi i m t}$, dont l'intégrale sur $[0, 1]$ est nulle.

**(iii) ⟹ (i).** Par conjugaison et linéarité, $M_n(P) \to \displaystyle\int_0^1 P$ pour tout polynôme trigonométrique $P$, de période $1$. D'après le théorème de Weierstrass trigonométrique, toute fonction continue $1$-périodique est limite uniforme de tels polynômes. En raisonnant comme ci-dessus, $M_n(f) \to \displaystyle\int_0^1 f$ pour toute fonction $f$ continue et $1$-périodique.

Soient $\alpha < \beta$ dans $[0, 1]$ et $0 < \varepsilon < \dfrac{\beta - \alpha}{2}$. On encadre $\mathbf{1}_{]\alpha, \beta[}$ sur $[0, 1]$ par deux fonctions continues $1$-périodiques, affines par morceaux :

- $f^-$, nulle hors de $]\alpha, \beta[$ (modulo $1$) et égale à $1$ sur $[\alpha + \varepsilon, \beta - \varepsilon]$ ;
- $f^+(x) = \max\left( 0, \ 1 - \dfrac{\delta(x)}{\varepsilon} \right)$, où $\delta(x)$ est la distance de $x$ à $[\alpha, \beta] + \Z$.

Leurs intégrales vérifient $\displaystyle\int_0^1 f^- \geqslant \beta - \alpha - \varepsilon$ et $\displaystyle\int_0^1 f^+ \leqslant \beta - \alpha + \varepsilon$. Comme $M_n(f^-) \leqslant M_n(\mathbf{1}_{]\alpha, \beta[}) \leqslant M_n(f^+)$, on a, pour $n$ assez grand,

$$\beta - \alpha - 2\varepsilon \leqslant M_n(\mathbf{1}_{]\alpha, \beta[}) \leqslant \beta - \alpha + 2\varepsilon.$$

Donc $(u_n)$ est équirépartie.
""",
    r"Convergence de la série de terme général $\sin(\pi e\, n!)$": r"""
**On sépare la partie entière.** Comme $e = \displaystyle\sum_{k=0}^{+\infty} \frac{1}{k!}$, on écrit $e\,n! = N_n + r_n$, avec

$$N_n = \sum_{k=0}^{n} \frac{n!}{k!} \in \N, \qquad r_n = \sum_{k=n+1}^{+\infty} \frac{n!}{k!}.$$

**Parité de $N_n$.** Pour $k \leqslant n - 2$, $\dfrac{n!}{k!}$ est un multiple de $n(n - 1)$, qui est pair. Les termes $k = n - 1$ et $k = n$ valent $n$ et $1$. Donc $N_n$ a la parité de $n + 1$, et

$$\sin(\pi e\,n!) = \sin(\pi N_n + \pi r_n) = (-1)^{n+1}\sin(\pi r_n).$$

**Développement de $r_n$.** Le premier terme est $\dfrac{1}{n + 1}$. Pour $k \geqslant n + 2$, $\dfrac{n!}{k!} \leqslant \dfrac{1}{(n + 1)^{k-n}}$, donc

$$0 \leqslant r_n - \frac{1}{n + 1} \leqslant \sum_{j=2}^{+\infty} \frac{1}{(n + 1)^j} = \frac{1}{n(n + 1)}.$$

Ainsi $r_n = \dfrac{1}{n} + O\left( \dfrac{1}{n^2} \right)$, et $\sin(\pi r_n) = \dfrac{\pi}{n} + O\left( \dfrac{1}{n^2} \right)$.

**Conclusion.** Le terme général est $\dfrac{(-1)^{n+1}\pi}{n} + O\left( \dfrac{1}{n^2} \right)$. La série de terme général $\dfrac{(-1)^{n+1}\pi}{n}$ converge, d'après le théorème des séries alternées. Le reste est le terme général d'une série absolument convergente. Donc $\displaystyle\sum \sin(\pi e\,n!)$ converge.

Elle ne converge pas absolument, car $|\sin(\pi e\,n!)| \sim \dfrac{\pi}{n}$.
""",
    r"Séries $\sum d(n)/n^\alpha$ et $\sum \varphi(n)/n^\alpha$ avec la fonction zêta": r"""
**1.** La famille $\left( \dfrac{1}{(ab)^{\alpha}} \right)_{(a, b) \in (\N^*)^2}$ est positive, et sa somme est

$$\sum_{a=1}^{+\infty} \sum_{b=1}^{+\infty} \frac{1}{a^{\alpha} b^{\alpha}} = \zeta(\alpha)^2 < +\infty.$$

Elle est sommable. On regroupe les couples selon la valeur du produit $n = ab$. Pour $n$ fixé, le couple est déterminé par le diviseur $a$ de $n$, donc il y en a $d(n)$. Le théorème de sommation par paquets donne $\displaystyle\sum_{n=1}^{+\infty} \frac{d(n)}{n^{\alpha}} = \zeta(\alpha)^2$.

**2. Une identité.** Pour $n \in \N^*$, $\displaystyle\sum_{d \mid n} \varphi(d) = n$. En effet, on écrit les $n$ fractions $\dfrac{1}{n}, \dfrac{2}{n}, \dots, \dfrac{n}{n}$ sous forme irréductible : les dénominateurs sont les diviseurs $d$ de $n$, et chacun apparaît $\varphi(d)$ fois.

**Convergence.** $0 \leqslant \dfrac{\varphi(n)}{n^{\alpha}} \leqslant \dfrac{1}{n^{\alpha - 1}}$, terme général d'une série convergente car $\alpha > 2$.

**Produit.** La famille $\left( \dfrac{\varphi(a)}{(ab)^{\alpha}} \right)_{(a, b) \in (\N^*)^2}$ est positive et sommable. On regroupe selon $n = ab$ :

$$\zeta(\alpha)\sum_{a=1}^{+\infty} \frac{\varphi(a)}{a^{\alpha}} = \sum_{n=1}^{+\infty} \frac{1}{n^{\alpha}} \sum_{a \mid n} \varphi(a) = \sum_{n=1}^{+\infty} \frac{n}{n^{\alpha}} = \zeta(\alpha - 1).$$

Comme $\zeta(\alpha) > 0$, on divise.
""",
    r"Développement asymptotique de $\sum_{k=1}^n \ln(n + k)$": r"""
On reconnaît un quotient de factorielles :

$$\sum_{k=1}^{n} \ln(n + k) = \ln\big( (n + 1)(n + 2) \cdots (2n) \big) = \ln\left( \frac{(2n)!}{n!} \right).$$

La formule de Stirling s'écrit $\ln(m!) = m\ln m - m + \dfrac{1}{2}\ln(2\pi m) + o(1)$. On l'applique à $m = 2n$ et à $m = n$ :

$$\ln((2n)!) = 2n\ln n + 2n\ln 2 - 2n + \frac{1}{2}\ln(4\pi n) + o(1),$$

$$\ln(n!) = n\ln n - n + \frac{1}{2}\ln(2\pi n) + o(1).$$

Par différence,

$$\sum_{k=1}^{n} \ln(n + k) = n\ln n + (2\ln 2 - 1)n + \frac{\ln 2}{2} + o(1).$$

Donc $a = 2\ln 2 - 1$ et $b = \dfrac{\ln 2}{2}$ conviennent.
""",
    r"Suites définies par la fonction $x \mapsto \int_0^x e^{t^2}\,\mathrm{d}t$": r"""
**1.** $F$ est impaire, de classe $\mathcal{C}^{\infty}$, et $F'(x) = e^{x^2} \geqslant 1$. Elle est strictement croissante, de limites $\pm\infty$ : c'est une bijection de $\R$ sur $\R$. Son graphe est tangent à la droite $y = x$ en $0$, et se trouve au-dessus de cette droite pour $x > 0$. $F$ est convexe sur $\R_+$, car $F''(x) = 2xe^{x^2}$. Le graphe de $F^{-1}$ est son symétrique par rapport à la droite $y = x$.

**Équivalent de $F$.** Sur $[1, +\infty[$, $x \mapsto \dfrac{e^{x^2}}{2x}$ a pour dérivée $e^{x^2}\left( 1 - \dfrac{1}{2x^2} \right) \sim e^{x^2}$. Comme $\displaystyle\int_1^{+\infty} e^{t^2}\,\mathrm{d}t$ diverge, on peut intégrer cet équivalent : $F(x) \sim \dfrac{e^{x^2}}{2x}$.

**Équivalent de $F^{-1}$.** Soit $x = F^{-1}(y)$, qui tend vers $+\infty$ avec $y$. Alors $\ln y = \ln F(x) = x^2 - \ln(2x) + o(1) \sim x^2$. Donc $F^{-1}(y) \sim \sqrt{\ln y}$.

**2.** $F$ est bijective, donc $u_n = F^{-1}(F(n) + 1)$ est l'unique solution. On a $u_n > n$, donc $u_n \to +\infty$. D'après l'égalité des accroissements finis, et comme $F'$ est croissante sur $\R_+$,

$$1 = F(u_n) - F(n) \geqslant (u_n - n)e^{n^2}, \qquad \text{donc} \qquad 0 < u_n - n \leqslant e^{-n^2}.$$

Ainsi $u_n \sim n$.

**3.** De même, $v_n = F^{-1}(F(n) + n)$ est l'unique solution, et $v_n \geqslant n$, donc $v_n \to +\infty$. L'accroissement donne

$$(v_n - n)e^{n^2} \leqslant n \leqslant (v_n - n)e^{v_n^2}.$$

La première inégalité montre que $0 \leqslant v_n - n \leqslant ne^{-n^2} \to 0$. Donc $v_n \sim n$.

On peut être plus précis : $v_n^2 - n^2 = (v_n - n)(v_n + n) \to 0$, donc l'encadrement donne $v_n - n \sim ne^{-n^2}$.
""",
    "Si $f^2$ et $f''^2$ sont intégrables, alors $f'^2$ l'est aussi": r"""
**1.** On note $L$ la limite de $ff'$. Alors $(f^2)' = 2ff' \to 2L$. Si $L < 0$ ou $L = -\infty$, il existe $c > 0$ tel que $(f^2)' \leqslant -c$ au voisinage de $+\infty$, donc $f^2 \to -\infty$, ce qui est impossible. Donc $L > 0$ ou $L = +\infty$, et de même $(f^2)' \geqslant c > 0$ au voisinage de $+\infty$ : $f^2 \to +\infty$.

**2.** Comme $|ff''| \leqslant \dfrac{f^2 + f''^2}{2}$, $ff''$ est intégrable sur $\R$. Pour $x \geqslant 0$, on intègre par parties :

$$\int_0^x f'^2 = f(x)f'(x) - f(0)f'(0) - \int_0^x ff''.$$

**$f'^2$ est intégrable sur $\R_+$.** Sinon, le membre de gauche tendrait vers $+\infty$, donc $ff' \to +\infty$. D'après la question 1, $f^2 \to +\infty$, ce qui contredit son intégrabilité. En appliquant ce résultat à $x \mapsto f(-x)$, $f'^2$ est intégrable sur $\R$.

**Inégalité.** L'égalité ci-dessus montre que $ff'$ a une limite finie en $+\infty$. Si elle n'était pas nulle, $f^2$ tendrait vers $+\infty$, ce qui est exclu. Donc $ff' \to 0$ en $+\infty$, et de même en $-\infty$. On obtient $\displaystyle\int_{\R} f'^2 = -\int_{\R} ff''$. L'inégalité de Cauchy-Schwarz donne le résultat.

**3. Continuité uniforme.** Pour $x < y$, l'inégalité de Cauchy-Schwarz donne

$$|f(y) - f(x)| = \left| \int_x^y f' \right| \leqslant \sqrt{y - x}\left( \int_{\R} f'^2 \right)^{1/2}.$$

Donc $f$ est uniformément continue.

**Limites.** $ff'$ est intégrable, car $|ff'| \leqslant \dfrac{f^2 + f'^2}{2}$. Donc $f(x)^2 = f(0)^2 + 2\displaystyle\int_0^x ff'$ a une limite finie en $+\infty$. Comme $f^2$ est intégrable, cette limite est $0$. Donc $f \to 0$ en $+\infty$, et de même en $-\infty$.
""",
    r"L'opérateur $f \mapsto \int_x^1 \frac{f(t)}{\sqrt{t - x}}\,\mathrm{d}t$ sur les fonctions continues": r"""
**1.** L'intégrale converge si et seulement si $\alpha < 1$. En effet, pour $\varepsilon \in \,]0, 1[$ et $\alpha \neq 1$, $\displaystyle\int_{\varepsilon}^1 \frac{\mathrm{d}t}{t^{\alpha}} = \frac{1 - \varepsilon^{1-\alpha}}{1 - \alpha}$, qui a une limite finie quand $\varepsilon \to 0$ si et seulement si $1 - \alpha > 0$. Pour $\alpha = 1$, elle vaut $-\ln \varepsilon \to +\infty$.

**2.** Pour $x \in [0, 1[$, la fonction $t \mapsto \dfrac{f(t)}{\sqrt{t - x}}$ est continue sur $]x, 1]$ et majorée en valeur absolue par $\dfrac{\|f\|_{\infty}}{\sqrt{t - x}}$, intégrable d'après la question 1 avec $\alpha = \dfrac{1}{2}$.

**3.** On pose $t = x + (1 - x)s$ :

$$Af(x) = \sqrt{1 - x}\; G(x), \qquad G(x) = \int_0^1 \frac{f\big( x + (1 - x)s \big)}{\sqrt{s}}\,\mathrm{d}s.$$

Cette formule est encore vraie pour $x = 1$. L'intégrande est continue en $x$, et majorée par $\dfrac{\|f\|_{\infty}}{\sqrt{s}}$, intégrable et indépendante de $x$. D'après le théorème de continuité sous l'intégrale, $G$ est continue sur $[0, 1]$, donc $Af$ aussi.

**4.** $A$ est linéaire. Comme $\displaystyle\int_0^1 \frac{\mathrm{d}s}{\sqrt{s}} = 2$, $|Af(x)| \leqslant 2\sqrt{1 - x}\,\|f\|_{\infty} \leqslant 2\|f\|_{\infty}$. Donc $A$ est continu, de norme au plus $2$. Pour $f = 1$, $\|f\|_{\infty} = 1$ et $Af(0) = 2$. La norme subordonnée de $A$ est $2$.

**5.** Si $f$ est de classe $\mathcal{C}^1$, la dérivée de l'intégrande par rapport à $x$ est $\dfrac{(1 - s)f'\big( x + (1 - x)s \big)}{\sqrt{s}}$, majorée par $\dfrac{\|f'\|_{\infty}}{\sqrt{s}}$. Donc $G$ est de classe $\mathcal{C}^1$ sur $[0, 1]$, et $Af$ est de classe $\mathcal{C}^1$ sur $[0, 1[$.

**En $1$.** $\dfrac{Af(x) - Af(1)}{x - 1} = -\dfrac{G(x)}{\sqrt{1 - x}}$, et $G(1) = 2f(1)$.

- Si $f(1) \neq 0$, ce taux tend vers l'infini : $Af$ n'est pas dérivable en $1$.
- Si $f(1) = 0$, $G(1) = 0$, donc $G(x) = O(1 - x)$ et le taux tend vers $0$ : $Af$ est dérivable en $1$, de dérivée nulle.
""",
    r"Intégrale de $\ln(t)\ln(1 - t)$ sur $]0, 1[$": r"""
Pour $t \in \,]0, 1[$, $\ln(1 - t) = -\displaystyle\sum_{n=1}^{+\infty} \frac{t^n}{n}$, donc

$$\ln(t)\ln(1 - t) = \sum_{n=1}^{+\infty} g_n(t), \qquad g_n(t) = -\frac{t^n \ln t}{n} \geqslant 0.$$

**Intégrale de $g_n$.** La fonction $g_n$ se prolonge par continuité sur $[0, 1]$. On intègre par parties :

$$\int_0^1 t^n \ln t\,\mathrm{d}t = \left[ \frac{t^{n+1}}{n + 1}\ln t \right]_0^1 - \int_0^1 \frac{t^n}{n + 1}\,\mathrm{d}t = -\frac{1}{(n + 1)^2}.$$

Donc $\displaystyle\int_0^1 g_n = \frac{1}{n(n + 1)^2}$.

**Interversion.** Les $g_n$ sont continues, positives et intégrables, la série converge simplement vers une fonction continue, et $\displaystyle\sum \int_0^1 |g_n| = \sum \frac{1}{n(n + 1)^2}$ converge. Le théorème d'intégration terme à terme s'applique : la fonction est intégrable, et son intégrale est la somme de cette série.

**Calcul.** On décompose $\dfrac{1}{n(n + 1)^2} = \dfrac{1}{n} - \dfrac{1}{n + 1} - \dfrac{1}{(n + 1)^2}$. La première différence est télescopique, de somme $1$ :

$$\int_0^1 \ln(t)\ln(1 - t)\,\mathrm{d}t = 1 - \left( \frac{\pi^2}{6} - 1 \right) = 2 - \frac{\pi^2}{6}.$$
""",
    r"Équivalent de $\int_0^1 x^\alpha \cos^n\left(\frac{\pi x}{2}\right)\mathrm{d}x$": r"""
**1.** $f'(t) = \tan t \geqslant t$ sur $\left[ 0, \dfrac{\pi}{2} \right[$, car $\tan$ y est convexe et de tangente $y = t$ en $0$. Comme $f(0) = 0$, on intègre : $f(t) \geqslant \dfrac{t^2}{2}$.

**2.** Pour $x \geqslant 0$, on pose $g_n(x) = x^{\alpha}\cos^n\left( \dfrac{\pi x}{2\sqrt{n}} \right)$ si $x \leqslant \sqrt{n}$, et $g_n(x) = 0$ sinon.

- **Limite simple.** À $x$ fixé, $n\ln\cos\left( \dfrac{\pi x}{2\sqrt{n}} \right) \sim -\dfrac{n}{2} \cdot \dfrac{\pi^2 x^2}{4n} = -\dfrac{\pi^2 x^2}{8}$. Donc $g_n(x) \to x^{\alpha}e^{-\pi^2 x^2/8}$.
- **Domination.** D'après la question 1, pour $x < \sqrt{n}$, $\cos^n\left( \dfrac{\pi x}{2\sqrt{n}} \right) = e^{-nf\left( \frac{\pi x}{2\sqrt{n}} \right)} \leqslant e^{-\pi^2 x^2/8}$. Donc $0 \leqslant g_n(x) \leqslant x^{\alpha}e^{-\pi^2 x^2/8}$, qui est intégrable sur $\R_+$.

D'après le théorème de convergence dominée, la limite est $J = \displaystyle\int_0^{+\infty} x^{\alpha}e^{-\pi^2 x^2/8}\,\mathrm{d}x$.

**3.** On pose $x = \dfrac{y}{\sqrt{n}}$ dans $I_n$ :

$$I_n = \frac{1}{n^{(\alpha + 1)/2}}\int_0^{\sqrt{n}} y^{\alpha}\cos^n\left( \frac{\pi y}{2\sqrt{n}} \right)\mathrm{d}y \sim \frac{J}{n^{(\alpha + 1)/2}},$$

car $J > 0$. Avec $u = \dfrac{\pi^2 x^2}{8}$, on peut exprimer $J$ à l'aide de la fonction $\Gamma$ : $J = \dfrac{1}{2}\left( \dfrac{2\sqrt{2}}{\pi} \right)^{\alpha + 1}\Gamma\left( \dfrac{\alpha + 1}{2} \right)$.
""",
    r"Convergence de $\int_0^{+\infty} \cos(P(t))\,\mathrm{d}t$ pour un polynôme $P$": r"""
**1. Changement de variable.** Si $\varphi : \,]a, b[\, \to \,]c, d[$ est bijective, strictement croissante et de classe $\mathcal{C}^1$, et si $f$ est continue sur $]c, d[$, alors $\displaystyle\int_c^d f(t)\,\mathrm{d}t$ et $\displaystyle\int_a^b f(\varphi(u))\varphi'(u)\,\mathrm{d}u$ sont de même nature, et égales en cas de convergence. On a un énoncé analogue pour $\varphi$ décroissante.

**Intégration par parties.** Si $f$ et $g$ sont de classe $\mathcal{C}^1$ sur $]a, b[$ et si $fg$ a des limites finies en $a$ et en $b$, alors $\displaystyle\int_a^b f'g$ et $\displaystyle\int_a^b fg'$ sont de même nature, et, en cas de convergence, $\displaystyle\int_a^b f'g = [fg]_a^b - \int_a^b fg'$.

**2.** Comme $\cos$ est paire, on peut supposer le coefficient dominant de $P$ strictement positif. $P'$ et $P''$ sont alors strictement positifs sur un intervalle $[A, +\infty[$, car $\deg P \geqslant 2$, et $P'(t) \to +\infty$. La fonction $t \mapsto \cos(P(t))$ est continue sur $[0, A]$. Sur $[A, +\infty[$, on écrit $\cos(P(t)) = \dfrac{1}{P'(t)} \cdot P'(t)\cos(P(t))$ et on intègre par parties :

$$\int_A^x \cos(P(t))\,\mathrm{d}t = \left[ \frac{\sin(P(t))}{P'(t)} \right]_A^x + \int_A^x \frac{P''(t)}{P'(t)^2}\sin(P(t))\,\mathrm{d}t.$$

- Le crochet a une limite finie, car $P'(x) \to +\infty$.
- $\left| \dfrac{P''}{P'^2}\sin(P) \right| \leqslant \dfrac{P''}{P'^2}$, qui est la dérivée de $-\dfrac{1}{P'}$, fonction de limite nulle. La dernière intégrale converge donc absolument.

Ainsi $\displaystyle\int_0^{+\infty} \cos(P(t))\,\mathrm{d}t$ converge.

**3.** Comme $|\cos u| \leqslant 1$, $|\cos u| \geqslant \cos^2 u$. Donc

$$|\cos(t^2)| \geqslant \cos^2(t^2) = \frac{1}{2} + \frac{\cos(2t^2)}{2}.$$

D'après la question 2, $\displaystyle\int_0^{+\infty} \cos(2t^2)\,\mathrm{d}t$ converge, alors que $\displaystyle\int_0^{+\infty} \frac{\mathrm{d}t}{2}$ diverge. Donc $\displaystyle\int_0^{+\infty} |\cos(t^2)|\,\mathrm{d}t$ diverge.
""",
}
