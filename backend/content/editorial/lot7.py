"""Septième lot : prépa deuxième année (MP, MPI, PSI, PC, PT) et L2.

Séries numériques et entières, intégrales généralisées et à paramètre, suites et séries de
fonctions, normes, réduction, espaces euclidiens, fonctions de plusieurs variables et
probabilités discrètes. Les séries de Fourier, sorties des programmes de prépa, ne sont
rangées qu'en licence. Chaque réponse finale a été recalculée indépendamment (SymPy).
"""

SPE = ["L2", "MP", "MPI", "PSI", "PC", "PT"]
# Les énoncés qui demandent la topologie ou l'algèbre de MP et de PSI.
SPE_MP_PSI = ["L2", "MP", "MPI", "PSI"]
SPE_MP = ["L2", "MP", "MPI"]

EXERCISES = [
    # ------------------------------------------------------------------ séries numériques
    {
        "title": r"Constante d'Euler : convergence de $H_n - \ln n$",
        "statement": (
            r"Pour $n \geq 1$, on pose $\displaystyle H_n = \sum_{k=1}^{n} \frac{1}{k}$ et $u_n = H_n - \ln n$."
            "\n\n"
            r"1. Montrer que $u_{n+1} - u_n \underset{n \to +\infty}{\sim} -\dfrac{1}{2n^2}$."
            "\n"
            r"2. En déduire que la suite $(u_n)$ converge. Sa limite est notée $\gamma$."
            "\n"
            r"3. En déduire la limite de $\displaystyle \sum_{k=n+1}^{2n} \frac{1}{k}$."
        ),
        "hints": [
            r"$u_{n+1} - u_n = \dfrac{1}{n + 1} - \ln\left(1 + \dfrac{1}{n}\right)$ : développer les deux termes à l'ordre $2$ en $\dfrac{1}{n}$.",
            r"Une suite converge si et seulement si la série de ses différences successives converge.",
            r"$\displaystyle \sum_{k=n+1}^{2n} \frac{1}{k} = H_{2n} - H_n = u_{2n} - u_n + \ln 2$.",
        ],
        "final_answer": "ln(2)",
        "difficulty": 2,
        "primary_level": "MP",
        "levels": SPE,
        "topics": ["analyse", "series-numeriques"],
    },
    {
        "title": r"Nature de la série de terme général $\sin\left(\pi\sqrt{n^2 + 1}\right)$",
        "statement": (
            r"Déterminer la nature de la série de terme général $u_n = \sin\left(\pi\sqrt{n^2 + 1}\right)$, $n \geq 0$ : converge-t-elle ? converge-t-elle absolument ?"
        ),
        "hints": [
            r"$\sqrt{n^2 + 1} = n\sqrt{1 + \dfrac{1}{n^2}} = n + \dfrac{1}{2n} + O\left(\dfrac{1}{n^3}\right)$.",
            r"$\sin(n\pi + x) = (-1)^n \sin x$, d'où $u_n = \dfrac{(-1)^n \pi}{2n} + O\left(\dfrac{1}{n^3}\right)$.",
            r"Somme d'une série alternée convergente et d'une série absolument convergente ; et $|u_n| \sim \dfrac{\pi}{2n}$.",
        ],
        "difficulty": 3,
        "primary_level": "MP",
        "levels": SPE,
        "topics": ["analyse", "series-numeriques"],
    },
    # ------------------------------------------------------------------ séries entières
    {
        "title": r"Série entière $\sum \binom{2n}{n} x^n$ : rayon et somme",
        "statement": (
            r"1. Déterminer le rayon de convergence $R$ de la série entière $\displaystyle \sum_{n \geq 0} \binom{2n}{n} x^n$."
            "\n"
            r"2. Montrer que, pour $|x| < R$, $\displaystyle \sum_{n=0}^{+\infty} \binom{2n}{n} x^n = \frac{1}{\sqrt{1 - 4x}}$."
            "\n"
            r"3. En déduire la valeur de $\displaystyle \sum_{n=0}^{+\infty} \binom{2n}{n} \frac{1}{8^n}$."
        ),
        "hints": [
            r"Le rapport $\dbinom{2n + 2}{n + 1} \Big/ \dbinom{2n}{n} = \dfrac{(2n + 1)(2n + 2)}{(n + 1)^2}$ tend vers $4$.",
            r"Développer $(1 - u)^{-1/2}$ en série entière : son coefficient de $u^n$ est $\dfrac{1}{4^n} \dbinom{2n}{n}$.",
        ],
        "final_answer": "sqrt(2)",
        "difficulty": 2,
        "primary_level": "PSI",
        "levels": SPE,
        "topics": ["analyse", "series-entieres"],
    },
    {
        "title": r"Somme de la série entière $\sum x^{3n}/(3n)!$ par les racines cubiques de l'unité",
        "statement": (
            r"On note $j = e^{2i\pi/3}$ et, pour $x$ réel, $\displaystyle S(x) = \sum_{n=0}^{+\infty} \frac{x^{3n}}{(3n)!}$."
            "\n\n"
            r"1. Montrer que la série converge pour tout réel $x$."
            "\n"
            r"2. Montrer que $1 + j^k + j^{2k}$ vaut $3$ si $3$ divise $k$, et $0$ sinon."
            "\n"
            r"3. En déduire que $S(x) = \dfrac{e^x + e^{jx} + e^{j^2 x}}{3}$, puis que $S(x) = \dfrac{1}{3}\left(e^x + 2 e^{-x/2} \cos\dfrac{\sqrt{3}\,x}{2}\right)$."
        ),
        "hints": [
            r"Pour 2, si $3$ ne divise pas $k$, $j^k \neq 1$ et la somme est géométrique, de raison $j^k$.",
            r"Pour 3, sommer les séries de $e^x$, $e^{jx}$ et $e^{j^2 x}$ : seuls restent les termes d'exposant multiple de $3$.",
            r"$j^2 = \overline{j}$, donc $e^{jx} + e^{j^2 x} = 2 \operatorname{Re}\left(e^{jx}\right)$, avec $j = -\dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$.",
        ],
        "difficulty": 3,
        "primary_level": "MP",
        "levels": SPE_MP_PSI,
        "topics": ["analyse", "series-entieres"],
    },
    {
        "title": r"Solution développable en série entière de $4xy'' + 2y' - y = 0$",
        "statement": (
            r"On cherche les solutions de l'équation différentielle $4xy'' + 2y' - y = 0$ développables en série entière, de la forme $y(x) = \displaystyle \sum_{n=0}^{+\infty} a_n x^n$, avec $y(0) = 1$."
            "\n\n"
            r"1. Établir une relation de récurrence entre $a_{n+1}$ et $a_n$, et en déduire $a_n$."
            "\n"
            r"2. Déterminer le rayon de convergence, puis exprimer $y(x)$ à l'aide de fonctions usuelles pour $x \geq 0$."
            "\n"
            r"3. Calculer $y(1)$."
        ),
        "hints": [
            r"Le coefficient de $x^n$ dans $4xy'' + 2y' - y$ est $2(n + 1)(2n + 1) a_{n+1} - a_n$.",
            r"On trouve $a_n = \dfrac{1}{(2n)!}$ : reconnaître le développement de $\operatorname{ch}$ en $\sqrt{x}$.",
        ],
        "final_answer": "(e + 1/e)/2",
        "difficulty": 2,
        "primary_level": "PSI",
        "levels": SPE,
        "topics": ["analyse", "series-entieres", "equations-differentielles"],
    },
    {
        "title": r"Rayon de convergence de $\sum \frac{n!}{n^n} x^n$",
        "statement": (
            r"1. Déterminer le rayon de convergence $R$ de la série entière $\displaystyle \sum_{n \geq 1} \frac{n!}{n^n} x^n$."
            "\n"
            r"2. La série converge-t-elle pour $x = R$ ?"
        ),
        "hints": [
            r"Le rapport de deux coefficients consécutifs vaut $\left(\dfrac{n}{n + 1}\right)^n = \left(1 + \dfrac{1}{n}\right)^{-n}$.",
            r"Pour 2, la formule de Stirling $n! \sim \sqrt{2\pi n} \left(\dfrac{n}{e}\right)^n$ montre que le terme général ne tend pas vers $0$.",
        ],
        "final_answer": "e",
        "difficulty": 2,
        "primary_level": "PSI",
        "levels": SPE,
        "topics": ["analyse", "series-entieres"],
    },
    # ------------------------------------------------------------------ intégrales
    {
        "title": r"Intégrale de Frullani : $\int_0^{+\infty} \frac{e^{-x} - e^{-2x}}{x} \, dx$",
        "statement": (
            r"1. Montrer que l'intégrale $\displaystyle I = \int_0^{+\infty} \frac{e^{-x} - e^{-2x}}{x} \, \mathrm{d}x$ converge."
            "\n"
            r"2. Pour $\varepsilon > 0$, montrer que $\displaystyle \int_\varepsilon^{+\infty} \frac{e^{-x} - e^{-2x}}{x} \, \mathrm{d}x = \int_\varepsilon^{2\varepsilon} \frac{e^{-x}}{x} \, \mathrm{d}x$."
            "\n"
            r"3. En déduire la valeur de $I$."
        ),
        "hints": [
            r"En $0$, l'intégrande tend vers $1$ ; en $+\infty$, il est dominé par $e^{-x}$.",
            r"Pour 2, couper l'intégrale en deux (chaque morceau converge sur $[\varepsilon, +\infty[$) et poser $u = 2x$ dans le second.",
            r"Pour $x \in [\varepsilon, 2\varepsilon]$, $e^{-2\varepsilon} \leq e^{-x} \leq e^{-\varepsilon}$, et $\displaystyle \int_\varepsilon^{2\varepsilon} \frac{\mathrm{d}x}{x} = \ln 2$.",
        ],
        "final_answer": "ln(2)",
        "difficulty": 2,
        "primary_level": "PSI",
        "levels": SPE,
        "topics": ["analyse", "integrales-generalisees"],
    },
    {
        "title": r"Intégrale de $\frac{\ln x}{1 + x^2}$ sur $]0, +\infty[$",
        "statement": (
            r"Montrer que l'intégrale $\displaystyle I = \int_0^{+\infty} \frac{\ln x}{1 + x^2} \, \mathrm{d}x$ converge, puis la calculer à l'aide du changement de variable $x = \dfrac{1}{t}$."
        ),
        "hints": [
            r"En $0$, $\dfrac{\ln x}{1 + x^2} \sim \ln x$, qui est intégrable ; en $+\infty$, l'intégrande est un $o\left(\dfrac{1}{x^{3/2}}\right)$.",
            r"Le changement de variable $x = \dfrac{1}{t}$ donne $I = -I$.",
        ],
        "final_answer": "0",
        "difficulty": 1,
        "primary_level": "PC",
        "levels": SPE,
        "topics": ["analyse", "integrales-generalisees"],
    },
    {
        "title": r"Intégrale de $\ln(\sin t)$ sur $]0, \pi/2]$",
        "statement": (
            r"On pose $\displaystyle I = \int_0^{\pi/2} \ln(\sin t) \, \mathrm{d}t$ et $\displaystyle J = \int_0^{\pi/2} \ln(\cos t) \, \mathrm{d}t$."
            "\n\n"
            r"1. Montrer que $I$ converge et que $I = J$."
            "\n"
            r"2. Calculer $I + J$ à l'aide de $\sin t \cos t = \dfrac{\sin 2t}{2}$, et en déduire la valeur de $I$."
        ),
        "hints": [
            r"En $0$, $\ln(\sin t) \sim \ln t$. Le changement de variable $t = \dfrac{\pi}{2} - u$ échange $I$ et $J$.",
            r"$I + J = -\dfrac{\pi}{2} \ln 2 + \displaystyle \int_0^{\pi/2} \ln(\sin 2t) \, \mathrm{d}t$, et cette dernière intégrale vaut $\dfrac{1}{2} \displaystyle \int_0^{\pi} \ln(\sin u) \, \mathrm{d}u = I$.",
        ],
        "final_answer": "-pi*ln(2)/2",
        "difficulty": 3,
        "primary_level": "MP",
        "levels": SPE,
        "topics": ["analyse", "integrales-generalisees"],
    },
    {
        "title": r"Intégrale $\int_0^1 \frac{t^x - 1}{\ln t} \, dt$ par dérivation sous l'intégrale",
        "statement": (
            r"Pour $x > -1$, on pose $\displaystyle F(x) = \int_0^1 \frac{t^x - 1}{\ln t} \, \mathrm{d}t$."
            "\n\n"
            r"1. Montrer que $F$ est bien définie sur $]-1, +\infty[$."
            "\n"
            r"2. Montrer que $F$ est de classe $\mathcal{C}^1$ et calculer $F'(x)$."
            "\n"
            r"3. En déduire $F(x)$ pour tout $x > -1$, puis la valeur de $F(3)$."
        ),
        "hints": [
            r"En $1$, l'intégrande tend vers $x$ ; en $0$, il est dominé par $t^x + 1$, intégrable pour $x > -1$.",
            r"La dérivée de $x \mapsto \dfrac{t^x - 1}{\ln t}$ est $t^x$. Sur $[a, +\infty[$ avec $a > -1$, elle est dominée par $t^a$.",
            r"$F'(x) = \dfrac{1}{x + 1}$ et $F(0) = 0$.",
        ],
        "final_answer": "ln(4)",
        "difficulty": 3,
        "primary_level": "MP",
        "levels": ["L2", "L3", "MP", "MPI", "PSI", "PC"],
        "topics": ["analyse", "integrales-a-parametre"],
    },
    {
        "title": r"Comportement en $+\infty$ de $\int_0^{+\infty} \frac{e^{-t}}{x + t} \, dt$",
        "statement": (
            r"Pour $x > 0$, on pose $\displaystyle F(x) = \int_0^{+\infty} \frac{e^{-t}}{x + t} \, \mathrm{d}t$."
            "\n\n"
            r"1. Montrer que $F$ est bien définie, continue et décroissante sur $]0, +\infty[$."
            "\n"
            r"2. Déterminer la limite de $x F(x)$ quand $x \to +\infty$, et en déduire un équivalent de $F$ en $+\infty$."
        ),
        "hints": [
            r"Pour $x \geq a > 0$, l'intégrande est dominé par $\dfrac{e^{-t}}{a}$.",
            r"$x F(x) = \displaystyle \int_0^{+\infty} \frac{x}{x + t} e^{-t} \, \mathrm{d}t$ : l'intégrande tend vers $e^{-t}$ et reste dominé par $e^{-t}$.",
        ],
        "final_answer": "1",
        "difficulty": 2,
        "primary_level": "PSI",
        "levels": SPE,
        "topics": ["analyse", "integrales-a-parametre"],
    },
    # ------------------------------------------------------------------ suites et séries de fonctions
    {
        "title": r"La fonction zêta de Riemann sur $]1, +\infty[$",
        "statement": (
            r"Pour $s > 1$, on pose $\displaystyle \zeta(s) = \sum_{n=1}^{+\infty} \frac{1}{n^s}$."
            "\n\n"
            r"1. Montrer que la série converge normalement sur $[a, +\infty[$ pour tout $a > 1$, et que $\zeta$ est continue sur $]1, +\infty[$."
            "\n"
            r"2. Déterminer la limite de $\zeta$ en $+\infty$."
            "\n"
            r"3. Par comparaison série-intégrale, montrer que $\dfrac{1}{s - 1} \leq \zeta(s) \leq 1 + \dfrac{1}{s - 1}$, et en déduire un équivalent de $\zeta(s)$ quand $s \to 1^+$."
        ),
        "hints": [
            r"Pour $s \geq a$ et $n \geq 1$, $\dfrac{1}{n^s} \leq \dfrac{1}{n^a}$.",
            r"Pour 2, appliquer le théorème de la double limite, ou majorer $\zeta(s) - 1$ par $\displaystyle \int_1^{+\infty} \frac{\mathrm{d}t}{t^s}$.",
            r"$t \mapsto \dfrac{1}{t^s}$ est décroissante : $\displaystyle \int_n^{n+1} \frac{\mathrm{d}t}{t^s} \leq \frac{1}{n^s} \leq \int_{n-1}^{n} \frac{\mathrm{d}t}{t^s}$ pour $n \geq 2$.",
        ],
        "difficulty": 2,
        "primary_level": "MP",
        "levels": SPE_MP_PSI + ["L3"],
        "topics": ["analyse", "suites-series-fonctions"],
    },
    {
        "title": r"Série $\sum \frac{(-1)^n}{n + x}$ : convergence uniforme mais pas normale",
        "statement": (
            r"Pour $n \geq 1$ et $x \in [0, +\infty[$, on pose $f_n(x) = \dfrac{(-1)^n}{n + x}$."
            "\n\n"
            r"1. Montrer que la série de fonctions $\sum f_n$ converge simplement sur $[0, +\infty[$."
            "\n"
            r"2. Montrer qu'elle converge uniformément sur $[0, +\infty[$."
            "\n"
            r"3. Converge-t-elle normalement ?"
            "\n"
            r"4. En déduire que sa somme est continue sur $[0, +\infty[$."
        ),
        "hints": [
            r"Pour $x$ fixé, c'est une série alternée dont le terme général décroît en valeur absolue vers $0$.",
            r"Le reste d'une telle série est majoré en valeur absolue par son premier terme : $|R_n(x)| \leq \dfrac{1}{n + 1 + x} \leq \dfrac{1}{n + 1}$.",
            r"$\sup_{x \geq 0} |f_n(x)| = \dfrac{1}{n}$.",
        ],
        "difficulty": 2,
        "primary_level": "MP",
        "levels": SPE_MP_PSI,
        "topics": ["analyse", "suites-series-fonctions"],
    },
    # ------------------------------------------------------------------ normes
    {
        "title": r"Constantes optimales entre les normes 1, 2 et infinie sur $\R^n$",
        "statement": (
            r"Pour $x = (x_1, \dots, x_n) \in \R^n$, on note $\|x\|_1 = \sum |x_i|$, $\|x\|_2 = \sqrt{\sum x_i^2}$ et $\|x\|_\infty = \max |x_i|$."
            "\n\n"
            r"1. Montrer que $\|x\|_\infty \leq \|x\|_2 \leq \|x\|_1 \leq \sqrt{n} \, \|x\|_2 \leq n \, \|x\|_\infty$."
            "\n"
            r"2. Montrer qu'aucune de ces constantes ne peut être améliorée."
            "\n"
            r"3. Pour $n = 9$, quelle est la plus petite constante $C$ telle que $\|x\|_1 \leq C \|x\|_2$ pour tout $x \in \R^9$ ?"
        ),
        "hints": [
            r"L'inégalité $\|x\|_1 \leq \sqrt{n} \, \|x\|_2$ est l'inégalité de Cauchy-Schwarz appliquée à $(|x_1|, \dots, |x_n|)$ et $(1, \dots, 1)$.",
            r"Pour l'optimalité, tester les vecteurs $(1, 0, \dots, 0)$ et $(1, 1, \dots, 1)$.",
        ],
        "final_answer": "3",
        "difficulty": 1,
        "primary_level": "PSI",
        "levels": SPE_MP_PSI,
        "topics": ["topologie", "espaces-vectoriels-normes"],
    },
    {
        "title": "Norme subordonnée à la norme infinie : la plus grande somme en ligne",
        "statement": (
            r"On munit $\R^n$ de la norme $\|x\|_\infty = \max_i |x_i|$ et, pour $A = (a_{ij}) \in \mathcal{M}_n(\R)$, on pose $\displaystyle \|A\| = \sup_{\|x\|_\infty \leq 1} \|Ax\|_\infty$."
            "\n\n"
            r"1. Montrer que $\displaystyle \|A\| = \max_{1 \leq i \leq n} \sum_{j=1}^{n} |a_{ij}|$."
            "\n"
            r"2. Calculer $\|A\|$ pour $A = \begin{pmatrix} 1 & -2 \\ 3 & 4 \end{pmatrix}$."
        ),
        "hints": [
            r"La majoration vient de $\left|\sum_j a_{ij} x_j\right| \leq \sum_j |a_{ij}| \, \|x\|_\infty$.",
            r"Pour l'égalité, choisir la ligne $i_0$ qui réalise le maximum et $x_j = \pm 1$ du signe de $a_{i_0 j}$.",
        ],
        "final_answer": "7",
        "difficulty": 2,
        "primary_level": "MP",
        "levels": SPE_MP_PSI + ["L3"],
        "topics": ["topologie", "espaces-vectoriels-normes"],
    },
    # ------------------------------------------------------------------ réduction
    {
        "title": "Polynôme caractéristique d'une matrice compagnon",
        "statement": (
            r"Soit $P = X^n + a_{n-1} X^{n-1} + \dots + a_1 X + a_0 \in \K[X]$, avec $n \geq 2$, et $C$ la matrice de $\mathcal{M}_n(\K)$ dont les coefficients juste sous la diagonale valent $1$, dont la dernière colonne est $(-a_0, -a_1, \dots, -a_{n-1})$, et dont les autres coefficients sont nuls."
            "\n\n"
            r"1. Montrer que le polynôme caractéristique de $C$ est $P$."
            "\n"
            r"2. Montrer que chaque sous-espace propre de $C$ est de dimension $1$."
            "\n"
            r"3. En déduire que $C$ est diagonalisable si et seulement si $P$ est scindé à racines simples sur $\K$."
        ),
        "hints": [
            r"Pour 1, développer $\det(X I_n - C)$ selon la dernière colonne, ou ajouter à la première ligne $X$ fois la deuxième, $X^2$ fois la troisième, et ainsi de suite.",
            r"Pour 2, les $n - 1$ premières colonnes de $C - \lambda I_n$ sont libres, quel que soit $\lambda$ : $\operatorname{rg}(C - \lambda I_n) \geq n - 1$.",
            r"Une matrice est diagonalisable si et seulement si son polynôme caractéristique est scindé et la dimension de chaque sous-espace propre égale la multiplicité de la valeur propre.",
        ],
        "difficulty": 3,
        "primary_level": "MP",
        "levels": SPE_MP_PSI,
        "topics": ["algebre-lineaire", "reduction"],
    },
    {
        "title": "Transposition des matrices : valeurs propres, trace et déterminant",
        "statement": (
            r"Soit $n \geq 2$ et $T$ l'endomorphisme de $\mathcal{M}_n(\R)$ qui à $M$ associe sa transposée $M^{\top}$."
            "\n\n"
            r"1. Calculer $T \circ T$. En déduire que $T$ est diagonalisable et que ses valeurs propres sont parmi $1$ et $-1$."
            "\n"
            r"2. Déterminer les sous-espaces propres de $T$ et leurs dimensions."
            "\n"
            r"3. En déduire la trace et le déterminant de $T$. Que vaut le déterminant pour $n = 3$ ?"
        ),
        "hints": [
            r"$T^2 = \mathrm{id}$ : le polynôme $X^2 - 1$, scindé à racines simples, annule $T$.",
            r"Les sous-espaces propres sont les matrices symétriques, de dimension $\dfrac{n(n + 1)}{2}$, et les antisymétriques, de dimension $\dfrac{n(n - 1)}{2}$.",
        ],
        "final_answer": "-1",
        "difficulty": 2,
        "primary_level": "PSI",
        "levels": SPE,
        "topics": ["algebre-lineaire", "reduction"],
    },
    {
        "title": r"Rayon spectral et convergence de $A^k$ vers 0",
        "statement": (
            r"Soit $A \in \mathcal{M}_n(\C)$. Montrer que la suite $(A^k)_{k \in \N}$ tend vers $0$ si et seulement si toutes les valeurs propres de $A$ sont de module strictement inférieur à $1$."
        ),
        "hints": [
            r"Sens direct : si $Ax = \lambda x$ avec $x \neq 0$, alors $A^k x = \lambda^k x$.",
            r"Réciproque : par le lemme des noyaux, $\C^n$ est la somme directe des sous-espaces caractéristiques $\operatorname{Ker}(A - \lambda I_n)^{m_\lambda}$, stables par $A$.",
            r"Sur l'un d'eux, $A = \lambda \, \mathrm{id} + N$ avec $N$ nilpotent d'indice au plus $m$, donc $A^k = \displaystyle \sum_{j=0}^{m-1} \binom{k}{j} \lambda^{k-j} N^j$, et $\dbinom{k}{j} |\lambda|^{k}$ tend vers $0$ quand $|\lambda| < 1$.",
        ],
        "difficulty": 4,
        "primary_level": "MP",
        "levels": ["L3", "MP", "MPI"],
        "topics": ["algebre-lineaire", "reduction"],
    },
    {
        "title": r"Maximum de la forme quadratique $2xy + 2yz + 2zx$ sur la sphère unité",
        "statement": (
            r"On pose $q(x, y, z) = 2xy + 2yz + 2zx$ pour $(x, y, z) \in \R^3$."
            "\n\n"
            r"1. Écrire la matrice symétrique $A$ telle que $q(X) = X^{\top} A X$."
            "\n"
            r"2. Déterminer les valeurs propres de $A$ et une base orthonormée de vecteurs propres."
            "\n"
            r"3. Déterminer le maximum et le minimum de $q$ sur la sphère unité de $\R^3$, et les points où ils sont atteints."
        ),
        "hints": [
            r"$A = J - I_3$, où $J$ est la matrice remplie de $1$, dont les valeurs propres sont $3$ et $0$.",
            r"Dans une base orthonormée de vecteurs propres, $q = \lambda_1 x'^2 + \lambda_2 y'^2 + \lambda_3 z'^2$ et la contrainte reste $x'^2 + y'^2 + z'^2 = 1$.",
        ],
        "final_answer": "2",
        "difficulty": 2,
        "primary_level": "PC",
        "levels": SPE,
        "topics": ["algebre-lineaire", "reduction", "espaces-euclidiens"],
    },
    # ------------------------------------------------------------------ espaces euclidiens
    {
        "title": "Matrice de Gram et distance à un sous-espace",
        "statement": (
            r"Soit $E$ un espace préhilbertien réel et $x_1, \dots, x_p \in E$. On note $G(x_1, \dots, x_p)$ la matrice $\left(\langle x_i, x_j \rangle\right)_{1 \leq i, j \leq p}$."
            "\n\n"
            r"1. Montrer que $\det G(x_1, \dots, x_p) \geq 0$, avec égalité si et seulement si la famille $(x_1, \dots, x_p)$ est liée."
            "\n"
            r"2. On suppose la famille libre et on note $F$ le sous-espace qu'elle engendre. Montrer que, pour tout $x \in E$,"
            "\n\n"
            r"$$d(x, F)^2 = \frac{\det G(x_1, \dots, x_p, x)}{\det G(x_1, \dots, x_p)}.$$"
        ),
        "hints": [
            r"Si la famille est libre, écrire les $x_j$ dans une base orthonormée de $F$ : $G = M^{\top} M$ avec $M$ inversible.",
            r"Si elle est liée, une relation entre les $x_j$ donne une relation entre les colonnes de $G$.",
            r"Pour 2, écrire $x = y + z$ avec $y \in F$ et $z \perp F$, remplacer $x$ par $z$ dans la dernière ligne et la dernière colonne par des opérations élémentaires, puis développer.",
        ],
        "difficulty": 3,
        "primary_level": "MP",
        "levels": SPE_MP_PSI,
        "topics": ["algebre-lineaire", "espaces-euclidiens"],
    },
    {
        "title": "Inégalité de Hadamard sur le déterminant",
        "statement": (
            r"Soit $A \in \mathcal{M}_n(\R)$, de colonnes $C_1, \dots, C_n$, et $\|\cdot\|$ la norme euclidienne de $\R^n$."
            "\n\n"
            r"1. On suppose $A$ inversible. Montrer, à l'aide du procédé de Gram-Schmidt, qu'il existe une matrice orthogonale $Q$ et une matrice triangulaire supérieure $R$, de coefficients diagonaux $r_{jj} > 0$, telles que $A = QR$."
            "\n"
            r"2. En déduire que $\displaystyle |\det A| \leq \prod_{j=1}^{n} \|C_j\|$."
            "\n"
            r"3. Quand y a-t-il égalité ?"
        ),
        "hints": [
            r"Orthonormaliser $(C_1, \dots, C_n)$ en $(q_1, \dots, q_n)$ : chaque $C_j$ s'écrit $\displaystyle \sum_{i \leq j} r_{ij} q_i$.",
            r"$|\det A| = |\det Q| \det R = \displaystyle \prod_j r_{jj}$, et $\|C_j\|^2 = \displaystyle \sum_{i \leq j} r_{ij}^2 \geq r_{jj}^2$.",
            r"Le cas où $A$ n'est pas inversible est immédiat.",
        ],
        "difficulty": 3,
        "primary_level": "MP",
        "levels": SPE_MP_PSI + ["L3"],
        "topics": ["algebre-lineaire", "espaces-euclidiens"],
    },
    # ------------------------------------------------------------------ plusieurs variables
    {
        "title": r"La fonction $\frac{xy}{x^2 + y^2}$ : dérivées partielles en 0 mais pas de continuité",
        "statement": (
            r"On pose $f(x, y) = \dfrac{xy}{x^2 + y^2}$ si $(x, y) \neq (0, 0)$, et $f(0, 0) = 0$."
            "\n\n"
            r"1. Montrer que $f$ admet des dérivées partielles en $(0, 0)$ et les calculer."
            "\n"
            r"2. Calculer la limite de $f(t, t)$ quand $t \to 0$. La fonction $f$ est-elle continue en $(0, 0)$ ?"
            "\n"
            r"3. Sur quel ouvert $f$ est-elle de classe $\mathcal{C}^1$ ?"
        ),
        "hints": [
            r"$f(x, 0) = f(0, y) = 0$ pour tous $x, y$.",
            r"Le long de la droite $y = x$, $f$ est constante, égale à $\dfrac{1}{2}$.",
        ],
        "final_answer": "1/2",
        "difficulty": 1,
        "primary_level": "PSI",
        "levels": SPE,
        "topics": ["analyse", "fonctions-plusieurs-variables"],
    },
    {
        "title": "Équation des ondes et changement de variables",
        "statement": (
            r"Soit $c > 0$. On cherche les fonctions $f : \R^2 \to \R$ de classe $\mathcal{C}^2$ telles que"
            "\n\n"
            r"$$\frac{\partial^2 f}{\partial t^2}(x, t) = c^2 \frac{\partial^2 f}{\partial x^2}(x, t) \quad \text{pour tout } (x, t) \in \R^2.$$"
            "\n\n"
            r"1. On pose $g(u, v) = f\left(\dfrac{u + v}{2}, \dfrac{u - v}{2c}\right)$, de sorte que $f(x, t) = g(x + ct, x - ct)$. Montrer que $f$ est solution si et seulement si $\dfrac{\partial^2 g}{\partial u \, \partial v} = 0$."
            "\n"
            r"2. En déduire que les solutions sont les fonctions $(x, t) \mapsto \varphi(x + ct) + \psi(x - ct)$, avec $\varphi, \psi$ de classe $\mathcal{C}^2$ sur $\R$."
        ),
        "hints": [
            r"Par la règle de la chaîne, $\dfrac{\partial^2 f}{\partial x^2} = g_{uu} + 2g_{uv} + g_{vv}$ et $\dfrac{\partial^2 f}{\partial t^2} = c^2 (g_{uu} - 2g_{uv} + g_{vv})$.",
            r"Si $g_{uv} = 0$, alors $g_u$ ne dépend que de $u$ : l'intégrer en $u$.",
        ],
        "difficulty": 2,
        "primary_level": "PC",
        "levels": SPE,
        "topics": ["analyse", "fonctions-plusieurs-variables"],
    },
    # ------------------------------------------------------------------ probabilités discrètes
    {
        "title": "Probabilité qu'une variable de Poisson soit paire",
        "statement": (
            r"Soit $X$ une variable aléatoire suivant la loi de Poisson de paramètre $\lambda > 0$."
            "\n\n"
            r"1. Calculer $P(X \text{ est pair})$ en fonction de $\lambda$."
            "\n"
            r"2. Donner sa valeur pour $\lambda = 1$. Est-elle supérieure ou inférieure à $\dfrac{1}{2}$ ?"
        ),
        "hints": [
            r"$\displaystyle P(X \text{ pair}) = e^{-\lambda} \sum_{k=0}^{+\infty} \frac{\lambda^{2k}}{(2k)!}$.",
            r"Additionner les développements de $e^{\lambda}$ et de $e^{-\lambda}$ : on trouve $\dfrac{1 + e^{-2\lambda}}{2}$.",
        ],
        "final_answer": "(1 + exp(-2))/2",
        "difficulty": 1,
        "primary_level": "PSI",
        "levels": SPE + ["BCPST2", "ECG2", "BL2"],
        "topics": ["probabilites", "variables-aleatoires-discretes"],
    },
    {
        "title": "Minimum de deux variables géométriques indépendantes",
        "statement": (
            r"Soit $X$ et $Y$ deux variables aléatoires indépendantes, de lois géométriques de paramètres $p$ et $q$ dans $]0, 1[$, et $Z = \min(X, Y)$."
            "\n\n"
            r"1. Calculer $P(Z > n)$ pour tout $n \in \N$."
            "\n"
            r"2. En déduire que $Z$ suit une loi géométrique, dont on précisera le paramètre."
            "\n"
            r"3. Pour $p = q = \dfrac{1}{2}$, calculer $E(Z)$."
        ),
        "hints": [
            r"$P(X > n) = (1 - p)^n$, et $\{Z > n\} = \{X > n\} \cap \{Y > n\}$.",
            r"Une variable à valeurs dans $\N^*$ telle que $P(Z > n) = r^n$ suit la loi géométrique de paramètre $1 - r$.",
        ],
        "final_answer": "4/3",
        "difficulty": 2,
        "primary_level": "PSI",
        "levels": SPE + ["BCPST2", "ECG2", "BL2"],
        "topics": ["probabilites", "variables-aleatoires-discretes"],
    },
    {
        "title": "Amincissement d'une loi de Poisson",
        "statement": (
            r"Le nombre $N$ de clients qui entrent dans un magasin dans la journée suit la loi de Poisson de paramètre $\lambda$. Chaque client achète, indépendamment des autres, avec probabilité $p$. On note $S$ le nombre d'acheteurs : sachant $N = n$, $S$ suit la loi binomiale $\mathcal{B}(n, p)$."
            "\n\n"
            r"1. Montrer que $S$ suit la loi de Poisson de paramètre $\lambda p$."
            "\n"
            r"2. Montrer que $S$ et $N - S$ sont indépendantes."
            "\n"
            r"3. Pour $\lambda = 2$ et $p = \dfrac{1}{2}$, calculer la probabilité que personne n'achète."
        ),
        "hints": [
            r"$P(S = k) = \displaystyle \sum_{n \geq k} P(N = n) \binom{n}{k} p^k (1 - p)^{n-k}$ : sortir $\dfrac{(\lambda p)^k}{k!}$ et reconnaître une série exponentielle.",
            r"Pour 2, calculer $P(S = k, N - S = \ell) = P(N = k + \ell) \dbinom{k + \ell}{k} p^k (1 - p)^\ell$ et la factoriser.",
        ],
        "final_answer": "exp(-1)",
        "difficulty": 3,
        "primary_level": "MP",
        "levels": ["L2", "L3", "MP", "MPI", "PSI", "ECG2", "MPSI", "MP2I"],
        "topics": ["probabilites", "variables-aleatoires-discretes"],
    },
    {
        "title": "Loi des événements rares : de la loi binomiale à la loi de Poisson",
        "statement": (
            r"Soit $\lambda > 0$ et, pour tout $n$, $X_n$ une variable aléatoire de loi binomiale $\mathcal{B}(n, p_n)$, où $n p_n \xrightarrow[n \to +\infty]{} \lambda$."
            "\n\n"
            r"Montrer que, pour tout $k \in \N$, $\displaystyle P(X_n = k) \xrightarrow[n \to +\infty]{} e^{-\lambda} \frac{\lambda^k}{k!}$."
        ),
        "hints": [
            r"Écrire $P(X_n = k) = \dfrac{n(n - 1) \cdots (n - k + 1)}{k!} \, p_n^k \, (1 - p_n)^{n-k}$.",
            r"$n(n - 1) \cdots (n - k + 1) \, p_n^k \sim (n p_n)^k \to \lambda^k$, et $(1 - p_n)^{n} = \exp\left(n \ln(1 - p_n)\right) \to e^{-\lambda}$ car $p_n \to 0$.",
        ],
        "difficulty": 2,
        "primary_level": "PSI",
        "levels": SPE + ["BCPST2", "ECG2"],
        "topics": ["probabilites", "theoremes-limites"],
    },
    # ------------------------------------------------------------------ développements asymptotiques
    {
        "title": r"Développement asymptotique des solutions de $\tan x = x$",
        "statement": (
            r"1. Montrer que, pour tout $n \in \N^*$, l'équation $\tan x = x$ a une unique solution $x_n$ dans $\left]n\pi - \dfrac{\pi}{2}, n\pi + \dfrac{\pi}{2}\right[$, et que $x_n \in \left]n\pi, n\pi + \dfrac{\pi}{2}\right[$."
            "\n"
            r"2. Montrer que $x_n = n\pi + \arctan x_n$, puis que $x_n = n\pi + \dfrac{\pi}{2} - \dfrac{1}{n\pi} + o\left(\dfrac{1}{n}\right)$."
            "\n"
            r"3. En déduire la limite de $n\left(x_n - n\pi - \dfrac{\pi}{2}\right)$."
        ),
        "hints": [
            r"Étudier $x \mapsto \tan x - x$ sur l'intervalle : sa dérivée $\tan^2 x$ est positive.",
            r"$x_n - n\pi$ est dans $\left]-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right[$ et sa tangente vaut $x_n$.",
            r"Pour $y > 0$, $\arctan y = \dfrac{\pi}{2} - \arctan \dfrac{1}{y}$, et $x_n \sim n\pi$.",
        ],
        "final_answer": "-1/pi",
        "difficulty": 3,
        "primary_level": "MP",
        "levels": SPE_MP_PSI,
        "topics": ["analyse", "developpements-limites"],
    },
    # ------------------------------------------------------------------ groupes
    {
        "title": r"Morphismes de groupes de $\Z/12\Z$ dans $\Z/18\Z$",
        "statement": (
            r"Soit $n, m \geq 1$."
            "\n\n"
            r"1. Montrer qu'un morphisme de groupes $f : \Z/n\Z \to \Z/m\Z$ est déterminé par $f(\overline{1}) = \overline{a}$, et que $na \equiv 0 \ [m]$."
            "\n"
            r"2. Réciproquement, montrer que tout $\overline{a} \in \Z/m\Z$ tel que $na \equiv 0 \ [m]$ définit un morphisme."
            "\n"
            r"3. Combien y a-t-il de morphismes de groupes de $\Z/12\Z$ dans $\Z/18\Z$ ?"
        ),
        "hints": [
            r"$f(\overline{k}) = k f(\overline{1})$, et $n \overline{1} = \overline{0}$ dans $\Z/n\Z$.",
            r"Pour 2, vérifier que $\overline{k} \mapsto \overline{ka}$ ne dépend pas du représentant $k$ choisi.",
            r"Pour 3, résoudre $12a \equiv 0 \ [18]$, c'est-à-dire $2a \equiv 0 \ [3]$.",
        ],
        "final_answer": "6",
        "difficulty": 2,
        "primary_level": "MP",
        "levels": ["L2", "L3", "MP", "MPI"],
        "topics": ["algebre", "groupes-anneaux"],
    },
    # ------------------------------------------------------------------ séries de Fourier (licence)
    {
        "title": r"Série de Fourier de $|\sin x|$ et somme des $1/(4n^2 - 1)^2$",
        "statement": (
            r"Soit $f : x \mapsto |\sin x|$, fonction $\pi$-périodique, donc aussi $2\pi$-périodique, paire et continue."
            "\n\n"
            r"1. Calculer ses coefficients de Fourier $a_n$, et montrer que, pour tout réel $x$,"
            "\n\n"
            r"$$|\sin x| = \frac{2}{\pi} - \frac{4}{\pi} \sum_{n=1}^{+\infty} \frac{\cos(2nx)}{4n^2 - 1}.$$"
            "\n\n"
            r"2. En déduire $\displaystyle \sum_{n=1}^{+\infty} \frac{1}{4n^2 - 1}$."
            "\n"
            r"3. À l'aide de l'égalité de Parseval, calculer $\displaystyle \sum_{n=1}^{+\infty} \frac{1}{(4n^2 - 1)^2}$."
        ),
        "hints": [
            r"Avec $a_n = \dfrac{2}{\pi} \displaystyle \int_0^\pi \sin x \cos(nx) \, \mathrm{d}x$, linéariser : $a_n = 0$ pour $n$ impair et $a_{2k} = -\dfrac{4}{\pi(4k^2 - 1)}$.",
            r"$f$ est continue et $\mathcal{C}^1$ par morceaux : sa série de Fourier converge vers $f$ en tout point. Prendre $x = 0$.",
            r"Parseval : $\dfrac{1}{2\pi} \displaystyle \int_{-\pi}^{\pi} f^2 = \frac{a_0^2}{4} + \frac{1}{2} \sum_{n \geq 1} a_n^2$, et le membre de gauche vaut $\dfrac{1}{2}$.",
        ],
        "final_answer": "(pi^2 - 8)/16",
        "difficulty": 3,
        "primary_level": "L2",
        "levels": ["L2", "L3"],
        "topics": ["analyse", "series-de-fourier"],
    },
    {
        "title": r"Série de Fourier de $x(\pi - x)$ et somme des $(-1)^k/(2k + 1)^3$",
        "statement": (
            r"Soit $f$ la fonction $2\pi$-périodique et impaire telle que $f(x) = x(\pi - x)$ pour $x \in [0, \pi]$."
            "\n\n"
            r"1. Vérifier que $f$ est continue sur $\R$, puis calculer ses coefficients de Fourier $b_n$."
            "\n"
            r"2. Justifier que la série de Fourier de $f$ converge vers $f$ en tout point."
            "\n"
            r"3. En évaluant en $x = \dfrac{\pi}{2}$, calculer $\displaystyle \sum_{k=0}^{+\infty} \frac{(-1)^k}{(2k + 1)^3}$."
        ),
        "hints": [
            r"Deux intégrations par parties donnent $b_n = \dfrac{2}{\pi} \displaystyle \int_0^\pi x(\pi - x) \sin(nx) \, \mathrm{d}x = \dfrac{4\left(1 - (-1)^n\right)}{\pi n^3}$.",
            r"$f$ est continue et $\mathcal{C}^1$ par morceaux, et même la série des $|b_n|$ converge.",
            r"$\sin\left(\dfrac{(2k + 1)\pi}{2}\right) = (-1)^k$ et $f\left(\dfrac{\pi}{2}\right) = \dfrac{\pi^2}{4}$.",
        ],
        "final_answer": "pi^3/32",
        "difficulty": 2,
        "primary_level": "L2",
        "levels": ["L2", "L3"],
        "topics": ["analyse", "series-de-fourier"],
    },
    {
        "title": r"Série de Fourier de l'exponentielle et somme des $1/(1 + n^2)$",
        "statement": (
            r"Soit $f$ la fonction $2\pi$-périodique telle que $f(x) = e^x$ pour $x \in \, ]-\pi, \pi]$."
            "\n\n"
            r"1. Calculer ses coefficients de Fourier complexes $\displaystyle c_n = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(x) e^{-inx} \, \mathrm{d}x$, $n \in \Z$."
            "\n"
            r"2. Appliquer le théorème de Dirichlet en $x = \pi$ pour en déduire $\displaystyle \sum_{n \in \Z} \frac{1}{1 + n^2} = \frac{\pi \operatorname{ch} \pi}{\operatorname{sh} \pi}$."
            "\n"
            r"3. En déduire la valeur de $\displaystyle \sum_{n=1}^{+\infty} \frac{1}{1 + n^2}$."
        ),
        "hints": [
            r"On trouve $c_n = \dfrac{(-1)^n \operatorname{sh} \pi}{\pi (1 - in)}$.",
            r"En $\pi$, la série de Fourier converge vers la demi-somme des limites à gauche et à droite, $\dfrac{e^{\pi} + e^{-\pi}}{2}$.",
            r"$\dfrac{1}{1 - in} = \dfrac{1 + in}{1 + n^2}$ : les parties imaginaires des termes d'indices $n$ et $-n$ se compensent.",
        ],
        "final_answer": "(pi*(exp(2*pi) + 1)/(exp(2*pi) - 1) - 1)/2",
        "difficulty": 3,
        "primary_level": "L3",
        "levels": ["L2", "L3"],
        "topics": ["analyse", "series-de-fourier"],
    },
]
