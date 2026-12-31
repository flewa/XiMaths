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
    "Inverser la dérivée seconde par un noyau intégral": r"""
**1.** $\Delta$ est linéaire.

**Injectivité.** Si $f'' = 0$, $f$ est affine. Comme $f(0) = f(1) = 0$, $f = 0$.

**Surjectivité.** Soit $g \in F$. La fonction $h : x \mapsto \displaystyle\int_0^x (x - t)g(t)\,\mathrm{d}t = x\int_0^x g(t)\,\mathrm{d}t - \int_0^x tg(t)\,\mathrm{d}t$ a pour dérivée $\displaystyle\int_0^x g(t)\,\mathrm{d}t$, donc $h'' = g$ et $h(0) = 0$. On pose $f(x) = h(x) - xh(1)$. Alors $f \in E$ et $f'' = g$.

**2.** On coupe l'intégrale en $x$ :

$$G(x) = x\int_0^x g(t)\,\mathrm{d}t - \int_0^x tg(t)\,\mathrm{d}t + \int_x^1 tg(t)\,\mathrm{d}t - x\int_x^1 g(t)\,\mathrm{d}t.$$

Chaque terme est de classe $\mathcal{C}^1$. En dérivant, les termes en $xg(x)$ se compensent :

$$G'(x) = \int_0^x g(t)\,\mathrm{d}t - \int_x^1 g(t)\,\mathrm{d}t, \qquad G''(x) = 2g(x).$$

Donc $G$ est de classe $\mathcal{C}^2$.

**3.** D'après la question 2, $f = \Delta^{-1}(g)$ et $\dfrac{G}{2}$ diffèrent d'une fonction affine. Comme $f$ s'annule en $0$ et en $1$,

$$f(x) = \frac{1}{2}\big( G(x) - (1 - x)G(0) - xG(1) \big).$$

Or $G(0) = \displaystyle\int_0^1 tg(t)\,\mathrm{d}t$ et $G(1) = \displaystyle\int_0^1 (1 - t)g(t)\,\mathrm{d}t$. Donc

$$k(x, t) = \frac{1}{2}\big( |x - t| - (1 - x)t - x(1 - t) \big) = \begin{cases} -t(1 - x) & \text{si } t \leqslant x \\ -x(1 - t) & \text{si } t \geqslant x. \end{cases}$$
""",
    r"Éléments propres de l'opérateur à noyau $\min(x, t)$": r"""
**1.** On coupe l'intégrale en $x$ :

$$\phi(f)(x) = \int_0^x tf(t)\,\mathrm{d}t + x\int_x^1 f(t)\,\mathrm{d}t.$$

$\phi(f)$ est donc de classe $\mathcal{C}^1$, en particulier continue, et $\phi$ est linéaire : c'est un endomorphisme de $E$.

**2. Dérivées de $\phi(f)$.** $\phi(f)'(x) = xf(x) + \displaystyle\int_x^1 f(t)\,\mathrm{d}t - xf(x) = \int_x^1 f(t)\,\mathrm{d}t$. Donc $\phi(f)$ est de classe $\mathcal{C}^2$, et

$$\phi(f)'' = -f, \qquad \phi(f)(0) = 0, \qquad \phi(f)'(1) = 0.$$

**$0$ n'est pas valeur propre** : si $\phi(f) = 0$, alors $f = -\phi(f)'' = 0$.

**Équation pour $\lambda \neq 0$.** Si $\phi(f) = \lambda f$, alors $f$ est de classe $\mathcal{C}^2$ et

$$\lambda f'' = -f, \qquad f(0) = 0, \qquad f'(1) = 0.$$

Réciproquement, si $f$ vérifie ces conditions, $\phi(f) - \lambda f$ a une dérivée seconde nulle, s'annule en $0$ et a une dérivée nulle en $1$ : elle est nulle.

- **Si $\lambda < 0$**, on pose $\omega = \dfrac{1}{\sqrt{-\lambda}}$. Avec $f(0) = 0$, $f(x) = a\operatorname{sh}(\omega x)$, et $f'(1) = a\omega\operatorname{ch}\omega = 0$ impose $a = 0$.
- **Si $\lambda > 0$**, on pose $\omega = \dfrac{1}{\sqrt{\lambda}}$. Avec $f(0) = 0$, $f(x) = a\sin(\omega x)$, et $f'(1) = a\omega\cos\omega$. Il y a une solution non nulle si et seulement si $\cos\omega = 0$, soit $\omega = \dfrac{(2k + 1)\pi}{2}$ avec $k \in \N$.

**Conclusion.** Les valeurs propres de $\phi$ sont les $\lambda_k = \dfrac{4}{(2k + 1)^2\pi^2}$, pour $k \in \N$. Le sous-espace propre associé est la droite dirigée par $x \mapsto \sin\left( \dfrac{(2k + 1)\pi x}{2} \right)$.
""",
    r"Une fonction définie par une intégrale, intégrable sur $]0, +\infty[$": r"""
On pose $h(t) = \dfrac{1}{t(e^{\sqrt{t}} - 1)}$ pour $t > 0$. Cette fonction est continue et strictement positive.

**Définition et continuité.** Par croissances comparées, $t^3 h(t) = \dfrac{t^2}{e^{\sqrt{t}} - 1} \to 0$ en $+\infty$. Donc $h(t) = o\left( \dfrac{1}{t^3} \right)$, et $h$ est intégrable sur $[x, +\infty[$ pour tout $x > 0$. Ainsi $f$ est définie sur $]0, +\infty[$. On écrit

$$f(x) = \int_1^{+\infty} h(t)\,\mathrm{d}t - \int_1^x h(t)\,\mathrm{d}t.$$

$f$ est donc de classe $\mathcal{C}^1$, en particulier continue. De plus, $f \geqslant 0$.

**Intégrabilité en $+\infty$.** Il existe $A > 0$ tel que $h(t) \leqslant \dfrac{1}{t^3}$ pour $t \geqslant A$. Donc, pour $x \geqslant A$, $f(x) \leqslant \displaystyle\int_x^{+\infty} \frac{\mathrm{d}t}{t^3} = \frac{1}{2x^2}$, qui est intégrable sur $[A, +\infty[$.

**Intégrabilité en $0$.** Quand $t \to 0$, $e^{\sqrt{t}} - 1 \sim \sqrt{t}$, donc $h(t) \sim \dfrac{1}{t^{3/2}}$. Cette fonction n'est pas intégrable en $0$ : on peut intégrer l'équivalent, et

$$f(x) \underset{x \to 0}{\sim} \int_x^1 \frac{\mathrm{d}t}{t^{3/2}} = \frac{2}{\sqrt{x}} - 2 \sim \frac{2}{\sqrt{x}}.$$

La fonction $x \mapsto \dfrac{2}{\sqrt{x}}$ est intégrable sur $]0, 1]$, donc $f$ aussi.

Ainsi $f$ est intégrable sur $]0, +\infty[$.
""",
    r"Convergence de $\int_0^{+\infty} \frac{x^\beta}{1 + x^\alpha \sin^2 x}\,\mathrm{d}x$": r"""
**1.** L'intégrande est continue, car $1 + x\sin^2 t > 0$ pour $x > -1$. Elle est symétrique par rapport à $\dfrac{\pi}{2}$, donc $\varphi(x) = 2\displaystyle\int_0^{\pi/2} \frac{\mathrm{d}t}{1 + x\sin^2 t}$. On pose $u = \tan t$, avec $\sin^2 t = \dfrac{u^2}{1 + u^2}$ et $\mathrm{d}t = \dfrac{\mathrm{d}u}{1 + u^2}$ :

$$\varphi(x) = 2\int_0^{+\infty} \frac{\mathrm{d}u}{1 + (1 + x)u^2} = \frac{2}{\sqrt{1 + x}} \cdot \frac{\pi}{2} = \frac{\pi}{\sqrt{1 + x}}.$$

**2.** L'intégrande est continue et positive sur $[0, +\infty[$. L'intégrale converge donc si et seulement si la série de terme général

$$v_n = \int_{n\pi}^{(n+1)\pi} \frac{x^{\beta}}{1 + x^{\alpha}\sin^2 x}\,\mathrm{d}x$$

converge. Pour $x \in [n\pi, (n + 1)\pi]$, on encadre $x^{\alpha}$ et $x^{\beta}$ par leurs valeurs aux bornes. Comme $\sin^2$ est $\pi$-périodique,

$$(n\pi)^{\beta}\,\varphi\big( ((n + 1)\pi)^{\alpha} \big) \leqslant v_n \leqslant ((n + 1)\pi)^{\beta}\,\varphi\big( (n\pi)^{\alpha} \big).$$

D'après la question 1, $\varphi(y) \sim \dfrac{\pi}{\sqrt{y}}$ en $+\infty$. Les deux membres sont équivalents à $\pi(n\pi)^{\beta - \alpha/2}$, donc

$$v_n \sim \pi^{1 + \beta - \alpha/2}\, n^{\beta - \alpha/2}.$$

D'après le critère de Riemann, la série converge si et seulement si $\beta - \dfrac{\alpha}{2} < -1$.

L'intégrale converge si et seulement si $\alpha > 2\beta + 2$.
""",
    r"Intégrale de $\frac{\sin^3 x}{x^2}$ sur $]0, +\infty[$": r"""
**1.** La fonction est continue sur $]0, +\infty[$. En $0$, $\dfrac{\sin^3 x}{x^2} \sim x$ : elle se prolonge par continuité. En $+\infty$, $\left| \dfrac{\sin^3 x}{x^2} \right| \leqslant \dfrac{1}{x^2}$, qui est intégrable. L'intégrale converge absolument.

**2.** Soit $\Psi$ une primitive de $t \mapsto \dfrac{\sin t}{t^2}$ sur $\R_+^*$. Alors $g(x) = \Psi(3x) - \Psi(x)$ est de classe $\mathcal{C}^1$, et

$$g'(x) = \frac{3\sin(3x)}{9x^2} - \frac{\sin x}{x^2} = \frac{\sin(3x) - 3\sin x}{3x^2}.$$

Or $\sin(3x) = 3\sin x - 4\sin^3 x$. Donc $g'(x) = -\dfrac{4}{3} \cdot \dfrac{\sin^3 x}{x^2}$.

**3. En $+\infty$.** $|g(x)| \leqslant \displaystyle\int_x^{3x} \frac{\mathrm{d}t}{t^2} = \frac{2}{3x} \to 0$.

**En $0$.** Pour $t > 0$, $|\sin t - t| \leqslant \dfrac{t^3}{6}$, donc $\left| \dfrac{\sin t}{t^2} - \dfrac{1}{t} \right| \leqslant \dfrac{t}{6}$. Ainsi

$$\left| g(x) - \int_x^{3x} \frac{\mathrm{d}t}{t} \right| \leqslant \int_x^{3x} \frac{t}{6}\,\mathrm{d}t = \frac{2x^2}{3} \longrightarrow 0.$$

Comme $\displaystyle\int_x^{3x} \frac{\mathrm{d}t}{t} = \ln 3$, $g(x) \to \ln 3$.

**4.** On intègre $g'$ sur $]0, +\infty[$ :

$$-\frac{4}{3}I = \int_0^{+\infty} g'(x)\,\mathrm{d}x = 0 - \ln 3, \qquad \text{donc} \qquad I = \frac{3\ln 3}{4}.$$
""",
    "Inégalité de Young pour une fonction croissante et sa réciproque": r"""
**1.** $f^{-1}$ est continue sur $f(\R^+)$. La fonction $h : x \mapsto \displaystyle\int_0^x f(t)\,\mathrm{d}t + \int_0^{f(x)} f^{-1}(t)\,\mathrm{d}t - xf(x)$ est donc de classe $\mathcal{C}^1$, et

$$h'(x) = f(x) + f'(x)f^{-1}(f(x)) - f(x) - xf'(x) = 0.$$

Comme $h(0) = 0$, $h$ est nulle.

**2.** Les points $y_i = f(x_{i,n})$ subdivisent $[0, f(x)]$. Pour $t \in [y_i, y_{i+1}]$, $x_{i,n} \leqslant f^{-1}(t) \leqslant x_{i+1,n} = x_{i,n} + \dfrac{x}{n}$. On intègre et on somme :

$$0 \leqslant \int_0^{f(x)} f^{-1}(t)\,\mathrm{d}t - \sum_{i=0}^{n-1} x_{i,n}(y_{i+1} - y_i) \leqslant \frac{x}{n}\sum_{i=0}^{n-1} (y_{i+1} - y_i) = \frac{xf(x)}{n} \longrightarrow 0.$$

**3.** On transforme cette somme. Comme $x_{i,n} = x_{i+1,n} - \dfrac{x}{n}$,

$$\sum_{i=0}^{n-1} x_{i,n}\big( f(x_{i+1,n}) - f(x_{i,n}) \big) = \sum_{i=0}^{n-1} \big( x_{i+1,n}f(x_{i+1,n}) - x_{i,n}f(x_{i,n}) \big) - \frac{x}{n}\sum_{i=1}^{n} f(x_{i,n}).$$

La première somme est télescopique et vaut $xf(x)$. La seconde est une somme de Riemann, qui tend vers $\displaystyle\int_0^x f(t)\,\mathrm{d}t$. En passant à la limite, avec la question 2, on obtient l'égalité.

**4.** Comme $f$ est bijective, il existe $c \in \R^+$ tel que $b = f(c)$. D'après la question 3, $\displaystyle\int_0^b f^{-1}(t)\,\mathrm{d}t = cf(c) - \int_0^c f(t)\,\mathrm{d}t$. Donc

$$\int_0^a f(t)\,\mathrm{d}t + \int_0^b f^{-1}(t)\,\mathrm{d}t - ab = \int_c^a f(t)\,\mathrm{d}t - (a - c)f(c) = \int_c^a \big( f(t) - f(c) \big)\,\mathrm{d}t.$$

Si $a \geqslant c$, l'intégrande est positive. Si $a \leqslant c$, elle est négative, mais les bornes sont dans l'ordre inverse. Dans les deux cas, l'intégrale est positive.
""",
    "Compter les racines d'un polynôme dans un disque par une intégrale": r"""
**1.** Le nombre $a$ est racine de $P$ de multiplicité $m \in \N^*$ si $(X - a)^m$ divise $P$ et $(X - a)^{m+1}$ ne divise pas $P$. Cela équivaut à

$$P(a) = P'(a) = \dots = P^{(m-1)}(a) = 0 \qquad \text{et} \qquad P^{(m)}(a) \neq 0.$$

**2.** On note $a_1, \dots, a_s$ les racines distinctes de $P$ et $m_1, \dots, m_s$ leurs multiplicités. Alors $\dfrac{P'}{P} = \displaystyle\sum_{j=1}^{s} \frac{m_j}{X - a_j}$.

**3.** Par linéarité, $N_r(P) = \displaystyle\sum_{j=1}^{s} m_j\,\nu(a_j)$, avec, pour $|a| \neq r$,

$$\nu(a) = \frac{1}{2\pi}\int_0^{2\pi} \frac{re^{it}}{re^{it} - a}\,\mathrm{d}t.$$

**Si $|a| < r$**, on écrit $\dfrac{re^{it}}{re^{it} - a} = \dfrac{1}{1 - \frac{a}{r}e^{-it}} = \displaystyle\sum_{k=0}^{+\infty} \left( \frac{a}{r} \right)^k e^{-ikt}$. Comme $\left| \dfrac{a}{r} \right| < 1$, cette série converge normalement par rapport à $t$ : on peut l'intégrer terme à terme. Seul le terme $k = 0$ a une intégrale non nulle, et $\nu(a) = 1$.

**Si $|a| > r$**, on écrit $\dfrac{re^{it}}{re^{it} - a} = -\dfrac{\frac{r}{a}e^{it}}{1 - \frac{r}{a}e^{it}} = -\displaystyle\sum_{k=1}^{+\infty} \left( \frac{r}{a} \right)^k e^{ikt}$. La série converge normalement, et tous ses termes ont une intégrale nulle : $\nu(a) = 0$.

**Conclusion.** $N_r(P)$ est la somme des multiplicités $m_j$ des racines telles que $|a_j| < r$. C'est le nombre de racines de $P$ dans $D(0, r)$, comptées avec multiplicité.
""",
    r"Existence et calcul de $\int_0^{\pi/2} \sqrt{\tan t}\,\mathrm{d}t$": r"""
**Existence.** La fonction est continue sur $\left[ 0, \dfrac{\pi}{2} \right[$. Quand $t \to \dfrac{\pi}{2}$, $\tan t = \dfrac{1}{\tan\left( \frac{\pi}{2} - t \right)} \sim \dfrac{1}{\frac{\pi}{2} - t}$, donc $\sqrt{\tan t} \sim \dfrac{1}{\sqrt{\frac{\pi}{2} - t}}$, qui est intégrable. L'intégrale converge.

**Changement de variable.** On pose $u = \sqrt{\tan t}$, soit $t = \arctan(u^2)$ et $\mathrm{d}t = \dfrac{2u}{1 + u^4}\,\mathrm{d}u$ :

$$I = \int_0^{+\infty} \frac{2u^2}{1 + u^4}\,\mathrm{d}u.$$

**Une symétrie.** En posant $u = \dfrac{1}{v}$, $\displaystyle\int_0^{+\infty} \frac{u^2}{1 + u^4}\,\mathrm{d}u = \int_0^{+\infty} \frac{\mathrm{d}v}{1 + v^4}$. Donc

$$I = \int_0^{+\infty} \frac{1 + u^2}{1 + u^4}\,\mathrm{d}u = \int_0^{+\infty} \frac{1 + \frac{1}{u^2}}{u^2 + \frac{1}{u^2}}\,\mathrm{d}u.$$

**Fin du calcul.** L'application $u \mapsto w = u - \dfrac{1}{u}$ est une bijection strictement croissante de classe $\mathcal{C}^1$ de $]0, +\infty[$ sur $\R$. On a $\mathrm{d}w = \left( 1 + \dfrac{1}{u^2} \right)\mathrm{d}u$ et $u^2 + \dfrac{1}{u^2} = w^2 + 2$. Donc

$$I = \int_{-\infty}^{+\infty} \frac{\mathrm{d}w}{w^2 + 2} = \frac{1}{\sqrt{2}}\left[ \arctan\frac{w}{\sqrt{2}} \right]_{-\infty}^{+\infty} = \frac{\pi}{\sqrt{2}}.$$
""",
    r"Équivalent de $\int_0^{+\infty} \sin(t^n)\,\mathrm{d}t$": r"""
**Définition.** Pour $n = 0$, l'intégrande est la constante $\sin 1 \neq 0$, et pour $n = 1$, $\displaystyle\int_0^x \sin t\,\mathrm{d}t = 1 - \cos x$ n'a pas de limite. Donc $I_0$ et $I_1$ ne sont pas définies.

Pour $n \geqslant 2$, on pose $u = t^n$ : $I_n$ est de même nature que $\dfrac{1}{n}\displaystyle\int_0^{+\infty} u^{\frac{1}{n} - 1}\sin u\,\mathrm{d}u$. En $0$, l'intégrande est équivalente à $u^{1/n}$. On intègre par parties, avec $1 - \cos u$ comme primitive de $\sin u$ :

$$\int_0^{+\infty} u^{\frac{1}{n} - 1}\sin u\,\mathrm{d}u = \left[ u^{\frac{1}{n} - 1}(1 - \cos u) \right]_0^{+\infty} + \left( 1 - \frac{1}{n} \right)\int_0^{+\infty} u^{\frac{1}{n} - 2}(1 - \cos u)\,\mathrm{d}u.$$

Le crochet est nul, car $1 - \cos u = O(u^2)$ en $0$ et $\dfrac{1}{n} - 1 < 0$. La dernière intégrale converge absolument, car l'intégrande est bornée au voisinage de $0$ et majorée par $\dfrac{2}{u^{3/2}}$ pour $u \geqslant 1$. Donc $I_n$ est définie si et seulement si $n \geqslant 2$.

**Équivalent.** On applique le théorème de convergence dominée à $h_n(u) = u^{\frac{1}{n} - 2}(1 - \cos u)$. À $u$ fixé, $h_n(u) \to \dfrac{1 - \cos u}{u^2}$. Pour $n \geqslant 2$, $0 \leqslant h_n(u) \leqslant \dfrac{1 - \cos u}{u^2}$ sur $]0, 1]$ et $0 \leqslant h_n(u) \leqslant \dfrac{2}{u^{3/2}}$ sur $[1, +\infty[$. Donc

$$nI_n \longrightarrow \int_0^{+\infty} \frac{1 - \cos u}{u^2}\,\mathrm{d}u = \int_0^{+\infty} \frac{\sin u}{u}\,\mathrm{d}u = \frac{\pi}{2},$$

par une intégration par parties et la valeur classique de l'intégrale de Dirichlet. Ainsi

$$I_n \underset{n \to +\infty}{\sim} \frac{\pi}{2n}.$$
""",
    r"Équivalent de $\int_0^{+\infty} \frac{\mathrm{d}t}{\sqrt{(1 + t^2)(1 + at^2)}}$ en $+\infty$": r"""
Pour $a > 0$, l'intégrande est continue sur $[0, +\infty[$ et équivalente à $\dfrac{1}{\sqrt{a}\,t^2}$ en $+\infty$ : $F(a)$ est bien définie.

**Une symétrie.** On pose $t = \dfrac{1}{\sqrt{a}\,s}$. Alors

$$1 + t^2 = \frac{1 + as^2}{as^2}, \qquad 1 + at^2 = \frac{1 + s^2}{s^2}, \qquad |\mathrm{d}t| = \frac{\mathrm{d}s}{\sqrt{a}\,s^2}, \qquad \text{donc} \qquad \frac{|\mathrm{d}t|}{\sqrt{(1 + t^2)(1 + at^2)}} = \frac{\mathrm{d}s}{\sqrt{(1 + s^2)(1 + as^2)}}.$$

Ce changement de variable échange $]0, a^{-1/4}]$ et $[a^{-1/4}, +\infty[$. Donc

$$F(a) = 2\int_0^{a^{-1/4}} \frac{\mathrm{d}t}{\sqrt{(1 + t^2)(1 + at^2)}}.$$

**Encadrement.** Sur $[0, a^{-1/4}]$, $1 \leqslant 1 + t^2 \leqslant 1 + \dfrac{1}{\sqrt{a}}$. En posant $K(a) = \displaystyle\int_0^{a^{-1/4}} \frac{\mathrm{d}t}{\sqrt{1 + at^2}}$,

$$\frac{2K(a)}{\sqrt{1 + a^{-1/2}}} \leqslant F(a) \leqslant 2K(a), \qquad \text{donc} \qquad F(a) \underset{a \to +\infty}{\sim} 2K(a).$$

**Calcul de $K(a)$.** Avec $u = \sqrt{a}\,t$,

$$K(a) = \frac{1}{\sqrt{a}}\int_0^{a^{1/4}} \frac{\mathrm{d}u}{\sqrt{1 + u^2}} = \frac{1}{\sqrt{a}}\ln\left( a^{1/4} + \sqrt{1 + a^{1/2}} \right) \sim \frac{1}{\sqrt{a}} \cdot \frac{\ln a}{4},$$

car $\ln\left( a^{1/4} + \sqrt{1 + a^{1/2}} \right) = \dfrac{1}{4}\ln a + \ln 2 + o(1)$.

**Conclusion.** $F(a) \underset{a \to +\infty}{\sim} \dfrac{\ln a}{2\sqrt{a}}$.
""",
    r"La fonction $\sum \frac{(-1)^p}{p!\,(x + p)}$ : domaine et équivalents": r"""
**1.** Les termes sont définis si et seulement si $x \notin \{0, -1, -2, \dots\}$. Dans ce cas, $\left| \dfrac{(-1)^p}{p!(x + p)} \right| = o\left( \dfrac{1}{p!} \right)$, et la série converge absolument. Donc $f$ est définie sur $D = \R \setminus \{-p \mid p \in \N\}$.

**2.** Soit $x > 0$. Comme $\dfrac{1}{x + p} = \displaystyle\int_0^1 t^{x+p-1}\,\mathrm{d}t$ et que $\displaystyle\sum \int_0^1 \frac{t^{x+p-1}}{p!}\,\mathrm{d}t$ converge, on peut intervertir : $f(x) = \displaystyle\int_0^1 t^{x-1}e^{-t}\,\mathrm{d}t$. Une intégration par parties donne

$$f(x) = \left[ \frac{t^x}{x}e^{-t} \right]_0^1 + \frac{1}{x}\int_0^1 t^x e^{-t}\,\mathrm{d}t = \frac{1}{x}\left( \frac{1}{e} + f(x + 1) \right).$$

En itérant, pour tout $n \in \N$,

$$f(x) = \frac{1}{e}\left( \frac{1}{x} + \sum_{k=1}^{n} \frac{1}{x(x + 1) \cdots (x + k)} \right) + \frac{f(x + n + 1)}{x(x + 1) \cdots (x + n)}.$$

Comme $0 \leqslant f(x + n + 1) \leqslant \dfrac{1}{x + n + 1}$, le dernier terme tend vers $0$. Donc $f(x) = \dfrac{g(x)}{e}$.

**3.** Pour $x > 1$, on majore chaque facteur $\dfrac{1}{x + j}$ par $\dfrac{1}{x}$ : $\dfrac{1}{x} \leqslant g(x) \leqslant \displaystyle\sum_{k=0}^{+\infty} \frac{1}{x^{k+1}} = \frac{1}{x - 1}$. Donc $g(x) \sim \dfrac{1}{x}$, et $f(x) \underset{x \to +\infty}{\sim} \dfrac{1}{ex}$.

**4.** Pour $x > 0$, $\left| f(x) - \dfrac{1}{x} \right| \leqslant \displaystyle\sum_{p=1}^{+\infty} \frac{1}{p!\,p}$, qui est une constante. Donc $f(x) \underset{x \to 0^+}{\sim} \dfrac{1}{x}$.

**5.** Soit $A \subset D$ non vide. On note $\delta_p$ la distance de $-p$ à $A$. Alors $\displaystyle\sup_{x \in A}\left| \frac{(-1)^p}{p!(x + p)} \right| = \frac{1}{p!\,\delta_p}$, avec la convention $\dfrac{1}{0} = +\infty$. **La convergence est uniforme sur $A$ si et seulement si $p!\,\delta_p \to +\infty$.**

- **Condition nécessaire.** Si une série de fonctions converge uniformément, son terme général converge uniformément vers $0$.
- **Condition suffisante.** Pour $x \in A$, il y a au plus deux entiers $p$ tels que $|x + p| < 1$. Pour les autres, le terme est majoré par $\dfrac{1}{p!}$. Donc le reste d'ordre $n$ est majoré par $\displaystyle\sum_{p=n+1}^{+\infty} \frac{1}{p!} + 2\sup_{p > n} \frac{1}{p!\,\delta_p}$, qui tend vers $0$ et ne dépend pas de $x$.

Par exemple, la convergence est uniforme sur $[a, +\infty[$ pour tout $a > 0$, car alors $\delta_p \geqslant p$. Elle l'est aussi sur tout segment inclus dans $D$. Elle ne l'est pas sur $D$ tout entier, où $\delta_p = 0$ pour tout $p$.
""",
    r"Si $\sum a_n \cos(x/n)$ a une limite en $+\infty$, les $a_n$ sont nuls": r"""
**1.** Soit $f$ de classe $\mathcal{C}^{n+1}$ sur $[a, b]$, avec $|f^{(n+1)}| \leqslant M$. Alors

$$\left| f(b) - \sum_{k=0}^{n} \frac{(b - a)^k}{k!}f^{(k)}(a) \right| \leqslant M\frac{(b - a)^{n+1}}{(n + 1)!}.$$

**2.** Avec $n = 1$ et la fonction cosinus, $|\cos u - 1| \leqslant \dfrac{u^2}{2}$. Donc $\left| a_n\left( \cos\dfrac{x}{n} - 1 \right) \right| \leqslant \dfrac{|a_n|x^2}{2n^2}$. Comme $(a_n)$ tend vers $0$, elle est bornée, et $\displaystyle\sum a_n\left( \cos\frac{x}{n} - 1 \right)$ converge absolument. En ajoutant $\displaystyle\sum a_n$, qui converge, $S(x)$ est bien définie.

**3.** $\left| a_n\cos\dfrac{x}{n} \right| \leqslant |a_n|$ : la série converge normalement sur $\R$, et ses termes sont continus. Donc $S$ est continue.

**4.** $S$ est continue et tend vers $0$. Soit $\varepsilon > 0$, et $A$ tel que $|S(x)| \leqslant \varepsilon$ pour $x \geqslant A$. Pour $T \geqslant A$,

$$|I(T)| \leqslant \frac{1}{T}\int_0^A |S(x)|\,\mathrm{d}x + \varepsilon,$$

qui est inférieur à $2\varepsilon$ pour $T$ assez grand.

**5.** Par convergence normale, $I(T) = \displaystyle\sum_{n=1}^{+\infty} a_n\mu_n(T)$, avec

$$\mu_n(T) = \frac{1}{T}\int_0^T \cos\frac{x}{n}\cos\frac{x}{m}\,\mathrm{d}x = \frac{1}{2T}\int_0^T \left( \cos\left( \frac{x}{n} - \frac{x}{m} \right) + \cos\left( \frac{x}{n} + \frac{x}{m} \right) \right)\mathrm{d}x.$$

Quand $T \to +\infty$, $\mu_n(T) \to 0$ si $n \neq m$, et $\mu_m(T) \to \dfrac{1}{2}$. Comme $|a_n\mu_n(T)| \leqslant |a_n|$, la convergence est normale en $T$, et on peut intervertir la limite et la somme : $I(T) \to \dfrac{a_m}{2}$. D'après la question 4, $a_m = 0$.

**6.** On ne suppose plus que $\displaystyle\sum |a_n|$ converge, ni que $\ell = 0$. On pose

$$\widetilde{S}(x) = S(x + 1) + S(x - 1) - 2S(x) = \sum_{n=1}^{+\infty} b_n\cos\frac{x}{n}, \qquad b_n = 2a_n\left( \cos\frac{1}{n} - 1 \right),$$

car $\cos(u + v) + \cos(u - v) = 2\cos u\cos v$. Alors $|b_n| \leqslant \dfrac{|a_n|}{n^2}$, donc $\displaystyle\sum b_n$ converge absolument, et $\widetilde{S}(x) \to \ell + \ell - 2\ell = 0$. D'après les questions 3 à 5, tous les $b_n$ sont nuls. Comme $\cos\dfrac{1}{n} \neq 1$, tous les $a_n$ sont nuls.
""",
    "Le produit d'Euler du sinus": r"""
**1.** Une fonction $f$ dérivable sur un intervalle est convexe si et seulement si $f'$ est croissante, ou encore si et seulement si son graphe est au-dessus de toutes ses tangentes.

**2.** La formule de Moivre donne

$$\sin((2n + 1)\theta) = \operatorname{Im}\big( (\cos\theta + i\sin\theta)^{2n+1} \big) = \sum_{k=0}^{n} (-1)^k\binom{2n + 1}{2k + 1}(\cos^2\theta)^{n-k}(\sin\theta)^{2k+1}.$$

On pose $P_n = \displaystyle\sum_{k=0}^{n} (-1)^k\binom{2n + 1}{2k + 1}(1 - X)^{n-k}X^k$. Il est unique, car $\sin^2\theta$ prend une infinité de valeurs lorsque $\sin\theta \neq 0$.

**3.** $\deg P_n \leqslant n$. Pour $1 \leqslant k \leqslant n$, on pose $\theta_k = \dfrac{k\pi}{2n + 1} \in \left] 0, \dfrac{\pi}{2} \right[$. Alors $\sin((2n + 1)\theta_k) = 0$ et $\sin\theta_k \neq 0$, donc $\sin^2\theta_k$ est racine de $P_n$. Ces $n$ racines sont distinctes, donc $P_n = P_n(0)\displaystyle\prod_{k=1}^{n}\left( 1 - \frac{X}{\sin^2\theta_k} \right)$, et $P_n(0) = \dbinom{2n + 1}{1} = 2n + 1$. On prend $\theta = \dfrac{\pi x}{2n + 1}$.

**4.** On montre que $u_n(x) \to \dfrac{\sin(\pi x)}{\pi x}$ pour $x \neq 0$, et $u_n(0) \to 1$. Si $x \in \Z^*$, $u_n(x) = 0$ pour $n \geqslant |x|$, et la formule est vraie. On suppose $x \notin \Z$.

On pose $y_{k,n} = \dfrac{\sin^2(\pi x/(2n + 1))}{\sin^2(k\pi/(2n + 1))}$. Le sinus est concave sur $\left[ 0, \dfrac{\pi}{2} \right]$, donc $\sin t \geqslant \dfrac{2t}{\pi}$ sur cet intervalle, et

$$0 \leqslant y_{k,n} \leqslant \frac{(\pi x)^2}{(2k)^2} = \frac{\pi^2 x^2}{4k^2}.$$

Soit $K \in \N^*$ tel que $\dfrac{\pi^2 x^2}{4K} \leqslant 1$. Pour $n > K$, comme $\displaystyle\prod(1 - y_k) \geqslant 1 - \sum y_k$ si $y_k \in [0, 1]$,

$$1 - \frac{\pi^2 x^2}{4K} \leqslant 1 - \sum_{k=K+1}^{n} \frac{\pi^2 x^2}{4k^2} \leqslant \prod_{k=K+1}^{n} (1 - y_{k,n}) \leqslant 1,$$

car $\displaystyle\sum_{k > K} \frac{1}{k^2} \leqslant \frac{1}{K}$. On fixe $K$, et on fait tendre $n$ vers $+\infty$. Pour chaque $k \leqslant K$, $y_{k,n} \to \dfrac{x^2}{k^2}$, et $(2n + 1)\sin\left( \dfrac{\pi x}{2n + 1} \right) \to \pi x$. La question 3 montre donc que le produit de $K + 1$ à $n$ tend vers $\dfrac{\sin(\pi x)}{\pi x\,u_K(x)}$, avec $u_K(x) \neq 0$. Ainsi

$$1 - \frac{\pi^2 x^2}{4K} \leqslant \frac{\sin(\pi x)}{\pi x\,u_K(x)} \leqslant 1.$$

On fait enfin tendre $K$ vers $+\infty$ : $u_K(x) \to \dfrac{\sin(\pi x)}{\pi x}$.
""",
    r"Étude de la fonction $\sum \frac{x}{\sqrt{n}(n + x)}$": r"""
**1.** Pour $x \geqslant 0$, $0 \leqslant f_n(x) \leqslant \dfrac{x}{n^{3/2}}$, terme général d'une série convergente.

**2.** Pour $x \in [0, M]$, $0 \leqslant f_n(x) \leqslant \dfrac{M}{n^{3/2}}$ : la convergence est normale sur $[0, M]$.

Sur $\R^+$, $f_n(x) \to \dfrac{1}{\sqrt{n}}$ quand $x \to +\infty$, et $f_n(x) \leqslant \dfrac{1}{\sqrt{n}}$. Donc $\displaystyle\sup_{\R^+} f_n = \frac{1}{\sqrt{n}}$, terme général d'une série divergente : il n'y a pas convergence normale sur $\R^+$.

**3.** Les $f_n$ sont continues, et la convergence est normale sur tout segment $[0, M]$ : $f$ est continue sur $\R^+$. De plus, $f_n$ est de classe $\mathcal{C}^1$, et

$$f_n'(x) = \frac{1}{\sqrt{n}} \cdot \frac{n}{(n + x)^2}, \qquad 0 \leqslant f_n'(x) \leqslant \frac{1}{n^{3/2}}.$$

$\displaystyle\sum f_n'$ converge normalement sur $\R^+$. Donc $f$ est de classe $\mathcal{C}^1$ sur $\R^+$, en particulier sur $]0, +\infty[$.

**4.** Pour $1 \leqslant k \leqslant n \leqslant x_0$, $k + x_0 \leqslant 2x_0$, donc $f_k(x_0) \geqslant \dfrac{1}{2\sqrt{k}}$. Comme les autres termes sont positifs, $f(x_0) \geqslant \displaystyle\sum_{k=1}^{n} \frac{1}{2\sqrt{k}}$.

Soit $B > 0$. La série $\displaystyle\sum \frac{1}{2\sqrt{k}}$ diverge : il existe $n$ tel que sa somme partielle dépasse $B$. Alors $f(x) \geqslant B$ pour tout $x \geqslant n$. Donc $f(x) \to +\infty$.

**5.** Pour $x > 0$, $\dfrac{f(x)}{x} = \displaystyle\sum_{n=1}^{+\infty} \frac{1}{\sqrt{n}(n + x)}$. Chaque terme est majoré par $\dfrac{1}{n^{3/2}}$ : la convergence est normale sur $\R_+^*$. Chaque terme tend vers $0$ en $+\infty$. D'après le théorème de la double limite, $\dfrac{f(x)}{x} \to 0$, c'est-à-dire $f(x) = o(x)$.
""",
    r"Équivalent en $+\infty$ de $\sum (-1)^n \ln\left(\frac{n + 1 + x}{n + x}\right)$": r"""
On pose $\varphi(t) = \ln\left( 1 + \dfrac{1}{t} \right)$ pour $t > 0$. Alors $f(x) = \displaystyle\sum_{n=0}^{+\infty} (-1)^n\varphi(n + x)$.

**Définition et limite.** $\varphi$ est décroissante et tend vers $0$ en $+\infty$. D'après le théorème des séries alternées, $f$ est définie sur $\R_+^*$, et $0 \leqslant f(x) \leqslant \varphi(x)$. Donc $f(x) \to 0$ quand $x \to +\infty$.

**Une relation.** En décalant l'indice, $f(x + 1) = -\displaystyle\sum_{m=1}^{+\infty} (-1)^m\varphi(m + x) = \varphi(x) - f(x)$. Donc

$$f(x) + f(x + 1) = \varphi(x).$$

**$f$ est décroissante.** On regroupe les termes deux par deux : $f(x) = \displaystyle\sum_{p=0}^{+\infty} \big( \varphi(x + 2p) - \varphi(x + 2p + 1) \big)$. Or $\varphi'(t) = -\dfrac{1}{t(t + 1)}$ est croissante, donc la dérivée de $t \mapsto \varphi(t) - \varphi(t + 1)$, qui est $\varphi'(t) - \varphi'(t + 1)$, est négative. Chaque terme de la somme est une fonction décroissante de $x$, donc $f$ aussi.

**Équivalent.** Pour $x > 1$, $f(x + 1) \leqslant f(x) \leqslant f(x - 1)$. En ajoutant $f(x)$,

$$\varphi(x) = f(x) + f(x + 1) \leqslant 2f(x) \leqslant f(x - 1) + f(x) = \varphi(x - 1).$$

Comme $\varphi(x) \sim \dfrac{1}{x}$ et $\varphi(x - 1) \sim \dfrac{1}{x}$, on obtient $f(x) \underset{x \to +\infty}{\sim} \dfrac{1}{2x}$.
""",
    r"La fonction $\sum \frac{\sin(2^n x)}{2^n}$ n'est pas dérivable en 0": r"""
**1.** Pour tout $x \in \R$, $\left| \dfrac{\sin(2^n x)}{2^n} \right| \leqslant \dfrac{1}{2^n}$, terme général d'une série convergente. La série converge normalement sur $\R$ : $f$ est définie, et même continue, sur $\R$.

**2.** On a $f(0) = 0$. On étudie $\dfrac{f(x)}{x}$ le long de la suite $x_N = \dfrac{\pi}{2^{N+1}}$, qui tend vers $0$.

- **Pour $n \geqslant N + 1$**, $2^n x_N = 2^{n-N-1}\pi$ est un multiple entier de $\pi$ : le terme est nul.
- **Pour $0 \leqslant n \leqslant N$**, $2^n x_N \in \left] 0, \dfrac{\pi}{2} \right]$. Le sinus est concave sur $\left[ 0, \dfrac{\pi}{2} \right]$, donc $\sin u \geqslant \dfrac{2u}{\pi}$ sur cet intervalle, et

$$\frac{\sin(2^n x_N)}{2^n} \geqslant \frac{2}{\pi} \cdot \frac{2^n x_N}{2^n} = \frac{2x_N}{\pi}.$$

On additionne ces $N + 1$ inégalités :

$$\frac{f(x_N) - f(0)}{x_N} \geqslant \frac{2(N + 1)}{\pi} \xrightarrow[N \to +\infty]{} +\infty.$$

Le taux d'accroissement de $f$ en $0$ n'a donc pas de limite finie : $f$ n'est pas dérivable en $0$.
""",
    r"Fonction $\sum (-1)^n e^{-\lambda_n x}$ et son intégrale": r"""
**1.** La suite croissante $(\lambda_n)$ a une limite $\lambda \in \,]0, +\infty]$.

- **Si $x \leqslant 0$**, $\exp(-\lambda_n x) \geqslant 1$ : le terme général ne tend pas vers $0$, et la série diverge.
- **Si $x > 0$ et $\lambda = +\infty$**, la suite $(\exp(-\lambda_n x))$ est décroissante et tend vers $0$ : la série converge, d'après le théorème des séries alternées.
- **Si $x > 0$ et $\lambda < +\infty$**, $\exp(-\lambda_n x) \to e^{-\lambda x} \neq 0$ : la série diverge.

Le domaine est donc $]0, +\infty[$ si $\lambda_n \to +\infty$, et il est vide sinon.

**2.** On note $S_N(x) = \displaystyle\sum_{n=0}^{N} (-1)^n\exp(-\lambda_n x)$.

**Continuité de $f$.** Pour $a > 0$ et $x \geqslant a$, $|f(x) - S_N(x)| \leqslant \exp(-\lambda_{N+1}x) \leqslant \exp(-\lambda_{N+1}a) \to 0$. La convergence est uniforme sur $[a, +\infty[$, donc $f$ est continue sur $]0, +\infty[$.

**Convergence dominée.** Les sommes partielles d'une série alternée dont les termes décroissent en valeur absolue sont comprises entre $0$ et le premier terme : $0 \leqslant S_N(x) \leqslant \exp(-\lambda_0 x)$. Cette fonction est intégrable sur $]0, +\infty[$ et ne dépend pas de $N$. Donc $f$ est intégrable, et

$$\int_0^{+\infty} f(x)\,\mathrm{d}x = \lim_{N \to +\infty} \int_0^{+\infty} S_N(x)\,\mathrm{d}x = \lim_{N \to +\infty} \sum_{n=0}^{N} \frac{(-1)^n}{\lambda_n} = \sum_{n=0}^{+\infty} \frac{(-1)^n}{\lambda_n}.$$

**3.** Pour $\lambda_n = n + 1$, la formule donne $\displaystyle\int_0^{+\infty} f = \sum_{n=0}^{+\infty} \frac{(-1)^n}{n + 1} = \ln 2$. On le retrouve directement : $f(x) = \dfrac{e^{-x}}{1 + e^{-x}}$, donc

$$\int_0^{+\infty} f(x)\,\mathrm{d}x = \left[ -\ln(1 + e^{-x}) \right]_0^{+\infty} = \ln 2.$$
""",
    "Nombre d'involutions : série génératrice et limite de $t_n/n!$": r"""
**1.** Il y a $n!$ permutations de $[\![1, n]\!]$, donc $0 \leqslant \dfrac{t_n}{n!} \leqslant 1$. La série converge pour $|x| < 1$ par comparaison avec $\displaystyle\sum |x|^n$, donc le rayon est supérieur ou égal à $1$.

**2.** $t_1 = 1$, $t_2 = 2$ et $t_3 = 4$, avec l'identité et les trois transpositions.

Soit $n \geqslant 2$, et $\sigma$ une involution de $[\![1, n]\!]$.

- Si $\sigma(n) = n$, $\sigma$ induit une involution de $[\![1, n - 1]\!]$ : il y a $t_{n-1}$ choix.
- Sinon, $\sigma$ échange $n$ avec un entier $k \leqslant n - 1$, ce qui laisse $n - 1$ choix, et induit une involution sur les $n - 2$ autres éléments, soit $t_{n-2}$ choix.

Donc $t_n = t_{n-1} + (n - 1)t_{n-2}$.

**3.** Sur $]-1, 1[$, on dérive terme à terme : $f'(x) = \displaystyle\sum_{n=0}^{+\infty} \frac{t_{n+1}}{n!}x^n$. Or $t_1 = t_0$, et $t_{n+1} = t_n + nt_{n-1}$ pour $n \geqslant 1$. Donc

$$f'(x) = \sum_{n=0}^{+\infty} \frac{t_n}{n!}x^n + \sum_{n=1}^{+\infty} \frac{t_{n-1}}{(n - 1)!}x^n = (1 + x)f(x).$$

Comme $f(0) = 1$, $f(x) = \exp\left( x + \dfrac{x^2}{2} \right)$.

**4.** On fait le produit de Cauchy des développements de $e^x$ et de $e^{x^2/2}$, puis on identifie les coefficients :

$$\frac{t_n}{n!} = \sum_{0 \leqslant k \leqslant n/2} \frac{1}{2^k\,k!\,(n - 2k)!}, \qquad \text{soit} \qquad t_n = \sum_{0 \leqslant k \leqslant n/2} \frac{n!}{2^k\,k!\,(n - 2k)!}.$$

Le développement de $\exp\left( x + \dfrac{x^2}{2} \right)$ est valable sur $\R$ tout entier : le rayon de convergence est $+\infty$. En particulier, la série converge pour $x = 1$, donc son terme général tend vers $0$ : $\dfrac{t_n}{n!} \to 0$.
""",
    r"Rayon de convergence de $\sum \tan(n) z^n$": r"""
**1.** Le rayon de convergence de $\displaystyle\sum a_n z^n$ est $R = \sup\{r \geqslant 0 \mid (a_n r^n) \text{ est bornée}\} \in [0, +\infty]$. Si $|z| < R$, la série converge absolument. Si $|z| > R$, la suite $(a_n z^n)$ n'est pas bornée, et la série diverge grossièrement.

**2.** On montre que $(\tan(n))$ ne tend pas vers $0$. Sinon, on aurait

$$\tan(n + 1) = \frac{\tan(n) + \tan(1)}{1 - \tan(n)\tan(1)} \longrightarrow \tan(1) \neq 0,$$

ce qui est contradictoire. La série diverge donc pour $z = 1$, et $R \leqslant 1$.

**3.** Il s'agit de majorer $|\tan(n)| \leqslant \dfrac{1}{|\cos(n)|}$. Soit $n \geqslant 1$. On choisit $k \in \Z$ tel que $u = n - (2k + 1)\dfrac{\pi}{2}$ vérifie $|u| \leqslant \dfrac{\pi}{2}$. Alors $|\cos(n)| = |\sin(u)| \geqslant \dfrac{2|u|}{\pi}$, par concavité du sinus sur $\left[ 0, \dfrac{\pi}{2} \right]$. Donc

$$|\cos(n)| \geqslant \left| \frac{2n}{\pi} - (2k + 1) \right| = 2n\left| \frac{1}{\pi} - \frac{2k + 1}{2n} \right| > \frac{2n}{(2n)^{\mu}},$$

d'après le résultat admis, avec $q = 2n \geqslant 2$. Ainsi $|\tan(n)| \leqslant (2n)^{\mu - 1}$.

La série entière $\displaystyle\sum (2n)^{\mu - 1}z^n$ a pour rayon de convergence $1$. Par comparaison, $R \geqslant 1$. Avec la question 2, $R = 1$.
""",
    "Inverse d'une série entière et polynômes de Bernoulli": r"""
**1.** Pour $t \neq 0$, $f(t) = \dfrac{1}{t}\displaystyle\sum_{n=1}^{+\infty} \frac{t^n}{n!} = \sum_{n=0}^{+\infty} \frac{t^n}{(n + 1)!}$, et cette formule donne la valeur $1$ en $0$. Donc $f$ est développable en série entière sur $\R$, et de classe $\mathcal{C}^{\infty}$. De plus, $e^t - 1$ a le signe de $t$, donc $f > 0$ sur $\R$. Ainsi $g = \dfrac{1}{f}$ est de classe $\mathcal{C}^{\infty}$.

**2.** Comme $f(0) = 1 \neq 0$, le résultat admis donne $\rho > 0$ et une suite $(b_n)$ telle que $g(t) = \displaystyle\sum_{n=0}^{+\infty} \frac{b_n}{n!}t^n$ pour $|t| < \rho$. Pour tout $x \in \R$, le produit de Cauchy avec $e^{xt} = \displaystyle\sum_{n=0}^{+\infty} \frac{x^n}{n!}t^n$ donne

$$g(t)e^{xt} = \sum_{n=0}^{+\infty} \frac{P_n(x)}{n!}t^n, \qquad P_n = \sum_{k=0}^{n} \binom{n}{k}b_k X^{n-k}.$$

**Unicité.** Pour chaque $x$, les coefficients d'un développement en série entière sont uniques : les valeurs $P_n(x)$ sont déterminées, donc les polynômes aussi.

**3.** On écrit $h(x) = \displaystyle\sum_{n=0}^{+\infty} c_n x^n$. Quitte à diviser $h$ par $c_0 \neq 0$, on suppose $c_0 = 1$. On définit $(d_n)$ par $d_0 = 1$ et $d_n = -\displaystyle\sum_{k=1}^{n} c_k d_{n-k}$ pour $n \geqslant 1$.

Il existe $r > 0$ et $M \geqslant 1$ tels que $|c_n|r^n \leqslant M$ pour tout $n$. En posant $K = \dfrac{M}{r}$, $|c_n| \leqslant K^n$ pour $n \geqslant 1$. On montre par récurrence que $|d_n| \leqslant (2K)^n$ :

$$|d_n| \leqslant \sum_{k=1}^{n} K^k(2K)^{n-k} = (2K)^n\sum_{k=1}^{n} \frac{1}{2^k} \leqslant (2K)^n.$$

La série $\displaystyle\sum d_n x^n$ a donc un rayon strictement positif. Son produit de Cauchy avec $h$ a pour coefficients $1, 0, 0, \dots$ : au voisinage de $0$, $\displaystyle\sum_{n=0}^{+\infty} d_n x^n = \frac{1}{h(x)}$.
""",
    "Nombre de solutions de $x + 2y + 3z = n$": r"""
**1.** Le couple $(y, z) \in [\![0, n]\!]^2$ détermine $x$, donc $0 \leqslant p(n) \leqslant (n + 1)^2$ : le rayon est supérieur ou égal à $1$. Pour $|t| < 1$, on fait le produit de Cauchy de trois séries géométriques absolument convergentes :

$$\frac{1}{(1 - t)(1 - t^2)(1 - t^3)} = \sum_{x=0}^{+\infty} t^x\sum_{y=0}^{+\infty} t^{2y}\sum_{z=0}^{+\infty} t^{3z} = \sum_{n=0}^{+\infty} p(n)t^n.$$

**2.** On note $j = e^{2i\pi/3}$. Alors $1 - t^3 = (1 - t)(1 - jt)(1 - j^2t)$, et

$$G(t) = \frac{1}{(1 - t)^3(1 + t)(1 - jt)(1 - j^2t)} = \frac{\alpha}{(1 - t)^3} + \frac{\beta}{(1 - t)^2} + \frac{\gamma}{1 - t} + \frac{\delta}{1 + t} + \frac{\varepsilon}{1 - jt} + \frac{\overline{\varepsilon}}{1 - j^2t}.$$

- En $t = -1$ : $\delta = \dfrac{1}{2^3 \cdot 1} = \dfrac{1}{8}$.
- En $t = j^2$ : $\varepsilon = \dfrac{1}{(1 - j^2)^2(1 - j)^2} = \dfrac{1}{9}$, car $(1 - j)(1 - j^2) = 3$.
- En $t = 1$, on pose $s = 1 - t$. Alors $(1 + t)(1 + t + t^2) = 6 - 9s + 5s^2 - s^3$, dont l'inverse est $\dfrac{1}{6} + \dfrac{s}{4} + \dfrac{17}{72}s^2 + o(s^2)$. Donc $\alpha = \dfrac{1}{6}$, $\beta = \dfrac{1}{4}$, $\gamma = \dfrac{17}{72}$.

On développe chaque terme. Le coefficient de $t^n$ dans $\dfrac{1}{(1 - t)^3}$ est $\dfrac{(n + 1)(n + 2)}{2}$, et dans $\dfrac{1}{(1 - t)^2}$, $n + 1$. Donc

$$p(n) = \frac{(n + 1)(n + 2)}{12} + \frac{n + 1}{4} + \frac{17}{72} + \frac{(-1)^n}{8} + \frac{2}{9}\cos\left( \frac{2n\pi}{3} \right),$$

soit

$$p(n) = \frac{(n + 3)^2}{12} - \frac{7}{72} + \frac{(-1)^n}{8} + \frac{2}{9}\cos\left( \frac{2n\pi}{3} \right).$$

On vérifie que $p(0) = 1$, $p(1) = 1$, $p(2) = 2$ et $p(3) = 3$. Donc $p(n) \underset{n \to +\infty}{\sim} \dfrac{n^2}{12}$.
""",
    r"Développement en série entière de $\sin\left(\frac{1}{3}\arcsin x\right)$": r"""
**Équation différentielle.** Sur $]-1, 1[$, $\sqrt{1 - x^2}\,f'(x) = \dfrac{1}{3}\cos\left( \dfrac{1}{3}\arcsin x \right)$. On dérive et on multiplie par $\sqrt{1 - x^2}$ :

$$(1 - x^2)f''(x) - xf'(x) + \frac{1}{9}f(x) = 0, \qquad f(0) = 0, \quad f'(0) = \frac{1}{3}.$$

**Recherche d'une série entière.** On pose $S(x) = \displaystyle\sum_{n=0}^{+\infty} a_n x^n$, avec $a_0 = 0$ et $a_1 = \dfrac{1}{3}$. En reportant, $S$ vérifie l'équation si et seulement si, pour tout $n$,

$$(n + 2)(n + 1)a_{n+2} = \left( n^2 - \frac{1}{9} \right)a_n.$$

Donc $a_{2p} = 0$. Comme $9(2k - 1)^2 - 1 = (6k - 4)(6k - 2)$,

$$a_{2p+1} = \frac{1}{3} \cdot \frac{1}{(2p + 1)!}\prod_{k=1}^{p}\left( (2k - 1)^2 - \frac{1}{9} \right) = \frac{1}{3^{2p+1}(2p + 1)!}\prod_{k=1}^{p} (6k - 4)(6k - 2).$$

**Rayon.** $\left| \dfrac{a_{2p+3}}{a_{2p+1}} \right| \to 1$, donc le rayon de convergence est $1$.

**Conclusion.** Sur $]-1, 1[$, $S$ et $f$ sont solutions de la même équation différentielle linéaire d'ordre $2$, dont le coefficient de tête ne s'annule pas, avec les mêmes conditions en $0$. D'après le théorème de Cauchy linéaire, $f = S$ :

$$\forall x \in \,]-1, 1[, \quad f(x) = \sum_{p=0}^{+\infty} \frac{\displaystyle\prod_{k=1}^{p} (6k - 4)(6k - 2)}{3^{2p+1}(2p + 1)!}x^{2p+1} = \frac{x}{3} + \frac{4x^3}{81} + \cdots$$
""",
    r"$\ln(1 + e^{-x})$ est développable en série entière en 0": r"""
On montre d'abord que $f'$ est développable en série entière. On a

$$f'(x) = -\frac{e^{-x}}{1 + e^{-x}} = -\frac{1}{1 + e^x} = -\frac{1}{2} \cdot \frac{1}{1 + u(x)}, \qquad u(x) = \frac{e^x - 1}{2} = \sum_{n=1}^{+\infty} \frac{x^n}{2\,n!}.$$

**Développement en puissances de $u$.** On pose $\rho = \ln 3$. Pour $|x| < \rho$, $|u(x)| \leqslant u(|x|) < 1$, car les coefficients de $u$ sont positifs. Donc $\dfrac{1}{1 + u(x)} = \displaystyle\sum_{k=0}^{+\infty} (-1)^k u(x)^k$.

**Réordonnement.** Par produit de Cauchy, $u(x)^k = \displaystyle\sum_{n=0}^{+\infty} c_{n,k}x^n$, avec $c_{n,k} \geqslant 0$. La famille $\left( (-1)^k c_{n,k}x^n \right)_{(n, k)}$ est sommable, car

$$\sum_{k=0}^{+\infty}\sum_{n=0}^{+\infty} c_{n,k}|x|^n = \sum_{k=0}^{+\infty} u(|x|)^k < +\infty.$$

On peut donc échanger les sommes : $\dfrac{1}{1 + u(x)} = \displaystyle\sum_{n=0}^{+\infty}\left( \sum_{k=0}^{+\infty} (-1)^k c_{n,k} \right)x^n$. Ainsi $f'$ est développable en série entière sur $]-\rho, \rho[$.

**Conclusion.** On intègre terme à terme une série entière sur son intervalle ouvert de convergence. Comme $f(x) = \ln 2 + \displaystyle\int_0^x f'(t)\,\mathrm{d}t$, $f$ est développable en série entière sur $]-\ln 3, \ln 3[$.
""",
    "Une série entière injective sur le disque unité": r"""
**1.** La série $\displaystyle\sum n|a_n|$ converge, donc $(na_n)$ tend vers $0$, et $(a_n)$ est bornée. Le rayon de convergence est supérieur ou égal à $1$.

**2.** Soient $z \neq w$ dans $\mathbb{D}$. Pour $n \geqslant 1$, $z^n - w^n = (z - w)\displaystyle\sum_{k=0}^{n-1} z^k w^{n-1-k}$. Donc

$$\frac{f(z) - f(w)}{z - w} = a_1 + \sum_{n=2}^{+\infty} a_n q_n, \qquad q_n = \sum_{k=0}^{n-1} z^k w^{n-1-k}.$$

Pour $n \geqslant 2$, $q_n$ est une somme de $n$ termes. Dans chacun, l'un des exposants au moins est supérieur ou égal à $1$, donc son module est strictement inférieur à $1$. Ainsi $|q_n| < n$.

- **Si tous les $a_n$ pour $n \geqslant 2$ sont nuls**, le quotient vaut $a_1 \neq 0$.
- **Sinon**, $\left| \displaystyle\sum_{n=2}^{+\infty} a_n q_n \right| \leqslant \sum_{n=2}^{+\infty} |a_n||q_n| < \sum_{n=2}^{+\infty} n|a_n| \leqslant |a_1|$. L'inégalité est stricte, car l'un des $a_n$ n'est pas nul. Le quotient n'est donc pas nul.

Dans les deux cas, $f(z) \neq f(w)$ : $f$ est injective sur $\mathbb{D}$.
""",
    "La fonction de Bessel $J_0$ : série entière, équation différentielle et transformée de Laplace": r"""
**1.** On intègre par parties $\sin^{2n+1}(t)\sin(t)$ :

$$I_{n+1} = \left[ -\sin^{2n+1}(t)\cos(t) \right]_0^{\pi/2} + (2n + 1)\int_0^{\pi/2} \sin^{2n}(t)\cos^2(t)\,\mathrm{d}t = (2n + 1)(I_n - I_{n+1}).$$

Donc $2(n + 1)I_{n+1} = (2n + 1)I_n$. La formule annoncée est vraie pour $n = 0$, car $I_0 = \dfrac{\pi}{2}$. Le rapport de ses valeurs aux rangs $n + 1$ et $n$ est $\dfrac{(2n + 2)(2n + 1)}{4(n + 1)^2} = \dfrac{2n + 1}{2(n + 1)}$ : elle est vraie pour tout $n$ par récurrence.

**2.** $\cos(x\sin\theta) = \displaystyle\sum_{n=0}^{+\infty} \frac{(-1)^n x^{2n}\sin^{2n}\theta}{(2n)!}$. À $x$ fixé, le terme général est majoré par $\dfrac{x^{2n}}{(2n)!}$ : la convergence est normale en $\theta$. On intègre terme à terme :

$$J(x) = \frac{2}{\pi}\sum_{n=0}^{+\infty} \frac{(-1)^n x^{2n}}{(2n)!}I_n = \sum_{n=0}^{+\infty} \frac{(-1)^n}{4^n(n!)^2}x^{2n}.$$

**3. Séries entières.** Si $y = \displaystyle\sum a_n x^n$, alors $xy'' + y' = \displaystyle\sum_{n \geqslant 1} n^2a_n x^{n-1}$ et $xy = \displaystyle\sum_{n \geqslant 2} a_{n-2}x^{n-1}$. Donc $y$ est solution si et seulement si $a_1 = 0$ et $n^2a_n = -a_{n-2}$ pour $n \geqslant 2$. Les coefficients impairs sont nuls, et $a_{2n} = \dfrac{(-1)^n}{4^n(n!)^2}a_0$ : $y = a_0J$.

**Solutions sur $\R$.** Soit $y$ une solution sur $\R$. On pose $w = y'J - yJ'$. Alors $(xw)' = (xy'' + y')J - y(xJ'' + J') = -xyJ + xyJ = 0$. Donc $xw(x)$ est constante sur $\R$, et nulle en $0$. Ainsi $w = 0$ sur $\R^*$.

Sur $]0, +\infty[$, $y$ et $J$ sont deux solutions d'une équation linéaire d'ordre $2$ résolue en $y''$, de wronskien nul, et $J \neq 0$ : $y = aJ$. De même, $y = bJ$ sur $]-\infty, 0[$. Comme $J(0) = 1$, la continuité en $0$ donne $a = b = y(0)$. Les solutions de $(E)$ sur $\R$ sont donc les $aJ$, avec $a \in \R$.

**4.** $|J| \leqslant 1$, donc $L(t)$ est bien définie. La fonction $(x, \theta) \mapsto \cos(x\sin\theta)e^{-xt}$ est continue et majorée par $e^{-xt}$, intégrable sur $\R_+ \times \left[ 0, \dfrac{\pi}{2} \right]$. D'après le théorème de Fubini,

$$L(t) = \frac{2}{\pi}\int_0^{\pi/2}\left( \int_0^{+\infty} \cos(x\sin\theta)e^{-xt}\,\mathrm{d}x \right)\mathrm{d}\theta = \frac{2}{\pi}\int_0^{\pi/2} \frac{t}{t^2 + \sin^2\theta}\,\mathrm{d}\theta.$$

On pose $u = \tan\theta$, avec $\sin^2\theta = \dfrac{u^2}{1 + u^2}$ :

$$L(t) = \frac{2}{\pi}\int_0^{+\infty} \frac{t\,\mathrm{d}u}{t^2 + (1 + t^2)u^2} = \frac{2}{\pi} \cdot \frac{\pi}{2\sqrt{1 + t^2}} = \frac{1}{\sqrt{1 + t^2}}.$$
""",
    "Formule de Cauchy et exponentielle de matrice": r"""
**1.** Soit $\displaystyle\sum f_n$ une série de fonctions continues qui converge uniformément sur $[a, b]$, de somme $S$ et de restes $R_N$. Alors $S$ est continue, comme limite uniforme de fonctions continues, et

$$\left| \int_a^b S - \sum_{n=0}^{N}\int_a^b f_n \right| = \left| \int_a^b R_N \right| \leqslant (b - a)\sup_{[a, b]} |R_N| \longrightarrow 0.$$

Donc $\displaystyle\int_a^b S = \sum_{n=0}^{+\infty}\int_a^b f_n$. C'est vrai aussi pour des fonctions à valeurs dans un espace de dimension finie.

**2. Un calcul préliminaire.** Pour $p \in \Z$, $\displaystyle\int_{\gamma_r} z^p\,\mathrm{d}z = ir^{p+1}\int_0^{2\pi} e^{i(p+1)t}\,\mathrm{d}t$, qui vaut $2i\pi$ si $p = -1$ et $0$ sinon.

On écrit $f(z) = \displaystyle\sum_{k=0}^{+\infty} c_k z^k$. La série converge normalement sur le cercle de rayon $r$, donc, pour $m \in \N$, $\displaystyle\int_{\gamma_r} f(z)z^{-m-1}\,\mathrm{d}z = \sum_{k=0}^{+\infty} c_k\int_{\gamma_r} z^{k-m-1}\,\mathrm{d}z = 2i\pi c_m$.

Pour $|z| = r > |a|$, $\dfrac{1}{z - a} = \displaystyle\sum_{m=0}^{+\infty} \frac{a^m}{z^{m+1}}$, avec convergence normale sur le cercle. Comme $f$ y est bornée, on peut multiplier par $f(z)$ et intégrer terme à terme :

$$\int_{\gamma_r} \frac{f(z)}{z - a}\,\mathrm{d}z = \sum_{m=0}^{+\infty} a^m \cdot 2i\pi c_m = 2i\pi f(a).$$

**3.** On munit $\mathcal{M}_n(\C)$ d'une norme sous-multiplicative $\|\cdot\|$, et on prend $r > \|M\|$. Pour $|z| = r$, la série $\displaystyle\sum_{m=0}^{+\infty} \frac{M^m}{z^{m+1}}$ converge normalement, car $\left\| \dfrac{M^m}{z^{m+1}} \right\| \leqslant \dfrac{\|M\|^m}{r^{m+1}}$ pour $m \geqslant 1$. En la multipliant par $zI_n - M$, on trouve $I_n$ : sa somme est $(zI_n - M)^{-1}$. On intègre terme à terme, avec le calcul de la question 2 pour $f = \exp$ et $c_m = \dfrac{1}{m!}$ :

$$\frac{1}{2i\pi}\int_{\gamma_r} e^z(zI_n - M)^{-1}\,\mathrm{d}z = \sum_{m=0}^{+\infty} M^m \cdot \frac{1}{2i\pi}\int_{\gamma_r} e^z z^{-m-1}\,\mathrm{d}z = \sum_{m=0}^{+\infty} \frac{M^m}{m!} = \exp(M).$$
""",
    "L'équation différentielle $2xy'' + y' - y = 0$": r"""
**1.** On cherche $f(x) = \displaystyle\sum_{n=0}^{+\infty} a_n x^n$, avec $a_0 = 1$. Le coefficient de $x^n$ dans l'équation donne $2n(n + 1)a_{n+1} + (n + 1)a_{n+1} - a_n = 0$, soit

$$a_{n+1} = \frac{a_n}{(n + 1)(2n + 1)} = \frac{2a_n}{(2n + 2)(2n + 1)}, \qquad \text{donc} \qquad a_n = \frac{2^n}{(2n)!}.$$

Le rayon de convergence est $+\infty$, et les calculs se remontent : $f(x) = \displaystyle\sum_{n=0}^{+\infty} \frac{(2x)^n}{(2n)!}$ est solution sur $\R$.

**2.** Pour $x \geqslant 0$, $(2x)^n = (\sqrt{2x})^{2n}$ et $f(x) = \operatorname{ch}(\sqrt{2x})$. Pour $x < 0$, $(2x)^n = (-1)^n(\sqrt{-2x})^{2n}$ et $f(x) = \cos(\sqrt{-2x})$.

**3. Sur $]0, +\infty[$.** On pose $t = \sqrt{2x}$ et $y(x) = z(t)$. Alors $y'(x) = \dfrac{z'(t)}{t}$ et $y''(x) = \dfrac{z''(t)}{t^2} - \dfrac{z'(t)}{t^3}$. Comme $2x = t^2$, l'équation devient $z'' - z = 0$. Les solutions sont

$$y(x) = \alpha\operatorname{ch}(\sqrt{2x}) + \beta\operatorname{sh}(\sqrt{2x}).$$

**Sur $]-\infty, 0[$.** Avec $t = \sqrt{-2x}$, on obtient de même $z'' + z = 0$, et

$$y(x) = \gamma\cos(\sqrt{-2x}) + \delta\sin(\sqrt{-2x}).$$

**Sur $\R$.** Soit $y$ une solution sur $\R$. La continuité en $0$ donne $\alpha = \gamma = y(0)$. Pour $x > 0$, $\dfrac{y(x) - y(0)}{x} = \alpha\dfrac{\operatorname{ch}(\sqrt{2x}) - 1}{x} + \beta\dfrac{\operatorname{sh}(\sqrt{2x})}{x}$. Le premier terme tend vers $\alpha$, et le second est équivalent à $\beta\sqrt{\dfrac{2}{x}}$. Comme $y$ est dérivable en $0$, $\beta = 0$. De même, $\delta = 0$. Donc $y = \alpha f$.

Réciproquement, $f$ est solution sur $\R$. Les solutions sur $\R$ sont les $\alpha f$, avec $\alpha \in \R$.
""",
    "Théorème de Floquet pour un système à coefficients périodiques": r"""
On note $S$ l'ensemble des solutions $X : \R \to \C^n$ de l'équation $X' = A(t)X$. Comme $A$ est continue, le théorème de Cauchy linéaire montre que $S$ est un espace vectoriel complexe de dimension $n$.

**Un endomorphisme de $S$.** Pour $X \in S$, on pose $\Phi(X) : t \mapsto X(t + T)$. Comme $A$ est $T$-périodique,

$$\Phi(X)'(t) = X'(t + T) = A(t + T)X(t + T) = A(t)\Phi(X)(t).$$

Donc $\Phi(X) \in S$. L'application $\Phi$ est linéaire : c'est un endomorphisme de $S$.

**$\Phi$ est injectif.** Si $\Phi(X) = 0$, $X(t + T) = 0$ pour tout $t \in \R$, donc $X = 0$.

**Conclusion.** $S$ est un espace vectoriel complexe de dimension finie $n \geqslant 1$ : $\Phi$ a une valeur propre $\lambda \in \C$. Comme $\Phi$ est injectif, $\lambda \neq 0$. Soit $X$ un vecteur propre associé. C'est une fonction non identiquement nulle, de classe $\mathcal{C}^1$ car $X' = AX$ est continue, et

$$X'(t) = A(t)X(t), \qquad X(t + T) = \lambda X(t) \qquad \text{pour tout } t \in \R.$$
""",
    "Logarithme d'une matrice unipotente": r"""
**1.** On dérive un produit de $k$ facteurs égaux à $A$ : $(A^k)' = \displaystyle\sum_{j=0}^{k-1} A^j A' A^{k-1-j}$. Comme $A'(t)$ commute avec $A(t)$, chaque terme vaut $A'(t)A(t)^{k-1}$.

**2.** On écrit $L(N) = N Q(N)$, avec $Q(N) = I_n + N\left( -\dfrac{1}{2}I_n + \cdots \right)$, somme de $I_n$ et d'une matrice nilpotente qui commute avec elle. Donc $Q(N)$ est inversible, et elle commute avec $N$. Pour $p \in \N$, $L(N)^p = N^p Q(N)^p$, qui est nulle si et seulement si $N^p = 0$. Les indices de nilpotence sont égaux.

**3.** On pose $A(t) = L(tN)$. C'est un polynôme en $N$, donc $A(t)$ et $A'(t)$ commutent. Comme $N^n = 0$,

$$A'(t) = \sum_{k=1}^{n-1} (-1)^{k-1}t^{k-1}N^k = N\sum_{j=0}^{n-1} (-tN)^j = N(I_n + tN)^{-1}.$$

$A(t)$ est nilpotente, donc $\exp(A(t)) = \displaystyle\sum_{k=0}^{n-1} \frac{A(t)^k}{k!}$. D'après la question 1, sa dérivée est $A'(t)\displaystyle\sum_{k=0}^{n-2} \frac{A(t)^k}{k!}$. De plus, $A'(t)A(t)^{n-1} = 0$, car $N^n$ est en facteur. Donc $\big( \exp(A(t)) \big)' = A'(t)\exp(A(t))$.

On pose $\Phi(t) = (I_n + tN)^{-1}\exp(A(t))$. Toutes ces matrices commutent, donc

$$\Phi'(t) = -N(I_n + tN)^{-2}\exp(A(t)) + (I_n + tN)^{-1}N(I_n + tN)^{-1}\exp(A(t)) = 0.$$

Donc $\Phi(t) = \Phi(0) = I_n$, c'est-à-dire $\exp(L(tN)) = I_n + tN$.

**4.** On considère $e : M \in \mathcal{N} \mapsto \exp(M)$ et $\ell : I_n + N \in \mathcal{U} \mapsto L(N)$. Si $M$ est nilpotente, $\exp(M) - I_n$ est le produit de $M$ par un polynôme en $M$, donc est nilpotente, et $e$ est à valeurs dans $\mathcal{U}$. D'après la question 2, $\ell$ est à valeurs dans $\mathcal{N}$. La question 3, avec $t = 1$, donne $e \circ \ell = \mathrm{id}_{\mathcal{U}}$.

**$\ell \circ e = \mathrm{id}_{\mathcal{N}}$.** Soit $M \in \mathcal{N}$. On pose $E(t) = \exp(tM) - I_n$ et $B(t) = L(E(t))$. Comme $E' = M\exp(tM)$ et que $E^{n-1}M = 0$, la question 1 donne

$$B' = E'\sum_{k=1}^{n-1} (-1)^{k-1}E^{k-1} = E'(I_n + E)^{-1} = M\exp(tM)\exp(-tM) = M.$$

Comme $B(0) = 0$, $B(t) = tM$. Pour $t = 1$, $L(\exp(M) - I_n) = M$.

**Continuité.** Sur $\mathcal{N}$, $\exp(M) = \displaystyle\sum_{k=0}^{n-1} \frac{M^k}{k!}$, et $L$ est polynomiale. Donc $e$ et $\ell$ sont continues : $\mathcal{N}$ et $\mathcal{U}$ sont homéomorphes.
""",
    r"L'équation $y'' + qy = 0$ avec $q$ paire et $\pi$-périodique": r"""
**1.** $(E)$ est une équation linéaire homogène d'ordre $2$, à coefficients continus, résolue en $y''$. D'après le théorème de Cauchy linéaire, $S$ est un espace vectoriel de dimension $2$.

**2.** $\varphi(y)''(x) = y''(x + \pi) = -q(x + \pi)y(x + \pi) = -q(x)\varphi(y)(x)$, car $q$ est $\pi$-périodique. Donc $\varphi(y) \in S$, et $\varphi$ est linéaire.

**3.** Tout $y \in S$ s'écrit $y = y(0)y_1 + y'(0)y_2$, car les deux membres sont des solutions de mêmes valeurs en $0$. Donc $\varphi(y_j) = y_j(\pi)y_1 + y_j'(\pi)y_2$, ce qui donne les colonnes de $A$.

**4.** Comme $q$ est paire, $x \mapsto y_1(-x)$ est solution de $(E)$. Elle vaut $1$ en $0$, et sa dérivée y est nulle : elle est égale à $y_1$. De même, $x \mapsto -y_2(-x)$ est solution, vaut $0$ en $0$, et sa dérivée y vaut $1$ : elle est égale à $y_2$. Donc $y_1$ est paire et $y_2$ est impaire.

**5.** Le wronskien $w = y_1y_2' - y_1'y_2$ a pour dérivée $y_1y_2'' - y_1''y_2 = -qy_1y_2 + qy_1y_2 = 0$. Il est constant, et $\det A = w(\pi) = w(0) = 1$.

**6.** $\varphi$ est bijective, de réciproque $y \mapsto \big( x \mapsto y(x - \pi) \big)$. Le raisonnement de la question 3, avec $-\pi$ au lieu de $\pi$, donne la matrice annoncée pour $A^{-1}$.

D'après le théorème de Cayley-Hamilton, $A^2 - \operatorname{tr}(A)A + I_2 = 0$. On multiplie par $A^{-1}$ : $A + A^{-1} = \operatorname{tr}(A)I_2$.

Comme $y_1$ est paire, $y_1(-\pi) = y_1(\pi)$. Comme $y_2$ est impaire, $y_2'$ est paire et $y_2'(-\pi) = y_2'(\pi)$. Les coefficients diagonaux de $A + A^{-1}$ donnent $2y_1(\pi) = \operatorname{tr}(A) = 2y_2'(\pi)$. Donc $y_1(\pi) = y_2'(\pi)$. En posant $a = y_1(\pi)$, $\chi_A = X^2 - \operatorname{tr}(A)X + \det A = X^2 - 2aX + 1$.
""",
    r"Les morphismes dérivables de $\R$ dans $SO(E)$": r"""
**(i) ⟹ (ii).** Avec $s = t = 0$, $u(0) = u(0)^2$. Comme $u(0)$ est inversible, $u(0) = \mathrm{id}$.

On dérive $u(s + t) = u(s)u(t)$ par rapport à $s$, puis on prend $s = 0$. En posant $a = u'(0)$,

$$u'(t) = a\,u(t), \qquad u(0) = \mathrm{id}.$$

L'application $t \mapsto e^{ta}$ vérifie la même équation différentielle linéaire et la même condition initiale. D'après le théorème de Cauchy linéaire, $u(t) = e^{ta}$ pour tout $t$.

**$a$ est antisymétrique.** Pour tout $t \in \R$, $u(t)^* u(t) = \mathrm{id}$. L'application $f \mapsto f^*$ est linéaire, donc on peut dériver : $u'(t)^* u(t) + u(t)^* u'(t) = 0$. En $t = 0$, $a^* + a = 0$.

**(ii) ⟹ (i).** On suppose $u(t) = e^{ta}$ pour tout $t \in \R$. Les endomorphismes $sa$ et $ta$ commutent, donc

$$u(s)u(t) = e^{sa}e^{ta} = e^{(s+t)a} = u(s + t).$$

On peut vérifier que $e^{ta}$ est bien dans $SO(E)$ si $a$ est antisymétrique : $(e^{ta})^* = e^{ta^*} = e^{-ta} = (e^{ta})^{-1}$, et $\det(e^{ta}) = e^{t\operatorname{tr} a} = 1$.
""",
    r"L'équation $\sum y^{(k)} \omega^{n-k} = 0$ avec $\omega^n = 1$": r"""
C'est une équation différentielle linéaire homogène à coefficients constants, d'ordre $n$. Son polynôme caractéristique est

$$Q = \sum_{k=0}^{n} \omega^{n-k}X^k.$$

**Racines de $Q$.** On reconnaît une somme géométrique : $(X - \omega)Q = X^{n+1} - \omega^{n+1}$. Comme $\omega \neq 0$, le polynôme $X^{n+1} - \omega^{n+1}$ a $n + 1$ racines distinctes : les $\omega e^{2ik\pi/(n+1)}$, pour $0 \leqslant k \leqslant n$. La racine obtenue pour $k = 0$ est $\omega$, et elle n'est pas racine de $Q$, car $Q(\omega) = (n + 1)\omega^n \neq 0$. Les racines de $Q$ sont donc les $n$ nombres distincts

$$r_k = \omega e^{2ik\pi/(n+1)}, \qquad 1 \leqslant k \leqslant n.$$

**Solutions.** Le polynôme caractéristique est de degré $n$ et a $n$ racines simples. L'espace des solutions est de dimension $n$, et a pour base les fonctions $t \mapsto e^{r_k t}$. Les solutions sont donc les fonctions

$$y : t \in \R \longmapsto \sum_{k=1}^{n} c_k\exp\left( \omega e^{2ik\pi/(n+1)}\,t \right), \qquad (c_1, \dots, c_n) \in \C^n.$$
""",
    "Solution bornée de $y'' - y = f$": r"""
**1. Unicité.** La différence de deux solutions bornées est une solution bornée de $y'' - y = 0$, de la forme $x \mapsto \alpha e^x + \beta e^{-x}$. Elle est bornée en $+\infty$ et en $-\infty$, donc $\alpha = \beta = 0$.

**Existence.** On pose

$$y(x) = -\frac{1}{2}\int_{-\infty}^{+\infty} e^{-|x-t|}f(t)\,\mathrm{d}t = -\frac{1}{2}\left( e^{-x}\int_{-\infty}^x e^t f(t)\,\mathrm{d}t + e^x\int_x^{+\infty} e^{-t}f(t)\,\mathrm{d}t \right).$$

Les intégrales convergent, car $f$ est bornée. On dérive. Les termes en $f(x)$ se compensent dans $y'$ :

$$y'(x) = -\frac{1}{2}\left( -e^{-x}\int_{-\infty}^x e^t f(t)\,\mathrm{d}t + e^x\int_x^{+\infty} e^{-t}f(t)\,\mathrm{d}t \right).$$

En dérivant encore, on obtient $y''(x) = y(x) + f(x)$. De plus,

$$|y(x)| \leqslant \frac{N(f)}{2}\int_{-\infty}^{+\infty} e^{-|x-t|}\,\mathrm{d}t = N(f).$$

Donc $y$ est continue et bornée : $y \in E$.

**2.** La formule montre que $\Phi$ est linéaire, et que $N(\Phi(f)) \leqslant N(f)$. Donc $\Phi$ est continu, de norme subordonnée au plus $1$. Pour $f = 1$, la solution bornée est $y = -1$, donc $N(\Phi(f)) = 1 = N(f)$. La norme subordonnée de $\Phi$ est $1$.
""",
    "Fonctions dont les translatées engendrent un espace de dimension finie": r"""
**1.** Pour $f(x) = e^x$, $\tau_a(f) = e^a f$ : $E_f = \operatorname{Vect}(f)$ est de dimension $1$.

Pour $f(x) = \dfrac{1}{1 + x^2}$, $\tau_a(f)(x) = \dfrac{1}{1 + (x + a)^2}$ est une fraction rationnelle de pôles $-a \pm i$. Si $a_1, \dots, a_m$ sont distincts, ces fractions ont des pôles distincts, donc forment une famille libre. $E_f$ est de dimension infinie.

**2.** $E_f$ est stable par chaque $\tau_b$. On note $M(b)$ la matrice de $\tau_b$ dans la base $(g_1, \dots, g_n)$. Comme $\tau_a \circ \tau_b = \tau_{a+b}$, $M(a + b) = M(a)M(b)$.

**$M$ est continue.** Soient $a_1, \dots, a_n$ tels que $G = \left( g_i(a_j) \right)$ soit inversible. On évalue $\tau_b(g_k) = \displaystyle\sum_i M_{ik}(b)g_i$ aux points $a_j$ : $\left( g_k(a_j + b) \right)_{k, j} = M(b)^{\top}G$. Les $g_k$ sont des combinaisons de translatées de $f$, donc continues. Ainsi $M(b)^{\top} = \left( g_k(a_j + b) \right)_{k, j}G^{-1}$ est une fonction continue de $b$.

**$M$ est de classe $\mathcal{C}^1$.** Pour $h > 0$, on intègre $M(a + b) = M(a)M(b)$ par rapport à $b$ sur $[0, h]$ :

$$\int_a^{a+h} M(s)\,\mathrm{d}s = M(a)\int_0^h M(b)\,\mathrm{d}b.$$

Quand $h \to 0$, $\dfrac{1}{h}\displaystyle\int_0^h M \to M(0) = I_n$. Pour $h$ assez petit, $\displaystyle\int_0^h M$ est donc inversible, et $M(a) = \displaystyle\int_a^{a+h} M(s)\,\mathrm{d}s\left( \int_0^h M \right)^{-1}$ est de classe $\mathcal{C}^1$.

Le vecteur $(\lambda_1(a), \dots, \lambda_n(a))$ des coordonnées de $\tau_a(f)$ est le produit de $M(a)$ par le vecteur des coordonnées de $f$. Les $\lambda_k$ sont donc continues, et de classe $\mathcal{C}^1$.

**3.** On dérive $M(a + b) = M(a)M(b)$ par rapport à $b$ en $0$ : $M'(a) = M(a)M'(0)$. Donc $M$ est de classe $\mathcal{C}^{\infty}$, et les $\lambda_k$ aussi. Or $f(a) = \tau_a(f)(0) = \displaystyle\sum_{k=1}^{n} \lambda_k(a)g_k(0)$ : $f$ est de classe $\mathcal{C}^{\infty}$.

**4.** $f(x + a) = \displaystyle\sum_{k=1}^{n} \lambda_k(a)g_k(x)$. On dérive $j$ fois par rapport à $a$, en $a = 0$ : $f^{(j)} = \displaystyle\sum_{k=1}^{n} \lambda_k^{(j)}(0)g_k \in E_f$. Les $n + 1$ fonctions $f, f', \dots, f^{(n)}$ sont dans un espace de dimension $n$ : elles sont liées. Il existe donc des réels $c_0, \dots, c_n$ non tous nuls tels que $\displaystyle\sum_{j=0}^{n} c_j f^{(j)} = 0$.

**Conclusion.** Réciproquement, l'espace des solutions d'une telle équation est de dimension finie et stable par translation. Les fonctions continues $f$ pour lesquelles $E_f$ est de dimension finie sont donc les solutions d'équations linéaires homogènes à coefficients constants : les combinaisons linéaires de fonctions $x \mapsto x^k e^{\alpha x}\cos(\beta x)$ et $x \mapsto x^k e^{\alpha x}\sin(\beta x)$.
""",
    r"Extrema de $\sqrt{1 + x^2} + \sqrt{1 + y^2} - \frac{xy}{\sqrt{2}}$": r"""
**Points critiques.** $f$ est de classe $\mathcal{C}^2$ sur l'ouvert $\R^2$ : ses extrema sont des points critiques. On résout

$$\frac{x}{\sqrt{1 + x^2}} = \frac{y}{\sqrt{2}}, \qquad \frac{y}{\sqrt{1 + y^2}} = \frac{x}{\sqrt{2}}.$$

Ces équations montrent que $x$ et $y$ ont le même signe, et que l'un est nul si et seulement si l'autre l'est. On pose $X = x^2$ et $Y = y^2$. En élevant au carré, $2X = Y(1 + X)$ et $2Y = X(1 + Y)$. Par différence, $2(X - Y) = Y - X$, donc $X = Y$. Alors $X = 0$ ou $X = 1$. Les points critiques sont $(0, 0)$, $(1, 1)$ et $(-1, -1)$.

**Nature.** La matrice hessienne est $H(x, y) = \begin{pmatrix} (1 + x^2)^{-3/2} & -\frac{1}{\sqrt{2}} \\ -\frac{1}{\sqrt{2}} & (1 + y^2)^{-3/2} \end{pmatrix}$.

- **En $(0, 0)$**, $\det H = 1 - \dfrac{1}{2} > 0$ et $\operatorname{tr} H = 2 > 0$ : $H$ est définie positive. $f$ a un minimum local strict, de valeur $f(0, 0) = 2$.
- **En $\pm(1, 1)$**, $\det H = \dfrac{1}{8} - \dfrac{1}{2} < 0$ : $H$ a deux valeurs propres de signes contraires. Ce sont des points cols, pas des extrema.

**Le minimum n'est pas global.** $f(x, x) = 2\sqrt{1 + x^2} - \dfrac{x^2}{\sqrt{2}} \to -\infty$ quand $x \to +\infty$.

$f$ a donc un seul extremum : un minimum local en $(0, 0)$.
""",
    r"Une application telle que $\|f(x) - f(y)\| \geqslant c\|x - y\|$ est bijective": r"""
**1.** Pour $t > 0$ et $h \in \R^n$, $\left\| \dfrac{f(a + th) - f(a)}{t} \right\| \geqslant c\|h\|$. Quand $t \to 0$, le quotient tend vers $\mathrm{d}f(a)(h)$. Donc $\|\mathrm{d}f(a)(h)\| \geqslant c\|h\|$.

En particulier, $\mathrm{d}f(a)(h) = 0$ entraîne $h = 0$ : l'endomorphisme $\mathrm{d}f(a)$ de $\R^n$ est injectif, donc bijectif.

**2.** L'inégalité triangulaire donne

$$g_b(x) \geqslant \|f(x) - f(0)\| - \|f(0) - b\| \geqslant c\|x\| - \|f(0) - b\|.$$

Donc $g_b(x) \to +\infty$ quand $\|x\| \to +\infty$. Il existe $R > 0$ tel que $g_b(x) \geqslant g_b(0)$ dès que $\|x\| \geqslant R$. La fonction continue $g_b$ a un minimum sur la boule fermée de rayon $R$, qui est compacte. Ce minimum est au plus $g_b(0)$ : c'est un minimum sur $\R^n$.

**3. Injectivité.** Si $f(x) = f(y)$, alors $c\|x - y\| \leqslant 0$ et $x = y$.

**Surjectivité.** Soit $b \in \R^n$. Soit $x_0$ un point où $g_b$ est minimale. La fonction $G = g_b^2 : x \mapsto \|f(x) - b\|^2$ est de classe $\mathcal{C}^1$ et minimale en $x_0$, donc, pour tout $h \in \R^n$,

$$0 = \mathrm{d}G(x_0)(h) = 2\langle f(x_0) - b, \mathrm{d}f(x_0)(h) \rangle.$$

Comme $\mathrm{d}f(x_0)$ est surjective, $f(x_0) - b$ est orthogonal à tout vecteur de $\R^n$. Donc $f(x_0) = b$.

Ainsi $f$ est bijective.
""",
    r"Extrema de $\varphi(x)e^{-\|x\|^2}$ pour une forme linéaire $\varphi$": r"""
Si $\varphi = 0$, $f$ est nulle, et tout point est à la fois un minimum et un maximum. On suppose $\varphi \neq 0$. Il existe un unique $a \in E$, non nul, tel que $\varphi(x) = \langle a, x \rangle$.

**Points critiques.** $f$ est de classe $\mathcal{C}^1$, et

$$\mathrm{d}f(x)(h) = \big( \langle a, h \rangle - 2\langle a, x \rangle\langle x, h \rangle \big)e^{-\|x\|^2}.$$

Donc $x$ est critique si et seulement si $a = 2\langle a, x \rangle x$. Alors $x$ est colinéaire à $a$ : $x = \mu a$, avec $1 = 2\mu^2\|a\|^2$. Il y a deux points critiques :

$$x_{\pm} = \pm\frac{a}{\sqrt{2}\,\|a\|}, \qquad f(x_{\pm}) = \pm\frac{\|a\|}{\sqrt{2}}e^{-1/2} = \pm\frac{\|a\|}{\sqrt{2e}}.$$

**Ce sont des extrema globaux.** $|f(x)| \leqslant \|a\|\|x\|e^{-\|x\|^2} \to 0$ quand $\|x\| \to +\infty$, et $f(a) > 0$. Il existe donc $R > \|a\|$ tel que $f(x) < f(a)$ pour $\|x\| \geqslant R$. Sur la boule fermée de rayon $R$, compacte, $f$ a un maximum, qui est au moins $f(a)$ : c'est un maximum sur $E$. Il est atteint en un point critique, où $f$ est strictement positive, donc en $x_+$. Comme $f$ est impaire, elle a un minimum global en $x_-$.

**Conclusion.** $f$ a exactement deux extrema : un maximum global $\dfrac{\|a\|}{\sqrt{2e}}$ en $\dfrac{a}{\sqrt{2}\|a\|}$, et un minimum global $-\dfrac{\|a\|}{\sqrt{2e}}$ au point opposé.
""",
    r"Fonctions harmoniques de la forme $f\left(\frac{x^2 + y^2}{2}\right)$": r"""
On pose $r = \dfrac{x^2 + y^2}{2}$. La règle de la chaîne donne $\dfrac{\partial g}{\partial x}(x, y) = xf'(r)$, puis

$$\frac{\partial^2 g}{\partial x^2}(x, y) = f'(r) + x^2f''(r), \qquad \frac{\partial^2 g}{\partial y^2}(x, y) = f'(r) + y^2f''(r).$$

En additionnant, et comme $x^2 + y^2 = 2r$,

$$\frac{\partial^2 g}{\partial x^2} + \frac{\partial^2 g}{\partial y^2} = 2f'(r) + 2rf''(r) = 2\big( rf'(r) \big)'.$$

Quand $(x, y)$ décrit $(\R_+^*)^2$, $r$ décrit $\R_+^*$ tout entier : pour $r > 0$, on peut prendre $x = y = \sqrt{r}$. La condition équivaut donc à

$$\forall r > 0, \quad \big( rf'(r) \big)' = 0.$$

Sur l'intervalle $\R_+^*$, cela signifie que $rf'(r)$ est une constante $\alpha$, soit $f'(r) = \dfrac{\alpha}{r}$.

Les fonctions cherchées sont les $f : r \mapsto \alpha\ln r + \beta$, avec $(\alpha, \beta) \in \R^2$.
""",
    "Rang de la dernière boule blanche tirée d'une urne": r"""
On note $X$ ce rang.

**Loi.** On ne retient que l'ensemble des $p$ rangs où sort une boule blanche. Par symétrie, les $\dbinom{n}{p}$ parties possibles de $[\![1, n]\!]$ sont équiprobables. L'évènement $(X = k)$ signifie que le plus grand élément de cette partie est $k$. Il faut $p \leqslant k \leqslant n$, et choisir les $p - 1$ autres rangs dans $[\![1, k - 1]\!]$. Donc

$$\mathbb{P}(X = k) = \frac{\dbinom{k - 1}{p - 1}}{\dbinom{n}{p}} \qquad \text{pour } p \leqslant k \leqslant n.$$

La somme des probabilités vaut $1$ : c'est la formule $\displaystyle\sum_{k=p}^{n} \binom{k - 1}{p - 1} = \binom{n}{p}$.

**Espérance.** On utilise $k\dbinom{k - 1}{p - 1} = p\dbinom{k}{p}$, puis la même formule avec $p + 1$ et $n + 1$ :

$$\mathbb{E}(X) = \frac{p}{\dbinom{n}{p}}\sum_{k=p}^{n} \binom{k}{p} = p\,\frac{\dbinom{n + 1}{p + 1}}{\dbinom{n}{p}} = \frac{p(n + 1)}{p + 1}.$$

Pour $p = 1$, on retrouve $\dfrac{n + 1}{2}$, l'espérance d'une loi uniforme sur $[\![1, n]\!]$.
""",
    "Loi de Poisson et inversion de la transformée de Laplace": r"""
**1.** $G(t) = \displaystyle\sum_{k=0}^{+\infty} e^{-\lambda}\frac{\lambda^k}{k!}t^k = e^{\lambda(t-1)}$.

**2.** Par indépendance, $G_{S_n}(t) = \left( e^{\lambda(t-1)} \right)^n = e^{n\lambda(t-1)}$. La fonction génératrice caractérise la loi : $S_n$ suit la loi de Poisson de paramètre $n\lambda$.

**3.** $\mathbb{E}(S_n) = \mathbb{V}(S_n) = n\lambda$. L'inégalité de Bienaymé-Tchebychev donne $\mathbb{P}(|S_n - n\lambda| \geqslant n\varepsilon) \leqslant \dfrac{n\lambda}{n^2\varepsilon^2}$.

**4.** La somme est égale à $\mathbb{P}(S_n \leqslant nx)$.

- Si $x < \lambda$, $(S_n \leqslant nx) \subset (|S_n - n\lambda| \geqslant n(\lambda - x))$, dont la probabilité tend vers $0$ d'après la question 3.
- Si $x > \lambda$, $(S_n > nx) \subset (|S_n - n\lambda| \geqslant n(x - \lambda))$, dont la probabilité tend vers $0$. Donc $\mathbb{P}(S_n \leqslant nx) \to 1$.

**5.** Comme $f$ est continue et nulle hors d'un segment $[0, B]$, on peut dériver sous l'intégrale : $\mathcal{L}(f)^{(k)}(n) = \displaystyle\int_0^{+\infty} (-t)^k f(t)e^{-nt}\,\mathrm{d}t$. La somme étudiée est donc

$$\int_0^{+\infty} f(t)\,q_n(t)\,\mathrm{d}t, \qquad q_n(t) = \sum_{k=0}^{\lfloor nx \rfloor} e^{-nt}\frac{(nt)^k}{k!}.$$

On fait tendre $n$ vers $+\infty$.

- **Limite simple.** Si $x > 0$, la question 4, appliquée avec $\lambda = t$, donne $q_n(t) \to 1$ si $0 < t < x$ et $q_n(t) \to 0$ si $t > x$. Si $x = 0$, $q_n(t) = e^{-nt} \to 0$ pour $t > 0$.
- **Domination.** $0 \leqslant q_n(t) \leqslant 1$, donc $|f(t)q_n(t)| \leqslant |f(t)|$, qui est intégrable.

D'après le théorème de convergence dominée, la limite est $\displaystyle\int_0^x f(t)\,\mathrm{d}t$.
""",
    r"Variable de fonction génératrice $\frac{e^{t-1}}{\sqrt{2 - t}}$": r"""
**1.** On écrit $G(t) = \dfrac{1}{e\sqrt{2}}\,e^t\left( 1 - \dfrac{t}{2} \right)^{-1/2}$. Il suffit de montrer que $G$ est la somme d'une série entière à coefficients positifs, de somme $1$ en $t = 1$.

- $e^t = \displaystyle\sum_{n=0}^{+\infty} \frac{t^n}{n!}$, à coefficients positifs, sur $\R$.
- $\left( 1 - \dfrac{t}{2} \right)^{-1/2} = \displaystyle\sum_{n=0}^{+\infty} \frac{1 \cdot 3 \cdots (2n - 1)}{2^n\,n!} \cdot \frac{t^n}{2^n}$, à coefficients positifs, pour $|t| < 2$.

Leur produit de Cauchy est une série entière à coefficients positifs, de rayon au moins $2$. On obtient $G(t) = \displaystyle\sum_{n=0}^{+\infty} p_n t^n$ pour $|t| < 2$, avec $p_n \geqslant 0$. De plus, $\displaystyle\sum_{n=0}^{+\infty} p_n = G(1) = 1$. Il existe donc une variable $X$ telle que $\mathbb{P}(X = n) = p_n$, et $G_X = G$ sur $[0, 1]$.

**2.** $G$ est de classe $\mathcal{C}^{\infty}$ au voisinage de $1$ : $X$ a une espérance et une variance. On dérive $\ln G(t) = t - 1 - \dfrac{1}{2}\ln(2 - t)$ :

$$\frac{G'(t)}{G(t)} = 1 + \frac{1}{2(2 - t)}, \qquad \left( \frac{G'}{G} \right)'(t) = \frac{1}{2(2 - t)^2}.$$

En $t = 1$, avec $G(1) = 1$ : $\mathbb{E}(X) = G'(1) = \dfrac{3}{2}$, et $G''(1) - G'(1)^2 = \dfrac{1}{2}$. Donc

$$\mathbb{V}(X) = G''(1) + G'(1) - G'(1)^2 = \frac{1}{2} + \frac{3}{2} = 2.$$
""",
    "Le problème des secrétaires : choisir le meilleur candidat": r"""
**1.** On pose $a_k = a + k\dfrac{b - a}{n}$. Soit $\varepsilon > 0$. D'après le théorème de Heine, $f$ est uniformément continue : pour $n$ assez grand, $|f(t) - f(a_k)| \leqslant \varepsilon$ pour tout $t \in [a_{k-1}, a_k]$. Alors

$$\left| \int_a^b f(t)\,\mathrm{d}t - \sum_{k=1}^{n} \frac{b - a}{n}f(a_k) \right| \leqslant \sum_{k=1}^{n}\int_{a_{k-1}}^{a_k} |f(t) - f(a_k)|\,\mathrm{d}t \leqslant \varepsilon(b - a).$$

**2.** Il y a $(n - 1)!$ permutations telles que $\sigma(j) = i$. Donc $\mathbb{P}(S_j = s_i) = \dfrac{(n - 1)!}{n!} = \dfrac{1}{n}$ : $S_j$ suit la loi uniforme sur $\{s_1, \dots, s_n\}$.

**3.** Soient $r, r' \in [\![1, j]\!]$. En notant $\tau$ la transposition $(r\ r')$, l'application $\sigma \mapsto \sigma \circ \tau$ est une bijection de $\mathcal{S}_n$ qui échange les évènements $(R_j = r)$ et $(R_j = r')$. Ils ont donc la même probabilité : $R_j$ suit la loi uniforme sur $[\![1, j]\!]$.

**4.** On embauche le meilleur candidat si et seulement s'il se présente à un rang $j > m_n$ et si le recruteur ne s'est pas arrêté avant, c'est-à-dire si le meilleur des $j - 1$ premiers est parmi les $m_n$ premiers. Donc

$$p_n = \sum_{j=m_n+1}^{n} \mathbb{P}\big( \sigma(j) = n, \ R_{j-1} \leqslant m_n \big).$$

Sachant $\sigma(j) = n$, le raisonnement de la question 3, avec des transpositions de $[\![1, j - 1]\!]$, montre que $R_{j-1}$ suit encore la loi uniforme sur $[\![1, j - 1]\!]$. Donc

$$p_n = \sum_{j=m_n+1}^{n} \frac{1}{n} \cdot \frac{m_n}{j - 1} = \frac{m_n}{n}\sum_{j=m_n+1}^{n} \frac{1}{j - 1}.$$

**5.** La fonction $t \mapsto \dfrac{1}{t}$ est décroissante, donc

$$\int_{m_n}^{n} \frac{\mathrm{d}t}{t} \leqslant \sum_{k=m_n}^{n-1} \frac{1}{k} \leqslant \frac{1}{m_n} + \int_{m_n}^{n} \frac{\mathrm{d}t}{t}.$$

Comme $\dfrac{m_n}{n} \to x > 0$, $m_n \to +\infty$ et $\ln\dfrac{n}{m_n} \to -\ln x$. Donc $p_n \to -x\ln x = x\displaystyle\int_x^1 \frac{\mathrm{d}t}{t}$.

**6.** La fonction $h : x \mapsto -x\ln x$ a pour dérivée $-\ln x - 1$ : elle croît sur $\left] 0, \dfrac{1}{e} \right]$, puis décroît. On choisit donc $x = \dfrac{1}{e}$. La probabilité limite de recruter le meilleur candidat est $\dfrac{1}{e} \approx 0{,}37$.
""",
    r"Marche aléatoire simple : $S_n/(n^{3/4}\ln n)$ tend presque sûrement vers 0": r"""
**1.** La fonction $t \mapsto \dfrac{1}{t\ln^4 t}$ est positive et décroissante sur $[2, +\infty[$, de primitive $-\dfrac{1}{3\ln^3 t}$. L'intégrale $\displaystyle\int_2^{+\infty} \frac{\mathrm{d}t}{t\ln^4 t}$ converge, donc la série aussi.

**2.** On développe $S_n^4 = \displaystyle\sum_{i, j, k, l} X_iX_jX_kX_l$. Par indépendance, et comme $\mathbb{E}(X_i) = 0$, un terme a une espérance nulle dès qu'un indice y figure un nombre impair de fois. Il reste les $n$ termes $X_i^4$ et les termes $X_i^2X_j^2$ avec $i \neq j$, qui apparaissent $3n(n - 1)$ fois. Comme $X_i^2 = 1$,

$$\mathbb{E}(S_n^4) = n + 3n(n - 1) \leqslant 3n^2.$$

L'inégalité de Markov donne $\mathbb{P}(|S_n| \geqslant a) = \mathbb{P}(S_n^4 \geqslant a^4) \leqslant \dfrac{3n^2}{a^4}$.

**3.** Pour $m \geqslant 2$, on pose $B_m = \left( |S_m| \geqslant m^{3/4}\ln(m) \right)$. D'après la question 2, $\mathbb{P}(B_m) \leqslant \dfrac{3m^2}{m^3\ln^4(m)} = \dfrac{3}{m\ln^4(m)}$. La série $\displaystyle\sum \mathbb{P}(B_m)$ converge, d'après la question 1. Or $\overline{A} = \displaystyle\bigcap_{n=1}^{+\infty}\bigcup_{m=n}^{+\infty} B_m$. Donc, pour tout $n \geqslant 2$,

$$\mathbb{P}(\overline{A}) \leqslant \sum_{m=n}^{+\infty} \mathbb{P}(B_m) \xrightarrow[n \to +\infty]{} 0,$$

et $\mathbb{P}(A) = 1$.

**4.** Soit $\varepsilon > 0$. Le même calcul avec $a = \varepsilon m^{3/4}\ln(m)$ donne $\mathbb{P}\left( |S_m| \geqslant \varepsilon m^{3/4}\ln(m) \right) \leqslant \dfrac{3}{\varepsilon^4 m\ln^4(m)}$, terme général d'une série convergente. Donc l'évènement

$$A_{\varepsilon} = \left( \text{à partir d'un certain rang}, \ \frac{|S_m|}{m^{3/4}\ln(m)} < \varepsilon \right)$$

est de probabilité $1$. L'évènement $\displaystyle\bigcap_{p=1}^{+\infty} A_{1/p}$ est une intersection dénombrable d'évènements de probabilité $1$ : il est de probabilité $1$. Sur cet évènement, la suite tend vers $0$.
""",
    "La somme de deux dés pipés ne peut pas être uniforme": r"""
**1.** Dans $\C[T]$, $T^n - 1 = \displaystyle\prod_{k=0}^{n-1}\left( T - e^{2ik\pi/n} \right)$. Dans $\R[T]$, on regroupe les racines conjuguées :

- si $n$ est impair, $T^n - 1 = (T - 1)\displaystyle\prod_{k=1}^{(n-1)/2}\left( T^2 - 2\cos\left( \frac{2k\pi}{n} \right)T + 1 \right)$ ;
- si $n$ est pair, $T^n - 1 = (T - 1)(T + 1)\displaystyle\prod_{k=1}^{n/2 - 1}\left( T^2 - 2\cos\left( \frac{2k\pi}{n} \right)T + 1 \right)$.

**2.** Pour $t \in [0, 1]$, $t^X$ et $t^Y$ sont indépendantes et bornées, donc $\mathbb{E}(t^{X+Y}) = \mathbb{E}(t^X)\mathbb{E}(t^Y)$.

**3.** On suppose que $X + Y$ suit la loi uniforme sur $[\![2, 2p]\!]$, qui a $2p - 1$ éléments. On écrit $G_X = TP$ et $G_Y = TQ$, où $P, Q \in \R[T]$ sont de degré $p - 1$. Alors

$$PQ = \frac{1}{2p - 1}(1 + T + \dots + T^{2p-2}) = \frac{1}{2p - 1} \cdot \frac{T^{2p-1} - 1}{T - 1}.$$

Comme $2p - 1$ est impair, la question 1 montre que $P$ et $Q$ sont, à une constante près, des produits de polynômes de la forme $T^2 - 2\cos(\theta)T + 1$.

**$P$ est symétrique.** Pour $D = T^2 - 2\cos(\theta)T + 1$, $T^2D\left( \dfrac{1}{T} \right) = D$. En faisant le produit, $T^{p-1}P\left( \dfrac{1}{T} \right) = P$ : les coefficients extrêmes de $P$ sont égaux. Donc $\mathbb{P}(X = 1) = \mathbb{P}(X = p) = \alpha$, et de même $\mathbb{P}(Y = 1) = \mathbb{P}(Y = p) = \beta$.

**Contradiction.** D'une part, $\mathbb{P}(X + Y = 2) = \alpha\beta = \dfrac{1}{2p - 1} > 0$. D'autre part,

$$\mathbb{P}(X + Y = p + 1) \geqslant \mathbb{P}(X = 1, Y = p) + \mathbb{P}(X = p, Y = 1) = 2\alpha\beta = \frac{2}{2p - 1}.$$

Ces deux probabilités devraient être égales : c'est contradictoire.
""",
    "Lancer un dé jusqu'à obtenir moins que le lancer précédent": r"""
**1.** Un $k$-uplet strictement croissant est déterminé par l'ensemble de ses valeurs : il y en a $\dbinom{n}{k}$. L'application $(x_1, \dots, x_k) \mapsto (x_1, x_2 + 1, \dots, x_k + k - 1)$ est une bijection des $k$-uplets croissants à valeurs dans $[\![1, n]\!]$ sur les $k$-uplets strictement croissants à valeurs dans $[\![1, n + k - 1]\!]$. Il y en a donc $\dbinom{n + k - 1}{k}$.

**2.** L'évènement $(X > n)$ signifie que les $n$ premiers lancers forment une suite croissante. Donc

$$a_n = \mathbb{P}(X > n) = \frac{1}{N^n}\binom{N + n - 1}{n}.$$

Le coefficient binomial $\dbinom{N + n - 1}{N - 1}$ est un polynôme en $n$ de degré $N - 1$, et $N^n$ est une exponentielle de raison $N \geqslant 2$. Par croissances comparées, $a_n \to 0$. Or $(X = +\infty) \subset (X > n)$ pour tout $n$, donc $\mathbb{P}(X = +\infty) = 0$.

**3.** Pour $|u| < 1$, $\displaystyle\sum_{n=0}^{+\infty} \binom{N + n - 1}{n}u^n = \frac{1}{(1 - u)^N}$, et le rayon est $1$. Avec $u = \dfrac{t}{N}$, la série $\displaystyle\sum a_n t^n$ a pour rayon $N$, et, pour $|t| < N$,

$$\sum_{n=0}^{+\infty} a_n t^n = \left( 1 - \frac{t}{N} \right)^{-N}.$$

**4.** Comme $X$ est à valeurs dans $\N$ presque sûrement, $\mathbb{E}(X) = \displaystyle\sum_{n=0}^{+\infty} \mathbb{P}(X > n)$. On prend $t = 1 < N$ :

$$\mathbb{E}(X) = \left( 1 - \frac{1}{N} \right)^{-N} = \left( \frac{N}{N - 1} \right)^N.$$

**Moment d'ordre 2.** $\mathbb{E}(X^2) = \displaystyle\sum_{n=0}^{+\infty} \big( (n + 1)^2 - n^2 \big)\mathbb{P}(X > n) = \sum_{n=0}^{+\infty} (2n + 1)a_n$. Le rayon de convergence $N$ est strictement supérieur à $1$, donc cette série converge : $X$ admet un moment d'ordre $2$.
""",
    "Suites sous-additives et grandes déviations": r"""
**1.** Soit $X$ une variable admettant un moment d'ordre $2$, et $\varepsilon > 0$. On applique l'inégalité de Markov à la variable positive $(X - \mathbb{E}(X))^2$ :

$$\mathbb{P}(|X - \mathbb{E}(X)| \geqslant \varepsilon) = \mathbb{P}\left( (X - \mathbb{E}(X))^2 \geqslant \varepsilon^2 \right) \leqslant \frac{\mathbb{E}\left( (X - \mathbb{E}(X))^2 \right)}{\varepsilon^2} = \frac{\mathbb{V}(X)}{\varepsilon^2}.$$

**2.** Comme $u_n \geqslant 0$, $L$ est un réel positif. Soit $\varepsilon > 0$. Il existe $q \geqslant 1$ tel que $\dfrac{u_q}{q} \leqslant L + \varepsilon$. Pour $n \geqslant 1$, on écrit $n = kq + r$, avec $0 \leqslant r < q$. En posant $u_0 = 0$ et $M = \displaystyle\max_{0 \leqslant r < q} u_r$, la sous-additivité donne $u_n \leqslant ku_q + M$, donc

$$L \leqslant \frac{u_n}{n} \leqslant \frac{kq}{n} \cdot \frac{u_q}{q} + \frac{M}{n} \leqslant L + \varepsilon + \frac{M}{n} \leqslant L + 2\varepsilon$$

pour $n$ assez grand. Donc $\dfrac{u_n}{n} \to L$.

**3.** On pose $p_n = \mathbb{P}(S_n \geqslant na)$. Si $X_i \geqslant a$ pour tout $i \leqslant n$, alors $S_n \geqslant na$. Par indépendance, $p_n \geqslant \mathbb{P}(X_1 \geqslant a)^n > 0$. On peut donc poser $u_n = -\ln(p_n) \geqslant 0$.

**Sous-additivité.** Si $S_n \geqslant na$ et $X_{n+1} + \dots + X_{n+m} \geqslant ma$, alors $S_{n+m} \geqslant (n + m)a$. Ces deux évènements sont indépendants, d'après le lemme des coalitions, et le second a la probabilité $p_m$, car les variables ont la même loi. Donc

$$p_{n+m} \geqslant p_n p_m, \qquad \text{soit} \qquad u_{n+m} \leqslant u_n + u_m.$$

D'après la question 2, $\dfrac{u_n}{n}$ converge. Donc $\dfrac{1}{n}\ln\big( \mathbb{P}(S_n \geqslant na) \big) = -\dfrac{u_n}{n}$ converge.
""",
    "Une urne où l'on ne remet que les boules rouges": r"""
**1.** Le nombre de boules blanches tirées est compris entre $0$ et $b$, donc $0 \leqslant E_{n,b} \leqslant b$. La famille $\left( b|u|^n|v|^b \right)_{(n, b)}$ est sommable, car c'est un produit de deux séries convergentes. Donc $F$ est bien définie.

**2.** On raisonne sur le premier tirage. Avec probabilité $\dfrac{b}{b + r}$, la boule est blanche : elle n'est pas remise, et il reste $n - 1$ tirages dans une urne qui contient $b - 1$ boules blanches. Avec probabilité $\dfrac{r}{b + r}$, elle est rouge, et l'urne ne change pas. La formule de l'espérance totale donne

$$E_{n,b} = \frac{b}{b + r}(1 + E_{n-1,b-1}) + \frac{r}{b + r}E_{n-1,b},$$

avec $E_{0,b} = E_{n,0} = 0$. On multiplie par $b + r$.

**3.** À $u$ fixé, $F$ est une série entière en $v$, de rayon au moins $1$. Elle est donc dérivable par rapport à $v$ sur $]-1, 1[$, et $\dfrac{\partial F}{\partial v} = \displaystyle\sum_{(n, b) \in (\N^*)^2} bE_{n,b}\,u^n v^{b-1}$.

On multiplie la relation de la question 2 par $u^n v^b$, et on somme sur $(n, b) \in (\N^*)^2$. Toutes les familles sont sommables.

- $\displaystyle\sum (b + r)E_{n,b}\,u^n v^b = v\frac{\partial F}{\partial v} + rF$.
- $\displaystyle\sum b\,u^n v^b = \frac{u}{1 - u} \cdot \frac{v}{(1 - v)^2}$.
- $\displaystyle\sum bE_{n-1,b-1}\,u^n v^b = uv\sum (b' + 1)E_{n',b'}\,u^{n'}v^{b'} = uv\left( v\frac{\partial F}{\partial v} + F \right)$, avec $n' = n - 1$ et $b' = b - 1$.
- $\displaystyle\sum rE_{n-1,b}\,u^n v^b = ruF$.

On obtient $v\dfrac{\partial F}{\partial v} + rF = \dfrac{uv}{(1 - u)(1 - v)^2} + uv^2\dfrac{\partial F}{\partial v} + uvF + ruF$. En regroupant,

$$v(1 - uv)\frac{\partial F}{\partial v} + \big( r(1 - u) - uv \big)F = \frac{uv}{(1 - u)(1 - v)^2}.$$
""",
    r"Variables géométriques indépendantes : probabilité que $X_n \to +\infty$": r"""
**$A$ est un évènement.** Les $X_n$ sont à valeurs entières. Dire que $X_n(\omega) \to +\infty$ signifie que, pour tout $k \in \N^*$, $X_n(\omega) > k$ à partir d'un certain rang :

$$A = \bigcap_{k=1}^{+\infty}\bigcup_{N=1}^{+\infty}\bigcap_{n=N}^{+\infty} (X_n > k).$$

$A$ est obtenu à partir d'évènements par réunions et intersections dénombrables : c'est un évènement.

**Si $\displaystyle\sum p_n$ converge**, on fixe $k \in \N^*$. Alors $\mathbb{P}(X_n \leqslant k) = \displaystyle\sum_{i=1}^{k} \mathbb{P}(X_n = i) \leqslant kp_n$. La série $\displaystyle\sum \mathbb{P}(X_n \leqslant k)$ converge. D'après le lemme de Borel-Cantelli, presque sûrement, seul un nombre fini des évènements $(X_n \leqslant k)$ est réalisé. L'évènement $\displaystyle\bigcup_N\bigcap_{n \geqslant N} (X_n > k)$ est donc de probabilité $1$, pour tout $k$. Une intersection dénombrable d'évènements de probabilité $1$ est de probabilité $1$ : $\mathbb{P}(A) = 1$.

**Si $\displaystyle\sum p_n$ diverge**, on considère les évènements $(X_n = 1)$, de probabilité $p_n$. Ils sont indépendants. Pour $N \leqslant M$, comme $1 - x \leqslant e^{-x}$,

$$\mathbb{P}\left( \bigcap_{n=N}^{M} (X_n \neq 1) \right) = \prod_{n=N}^{M} (1 - p_n) \leqslant \exp\left( -\sum_{n=N}^{M} p_n \right) \xrightarrow[M \to +\infty]{} 0.$$

Donc, pour tout $N$, presque sûrement, il existe $n \geqslant N$ tel que $X_n = 1$. Presque sûrement, $X_n = 1$ pour une infinité de $n$, et $X_n$ ne tend pas vers $+\infty$ : $\mathbb{P}(A) = 0$.

**Conclusion.** $\mathbb{P}(A) = 1$ si $\displaystyle\sum p_n$ converge, et $\mathbb{P}(A) = 0$ sinon.
""",
    "Probabilité qu'une somme de variables géométriques passe par $s$": r"""
**1.** On dérive $n - 1$ fois $\dfrac{1}{1 - t} = \displaystyle\sum_{k=0}^{+\infty} t^k$ sur $]-1, 1[$ : $\dfrac{(n - 1)!}{(1 - t)^n} = \displaystyle\sum_{k=n-1}^{+\infty} \frac{k!}{(k - n + 1)!}t^{k-n+1}$. Avec $s = k - n + 1$,

$$\frac{1}{(1 - t)^n} = \sum_{s=0}^{+\infty} \binom{s + n - 1}{n - 1}t^s, \qquad |t| < 1.$$

**2.** Le produit de Cauchy de $n$ séries géométriques donne aussi

$$\frac{1}{(1 - t)^n} = \left( \sum_{k=0}^{+\infty} t^k \right)^n = \sum_{s=0}^{+\infty} \operatorname{card}\{(k_1, \dots, k_n) \in \N^n \mid k_1 + \dots + k_n = s\}\,t^s.$$

On conclut par unicité du développement en série entière.

**3.** On note $S_n = X_1 + \dots + X_n$. Comme $X_i \geqslant 1$, la suite $(S_n)$ est strictement croissante : les évènements $(S_n = s)$, pour $n \geqslant 1$, sont deux à deux incompatibles. De plus, $S_n \geqslant n$, donc $(S_n = s)$ est impossible si $n > s$.

**Loi de $S_n$.** Pour $k_i \geqslant 1$ et $k_1 + \dots + k_n = s$, l'indépendance donne

$$\mathbb{P}(X_1 = k_1, \dots, X_n = k_n) = \prod_{i=1}^{n} p(1 - p)^{k_i - 1} = p^n(1 - p)^{s-n}.$$

Le nombre de ces $n$-uplets s'obtient en posant $k_i' = k_i - 1$, de somme $s - n$ : d'après la question 2, c'est $\dbinom{s - 1}{n - 1}$.

**Conclusion.** D'après la formule du binôme,

$$\mathbb{P}\left( \bigcup_{n \geqslant 1} (S_n = s) \right) = \sum_{n=1}^{s} \binom{s - 1}{n - 1}p^n(1 - p)^{s-n} = p\sum_{j=0}^{s-1} \binom{s - 1}{j}p^j(1 - p)^{s-1-j} = p.$$

La probabilité est $p$, quel que soit $s$.
""",
}
