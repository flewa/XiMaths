"""Treizième lot : oraux des Mines et de Centrale, analyse et probabilités.

Même recueil que le lot 11. Corrigés au passage dans ce lot :

- somme des inverses des nombres premiers : il manquait que $R$ est bornée (Mertens), admis ici ;
- inégalité de Young : $f$ doit être bijective pour la dernière question ;
- problème des secrétaires : le candidat choisi doit dépasser tous les précédents, pas l'un d'eux ;
- urne où seules les boules rouges sont remises : l'équation vérifiée par $F$ était fausse (dès le
  coefficient de $u^2 v$), elle est rétablie à partir de la relation de récurrence ;
- nombre de $n$-uplets d'entiers de somme $s$ : $\\binom{s + n - 1}{n - 1}$, pas $\\binom{s + n - 1}{n}$.
"""

from .oraux import oral

EXERCISES = [
    # ------------------------------------------------------------------ fonctions, suites, séries numériques
    oral(
        r"Limite de $\sum \sin\left(\frac{k}{n}\right) \sin\left(\frac{k}{n^2}\right)$", "Mines", 2011, 2, "suites-numeriques calcul-integral",
        r"""
Déterminer la limite de la suite définie, pour $n \geqslant 1$, par

$$u_n = \sum_{k=1}^{n} \sin\left(\frac{k}{n}\right) \sin\left(\frac{k}{n^2}\right).$$
""",
        r"Comparer $\sin\left(\dfrac{k}{n^2}\right)$ et $\dfrac{k}{n^2}$, uniformément en $k \leqslant n$.",
        r"Reconnaître une somme de Riemann.",
        answer="sin(1)-cos(1)",
    ),
    oral(
        r"Équivalent de $f$ quand $f(x)\int_0^x f$ a une limite non nulle", "Mines", 2025, 3, "developpements-limites calcul-integral",
        r"""
Soient $f \in \mathcal{C}(\R^+, \R)$ et $\ell \in \R^*$. On suppose que

$$f(x) \int_0^x f(t)\,\mathrm{d}t \xrightarrow[x \to +\infty]{} \ell.$$

Déterminer un équivalent simple de $f(x)$ quand $x$ tend vers $+\infty$.
""",
        r"Poser $F(x) = \displaystyle\int_0^x f(t)\,\mathrm{d}t$ et reconnaître une dérivée.",
        r"Intégrer la relation de comparaison pour obtenir un équivalent de $F(x)^2$. Que peut-on dire du signe de $\ell$ ?",
    ),
    oral(
        r"Somme d'arctangentes et suite $a_{n+1} = 4a_n - a_{n-1}$", "Mines", 2025, 2, "suites-numeriques fonctions-usuelles series-numeriques",
        r"""
Soit $(a_n)$ définie par $a_0 = 0$, $a_1 = 1$ et, pour $n \geqslant 1$, $a_{n+1} = 4a_n - a_{n-1}$.

1. Montrer que, pour tout $n \geqslant 1$, $a_n^2 - a_{n-1}a_{n+1} = 1$.
2. Pour $n \in \N^*$, soit $S_n = \displaystyle\sum_{k=1}^{n} \arctan\left(\frac{1}{4a_k^2}\right)$. Exprimer $S_n$ en fonction de $a_n$ et $a_{n+1}$.
3. Montrer que $S_n \xrightarrow[n \to +\infty]{} \dfrac{\pi}{12}$.
""",
        r"Pour la question 2, calculer $\tan\left(\arctan \dfrac{a_n}{a_{n+1}} - \arctan \dfrac{a_{n-1}}{a_n}\right)$.",
        r"Pour la question 3, déterminer la limite de $\dfrac{a_n}{a_{n+1}}$, puis calculer $\tan \dfrac{\pi}{12}$.",
    ),
    oral(
        r"Nature de la série des restes de $\sum (-1)^k/\sqrt{k}$", "Mines", 2022, 3, "series-numeriques",
        r"""
1. Montrer que, pour tout $x \in \R_+^*$, $\dfrac{1}{\sqrt{x}} + \dfrac{1}{\sqrt{x+2}} - \dfrac{2}{\sqrt{x+1}} \geqslant 0$.
2. Pour $n \in \N^*$, justifier l'existence de $R_n = \displaystyle\sum_{k=n}^{+\infty} \frac{(-1)^k}{\sqrt{k}}$.
3. Quelle est la nature de la série $\displaystyle\sum R_n$ ?
""",
        r"Pour la question 1, utiliser la convexité de $x \mapsto \dfrac{1}{\sqrt{x}}$.",
        r"Pour la question 3, déterminer le signe de $R_n$ et écrire $|R_n| - |R_{n+1}|$ comme une somme de termes de la forme de la question 1.",
    ),
    oral(
        r"Convexité par l'inégalité $f\left(\frac{x + y}{2}\right) \leqslant \frac{1}{y - x}\int_x^y f$", "Mines", 2025, 3, "calcul-integral derivation",
        r"""
Soit $f \in \mathcal{C}^0(\R, \R)$. Montrer que $f$ est convexe si et seulement si

$$\forall (x, y) \in \R^2, \quad x < y \implies f\left(\frac{x + y}{2}\right) \leqslant \frac{1}{y - x}\int_x^y f(t)\,\mathrm{d}t.$$
""",
        r"Pour le sens direct, regrouper $f\left(\frac{x+y}{2} - s\right)$ et $f\left(\frac{x+y}{2} + s\right)$ dans l'intégrale.",
        r"Pour la réciproque, supposer que $f$ dépasse strictement une corde sur $[a, b]$ et étudier la différence là où elle est maximale.",
    ),
    oral(
        r"L'équation fonctionnelle $f(x) + f(y) = f(x + y + xy)$", "Centrale", 2023, 3, "derivation series-numeriques",
        r"""
Soit $I = \,]-1, +\infty[$. On dit que $f \in \mathcal{C}^0(I, \R)$ vérifie $(*)$ si, pour tous $x, y \in I$, $f(x) + f(y) = f(x + y + xy)$. On pose, pour $n \in \N$, $x_n = \dfrac{1}{(n + 2)(2n + 1)}$ et $y_n = \dfrac{n}{n + 1}$. Soit $f \in \mathcal{C}^0(I, \R)$ vérifiant $(*)$.

1. Simplifier $x_n + y_n + x_n y_n$. Montrer que la série de terme général $f(x_n)$ converge et exprimer $\displaystyle\sum_{n=0}^{+\infty} f(x_n)$ en fonction de $f(1)$.
2. Montrer que $f$ est dérivable.
3. Trouver toutes les fonctions continues vérifiant $(*)$.
""",
        r"Remarquer que $1 + x + y + xy = (1 + x)(1 + y)$.",
        r"Pour la question 2, intégrer la relation $(*)$ par rapport à $y$ sur un segment.",
    ),
    oral(
        r"Somme des inverses des nombres premiers jusqu'à $n$ : terme en $\ln(\ln n)$", "Centrale", 2025, 5, "series-numeriques divisibilite-pgcd integrales-generalisees",
        r"""
1. Énoncer les théorèmes de sommation des relations de comparaison pour les séries numériques.
2. Montrer que $\displaystyle\sum_{k=1}^{n} \ln(k) = n\ln(n) - n + O(\ln(n))$.
3. Soient $(a_k)_{k \geqslant 2}$ une suite réelle et $b : [2, +\infty[ \to \R$ de classe $\mathcal{C}^1$. On pose $A(t) = \displaystyle\sum_{k=2}^{\lfloor t \rfloor} a_k$ pour $t \geqslant 2$. Montrer que, pour tout entier $n \geqslant 2$,
   $$\sum_{k=2}^{n} a_k b(k) = A(n)b(n) - \int_2^n b'(t)A(t)\,\mathrm{d}t.$$
4. On note $\mathcal{P}$ l'ensemble des nombres premiers. On pose $R(t) = \displaystyle\sum_{p \in \mathcal{P},\, p \leqslant t} \frac{\ln p}{p} - \ln(t)$ pour $t > 1$. Montrer que, pour tout entier $n \geqslant 2$,
   $$\sum_{p \in \mathcal{P},\, p \leqslant n} \frac{1}{p} = 1 + \ln(\ln n) - \ln(\ln 2) + \frac{R(n)}{\ln n} + \int_2^n \frac{R(t)}{t(\ln t)^2}\,\mathrm{d}t.$$
5. On admet que la fonction $R$ est bornée sur $[2, +\infty[$. Montrer qu'il existe une constante $C$ telle que
   $$\sum_{p \in \mathcal{P},\, p \leqslant n} \frac{1}{p} = \ln(\ln n) + C + O\left(\frac{1}{\ln n}\right) \quad \text{quand } n \to +\infty.$$
""",
        r"Pour la question 3, écrire $a_k = A(k) - A(k - 1)$ et remarquer que $A$ est constante sur $[k, k + 1[$.",
        r"Pour la question 4, choisir $a_k = \dfrac{\ln k}{k}$ si $k$ est premier et $a_k = 0$ sinon, avec $b(t) = \dfrac{1}{\ln t}$.",
    ),
    oral(
        r"Somme de la série de terme général $\frac{(-1)^n}{n} \left\lfloor \frac{\ln n}{\ln 2} \right\rfloor$", "Centrale", None, 4, "series-numeriques",
        r"""
1. Soit $(u_n)$ une suite telle que $u_n = O\left(\dfrac{1}{n^2}\right)$. Que peut-on dire de $\displaystyle\sum_{k=n}^{+\infty} u_k$ ?
2. Montrer que $\displaystyle\sum_{k=1}^{n} \frac{1}{k} = \ln n + \gamma + O\left(\frac{1}{n}\right)$, où $\gamma$ est une constante.
3. On pose $u_n = \dfrac{(-1)^n}{n} \left\lfloor \dfrac{\ln n}{\ln 2} \right\rfloor$. Montrer que la série $\displaystyle\sum u_n$ converge et calculer $\displaystyle\sum_{n=2}^{+\infty} u_n$ en fonction de $\gamma$.
""",
        r"Pour la question 3, regrouper les termes par paquets $2^k \leqslant n < 2^{k+1}$, où la partie entière vaut $k$.",
        r"Exprimer $\displaystyle\sum_{n=2^k}^{2^{k+1} - 1} \frac{(-1)^n}{n}$ à l'aide des nombres $\displaystyle\sum_{n=2^j}^{2^{j+1} - 1} \frac{1}{n}$.",
    ),
    oral(
        r"Suites équiréparties et critère de Weyl", "Mines", 2024, 5, "suites-numeriques calcul-integral suites-series-fonctions",
        r"""
Soit $(u_n)_{n \geqslant 1}$ une suite à valeurs dans $[0, 1]$. On dit que $(u_n)$ est équirépartie si, pour tous $\alpha < \beta$ dans $[0, 1]$,

$$\frac{1}{n} \operatorname{card}\{k \in [\![1, n]\!] \mid \alpha < u_k < \beta\} \xrightarrow[n \to +\infty]{} \beta - \alpha.$$

1. On suppose $(u_n)$ équirépartie. Montrer que $(u_n)$ diverge et que $\{u_n \mid n \in \N^*\}$ est dense dans $[0, 1]$.
2. Montrer l'équivalence entre :
   - (i) $(u_n)$ est équirépartie ;
   - (ii) pour tout $f \in \mathcal{C}^0([0, 1], \C)$, $\displaystyle\lim_{n \to +\infty} \frac{1}{n} \sum_{k=1}^{n} f(u_k) = \int_0^1 f(t)\,\mathrm{d}t$ ;
   - (iii) pour tout $m \in \N^*$, $\displaystyle\lim_{n \to +\infty} \frac{1}{n} \sum_{k=1}^{n} e^{2\pi i m u_k} = 0$.
""",
        r"Pour (i) $\implies$ (ii), approcher $f$ uniformément par des fonctions en escalier.",
        r"Pour (iii) $\implies$ (i), encadrer l'indicatrice d'un intervalle par des fonctions continues prenant la même valeur en $0$ et en $1$, et les approcher par des polynômes trigonométriques.",
    ),
    oral(
        r"Convergence de la série de terme général $\sin(\pi e\, n!)$", "Mines", 2024, 3, "series-numeriques",
        r"""
Étudier la convergence de la série $\displaystyle\sum \sin(\pi e\, n!)$.
""",
        r"Écrire $e = \displaystyle\sum_{k=0}^{+\infty} \frac{1}{k!}$ et séparer $n!\,e$ en une partie entière et un reste, dont on donnera un développement en $\dfrac{1}{n}$.",
        r"Quelle est la parité de $\displaystyle\sum_{k=0}^{n} \frac{n!}{k!}$ ?",
    ),
    oral(
        r"Séries $\sum d(n)/n^\alpha$ et $\sum \varphi(n)/n^\alpha$ avec la fonction zêta", "Mines", 2024, 3, "series-numeriques divisibilite-pgcd",
        r"""
Pour $s > 1$, on note $\zeta(s) = \displaystyle\sum_{n=1}^{+\infty} \frac{1}{n^s}$.

1. Pour $n \in \N^*$, soit $d(n)$ le nombre de diviseurs positifs de $n$. Pour $\alpha > 1$, montrer que $\displaystyle\sum_{n=1}^{+\infty} \frac{d(n)}{n^{\alpha}} = \zeta(\alpha)^2$.
2. On note $\varphi$ l'indicatrice d'Euler. Pour $\alpha > 2$, montrer que $\displaystyle\sum_{n=1}^{+\infty} \frac{\varphi(n)}{n^{\alpha}} = \frac{\zeta(\alpha - 1)}{\zeta(\alpha)}$.
""",
        r"Écrire $\zeta(\alpha)^2$ comme la somme d'une famille indexée par $(\N^*)^2$ et regrouper les couples $(a, b)$ selon la valeur de $ab$.",
        r"Pour la question 2, utiliser $\displaystyle\sum_{d \mid n} \varphi(d) = n$.",
    ),
    oral(
        r"Développement asymptotique de $\sum_{k=1}^n \ln(n + k)$", "Mines", 2019, 2, "developpements-limites series-numeriques",
        r"""
Préciser deux réels $a$ et $b$ tels que

$$\sum_{k=1}^{n} \ln(n + k) \underset{n \to +\infty}{=} n\ln(n) + an + b + o(1).$$
""",
        r"Exprimer la somme à l'aide de factorielles, puis utiliser la formule de Stirling.",
    ),
    oral(
        r"Suites définies par la fonction $x \mapsto \int_0^x e^{t^2}\,\mathrm{d}t$", "Mines", 2017, 4, "developpements-limites suites-numeriques calcul-integral",
        r"""
Soit $F : x \in \R \mapsto \displaystyle\int_0^x e^{t^2}\,\mathrm{d}t$.

1. Représenter $F$ et $F^{-1}$. Donner un équivalent de $F$ et de $F^{-1}$ en $+\infty$.
2. Montrer que, pour $n \in \N$, il existe un unique $u_n \in \R$ tel que $F(u_n) - F(n) = 1$. Déterminer la limite de $(u_n)$, puis un équivalent.
3. Montrer que, pour $n \in \N$, il existe un unique $v_n \in \R$ tel que $F(v_n) - F(n) = n$. Déterminer la limite de $(v_n)$, puis un équivalent.
""",
        r"Pour l'équivalent de $F$, comparer $e^{x^2}$ à la dérivée de $\dfrac{e^{x^2}}{2x}$.",
        r"Pour les questions 2 et 3, encadrer $\displaystyle\int_n^{u_n} e^{t^2}\,\mathrm{d}t$ à l'aide de $u_n - n$.",
    ),
    oral(
        r"Si $f^2$ et $f''^2$ sont intégrables, alors $f'^2$ l'est aussi", "Centrale", 2021, 4, "integrales-generalisees derivation",
        r"""
Soit $f \in \mathcal{C}^2(\R, \R)$.

1. Montrer que, si $ff'$ admet une limite (éventuellement infinie) non nulle en $+\infty$, alors $f^2$ tend vers $+\infty$ en $+\infty$.
2. On suppose que $f^2$ et $f''^2$ sont intégrables sur $\R$. Montrer que $f'^2$ l'est aussi et que
   $$\left(\int_{\R} f'^2\right)^2 \leqslant \left(\int_{\R} f^2\right)\left(\int_{\R} f''^2\right).$$
3. Montrer que $f$ est uniformément continue et tend vers $0$ en $+\infty$ et en $-\infty$.
""",
        r"Pour la question 2, intégrer $f'^2$ par parties sur un segment : si $f'^2$ n'était pas intégrable, que ferait $ff'$ ?",
        r"Pour la question 3, majorer $|f(y) - f(x)|$ par l'inégalité de Cauchy-Schwarz.",
    ),
    # ------------------------------------------------------------------ intégrales
    oral(
        r"L'opérateur $f \mapsto \int_x^1 \frac{f(t)}{\sqrt{t - x}}\,\mathrm{d}t$ sur les fonctions continues", "Centrale", 2024, 4, "integrales-a-parametre espaces-vectoriels-normes integrales-generalisees",
        r"""
On note $\mathcal{C}$ l'espace des fonctions continues de $[0, 1]$ dans $\R$, muni de la norme $\|\cdot\|_{\infty}$. Pour $f \in \mathcal{C}$, on pose $Af(x) = \displaystyle\int_x^1 \frac{f(t)}{\sqrt{t - x}}\,\mathrm{d}t$ si $x \in [0, 1[$, et $Af(1) = 0$.

1. Donner une condition nécessaire et suffisante sur $\alpha \in \R$ pour que l'intégrale $\displaystyle\int_0^1 \frac{\mathrm{d}t}{t^{\alpha}}$ soit convergente. La démontrer.
2. Justifier que, pour tout $f \in \mathcal{C}$, $Af$ est correctement définie.
3. Montrer que, pour tout $f \in \mathcal{C}$, $Af \in \mathcal{C}$.
4. Montrer que $A$ est un endomorphisme continu de $\mathcal{C}$ et calculer sa norme subordonnée.
5. Étudier la dérivabilité de $Af$ pour une fonction $f : [0, 1] \to \R$ de classe $\mathcal{C}^1$.
""",
        r"Pour la question 3, se ramener à un segment fixe par le changement de variable $t = x + (1 - x)s$.",
        r"Pour la question 5, intégrer par parties avant de dériver, et étudier à part le point $1$.",
    ),
    oral(
        r"Intégrale de $\ln(t)\ln(1 - t)$ sur $]0, 1[$", "Mines", 2024, 3, "integrales-generalisees series-entieres",
        r"""
Calculer $\displaystyle\int_0^1 \ln(t)\ln(1 - t)\,\mathrm{d}t$.
""",
        r"Développer $\ln(1 - t)$ en série entière et justifier l'intégration terme à terme.",
        r"On rappelle que $\displaystyle\sum_{n=1}^{+\infty} \frac{1}{n^2} = \frac{\pi^2}{6}$. Décomposer $\dfrac{1}{n(n+1)^2}$ en éléments simples.",
        answer="2-pi^2/6",
    ),
    oral(
        r"Équivalent de $\int_0^1 x^\alpha \cos^n\left(\frac{\pi x}{2}\right)\mathrm{d}x$", "Centrale", 2024, 3, "integrales-a-parametre integrales-generalisees",
        r"""
Soit $f : t \in [0, \pi/2[ \,\mapsto -\ln(\cos(t))$.

1. Montrer que $f(t) \geqslant \dfrac{t^2}{2}$ pour tout $t \in [0, \pi/2[$.
2. Soit $\alpha \in \R^+$. Déterminer $\displaystyle\lim_{n \to +\infty} \int_0^{\sqrt{n}} x^{\alpha} \cos^n\left(\frac{\pi x}{2\sqrt{n}}\right)\mathrm{d}x$ sous la forme d'une intégrale.
3. Donner un équivalent de $I_n = \displaystyle\int_0^1 x^{\alpha} \cos^n\left(\frac{\pi x}{2}\right)\mathrm{d}x$.
""",
        r"Pour la question 2, la question 1 fournit une domination par une fonction intégrable indépendante de $n$.",
        r"Pour la question 3, un changement de variable ramène $I_n$ à l'intégrale précédente.",
    ),
    oral(
        r"Convergence de $\int_0^{+\infty} \cos(P(t))\,\mathrm{d}t$ pour un polynôme $P$", "Centrale", 2025, 3, "integrales-generalisees",
        r"""
1. Énoncer les théorèmes de changement de variable et d'intégration par parties pour les intégrales généralisées.
2. Soit $P \in \R[X]$ de degré supérieur ou égal à $2$. Montrer que $\displaystyle\int_0^{+\infty} \cos(P(t))\,\mathrm{d}t$ converge.
3. Montrer que $\displaystyle\int_0^{+\infty} \cos(t^2)\,\mathrm{d}t$ n'est pas absolument convergente.
""",
        r"Pour la question 2, écrire $\cos(P) = \dfrac{P' \cos(P)}{P'}$ au voisinage de $+\infty$, puis intégrer par parties.",
        r"Pour la question 3, minorer $|\cos u|$ par $\cos^2 u$.",
    ),
    oral(
        r"Inverser la dérivée seconde par un noyau intégral", "Mines", 2025, 3, "calcul-integral equations-differentielles applications-lineaires",
        r"""
Soient $E = \{f \in \mathcal{C}^2([0, 1], \C) \mid f(0) = f(1) = 0\}$ et $F = \mathcal{C}^0([0, 1], \C)$.

1. Montrer que $\Delta : f \mapsto f''$ est un isomorphisme de $E$ sur $F$.
2. Pour $g \in F$, on pose $G : x \in [0, 1] \mapsto \displaystyle\int_0^1 |x - t|g(t)\,\mathrm{d}t$. Montrer que $G$ est de classe $\mathcal{C}^2$ et calculer $G''$.
3. En déduire une fonction de deux variables $k : [0, 1]^2 \to \R$ telle que
   $$\forall g \in F, \ \forall x \in [0, 1], \quad \Delta^{-1}(g)(x) = \int_0^1 k(x, t)g(t)\,\mathrm{d}t.$$
""",
        r"Pour la question 2, couper l'intégrale en $x$ pour supprimer la valeur absolue.",
        r"Pour la question 3, corriger $\dfrac{G}{2}$ par une fonction affine pour obtenir un élément de $E$.",
    ),
    oral(
        r"Éléments propres de l'opérateur à noyau $\min(x, t)$", "Mines", 2012, 3, "calcul-integral equations-differentielles reduction",
        r"""
Soit $E = \mathcal{C}^0([0, 1], \R)$. Pour $f \in E$, on définit $\phi(f)$ par $\phi(f)(x) = \displaystyle\int_0^1 \min(x, t)f(t)\,\mathrm{d}t$.

1. Montrer que $\phi$ est un endomorphisme de $E$.
2. Déterminer les éléments propres de $\phi$.
""",
        r"Couper l'intégrale en $x$ et montrer que $g = \phi(f)$ est de classe $\mathcal{C}^2$ : calculer $g''$, $g(0)$ et $g'(1)$.",
        r"Se ramener à une équation différentielle avec deux conditions aux bornes, sans oublier de traiter la valeur propre $0$.",
    ),
    oral(
        r"Une fonction définie par une intégrale, intégrable sur $]0, +\infty[$", "Mines", 2024, 3, "integrales-generalisees",
        r"""
Montrer que $f : x \mapsto \displaystyle\int_x^{+\infty} \frac{\mathrm{d}t}{t\left(e^{\sqrt{t}} - 1\right)}$ est définie, continue et intégrable sur $]0, +\infty[$.
""",
        r"Donner un équivalent de l'intégrande en $0$ et en déduire le comportement de $f$ en $0$.",
        r"On peut aussi intégrer $f$ par parties, en étudiant $xf(x)$ en $0$ et en $+\infty$.",
    ),
    oral(
        r"Convergence de $\int_0^{+\infty} \frac{x^\beta}{1 + x^\alpha \sin^2 x}\,\mathrm{d}x$", "Centrale", None, 4, "integrales-generalisees series-numeriques",
        r"""
1. Pour $x > -1$, calculer $\varphi(x) = \displaystyle\int_0^{\pi} \frac{\mathrm{d}t}{1 + x\sin^2 t}$.
2. À quelles conditions nécessaires et suffisantes sur $\alpha, \beta > 0$ l'intégrale $\displaystyle\int_0^{+\infty} \frac{x^{\beta}}{1 + x^{\alpha}\sin^2 x}\,\mathrm{d}x$ converge-t-elle ?
""",
        r"Pour la question 1, se ramener à $[0, \pi/2[$ et poser $u = \tan t$.",
        r"Pour la question 2, découper l'intégrale sur les segments $[n\pi, (n + 1)\pi]$ et encadrer chaque morceau avec $\varphi$.",
    ),
    oral(
        r"Intégrale de $\frac{\sin^3 x}{x^2}$ sur $]0, +\infty[$", "Mines", 2017, 3, "integrales-generalisees",
        r"""
On considère l'intégrale $I = \displaystyle\int_0^{+\infty} \frac{\sin^3 x}{x^2}\,\mathrm{d}x$.

1. Justifier que cette intégrale est convergente.
2. On définit $g : x \in \R_+^* \mapsto \displaystyle\int_x^{3x} \frac{\sin t}{t^2}\,\mathrm{d}t$. Montrer que $g$ est de classe $\mathcal{C}^1$ sur $\R_+^*$ et calculer sa dérivée.
3. Déterminer les limites de $g$ en $0$ et en $+\infty$.
4. En déduire la valeur de $I$.
""",
        r"Linéariser $\sin^3 x$ à l'aide de $\sin(3x)$.",
        r"Pour la limite en $0$, comparer $\dfrac{\sin t}{t^2}$ à $\dfrac{1}{t}$.",
        answer="3*ln(3)/4",
    ),
    oral(
        r"Inégalité de Young pour une fonction croissante et sa réciproque", "Mines", 2024, 3, "calcul-integral",
        r"""
Soit $f : \R^+ \to \R^+$ une fonction continue, strictement croissante, telle que $f(0) = 0$.

1. On suppose que $f$ est de classe $\mathcal{C}^1$. Montrer que
   $$\forall x > 0, \quad \int_0^x f(t)\,\mathrm{d}t + \int_0^{f(x)} f^{-1}(t)\,\mathrm{d}t = xf(x).$$
2. On ne suppose plus $f$ de classe $\mathcal{C}^1$. Soit $x > 0$. Pour $n \in \N^*$ et $i \in [\![0, n]\!]$, on note $x_{i,n} = \dfrac{ix}{n}$. Montrer que
   $$\sum_{i=0}^{n-1} x_{i,n}\left(f(x_{i+1,n}) - f(x_{i,n})\right) \xrightarrow[n \to +\infty]{} \int_0^{f(x)} f^{-1}(t)\,\mathrm{d}t.$$
3. En déduire l'égalité de la question 1 dans ce cas.
4. On suppose de plus que $f$ est bijective de $\R^+$ sur $\R^+$. Soient $a, b \in \R^+$. Montrer que $\displaystyle\int_0^a f(t)\,\mathrm{d}t + \int_0^b f^{-1}(t)\,\mathrm{d}t \geqslant ab$.
""",
        r"Pour la question 2, la somme est une somme de Riemann de $f^{-1}$ pour la subdivision des $f(x_{i,n})$.",
        r"Pour la question 4, fixer $b$ et étudier la différence des deux membres comme fonction de $a$.",
    ),
    oral(
        r"Compter les racines d'un polynôme dans un disque par une intégrale", "Centrale", 2023, 3, "polynomes calcul-integral nombres-complexes",
        r"""
1. Donner la définition de la multiplicité d'une racine d'un polynôme, puis sa caractérisation à l'aide des dérivées successives du polynôme.
2. Soit $P \in \C[X]$ non nul. Exprimer $\dfrac{P'}{P}$ à l'aide des racines de $P$.
3. Soit $r > 0$. On suppose que $P$ ne s'annule pas sur le cercle $C(0, r)$ du plan complexe. On pose
   $$N_r(P) = \frac{1}{2\pi} \int_0^{2\pi} \frac{P'(re^{it})}{P(re^{it})} re^{it}\,\mathrm{d}t.$$
   Montrer que $N_r(P)$ est égal au nombre de racines de $P$, comptées avec multiplicité, dans le disque $D(0, r)$.
""",
        r"Se ramener au calcul de $\displaystyle\int_0^{2\pi} \frac{re^{it}}{re^{it} - a}\,\mathrm{d}t$ pour $|a| \neq r$.",
        r"Développer en série géométrique, en distinguant $|a| < r$ et $|a| > r$.",
    ),
    oral(
        r"Existence et calcul de $\int_0^{\pi/2} \sqrt{\tan t}\,\mathrm{d}t$", "Mines", 2012, 2, "integrales-generalisees",
        r"""
Montrer que l'intégrale $\displaystyle\int_0^{\pi/2} \sqrt{\tan t}\,\mathrm{d}t$ existe et la calculer.
""",
        r"Poser $u = \sqrt{\tan t}$.",
        r"Pour intégrer $\dfrac{u^2}{1 + u^4}$ sur $]0, +\infty[$, utiliser le changement de variable $v = \dfrac{1}{u}$ et faire la demi-somme.",
        answer="pi/sqrt(2)",
    ),
    oral(
        r"Équivalent de $\int_0^{+\infty} \sin(t^n)\,\mathrm{d}t$", "Mines", 2024, 3, "integrales-generalisees integrales-a-parametre",
        r"""
Pour $n \in \N$, on pose $I_n = \displaystyle\int_0^{+\infty} \sin(t^n)\,\mathrm{d}t$. Déterminer les $n \in \N$ pour lesquels $I_n$ est définie. Donner un équivalent de $I_n$ quand $n \to +\infty$.
""",
        r"Poser $u = t^n$.",
        r"On rappelle que $\displaystyle\int_0^{+\infty} \frac{\sin u}{u}\,\mathrm{d}u = \frac{\pi}{2}$. Pour le passage à la limite, intégrer par parties sur $[1, +\infty[$ afin d'obtenir une domination.",
    ),
    oral(
        r"Équivalent de $\int_0^{+\infty} \frac{\mathrm{d}t}{\sqrt{(1 + t^2)(1 + at^2)}}$ en $+\infty$", "Mines", 2025, 4, "integrales-a-parametre developpements-limites",
        r"""
Soit $F : a \mapsto \displaystyle\int_0^{+\infty} \frac{\mathrm{d}t}{\sqrt{(1 + t^2)(1 + at^2)}}$. Donner un équivalent de $F$ en $+\infty$.
""",
        r"Couper l'intégrale en $1$ : quelle est la partie qui l'emporte ?",
        r"Sur $[0, 1]$, comparer à $\displaystyle\int_0^1 \frac{\mathrm{d}t}{\sqrt{1 + at^2}}$, qui se calcule.",
    ),
    # ------------------------------------------------------------------ suites et séries de fonctions
    oral(
        r"La fonction $\sum \frac{(-1)^p}{p!\,(x + p)}$ : domaine et équivalents", "Mines", 2024, 4, "suites-series-fonctions integrales-a-parametre",
        r"""
On pose $f : x \mapsto \displaystyle\sum_{p=0}^{+\infty} \frac{(-1)^p}{p!\,(x + p)}$.

1. Déterminer le domaine de définition de $f$.
2. Exprimer, pour $x > 0$, $f(x)$ en fonction de $g(x) = \dfrac{1}{x} + \displaystyle\sum_{k=1}^{+\infty} \frac{1}{x(x + 1) \cdots (x + k)}$.
3. Déterminer un équivalent simple de $f$ en $+\infty$.
4. Déterminer un équivalent simple de $f$ en $0^+$.
5. Étudier la convergence uniforme de la série de fonctions $\displaystyle\sum \frac{(-1)^p}{p!\,(x + p)}$ sur les parties du domaine de définition de $f$.
""",
        r"Pour $x > 0$, montrer que $f(x) = \displaystyle\int_0^1 t^{x-1} e^{-t}\,\mathrm{d}t$.",
        r"Pour la question 2, intégrer par parties de façon répétée, en primitivant $t^{x-1}$.",
    ),
    oral(
        r"Si $\sum a_n \cos(x/n)$ a une limite en $+\infty$, les $a_n$ sont nuls", "Centrale", 2025, 5, "suites-series-fonctions series-numeriques",
        r"""
Soit $(a_n)_{n \geqslant 1}$ une suite réelle telle que la série $\displaystyle\sum a_n$ converge. Soit $S : x \mapsto \displaystyle\sum_{n=1}^{+\infty} a_n \cos\left(\frac{x}{n}\right)$. On suppose que $S$ a une limite réelle $\ell$ en $+\infty$. On souhaite montrer que la suite $(a_n)$ est nulle.

1. Énoncer l'inégalité de Taylor-Lagrange à un ordre quelconque.
2. Montrer que $S$ est bien définie sur $\R$.
3. On suppose dans les questions 3 à 5 que la série $\displaystyle\sum a_n$ converge absolument et que $\ell = 0$. Montrer que $S$ est continue.
4. Soit $m \in \N^*$. On pose $I : T \in \R_+^* \mapsto \dfrac{1}{T}\displaystyle\int_0^T S(x)\cos\left(\frac{x}{m}\right)\mathrm{d}x$. Montrer que $\displaystyle\lim_{T \to +\infty} I(T) = 0$.
5. Montrer que $a_m = 0$.
6. Traiter le cas général.
""",
        r"Pour la question 2, écrire $\cos\left(\dfrac{x}{n}\right) = 1 - \left(1 - \cos\left(\dfrac{x}{n}\right)\right)$ et majorer la parenthèse.",
        r"Pour la question 5, calculer la limite quand $T \to +\infty$ de $\dfrac{1}{T}\displaystyle\int_0^T \cos\left(\frac{x}{n}\right)\cos\left(\frac{x}{m}\right)\mathrm{d}x$.",
    ),
    oral(
        r"Le produit d'Euler du sinus", "Centrale", 2025, 5, "suites-series-fonctions polynomes",
        r"""
1. Caractériser la convexité pour les fonctions dérivables sur un intervalle.
2. Soit $n \in \N$. Montrer qu'il existe un unique polynôme $P_n \in \R[X]$ tel que, pour tout $\theta \in \R$, $\sin((2n + 1)\theta) = \sin(\theta)\,P_n(\sin^2 \theta)$.
3. Montrer que, pour tout $x \in \R$,
   $$\sin(\pi x) = (2n + 1)\sin\left(\frac{\pi x}{2n + 1}\right) \prod_{k=1}^{n} \left(1 - \frac{\sin^2(\pi x/(2n + 1))}{\sin^2(k\pi/(2n + 1))}\right).$$
4. Pour $x \in \R$ et $n \in \N^*$, on pose $u_n(x) = \displaystyle\prod_{k=1}^{n} \left(1 - \frac{x^2}{k^2}\right)$. Étudier la limite simple de la suite $(u_n)_{n \geqslant 1}$.
""",
        r"Pour la question 3, trouver les racines de $P_n$ et la valeur de $P_n(0)$.",
        r"Pour la question 4, l'inégalité $\sin t \geqslant \dfrac{2t}{\pi}$ sur $[0, \pi/2]$ permet de majorer le quotient des sinus par $\dfrac{C}{k^2}$, indépendamment de $n$.",
    ),
    oral(
        r"Étude de la fonction $\sum \frac{x}{\sqrt{n}(n + x)}$", "Mines", 2023, 3, "suites-series-fonctions",
        r"""
Pour tout $n \in \N^*$ et $x \in \R^+$, on pose $f_n(x) = \dfrac{x}{\sqrt{n}(n + x)}$.

1. Montrer la convergence simple de $\displaystyle\sum f_n$ sur $\R^+$. On note $f = \displaystyle\sum_{n=1}^{+\infty} f_n$.
2. Montrer que la série $\displaystyle\sum f_n$ converge normalement sur les segments de la forme $[0, M]$ avec $M > 0$. Y a-t-il convergence normale sur $\R^+$ ?
3. Étudier la continuité de $f$. Montrer que $f$ est de classe $\mathcal{C}^1$ sur $]0, +\infty[$.
4. Soient $n \geqslant 1$ et $x_0 \geqslant n$. Montrer que $f(x_0) \geqslant \displaystyle\sum_{k=1}^{n} \frac{1}{2\sqrt{k}}$. En déduire que $f(x) \xrightarrow[x \to +\infty]{} +\infty$.
5. Montrer que $f(x) = o(x)$ quand $x \to +\infty$.
""",
        r"Pour la question 2, déterminer $\displaystyle\sup_{x \in \R^+} |f_n(x)|$.",
        r"Pour la question 5, étudier la convergence normale de la série de fonctions $\displaystyle\sum \frac{f_n(x)}{x}$ sur $[1, +\infty[$.",
    ),
    oral(
        r"Équivalent en $+\infty$ de $\sum (-1)^n \ln\left(\frac{n + 1 + x}{n + x}\right)$", "Mines", 2025, 3, "suites-series-fonctions developpements-limites",
        r"""
Soit $f : x \mapsto \displaystyle\sum_{n=0}^{+\infty} (-1)^n \ln\left(\frac{n + 1 + x}{n + x}\right)$. Montrer que $f$ est bien définie sur $\R_+^*$. Déterminer la limite et un équivalent de $f$ en $+\infty$.
""",
        r"Encadrer la somme d'une série alternée par ses premières sommes partielles pour obtenir la limite.",
        r"Calculer $f(x) + f(x + 1)$ et utiliser la monotonie de $f$.",
    ),
    oral(
        r"La fonction $\sum \frac{\sin(2^n x)}{2^n}$ n'est pas dérivable en 0", "Mines", 2024, 3, "suites-series-fonctions derivation",
        r"""
Soit $f : x \mapsto \displaystyle\sum_{n=0}^{+\infty} \frac{\sin(2^n x)}{2^n}$.

1. Montrer que $f$ est définie sur $\R$.
2. Montrer que $f$ n'est pas dérivable en $0$.
""",
        r"Étudier le taux d'accroissement $\dfrac{f(x)}{x}$ le long de la suite $x_N = 2^{-N}$.",
        r"Séparer les termes $n \leqslant N$, que l'on minore, et les termes $n > N$, dont la somme reste bornée.",
    ),
    oral(
        r"Fonction $\sum (-1)^n e^{-\lambda_n x}$ et son intégrale", "Mines", 2023, 3, "suites-series-fonctions integrales-generalisees",
        r"""
Soit $(\lambda_n)_{n \in \N}$ une suite croissante de réels strictement positifs. On pose $f(x) = \displaystyle\sum_{n=0}^{+\infty} (-1)^n \exp(-\lambda_n x)$.

1. Déterminer le domaine de définition de $f$.
2. On suppose dans la suite que $(\lambda_n)$ tend vers $+\infty$. Montrer que l'intégrale $\displaystyle\int_0^{+\infty} f$ converge et la calculer.
3. Traiter le cas particulier où $\lambda_n = n + 1$.
""",
        r"Pour la question 1, distinguer selon que la suite $(\lambda_n)$ est bornée ou non.",
        r"Pour la question 2, majorer les sommes partielles par $e^{-\lambda_0 x}$ grâce au théorème des séries alternées.",
    ),
    # ------------------------------------------------------------------ séries entières
    oral(
        r"Nombre d'involutions : série génératrice et limite de $t_n/n!$", "Centrale", 2023, 3, "series-entieres denombrement",
        r"""
Pour $n \geqslant 1$, on note $t_n$ le nombre de permutations $\sigma$ de $[\![1, n]\!]$ telles que $\sigma \circ \sigma = \mathrm{id}$. On convient que $t_0 = 1$.

1. Montrer que la série entière $\displaystyle\sum \frac{t_n}{n!}x^n$ a un rayon de convergence supérieur ou égal à $1$.
2. Calculer $t_1$, $t_2$ et $t_3$. Montrer que, si $n \geqslant 2$, $t_n = t_{n-1} + (n - 1)t_{n-2}$.
3. Déterminer $f(x) = \displaystyle\sum_{n=0}^{+\infty} \frac{t_n}{n!}x^n$ pour $x \in \,]-1, 1[$.
4. En déduire une expression de $t_n$ sous forme de somme. Calculer $\displaystyle\lim_{n \to +\infty} \frac{t_n}{n!}$.
""",
        r"Pour la question 2, distinguer selon que $n$ est fixe ou échangé avec un autre élément.",
        r"Pour la question 3, montrer que $f'(x) = (1 + x)f(x)$.",
    ),
    oral(
        r"Rayon de convergence de $\sum \tan(n) z^n$", "Centrale", 2025, 4, "series-entieres",
        r"""
1. Rappeler la définition du rayon de convergence $R$ d'une série entière et le comportement de la série pour $|z| < R$ et $|z| > R$.
2. Montrer que le rayon de convergence $R$ de la série entière $\displaystyle\sum \tan(n)z^n$ est inférieur ou égal à $1$.
3. On admet qu'il existe $\mu > 2$ tel que, pour tous $p \in \Z$ et $q \in \N \setminus \{0, 1\}$, $\left|\dfrac{1}{\pi} - \dfrac{p}{q}\right| > \dfrac{1}{q^{\mu}}$. Montrer que $R = 1$.
""",
        r"Pour la question 2, montrer que $\tan(n)$ ne tend pas vers $0$.",
        r"Pour la question 3, minorer la distance de $n$ aux réels $\dfrac{\pi}{2} + k\pi$, en appliquant le résultat admis à $q = 2n$, puis majorer $|\tan(n)|$ par une puissance de $n$.",
    ),
    oral(
        r"Inverse d'une série entière et polynômes de Bernoulli", "Centrale", 2025, 4, "series-entieres polynomes",
        r"""
Soient $f : t \mapsto \dfrac{e^t - 1}{t}$ et $g : t \mapsto \dfrac{t}{e^t - 1}$, prolongées par continuité en $0$.

1. Montrer que $f$ est développable en série entière sur $\R$. Montrer que $f$ et $g$ sont de classe $\mathcal{C}^{\infty}$ sur $\R$.
2. On admet que, si $h$ est développable en série entière en $0$ et si $h(0) \neq 0$, alors la fonction $x \mapsto \dfrac{1}{h(x)}$ est développable en série entière en $0$. Montrer l'existence et l'unicité d'une suite $(P_n)_{n \geqslant 0}$ de polynômes de $\R[X]$ telle que, pour un certain $\rho > 0$,
   $$\forall x \in \R, \ \forall t \in \,]-\rho, \rho[\, \setminus \{0\}, \quad \frac{te^{xt}}{e^t - 1} = \sum_{n=0}^{+\infty} \frac{P_n(x)}{n!}t^n.$$
3. Montrer le résultat admis.
""",
        r"Pour la question 2, faire le produit de Cauchy des développements de $g(t)$ et de $e^{xt}$.",
        r"Pour la question 3, si $h(x) = \displaystyle\sum a_n x^n$ avec $a_0 = 1$, définir $(b_n)$ par récurrence pour que le produit de Cauchy vaille $1$, puis montrer que $|b_n| \leqslant M^n$ pour un certain $M$.",
    ),
    oral(
        r"Nombre de solutions de $x + 2y + 3z = n$", "Mines", 2025, 3, "series-entieres denombrement",
        r"""
Pour $n \in \N$, on note $p(n)$ le cardinal de l'ensemble $\{(x, y, z) \in \N^3 \mid x + 2y + 3z = n\}$. Soit $G : t \mapsto \displaystyle\sum_{n=0}^{+\infty} p(n)t^n$.

1. Montrer que le rayon de convergence de $G$ est supérieur ou égal à $1$ et que, pour tout $t \in \,]-1, 1[$,
   $$G(t) = \frac{1}{(1 - t)(1 - t^2)(1 - t^3)}.$$
2. Expliciter $p(n)$ et en déterminer un équivalent.
""",
        r"Pour la question 1, faire le produit de Cauchy de trois séries géométriques.",
        r"Pour la question 2, décomposer la fraction en éléments simples sur $\C$ : quel pôle donne le terme dominant ?",
    ),
    oral(
        r"Développement en série entière de $\sin\left(\frac{1}{3}\arcsin x\right)$", "Mines", 2023, 3, "series-entieres equations-differentielles",
        r"""
Déterminer le développement en série entière en $0$ de $f : x \mapsto \sin\left(\dfrac{1}{3}\arcsin(x)\right)$.
""",
        r"Montrer que $f$ vérifie $(1 - x^2)y'' - xy' + \dfrac{1}{9}y = 0$.",
        r"Chercher les solutions développables en série entière de cette équation, puis conclure par unicité.",
    ),
    oral(
        r"$\ln(1 + e^{-x})$ est développable en série entière en 0", "Mines", 2024, 3, "series-entieres",
        r"""
Montrer que la fonction $f : x \mapsto \ln(1 + e^{-x})$ est développable en série entière au voisinage de $0$.
""",
        r"Il suffit de le montrer pour $f'$.",
        r"Écrire $1 + e^x = 2(1 + u(x))$ avec $u(0) = 0$, puis chercher les coefficients de l'inverse par récurrence, en les majorant par une suite géométrique.",
    ),
    oral(
        r"Une série entière injective sur le disque unité", "Mines", 2024, 3, "series-entieres nombres-complexes",
        r"""
Soit $(a_n)_{n \geqslant 0}$ une suite complexe telle que la série $\displaystyle\sum na_n$ converge absolument. On note $\mathbb{D}$ le disque unité ouvert de $\C$. Soit $f : z \mapsto \displaystyle\sum_{n=0}^{+\infty} a_n z^n$.

1. Montrer que le rayon de convergence de $f$ est supérieur ou égal à $1$.
2. On suppose que $a_1 \neq 0$ et que $\displaystyle\sum_{n=2}^{+\infty} n|a_n| \leqslant |a_1|$. Montrer que $f$ est injective sur $\mathbb{D}$.
""",
        r"Pour $z \neq w$, factoriser $f(z) - f(w)$ par $z - w$.",
        r"Majorer strictement $\left|\displaystyle\sum_{k=0}^{n-1} z^k w^{n-1-k}\right|$ pour $z, w \in \mathbb{D}$ et $n \geqslant 2$.",
    ),
    oral(
        r"La fonction de Bessel $J_0$ : série entière, équation différentielle et transformée de Laplace", "Mines", 2017, 4, "series-entieres equations-differentielles integrales-a-parametre",
        r"""
Soient $J : x \in \R \mapsto \dfrac{2}{\pi}\displaystyle\int_0^{\pi/2} \cos(x\sin\theta)\,\mathrm{d}\theta$ et, pour $n \in \N$, $I_n = \displaystyle\int_0^{\pi/2} \sin^{2n}(t)\,\mathrm{d}t$.

1. Vérifier que $2(n + 1)I_{n+1} = (2n + 1)I_n$, puis que $I_n = \dfrac{(2n)!\,\pi}{2^{2n+1}(n!)^2}$.
2. Montrer que, pour tout $x \in \R$, $J(x) = \displaystyle\sum_{n=0}^{+\infty} \frac{(-1)^n}{4^n(n!)^2}x^{2n}$.
3. On considère l'équation différentielle $(E) : xy'' + y' + xy = 0$. Montrer que les solutions de $(E)$ développables en série entière forment une droite vectorielle engendrée par $J$. Résoudre $(E)$ sur $\R$.
4. Calculer $L(t) = \displaystyle\int_0^{+\infty} J(x)e^{-xt}\,\mathrm{d}x$ pour $t > 0$.
""",
        r"Pour résoudre $(E)$ sur $\R$, étudier le wronskien de $J$ et d'une autre solution sur $]0, +\infty[$ : que se passe-t-il en $0$ ?",
        r"Pour la question 4, on peut intervertir les deux intégrales, ou développer en série pour $t > 1$.",
    ),
    oral(
        r"Formule de Cauchy et exponentielle de matrice", "Centrale", 2023, 4, "series-entieres reduction suites-series-fonctions",
        r"""
1. Montrer le théorème d'intégration des séries uniformément convergentes sur un segment.
2. Pour $a, b \in \R$ avec $a < b$, $\gamma : [a, b] \to \C$ de classe $\mathcal{C}^1$ et $f$ continue sur l'image de $\gamma$, à valeurs dans $\C$ ou dans $\mathcal{M}_n(\C)$, on pose
   $$\int_{\gamma} f(z)\,\mathrm{d}z = \int_a^b f(\gamma(t))\gamma'(t)\,\mathrm{d}t.$$
   Pour $r > 0$, on note $\gamma_r : t \in [0, 2\pi] \mapsto re^{it}$. Soit $f : \C \to \C$ la somme d'une série entière de rayon de convergence infini. Soient $a \in \C$ et $r > |a|$. Montrer que $f(a) = \dfrac{1}{2i\pi}\displaystyle\int_{\gamma_r} \frac{f(z)}{z - a}\,\mathrm{d}z$.
3. En déduire, pour toute matrice $M \in \mathcal{M}_n(\C)$ et pour $r$ assez grand (à préciser), l'égalité
   $$\exp(M) = \frac{1}{2i\pi}\int_{\gamma_r} e^z(zI_n - M)^{-1}\,\mathrm{d}z.$$
""",
        r"Pour la question 2, développer $\dfrac{1}{z - a}$ en série géométrique de $\dfrac{a}{z}$, puis calculer $\displaystyle\int_{\gamma_r} z^k\,\mathrm{d}z$ pour $k \in \Z$.",
        r"Pour la question 3, faire de même avec $(zI_n - M)^{-1}$ quand $|z| > \|M\|$, pour une norme sous-multiplicative.",
    ),
    # ------------------------------------------------------------------ équations différentielles
    oral(
        r"L'équation différentielle $2xy'' + y' - y = 0$", "Mines", 2025, 3, "equations-differentielles series-entieres",
        r"""
Soit $(*)$ l'équation différentielle $2xy'' + y' - y = 0$.

1. Trouver une solution $f$ de $(*)$ développable en série entière au voisinage de $0$ et telle que $f(0) = 1$.
2. Exprimer $f$ à l'aide de fonctions usuelles.
3. Déterminer toutes les solutions de $(*)$ sur $]0, +\infty[$, sur $]-\infty, 0[$, puis sur $\R$.
""",
        r"Pour la question 2, comparer les coefficients à ceux du cosinus hyperbolique, en distinguant selon le signe de $x$.",
        r"Pour la question 3, poser $x = \dfrac{t^2}{2}$ sur $]0, +\infty[$.",
    ),
    oral(
        r"Théorème de Floquet pour un système à coefficients périodiques", "Mines", 2024, 4, "equations-differentielles reduction",
        r"""
Soient $T \in \R_+^*$ et $A$ une application continue et $T$-périodique de $\R$ dans $\mathcal{M}_n(\C)$. Montrer qu'il existe $\lambda \in \C^*$ et une application $X$ de classe $\mathcal{C}^1$, non identiquement nulle, de $\R$ dans $\C^n$ tels que, pour tout $t \in \R$, $X'(t) = A(t)X(t)$ et $X(t + T) = \lambda X(t)$.
""",
        r"Si $X$ est solution, que dire de $t \mapsto X(t + T)$ ?",
        r"Étudier l'endomorphisme $X \mapsto X(\cdot + T)$ de l'espace des solutions, qui est de dimension finie.",
    ),
    oral(
        r"Logarithme d'une matrice unipotente", "Centrale", 2017, 5, "reduction espaces-vectoriels-normes equations-differentielles",
        r"""
Soit $n \geqslant 2$. On note $E = \mathcal{M}_n(\C)$, $\mathcal{N}$ l'ensemble des matrices nilpotentes de $E$ et $\mathcal{U} = \{I_n + N \mid N \in \mathcal{N}\}$. Pour $N \in \mathcal{N}$, on pose $L(N) = \displaystyle\sum_{k=1}^{n-1} \frac{(-1)^{k-1}}{k}N^k$.

1. Soit $A \in \mathcal{C}^1(\R, E)$. On suppose que, pour tout $t \in \R$, $A(t)$ et $A'(t)$ commutent. Montrer que, pour tout $k \in \N^*$ et tout $t \in \R$, $(A^k)'(t) = kA'(t)A^{k-1}(t)$.
2. Soit $N \in \mathcal{N}$. Montrer que $L(N)$ est nilpotente, de même indice de nilpotence que $N$.
3. Soit $N \in \mathcal{N}$. Montrer que, pour tout $t \in \R$, $\exp(L(tN)) = I_n + tN$.
4. En déduire que $\mathcal{N}$ et $\mathcal{U}$ sont homéomorphes : il existe une bijection continue de l'un sur l'autre, de réciproque continue.
""",
        r"Pour la question 2, écrire $L(N) = N(I_n + M)$ avec $M$ nilpotente qui commute avec $N$.",
        r"Pour la question 3, dériver $t \mapsto \exp(L(tN))$ et comparer à la dérivée de $t \mapsto I_n + tN$.",
    ),
    oral(
        r"L'équation $y'' + qy = 0$ avec $q$ paire et $\pi$-périodique", "Centrale", 2025, 3, "equations-differentielles reduction",
        r"""
Soit $q \in \mathcal{C}^0(\R, \R)$ paire et $\pi$-périodique. Soit $(E) : y'' + qy = 0$.

1. Montrer que l'ensemble $S$ des solutions de $(E)$ est un espace vectoriel et préciser sa dimension.
2. Pour $y \in S$, on note $\varphi(y) : x \mapsto y(x + \pi)$. Montrer que $\varphi$ est un endomorphisme de $S$.
3. Soit $\mathcal{B} = (y_1, y_2)$ la base de $S$ formée des solutions vérifiant $y_1(0) = 1$, $y_1'(0) = 0$, $y_2(0) = 0$ et $y_2'(0) = 1$. Montrer que la matrice de $\varphi$ dans $\mathcal{B}$ est $A = \begin{pmatrix} y_1(\pi) & y_2(\pi) \\ y_1'(\pi) & y_2'(\pi) \end{pmatrix}$.
4. Étudier la parité de $y_1$ et de $y_2$.
5. Montrer que $\det A = 1$.
6. Montrer que $A^{-1} = \begin{pmatrix} y_1(-\pi) & y_2(-\pi) \\ y_1'(-\pi) & y_2'(-\pi) \end{pmatrix}$, puis que $A + A^{-1} = \operatorname{tr}(A)I_2$. En déduire que $y_1(\pi) = y_2'(\pi)$ et que $\chi_A$ est de la forme $X^2 - 2aX + 1$ pour un certain réel $a$.
""",
        r"Pour la question 5, reconnaître un wronskien.",
        r"Pour la question 6, utiliser le théorème de Cayley-Hamilton, puis la parité de $y_1$ et de $y_2'$.",
    ),
    oral(
        r"Les morphismes dérivables de $\R$ dans $SO(E)$", "Mines", 2024, 3, "equations-differentielles espaces-euclidiens",
        r"""
Soient $E$ un espace euclidien et $u : \R \to SO(E)$ dérivable. Montrer l'équivalence entre :

- (i) pour tous $s, t \in \R$, $u(s + t) = u(s)u(t)$ ;
- (ii) il existe un endomorphisme antisymétrique $a$ de $E$ tel que, pour tout $t \in \R$, $u(t) = e^{ta}$.
""",
        r"Pour (i) $\implies$ (ii), dériver par rapport à $s$, puis prendre $s = 0$.",
        r"Pour montrer que $a$ est antisymétrique, dériver $u(t)^* u(t) = \mathrm{id}$ en $0$.",
    ),
    oral(
        r"L'équation $\sum y^{(k)} \omega^{n-k} = 0$ avec $\omega^n = 1$", "Mines", 2023, 2, "equations-differentielles nombres-complexes",
        r"""
Soient $n \in \N^*$ et $\omega \in \C$ tel que $\omega^n = 1$. Trouver les fonctions $y \in \mathcal{C}^n(\R, \C)$ solutions de

$$\sum_{k=0}^{n} y^{(k)}\omega^{n-k} = 0.$$
""",
        r"Écrire le polynôme caractéristique de l'équation et le multiplier par $X - \omega$.",
        r"Ses racines sont simples : exprimer $y$ comme combinaison linéaire d'exponentielles.",
    ),
    oral(
        r"Solution bornée de $y'' - y = f$", "Mines", None, 3, "equations-differentielles espaces-vectoriels-normes integrales-generalisees",
        r"""
Soit $E$ l'espace des applications continues et bornées de $\R$ dans $\R$.

1. Soit $f \in E$. Montrer que l'équation $y'' - y = f$ a une unique solution dans $E$. On note $\Phi(f)$ cette solution.
2. On munit $E$ de la norme uniforme sur $\R$, notée $N$. Montrer que $\Phi$ est un endomorphisme continu de $(E, N)$. Calculer sa norme subordonnée.
""",
        r"Par variation des constantes, ajuster les constantes pour que la solution soit bornée en $+\infty$ et en $-\infty$.",
        r"Vérifier que $\Phi(f)(x) = -\dfrac{1}{2}\displaystyle\int_{-\infty}^{+\infty} e^{-|x - t|}f(t)\,\mathrm{d}t$.",
    ),
    oral(
        r"Fonctions dont les translatées engendrent un espace de dimension finie", "Centrale", 2021, 5, "equations-differentielles applications-lineaires",
        r"""
On admet que, pour toute famille libre $(h_1, \dots, h_n)$ de fonctions de $\R$ dans $\R$, il existe $(a_1, \dots, a_n) \in \R^n$ tel que la matrice $\left(h_i(a_j)\right)_{1 \leqslant i, j \leqslant n}$ soit inversible. Soit $f \in \mathcal{C}^0(\R, \R)$. On pose, pour $a \in \R$, $\tau_a(f) : x \mapsto f(x + a)$, et on note $E_f = \operatorname{Vect}\{\tau_a(f) \mid a \in \R\}$.

1. Déterminer $E_f$ pour $f : x \mapsto e^x$. L'espace $E_f$ est-il de dimension finie pour $f : x \mapsto \dfrac{1}{1 + x^2}$ ?
2. On suppose désormais que $E_f$ est de dimension finie $n \geqslant 1$ et on fixe une base $(g_1, \dots, g_n)$ de $E_f$. Pour $a \in \R$, il existe un unique $(\lambda_1(a), \dots, \lambda_n(a))$ tel que $\tau_a(f) = \lambda_1(a)g_1 + \cdots + \lambda_n(a)g_n$. Montrer que les $\lambda_k$ sont continues, puis qu'elles sont de classe $\mathcal{C}^1$.
3. Montrer que $f$ est de classe $\mathcal{C}^{\infty}$.
4. Montrer que $f$ est solution d'une équation différentielle linéaire homogène à coefficients constants. Conclure.
""",
        r"Pour la continuité dans la question 2, évaluer l'égalité en des points $a_1, \dots, a_n$ bien choisis et inverser le système.",
        r"Pour la classe $\mathcal{C}^1$, faire de même avec les primitives de $g_1, \dots, g_n$ qui s'annulent en $0$, après avoir intégré l'égalité.",
    ),
    # ------------------------------------------------------------------ fonctions de plusieurs variables
    oral(
        r"Extrema de $\sqrt{1 + x^2} + \sqrt{1 + y^2} - \frac{xy}{\sqrt{2}}$", "Mines", 2025, 2, "fonctions-plusieurs-variables",
        r"""
Soit $f : (x, y) \in \R^2 \mapsto \sqrt{1 + x^2} + \sqrt{1 + y^2} - \dfrac{xy}{\sqrt{2}}$. Déterminer les extrema de $f$ et préciser leur nature.
""",
        r"Un point critique vérifie $\dfrac{x}{\sqrt{1 + x^2}} = \dfrac{y}{\sqrt{2}}$ et la relation symétrique : montrer que $|x| = |y|$.",
        r"Étudier la matrice hessienne en chaque point critique. Que fait $f(x, x)$ quand $x \to +\infty$ ?",
    ),
    oral(
        r"Une application telle que $\|f(x) - f(y)\| \geqslant c\|x - y\|$ est bijective", "Mines", 2025, 4, "fonctions-plusieurs-variables espaces-vectoriels-normes",
        r"""
Soit $n \geqslant 2$. On munit $\R^n$ de sa structure euclidienne canonique. Soient $c > 0$ et $f : \R^n \to \R^n$ de classe $\mathcal{C}^1$ telle que, pour tous $x, y \in \R^n$, $\|f(x) - f(y)\| \geqslant c\|x - y\|$.

1. Soit $a \in \R^n$. Montrer que $\|\mathrm{d}f(a)(h)\| \geqslant c\|h\|$ pour tout $h \in \R^n$. En déduire que $\mathrm{d}f(a)$ est bijective.
2. Soient $b \in \R^n$ et $g_b : x \mapsto \|f(x) - b\|$. Montrer que $g_b$ admet un minimum sur $\R^n$.
3. En déduire que $f$ est bijective.
""",
        r"Pour la question 2, montrer que $g_b(x) \to +\infty$ quand $\|x\| \to +\infty$.",
        r"Pour la question 3, écrire que la différentielle de $g_b^2$ est nulle en un point où le minimum est atteint.",
    ),
    oral(
        r"Extrema de $\varphi(x)e^{-\|x\|^2}$ pour une forme linéaire $\varphi$", "Mines", 2024, 3, "fonctions-plusieurs-variables espaces-euclidiens",
        r"""
Soient $E$ un espace euclidien, $\varphi$ une forme linéaire sur $E$ et $f : x \in E \mapsto \varphi(x)e^{-\|x\|^2}$. Étudier les extrema de $f$.
""",
        r"Écrire $\varphi = \langle a, \cdot \rangle$ et chercher les points critiques : ils sont colinéaires à $a$.",
        r"Que fait $f$ à l'infini ? En déduire que $f$ atteint un maximum et un minimum quand $\varphi \neq 0$.",
    ),
    oral(
        r"Fonctions harmoniques de la forme $f\left(\frac{x^2 + y^2}{2}\right)$", "Mines", 2024, 2, "fonctions-plusieurs-variables equations-differentielles",
        r"""
Soient $f \in \mathcal{C}^2(\R_+^*, \R)$ et $g$ la fonction définie sur $(\R_+^*)^2$ par $g(x, y) = f\left(\dfrac{x^2 + y^2}{2}\right)$. Déterminer les fonctions $f$ telles que

$$\frac{\partial^2 g}{\partial x^2} + \frac{\partial^2 g}{\partial y^2} = 0.$$
""",
        r"Calculer les dérivées partielles secondes et poser $s = \dfrac{x^2 + y^2}{2}$.",
        r"On obtient une équation différentielle du premier ordre vérifiée par $f'$.",
    ),
    # ------------------------------------------------------------------ probabilités
    oral(
        r"Rang de la dernière boule blanche tirée d'une urne", "Mines", 2025, 2, "variables-aleatoires-discretes denombrement",
        r"""
Soient $n, p \in \N$ avec $1 \leqslant p < n$. On considère une urne contenant $p$ boules blanches et $n - p$ boules noires. On tire toutes les boules de l'urne, une par une et sans remise. Donner la loi et l'espérance de la variable aléatoire donnant le rang de la dernière boule blanche tirée.
""",
        r"Les rangs des boules blanches forment une partie à $p$ éléments de $[\![1, n]\!]$, choisie uniformément : quand son maximum vaut-il $k$ ?",
        r"Pour l'espérance, utiliser $k\dbinom{k-1}{p-1} = p\dbinom{k}{p}$ et la formule $\displaystyle\sum_{k=p}^{n} \binom{k}{p} = \binom{n+1}{p+1}$.",
    ),
    oral(
        r"Loi de Poisson et inversion de la transformée de Laplace", "Centrale", 2025, 5, "theoremes-limites variables-aleatoires-discretes integrales-a-parametre",
        r"""
Soit $(X_n)_{n \geqslant 1}$ une suite de variables aléatoires indépendantes suivant la loi de Poisson de paramètre $\lambda > 0$. On pose, pour $n \in \N^*$, $S_n = \displaystyle\sum_{k=1}^{n} X_k$.

1. Calculer la fonction génératrice d'une loi de Poisson.
2. Montrer que $S_n$ suit la loi de Poisson de paramètre $n\lambda$.
3. Montrer que, pour tout $\varepsilon > 0$, $\mathbb{P}(|S_n - n\lambda| \geqslant n\varepsilon) \leqslant \dfrac{\lambda}{n\varepsilon^2}$.
4. Soit $x > 0$. Montrer que
   $$\lim_{n \to +\infty} \sum_{k=0}^{\lfloor nx \rfloor} e^{-\lambda n}\frac{(n\lambda)^k}{k!} = \begin{cases} 0 & \text{si } 0 < x < \lambda, \\ 1 & \text{si } x > \lambda. \end{cases}$$
5. Si $f : \R^+ \to \C$ est une fonction continue et nulle en dehors d'un segment, on pose $\mathcal{L}(f) : x \in \R^+ \mapsto \displaystyle\int_0^{+\infty} f(t)e^{-xt}\,\mathrm{d}t$. Montrer que, pour tout $x \geqslant 0$,
   $$\lim_{n \to +\infty} \sum_{k=0}^{\lfloor nx \rfloor} (-1)^k\frac{n^k}{k!}\mathcal{L}(f)^{(k)}(n) = \int_0^x f(t)\,\mathrm{d}t.$$
""",
        r"Pour la question 4, interpréter la somme comme $\mathbb{P}(S_n \leqslant nx)$.",
        r"Pour la question 5, dériver sous l'intégrale et faire apparaître la somme de la question 4, où $t$ joue le rôle de $\lambda$. Conclure par convergence dominée.",
    ),
    oral(
        r"Variable de fonction génératrice $\frac{e^{t-1}}{\sqrt{2 - t}}$", "Mines", 2024, 2, "variables-aleatoires-discretes series-entieres",
        r"""
1. Montrer qu'il existe une variable aléatoire $X$ à valeurs dans $\N$ telle que, pour tout $t \in [0, 1]$, $G_X(t) = \dfrac{e^{t-1}}{\sqrt{2 - t}}$.
2. Calculer $\mathbb{E}(X)$ et $\mathbb{V}(X)$.
""",
        r"Il suffit de vérifier que la fonction est développable en série entière à coefficients positifs et qu'elle vaut $1$ en $1$.",
        r"Pour la question 2, il est commode de dériver $\ln G_X$.",
    ),
    oral(
        r"Le problème des secrétaires : choisir le meilleur candidat", "Centrale", 2025, 5, "variables-aleatoires-discretes denombrement calcul-integral",
        r"""
1. Soient $a, b \in \R$ avec $a < b$ et $f : [a, b] \to \R$ continue. Montrer que $\displaystyle\sum_{k=1}^{n} \frac{b - a}{n} f\left(a + k\frac{b - a}{n}\right) \xrightarrow[n \to +\infty]{} \int_a^b f(t)\,\mathrm{d}t$.
2. On suppose que $n \in \N^*$ candidats se présentent à un poste de secrétaire. Le recruteur les rencontre successivement et doit décider, pour chacun, s'il l'engage ou non. Si oui, il termine le recrutement sans voir les candidats suivants. Sinon, le candidat est définitivement éliminé. On note $s_1 < \cdots < s_n$ la liste croissante des scores des candidats, et $\sigma$ une permutation aléatoire de loi uniforme sur $\mathcal{S}_n$, telle que le candidat qui passe en position $j$ a le score $s_{\sigma(j)}$. Déterminer la loi de $S_j$, le score du $j$-ième candidat.
3. Déterminer la loi de $R_j$, la position du meilleur des $j$ premiers candidats.
4. Le recruteur refuse les $m_n$ premiers candidats, où $1 \leqslant m_n < n$, puis choisit le premier candidat dont le score est supérieur à tous ceux rencontrés avant lui. Soit $p_n$ la probabilité d'embaucher le meilleur candidat. Montrer que $p_n = \dfrac{m_n}{n}\displaystyle\sum_{j=m_n+1}^{n} \frac{1}{j - 1}$.
5. On suppose que $\dfrac{m_n}{n} \xrightarrow[n \to +\infty]{} x \in \,]0, 1]$. Montrer que $p_n \xrightarrow[n \to +\infty]{} x\displaystyle\int_x^1 \frac{\mathrm{d}t}{t}$.
6. Choisir $x$ pour maximiser la probabilité limite de recruter le meilleur candidat.
""",
        r"Pour la question 4, si le meilleur candidat est en position $j > m_n$, il est choisi si et seulement si le meilleur des $j - 1$ premiers est parmi les $m_n$ premiers.",
        r"Pour la question 5, encadrer la somme par des intégrales de $t \mapsto \dfrac{1}{t}$.",
    ),
    oral(
        r"Marche aléatoire simple : $S_n/(n^{3/4}\ln n)$ tend presque sûrement vers 0", "Centrale", 2025, 4, "theoremes-limites marches-aleatoires",
        r"""
Soit $(X_n)_{n \geqslant 1}$ une suite de variables aléatoires indépendantes de loi uniforme sur $\{-1, 1\}$. Pour $n \in \N^*$, on note $S_n = X_1 + \cdots + X_n$.

1. Montrer, à l'aide d'une comparaison série-intégrale, que la série $\displaystyle\sum_{n \geqslant 2} \frac{1}{n\ln^4(n)}$ converge.
2. Montrer que, pour tout $a > 0$, $\mathbb{P}(|S_n| \geqslant a) \leqslant \dfrac{3n^2}{a^4}$.
3. On pose $A = \displaystyle\bigcup_{n=1}^{+\infty} \bigcap_{m=n}^{+\infty} \left(|S_m| < m^{3/4}\ln(m)\right)$. Montrer que $\mathbb{P}(A) = 1$.
4. Montrer que la suite $\left(\dfrac{S_n}{n^{3/4}\ln(n)}\right)_{n \geqslant 2}$ converge presque sûrement vers $0$.
""",
        r"Pour la question 2, calculer $\mathbb{E}(S_n^4)$ en développant, puis appliquer l'inégalité de Markov.",
        r"Pour la question 4, reprendre la question 3 en remplaçant $m^{3/4}\ln(m)$ par $\varepsilon m^{3/4}\ln(m)$, pour $\varepsilon = \dfrac{1}{j}$ avec $j \in \N^*$.",
    ),
    oral(
        r"La somme de deux dés pipés ne peut pas être uniforme", "Centrale", 2025, 4, "variables-aleatoires-discretes polynomes",
        r"""
1. Pour $n \in \N^*$, donner la décomposition en facteurs irréductibles du polynôme $T^n - 1$ dans $\C[T]$, puis dans $\R[T]$.
2. Soient $X, Y$ deux variables aléatoires indépendantes à valeurs dans $\N$. Rappeler pourquoi $G_{X+Y} = G_X G_Y$.
3. Soit un entier $p \geqslant 2$. On suppose que $X$ et $Y$ sont indépendantes, à valeurs dans $[\![1, p]\!]$, et prennent chacune toutes les valeurs de $[\![1, p]\!]$ avec une probabilité non nulle. Montrer que $X + Y$ ne peut pas suivre la loi uniforme sur $[\![2, 2p]\!]$.
""",
        r"Si $X + Y$ était uniforme, $\dfrac{G_X}{T}$ et $\dfrac{G_Y}{T}$ seraient deux polynômes réels de degré $p - 1$ : quelles seraient leurs racines ?",
        r"Montrer que les coefficients de chacun de ces deux polynômes se lisent de la même façon dans les deux sens, puis comparer $\mathbb{P}(X + Y = 2)$ et $\mathbb{P}(X + Y = p + 1)$.",
    ),
    oral(
        r"Lancer un dé jusqu'à obtenir moins que le lancer précédent", "Centrale", 2021, 4, "variables-aleatoires-discretes denombrement series-entieres",
        r"""
Soit $N \geqslant 2$. On lance un dé équilibré à $N$ faces, numérotées de $1$ à $N$, jusqu'à ce que l'on obtienne un nombre strictement inférieur au précédent.

1. Dénombrer les $k$-uplets strictement croissants à valeurs dans $[\![1, n]\!]$, puis les $k$-uplets croissants à valeurs dans $[\![1, n]\!]$.
2. On note $X$ la variable aléatoire donnant le nombre de lancers effectués. Calculer $\mathbb{P}(X = +\infty)$.
3. On note $a_n = \mathbb{P}(X > n)$. Quel est le rayon de convergence de $\displaystyle\sum a_n t^n$ ? Calculer la somme.
4. Calculer l'espérance de $X$. La variable aléatoire $X$ admet-elle un moment d'ordre $2$ ?
""",
        r"Pour les $k$-uplets croissants au sens large $(x_1, \dots, x_k)$, considérer $(x_1, x_2 + 1, \dots, x_k + k - 1)$.",
        r"Pour la question 4, utiliser $\mathbb{E}(X) = \displaystyle\sum_{n=0}^{+\infty} \mathbb{P}(X > n)$.",
    ),
    oral(
        r"Suites sous-additives et grandes déviations", "Centrale", 2021, 4, "theoremes-limites suites-numeriques",
        r"""
1. Démontrer l'inégalité de Bienaymé-Tchebychev.
2. Soit $(u_n)_{n \in \N^*}$ une suite à valeurs positives sous-additive, c'est-à-dire telle que, pour tous $n, m \in \N^*$, $u_{n+m} \leqslant u_n + u_m$. Montrer que la suite $\left(\dfrac{u_n}{n}\right)_{n \geqslant 1}$ converge vers le réel $L = \inf\left\{\dfrac{u_k}{k} \ \middle|\ k \in \N^*\right\}$.
3. Soit $(X_n)_{n \in \N^*}$ une suite de variables aléatoires réelles discrètes, indépendantes et de même loi. Pour $n$ dans $\N^*$, on pose $S_n = X_1 + \cdots + X_n$. Soit $a$ un réel strictement positif tel que $\mathbb{P}(X_1 \geqslant a) > 0$. Montrer que la suite $\left(\dfrac{1}{n}\ln\left(\mathbb{P}(S_n \geqslant na)\right)\right)_{n \in \N^*}$ est convergente.
""",
        r"Pour la question 2, fixer $k$ et effectuer la division euclidienne de $n$ par $k$.",
        r"Pour la question 3, comparer $\mathbb{P}(S_{n+m} \geqslant (n + m)a)$ et $\mathbb{P}(S_n \geqslant na)\,\mathbb{P}(S_m \geqslant ma)$.",
    ),
    oral(
        r"Une urne où l'on ne remet que les boules rouges", "Mines", 2025, 4, "variables-aleatoires-discretes series-entieres fonctions-plusieurs-variables",
        r"""
Une urne contient $r \geqslant 1$ boules rouges et $b$ boules blanches. À chaque tirage, on pioche une boule dans l'urne et on la remet si et seulement si elle est rouge. On note $E_{n,b}$ l'espérance du nombre de boules blanches tirées à l'issue de $n$ tirages ($r$ est fixé une fois pour toutes).

1. Montrer que $F : (u, v) \in \,]-1, 1[^2 \,\mapsto \displaystyle\sum_{(n, b) \in (\N^*)^2} E_{n,b}\,u^n v^b$ est bien définie.
2. Montrer que, si $b > 0$ et $n > 0$, $(b + r)E_{n,b} = b + bE_{n-1,b-1} + rE_{n-1,b}$.
3. Montrer que $\dfrac{\partial F}{\partial v}$ est bien définie sur $]-1, 1[^2$ et que, pour tout $(u, v) \in \,]-1, 1[^2$,
   $$v(1 - uv)\frac{\partial F}{\partial v}(u, v) + \left(r(1 - u) - uv\right)F(u, v) = \frac{uv}{(1 - u)(1 - v)^2}.$$
""",
        r"Pour la question 1, encadrer simplement $E_{n,b}$.",
        r"Pour la question 2, raisonner selon la couleur de la première boule tirée.",
        r"Pour la question 3, multiplier la relation de la question 2 par $u^n v^b$ et sommer.",
    ),
    oral(
        r"Variables géométriques indépendantes : probabilité que $X_n \to +\infty$", "Mines", 2025, 4, "theoremes-limites variables-aleatoires-discretes",
        r"""
Soient $(p_n)_{n \geqslant 1}$ une suite d'éléments de $]0, 1[$ et $(X_n)_{n \geqslant 1}$ une suite de variables aléatoires indépendantes telle que, pour tout $n$, $X_n$ suit la loi géométrique de paramètre $p_n$. Montrer que

$$A = \left\{\omega \ \middle|\ X_n(\omega) \xrightarrow[n \to +\infty]{} +\infty\right\}$$

est un événement, et calculer sa probabilité en fonction de $(p_n)$.
""",
        r"Écrire $A$ avec des réunions et des intersections dénombrables d'événements $(X_n > k)$.",
        r"Distinguer selon la nature de la série $\displaystyle\sum p_n$ : démontrer et utiliser les deux lemmes de Borel-Cantelli.",
    ),
    oral(
        r"Probabilité qu'une somme de variables géométriques passe par $s$", "Mines", 2024, 3, "variables-aleatoires-discretes denombrement series-entieres",
        r"""
1. Soit $n \in \N^*$. Donner le développement en série entière de $f : t \mapsto \dfrac{1}{(1 - t)^n}$.
2. En déduire que, pour tout $s \in \N$, $\operatorname{card}\{(k_1, \dots, k_n) \in \N^n \mid k_1 + \cdots + k_n = s\} = \dbinom{s + n - 1}{n - 1}$.
3. Soit $(X_i)_{i \geqslant 1}$ une suite de variables aléatoires indépendantes suivant la loi géométrique de paramètre $p \in \,]0, 1[$. Pour $s \in \N^*$, déterminer $\mathbb{P}\left(\displaystyle\bigcup_{n \geqslant 1} (X_1 + \cdots + X_n = s)\right)$.
""",
        r"Pour la question 2, écrire $\dfrac{1}{(1 - t)^n}$ comme un produit de $n$ séries géométriques.",
        r"Pour la question 3, les événements de la réunion sont deux à deux incompatibles. Déterminer d'abord la loi de $X_1 + \cdots + X_n$.",
    ),
]
