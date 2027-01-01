CORRIGES = {
    "Population de truites : une suite arithmético-géométrique": r"""
**1.** $0{,}2\,\ell = 60$, donc $\ell = 300$.

**2.** On soustrait l'égalité $\ell = 0{,}8\,\ell + 60$ à la relation de récurrence :

$$u_{n+1} - \ell = 0{,}8\,(u_n - \ell).$$

La suite $(u_n - \ell)$ est géométrique, de raison $0{,}8$ et de premier terme $u_0 - 300 = -100$. Donc $u_n = 300 - 100 \times 0{,}8^n$ pour tout $n \in \N$.

**3.** Comme $0 < 0{,}8 < 1$, $0{,}8^n \to 0$ et $u_n \to 300$. La population se stabilise vers $300$ truites. À ce niveau, les $20\,\%$ qui disparaissent représentent $60$ truites : c'est exactement ce que l'on réintroduit.
""",
    "Croissance logistique d'une population": r"""
**1.** $N$ ne s'annule pas, donc $z = \dfrac{1}{N}$ est dérivable, et

$$z' = -\frac{N'}{N^2} = -\frac{1}{N}\left( 1 - \frac{N}{1000} \right) = -z + \frac{1}{1000}.$$

C'est une équation différentielle linéaire du premier ordre : $z' + z = \dfrac{1}{1000}$.

**2.** La constante $\dfrac{1}{1000}$ est une solution particulière. Donc $z(t) = \dfrac{1}{1000} + C e^{-t}$. Comme $z(0) = \dfrac{1}{100}$, $C = \dfrac{9}{1000}$. On en déduit

$$N(t) = \frac{1}{z(t)} = \frac{1000}{1 + 9e^{-t}} \xrightarrow[t \to +\infty]{} 1000.$$

**3.** $N(t) = 500$ équivaut à $1 + 9e^{-t} = 2$, soit $e^{-t} = \dfrac{1}{9}$, donc $t = \ln 9 = 2\ln 3 \approx 2{,}2$.
""",
    "Équilibre de Hardy-Weinberg": r"""
**1.** Les deux allèles sont tirés indépendamment :

$$P(AA) = p^2, \qquad P(aa) = q^2, \qquad P(Aa) = pq + qp = 2pq.$$

**2.** Un individu $AA$ porte deux allèles $A$, un individu $Aa$ un seul. La fréquence de $A$ à la génération suivante est donc

$$\frac{2p^2 + 2pq}{2} = p^2 + pq = p(p + q) = p.$$

**3.** On étudie $h(p) = 2p(1 - p)$ sur $[0, 1]$. $h'(p) = 2 - 4p$ est positif sur $\left[0, \frac{1}{2}\right]$ et négatif sur $\left[\frac{1}{2}, 1\right]$. Le maximum est atteint pour $p = \dfrac{1}{2}$, et vaut $\dfrac{1}{2}$ : la moitié de la population est alors hétérozygote.
""",
    "Germination de cinq graines : une loi binomiale": r"""
**1.** On répète $5$ fois, de façon indépendante, une expérience qui réussit avec la probabilité $0{,}8$. $X$ compte les succès : il suit la loi binomiale $\mathcal{B}(5\,;\,0{,}8)$. Donc

$$E(X) = 5 \times 0{,}8 = 4, \qquad V(X) = 5 \times 0{,}8 \times 0{,}2 = 0{,}8.$$

**2.** On écrit $0{,}8 = \dfrac{4}{5}$ :

$$P(X \geq 4) = \binom{5}{4} \left( \frac{4}{5} \right)^4 \frac{1}{5} + \left( \frac{4}{5} \right)^5 = \frac{5 \times 256 + 1024}{3125} = \frac{2304}{3125} \approx 0{,}74.$$
""",
    "Modèle de Leslie à deux classes d'âge": r"""
**1.** $\operatorname{tr} A = 1$ et $\det A = -2$, donc $\chi_A = X^2 - X - 2 = (X - 2)(X + 1)$. Les valeurs propres sont $2$ et $-1$.

- Pour $2$ : $\frac{1}{2} j = 2a$ donne $j = 4a$. Un vecteur propre est $(4, 1)$.
- Pour $-1$ : $\frac{1}{2} j = -a$ donne $j = -2a$. Un vecteur propre est $(2, -1)$.

**2.** On décompose la population de départ : $(10, 10) = \alpha(4, 1) + \beta(2, -1)$ donne $4\alpha + 2\beta = 10$ et $\alpha - \beta = 10$, donc $\alpha = 5$ et $\beta = -5$. Chaque année, le premier terme est multiplié par $2$ et le second par $-1$ :

$$j_n = 20 \cdot 2^n - 10\,(-1)^n, \qquad a_n = 5 \cdot 2^n + 5\,(-1)^n.$$

**3.** On divise le numérateur et le dénominateur par $2^n$ :

$$\frac{j_n}{a_n} = \frac{20 - 10\left(-\frac{1}{2}\right)^n}{5 + 5\left(-\frac{1}{2}\right)^n} \longrightarrow 4.$$

À long terme, il y a $4$ juvéniles pour un adulte. C'est le rapport donné par le vecteur propre $(4, 1)$ de la plus grande valeur propre.
""",
    "Durée de vie exponentielle : médiane et absence de mémoire": r"""
**1.** Pour $t \geq 0$, $P(T > t) = \displaystyle\int_t^{+\infty} \lambda e^{-\lambda u}\,\mathrm{d}u = e^{-\lambda t}$. L'espérance se calcule par parties :

$$E(T) = \int_0^{+\infty} t\, \lambda e^{-\lambda t}\,\mathrm{d}t = \left[ -t e^{-\lambda t} \right]_0^{+\infty} + \int_0^{+\infty} e^{-\lambda t}\,\mathrm{d}t = \frac{1}{\lambda}.$$

**2.** Soient $s, t \geq 0$. L'évènement $(T > s + t)$ est inclus dans $(T > s)$, donc

$$P(T > s + t \mid T > s) = \frac{P(T > s + t)}{P(T > s)} = \frac{e^{-\lambda(s + t)}}{e^{-\lambda s}} = e^{-\lambda t} = P(T > t).$$

L'individu ne vieillit pas : avoir déjà vécu $s$ années ne change pas la loi du temps qui lui reste.

**3.** $\dfrac{1}{\lambda} = 10$, donc $\lambda = \dfrac{1}{10}$. On cherche $m$ tel que $1 - e^{-m/10} = \dfrac{1}{2}$, soit $m = 10\ln 2 \approx 6{,}9$ ans.

La médiane est inférieure à la moyenne : quelques durées de vie très longues tirent la moyenne vers le haut.
""",
    "Droite des moindres carrés pour trois points": r"""
**1.** $S(a, b) = (1 - b)^2 + (3 - a - b)^2 + (4 - 2a - b)^2$. En développant,

$$S(a, b) = 5a^2 + 6ab + 3b^2 - 22a - 16b + 26,$$

$$\frac{\partial S}{\partial a} = 10a + 6b - 22, \qquad \frac{\partial S}{\partial b} = 6a + 6b - 16.$$

**2.** On annule les deux dérivées. Par différence, $4a = 6$, donc $a = \dfrac{3}{2}$, puis $b = \dfrac{16 - 9}{6} = \dfrac{7}{6}$. L'unique point critique est $\left( \dfrac{3}{2}, \dfrac{7}{6} \right)$.

**3.** On pose $a = \dfrac{3}{2} + h$ et $b = \dfrac{7}{6} + k$. Les termes de degré $1$ disparaissent au point critique :

$$S(a, b) - S\left( \tfrac{3}{2}, \tfrac{7}{6} \right) = 5h^2 + 6hk + 3k^2 = 3(h + k)^2 + 2h^2 \geq 0.$$

$S$ atteint donc son minimum en ce point. La droite des moindres carrés est $y = \dfrac{3}{2}x + \dfrac{7}{6}$, de pente $\dfrac{3}{2}$.
""",
    "Somme de la série de terme général $n^2/3^n$": r"""
**1.** On pose $u_n = \dfrac{n^2}{3^n}$. Par croissances comparées, $n^2 u_n = \dfrac{n^4}{3^n} \to 0$, donc $u_n = o\left( \dfrac{1}{n^2} \right)$. La série converge par comparaison à une série de Riemann.

**2.** Pour $|x| < 1$, les séries géométriques dérivées donnent

$$\sum_{n=1}^{+\infty} n x^{n-1} = \frac{1}{(1 - x)^2}, \qquad \sum_{n=2}^{+\infty} n(n - 1) x^{n-2} = \frac{2}{(1 - x)^3}.$$

On écrit $n^2 = n(n - 1) + n$. Les deux séries convergent, donc, pour $x = \dfrac{1}{3}$,

$$\sum_{n=0}^{+\infty} \frac{n^2}{3^n} = \frac{2x^2}{(1 - x)^3} + \frac{x}{(1 - x)^2} = \frac{2/9}{8/27} + \frac{1/3}{4/9} = \frac{3}{4} + \frac{3}{4} = \frac{3}{2}.$$
""",
    "Suite récurrente linéaire d'ordre 2 : $u_{n+2} = 5u_{n+1} - 6u_n$": r"""
**1.** L'équation caractéristique $r^2 - 5r + 6 = (r - 2)(r - 3) = 0$ a deux racines réelles distinctes, $2$ et $3$. Il existe donc $\lambda, \mu \in \R$ tels que $u_n = \lambda 2^n + \mu 3^n$ pour tout $n$. Les premiers termes donnent

$$\begin{cases} \lambda + \mu = 1 \\ 2\lambda + 3\mu = 4, \end{cases} \qquad \text{donc} \qquad \mu = 2, \quad \lambda = -1.$$

Ainsi $u_n = 2 \cdot 3^n - 2^n$ pour tout $n \in \N$.

**2.** $u_5 = 2 \times 243 - 32 = 454$. On factorise par la plus grande puissance :

$$\frac{u_{n+1}}{u_n} = \frac{2 \cdot 3^{n+1} - 2^{n+1}}{2 \cdot 3^n - 2^n} = \frac{6 - 2\left( \frac{2}{3} \right)^n}{2 - \left( \frac{2}{3} \right)^n} \longrightarrow 3.$$
""",
    "Attendre la première boule rouge : rang pair ou impair": r"""
**1.** Les tirages sont indépendants, avec à chaque fois une probabilité $\dfrac{2}{5}$ d'obtenir une boule rouge. $X$ est le rang du premier succès : il suit la loi géométrique de paramètre $\dfrac{2}{5}$. Pour $k \geq 1$,

$$P(X = k) = \left( \frac{3}{5} \right)^{k-1} \frac{2}{5}, \qquad E(X) = \frac{5}{2}.$$

**2.** On somme sur les rangs pairs $k = 2m$, avec $m \geq 1$. C'est une série géométrique de raison $\dfrac{9}{25}$ :

$$P(X \text{ pair}) = \sum_{m=1}^{+\infty} \left( \frac{3}{5} \right)^{2m-1} \frac{2}{5} = \frac{3}{5} \cdot \frac{2}{5} \cdot \frac{1}{1 - \frac{9}{25}} = \frac{6}{25} \cdot \frac{25}{16} = \frac{3}{8}.$$

Le rang impair est plus probable, car $X = 1$ est la valeur la plus probable.
""",
    "Fidélité à une marque : une chaîne de Markov à deux états": r"""
**1.** On note $A_n$ l'évènement « il achète $A$ la semaine $n$ ». D'après la formule des probabilités totales,

$$a_{n+1} = P(A_n) P(A_{n+1} \mid A_n) + P(\overline{A_n}) P(A_{n+1} \mid \overline{A_n}) = 0{,}8\,a_n + 0{,}3\,(1 - a_n) = 0{,}5\,a_n + 0{,}3.$$

**2.** On cherche $\ell$ tel que $\ell = 0{,}5\,\ell + 0{,}3$ : $\ell = 0{,}6$. Alors $a_{n+1} - 0{,}6 = 0{,}5\,(a_n - 0{,}6)$ : la suite $(a_n - 0{,}6)$ est géométrique de raison $0{,}5$. Comme $a_0 = 1$,

$$a_n = 0{,}6 + 0{,}4 \times 0{,}5^n.$$

**3.** $0{,}5^n \to 0$, donc $a_n \to 0{,}6 = \dfrac{3}{5}$. Cette limite ne dépend pas de l'achat de la semaine $0$ : avec $a_0$ quelconque, $a_n = 0{,}6 + (a_0 - 0{,}6) \times 0{,}5^n$ a la même limite.
""",
    "Maximiser une utilité sous contrainte de budget": r"""
**1.** $y = \dfrac{12 - 2x}{3} = 4 - \dfrac{2}{3}x$. La condition $y > 0$ s'écrit $x < 6$. Donc, pour $x \in \, ]0, 6[$,

$$u(x) = x\left( 4 - \frac{2}{3}x \right) = 4x - \frac{2}{3}x^2.$$

**2.** $u'(x) = 4 - \dfrac{4}{3}x$ est positif pour $x < 3$, nul pour $x = 3$, négatif pour $x > 3$. Le maximum est atteint en $x = 3$, d'où $y = 2$. L'utilité maximale est $U(3, 2) = 6$.

**3.** $\dfrac{\partial U}{\partial x} = y$ et $\dfrac{\partial U}{\partial y} = x$. En $(3, 2)$, leur rapport est $\dfrac{2}{3}$, qui est aussi le rapport des prix. Au meilleur panier, on ne gagne rien à échanger un peu d'un bien contre l'autre au prix du marché.
""",
    r"Densité $c\,x(1 - x)$ sur $[0, 1]$ : constante, espérance, variance": r"""
**1.** Il faut que $f$ soit positive, donc $c \geq 0$, et que son intégrale vaille $1$ :

$$\int_0^1 c\,x(1 - x)\,\mathrm{d}x = c\left( \frac{1}{2} - \frac{1}{3} \right) = \frac{c}{6} = 1, \qquad \text{donc} \qquad c = 6.$$

La fonction obtenue est positive et continue : c'est une densité.

**2.** On calcule les deux premiers moments :

$$E(X) = 6\int_0^1 (x^2 - x^3)\,\mathrm{d}x = 6\left( \frac{1}{3} - \frac{1}{4} \right) = \frac{1}{2}, \qquad E(X^2) = 6\int_0^1 (x^3 - x^4)\,\mathrm{d}x = 6\left( \frac{1}{4} - \frac{1}{5} \right) = \frac{3}{10}.$$

Donc $V(X) = \dfrac{3}{10} - \dfrac{1}{4} = \dfrac{1}{20}$. L'espérance était prévisible, car la densité est symétrique par rapport à $\dfrac{1}{2}$.
""",
    "Estimer le paramètre d'une loi uniforme par le maximum de l'échantillon": r"""
**1.** Pour $x \in [0, \theta]$, $(M_n \leq x)$ signifie que toutes les variables sont inférieures à $x$. Par indépendance, $P(M_n \leq x) = \left( \dfrac{x}{\theta} \right)^n$. La fonction de répartition vaut $0$ avant $0$ et $1$ après $\theta$. En dérivant, une densité de $M_n$ est

$$x \mapsto \frac{n x^{n-1}}{\theta^n} \ \text{ sur } [0, \theta], \quad 0 \text{ ailleurs}.$$

**2.** $E(M_n) = \displaystyle\int_0^\theta \frac{n x^n}{\theta^n}\,\mathrm{d}x = \frac{n}{n + 1}\,\theta$. L'estimateur $T_n = \dfrac{n + 1}{n} M_n$ vérifie donc $E(T_n) = \theta$ : il est sans biais.

**3.** $E(M_n^2) = \displaystyle\int_0^\theta \frac{n x^{n+1}}{\theta^n}\,\mathrm{d}x = \frac{n}{n + 2}\,\theta^2$. Donc

$$V(T_n) = \frac{(n + 1)^2}{n^2} \cdot \frac{n}{n + 2}\,\theta^2 - \theta^2 = \frac{(n + 1)^2 - n(n + 2)}{n(n + 2)}\,\theta^2 = \frac{\theta^2}{n(n + 2)}.$$

D'autre part, $V(X_i) = \dfrac{\theta^2}{12}$, donc $V(2\,\overline{X}_n) = \dfrac{4}{n} \cdot \dfrac{\theta^2}{12} = \dfrac{\theta^2}{3n}$.

Comme $n + 2 \geq 3$, $V(T_n) \leq V(2\,\overline{X}_n)$, avec égalité seulement pour $n = 1$. On préfère $T_n$ : sa variance est de l'ordre de $\dfrac{1}{n^2}$, celle de l'autre de l'ordre de $\dfrac{1}{n}$.
""",
    "Bureaux d'association comptant au moins une femme": r"""
**1.** Les trois fonctions sont différentes, donc l'ordre compte. On choisit le président ($12$ possibilités), puis le trésorier ($11$), puis le secrétaire ($10$) : $12 \times 11 \times 10 = 1320$ bureaux.

**2.** On compte le contraire, c'est-à-dire les bureaux sans aucune femme : $7 \times 6 \times 5 = 210$. Le nombre de bureaux qui comptent au moins une femme est donc

$$1320 - 210 = 1110.$$
""",
    "Courbe de Lorenz et indice de Gini": r"""
**1.** $L(0) = 0$ et $L(1) = \dfrac{1 + 1}{2} = 1$. Sur $[0, 1]$,

$$L'(x) = \frac{2x + 3x^2}{2} \geq 0, \qquad L''(x) = \frac{2 + 6x}{2} > 0.$$

$L$ est croissante et convexe. De plus, $x^2 \leq x$ et $x^3 \leq x$ sur $[0, 1]$, donc $L(x) \leq \dfrac{x + x}{2} = x$.

**2.** $L\left( \dfrac{1}{2} \right) = \dfrac{\frac{1}{4} + \frac{1}{8}}{2} = \dfrac{3}{16}$. La moitié la plus modeste détient environ $19\,\%$ du revenu total.

**3.** $\displaystyle\int_0^1 L(x)\,\mathrm{d}x = \frac{1}{2}\left( \frac{1}{3} + \frac{1}{4} \right) = \frac{7}{24}$. Donc

$$G = 2\left( \frac{1}{2} - \frac{7}{24} \right) = 1 - \frac{7}{12} = \frac{5}{12}.$$
""",
    "Modèle de Leontief à deux secteurs": r"""
**1.** La production de chaque secteur couvre ce que consomment les deux secteurs, plus la demande des ménages :

$$\begin{cases} x_1 = 0{,}2\,x_1 + 0{,}3\,x_2 + 30 \\ x_2 = 0{,}4\,x_1 + 0{,}1\,x_2 + 60. \end{cases}$$

C'est $X = AX + D$, soit $(I_2 - A)X = D$, avec $A = \begin{pmatrix} 0{,}2 & 0{,}3 \\ 0{,}4 & 0{,}1 \end{pmatrix}$ et $D = \begin{pmatrix} 30 \\ 60 \end{pmatrix}$.

**2.** $I_2 - A = \begin{pmatrix} 0{,}8 & -0{,}3 \\ -0{,}4 & 0{,}9 \end{pmatrix}$ a pour déterminant $0{,}72 - 0{,}12 = 0{,}6 \neq 0$ : elle est inversible, et

$$(I_2 - A)^{-1} = \frac{1}{0{,}6} \begin{pmatrix} 0{,}9 & 0{,}3 \\ 0{,}4 & 0{,}8 \end{pmatrix} = \begin{pmatrix} \frac{3}{2} & \frac{1}{2} \\[0.5ex] \frac{2}{3} & \frac{4}{3} \end{pmatrix}.$$

**3.** $X = (I_2 - A)^{-1} D$ donne $x_1 = 45 + 30 = 75$ et $x_2 = 20 + 80 = 100$. La production totale est $175$ unités, pour une demande des ménages de $90$ : le reste est consommé par les secteurs eux-mêmes.
""",
    r"Intégrale de $\ln x / x^2$ sur $[1, +\infty[$": r"""
**Convergence.** La fonction est continue et positive sur $[1, +\infty[$. Par croissances comparées, $x^{3/2} \cdot \dfrac{\ln x}{x^2} = \dfrac{\ln x}{\sqrt{x}} \to 0$, donc $\dfrac{\ln x}{x^2} = o\left( \dfrac{1}{x^{3/2}} \right)$, qui est intégrable en $+\infty$. L'intégrale converge.

**Calcul.** Pour $A > 1$, on intègre par parties, avec $u(x) = \ln x$ et $v(x) = -\dfrac{1}{x}$ :

$$\int_1^A \frac{\ln x}{x^2}\,\mathrm{d}x = \left[ -\frac{\ln x}{x} \right]_1^A + \int_1^A \frac{\mathrm{d}x}{x^2} = -\frac{\ln A}{A} + 1 - \frac{1}{A}.$$

Quand $A \to +\infty$, on obtient $\displaystyle\int_1^{+\infty} \frac{\ln x}{x^2}\,\mathrm{d}x = 1$.
""",
    "Appels à un standard : une loi de Poisson": r"""
**1.** On reconnaît la série exponentielle : $\displaystyle\sum_{k=0}^{+\infty} e^{-2} \frac{2^k}{k!} = e^{-2} \cdot e^2 = 1$. L'espérance est égale au paramètre : $E(X) = 2$.

**2.** On passe par le contraire :

$$P(X \geq 2) = 1 - P(X = 0) - P(X = 1) = 1 - e^{-2} - 2e^{-2} = 1 - 3e^{-2} \approx 0{,}59.$$

**3.** On compare deux probabilités successives : $\dfrac{P(X = k + 1)}{P(X = k)} = \dfrac{2}{k + 1}$. Ce rapport est supérieur à $1$ pour $k = 0$, égal à $1$ pour $k = 1$, et inférieur à $1$ pour $k \geq 2$.

La probabilité est donc maximale pour $k = 1$ et pour $k = 2$, où elle vaut $2e^{-2} \approx 0{,}27$.
""",
}
