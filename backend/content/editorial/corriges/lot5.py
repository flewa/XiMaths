CORRIGES = {
    "Inégalité de Cauchy-Schwarz dans un espace préhilbertien réel": r"""
**1.** Si $y = 0$, les deux membres sont nuls. On suppose $y \neq 0$. Pour tout $t \in \R$,

$$0 \leq \|x + ty\|^2 = \|y\|^2 t^2 + 2 \langle x, y \rangle\, t + \|x\|^2.$$

C'est un trinôme en $t$, car $\|y\|^2 \neq 0$, et il est toujours positif. Son discriminant est donc négatif ou nul : $4 \langle x, y \rangle^2 - 4 \|x\|^2 \|y\|^2 \leq 0$. On en déduit $|\langle x, y \rangle| \leq \|x\| \|y\|$.

**2.** Si $y = 0$, il y a égalité, et $x$ et $y$ sont colinéaires. On suppose $y \neq 0$.

Il y a égalité si et seulement si le discriminant est nul, c'est-à-dire si le trinôme a une racine réelle $t_0$. Cela équivaut à $\|x + t_0 y\|^2 = 0$, soit $x = -t_0 y$. Donc il y a égalité si et seulement si $x$ et $y$ sont colinéaires.
""",
    "Cas d'égalité dans l'inégalité triangulaire pour des nombres complexes": r"""
**Si** $z_k = \lambda_k z_1$ avec $\lambda_k > 0$, on pose $\lambda_1 = 1$. Alors

$$\left| \sum_{k=1}^{n} z_k \right| = \left( \sum_{k=1}^{n} \lambda_k \right) |z_1| = \sum_{k=1}^{n} |z_k|.$$

**Réciproquement**, on suppose l'égalité. On pose $S = \displaystyle\sum_{k=1}^{n} z_k$. Comme $|S| = \displaystyle\sum |z_k| > 0$, on peut écrire $S = |S| e^{i\theta}$. Alors

$$\sum_{k=1}^{n} |z_k| = |S| = e^{-i\theta} S = \sum_{k=1}^{n} e^{-i\theta} z_k = \sum_{k=1}^{n} \operatorname{Re}\left( e^{-i\theta} z_k \right),$$

la dernière égalité venant de ce que $|S|$ est réel. Donc $\displaystyle\sum_{k=1}^{n} \left( |z_k| - \operatorname{Re}(e^{-i\theta} z_k) \right) = 0$. Chaque terme est positif, car $\operatorname{Re}(w) \leq |w|$ : ils sont tous nuls.

Or $\operatorname{Re}(w) = |w|$ signifie que $w$ est un réel positif. Donc $e^{-i\theta} z_k = |z_k|$, c'est-à-dire $z_k = |z_k| e^{i\theta}$ pour tout $k$. On obtient $z_k = \lambda_k z_1$, avec $\lambda_k = \dfrac{|z_k|}{|z_1|} > 0$.
""",
    "Inégalité de Hölder pour des sommes finies": r"""
**Inégalité de Young.** Pour tous $a, b \geq 0$, $ab \leq \dfrac{a^p}{p} + \dfrac{b^q}{q}$. C'est clair si $a$ ou $b$ est nul. Sinon, le logarithme est concave et $\dfrac{1}{p} + \dfrac{1}{q} = 1$, donc

$$\ln\left( \frac{a^p}{p} + \frac{b^q}{q} \right) \geq \frac{1}{p} \ln(a^p) + \frac{1}{q} \ln(b^q) = \ln(ab).$$

**Inégalité de Hölder.** On pose $X = \left( \displaystyle\sum |x_k|^p \right)^{1/p}$ et $Y = \left( \displaystyle\sum |y_k|^q \right)^{1/q}$. Si $X = 0$ ou $Y = 0$, tous les $x_k$ ou tous les $y_k$ sont nuls, et l'inégalité est vraie.

Sinon, on applique l'inégalité de Young à $a = \dfrac{|x_k|}{X}$ et $b = \dfrac{|y_k|}{Y}$, puis on somme sur $k$ :

$$\frac{1}{XY} \sum_{k=1}^{n} |x_k y_k| \leq \frac{1}{p} \sum_{k=1}^{n} \frac{|x_k|^p}{X^p} + \frac{1}{q} \sum_{k=1}^{n} \frac{|y_k|^q}{Y^q} = \frac{1}{p} + \frac{1}{q} = 1.$$

Donc $\left| \displaystyle\sum x_k y_k \right| \leq \sum |x_k y_k| \leq XY$.
""",
    r"Inégalité de Minkowski : $\|\cdot\|_p$ est une norme sur $\R^n$": r"""
**1.** Si $p = 1$, il suffit d'additionner les inégalités $|x_k + y_k| \leq |x_k| + |y_k|$. On suppose $p > 1$, et $q$ tel que $\dfrac{1}{p} + \dfrac{1}{q} = 1$. Alors

$$\sum_{k=1}^{n} |x_k + y_k|^p \leq \sum_{k=1}^{n} |x_k|\, |x_k + y_k|^{p-1} + \sum_{k=1}^{n} |y_k|\, |x_k + y_k|^{p-1}.$$

On applique l'inégalité de Hölder à chaque somme. Comme $(p - 1) q = p$,

$$\|x + y\|_p^p \leq \left( \|x\|_p + \|y\|_p \right) \left( \sum_{k=1}^{n} |x_k + y_k|^p \right)^{1/q} = \left( \|x\|_p + \|y\|_p \right) \|x + y\|_p^{p/q}.$$

Si $\|x + y\|_p = 0$, l'inégalité cherchée est évidente. Sinon, on divise par $\|x + y\|_p^{p/q}$. Comme $p - \dfrac{p}{q} = 1$, on obtient $\|x + y\|_p \leq \|x\|_p + \|y\|_p$.

**2.** L'inégalité triangulaire vient d'être établie. Il reste à vérifier :

- **homogénéité** : pour $\lambda \in \R$, $\|\lambda x\|_p = \left( |\lambda|^p \displaystyle\sum |x_k|^p \right)^{1/p} = |\lambda|\, \|x\|_p$ ;
- **séparation** : si $\|x\|_p = 0$, une somme de termes positifs est nulle, donc tous les $x_k$ sont nuls.

Donc $\|\cdot\|_p$ est une norme sur $\R^n$.
""",
    "Une fonction décroissante intégrable est négligeable devant $1/x$": r"""
Soit $x > 0$. Comme $f$ est décroissante, $f(t) \geq f(x)$ pour tout $t \in \left[ \dfrac{x}{2}, x \right]$. Comme $f$ est positive, on obtient, en intégrant,

$$0 \leq \frac{x}{2} f(x) \leq \int_{x/2}^{x} f(t)\,\mathrm{d}t.$$

On note $F(x) = \displaystyle\int_0^x f(t)\,\mathrm{d}t$, qui a une limite finie en $+\infty$. Alors

$$\int_{x/2}^{x} f(t)\,\mathrm{d}t = F(x) - F\left( \frac{x}{2} \right) \xrightarrow[x \to +\infty]{} 0.$$

D'après le théorème des gendarmes, $x f(x) \to 0$, c'est-à-dire $f(x) = o\left( \dfrac{1}{x} \right)$.
""",
    "Intégrale convergente et continuité uniforme : la fonction tend vers 0": r"""
On raisonne par l'absurde. Si $f$ ne tend pas vers $0$, il existe $\varepsilon > 0$ et une suite $(x_n)$ tendant vers $+\infty$ telle que $|f(x_n)| \geq 2\varepsilon$ pour tout $n$.

**Un petit intervalle où $f$ reste grande.** Par continuité uniforme, il existe $\eta > 0$ tel que $|x - y| \leq \eta$ entraîne $|f(x) - f(y)| \leq \varepsilon$. Pour tout $t \in [x_n, x_n + \eta]$, on a donc $|f(t) - f(x_n)| \leq \varepsilon$. Ainsi $f(t)$ a le signe de $f(x_n)$, et $|f(t)| \geq \varepsilon$. On intègre :

$$\left| \int_{x_n}^{x_n + \eta} f(t)\,\mathrm{d}t \right| = \int_{x_n}^{x_n + \eta} |f(t)|\,\mathrm{d}t \geq \varepsilon \eta.$$

**Contradiction.** L'intégrale converge, donc $F(x) = \displaystyle\int_0^x f(t)\,\mathrm{d}t$ a une limite finie, et

$$\int_{x_n}^{x_n + \eta} f(t)\,\mathrm{d}t = F(x_n + \eta) - F(x_n) \xrightarrow[n \to +\infty]{} 0.$$

C'est incompatible avec la minoration par $\varepsilon \eta > 0$. Donc $f(x) \to 0$.

La continuité uniforme de $f$ est essentielle : sans elle, $f$ pourrait avoir des pics de plus en plus fins.
""",
    r"Moyenne d'une fonction de carré intégrable : $\frac{1}{\sqrt{x}} \int_0^x f \to 0$": r"""
Soit $\varepsilon > 0$. Comme $\displaystyle\int_0^{+\infty} |f|^2$ converge, il existe $A > 0$ tel que $\displaystyle\int_A^{+\infty} |f(t)|^2\,\mathrm{d}t \leq \varepsilon^2$.

Pour $x > A$, on coupe l'intégrale en $A$. L'inégalité de Cauchy-Schwarz donne

$$\left| \int_A^x f(t)\,\mathrm{d}t \right| \leq \left( \int_A^x 1\,\mathrm{d}t \right)^{1/2} \left( \int_A^x |f(t)|^2\,\mathrm{d}t \right)^{1/2} \leq \sqrt{x}\, \varepsilon.$$

Donc

$$\left| \frac{1}{\sqrt{x}} \int_0^x f(t)\,\mathrm{d}t \right| \leq \frac{1}{\sqrt{x}} \int_0^A |f(t)|\,\mathrm{d}t + \varepsilon.$$

$A$ est fixé, donc le premier terme tend vers $0$ quand $x \to +\infty$. Pour $x$ assez grand, il est inférieur à $\varepsilon$, et l'ensemble est majoré par $2\varepsilon$. Ainsi $\dfrac{1}{\sqrt{x}} \displaystyle\int_0^x f(t)\,\mathrm{d}t \to 0$.
""",
    "Lemme de la puce : les valeurs d'adhérence forment un intervalle": r"""
Soit $V$ l'ensemble des valeurs d'adhérence. Pour montrer que $V$ est un intervalle, on prend $a < b$ dans $V$ et $c \in \, ]a, b[$, et on montre que $c \in V$.

Soient $\varepsilon > 0$ et $N \in \N$. On cherche $m \geq N$ tel que $|u_m - c| \leq \varepsilon$.

Comme $u_{n+1} - u_n \to 0$, il existe $n_0 \geq N$ tel que $|u_{n+1} - u_n| \leq \varepsilon$ pour tout $n \geq n_0$.

- $a < c$ est une valeur d'adhérence : il existe $p \geq n_0$ tel que $u_p < c$.
- $b > c$ est une valeur d'adhérence : il existe $q > p$ tel que $u_q > c$.

Soit $m$ le plus petit indice strictement supérieur à $p$ tel que $u_m \geq c$. Il existe, car $q$ convient. Par minimalité, $u_{m-1} < c$. Donc

$$0 \leq u_m - c < u_m - u_{m-1} \leq \varepsilon.$$

L'indice $m$ convient. Il y a donc des termes d'indice arbitrairement grand aussi proches de $c$ que l'on veut : $c \in V$.

La suite ne peut pas sauter par-dessus $c$ sans passer tout près, parce que ses pas deviennent petits.
""",
    "Comparaison série-intégrale à l'aide de la dérivée": r"""
Pour $n \in \N$, on pose $w_n = \displaystyle\int_n^{n+1} f(t)\,\mathrm{d}t - f(n) = \int_n^{n+1} \big( f(t) - f(n) \big)\,\mathrm{d}t$.

**La série $\sum w_n$ converge absolument.** Comme $f$ est de classe $C^1$, pour $t \in [n, n + 1]$,

$$|f(t) - f(n)| = \left| \int_n^t f'(s)\,\mathrm{d}s \right| \leq \int_n^{n+1} |f'(s)|\,\mathrm{d}s.$$

On intègre sur $[n, n + 1]$, de longueur $1$ : $|w_n| \leq \displaystyle\int_n^{n+1} |f'(s)|\,\mathrm{d}s$. Les sommes partielles de $\sum |w_n|$ sont donc majorées par $\displaystyle\int_0^{+\infty} |f'(s)|\,\mathrm{d}s$, qui est finie.

**Conclusion.** Pour tout $n \geq 1$,

$$\int_0^n f(t)\,\mathrm{d}t = \sum_{k=0}^{n-1} f(k) + \sum_{k=0}^{n-1} w_k.$$

La dernière somme a une limite finie. Donc $\displaystyle\int_0^n f(t)\,\mathrm{d}t$ a une limite finie si et seulement si $\displaystyle\sum_{k=0}^{n-1} f(k)$ en a une, c'est-à-dire si et seulement si la série $\sum f(n)$ converge.
""",
    r"Transformation d'Abel : convergence de $\sum u_n v_n$": r"""
**Transformation d'Abel.** On écrit $v_k = S_k - S_{k-1}$, avec $S_{-1} = 0$. Pour $n \geq 1$,

$$\sum_{k=0}^{n} u_k v_k = \sum_{k=0}^{n} u_k S_k - \sum_{k=0}^{n} u_k S_{k-1} = \sum_{k=0}^{n} u_k S_k - \sum_{k=0}^{n-1} u_{k+1} S_k = u_n S_n + \sum_{k=0}^{n-1} (u_k - u_{k+1}) S_k.$$

**Passage à la limite.** Soit $M$ un majorant de $(|S_n|)$.

- $|u_n S_n| \leq M u_n \to 0$.
- $(u_n)$ est décroissante, donc $u_k - u_{k+1} \geq 0$ et $|(u_k - u_{k+1}) S_k| \leq M (u_k - u_{k+1})$. La série de terme général $u_k - u_{k+1}$ est télescopique, et converge car $u_n \to 0$. Donc la série de terme général $(u_k - u_{k+1}) S_k$ converge absolument.

Les sommes partielles de $\sum u_n v_n$ ont donc une limite finie : la série converge.

Avec $v_n = (-1)^n$, on retrouve le théorème des séries alternées.
""",
    "Lemme de Fekete pour une suite sous-additive": r"""
On pose $\ell = \displaystyle\inf_{n \geq 1} \frac{a_n}{n}$, qui est un réel ou $-\infty$. Pour tout $n$, $\dfrac{a_n}{n} \geq \ell$. Il reste à majorer.

Soit $L > \ell$. Il existe $q \geq 1$ tel que $\dfrac{a_q}{q} < L$. Pour $n \geq 1$, on écrit la division euclidienne $n = kq + r$, avec $0 \leq r < q$. En posant $a_0 = 0$, la sous-additivité donne

$$a_n \leq k\, a_q + a_r \leq k\, a_q + M, \qquad \text{où} \quad M = \max_{0 \leq r < q} |a_r|.$$

On divise par $n$ :

$$\frac{a_n}{n} \leq \frac{kq}{n} \cdot \frac{a_q}{q} + \frac{M}{n}.$$

Quand $n \to +\infty$, $\dfrac{kq}{n} = 1 - \dfrac{r}{n} \to 1$ et $\dfrac{M}{n} \to 0$. Le membre de droite tend vers $\dfrac{a_q}{q} < L$. Donc, pour $n$ assez grand, $\ell \leq \dfrac{a_n}{n} < L$.

Ceci est vrai pour tout $L > \ell$ : $\dfrac{a_n}{n} \to \ell$, que $\ell$ soit un réel ou $-\infty$.
""",
    "Formule de Cauchy pour les coefficients d'une série entière": r"""
Soient $r \in \, ]0, R[$ et $n \in \N$. On remplace $f$ par sa série :

$$f(r e^{it})\, e^{-int} = \sum_{k=0}^{+\infty} a_k r^k e^{i(k - n)t}.$$

**Interversion.** Pour tout $t \in [0, 2\pi]$, $\left| a_k r^k e^{i(k - n)t} \right| = |a_k| r^k$. Comme $r < R$, la série de terme général $|a_k| r^k$ converge. La série de fonctions converge normalement sur le segment $[0, 2\pi]$, donc on peut l'intégrer terme à terme :

$$\int_0^{2\pi} f(r e^{it})\, e^{-int}\,\mathrm{d}t = \sum_{k=0}^{+\infty} a_k r^k \int_0^{2\pi} e^{i(k - n)t}\,\mathrm{d}t.$$

**Calcul.** Si $k = n$, l'intégrale vaut $2\pi$. Si $k \neq n$, elle vaut $\left[ \dfrac{e^{i(k - n)t}}{i(k - n)} \right]_0^{2\pi} = 0$. Il ne reste que le terme $k = n$ : la somme vaut $2\pi a_n r^n$. On divise par $2\pi r^n \neq 0$.
""",
    "La fonction cosinus hyperbolique est majorée par $e^{t^2/2}$": r"""
On compare les développements en série entière, valables pour tout $t \in \R$ :

$$\operatorname{ch} t = \sum_{n=0}^{+\infty} \frac{t^{2n}}{(2n)!}, \qquad e^{t^2/2} = \sum_{n=0}^{+\infty} \frac{t^{2n}}{2^n\, n!}.$$

Pour $n \geq 1$, $(2n)! = n! \times (n + 1)(n + 2) \cdots (2n)$. Le second facteur est un produit de $n$ entiers supérieurs ou égaux à $2$, donc $(2n)! \geq 2^n\, n!$. C'est aussi vrai pour $n = 0$.

Comme $t^{2n} \geq 0$, on a $\dfrac{t^{2n}}{(2n)!} \leq \dfrac{t^{2n}}{2^n\, n!}$ pour tout $n$. En sommant, $\operatorname{ch} t \leq e^{t^2/2}$.
""",
    "L'ensemble des nombres algébriques est dénombrable": r"""
**$\Q[X]$ est dénombrable.** Pour $n \in \N$, l'ensemble $\Q_n[X]$ des polynômes de degré au plus $n$ est en bijection avec $\Q^{n+1}$, par la liste des coefficients. Comme $\Q$ est dénombrable, le produit fini $\Q^{n+1}$ l'est aussi. Donc $\Q[X] = \displaystyle\bigcup_{n \in \N} \Q_n[X]$ est une réunion dénombrable d'ensembles dénombrables : il est dénombrable.

**Les nombres algébriques.** Pour $P \in \Q[X]$ non nul, on note $Z(P)$ l'ensemble de ses racines complexes, qui est fini. L'ensemble des nombres algébriques est

$$\mathcal{A} = \bigcup_{P \in \Q[X] \setminus \{0\}} Z(P).$$

C'est une réunion dénombrable d'ensembles finis : $\mathcal{A}$ est fini ou dénombrable. Comme il contient $\N$, car $n$ est racine de $X - n$, il est infini. Donc $\mathcal{A}$ est dénombrable.

Puisque $\C$ n'est pas dénombrable, il existe des nombres qui ne sont pas algébriques.
""",
    "Dans un compact, une suite converge si et seulement si elle a une seule valeur d'adhérence": r"""
**Si $(u_n)$ converge vers $\ell$**, toute sous-suite converge aussi vers $\ell$ : $\ell$ est l'unique valeur d'adhérence.

**Réciproquement**, on suppose que $(u_n)$ a une unique valeur d'adhérence $\ell$, et, par l'absurde, qu'elle ne converge pas vers $\ell$. Il existe alors $\varepsilon > 0$ et une infinité d'indices $n$ tels que $\|u_n - \ell\| \geq \varepsilon$. On en tire une sous-suite $(u_{\varphi(n)})$ telle que

$$\|u_{\varphi(n)} - \ell\| \geq \varepsilon \quad \text{pour tout } n.$$

Cette sous-suite est à valeurs dans le compact $K$ : elle a elle-même une sous-suite qui converge vers un point $\ell' \in K$. En passant à la limite dans l'inégalité, $\|\ell' - \ell\| \geq \varepsilon$, donc $\ell' \neq \ell$.

Or $\ell'$ est une valeur d'adhérence de $(u_n)$. Cela contredit l'unicité. Donc $(u_n)$ converge vers $\ell$.
""",
    "Un compact est recouvert par un nombre fini de boules de rayon donné": r"""
Soit $\varepsilon > 0$. On suppose, par l'absurde, qu'aucune réunion finie de boules de rayon $\varepsilon$ centrées dans $K$ ne recouvre $K$.

**Construction d'une suite.** On choisit $x_1 \in K$, qui n'est pas vide. Si $x_1, \dots, x_n$ sont construits, les boules $B(x_1, \varepsilon), \dots, B(x_n, \varepsilon)$ ne recouvrent pas $K$ : il existe $x_{n+1} \in K$ qui n'est dans aucune d'elles. On obtient une suite $(x_n)$ d'éléments de $K$ telle que

$$\|x_n - x_m\| \geq \varepsilon \quad \text{pour tous } n \neq m.$$

**Contradiction.** Comme $K$ est compact, $(x_n)$ admet une sous-suite convergente $(x_{\varphi(n)})$. Alors $\|x_{\varphi(n+1)} - x_{\varphi(n)}\| \to 0$, ce qui est impossible puisque cette distance est toujours supérieure ou égale à $\varepsilon$.

Il existe donc un nombre fini de points de $K$ qui conviennent.
""",
    "Théorème de Dini : convergence monotone vers une fonction continue": r"""
On pose $g_n = f - f_n$. Les fonctions $g_n$ sont continues, positives, la suite $(g_n(x))$ est décroissante pour tout $x$, et elle tend vers $0$.

On pose $M_n = \displaystyle\sup_{[a, b]} g_n$. Comme $g_n$ est continue sur un segment, il existe $x_n \in [a, b]$ tel que $M_n = g_n(x_n)$. La suite $(M_n)$ est décroissante et positive : elle converge vers un réel $M \geq 0$. On veut montrer que $M = 0$.

On extrait de $(x_n)$ une sous-suite $(x_{\varphi(n)})$ qui converge vers un point $x \in [a, b]$. On fixe un entier $p$. Pour $n$ tel que $\varphi(n) \geq p$,

$$g_p(x_{\varphi(n)}) \geq g_{\varphi(n)}(x_{\varphi(n)}) = M_{\varphi(n)} \geq M.$$

On fait tendre $n$ vers $+\infty$. Comme $g_p$ est continue, $g_p(x) \geq M$.

Ceci est vrai pour tout $p$. Or $g_p(x) \to 0$ quand $p \to +\infty$, donc $M = 0$. Ainsi $\displaystyle\sup_{[a, b]} |f - f_n| = M_n \to 0$ : la convergence est uniforme.
""",
    "Convergence uniforme d'une suite de fonctions et de la série des différences": r"""
Les sommes partielles de la série sont télescopiques. Pour $n \geq 1$,

$$S_{n-1} = \sum_{k=0}^{n-1} (f_{k+1} - f_k) = f_n - f_0.$$

**Si $(f_n)$ converge uniformément vers $f$**, alors

$$\sup_A |S_{n-1} - (f - f_0)| = \sup_A |f_n - f| \longrightarrow 0.$$

La série converge uniformément, et sa somme est $f - f_0$.

**Si la série converge uniformément**, on note $S$ sa somme, et on pose $f = S + f_0$. Alors

$$\sup_A |f_n - f| = \sup_A |S_{n-1} - S| \longrightarrow 0.$$

La suite $(f_n)$ converge uniformément vers $f$, et $S = f - f_0$.
""",
    "Lemme de Riemann-Lebesgue pour une fonction continue par morceaux sur un segment": r"""
**Fonctions en escalier.** Si $f$ est constante, égale à $c$ sur $]\alpha, \beta[$ et nulle ailleurs, alors, pour $\lambda > 0$,

$$\left| \int_\alpha^\beta c\, e^{i\lambda t}\,\mathrm{d}t \right| = |c| \left| \frac{e^{i\lambda \beta} - e^{i\lambda \alpha}}{i\lambda} \right| \leq \frac{2|c|}{\lambda} \xrightarrow[\lambda \to +\infty]{} 0.$$

Une fonction en escalier est, sauf en un nombre fini de points, une somme finie de telles fonctions. Par linéarité, le résultat est vrai pour elle.

**Cas général.** Soit $\varepsilon > 0$. Une fonction continue par morceaux sur un segment est limite uniforme de fonctions en escalier : il existe $\varphi$ en escalier telle que $|f(t) - \varphi(t)| \leq \varepsilon$ pour tout $t \in [a, b]$. Alors

$$\left| \int_a^b f(t)\, e^{i\lambda t}\,\mathrm{d}t \right| \leq \int_a^b |f(t) - \varphi(t)|\,\mathrm{d}t + \left| \int_a^b \varphi(t)\, e^{i\lambda t}\,\mathrm{d}t \right| \leq \varepsilon (b - a) + \left| \int_a^b \varphi(t)\, e^{i\lambda t}\,\mathrm{d}t \right|.$$

Le dernier terme tend vers $0$ : il est inférieur à $\varepsilon$ pour $\lambda$ assez grand. L'intégrale est alors majorée par $\varepsilon (b - a + 1)$ en module, ce qui conclut.
""",
    r"Sous-groupes de $(\R, +)$ : monogènes ou denses": r"""
$G$ contient un réel non nul et son opposé : $G \cap \, ]0, +\infty[$ n'est pas vide, et $a$ est bien défini.

**1.** On suppose $a > 0$.

**$a \in G$.** Sinon, la borne inférieure $a$ n'est pas atteinte. Il existe donc $g \in G$ tel que $a < g < 2a$, puis $h \in G$ tel que $a < h < g$. Alors $g - h \in G$ et $0 < g - h < a$, ce qui contredit la définition de $a$.

**$G = a\Z$.** Comme $a \in G$, $a\Z \subset G$. Réciproquement, soit $g \in G$. On pose $n = \left\lfloor \dfrac{g}{a} \right\rfloor$. Alors $r = g - na \in G$ et $0 \leq r < a$. Par définition de $a$, $r$ ne peut pas être strictement positif, donc $r = 0$ et $g = na$.

**2.** On suppose $a = 0$. Soient $x < y$ deux réels. On cherche un élément de $G$ dans $]x, y[$. Comme $a = 0$, il existe $g \in G$ tel que $0 < g < y - x$. On pose $n = \left\lfloor \dfrac{x}{g} \right\rfloor + 1$. Alors

$$x < ng \leq x + g < y, \qquad \text{et } ng \in G.$$

Donc $G$ est dense dans $\R$.
""",
    r"Tout hyperplan de $\mathcal{M}_n(\K)$ contient une matrice inversible": r"""
**1. Les formes linéaires.** Pour $A \in \mathcal{M}_n(\K)$, on note $\varphi_A : M \mapsto \operatorname{tr}(AM)$. L'application linéaire $A \mapsto \varphi_A$ est injective, car $\varphi_A(E_{ij}) = a_{ji}$. Les espaces $\mathcal{M}_n(\K)$ et son dual ont la même dimension : c'est un isomorphisme.

Un hyperplan $H$ est le noyau d'une forme linéaire non nulle : il existe $A \neq 0$ telle que $H = \{ M \mid \operatorname{tr}(AM) = 0 \}$.

**Une matrice inversible dans $H$.** Soit $r \geq 1$ le rang de $A$. Il existe $P, Q$ inversibles telles que $A = P J_r Q$, où $J_r = \operatorname{diag}(1, \dots, 1, 0, \dots, 0)$, avec $r$ fois $1$. Soit $N$ la matrice de la permutation circulaire, qui envoie $e_1$ sur $e_2$, $e_2$ sur $e_3$, …, $e_n$ sur $e_1$. Elle est inversible, et, comme $n \geq 2$, sa diagonale est nulle.

On pose $M = Q^{-1} N P^{-1}$, qui est inversible. Alors

$$\operatorname{tr}(AM) = \operatorname{tr}(P J_r Q Q^{-1} N P^{-1}) = \operatorname{tr}(J_r N) = \sum_{i=1}^{r} n_{ii} = 0.$$

Donc $M \in H$.

**2.** Si $n = 1$, $\mathcal{M}_1(\K)$ est de dimension $1$ : son seul hyperplan est $\{0\}$, qui ne contient aucune matrice inversible.
""",
    r"Deux matrices réelles semblables sur $\C$ le sont sur $\R$": r"""
On écrit $P = R + iS$, avec $R, S \in \mathcal{M}_n(\R)$. L'égalité $AP = PB$ devient $AR + iAS = RB + iSB$. Les matrices $A$ et $B$ sont réelles : en séparant parties réelles et imaginaires,

$$AR = RB, \qquad AS = SB.$$

Donc, pour tout $t \in \R$, $A(R + tS) = (R + tS)B$. Il reste à trouver un réel $t$ pour lequel $R + tS$ est inversible.

La fonction $D : t \mapsto \det(R + tS)$ est polynomiale. Ce polynôme n'est pas nul, car $D(i) = \det P \neq 0$. Il n'a donc qu'un nombre fini de racines, et il existe $t_0 \in \R$ tel que $D(t_0) \neq 0$.

On pose $Q = R + t_0 S \in \mathrm{GL}_n(\R)$. Alors $AQ = QB$, c'est-à-dire $B = Q^{-1} A Q$.
""",
    "Commutant d'un endomorphisme à $n$ valeurs propres distinctes": r"""
Soient $\lambda_1, \dots, \lambda_n$ les valeurs propres distinctes de $u$, et $(e_1, \dots, e_n)$ des vecteurs propres associés. Ils forment une famille libre de $n$ vecteurs, donc une base de $E$, et chaque sous-espace propre est la droite $\operatorname{Vect}(e_i)$.

**Un polynôme en $u$ commute avec $u$.** C'est immédiat : $\operatorname{Vect}(\operatorname{Id}_E, u, \dots, u^{n-1})$ est inclus dans le commutant.

**Réciproquement**, soit $v$ tel que $u \circ v = v \circ u$. Pour tout $i$, $u(v(e_i)) = v(u(e_i)) = \lambda_i v(e_i)$. Donc $v(e_i)$ est dans la droite propre associée à $\lambda_i$ : il existe $\mu_i \in \K$ tel que $v(e_i) = \mu_i e_i$.

Les $\lambda_i$ sont distincts. D'après l'interpolation de Lagrange, il existe $P \in \K_{n-1}[X]$ tel que $P(\lambda_i) = \mu_i$ pour tout $i$. Alors

$$P(u)(e_i) = P(\lambda_i) e_i = \mu_i e_i = v(e_i).$$

$P(u)$ et $v$ coïncident sur une base : $v = P(u) \in \operatorname{Vect}(\operatorname{Id}_E, u, \dots, u^{n-1})$.
""",
    "Diagonalisation simultanée de deux endomorphismes qui commutent": r"""
Comme $u$ est diagonalisable, $E = E_1 \oplus \dots \oplus E_r$, où $E_i = \operatorname{Ker}(u - \lambda_i \operatorname{Id})$ sont ses sous-espaces propres.

**Chaque $E_i$ est stable par $v$.** Soit $x \in E_i$. Alors $u(v(x)) = v(u(x)) = \lambda_i v(x)$, donc $v(x) \in E_i$.

**La restriction $v_i$ de $v$ à $E_i$ est diagonalisable.** Comme $v$ est diagonalisable, il est annulé par un polynôme scindé à racines simples. Ce polynôme annule aussi $v_i$, qui est donc diagonalisable.

**Conclusion.** Pour chaque $i$, on choisit une base $\mathcal{B}_i$ de $E_i$ formée de vecteurs propres de $v_i$. Ces vecteurs sont des vecteurs propres de $v$, et aussi de $u$, puisqu'ils sont dans $E_i$. La réunion des $\mathcal{B}_i$ est une base de $E$, car les $E_i$ sont en somme directe et engendrent $E$. Elle est formée de vecteurs propres communs à $u$ et à $v$.
""",
    "Une matrice de rang 1 est diagonalisable si et seulement si sa trace est non nulle": r"""
**1.** Les colonnes de $A$ sont toutes proportionnelles à une même colonne $C \neq 0$. Donc $A = CL$, où $L$ est une matrice ligne non nulle. Le produit $LC$ est un scalaire, et $LC = \operatorname{tr}(LC) = \operatorname{tr}(CL) = \operatorname{tr}(A)$. Ainsi

$$A^2 = C (LC) L = \operatorname{tr}(A)\, CL = \operatorname{tr}(A)\, A.$$

**2. Si $\operatorname{tr}(A) \neq 0$**, le polynôme $X^2 - \operatorname{tr}(A) X = X (X - \operatorname{tr}(A))$ annule $A$. Il est scindé à racines simples, donc $A$ est diagonalisable.

**Si $\operatorname{tr}(A) = 0$**, alors $A^2 = 0$ : la seule valeur propre possible de $A$ est $0$. Si $A$ était diagonalisable, elle serait semblable à la matrice nulle, donc nulle. C'est faux, car elle est de rang $1$. Donc $A$ n'est pas diagonalisable.
""",
    "Racine carrée d'une matrice symétrique positive": r"""
**Existence.** D'après le théorème spectral, $A = P \operatorname{diag}(\lambda_1, \dots, \lambda_n) P^\top$, avec $P$ orthogonale et $\lambda_i \geq 0$. On pose

$$R = P \operatorname{diag}\left( \sqrt{\lambda_1}, \dots, \sqrt{\lambda_n} \right) P^\top.$$

Alors $R$ est symétrique, à valeurs propres positives, et $R^2 = A$.

**Unicité.** Soit $R \in \mathcal{S}_n^+(\R)$ telle que $R^2 = A$. On montre que ses sous-espaces propres sont déterminés par $A$.

Soient $\mu_1, \dots, \mu_r \geq 0$ les valeurs propres distinctes de $R$. Si $RX = \mu_i X$, alors $AX = R^2 X = \mu_i^2 X$. Donc

$$\operatorname{Ker}(R - \mu_i I_n) \subset \operatorname{Ker}(A - \mu_i^2 I_n).$$

Les $\mu_i$ sont positifs et distincts, donc les $\mu_i^2$ sont distincts : les espaces $\operatorname{Ker}(A - \mu_i^2 I_n)$ sont en somme directe. Comme $R$ est diagonalisable, la somme des dimensions des $\operatorname{Ker}(R - \mu_i I_n)$ est $n$. Les inclusions sont donc des égalités, et les $\mu_i^2$ sont toutes les valeurs propres de $A$.

Ainsi, sur chaque sous-espace propre $\operatorname{Ker}(A - \lambda I_n)$, $R$ est l'homothétie de rapport $\sqrt{\lambda}$. Cela détermine $R$ : elle est unique.
""",
    "Décomposition polaire d'une matrice inversible": r"""
On utilise le résultat suivant : toute matrice symétrique positive admet une unique racine carrée symétrique positive.

**Analyse.** Si $A = OS$, avec $O$ orthogonale et $S \in \mathcal{S}_n^{++}(\R)$, alors

$$A^\top A = S^\top O^\top O S = S^2.$$

Donc $S$ est la racine carrée symétrique positive de $A^\top A$, qui est unique, et $O = A S^{-1}$. Le couple, s'il existe, est unique.

**Synthèse.** $A^\top A$ est symétrique. Pour $X \neq 0$, $X^\top A^\top A X = \|AX\|^2 > 0$, car $A$ est inversible : $A^\top A \in \mathcal{S}_n^{++}(\R)$. Soit $S$ sa racine carrée symétrique positive. Ses valeurs propres sont les racines carrées de celles de $A^\top A$, donc strictement positives : $S \in \mathcal{S}_n^{++}(\R)$, et $S$ est inversible.

On pose $O = A S^{-1}$. Alors

$$O^\top O = S^{-1} A^\top A S^{-1} = S^{-1} S^2 S^{-1} = I_n.$$

Donc $O$ est orthogonale, et $A = OS$.
""",
    r"Norme subordonnée euclidienne et valeurs propres de $A^\top A$": r"""
**1.** $S^\top = (A^\top A)^\top = A^\top A = S$. Si $\lambda$ est une valeur propre de $S$ et $X$ un vecteur propre unitaire associé,

$$\lambda = X^\top S X = X^\top A^\top A X = \|AX\|^2 \geq 0.$$

Donc $S$ est symétrique positive.

**2.** On montre que $\operatorname{Ker} S = \operatorname{Ker} A$. Si $AX = 0$, alors $SX = A^\top A X = 0$. Réciproquement, si $SX = 0$, alors $\|AX\|^2 = X^\top S X = 0$, donc $AX = 0$. D'après le théorème du rang, $\operatorname{rg}(S) = \operatorname{rg}(A)$.

**3.** D'après le théorème spectral, il existe une base orthonormée $(e_1, \dots, e_n)$ de vecteurs propres de $S$, de valeurs propres $\lambda_1 \leq \dots \leq \lambda_n$. Pour $X = \displaystyle\sum x_i e_i$ de norme $1$,

$$\|AX\|^2 = X^\top S X = \sum_{i=1}^{n} \lambda_i x_i^2 \leq \lambda_n \sum_{i=1}^{n} x_i^2 = \lambda_n.$$

Il y a égalité pour $X = e_n$. Donc $|||A|||^2 = \lambda_n$, et $|||A||| = \displaystyle\max_{\lambda \in \operatorname{Sp}(S)} \sqrt{\lambda}$.
""",
    "Inégalité de Chernoff": r"""
Soit $t \in \R$. Comme $\lambda > 0$, la fonction $x \mapsto e^{\lambda x}$ est strictement croissante. On a donc l'égalité d'événements

$$\{X \geq t\} = \{e^{\lambda X} \geq e^{\lambda t}\}.$$

La variable $Y = e^{\lambda X}$ est positive et d'espérance finie, et le réel $a = e^{\lambda t}$ est strictement positif. L'inégalité de Markov donne

$$P(X \geq t) = P(Y \geq a) \leq \frac{E(Y)}{a} = e^{-\lambda t}\, E\left(e^{\lambda X}\right).$$

**Rappel de l'inégalité de Markov.** On a $a\, \mathbf{1}_{\{Y \geq a\}} \leq Y$, car $Y$ est positive. En prenant l'espérance, $a\, P(Y \geq a) \leq E(Y)$.

**Pour s'en servir.** La majoration est vraie pour tous les $\lambda > 0$ permis : on choisit ensuite celui qui la rend la plus petite,

$$P(X \geq t) \leq \inf_{\lambda} \, e^{-\lambda t}\, E\left(e^{\lambda X}\right).$$
""",
    "Somme de variables de Rademacher : une inégalité de concentration": r"""
**1.** $E(e^{t X_k}) = \dfrac{e^t + e^{-t}}{2} = \operatorname{ch} t$. Les variables $e^{t X_k}$ sont indépendantes, donc $E(e^{t S_n}) = (\operatorname{ch} t)^n$.

Or $\operatorname{ch} t \leq e^{t^2/2}$ : on compare terme à terme les séries $\displaystyle\sum \frac{t^{2k}}{(2k)!}$ et $\displaystyle\sum \frac{t^{2k}}{2^k k!}$, avec $(2k)! \geq 2^k k!$. Donc $E(e^{t S_n}) \leq e^{n t^2/2}$.

**2.** Soient $\lambda > 0$ et $t > 0$. L'exponentielle est croissante, et l'inégalité de Markov s'applique à la variable positive $e^{t S_n}$ :

$$P(S_n \geq n\lambda) = P\left( e^{t S_n} \geq e^{t n \lambda} \right) \leq e^{-t n \lambda} E(e^{t S_n}) \leq \exp\left( n \left( \frac{t^2}{2} - t\lambda \right) \right).$$

On choisit la meilleure valeur de $t$. Le trinôme $\dfrac{t^2}{2} - t\lambda$ est minimal pour $t = \lambda$, où il vaut $-\dfrac{\lambda^2}{2}$. Donc

$$P(S_n \geq n\lambda) \leq e^{-n\lambda^2/2}.$$
""",
    "Premier lemme de Borel-Cantelli": r"""
Pour $n \geq 1$, on pose $B_n = \displaystyle\bigcup_{k \geq n} A_k$. Par définition, $\displaystyle\limsup_n A_n = \bigcap_{n \geq 1} B_n$ est inclus dans chaque $B_n$. La probabilité d'une réunion dénombrable est inférieure à la somme des probabilités, donc

$$0 \leq P\left( \limsup_n A_n \right) \leq P(B_n) \leq \sum_{k=n}^{+\infty} P(A_k).$$

Le membre de droite est le reste d'une série convergente : il tend vers $0$ quand $n \to +\infty$. Le membre central ne dépend pas de $n$. Donc $P\left( \displaystyle\limsup_n A_n \right) = 0$.

L'événement contraire est donc presque sûr : seul un nombre fini des $A_n$ est réalisé.
""",
}
