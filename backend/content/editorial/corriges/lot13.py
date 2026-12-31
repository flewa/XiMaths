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
}
