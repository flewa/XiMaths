"""Sixième lot : prépa première année (MPSI, MP2I, PCSI, PTSI) et L1.

Des classiques de sup qui manquaient au stock : nombres complexes, développements limités,
suites, continuité et dérivation, polynômes, algèbre linéaire, dénombrement et
probabilités finies. Chaque réponse finale a été recalculée indépendamment (SymPy).
"""

SUP = ["L1", "MPSI", "MP2I", "PCSI", "PTSI"]
# Les énoncés les plus abstraits (ensembles, structures) : sans la PTSI.
SUP_ALG = ["L1", "MPSI", "MP2I", "PCSI"]
SUP_MP = ["L1", "MPSI", "MP2I"]

EXERCISES = [
    # ------------------------------------------------------------------ nombres complexes
    {
        "title": r"Valeur exacte de $\cos(2\pi/5)$ par les racines cinquièmes de l'unité",
        "statement": (
            r"On pose $\omega = e^{2i\pi/5}$."
            "\n\n"
            r"1. Montrer que $1 + \omega + \omega^2 + \omega^3 + \omega^4 = 0$."
            "\n"
            r"2. On pose $a = \omega + \omega^4$ et $b = \omega^2 + \omega^3$. Calculer $a + b$ et $ab$."
            "\n"
            r"3. Exprimer $a$ à l'aide de $\cos \dfrac{2\pi}{5}$, puis en déduire la valeur exacte de $\cos \dfrac{2\pi}{5}$."
        ),
        "hints": [
            r"Pour 1, $\omega^5 = 1$ et $\omega \neq 1$ : c'est une somme géométrique.",
            r"Pour 2, développer $ab$ et utiliser $\omega^5 = 1$ : on trouve $a + b = ab = -1$.",
            r"$a$ et $b$ sont les racines de $X^2 + X - 1$, et $a = 2\cos\dfrac{2\pi}{5} > 0$.",
        ],
        "final_answer": "(sqrt(5) - 1)/4",
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": SUP,
        "topics": ["algebre", "nombres-complexes"],
    },
    {
        "title": r"Solutions de l'équation $z^6 = \overline{z}$",
        "statement": (
            r"Déterminer toutes les solutions dans $\C$ de l'équation $z^6 = \overline{z}$. Combien y en a-t-il ?"
        ),
        "hints": [
            r"Passer au module : $|z|^6 = |z|$, donc $z = 0$ ou $|z| = 1$.",
            r"Si $|z| = 1$, alors $\overline{z} = \dfrac{1}{z}$ et l'équation devient $z^7 = 1$.",
        ],
        "final_answer": "8",
        "difficulty": 1,
        "primary_level": "L1",
        "levels": SUP,
        "topics": ["algebre", "nombres-complexes"],
    },
    {
        "title": r"Somme des $\binom{n}{k} \cos(k\theta)$",
        "statement": (
            r"Pour $n \in \N$ et $\theta \in \R$, on pose $\displaystyle S_n = \sum_{k=0}^{n} \binom{n}{k} \cos(k\theta)$."
            "\n\n"
            r"1. Montrer que $S_n = 2^n \cos^n\left(\dfrac{\theta}{2}\right) \cos\left(\dfrac{n\theta}{2}\right)$."
            "\n"
            r"2. En déduire la valeur de $\displaystyle \sum_{k=0}^{6} \binom{6}{k} \cos\left(\frac{k\pi}{3}\right)$."
        ),
        "hints": [
            r"$S_n$ est la partie réelle de $\displaystyle \sum_{k=0}^{n} \binom{n}{k} e^{ik\theta} = (1 + e^{i\theta})^n$.",
            r"Factoriser par l'angle moitié : $1 + e^{i\theta} = 2\cos\left(\dfrac{\theta}{2}\right) e^{i\theta/2}$.",
        ],
        "final_answer": "-27",
        "difficulty": 2,
        "primary_level": "PCSI",
        "levels": SUP,
        "topics": ["algebre", "nombres-complexes"],
    },
    # ------------------------------------------------------------------ développements limités
    {
        "title": r"Limite de $(\cos x)^{1/x^2}$ en 0",
        "statement": r"Déterminer $\displaystyle \lim_{x \to 0} (\cos x)^{1/x^2}$.",
        "hints": [
            r"Écrire $(\cos x)^{1/x^2} = \exp\left(\dfrac{\ln(\cos x)}{x^2}\right)$ au voisinage de $0$.",
            r"$\cos x = 1 - \dfrac{x^2}{2} + o(x^2)$ et $\ln(1 + u) = u + o(u)$.",
        ],
        "final_answer": "exp(-1/2)",
        "difficulty": 1,
        "primary_level": "PCSI",
        "levels": SUP,
        "topics": ["analyse", "developpements-limites"],
    },
    {
        "title": r"Développement limité de $\arcsin x$ à l'ordre 5",
        "statement": (
            r"1. Donner le développement limité à l'ordre $4$ en $0$ de $x \mapsto \dfrac{1}{\sqrt{1 - x^2}}$."
            "\n"
            r"2. En déduire le développement limité à l'ordre $5$ en $0$ de $\arcsin x$."
            "\n"
            r"3. Quel est le coefficient de $x^5$ ?"
        ),
        "hints": [
            r"$(1 + u)^{-1/2} = 1 - \dfrac{u}{2} + \dfrac{3u^2}{8} + o(u^2)$, avec $u = -x^2$.",
            r"$\arcsin$ est la primitive de $\dfrac{1}{\sqrt{1 - x^2}}$ nulle en $0$ : on intègre le développement terme à terme.",
        ],
        "final_answer": "3/40",
        "difficulty": 1,
        "primary_level": "MPSI",
        "levels": SUP,
        "topics": ["analyse", "developpements-limites"],
    },
    # ------------------------------------------------------------------ suites
    {
        "title": "Le nombre e est irrationnel",
        "statement": (
            r"Pour $n \geq 1$, on pose $\displaystyle u_n = \sum_{k=0}^{n} \frac{1}{k!}$ et $v_n = u_n + \dfrac{1}{n \cdot n!}$."
            "\n\n"
            r"1. Montrer que les suites $(u_n)$ et $(v_n)$ sont adjacentes. On admet que leur limite commune est $e$."
            "\n"
            r"2. On suppose que $e = \dfrac{p}{q}$ avec $p$ et $q$ entiers naturels non nuls. En utilisant $u_q < e < v_q$, aboutir à une contradiction."
        ),
        "hints": [
            r"Calculer $v_{n+1} - v_n$ : on trouve $-\dfrac{1}{n(n+1)(n+1)!} < 0$.",
            r"Les deux suites sont strictement monotones, donc $u_q < e < v_q$.",
            r"Multiplier par $q \cdot q!$ : l'entier $p \cdot q!$ serait strictement compris entre l'entier $q \cdot q! \, u_q$ et cet entier plus $1$.",
        ],
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": SUP,
        "topics": ["analyse", "suites-numeriques"],
    },
    {
        "title": r"Lemme de Cesàro et suite $u_{n+1} = u_n + 1/u_n$",
        "statement": (
            r"1. (Lemme de Cesàro) Soit $(a_n)$ une suite réelle qui converge vers $\ell$. Montrer que"
            r" $\displaystyle \frac{1}{n} \sum_{k=0}^{n-1} a_k \xrightarrow[n \to +\infty]{} \ell$."
            "\n"
            r"2. Soit $(u_n)$ définie par $u_0 = 1$ et $u_{n+1} = u_n + \dfrac{1}{u_n}$. Montrer que $(u_n)$ est croissante et tend vers $+\infty$."
            "\n"
            r"3. Calculer $u_{n+1}^2 - u_n^2$. Quelle est la limite de $\dfrac{u_n^2}{n}$ ? En déduire un équivalent de $u_n$."
        ),
        "hints": [
            r"Pour 1, fixer $\varepsilon > 0$ et un rang $N$ à partir duquel $|a_k - \ell| \leq \varepsilon$, puis couper la somme en $N$.",
            r"Pour 2, si $(u_n)$ convergeait vers un réel $L > 0$, on aurait $L = L + \dfrac{1}{L}$.",
            r"Pour 3, $u_{n+1}^2 - u_n^2 = 2 + \dfrac{1}{u_n^2}$ tend vers $2$ : appliquer Cesàro à cette suite.",
        ],
        "final_answer": "2",
        "difficulty": 3,
        "primary_level": "MPSI",
        "levels": SUP_ALG,
        "topics": ["analyse", "suites-numeriques"],
    },
    {
        "title": "Moyenne arithmético-géométrique de deux réels",
        "statement": (
            r"Soit $0 < b_0 < a_0$. On définit deux suites par"
            "\n\n"
            r"$$a_{n+1} = \frac{a_n + b_n}{2}, \qquad b_{n+1} = \sqrt{a_n b_n}.$$"
            "\n\n"
            r"1. Montrer que, pour tout $n \in \N$, $b_n \leq b_{n+1} \leq a_{n+1} \leq a_n$."
            "\n"
            r"2. Montrer que $a_{n+1} - b_{n+1} \leq \dfrac{a_n - b_n}{2}$, et en déduire que les deux suites sont adjacentes."
            "\n"
            r"3. Montrer que $a_{n+1} - b_{n+1} = \dfrac{\left(\sqrt{a_n} - \sqrt{b_n}\right)^2}{2} \leq \dfrac{(a_n - b_n)^2}{8 b_0}$ : la convergence est très rapide."
        ),
        "hints": [
            r"Pour 1, l'inégalité $\sqrt{ab} \leq \dfrac{a + b}{2}$ vient de $\left(\sqrt{a} - \sqrt{b}\right)^2 \geq 0$.",
            r"Pour 2, $a_{n+1} - b_{n+1} \leq a_{n+1} - b_n$.",
            r"Pour 3, $\left(\sqrt{a_n} - \sqrt{b_n}\right)^2 = \dfrac{(a_n - b_n)^2}{\left(\sqrt{a_n} + \sqrt{b_n}\right)^2}$ et $\left(\sqrt{a_n} + \sqrt{b_n}\right)^2 \geq 4 b_n \geq 4 b_0$.",
        ],
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": SUP,
        "topics": ["analyse", "suites-numeriques"],
    },
    # ------------------------------------------------------------------ continuité, dérivation
    {
        "title": "Une fonction continue et injective sur un intervalle est strictement monotone",
        "statement": (
            r"Soit $I$ un intervalle de $\R$ et $f : I \to \R$ une fonction continue et injective. Montrer que $f$ est strictement monotone."
        ),
        "hints": [
            r"Raisonner par l'absurde : il existe $x < y$ et $x' < y'$ dans $I$ tels que $f(x) < f(y)$ et $f(x') > f(y')$.",
            r"Poser, pour $t \in [0, 1]$, $\varphi(t) = f\big((1 - t)y + ty'\big) - f\big((1 - t)x + tx'\big)$ : $\varphi$ est continue, $\varphi(0) > 0$ et $\varphi(1) < 0$.",
            r"En un zéro $t_0$ de $\varphi$, les deux points $(1 - t_0)x + t_0 x'$ et $(1 - t_0)y + t_0 y'$ sont distincts mais ont la même image.",
        ],
        "difficulty": 3,
        "primary_level": "MPSI",
        "levels": SUP_ALG,
        "topics": ["analyse", "limites-continuite"],
    },
    {
        "title": "Théorème de la corde universelle",
        "statement": (
            r"Soit $f : [0, 1] \to \R$ une fonction continue telle que $f(0) = f(1)$."
            "\n\n"
            r"1. Montrer qu'il existe $x \in \left[0, \dfrac{1}{2}\right]$ tel que $f\left(x + \dfrac{1}{2}\right) = f(x)$."
            "\n"
            r"2. Soit $n \geq 2$ un entier. Montrer qu'il existe $x \in \left[0, 1 - \dfrac{1}{n}\right]$ tel que $f\left(x + \dfrac{1}{n}\right) = f(x)$."
        ),
        "hints": [
            r"Poser $g(x) = f\left(x + \dfrac{1}{n}\right) - f(x)$ sur $\left[0, 1 - \dfrac{1}{n}\right]$.",
            r"$\displaystyle \sum_{k=0}^{n-1} g\left(\frac{k}{n}\right) = f(1) - f(0) = 0$ : les valeurs $g(k/n)$ ne peuvent pas être toutes de même signe strict.",
            "Conclure par le théorème des valeurs intermédiaires.",
        ],
        "difficulty": 2,
        "primary_level": "L1",
        "levels": SUP,
        "topics": ["analyse", "limites-continuite"],
    },
    {
        "title": "Théorème de Darboux : une dérivée vérifie la propriété des valeurs intermédiaires",
        "statement": (
            r"Soit $f : [a, b] \to \R$ dérivable, avec $a < b$."
            "\n\n"
            r"1. On suppose $f'(a) < 0 < f'(b)$. Montrer que $f$ atteint son minimum sur $[a, b]$ en un point de $]a, b[$, et en déduire qu'il existe $c \in \, ]a, b[$ tel que $f'(c) = 0$."
            "\n"
            r"2. En déduire que, pour tout réel $y$ compris entre $f'(a)$ et $f'(b)$, il existe $c \in [a, b]$ tel que $f'(c) = y$."
            "\n"
            r"3. La fonction partie entière est-elle la dérivée d'une fonction dérivable sur $\R$ ?"
        ),
        "hints": [
            r"Pour 1, $f'(a) < 0$ entraîne $f(x) < f(a)$ pour $x > a$ assez proche de $a$ : le minimum n'est pas atteint en $a$. De même en $b$.",
            r"Pour 2, appliquer 1 à $x \mapsto f(x) - yx$.",
            r"Pour 3, une dérivée ne peut pas sauter de $0$ à $1$ sans prendre la valeur $\dfrac{1}{2}$.",
        ],
        "difficulty": 3,
        "primary_level": "MPSI",
        "levels": SUP_ALG,
        "topics": ["analyse", "derivation"],
    },
    {
        "title": r"Si $f'$ tend vers $\ell$ en $+\infty$, alors $f(x)/x$ aussi",
        "statement": (
            r"Soit $f : [0, +\infty[ \, \to \R$ une fonction dérivable telle que $f'(x) \xrightarrow[x \to +\infty]{} \ell$, avec $\ell \in \R$."
            r" Montrer que $\dfrac{f(x)}{x} \xrightarrow[x \to +\infty]{} \ell$."
        ),
        "hints": [
            r"Fixer $\varepsilon > 0$ et $A > 0$ tel que $|f'(t) - \ell| \leq \varepsilon$ pour $t \geq A$.",
            r"L'inégalité des accroissements finis appliquée à $t \mapsto f(t) - \ell t$ sur $[A, x]$ donne $|f(x) - f(A) - \ell(x - A)| \leq \varepsilon (x - A)$.",
            r"Diviser par $x$ et faire tendre $x$ vers $+\infty$, $A$ étant fixé.",
        ],
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": SUP,
        "topics": ["analyse", "derivation"],
    },
    {
        "title": r"Équation $\arctan x + \arctan 2x = \pi/4$",
        "statement": (
            r"1. Montrer que l'équation $\arctan x + \arctan(2x) = \dfrac{\pi}{4}$ a une unique solution réelle, et qu'elle est strictement positive."
            "\n"
            r"2. Déterminer cette solution."
        ),
        "hints": [
            r"$x \mapsto \arctan x + \arctan(2x)$ est continue, strictement croissante, impaire, et tend vers $\pm \pi$ en $\pm\infty$.",
            r"Prendre la tangente des deux membres : $\tan(a + b) = \dfrac{\tan a + \tan b}{1 - \tan a \tan b}$ donne $2x^2 + 3x - 1 = 0$.",
            "Garder la racine positive.",
        ],
        "final_answer": "(sqrt(17) - 3)/4",
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": SUP,
        "topics": ["analyse", "fonctions-usuelles"],
    },
    # ------------------------------------------------------------------ réels, ensembles
    {
        "title": r"$\sqrt{2} + \sqrt{3}$ est irrationnel",
        "statement": (
            r"On pose $a = \sqrt{2} + \sqrt{3}$."
            "\n\n"
            r"1. Calculer $a^2$, puis trouver un polynôme unitaire $P$ de degré $4$, à coefficients entiers, tel que $P(a) = 0$."
            "\n"
            r"2. Montrer qu'une racine rationnelle d'un polynôme unitaire à coefficients entiers est un entier qui divise son coefficient constant."
            "\n"
            r"3. En déduire que $a$ est irrationnel."
        ),
        "hints": [
            r"$a^2 = 5 + 2\sqrt{6}$, donc $(a^2 - 5)^2 = 24$.",
            r"Pour 2, écrire la racine $\dfrac{p}{q}$ sous forme irréductible, multiplier $P\left(\dfrac{p}{q}\right) = 0$ par $q^{n}$ et regarder ce que $q$ divise.",
            r"$P = X^4 - 10X^2 + 1$ : ses seules racines rationnelles possibles sont $1$ et $-1$.",
        ],
        "difficulty": 2,
        "primary_level": "L1",
        "levels": SUP,
        "topics": ["analyse", "nombres-reels"],
    },
    {
        "title": r"Théorème de Cantor : pas de surjection de $E$ sur l'ensemble de ses parties",
        "statement": (
            r"Soit $E$ un ensemble et $f : E \to \mathcal{P}(E)$ une application. On pose $A = \{x \in E : x \notin f(x)\}$."
            "\n\n"
            r"1. Montrer que $A$ n'a pas d'antécédent par $f$."
            "\n"
            r"2. En déduire qu'il n'existe aucune surjection de $E$ sur $\mathcal{P}(E)$."
            "\n"
            r"3. En déduire que $\mathcal{P}(\N)$ n'est pas dénombrable."
        ),
        "hints": [
            r"Si $A = f(a)$, se demander si $a$ appartient à $A$ : les deux réponses mènent à une contradiction.",
            r"Pour 3, une bijection de $\N$ sur $\mathcal{P}(\N)$ serait en particulier une surjection.",
        ],
        "difficulty": 2,
        "primary_level": "L1",
        "levels": SUP_MP + ["L2"],
        "topics": ["algebre", "ensembles-applications"],
    },
    # ------------------------------------------------------------------ dénombrement
    {
        "title": "Parties sans deux entiers consécutifs",
        "statement": (
            r"Pour $n \geq 1$, on note $a_n$ le nombre de parties de $\{1, \dots, n\}$, la partie vide comprise, qui ne contiennent pas deux entiers consécutifs."
            "\n\n"
            r"1. Calculer $a_1$, $a_2$ et $a_3$."
            "\n"
            r"2. Montrer que $a_{n+2} = a_{n+1} + a_n$ pour tout $n \geq 1$."
            "\n"
            r"3. Calculer $a_{10}$."
        ),
        "hints": [
            r"On trouve $a_1 = 2$, $a_2 = 3$ et $a_3 = 5$.",
            r"Pour 2, distinguer les parties de $\{1, \dots, n + 2\}$ qui contiennent $n + 2$ (elles ne contiennent pas $n + 1$) et les autres.",
        ],
        "final_answer": "144",
        "difficulty": 2,
        "primary_level": "MP2I",
        "levels": SUP,
        "topics": ["algebre", "denombrement"],
    },
    {
        "title": "Dérangements : permutations sans point fixe",
        "statement": (
            r"Un dérangement de $\{1, \dots, n\}$ est une permutation sans point fixe. On note $d_n$ le nombre de dérangements de $\{1, \dots, n\}$."
            "\n\n"
            r"1. Pour $i \in \{1, \dots, n\}$, soit $A_i$ l'ensemble des permutations qui fixent $i$. À l'aide de la formule du crible, montrer que"
            "\n\n"
            r"$$d_n = n! \sum_{k=0}^{n} \frac{(-1)^k}{k!}.$$"
            "\n\n"
            r"2. Calculer $d_5$."
            "\n"
            r"3. Déterminer la limite de $\dfrac{d_n}{n!}$, probabilité qu'une permutation tirée au hasard n'ait aucun point fixe."
        ),
        "hints": [
            r"Une intersection de $k$ ensembles $A_i$ distincts contient $(n - k)!$ permutations, et il y a $\dbinom{n}{k}$ telles intersections.",
            r"$d_5 = 120 - 120 + 60 - 20 + 5 - 1$.",
            r"Pour 3, reconnaître une somme partielle de la série de l'exponentielle en $-1$.",
        ],
        "final_answer": "44",
        "difficulty": 3,
        "primary_level": "MPSI",
        "levels": SUP_ALG,
        "topics": ["algebre", "denombrement"],
    },
    {
        "title": "Formule de Vandermonde et somme des carrés des coefficients binomiaux",
        "statement": (
            r"1. Soit $a, b, n$ des entiers naturels. En comptant de deux façons les parties à $n$ éléments d'un ensemble formé de $a$ boules rouges et $b$ boules bleues, montrer que"
            "\n\n"
            r"$$\sum_{k=0}^{n} \binom{a}{k} \binom{b}{n - k} = \binom{a + b}{n}.$$"
            "\n\n"
            r"2. En déduire que $\displaystyle \sum_{k=0}^{n} \binom{n}{k}^2 = \binom{2n}{n}$."
            "\n"
            r"3. Calculer $\displaystyle \sum_{k=0}^{8} \binom{8}{k}^2$."
        ),
        "hints": [
            r"Classer les parties selon leur nombre $k$ de boules rouges.",
            r"Pour 2, prendre $a = b = n$ et utiliser $\dbinom{n}{n - k} = \dbinom{n}{k}$.",
        ],
        "final_answer": "12870",
        "difficulty": 1,
        "primary_level": "MPSI",
        "levels": SUP,
        "topics": ["algebre", "denombrement"],
    },
    # ------------------------------------------------------------------ polynômes
    {
        "title": r"Reste de la division euclidienne de $X^{100}$ par $X^2 - 3X + 2$",
        "statement": (
            r"On note $R = aX + b$ le reste de la division euclidienne de $X^{100}$ par $X^2 - 3X + 2$. Déterminer $a$ et $b$, puis donner la valeur de $a$."
        ),
        "hints": [
            r"Écrire $X^{100} = (X^2 - 3X + 2)Q + aX + b$ et factoriser $X^2 - 3X + 2 = (X - 1)(X - 2)$.",
            r"Évaluer en $1$ et en $2$ : $a + b = 1$ et $2a + b = 2^{100}$.",
        ],
        "final_answer": "2^100 - 1",
        "difficulty": 1,
        "primary_level": "PCSI",
        "levels": SUP,
        "topics": ["algebre", "polynomes"],
    },
    {
        "title": "Polynômes de Tchebychev",
        "statement": (
            r"1. Montrer que, pour tout $n \in \N$, il existe un unique polynôme $T_n \in \R[X]$ tel que $T_n(\cos \theta) = \cos(n\theta)$ pour tout réel $\theta$, et que $T_{n+2} = 2X T_{n+1} - T_n$."
            "\n"
            r"2. Pour $n \geq 1$, déterminer le degré et le coefficient dominant de $T_n$."
            "\n"
            r"3. Déterminer les racines de $T_n$ pour $n \geq 1$, et vérifier qu'elles sont réelles, simples et dans $]-1, 1[$."
            "\n"
            r"4. Quel est le coefficient dominant de $T_{10}$ ?"
        ),
        "hints": [
            r"Pour l'existence, $\cos((n + 2)\theta) + \cos(n\theta) = 2 \cos\theta \cos((n + 1)\theta)$, avec $T_0 = 1$ et $T_1 = X$.",
            r"Pour l'unicité, deux polynômes qui coïncident sur $[-1, 1]$ ont une infinité de racines communes à leur différence.",
            r"Pour 3, $\cos(n\theta) = 0$ pour $\theta = \dfrac{(2k + 1)\pi}{2n}$, $k \in \{0, \dots, n - 1\}$ : cela donne $n$ racines distinctes.",
        ],
        "final_answer": "512",
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": SUP,
        "topics": ["algebre", "polynomes"],
    },
    {
        "title": r"Le polynôme dérivé d'un polynôme scindé sur $\R$ est scindé",
        "statement": (
            r"Soit $P \in \R[X]$ un polynôme de degré $n \geq 2$, scindé sur $\R$. Montrer que $P'$ est scindé sur $\R$."
        ),
        "hints": [
            r"Noter $x_1 < \dots < x_r$ les racines distinctes de $P$ et $m_1, \dots, m_r$ leurs multiplicités, de somme $n$.",
            r"Une racine de $P$ de multiplicité $m \geq 2$ est racine de $P'$ de multiplicité $m - 1$.",
            r"Le théorème de Rolle donne une racine de $P'$ dans chaque intervalle $]x_i, x_{i+1}[$. Compter : $\displaystyle \sum_{i=1}^{r} (m_i - 1) + (r - 1) = n - 1$.",
        ],
        "difficulty": 3,
        "primary_level": "MPSI",
        "levels": SUP_ALG,
        "topics": ["algebre", "polynomes"],
    },
    # ------------------------------------------------------------------ algèbre linéaire
    {
        "title": "Endomorphisme nilpotent d'indice maximal",
        "statement": (
            r"Soit $E$ un espace vectoriel de dimension $n \geq 1$ et $u \in \mathcal{L}(E)$ tel que $u^n = 0$ et $u^{n-1} \neq 0$."
            "\n\n"
            r"1. Soit $x \in E$ tel que $u^{n-1}(x) \neq 0$. Montrer que $\left(x, u(x), \dots, u^{n-1}(x)\right)$ est une base de $E$."
            "\n"
            r"2. Écrire la matrice de $u$ dans cette base."
            "\n"
            r"3. Quel est le rang de $u$ ?"
        ),
        "hints": [
            r"Pour 1, partir d'une relation $\lambda_0 x + \lambda_1 u(x) + \dots + \lambda_{n-1} u^{n-1}(x) = 0$ et lui appliquer $u^{n-1}$ : on obtient $\lambda_0 = 0$. Recommencer avec $u^{n-2}$.",
            r"La famille est libre et a $n$ vecteurs.",
            r"La matrice a des $1$ juste sous la diagonale et des $0$ ailleurs.",
        ],
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": SUP_ALG + ["L2"],
        "topics": ["algebre-lineaire", "applications-lineaires"],
    },
    {
        "title": r"Noyau et image supplémentaires : $\operatorname{Ker} u = \operatorname{Ker} u^2$",
        "statement": (
            r"Soit $E$ un espace vectoriel de dimension finie et $u \in \mathcal{L}(E)$. Montrer que les trois propriétés suivantes sont équivalentes :"
            "\n\n"
            r"- (i) $\operatorname{Ker} u = \operatorname{Ker} u^2$ ;"
            "\n"
            r"- (ii) $\operatorname{Im} u = \operatorname{Im} u^2$ ;"
            "\n"
            r"- (iii) $E = \operatorname{Ker} u \oplus \operatorname{Im} u$."
        ),
        "hints": [
            r"On a toujours $\operatorname{Ker} u \subset \operatorname{Ker} u^2$ et $\operatorname{Im} u^2 \subset \operatorname{Im} u$ ; par le théorème du rang, (i) et (ii) sont équivalentes.",
            r"Pour (i) $\Rightarrow$ (iii), si $x \in \operatorname{Ker} u \cap \operatorname{Im} u$, écrire $x = u(y)$ : alors $y \in \operatorname{Ker} u^2$. Conclure avec les dimensions.",
            r"Pour (iii) $\Rightarrow$ (i), si $u^2(x) = 0$, alors $u(x)$ est dans $\operatorname{Ker} u \cap \operatorname{Im} u$.",
        ],
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": SUP,
        "topics": ["algebre-lineaire", "applications-lineaires"],
    },
    {
        "title": "Inégalité de Sylvester sur le rang d'une composée",
        "statement": (
            r"Soit $E$, $F$, $G$ des espaces vectoriels de dimension finie, $u \in \mathcal{L}(E, F)$ et $v \in \mathcal{L}(F, G)$."
            "\n\n"
            r"1. En appliquant le théorème du rang à la restriction de $v$ à $\operatorname{Im} u$, montrer que"
            r" $\operatorname{rg}(v \circ u) = \operatorname{rg} u - \dim(\operatorname{Ker} v \cap \operatorname{Im} u)$."
            "\n"
            r"2. En déduire que $\operatorname{rg} u + \operatorname{rg} v - \dim F \leq \operatorname{rg}(v \circ u) \leq \min(\operatorname{rg} u, \operatorname{rg} v)$."
        ),
        "hints": [
            r"L'image de la restriction de $v$ à $\operatorname{Im} u$ est $\operatorname{Im}(v \circ u)$, et son noyau est $\operatorname{Ker} v \cap \operatorname{Im} u$.",
            r"Pour 2, $\dim(\operatorname{Ker} v \cap \operatorname{Im} u) \leq \dim \operatorname{Ker} v = \dim F - \operatorname{rg} v$.",
        ],
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": SUP_MP + ["PCSI", "L2"],
        "topics": ["algebre-lineaire", "applications-lineaires"],
    },
    {
        "title": "Déterminant de Vandermonde",
        "statement": (
            r"Soit $x_1, \dots, x_n$ des éléments de $\K$, avec $n \geq 2$, et $V(x_1, \dots, x_n)$ le déterminant de la matrice $\left(x_i^{\,j-1}\right)_{1 \leq i, j \leq n}$."
            "\n\n"
            r"1. Montrer que $\displaystyle V(x_1, \dots, x_n) = \prod_{1 \leq i < j \leq n} (x_j - x_i)$."
            "\n"
            r"2. En déduire une condition nécessaire et suffisante pour que cette matrice soit inversible."
            "\n"
            r"3. Calculer $V(1, 2, 3, 4)$."
        ),
        "hints": [
            r"Si les $x_i$ sont distincts, $P(X) = V(x_1, \dots, x_{n-1}, X)$ est un polynôme de degré au plus $n - 1$ qui s'annule en $x_1, \dots, x_{n-1}$.",
            r"Son coefficient de $X^{n-1}$ est $V(x_1, \dots, x_{n-1})$, en développant selon la dernière ligne. Conclure par récurrence.",
        ],
        "final_answer": "12",
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": SUP + ["L2"],
        "topics": ["algebre-lineaire", "determinants"],
    },
    {
        "title": "Déterminant tridiagonal : 2 sur la diagonale, −1 à côté",
        "statement": (
            r"Pour $n \geq 1$, on note $D_n$ le déterminant de la matrice carrée de taille $n$ dont les coefficients diagonaux valent $2$, ceux juste au-dessus et juste au-dessous de la diagonale valent $-1$, et les autres $0$."
            "\n\n"
            r"1. Calculer $D_1$ et $D_2$."
            "\n"
            r"2. Montrer que $D_{n+2} = 2D_{n+1} - D_n$ pour tout $n \geq 1$."
            "\n"
            r"3. En déduire $D_n$, puis la valeur de $D_{20}$."
        ),
        "hints": [
            r"Développer selon la première ligne, puis développer le second déterminant obtenu selon sa première colonne.",
            r"$D_1 = 2$ et $D_2 = 3$ : la suite $(D_n)$ est arithmétique.",
        ],
        "final_answer": "21",
        "difficulty": 1,
        "primary_level": "PCSI",
        "levels": SUP + ["L2"],
        "topics": ["algebre-lineaire", "determinants"],
    },
    {
        "title": "Les matrices qui commutent avec toutes les autres",
        "statement": (
            r"Soit $n \geq 2$. Déterminer les matrices $A \in \mathcal{M}_n(\K)$ telles que $AM = MA$ pour toute matrice $M \in \mathcal{M}_n(\K)$."
        ),
        "hints": [
            r"Tester l'égalité avec les matrices élémentaires $E_{ij}$, qui ont un seul coefficient non nul, égal à $1$, en position $(i, j)$.",
            r"$A E_{ij}$ n'a de coefficients non nuls que dans la colonne $j$, et $E_{ij} A$ que dans la ligne $i$.",
            r"On trouve que $A$ est diagonale, puis que ses coefficients diagonaux sont égaux.",
        ],
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": SUP_ALG,
        "topics": ["algebre-lineaire", "calcul-matriciel"],
    },
    {
        "title": r"Il n'existe pas de matrices $A$ et $B$ telles que $AB - BA = I_n$",
        "statement": (
            r"1. Montrer que $\operatorname{tr}(AB) = \operatorname{tr}(BA)$ pour toutes matrices $A, B \in \mathcal{M}_n(\R)$."
            "\n"
            r"2. En déduire qu'il n'existe pas de matrices $A, B \in \mathcal{M}_n(\R)$ telles que $AB - BA = I_n$."
            "\n"
            r"3. Sur $\R[X]$, on note $D : P \mapsto P'$ et $M : P \mapsto XP$. Calculer $D \circ M - M \circ D$. Pourquoi cela ne contredit-il pas la question 2 ?"
        ),
        "hints": [
            r"Pour 1, écrire $\displaystyle \operatorname{tr}(AB) = \sum_{i=1}^{n} \sum_{k=1}^{n} a_{ik} b_{ki}$ et échanger les sommes.",
            r"Pour 2, la trace de $I_n$ vaut $n \neq 0$.",
            r"Pour 3, $(XP)' - XP' = P$ : l'argument de la trace ne vaut qu'en dimension finie.",
        ],
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": SUP,
        "topics": ["algebre-lineaire", "calcul-matriciel"],
    },
    # ------------------------------------------------------------------ intégration
    {
        "title": r"Intégrale de $\ln(1 + \tan x)$ sur $[0, \pi/4]$",
        "statement": (
            r"Calculer $\displaystyle I = \int_0^{\pi/4} \ln(1 + \tan x) \, \mathrm{d}x$ à l'aide du changement de variable $x = \dfrac{\pi}{4} - t$."
        ),
        "hints": [
            r"$\tan\left(\dfrac{\pi}{4} - t\right) = \dfrac{1 - \tan t}{1 + \tan t}$.",
            r"On trouve $1 + \tan\left(\dfrac{\pi}{4} - t\right) = \dfrac{2}{1 + \tan t}$, donc $I = \dfrac{\pi}{4} \ln 2 - I$.",
        ],
        "final_answer": "pi*ln(2)/8",
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": SUP,
        "topics": ["analyse", "calcul-integral"],
    },
    {
        "title": r"Limite de $\frac{1}{n} \left( \frac{(2n)!}{n!} \right)^{1/n}$ par une somme de Riemann",
        "statement": (
            r"Pour $n \geq 1$, on pose $u_n = \dfrac{1}{n} \left( \dfrac{(2n)!}{n!} \right)^{1/n}$."
            "\n\n"
            r"1. Écrire $\ln u_n$ comme une somme de Riemann."
            "\n"
            r"2. En déduire la limite de $(u_n)$."
        ),
        "hints": [
            r"$\dfrac{(2n)!}{n!} = \displaystyle \prod_{k=1}^{n} (n + k)$, donc $\ln u_n = \dfrac{1}{n} \displaystyle \sum_{k=1}^{n} \ln\left(1 + \frac{k}{n}\right)$.",
            r"$\displaystyle \int_0^1 \ln(1 + x) \, \mathrm{d}x = 2\ln 2 - 1$.",
        ],
        "final_answer": "4/e",
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": SUP,
        "topics": ["analyse", "calcul-integral"],
    },
    # ------------------------------------------------------------------ équations différentielles
    {
        "title": r"Équation différentielle $(1 + x^2) y' + xy = 1$",
        "statement": (
            r"1. Résoudre sur $\R$ l'équation différentielle $(1 + x^2) y' + xy = 1$."
            "\n"
            r"2. Déterminer la solution telle que $y(0) = 0$, et calculer $y(1)$."
        ),
        "hints": [
            r"Les solutions de l'équation homogène sont les $x \mapsto \dfrac{C}{\sqrt{1 + x^2}}$.",
            r"Par variation de la constante, $C'(x) = \dfrac{1}{\sqrt{1 + x^2}}$, dont une primitive est $\ln\left(x + \sqrt{1 + x^2}\right)$.",
        ],
        "final_answer": "ln(1 + sqrt(2))/sqrt(2)",
        "difficulty": 2,
        "primary_level": "PCSI",
        "levels": SUP,
        "topics": ["analyse", "equations-differentielles"],
    },
    {
        "title": r"Raccordement des solutions de $xy' - 2y = 0$ sur $\R$",
        "statement": (
            r"1. Résoudre l'équation différentielle $xy' - 2y = 0$ sur $]0, +\infty[$, puis sur $]-\infty, 0[$."
            "\n"
            r"2. Déterminer les fonctions $y$ dérivables sur $\R$ qui vérifient $xy'(x) - 2y(x) = 0$ pour tout réel $x$."
            "\n"
            r"3. Quelle est la dimension de l'espace vectoriel de ces solutions ?"
        ),
        "hints": [
            r"Sur chaque intervalle, les solutions sont les $x \mapsto \lambda x^2$, avec une constante $\lambda$ propre à l'intervalle.",
            r"Une fonction égale à $a x^2$ pour $x \geq 0$ et à $b x^2$ pour $x < 0$ est dérivable en $0$, de dérivée nulle, quels que soient $a$ et $b$.",
        ],
        "final_answer": "2",
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": SUP,
        "topics": ["analyse", "equations-differentielles"],
    },
    # ------------------------------------------------------------------ probabilités finies
    {
        "title": "Urne de Pólya : la couleur de la deuxième boule",
        "statement": (
            r"Une urne contient $3$ boules rouges et $5$ boules bleues. On tire une boule, on note sa couleur, puis on la remet dans l'urne avec une boule supplémentaire de la même couleur. On tire alors une deuxième boule."
            "\n\n"
            r"1. Calculer la probabilité que la deuxième boule soit rouge, et la comparer à celle que la première le soit."
            "\n"
            r"2. Sachant que la deuxième boule est rouge, quelle est la probabilité que la première l'ait été ?"
        ),
        "hints": [
            r"Pour 1, appliquer la formule des probabilités totales avec le système complet formé par la couleur de la première boule.",
            r"Pour 2, appliquer la formule de Bayes : $P(R_1 \mid R_2) = \dfrac{P(R_1) P(R_2 \mid R_1)}{P(R_2)}$.",
        ],
        "final_answer": "4/9",
        "difficulty": 1,
        "primary_level": "PCSI",
        "levels": SUP + ["BCPST1", "ECG1", "BL1"],
        "topics": ["probabilites", "probabilites-conditionnelles"],
    },
    {
        "title": "Nombre de points fixes d'une permutation aléatoire",
        "statement": (
            r"Soit $n \geq 2$. On tire au hasard, de façon uniforme, une permutation $\sigma$ de $\{1, \dots, n\}$, et on note $X$ son nombre de points fixes."
            "\n\n"
            r"1. Écrire $X$ comme une somme de variables de Bernoulli, et calculer $E(X)$."
            "\n"
            r"2. Calculer la variance de $X$."
        ),
        "hints": [
            r"$X = \displaystyle \sum_{i=1}^{n} \mathbf{1}_{\{\sigma(i) = i\}}$, et $P(\sigma(i) = i) = \dfrac{1}{n}$.",
            r"Pour $i \neq j$, $P(\sigma(i) = i, \sigma(j) = j) = \dfrac{1}{n(n - 1)}$. Développer $E(X^2)$.",
        ],
        "final_answer": "1",
        "difficulty": 2,
        "primary_level": "MPSI",
        "levels": SUP_ALG,
        "topics": ["probabilites", "variables-aleatoires-discretes"],
    },
]
