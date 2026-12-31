r"""Banque publique de l'épreuve orale de mathématiques du CCINP, filières MP et MPI.

Énoncés de la session 2027 (version du 1er septembre 2026), publiés par le concours sous licence
CC BY-NC-SA 3.0 FR : https://www.concours-commun-inp.fr/fr/epreuves/les-epreuves-orales.html
Ils sont repris tels quels, indications comprises : seules la mise en page et quelques coquilles
changent, et les titres sont les nôtres. Rien n'est ajouté aux énoncés, ni indication ni réponse.
Les corrigés du concours restent sur son site ; ceux de corriges/ccinp.py sont les nôtres. Ce fichier
est sous la même licence.
"""

# Numéro dans la banque, titre, difficulté, chapitres et notions, énoncé.
BANQUE = [
    (1, r"Norme infinie et norme $1$ sur les fonctions continues", 3, ["topologie", "espaces-vectoriels-normes"], r"""
On note $E$ l'espace vectoriel des applications continues sur $[0, 1]$ à valeurs dans $\R$.

On pose : $\forall f \in E$, $\|f\|_\infty = \displaystyle\sup_{t \in [0, 1]} |f(t)|$ et $\|f\|_1 = \displaystyle\int_0^1 |f(t)| \,\mathrm{d}t$.

1. Les normes $\| \cdot \|_\infty$ et $\| \cdot \|_1$ sont-elles équivalentes ? Justifier.
2. Dans cette question, on munit $E$ de la norme $\| \cdot \|_\infty$.
   1. Soit $u : \begin{cases} E \longrightarrow \R \\ f \longmapsto f(0) \end{cases}$ Prouver que $u$ est une application continue sur $E$.
   2. On pose $F = \{f \in E \mid f(0) = 0\}$. Prouver que $F$ est une partie fermée de $E$ pour la norme $\| \cdot \|_\infty$.
3. Dans cette question, on munit $E$ de la norme $\| \cdot \|_1$.

   Soit $c : \begin{cases} [0, 1] \longrightarrow \R \\ x \longmapsto 1 \end{cases}$

   On pose : $\forall n \in \N^*$, $f_n(x) = \begin{cases} nx & \text{si } 0 \leqslant x \leqslant \dfrac{1}{n} \\[1.2ex] 1 & \text{si } \dfrac{1}{n} < x \leqslant 1 \end{cases}$
   1. Soit $n \in \N^*$. Calculer $\|f_n - c\|_1$.
   2. On pose $F = \{f \in E \mid f(0) = 0\}$. On note $\overline{F}$ l'adhérence de $F$. Prouver que $c \in \overline{F}$. $F$ est-elle une partie fermée de $E$ pour la norme $\| \cdot \|_1$ ?
"""),
    (2, r"Développement en série entière de $\frac{3x + 7}{(x + 1)^2}$", 2, ["analyse", "series-entieres"], r"""
On pose $f(x) = \dfrac{3x + 7}{(x + 1)^2}$.

1. Décomposer $f(x)$ en éléments simples.
2. En déduire que $f$ est développable en série entière sur un intervalle du type $]-r, r[$ (où $r > 0$).

   Préciser ce développement en série entière et déterminer, en le justifiant, le domaine de validité $D$ de ce développement en série entière.
3. 1. Soit $\sum a_n x^n$ une série entière de rayon $R > 0$. On pose, pour tout $x \in ]-R, R[$, $g(x) = \displaystyle\sum_{n=0}^{+\infty} a_n x^n$.

      Exprimer, pour tout entier $p$, en le prouvant, $a_p$ en fonction de $g^{(p)}(0)$.
   2. En déduire le développement limité de $f$ à l'ordre $3$ au voisinage de $0$.
"""),
    (3, r"Dérivée $n$-ième de $\frac{e^{2x}}{1 + x}$", 2, ["analyse", "derivation"], r"""
1. On pose $g(x) = e^{2x}$ et $h(x) = \dfrac{1}{1 + x}$.

   Calculer, pour tout entier naturel $k$, la dérivée d'ordre $k$ des fonctions $g$ et $h$ sur leurs ensembles de définition respectifs.
2. On pose $f(x) = \dfrac{e^{2x}}{1 + x}$.

   En utilisant la formule de Leibniz concernant la dérivée $n$-ième d'un produit de fonctions, déterminer, pour tout entier naturel $n$ et pour tout $x \in \R \setminus \{-1\}$, la valeur de $f^{(n)}(x)$.
3. Démontrer, dans le cas général, la formule de Leibniz, utilisée dans la question précédente.
"""),
    (4, r"Limite de la dérivée et dérivabilité en un point", 2, ["analyse", "derivation"], r"""
1. Énoncer le théorème des accroissements finis.
2. Soit $f : [a, b] \longrightarrow \R$ et soit $x_0 \in ]a, b[$. On suppose que $f$ est continue sur $[a, b]$ et que $f$ est dérivable sur $]a, x_0[$ et sur $]x_0, b[$.

   Démontrer que, si $f'$ admet une limite finie en $x_0$, alors $f$ est dérivable en $x_0$ et $f'(x_0) = \displaystyle\lim_{x \to x_0} f'(x)$.
3. Prouver que l'implication : ($f$ est dérivable en $x_0$) $\Longrightarrow$ ($f'$ admet une limite finie en $x_0$) est fausse.

   **Indication** : on pourra considérer la fonction $g$ définie par : $g(x) = x^2 \sin \dfrac{1}{x}$ si $x \neq 0$ et $g(0) = 0$.
"""),
    (5, r"Séries de Bertrand $\sum \frac{1}{n (\ln n)^\alpha}$", 3, ["analyse", "series-numeriques"], r"""
1. On considère la série de terme général $u_n = \dfrac{1}{n (\ln n)^\alpha}$ où $n \geqslant 2$ et $\alpha \in \R$.
   1. **Cas $\alpha \leqslant 0$.** En utilisant une minoration très simple de $u_n$, démontrer que la série diverge.
   2. **Cas $\alpha > 0$.** Étudier la nature de la série.

      **Indication** : on pourra utiliser la fonction $f$ définie par $f(x) = \dfrac{1}{x (\ln x)^\alpha}$.
2. Déterminer la nature de la série $\displaystyle\sum_{n \geqslant 2} \frac{\left( e - \left( 1 + \frac{1}{n} \right)^n \right) e^{\frac{1}{n}}}{\left( \ln(n^2 + n) \right)^2}$.
"""),
    (6, r"Règle de d'Alembert", 2, ["analyse", "series-numeriques"], r"""
Soit $(u_n)_{n \in \N}$ une suite de réels strictement positifs et $l$ un réel positif strictement inférieur à $1$.

1. Démontrer que si $\displaystyle\lim_{n \to +\infty} \frac{u_{n+1}}{u_n} = l$, alors la série $\sum u_n$ converge.

   **Indication** : écrire, judicieusement, la définition de $\displaystyle\lim_{n \to +\infty} \frac{u_{n+1}}{u_n} = l$, puis majorer, pour $n$ assez grand, $u_n$ par le terme général d'une suite géométrique.
2. Quelle est la nature de la série $\displaystyle\sum_{n \geqslant 1} \frac{n!}{n^n}$ ?
"""),
    (7, r"Équivalents et nature d'une série", 3, ["analyse", "series-numeriques"], r"""
1. Soit $(u_n)_{n \in \N}$ et $(v_n)_{n \in \N}$ deux suites réelles telles que $(v_n)_{n \in \N}$ est non nulle à partir d'un certain rang.
   1. Prouver que si $u_n \underset{+\infty}{\sim} v_n$ alors $u_n$ et $v_n$ sont de même signe à partir d'un certain rang.
   2. Dans cette question, on suppose que $(v_n)$ est positive.

      Prouver que : $u_n \underset{+\infty}{\sim} v_n \implies \sum u_n$ et $\sum v_n$ sont de même nature.
2. Étudier la convergence de la série $\displaystyle\sum_{n \geqslant 2} \frac{\left( (-1)^n + i \right) \sin\left( \frac{1}{n} \right) \ln n}{\sqrt{n + 3} - 1}$.

   **Remarque** : $i$ désigne le nombre complexe de carré égal à $-1$.
"""),
    (8, r"Série alternée $\sum \frac{(-1)^n e^{-nx}}{n}$", 3, ["analyse", "series-numeriques", "suites-series-fonctions"], r"""
1. Soit $(u_n)_{n \in \N}$ une suite décroissante positive de limite nulle.
   1. Démontrer que la série $\sum (-1)^k u_k$ est convergente.

      **Indication** : on pourra considérer $(S_{2n})_{n \in \N}$ et $(S_{2n+1})_{n \in \N}$ avec $S_n = \displaystyle\sum_{k=0}^{n} (-1)^k u_k$.
   2. Donner une majoration de la valeur absolue du reste de la série $\sum (-1)^k u_k$.
2. On pose : $\forall n \in \N^*$, $\forall x \in \R$, $f_n(x) = \dfrac{(-1)^n e^{-nx}}{n}$.
   1. Étudier la convergence simple sur $\R$ de la série de fonctions $\displaystyle\sum_{n \geqslant 1} f_n$.
   2. Étudier la convergence uniforme sur $[0, +\infty[$ de la série de fonctions $\displaystyle\sum_{n \geqslant 1} f_n$.
"""),
    (9, r"Convergence de $\frac{n + 2}{n + 1} e^{-nx^2} \cos(\sqrt{n} x)$", 2, ["analyse", "suites-series-fonctions"], r"""
1. Soit $X$ un ensemble, $(g_n)$ une suite de fonctions de $X$ dans $\C$ et $g$ une fonction de $X$ dans $\C$.

   Donner la définition de la convergence uniforme sur $X$ de la suite de fonctions $(g_n)$ vers la fonction $g$.
2. On pose $f_n(x) = \dfrac{n + 2}{n + 1} e^{-nx^2} \cos\left( \sqrt{n} x \right)$.
   1. Étudier la convergence simple de la suite de fonctions $(f_n)$.
   2. La suite de fonctions $(f_n)$ converge-t-elle uniformément sur $[0, +\infty[$ ?
   3. Soit $a > 0$. La suite de fonctions $(f_n)$ converge-t-elle uniformément sur $[a, +\infty[$ ?
   4. La suite de fonctions $(f_n)$ converge-t-elle uniformément sur $]0, +\infty[$ ?
"""),
    (10, r"Limite de $\int_0^1 (x^2 + 1) \frac{n e^x + x e^{-x}}{n + x} \, \mathrm{d}x$", 2, ["analyse", "suites-series-fonctions"], r"""
On pose $f_n(x) = \left( x^2 + 1 \right) \dfrac{n e^x + x e^{-x}}{n + x}$.

1. Démontrer que la suite de fonctions $(f_n)$ converge uniformément sur $[0, 1]$.
2. Calculer

   $$\lim_{n \to +\infty} \int_0^1 \left( x^2 + 1 \right) \frac{n e^x + x e^{-x}}{n + x} \,\mathrm{d}x.$$
"""),
    (11, r"Convergence uniforme de $\frac{\sin(nx)}{1 + n^2 x^2}$", 2, ["analyse", "suites-series-fonctions"], r"""
1. Soit $X$ une partie de $\R$, $(f_n)$ une suite de fonctions de $X$ dans $\R$ convergeant simplement vers une fonction $f$.

   On suppose qu'il existe une suite $(x_n)_{n \in \N}$ d'éléments de $X$ telle que la suite $\left( f_n(x_n) - f(x_n) \right)_{n \in \N}$ ne tende pas vers $0$.

   Démontrer que la suite de fonctions $(f_n)$ ne converge pas uniformément vers $f$ sur $X$.
2. Pour tout $x \in \R$, on pose $f_n(x) = \dfrac{\sin(nx)}{1 + n^2 x^2}$.
   1. Étudier la convergence simple de la suite $(f_n)$.
   2. Étudier la convergence uniforme de la suite $(f_n)$ sur $[a, +\infty[$ (avec $a > 0$), puis sur $]0, +\infty[$.
"""),
    (12, r"Continuité d'une limite uniforme", 2, ["analyse", "suites-series-fonctions"], r"""
1. Soit $(f_n)$ une suite de fonctions de $[a, b]$ dans $\R$.

   On suppose que la suite de fonctions $(f_n)$ converge uniformément sur $[a, b]$ vers une fonction $f$, et que, pour tout $n \in \N$, $f_n$ est continue en $x_0$, avec $x_0 \in [a, b]$.

   Démontrer que $f$ est continue en $x_0$.
2. On pose : $\forall n \in \N^*$, $\forall x \in [0, 1]$, $g_n(x) = x^n$.

   La suite de fonctions $(g_n)_{n \in \N^*}$ converge-t-elle uniformément sur $[0, 1]$ ?
"""),
    (13, r"Parties compactes et sphère unité de $\R[X]$", 3, ["topologie", "espaces-vectoriels-normes", "espaces-metriques"], r"""
1. Rappeler, oralement, la définition, par les suites de vecteurs, d'une partie compacte d'un espace vectoriel normé.
2. Démontrer qu'une partie compacte d'un espace vectoriel normé est une partie fermée de cet espace.
3. Démontrer qu'une partie compacte d'un espace vectoriel normé est une partie bornée de cet espace.

   **Indication** : on pourra raisonner par l'absurde.
4. On se place sur $E = \R[X]$ muni de la norme $\| \cdot \|_1$ définie pour tout polynôme $P = a_0 + a_1 X + \dots + a_n X^n$ de $E$ par : $\|P\|_1 = \displaystyle\sum_{i=0}^{n} |a_i|$.
   1. Justifier que $S(0, 1) = \{P \in \R[X] \mid \|P\|_1 = 1\}$ est une partie fermée et bornée de $E$.
   2. Calculer $\|X^n - X^m\|_1$ pour $m$ et $n$ entiers naturels distincts. $S(0, 1)$ est-elle une partie compacte de $E$ ? Justifier.
"""),
    (14, r"Intégrale d'une limite uniforme et somme de $\sum \frac{1}{n 2^n}$", 2, ["analyse", "suites-series-fonctions"], r"""
Soit $a$ et $b$ deux réels donnés avec $a < b$. Soit $(f_n)$ une suite de fonctions continues sur $[a, b]$, à valeurs réelles.

1. On suppose que la suite $(f_n)$ converge uniformément sur $[a, b]$ vers $f$.

   Prouver que la suite $\left( \displaystyle\int_a^b f_n(x) \,\mathrm{d}x \right)_{n \in \N}$ converge vers $\displaystyle\int_a^b f(x) \,\mathrm{d}x$.
2. On suppose que la série $\sum f_n$ converge uniformément sur $[a, b]$.

   Prouver, **en utilisant la question 1**, que $\displaystyle\int_a^b \left( \sum_{n=0}^{+\infty} f_n(x) \right) \mathrm{d}x = \sum_{n=0}^{+\infty} \int_a^b f_n(x) \,\mathrm{d}x$.
3. Démontrer que $\displaystyle\int_0^{\frac{1}{2}} \left( \sum_{n=0}^{+\infty} x^n \right) \mathrm{d}x = \sum_{n=1}^{+\infty} \frac{1}{n 2^n}$.

   En déduire la valeur de $\displaystyle\sum_{n=1}^{+\infty} \frac{1}{n 2^n}$.
"""),
    (15, r"Convergence normale et convergence uniforme", 2, ["analyse", "suites-series-fonctions"], r"""
Soit $X$ une partie de $\R$ ou $\C$.

1. Soit $\sum f_n$ une série de fonctions définies sur $X$ à valeurs dans $\R$ ou $\C$.

   Rappeler la définition de la convergence normale de $\sum f_n$ sur $X$, puis celle de la convergence uniforme de $\sum f_n$ sur $X$.
2. Démontrer que toute série de fonctions, à valeurs dans $\R$ ou $\C$, normalement convergente sur $X$ est uniformément convergente sur $X$.
3. La série de fonctions $\displaystyle\sum \frac{n^2}{n!} z^n$ est-elle uniformément convergente sur le disque fermé de centre $0$ et de rayon $R \in \R_+^*$ ?
"""),
    (16, r"Somme des $\ln\left( 1 + \frac{x}{n} \right) - \frac{x}{n}$", 3, ["analyse", "suites-series-fonctions"], r"""
On considère la série de fonctions de terme général $u_n$ définie par :

$$\forall n \in \N^*, \ \forall x \in [0, 1], \quad u_n(x) = \ln\left( 1 + \frac{x}{n} \right) - \frac{x}{n}.$$

On pose, lorsque la série converge, $S(x) = \displaystyle\sum_{n=1}^{+\infty} \left[ \ln\left( 1 + \frac{x}{n} \right) - \frac{x}{n} \right]$.

1. Démontrer que $S$ est définie sur $[0, 1]$.
2. On définit une suite $(u_n)_{n \geqslant 1}$ par $u_n = \ln(n + 1) - \displaystyle\sum_{k=1}^{n} \frac{1}{k}$.
   1. En utilisant $S(1)$, démontrer que la suite $(u_n)_{n \geqslant 1}$ est convergente.
   2. En déduire un équivalent simple de $\displaystyle\sum_{k=1}^{n} \frac{1}{k}$ lorsque $n \to +\infty$.
3. Démontrer que $S$ est de classe $\mathcal{C}^1$ sur $[0, 1]$ et calculer $S'(1)$.
"""),
    (17, r"Convergence de $\sum n x^2 e^{-x \sqrt{n}}$", 3, ["analyse", "suites-series-fonctions"], r"""
Soit $A \subset \C$ et $(f_n)$ une suite de fonctions de $A$ dans $\C$.

1. Démontrer l'implication :

   (la série de fonctions $\sum f_n$ converge uniformément sur $A$) $\Longrightarrow$ (la suite de fonctions $(f_n)$ converge uniformément vers $0$ sur $A$).
2. On pose : $\forall n \in \N$, $\forall x \in [0, +\infty[$, $f_n(x) = n x^2 e^{-x \sqrt{n}}$.

   Prouver que $\sum f_n$ converge simplement sur $[0, +\infty[$.

   $\sum f_n$ converge-t-elle uniformément sur $[0, +\infty[$ ? Justifier.
"""),
    (18, r"Série de fonctions $\sum \frac{(-1)^n x^n}{n}$", 3, ["analyse", "suites-series-fonctions"], r"""
On pose : $\forall n \in \N^*$, $\forall x \in \R$, $u_n(x) = \dfrac{(-1)^n x^n}{n}$.

On considère la série de fonctions $\displaystyle\sum_{n \geqslant 1} u_n$.

1. Étudier la convergence simple de cette série.

   On note $D$ l'ensemble des $x$ où cette série converge et $S(x)$ la somme de cette série pour $x \in D$.
2. 1. La fonction $S$ est-elle continue sur $D$ ?
   2. Étudier la convergence normale, puis la convergence uniforme de cette série sur $D$.
   3. Étudier la convergence uniforme de cette série sur $[0, 1]$.
"""),
    (19, r"Développement en série entière de $\frac{1}{(1 - z)^2}$", 2, ["analyse", "series-entieres"], r"""
1. 1. Justifier, à l'aide du théorème de dérivation d'une série de fonctions, que la somme d'une série entière de la variable réelle est dérivable sur son intervalle ouvert de convergence.

      **Remarque** : on pourra utiliser, sans le démontrer, que la série $\sum a_n x^n$ et la série $\sum n a_n x^n$ ont même rayon de convergence.
   2. En déduire le développement en série entière à l'origine, de la fonction de la variable réelle : $x \longmapsto \dfrac{1}{(1 - x)^2}$.
2. 1. Donner le développement en série entière à l'origine de la fonction de la variable complexe : $z \longmapsto \dfrac{1}{1 - z}$.
   2. Rappeler les résultats sur le produit de Cauchy de deux séries entières.
   3. En déduire le développement en série entière à l'origine, de la fonction de la variable complexe : $z \longmapsto \dfrac{1}{(1 - z)^2}$.
"""),
    (20, r"Trois rayons de convergence", 2, ["analyse", "series-entieres"], r"""
1. Donner la définition du rayon de convergence d'une série entière de la variable complexe.
2. Déterminer le rayon de convergence de chacune des séries entières suivantes :
   1. $\displaystyle\sum \frac{(n!)^2}{(2n)!} z^{2n+1}$.
   2. $\displaystyle\sum n^{(-1)^n} z^n$.
   3. $\displaystyle\sum \cos(n) z^n$.
"""),
    (21, r"Rayon de convergence quand $(a_n)$ est bornée et $\sum a_n$ diverge", 2, ["analyse", "series-entieres"], r"""
1. Donner la définition du rayon de convergence d'une série entière de la variable complexe.
2. Soit $(a_n)_{n \in \N}$ une suite bornée telle que la série $\sum a_n$ diverge.

   Quel est le rayon de convergence de la série entière $\sum a_n z^n$ ? Justifier.
3. Quel est le rayon de convergence de la série entière suivante ?

   $$\sum_{n \geqslant 1} \left( \sqrt{n} \right)^{(-1)^n} \ln\left( 1 + \frac{1}{\sqrt{n}} \right) z^n$$
"""),
    (22, r"Développement en série entière de $\ln(1 + x) + \ln(1 - 2x)$", 3, ["analyse", "series-entieres"], r"""
1. Que peut-on dire du rayon de convergence de la somme de deux séries entières ? Le démontrer.
2. Développer en série entière au voisinage de $0$, en précisant le rayon de convergence, la fonction $f : x \longmapsto \ln(1 + x) + \ln(1 - 2x)$.

   La série obtenue converge-t-elle pour $x = \dfrac{1}{4}$ ? $x = \dfrac{1}{2}$ ? $x = -\dfrac{1}{2}$ ?

   En cas de convergence, la somme de cette série est-elle continue en ces points ?
"""),
    (23, r"Dérivation d'une série entière", 3, ["analyse", "series-entieres"], r"""
Soit $(a_n)_{n \in \N}$ une suite complexe telle que la suite $\left( \dfrac{|a_{n+1}|}{|a_n|} \right)_{n \in \N}$ admet une limite.

1. Démontrer que les séries entières $\sum a_n x^n$ et $\sum (n + 1) a_{n+1} x^n$ ont le même rayon de convergence. On le note $R$.
2. Démontrer que la fonction $x \longmapsto \displaystyle\sum_{n=0}^{+\infty} a_n x^n$ est de classe $\mathcal{C}^1$ sur l'intervalle $]-R, R[$.
"""),
    (24, r"Somme de $\sum \frac{x^n}{(2n)!}$", 2, ["analyse", "series-entieres"], r"""
1. Déterminer le rayon de convergence de la série entière $\displaystyle\sum \frac{x^n}{(2n)!}$.

   On pose $S(x) = \displaystyle\sum_{n=0}^{+\infty} \frac{x^n}{(2n)!}$.
2. Rappeler, sans démonstration, le développement en série entière en $0$ de la fonction $x \mapsto \operatorname{ch}(x)$ et préciser le rayon de convergence.
3. 1. Déterminer $S(x)$.
   2. On considère la fonction $f$ définie sur $\R$ par :

      $$f(0) = 1, \quad f(x) = \operatorname{ch} \sqrt{x} \ \text{ si } x > 0, \quad f(x) = \cos \sqrt{-x} \ \text{ si } x < 0.$$

      Démontrer que $f$ est de classe $\mathcal{C}^\infty$ sur $\R$.
"""),
    (25, r"Limite de $\int_0^{+\infty} \frac{\mathrm{d}t}{1 + t^2 + t^n e^{-t}}$", 3, ["analyse", "integrales-generalisees"], r"""
1. Démontrer que, pour tout entier naturel $n$, la fonction $t \longmapsto \dfrac{1}{1 + t^2 + t^n e^{-t}}$ est intégrable sur $[0, +\infty[$.
2. Pour tout $n \in \N$, on pose $u_n = \displaystyle\int_0^{+\infty} \frac{\mathrm{d}t}{1 + t^2 + t^n e^{-t}}$. Calculer $\displaystyle\lim_{n \to +\infty} u_n$.
"""),
    (26, r"Suite des intégrales $\int_0^{+\infty} \frac{\mathrm{d}t}{(1 + t^2)^n}$", 3, ["analyse", "integrales-generalisees"], r"""
Pour tout entier $n \geqslant 1$, on pose $I_n = \displaystyle\int_0^{+\infty} \frac{1}{(1 + t^2)^n} \,\mathrm{d}t$.

1. Justifier que $I_n$ est bien définie.
2. 1. Étudier la monotonie de la suite $(I_n)_{n \in \N^*}$.
   2. Déterminer la limite de la suite $(I_n)_{n \in \N^*}$.
3. La série $\displaystyle\sum_{n \geqslant 1} (-1)^n I_n$ est-elle convergente ?
"""),
    (27, r"Suite de fonctions $\frac{e^{-x}}{1 + n^2 x^2}$", 2, ["analyse", "suites-series-fonctions"], r"""
Pour tout $n \in \N^*$, on pose $f_n(x) = \dfrac{e^{-x}}{1 + n^2 x^2}$ et $u_n = \displaystyle\int_0^1 f_n(x) \,\mathrm{d}x$.

1. Étudier la convergence simple de la suite de fonctions $(f_n)$ sur $[0, 1]$.
2. Soit $a \in ]0, 1[$. La suite de fonctions $(f_n)$ converge-t-elle uniformément sur $[a, 1]$ ?
3. La suite de fonctions $(f_n)$ converge-t-elle uniformément sur $[0, 1]$ ?
4. Trouver la limite de la suite $(u_n)_{n \in \N^*}$.
"""),
    (28, r"Deux études d'intégrabilité", 2, ["analyse", "integrales-generalisees"], r"""
*N.B. : les deux questions sont indépendantes.*

1. La fonction $x \longmapsto \dfrac{e^{-x}}{\sqrt{x^2 - 4}}$ est-elle intégrable sur $]2, +\infty[$ ?
2. Soit $a$ un réel strictement positif.

   La fonction $x \longmapsto \dfrac{\ln x}{\sqrt{1 + x^{2a}}}$ est-elle intégrable sur $]0, +\infty[$ ?
"""),
    (29, r"Fonction $\Gamma$ : définition et dérivée", 3, ["analyse", "integrales-a-parametre"], r"""
On pose : $\forall x \in ]0, +\infty[$, $\forall t \in ]0, +\infty[$, $f(x, t) = e^{-t} t^{x-1}$.

1. Démontrer que : $\forall x \in ]0, +\infty[$, la fonction $t \mapsto f(x, t)$ est intégrable sur $]0, +\infty[$.

   On pose alors : $\forall x \in ]0, +\infty[$, $\Gamma(x) = \displaystyle\int_0^{+\infty} e^{-t} t^{x-1} \,\mathrm{d}t$.
2. Pour tout $x \in ]0, +\infty[$, exprimer $\Gamma(x + 1)$ en fonction de $\Gamma(x)$.
3. Démontrer que $\Gamma$ est de classe $\mathcal{C}^1$ sur $]0, +\infty[$ et exprimer $\Gamma'(x)$ sous forme d'intégrale.
"""),
    (30, r"Fonction $x \mapsto \int_0^{+\infty} e^{-t^2} \cos(xt) \, \mathrm{d}t$", 3, ["analyse", "integrales-a-parametre"], r"""
1. Énoncer le théorème de dérivation sous le signe intégrale.
2. Démontrer que la fonction $f : x \longmapsto \displaystyle\int_0^{+\infty} e^{-t^2} \cos(xt) \,\mathrm{d}t$ est de classe $\mathcal{C}^1$ sur $\R$.
3. 1. Trouver une équation différentielle linéaire $(E)$ d'ordre $1$ dont $f$ est solution.
   2. Résoudre $(E)$.
"""),
    (31, r"Équation différentielle $y'' + y = \cos^3 x$", 2, ["analyse", "equations-differentielles"], r"""
1. Déterminer une primitive de $x \longmapsto \cos^4 x$.
2. Résoudre sur $\R$ l'équation différentielle : $y'' + y = \cos^3 x$ en utilisant la méthode de variation des constantes.
"""),
    (32, r"Équation différentielle $x(x - 1)y'' + 3xy' + y = 0$", 3, ["analyse", "equations-differentielles", "series-entieres"], r"""
Soit l'équation différentielle : $x(x - 1)y'' + 3xy' + y = 0$.

1. Trouver les solutions de cette équation différentielle développables en série entière sur un intervalle $]-r, r[$ de $\R$, avec $r > 0$.

   Déterminer la somme des séries entières obtenues.
2. Est-ce que toutes les solutions de $x(x - 1)y'' + 3xy' + y = 0$ sur $]0, 1[$ sont les restrictions d'une fonction développable en série entière sur $]-1, 1[$ ?
"""),
    (33, r"Étude de $\frac{xy}{\sqrt{x^2 + y^2}}$ en l'origine", 2, ["analyse", "fonctions-plusieurs-variables"], r"""
On pose : $\forall (x, y) \in \R^2 \setminus \{(0, 0)\}$, $f(x, y) = \dfrac{xy}{\sqrt{x^2 + y^2}}$ et $f(0, 0) = 0$.

1. Démontrer que $f$ est continue sur $\R^2$.
2. Démontrer que $f$ admet des dérivées partielles en tout point de $\R^2$.
3. $f$ est-elle de classe $\mathcal{C}^1$ sur $\R^2$ ? Justifier.
"""),
    (34, r"Points adhérents, adhérence d'un sous-espace et d'un produit", 2, ["topologie", "espaces-vectoriels-normes"], r"""
Soit $A$ une partie non vide d'un $\R$-espace vectoriel normé $E$.

1. Rappeler la définition d'un point adhérent à $A$, en termes de voisinages ou de boules.
2. Démontrer que : $x \in \overline{A} \iff \exists (x_n)_{n \in \N}$ telle que, $\forall n \in \N$, $x_n \in A$ et $\displaystyle\lim_{n \to +\infty} x_n = x$.
3. Démontrer que, si $A$ est un sous-espace vectoriel de $E$, alors $\overline{A}$ est un sous-espace vectoriel de $E$.
4. Soit $B$ une autre partie non vide de $E$. Montrer que $\overline{A \times B} = \overline{A} \times \overline{B}$.
"""),
    (35, r"Caractérisation séquentielle de la continuité", 2, ["topologie", "espaces-vectoriels-normes"], r"""
$E$ et $F$ désignent deux espaces vectoriels normés. On note $\| \cdot \|_E$ (respectivement $\| \cdot \|_F$) la norme sur $E$ (respectivement sur $F$).

1. Soient $f$ une application de $E$ dans $F$ et $a$ un point de $E$. On considère les propositions suivantes :

   **P1.** $f$ est continue en $a$.

   **P2.** Pour toute suite $(x_n)_{n \in \N}$ d'éléments de $E$ telle que $\displaystyle\lim_{n \to +\infty} x_n = a$, alors $\displaystyle\lim_{n \to +\infty} f(x_n) = f(a)$.

   Prouver que les propositions P1 et P2 sont équivalentes.
2. Soit $A$ une partie dense dans $E$, et soient $f$ et $g$ deux applications continues de $E$ dans $F$.

   Démontrer que si, pour tout $x \in A$, $f(x) = g(x)$, alors $f = g$.
"""),
    (36, r"Continuité des applications linéaires", 2, ["topologie", "espaces-vectoriels-normes"], r"""
Soient $E$ et $F$ deux espaces vectoriels normés sur le corps $\R$. On note $\| \cdot \|_E$ (respectivement $\| \cdot \|_F$) la norme sur $E$ (respectivement sur $F$).

1. Démontrer que si $f$ est une application linéaire de $E$ dans $F$, alors les propriétés suivantes sont deux à deux équivalentes :

   **P1.** $f$ est continue sur $E$.

   **P2.** $f$ est continue en $0_E$.

   **P3.** $\exists k > 0$ tel que : $\forall x \in E$, $\|f(x)\|_F \leqslant k \|x\|_E$.
2. Soit $E$ l'espace vectoriel des applications continues de $[0, 1]$ dans $\R$ muni de la norme définie par : $\|f\|_\infty = \displaystyle\sup_{x \in [0, 1]} |f(x)|$. On considère l'application $\varphi$ de $E$ dans $\R$ définie par : $\varphi(f) = \displaystyle\int_0^1 f(t) \,\mathrm{d}t$.

   Démontrer que $\varphi$ est linéaire et continue.
"""),
    (37, r"Ouverts pour les normes $N_1$ et $N_\infty$", 2, ["topologie", "espaces-vectoriels-normes"], r"""
On note $E$ l'espace vectoriel des applications continues de $[0, 1]$ dans $\R$.

On pose : $\forall f \in E$, $N_\infty(f) = \displaystyle\sup_{x \in [0, 1]} |f(x)|$ et $N_1(f) = \displaystyle\int_0^1 |f(t)| \,\mathrm{d}t$.

1. 1. Démontrer que $N_\infty$ et $N_1$ sont deux normes sur $E$.
   2. Démontrer qu'il existe $k > 0$ tel que, pour tout $f$ de $E$, $N_1(f) \leqslant k N_\infty(f)$.
   3. Démontrer que tout ouvert pour la norme $N_1$ est un ouvert pour la norme $N_\infty$.
2. Démontrer que les normes $N_1$ et $N_\infty$ ne sont pas équivalentes.
"""),
    (38, r"Calcul de deux normes subordonnées", 3, ["topologie", "espaces-vectoriels-normes"], r"""
1. Soit $n \in \N^*$. Soit $(a_1, a_2, \dots, a_n) \in \R^n$ un $n$-uplet **non nul, fixé**.

   Soit

   $$u : \begin{cases} \R^n \longrightarrow \R \\ (x_1, x_2, \dots, x_n) \longmapsto \displaystyle\sum_{i=1}^{n} a_i x_i \end{cases}$$
   1. Justifier que $u$ est continue quel que soit le choix de la norme sur $\R^n$.
   2. On munit $\R^n$ de $\| \cdot \|_2$ où $\forall x = (x_1, x_2, \dots, x_n) \in \R^n$, $\|x\|_2 = \sqrt{\displaystyle\sum_{k=1}^{n} x_k^2}$.

      Calculer $|||u|||$.
2. On se place sur $E = \mathcal{C}([0, 1], \R)$, muni de la norme $\| \cdot \|_1$ définie par : $\forall f \in E$, $\|f\|_1 = \displaystyle\int_0^1 |f(t)| \,\mathrm{d}t$.

   Soit $u : \begin{cases} E \longrightarrow E \\ f \longmapsto u(f) = g \end{cases}$ avec $\forall x \in [0, 1]$, $g(x) = \displaystyle\int_0^x f(t) \,\mathrm{d}t$.

   On admet que $u$ est un endomorphisme de $E$. Prouver que $u$ est continue et calculer $|||u|||$.

   **Indication** : considérer, pour tout entier $n$ non nul, la fonction $f_n$ définie par $f_n(t) = n e^{-nt}$.

**Remarque** : les questions 1 et 2 sont indépendantes.
"""),
    (39, r"Espace $l^2$ des suites de carré sommable", 3, ["topologie", "espaces-vectoriels-normes", "espaces-euclidiens"], r"""
On note $l^2$ l'ensemble des suites $x = (x_n)_{n \in \N}$ de nombres réels telles que la série $\sum x_n^2$ converge.

1. 1. Démontrer que, pour $x = (x_n)_{n \in \N} \in l^2$ et $y = (y_n)_{n \in \N} \in l^2$, la série $\sum x_n y_n$ converge.

      On pose alors $(x | y) = \displaystyle\sum_{n=0}^{+\infty} x_n y_n$.
   2. Démontrer que $l^2$ est un sous-espace vectoriel de l'espace vectoriel des suites de nombres réels.

   Dans la suite de l'exercice, on admet que $( \ | \ )$ est un produit scalaire dans $l^2$. On suppose que $l^2$ est muni de ce produit scalaire et de la norme euclidienne associée, notée $\| \cdot \|$.
2. Soit $p \in \N$. Pour tout $x = (x_n) \in l^2$, on pose $\varphi(x) = x_p$.

   Démontrer que $\varphi$ est une application linéaire et continue de $l^2$ dans $\R$.
3. On considère l'ensemble $F$ des suites réelles presque nulles, c'est-à-dire l'ensemble des suites réelles dont tous les termes sont nuls sauf peut-être un nombre fini de termes.

   Déterminer $F^\perp$ (au sens de $( \ | \ )$). Comparer $F$ et $\left( F^\perp \right)^\perp$.
"""),
    (40, r"Série des puissances dans une algèbre normée", 3, ["topologie", "espaces-vectoriels-normes"], r"""
Soit $A$ une algèbre de dimension finie admettant $e$ pour élément unité et munie d'une norme notée $\| \cdot \|$.

On suppose que : $\forall (u, v) \in A^2$, $\|u . v\| \leqslant \|u\| . \|v\|$.

1. Soit $u$ un élément de $A$ tel que $\|u\| < 1$.
   1. Démontrer que la série $\sum u^n$ est convergente.
   2. Démontrer que $(e - u)$ est inversible et que $(e - u)^{-1} = \displaystyle\sum_{n=0}^{+\infty} u^n$.
2. Démontrer que, pour tout $u \in A$, la série $\displaystyle\sum \frac{u^n}{n!}$ converge.
"""),
    (41, r"Extremums de $4x^2 + 12xy - y^2$ sur un cercle", 3, ["analyse", "fonctions-plusieurs-variables"], r"""
Soit $f$ l'application de $\R^2$ dans $\R$ définie par $f : (x, y) \mapsto 4x^2 + 12xy - y^2$.

Soit $C = \{(x, y) \in \R^2, \ x^2 + y^2 = 13\}$.

1. Justifier que $f$ atteint un maximum et un minimum sur $C$.
2. Soit $(u, v) \in C$ un point où $f$ atteint un de ses extremums.
   1. Justifier avec un théorème du programme qu'il existe un réel $\lambda$ tel que le système $(S)$ suivant soit vérifié :

      $$(S) : \begin{cases} 4u + 6v = \lambda u \\ 6u - v = \lambda v \end{cases}$$
   2. Montrer que $\lambda^2 - 3\lambda - 40 = 0$. En déduire les valeurs possibles de $\lambda$.
3. Déterminer les valeurs possibles de $(u, v)$, puis donner le maximum et le minimum de $f$ sur $C$.
"""),
    (42, r"Équation différentielle $2xy' - 3y = \sqrt{x}$", 2, ["analyse", "equations-differentielles"], r"""
On considère les deux équations différentielles suivantes :

$$2xy' - 3y = 0 \quad (H) \qquad\qquad 2xy' - 3y = \sqrt{x} \quad (E)$$

1. Résoudre l'équation $(H)$ sur l'intervalle $]0, +\infty[$.
2. Résoudre l'équation $(E)$ sur l'intervalle $]0, +\infty[$.
3. L'équation $(E)$ admet-elle des solutions sur l'intervalle $[0, +\infty[$ ?
"""),
    (43, r"Suite $u_{n+1} = \arctan(u_n)$", 2, ["analyse", "suites-numeriques"], r"""
Soit $x_0 \in \R$. On définit la suite $(u_n)$ par $u_0 = x_0$ et, $\forall n \in \N$, $u_{n+1} = \operatorname{Arctan}(u_n)$.

1. 1. Démontrer que la suite $(u_n)$ est monotone et déterminer, en fonction de la valeur de $x_0$, le sens de variation de $(u_n)$.
   2. Montrer que $(u_n)$ converge et déterminer sa limite.
2. Déterminer l'ensemble des fonctions $h$, continues sur $\R$, telles que : $\forall x \in \R$, $h(x) = h(\operatorname{Arctan} x)$.
"""),
    (44, r"Adhérence d'une réunion et d'une intersection", 2, ["topologie", "espaces-vectoriels-normes"], r"""
Soit $E$ un espace vectoriel normé. Soient $A$ et $B$ deux parties non vides de $E$.

1. 1. Rappeler la caractérisation de l'adhérence d'un ensemble à l'aide des suites.
   2. Montrer que : $A \subset B \Longrightarrow \overline{A} \subset \overline{B}$.
2. Montrer que : $\overline{A \cup B} = \overline{A} \cup \overline{B}$.

   **Remarque** : une réponse sans utiliser les suites est aussi acceptée.
3. 1. Montrer que : $\overline{A \cap B} \subset \overline{A} \cap \overline{B}$.
   2. Montrer, à l'aide d'un exemple, que l'autre inclusion n'est pas forcément vérifiée (on pourra prendre $E = \R$).
"""),
    (45, r"Adhérence d'un convexe et distance à une partie", 3, ["topologie", "espaces-vectoriels-normes"], r"""
**Les questions 1 et 2 sont indépendantes.**

Soit $E$ un $\R$-espace vectoriel normé. On note $\| \cdot \|$ la norme sur $E$. Soit $A$ une partie non vide de $E$. On note $\overline{A}$ l'adhérence de $A$.

1. 1. Donner la caractérisation séquentielle de $\overline{A}$.
   2. Prouver que, si $A$ est convexe, alors $\overline{A}$ est convexe.
2. On pose : $\forall x \in E$, $d_A(x) = \displaystyle\inf_{a \in A} \|x - a\|$.
   1. Soit $x \in E$. Prouver que $d_A(x) = 0 \Longrightarrow x \in \overline{A}$.
   2. On suppose que $A$ est fermée et que : $\forall (x, y) \in E^2$, $\forall t \in [0, 1]$, $d_A(tx + (1 - t)y) \leqslant t d_A(x) + (1 - t) d_A(y)$.

      Prouver que $A$ est convexe.
"""),
    (46, r"Nature de $\sum \cos\left( \pi \sqrt{n^2 + n + 1} \right)$", 3, ["analyse", "series-numeriques"], r"""
On considère la série : $\displaystyle\sum_{n \geqslant 1} \cos\left( \pi \sqrt{n^2 + n + 1} \right)$.

1. Prouver que, au voisinage de $+\infty$, $\pi \sqrt{n^2 + n + 1} = n\pi + \dfrac{\pi}{2} + \alpha \dfrac{\pi}{n} + O\left( \dfrac{1}{n^2} \right)$ où $\alpha$ est un réel que l'on déterminera.
2. En déduire que $\displaystyle\sum_{n \geqslant 1} \cos\left( \pi \sqrt{n^2 + n + 1} \right)$ converge.
3. $\displaystyle\sum_{n \geqslant 1} \cos\left( \pi \sqrt{n^2 + n + 1} \right)$ converge-t-elle absolument ?
"""),
    (47, r"Rayon et somme de deux séries entières", 3, ["analyse", "series-entieres"], r"""
Pour chacune des séries entières de la variable réelle suivantes, déterminer le rayon de convergence et calculer la somme de la série entière sur l'intervalle ouvert de convergence :

1. $\displaystyle\sum_{n \geqslant 1} \frac{3^n x^{2n}}{n}$.
2. $\sum a_n x^n$ avec $\begin{cases} a_{2n} = 4^n \\ a_{2n+1} = 5^{n+1} \end{cases}$
"""),
    (48, r"Fonction continue dont tous les moments sont nuls", 2, ["analyse", "suites-series-fonctions"], r"""
$\mathcal{C}^0([0, 1], \R)$ désigne l'espace vectoriel des fonctions continues sur $[0, 1]$ à valeurs dans $\R$.

Soit $f \in \mathcal{C}^0([0, 1], \R)$ telle que : $\forall n \in \N$, $\displaystyle\int_0^1 t^n f(t) \,\mathrm{d}t = 0$.

1. Énoncer le théorème de Weierstrass d'approximation par des fonctions polynomiales.
2. Soit $(P_n)$ une suite de fonctions polynomiales convergeant uniformément sur le segment $[0, 1]$ vers $f$.
   1. Montrer que la suite de fonctions $(P_n f)$ converge uniformément sur le segment $[0, 1]$ vers $f^2$.
   2. Démontrer que $\displaystyle\int_0^1 f^2(t) \,\mathrm{d}t = \lim_{n \to +\infty} \int_0^1 P_n(t) f(t) \,\mathrm{d}t$.
   3. Calculer $\displaystyle\int_0^1 P_n(t) f(t) \,\mathrm{d}t$.
3. En déduire que $f$ est la fonction nulle sur le segment $[0, 1]$.
"""),
    (49, r"Intégrale de la somme d'une série de fonctions", 3, ["analyse", "suites-series-fonctions", "integrales-generalisees"], r"""
Soit $\sum a_n$ une série absolument convergente à termes complexes. On pose $M = \displaystyle\sum_{n=0}^{+\infty} |a_n|$.

On pose : $\forall n \in \N$, $\forall t \in [0, +\infty[$, $f_n(t) = \dfrac{a_n t^n}{n!} e^{-t}$.

1. 1. Justifier que la suite $(a_n)$ est bornée.
   2. Justifier que la série de fonctions $\sum f_n$ converge simplement sur $[0, +\infty[$.

      **On admet**, pour la suite de l'exercice, que $f : t \mapsto \displaystyle\sum_{n=0}^{+\infty} f_n(t)$ est continue sur $[0, +\infty[$.
2. 1. **On admet** que : $\forall n \in \N$, $g_n : t \mapsto t^n e^{-t}$ est intégrable sur $[0, +\infty[$ et $\displaystyle\int_0^{+\infty} g_n(t) \,\mathrm{d}t = n!$.

      En déduire la convergence et la valeur de $\displaystyle\int_0^{+\infty} |f_n(t)| \,\mathrm{d}t$.
   2. Prouver que

      $$\int_0^{+\infty} \left( \sum_{n=0}^{+\infty} \frac{a_n t^n}{n!} e^{-t} \right) \mathrm{d}t = \sum_{n=0}^{+\infty} a_n.$$
"""),
    (50, r"Équivalent de $\int_0^{+\infty} \frac{e^{-2t}}{x + t} \, \mathrm{d}t$", 3, ["analyse", "integrales-a-parametre"], r"""
On considère la fonction $F : x \mapsto \displaystyle\int_0^{+\infty} \frac{e^{-2t}}{x + t} \,\mathrm{d}t$.

1. Prouver que $F$ est définie et continue sur $]0, +\infty[$.
2. Prouver que $x \longmapsto xF(x)$ admet une limite en $+\infty$ et déterminer la valeur de cette limite.
3. Déterminer un équivalent, au voisinage de $+\infty$, de $F(x)$.
"""),
    (51, r"Série entière de $\operatorname{Arcsin}$ et somme d'une série numérique", 3, ["analyse", "series-entieres"], r"""
1. Montrer que la série $\displaystyle\sum \frac{(2n)!}{(n!)^2 2^{4n} (2n + 1)}$ converge.

   On se propose de calculer la somme de cette série.
2. Donner le développement en série entière en $0$ de $t \longmapsto \dfrac{1}{\sqrt{1 - t}}$ en précisant le rayon de convergence.

   **Remarque** : dans l'expression du développement, on utilisera la notation factorielle.
3. En déduire le développement en série entière en $0$ de $x \longmapsto \operatorname{Arcsin} x$ ainsi que son rayon de convergence.
4. En déduire la valeur de $\displaystyle\sum_{n=0}^{+\infty} \frac{(2n)!}{(n!)^2 2^{4n} (2n + 1)}$.
"""),
    (52, r"Étude de $\frac{y^4}{x^2 + y^2 - xy}$", 3, ["analyse", "fonctions-plusieurs-variables"], r"""
Soit $\alpha \in \R$.

On considère l'application définie sur $\R^2$ par

$$f(x, y) = \begin{cases} \dfrac{y^4}{x^2 + y^2 - xy} & \text{si } (x, y) \neq (0, 0) \\[1.6ex] \alpha & \text{si } (x, y) = (0, 0). \end{cases}$$

1. Prouver que : $\forall (x, y) \in \R^2$, $x^2 + y^2 - xy \geqslant \dfrac{1}{2} (x^2 + y^2)$.
2. 1. Justifier que le domaine de définition de $f$ est bien $\R^2$.
   2. Déterminer $\alpha$ pour que $f$ soit continue sur $\R^2$.
3. Dans cette question, on suppose que $\alpha = 0$.
   1. Justifier l'existence de $\dfrac{\partial f}{\partial x}$ et $\dfrac{\partial f}{\partial y}$ sur $\R^2 \setminus \{(0, 0)\}$ et les calculer.
   2. Justifier l'existence de $\dfrac{\partial f}{\partial x}(0, 0)$ et $\dfrac{\partial f}{\partial y}(0, 0)$ et donner leur valeur.
   3. $f$ est-elle de classe $\mathcal{C}^1$ sur $\R^2$ ?
"""),
    (53, r"Série de fonctions $\sum \frac{x}{1 + n^4 x^4}$", 3, ["analyse", "suites-series-fonctions"], r"""
On considère, pour tout entier naturel $n$ non nul, la fonction $f_n$ définie sur $\R$ par $f_n(x) = \dfrac{x}{1 + n^4 x^4}$.

1. 1. Prouver que $\displaystyle\sum_{n \geqslant 1} f_n$ converge simplement sur $\R$.

      On pose alors : $\forall x \in \R$, $f(x) = \displaystyle\sum_{n=1}^{+\infty} f_n(x)$.
   2. Soit $(a, b) \in \R^2$ avec $0 < a < b$. $\displaystyle\sum_{n \geqslant 1} f_n$ converge-t-elle normalement sur $[a, b]$ ? sur $[a, +\infty[$ ?
   3. $\displaystyle\sum_{n \geqslant 1} f_n$ converge-t-elle normalement sur $[0, +\infty[$ ?
2. Prouver que $f$ est continue sur $\R^*$.
3. Déterminer $\displaystyle\lim_{x \to +\infty} f(x)$.
"""),
    (54, r"Espace normé des suites de limite nulle", 2, ["topologie", "espaces-vectoriels-normes"], r"""
Soit $E$ l'ensemble des suites à valeurs réelles qui convergent vers $0$.

1. Prouver que $E$ est un sous-espace vectoriel de l'espace vectoriel des suites à valeurs réelles.
2. On pose : $\forall u = (u_n)_{n \in \N} \in E$, $\|u\| = \displaystyle\sup_{n \in \N} |u_n|$.
   1. Prouver que $\| \cdot \|$ est une norme sur $E$.
   2. Prouver que : $\forall u = (u_n)_{n \in \N} \in E$, $\displaystyle\sum \frac{u_n}{2^{n+1}}$ converge.
   3. On pose : $\forall u = (u_n)_{n \in \N} \in E$, $f(u) = \displaystyle\sum_{n=0}^{+\infty} \frac{u_n}{2^{n+1}}$.

      Prouver que $f$ est continue sur $E$.
"""),
    (55, r"Suites telles que $u_{n+2} = 2au_{n+1} + 4(ia - 1)u_n$", 3, ["analyse", "suites-numeriques"], r"""
Soit $a$ un nombre complexe. On note $E$ l'ensemble des suites à valeurs complexes telles que :

$\forall n \in \N$, $u_{n+2} = 2au_{n+1} + 4(ia - 1)u_n$ avec $(u_0, u_1) \in \C^2$.

1. 1. Prouver que $E$ est un sous-espace vectoriel de l'ensemble des suites à valeurs complexes.
   2. Déterminer, en le justifiant, la dimension de $E$.
2. Dans cette question, on considère la suite de $E$ définie par : $u_0 = 1$ et $u_1 = 1$.

   Exprimer, pour tout entier naturel $n$, le nombre complexe $u_n$ en fonction de $n$.

   **Indication** : discuter suivant les valeurs de $a$.
"""),
    (56, r"Extremums de $2x^3 + 6xy - 3y^2 + 2$", 3, ["analyse", "fonctions-plusieurs-variables"], r"""
Soit $f$ la fonction définie sur $\R^2$ par : $\forall (x, y) \in \R^2$, $f(x, y) = 2x^3 + 6xy - 3y^2 + 2$.

1. $f$ admet-elle des extrema locaux sur $\R^2$ ? Si oui, les déterminer.
2. $f$ admet-elle des extrema globaux sur $\R^2$ ? Justifier.
3. On pose $K = [0, 1] \times [0, 1]$.

   Justifier, oralement, que $f$ admet un maximum global sur $K$ puis le déterminer.
"""),
    (57, r"Étude de $xy \frac{x^2 - y^2}{x^2 + y^2}$", 3, ["analyse", "fonctions-plusieurs-variables"], r"""
1. Soit $f$ une fonction de $\R^2$ dans $\R$.
   1. Donner, en utilisant des quantificateurs, la définition de la continuité de $f$ en $(0, 0)$.
   2. Donner la définition de « $f$ différentiable en $(0, 0)$ ».
2. On considère l'application définie sur $\R^2$ par

   $$f(x, y) = \begin{cases} xy \dfrac{x^2 - y^2}{x^2 + y^2} & \text{si } (x, y) \neq (0, 0) \\[1.6ex] 0 & \text{si } (x, y) = (0, 0). \end{cases}$$
   1. Montrer que $f$ est continue sur $\R^2$.
   2. Montrer que $f$ est de classe $\mathcal{C}^1$ sur $\R^2$.
"""),
    (58, r"Différentielle d'une forme bilinéaire", 3, ["analyse", "fonctions-plusieurs-variables"], r"""
1. Soit $E$ et $F$ deux $\R$-espaces vectoriels normés de dimension finie. Soit $a \in E$ et soit $f : E \longrightarrow F$ une application.

   Donner la définition de « $f$ différentiable en $a$ ».
2. Soit $n \in \N^*$. Soit $E$ un $\R$-espace vectoriel de dimension finie $n$. Soit $e = (e_1, e_2, \dots, e_n)$ une base de $E$.

   On pose : $\forall x \in E$, $\|x\|_\infty = \displaystyle\max_{1 \leqslant i \leqslant n} |x_i|$, où $x = \displaystyle\sum_{i=1}^{n} x_i e_i$.

   On pose : $\forall (x, y) \in E \times E$, $\|(x, y)\| = \max(\|x\|_\infty, \|y\|_\infty)$.

   On admet que $\| \cdot \|_\infty$ est une norme sur $E$ et que $\| \cdot \|$ est une norme sur $E \times E$.

   Soit $B : E \times E \longrightarrow \R$ une forme bilinéaire sur $E$.
   1. Prouver que : $\exists C \in \R^+ \mid \forall (x, y) \in E \times E$, $|B(x, y)| \leqslant C \|x\|_\infty \|y\|_\infty$.
   2. Montrer que $B$ est différentiable sur $E \times E$ et déterminer sa différentielle en tout $(u_0, v_0) \in E \times E$.
"""),
    (59, r"Endomorphisme $P \mapsto P - P'$", 2, ["algebre-lineaire", "applications-lineaires", "reduction"], r"""
Soit $n$ un entier naturel tel que $n \geqslant 2$. Soit $E$ l'espace vectoriel des polynômes à coefficients dans $\K$ ($\K = \R$ ou $\K = \C$) de degré inférieur ou égal à $n$.

On pose : $\forall P \in E$, $f(P) = P - P'$.

1. Démontrer que $f$ est bijectif de $E$ dans $E$ de deux manières :
   1. sans utiliser de matrice de $f$,
   2. en utilisant une matrice de $f$.
2. Soit $Q \in E$. Trouver $P$ tel que $f(P) = Q$.

   **Indication** : si $P \in E$, quel est le polynôme $P^{(n+1)}$ ?
3. $f$ est-il diagonalisable ?
"""),
    (60, r"Noyau et image de $M \mapsto AM$", 2, ["algebre-lineaire", "applications-lineaires"], r"""
Soit la matrice $A = \begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix}$ et $f$ l'endomorphisme de $\mathcal{M}_2(\R)$ défini par : $f(M) = AM$.

1. Déterminer une base de $\operatorname{Ker} f$.
2. $f$ est-il surjectif ?
3. Déterminer une base de $\operatorname{Im} f$.
4. A-t-on $\mathcal{M}_2(\R) = \operatorname{Ker} f \oplus \operatorname{Im} f$ ?
"""),
    (61, r"Une norme sur $\mathcal{M}_n(\C)$ et l'exponentielle de matrice", 3, ["algebre-lineaire", "calcul-matriciel", "espaces-vectoriels-normes"], r"""
On note $\mathcal{M}_n(\C)$ l'espace vectoriel des matrices carrées d'ordre $n$ à coefficients complexes.

Pour $A = (a_{i,j})_{\substack{1 \leqslant i \leqslant n \\ 1 \leqslant j \leqslant n}} \in \mathcal{M}_n(\C)$, on pose : $\|A\| = \displaystyle\max_{\substack{1 \leqslant i \leqslant n \\ 1 \leqslant j \leqslant n}} |a_{i,j}|$.

1. Prouver que $\| \cdot \|$ est une norme sur $\mathcal{M}_n(\C)$.
2. Démontrer que : $\forall (A, B) \in \left( \mathcal{M}_n(\C) \right)^2$, $\|AB\| \leqslant n \|A\| \, \|B\|$.

   Puis, démontrer que, pour tout entier $p \geqslant 1$, $\|A^p\| \leqslant n^{p-1} \|A\|^p$.
3. Démontrer que, pour toute matrice $A \in \mathcal{M}_n(\C)$, la série $\displaystyle\sum \frac{A^p}{p!}$ est absolument convergente. Est-elle convergente ?
"""),
    (62, r"Endomorphismes tels que $f^2 - f - 2\operatorname{Id} = 0$", 2, ["algebre-lineaire", "applications-lineaires", "reduction"], r"""
Soit $E$ un espace vectoriel sur $\R$ ou $\C$. Soit $f \in \mathcal{L}(E)$ tel que $f^2 - f - 2\operatorname{Id} = 0$.

1. Prouver que $f$ est bijectif et exprimer $f^{-1}$ en fonction de $f$.
2. Prouver que $E = \operatorname{Ker}(f + \operatorname{Id}) \oplus \operatorname{Ker}(f - 2\operatorname{Id})$ :
   1. en utilisant le lemme des noyaux.
   2. sans utiliser le lemme des noyaux.
3. Dans cette question, on suppose que $E$ est de dimension finie.

   Prouver que $\operatorname{Im}(f + \operatorname{Id}) = \operatorname{Ker}(f - 2\operatorname{Id})$.
"""),
    (63, r"Endomorphismes qui commutent avec leur adjoint", 3, ["algebre-lineaire", "espaces-euclidiens"], r"""
Soit $E$ un espace euclidien muni d'un produit scalaire noté $( \ | \ )$. On pose $\forall x \in E$, $\|x\| = \sqrt{(x | x)}$.

Pour tout endomorphisme $u$ de $E$, on note $u^*$ l'adjoint de $u$.

1. On suppose dans cette question que $E = \R^2$ muni du produit scalaire canonique.

   Déterminer un endomorphisme $u$ de $E$, **non nul**, vérifiant : $\forall x \in E$, $(u(x) | x) = 0$.
2. Soit $u \in \mathcal{L}(E)$. Prouver que les trois assertions suivantes sont équivalentes :

   **i.** $u \circ u^* = u^* \circ u$.

   **ii.** $\forall (x, y) \in E^2$, $(u(x) | u(y)) = (u^*(x) | u^*(y))$.

   **iii.** $\forall x \in E$, $\|u(x)\| = \|u^*(x)\|$.
"""),
    (64, r"Quand l'image et le noyau sont supplémentaires", 3, ["algebre-lineaire", "applications-lineaires"], r"""
Soit $f$ un endomorphisme d'un espace vectoriel $E$ de dimension finie $n$.

1. Démontrer que : $E = \operatorname{Im} f \oplus \operatorname{Ker} f \Longrightarrow \operatorname{Im} f = \operatorname{Im} f^2$.
2. 1. Démontrer que : $\operatorname{Im} f = \operatorname{Im} f^2 \iff \operatorname{Ker} f = \operatorname{Ker} f^2$.
   2. Démontrer que : $\operatorname{Im} f = \operatorname{Im} f^2 \Longrightarrow E = \operatorname{Im} f \oplus \operatorname{Ker} f$.
3. Si $E$ n'est plus supposé de dimension finie, lesquelles des propriétés démontrées précédemment restent vraies ? Justifier.
"""),
    (65, r"Polynômes d'un endomorphisme", 2, ["algebre-lineaire", "reduction"], r"""
Soit $u$ un endomorphisme d'un espace vectoriel $E$ sur le corps $\K$ ($= \R$ ou $\C$). On note $\K[X]$ l'ensemble des polynômes à coefficients dans $\K$.

1. Démontrer que : $\forall (P, Q) \in \K[X] \times \K[X]$, $(PQ)(u) = P(u) \circ Q(u)$.
2. 1. Démontrer que : $\forall (P, Q) \in \K[X] \times \K[X]$, $P(u) \circ Q(u) = Q(u) \circ P(u)$.
   2. Démontrer que, pour tout $(P, Q) \in \K[X] \times \K[X]$ :

      ($P$ polynôme annulateur de $u$) $\Longrightarrow$ ($PQ$ polynôme annulateur de $u$).
3. Soit $A = \begin{pmatrix} -1 & -2 \\ 1 & 2 \end{pmatrix}$.

   Écrire le polynôme caractéristique de $A$, puis en déduire que le polynôme $R = X^4 + 2X^3 + X^2 - 4X$ est un polynôme annulateur de $A$.
"""),
    (66, r"Matrices symétriques positives", 3, ["algebre-lineaire", "espaces-euclidiens", "reduction"], r"""
1. Soit $A \in S_n(\R)$. Prouver que $A \in S_n^+(\R) \iff \operatorname{sp}(A) \subset [0, +\infty[$.
2. Prouver que $\forall A \in S_n(\R)$, $A^2 \in S_n^+(\R)$.
3. Soit $A \in S_n^+(\R)$. Prouver qu'il existe $B \in S_n^+(\R)$ telle que $A = B^2$.
"""),
    (67, r"Diagonalisabilité d'une matrice à trois paramètres", 4, ["algebre-lineaire", "reduction"], r"""
Soit la matrice $M = \begin{pmatrix} 0 & a & c \\ b & 0 & c \\ b & -a & 0 \end{pmatrix}$ où $a, b, c$ sont des réels.

$M$ est-elle diagonalisable dans $\mathcal{M}_3(\R)$ ? $M$ est-elle diagonalisable dans $\mathcal{M}_3(\C)$ ?
"""),
    (68, r"Matrice symétrique de rang $1$", 2, ["algebre-lineaire", "reduction", "espaces-euclidiens"], r"""
Soit la matrice $A = \begin{pmatrix} 1 & -1 & 1 \\ -1 & 1 & -1 \\ 1 & -1 & 1 \end{pmatrix}$.

1. Démontrer que $A$ est diagonalisable de trois manières :
   1. sans calcul,
   2. en déterminant le polynôme caractéristique et la dimension des sous-espaces propres,
   3. en calculant $A^2$.
2. On note $f$ l'endomorphisme de $\R^3$ dont la matrice dans la base canonique de $\R^3$ est $A$.

   Trouver une base orthonormée dans laquelle la matrice de $f$ est diagonale.
"""),
    (69, r"Rang et diagonalisabilité selon un paramètre", 3, ["algebre-lineaire", "reduction"], r"""
On considère la matrice $A = \begin{pmatrix} 0 & a & 1 \\ a & 0 & 1 \\ a & 1 & 0 \end{pmatrix}$ où $a$ est un réel.

1. Déterminer le rang de $A$.
2. Pour quelles valeurs de $a$ la matrice $A$ est-elle diagonalisable ?
"""),
    (70, r"Matrice circulante d'ordre $3$", 2, ["algebre-lineaire", "reduction"], r"""
Soit $A = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix} \in \mathcal{M}_3(\C)$.

1. Déterminer les valeurs propres et les vecteurs propres de $A$. $A$ est-elle diagonalisable ?
2. Soit $(a, b, c) \in \C^3$ et $B = a\mathrm{I}_3 + bA + cA^2$, où $\mathrm{I}_3$ désigne la matrice identité d'ordre $3$.

   Déduire de la question 1 les éléments propres de $B$.
"""),
    (71, r"Projection sur un plan parallèlement à une droite", 2, ["algebre-lineaire", "applications-lineaires"], r"""
Soit $P$ le plan d'équation $x + y + z = 0$ et $D$ la droite d'équation $x = \dfrac{y}{2} = \dfrac{z}{3}$.

1. Vérifier que $\R^3 = P \oplus D$.
2. Soit $p$ la projection vectorielle de $\R^3$ sur $P$ parallèlement à $D$. Soit $u = (x, y, z) \in \R^3$.

   Déterminer $p(u)$ et donner la matrice de $p$ dans la base canonique de $\R^3$.
3. Déterminer une base de $\R^3$ dans laquelle la matrice de $p$ est diagonale.
"""),
    (72, r"Endomorphisme constant sur une base", 3, ["algebre-lineaire", "reduction"], r"""
Soit $n$ un entier naturel tel que $n \geqslant 2$. Soit $f$ un endomorphisme d'un espace vectoriel $E$ de dimension $n$, et soit $e = (e_1, \dots, e_n)$ une base de $E$.

On suppose que $f(e_1) = f(e_2) = \dots = f(e_n) = v$, où $v$ est un vecteur donné de $E$.

1. Donner le rang de $f$.
2. $f$ est-il diagonalisable ? (discuter en fonction du vecteur $v$)
"""),
    (73, r"Commutant d'une matrice $2 \times 2$", 2, ["algebre-lineaire", "reduction"], r"""
On pose $A = \begin{pmatrix} 2 & 1 \\ 4 & -1 \end{pmatrix}$.

1. Déterminer les valeurs propres et les vecteurs propres de $A$.
2. Déterminer toutes les matrices qui commutent avec la matrice $\begin{pmatrix} 3 & 0 \\ 0 & -2 \end{pmatrix}$.

   En déduire que l'ensemble des matrices qui commutent avec $A$ est $\operatorname{Vect}(\mathrm{I}_2, A)$.
"""),
    (74, r"Système différentiel $x' = x + 2z$, $y' = y$, $z' = 2x + z$", 2, ["algebre-lineaire", "reduction", "equations-differentielles"], r"""
1. On considère la matrice $A = \begin{pmatrix} 1 & 0 & 2 \\ 0 & 1 & 0 \\ 2 & 0 & 1 \end{pmatrix}$.
   1. Justifier sans calcul que $A$ est diagonalisable.
   2. Déterminer les valeurs propres de $A$ puis une base de vecteurs propres associés.
2. On considère le système différentiel $\begin{cases} x' = x + 2z \\ y' = y \\ z' = 2x + z \end{cases}$, $x, y, z$ désignant trois fonctions de la variable $t$, dérivables sur $\R$.

   En utilisant la question 1 et en le justifiant, résoudre ce système.
"""),
    (75, r"Système différentiel $x' = -x - 4y$, $y' = x + 3y$", 3, ["algebre-lineaire", "reduction", "equations-differentielles"], r"""
On considère la matrice $A = \begin{pmatrix} -1 & -4 \\ 1 & 3 \end{pmatrix}$.

1. Démontrer que $A$ n'est pas diagonalisable.
2. On note $f$ l'endomorphisme de $\R^2$ canoniquement associé à $A$.

   Trouver une base $(v_1, v_2)$ de $\R^2$ dans laquelle la matrice de $f$ est de la forme $\begin{pmatrix} a & b \\ 0 & c \end{pmatrix}$. On donnera explicitement les valeurs de $a$, $b$ et $c$.
3. En déduire la résolution du système différentiel $\begin{cases} x' = -x - 4y \\ y' = x + 3y \end{cases}$.
"""),
    (76, r"Borne inférieure d'un produit d'intégrales", 3, ["algebre-lineaire", "espaces-euclidiens"], r"""
Soit $E$ un $\R$-espace vectoriel muni d'un produit scalaire noté $( \ | \ )$. On pose $\forall x \in E$, $\|x\| = \sqrt{(x | x)}$.

1. 1. Énoncer et démontrer l'inégalité de Cauchy-Schwarz.
   2. Dans quel cas a-t-on égalité ? Le démontrer.
2. Soit $E = \{f \in \mathcal{C}([a, b], \R), \ \forall x \in [a, b] \ f(x) > 0\}$.

   Prouver que l'ensemble

   $$\left\{ \int_a^b f(t) \,\mathrm{d}t \times \int_a^b \frac{1}{f(t)} \,\mathrm{d}t, \ f \in E \right\}$$

   admet une borne inférieure $m$ et déterminer la valeur de $m$.
"""),
    (77, r"Orthogonal d'une somme et d'une intersection", 2, ["algebre-lineaire", "espaces-euclidiens"], r"""
Soit $E$ un espace euclidien.

1. Soit $A$ un sous-espace vectoriel de $E$. Démontrer que $\left( A^\perp \right)^\perp = A$.
2. Soient $F$ et $G$ deux sous-espaces vectoriels de $E$.
   1. Démontrer que $(F + G)^\perp = F^\perp \cap G^\perp$.
   2. Démontrer que $(F \cap G)^\perp = F^\perp + G^\perp$.
"""),
    (78, r"Isométries vectorielles", 2, ["algebre-lineaire", "espaces-euclidiens"], r"""
Soit $E$ un espace euclidien de dimension $n$ et $u$ un endomorphisme de $E$.

On note $(x | y)$ le produit scalaire de $x$ et de $y$ et $\| \cdot \|$ la norme euclidienne associée.

1. Soit $u$ un endomorphisme de $E$, tel que : $\forall x \in E$, $\|u(x)\| = \|x\|$.
   1. Démontrer que : $\forall (x, y) \in E^2$, $(u(x) | u(y)) = (x | y)$.
   2. Démontrer que $u$ est bijectif.
2. On note $\mathcal{O}(E)$ l'ensemble des isométries vectorielles de $E$, c'est-à-dire $\mathcal{O}(E) = \{u \in \mathcal{L}(E) \mid \forall x \in E, \ \|u(x)\| = \|x\|\}$.

   Démontrer que $\mathcal{O}(E)$, muni de la loi $\circ$, est un groupe.
3. Soit $u \in \mathcal{L}(E)$. Soit $e = (e_1, e_2, \dots, e_n)$ une base orthonormée de $E$.

   Prouver que : $u \in \mathcal{O}(E) \iff (u(e_1), u(e_2), \dots, u(e_n))$ est une base orthonormée de $E$.
"""),
    (79, r"Un produit scalaire sur les fonctions continues", 2, ["algebre-lineaire", "espaces-euclidiens"], r"""
Soit $a$ et $b$ deux réels tels que $a < b$.

1. Soit $h$ une fonction continue et positive de $[a, b]$ dans $\R$.

   Démontrer que $\displaystyle\int_a^b h(x) \,\mathrm{d}x = 0 \Longrightarrow h = 0$.
2. Soit $E$ le $\R$-espace vectoriel des fonctions continues de $[a, b]$ dans $\R$.

   On pose : $\forall (f, g) \in E^2$, $(f | g) = \displaystyle\int_a^b f(x) g(x) \,\mathrm{d}x$.

   Démontrer que l'on définit ainsi un produit scalaire sur $E$.
3. Majorer $\displaystyle\int_0^1 \sqrt{x} e^{-x} \,\mathrm{d}x$ en utilisant l'inégalité de Cauchy-Schwarz.
"""),
    (80, r"Projeté orthogonal de $\sin^2$ sur $\operatorname{Vect}(\cos x, \cos 2x)$", 2, ["algebre-lineaire", "espaces-euclidiens"], r"""
Soit $E$ l'espace vectoriel des applications continues et $2\pi$-périodiques de $\R$ dans $\R$.

1. Démontrer que $(f \mid g) = \displaystyle\frac{1}{2\pi} \int_0^{2\pi} f(t) g(t) \,\mathrm{d}t$ définit un produit scalaire sur $E$.
2. Soit $F$ le sous-espace vectoriel engendré par $f : x \mapsto \cos x$ et $g : x \mapsto \cos(2x)$.

   Déterminer le projeté orthogonal sur $F$ de la fonction $u : x \mapsto \sin^2 x$.
"""),
    (81, r"Distance à un sous-espace de $\mathcal{M}_2(\R)$", 2, ["algebre-lineaire", "espaces-euclidiens"], r"""
On définit dans $\mathcal{M}_2(\R) \times \mathcal{M}_2(\R)$ l'application $\varphi$ par : $\varphi(A, A') = \operatorname{tr}\left( A^T A' \right)$, où $\operatorname{tr}\left( A^T A' \right)$ désigne la trace du produit de la matrice $A^T$ par la matrice $A'$.

On admet que $\varphi$ est un produit scalaire sur $\mathcal{M}_2(\R)$.

On note $\mathcal{F} = \left\{ \begin{pmatrix} a & b \\ -b & a \end{pmatrix}, \ (a, b) \in \R^2 \right\}$.

1. Démontrer que $\mathcal{F}$ est un sous-espace vectoriel de $\mathcal{M}_2(\R)$ et en donner une base.
2. Déterminer une base de $\mathcal{F}^\perp$.
3. Déterminer le projeté orthogonal de $J = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ sur $\mathcal{F}^\perp$.
4. Calculer la distance de $J$ à $\mathcal{F}$.
"""),
    (82, r"Distance d'une matrice aux matrices triangulaires supérieures", 2, ["algebre-lineaire", "espaces-euclidiens"], r"""
Soit $E$ un espace préhilbertien et $F$ un sous-espace vectoriel de $E$ de dimension finie $n > 0$.

On admet que, pour tout $x \in E$, il existe un élément unique $y_0$ de $F$ tel que $x - y_0$ soit orthogonal à $F$ et que la distance de $x$ à $F$ soit égale à $\|x - y_0\|$.

Pour $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ et $A' = \begin{pmatrix} a' & b' \\ c' & d' \end{pmatrix}$, on pose $(A \mid A') = aa' + bb' + cc' + dd'$.

1. Démontrer que $( \, . \mid . \, )$ est un produit scalaire sur $\mathcal{M}_2(\R)$.
2. Calculer la distance de la matrice $A = \begin{pmatrix} 1 & 0 \\ -1 & 2 \end{pmatrix}$ au sous-espace vectoriel $F$ des matrices triangulaires supérieures.
"""),
    (83, r"Valeurs propres de $u \circ v$ et de $v \circ u$", 3, ["algebre-lineaire", "reduction"], r"""
Soit $u$ et $v$ deux endomorphismes d'un $\R$-espace vectoriel $E$.

1. Soit $\lambda$ un réel non nul. Prouver que si $\lambda$ est valeur propre de $u \circ v$, alors $\lambda$ est valeur propre de $v \circ u$.
2. On considère, sur $E = \R[X]$ les endomorphismes $u$ et $v$ définis par $u : P \longmapsto \displaystyle\int_1^X P$ et $v : P \longmapsto P'$.

   Déterminer $\operatorname{Ker}(u \circ v)$ et $\operatorname{Ker}(v \circ u)$. Le résultat de la question 1 reste-t-il vrai pour $\lambda = 0$ ?

   *Remarque : la notation « $\displaystyle\int_1^X P$ » désigne le polynôme associé à la fonction polynomiale $x \in \R \mapsto \displaystyle\int_1^x P$.*
3. Si $E$ est de dimension finie, démontrer que le résultat de la première question reste vrai pour $\lambda = 0$.

   **Indication** : penser à utiliser le déterminant.
"""),
    (84, r"Équation $(z + i)^n = (z - i)^n$", 2, ["algebre", "nombres-complexes"], r"""
1. Donner la définition d'un argument d'un nombre complexe non nul (on ne demande ni l'interprétation géométrique, ni la démonstration de l'existence d'un tel nombre).
2. Soit $n \in \N^*$. Donner, en justifiant, les solutions dans $\C$ de l'équation $z^n = 1$ et préciser leur nombre.
3. En déduire, pour $n \in \N^* \setminus \{1\}$, les solutions dans $\C$ de l'équation $(z + i)^n = (z - i)^n$ et démontrer que ce sont des nombres réels.
"""),
    (85, r"Racines multiples et formule de Taylor", 2, ["algebre", "polynomes"], r"""
1. Soient $n \in \N^*$, $P \in \R_n[X]$ et $a \in \R$.
   1. Donner sans démonstration, en utilisant la formule de Taylor, la décomposition de $P(X)$ dans la base

      $$\left( 1, X - a, (X - a)^2, \dots, (X - a)^n \right).$$
   2. Soit $r \in \N^*$. En déduire que :

      $a$ est une racine de $P$ d'ordre de multiplicité $r$ si et seulement si $P^{(r)}(a) \neq 0$ et $\forall k \in \llbracket 0, r - 1\rrbracket$, $P^{(k)}(a) = 0$.
2. Déterminer deux réels $a$ et $b$ pour que $1$ soit racine double du polynôme $P = X^5 + aX^2 + bX$ et factoriser alors ce polynôme dans $\R[X]$.
"""),
    (86, r"Petit théorème de Fermat", 3, ["arithmetique", "congruences", "divisibilite-pgcd"], r"""
1. Soit $(a, b, p) \in \Z^3$. Prouver que : si $p \wedge a = 1$ et $p \wedge b = 1$, alors $p \wedge (ab) = 1$.
2. Soit $p$ un nombre premier.
   1. Prouver que $\forall k \in \llbracket 1, p - 1\rrbracket$, $p$ divise $\dbinom{p}{k} k!$ puis en déduire que $p$ divise $\dbinom{p}{k}$.
   2. Prouver que : $\forall n \in \N$, $n^p \equiv n \mod p$.

      **Indication** : procéder par récurrence.
   3. En déduire, pour tout entier naturel $n$, que : $p$ ne divise pas $n \Longrightarrow n^{p-1} \equiv 1 \mod p$.
"""),
    (87, r"Polynômes interpolateurs de Lagrange", 2, ["algebre", "polynomes"], r"""
Soient $a_0, a_1, \dots, a_n$, $n + 1$ réels deux à deux distincts.

1. Montrer que si $b_0, b_1, \dots, b_n$ sont $n + 1$ réels quelconques, alors il existe un unique polynôme $P$ vérifiant

   $$\deg P \leqslant n \ \text{ et } \ \forall i \in \llbracket 0, n\rrbracket, \ P(a_i) = b_i.$$
2. Soit $k \in \llbracket 0, n\rrbracket$. Expliciter ce polynôme $P$, que l'on notera $L_k$, lorsque :

   $$\forall i \in \llbracket 0, n\rrbracket, \quad b_i = \begin{cases} 0 & \text{si } i \neq k \\ 1 & \text{si } i = k \end{cases}$$
3. Prouver que $\forall p \in \llbracket 0, n\rrbracket$, $\displaystyle\sum_{k=0}^{n} a_k^p L_k = X^p$.
"""),
    (88, r"Endomorphisme $M \mapsto M + \operatorname{tr}(M)A$", 3, ["algebre-lineaire", "reduction"], r"""
1. Soit $E$ un $\K$-espace vectoriel ($\K = \R$ ou $\C$). Soit $u \in \mathcal{L}(E)$. Soit $P \in \K[X]$.

   Prouver que si $P$ annule $u$ alors toute valeur propre de $u$ est racine de $P$.
2. Soit $n \in \N$ tel que $n \geqslant 2$. On pose $E = \mathcal{M}_n(\R)$.

   Soit $A = (a_{i,j})_{\substack{1 \leqslant i \leqslant n \\ 1 \leqslant j \leqslant n}}$ la matrice de $E$ définie par $a_{i,j} = \begin{cases} 0 & \text{si } i = j \\ 1 & \text{si } i \neq j \end{cases}$.

   Soit $u \in \mathcal{L}(E)$ défini par : $\forall M \in E$, $u(M) = M + \operatorname{tr}(M)A$.
   1. Prouver que le polynôme $X^2 - 2X + 1$ est annulateur de $u$.
   2. $u$ est-il diagonalisable ? Justifier votre réponse en utilisant deux méthodes (l'une avec, l'autre sans l'aide de la question 1).
"""),
    (89, r"Somme des $|z^k - 1|$ pour une racine $n$-ième de l'unité", 2, ["algebre", "nombres-complexes"], r"""
Soit $n \in \N$ tel que $n \geqslant 2$. On pose $z = e^{i \frac{2\pi}{n}}$.

1. On suppose $k \in \llbracket 1, n - 1\rrbracket$. Déterminer le module et un argument du complexe $z^k - 1$.
2. On pose $S = \displaystyle\sum_{k=0}^{n-1} \left| z^k - 1 \right|$. Montrer que $S = \dfrac{2}{\tan \frac{\pi}{2n}}$.
"""),
    (90, r"Isomorphisme $P \mapsto (P(a_1), P(a_2), P(a_3))$", 2, ["algebre-lineaire", "applications-lineaires", "polynomes"], r"""
$\K$ désigne le corps des réels ou celui des complexes. Soient $a_1, a_2, a_3$ trois scalaires distincts donnés de $\K$.

1. Montrer que

   $$\Phi : \begin{cases} \K_2[X] \longrightarrow \K^3 \\ P \longmapsto \left( P(a_1), P(a_2), P(a_3) \right) \end{cases}$$

   est un isomorphisme d'espaces vectoriels.
2. On note $(e_1, e_2, e_3)$ la base canonique de $\K^3$ et on pose $\forall k \in \{1, 2, 3\}$, $L_k = \Phi^{-1}(e_k)$.
   1. Justifier que $(L_1, L_2, L_3)$ est une base de $\K_2[X]$.
   2. Exprimer les polynômes $L_1$, $L_2$ et $L_3$ en fonction de $a_1$, $a_2$ et $a_3$.
3. Soit $P \in \K_2[X]$. Déterminer les coordonnées de $P$ dans la base $(L_1, L_2, L_3)$.
4. **Application** : on se place dans $\R^2$ muni d'un repère orthonormé et on considère les trois points $A(0, 1)$, $B(1, 3)$, $C(2, 1)$.

   Déterminer une fonction polynomiale de degré $2$ dont la courbe passe par les points $A$, $B$ et $C$.
"""),
    (91, r"Polynôme minimal et puissances d'une matrice", 2, ["algebre-lineaire", "reduction"], r"""
On considère la matrice $A = \begin{pmatrix} 0 & 2 & -1 \\ -1 & 3 & -1 \\ -1 & 2 & 0 \end{pmatrix} \in \mathcal{M}_3(\R)$.

1. Montrer que $A$ n'admet qu'une seule valeur propre que l'on déterminera.
2. La matrice $A$ est-elle inversible ? Est-elle diagonalisable ?
3. Déterminer, en justifiant, le polynôme minimal de $A$.
4. Soit $n \in \N$. Déterminer le reste de la division euclidienne de $X^n$ par $(X - 1)^2$ et en déduire la valeur de $A^n$.
"""),
    (92, r"Matrices symétriques et antisymétriques", 2, ["algebre-lineaire", "espaces-euclidiens"], r"""
Soit $n \in \N^*$. On considère $E = \mathcal{M}_n(\R)$ l'espace vectoriel des matrices carrées d'ordre $n$.

On pose : $\forall (A, B) \in E^2$, $\langle A, B \rangle = \operatorname{tr}(A^T B)$ où $\operatorname{tr}$ désigne la trace et $A^T$ désigne la transposée de la matrice $A$.

1. Prouver que $\langle \ , \ \rangle$ est un produit scalaire sur $E$.
2. On note $S_n(\R)$ l'ensemble des matrices symétriques de $E$. Une matrice $A$ de $E$ est dite antisymétrique lorsque $A^T = -A$. On note $A_n(\R)$ l'ensemble des matrices antisymétriques de $E$.

   On admet que $S_n(\R)$ et $A_n(\R)$ sont des sous-espaces vectoriels de $E$.
   1. **Sans utiliser les dimensions de** $S_n(\R)$ **et** $A_n(\R)$, prouver que $E = S_n(\R) \oplus A_n(\R)$.
   2. Prouver que $A_n(\R)^\perp = S_n(\R)$.
3. Soit $F$ l'ensemble des matrices diagonales de $E$. Déterminer $F^\perp$.
"""),
    (93, r"Endomorphismes tels que $u^3 + u^2 + u = 0$", 3, ["algebre-lineaire", "reduction"], r"""
Soit $E$ un espace vectoriel réel de dimension finie $n > 0$ et $u \in \mathcal{L}(E)$ tel que $u^3 + u^2 + u = 0$. On notera $\operatorname{Id}$ l'application identité sur $E$.

1. Montrer que $\operatorname{Im} u \oplus \operatorname{Ker} u = E$.
2. 1. Énoncer le lemme des noyaux pour deux polynômes.
   2. En déduire que $\operatorname{Im} u = \operatorname{Ker}(u^2 + u + \operatorname{Id})$.
3. On suppose que $u$ est non bijectif. Déterminer les valeurs propres de $u$. Justifier la réponse.

**Remarque** : les questions 1, 2 et 3 peuvent être traitées indépendamment les unes des autres.
"""),
    (94, r"Système de trois congruences", 2, ["arithmetique", "congruences", "divisibilite-pgcd"], r"""
1. En raisonnant par l'absurde, montrer que le système $(S) : \begin{cases} x \equiv 5 \ [6] \\ x \equiv 4 \ [8] \end{cases}$ n'a pas de solution $x$ appartenant à $\Z$.
2. 1. Énoncer le théorème de Bézout dans $\Z$.
   2. Soit $a$ et $b$ deux entiers naturels premiers entre eux. Soit $c \in \Z$.

      Prouver que : $(a | c \text{ et } b | c) \iff ab | c$.
3. On considère le système $(S) : \begin{cases} x \equiv 6 \ [17] \\ x \equiv 5 \ [16] \\ x \equiv 4 \ [15] \end{cases}$ dans lequel l'inconnue $x$ appartient à $\Z$.
   1. Déterminer une solution particulière $x_0$ de $(S)$ dans $\Z$.
   2. *Déduire des questions précédentes* la résolution dans $\Z$ du système $(S)$. On exprimera les solutions en fonction de la solution particulière $x_0$.
"""),
    (95, r"Cinq boules tirées avec ou sans remise", 1, ["probabilites", "variables-aleatoires-discretes"], r"""
Une urne contient deux boules blanches et huit boules noires.

1. Un joueur tire successivement, avec remise, cinq boules dans cette urne. Pour chaque boule blanche tirée, il gagne $2$ points et pour chaque boule noire tirée, il perd $3$ points.

   On note $X$ la variable aléatoire représentant le nombre de boules blanches tirées. On note $Y$ le nombre de points obtenus par le joueur sur une partie.
   1. Déterminer la loi de $X$, son espérance et sa variance.
   2. Déterminer la loi de $Y$, son espérance et sa variance.
2. Dans cette question, on suppose que l'on tire simultanément cinq boules dans l'urne.
   1. Déterminer la loi de $X$.
   2. Déterminer la loi de $Y$.
"""),
    (96, r"Fonction génératrice d'une somme", 3, ["probabilites", "variables-aleatoires-discretes"], r"""
Soit $X$ une variable aléatoire à valeurs dans $\N$, de loi de probabilité donnée par : $\forall n \in \N$, $P(X = n) = p_n$.

La fonction génératrice de $X$ est notée $G_X$ et elle est définie par $G_X(t) = \displaystyle\sum_{n=0}^{+\infty} p_n t^n$.

1. Prouver que l'intervalle $]-1, 1[$ est inclus dans l'ensemble de définition de $G_X$.
2. Soit $X_1$ et $X_2$ deux variables aléatoires indépendantes à valeurs dans $\N$. On pose $S = X_1 + X_2$.

   Démontrer que $\forall t \in ]-1, 1[$, $G_S(t) = G_{X_1}(t) G_{X_2}(t)$ :
   1. en utilisant le produit de Cauchy de deux séries entières.
   2. en exprimant la fonction génératrice sous forme d'une espérance.

   **Remarque** : on admettra, pour la question suivante, que ce résultat est généralisable à $n$ variables aléatoires indépendantes à valeurs dans $\N$.
3. Un sac contient quatre boules : une boule numérotée $0$, deux boules numérotées $1$ et une boule numérotée $2$. Soit $n \in \N^*$. On effectue $n$ tirages successifs, avec remise, d'une boule dans ce sac. On note $S_n$ la somme des numéros tirés.

   Soit $t \in ]-1, 1[$. Déterminer $G_{S_n}(t)$ puis en déduire la loi de $S_n$.
"""),
    (97, r"Couple de variables aléatoires et espérance de $2^{X+Y}$", 3, ["probabilites", "variables-aleatoires-discretes"], r"""
Soit $(X, Y)$ un couple de variables aléatoires à valeurs dans $\N^2$ dont la loi est donnée par :

$$\forall (j, k) \in \N^2, \quad P\left( (X, Y) = (j, k) \right) = \frac{(j + k) \left( \dfrac{1}{2} \right)^{j+k}}{e \, j! \, k!}.$$

1. Déterminer les lois marginales de $X$ et de $Y$. Les variables $X$ et $Y$ sont-elles indépendantes ?
2. Prouver que $E\left[ 2^{X+Y} \right]$ existe et la calculer.
"""),
    (98, r"Deux séries d'appels téléphoniques", 3, ["probabilites", "variables-aleatoires-discretes", "probabilites-conditionnelles"], r"""
Un standardiste effectue, une première fois, un appel téléphonique vers $n$ correspondants distincts. On admet que les $n$ appels constituent $n$ expériences indépendantes et que, pour chaque appel, la probabilité d'obtenir le correspondant demandé est $p$ ($p \in ]0, 1[$).

Soit $X$ la variable aléatoire représentant le nombre de correspondants obtenus.

1. Donner la loi de $X$. Justifier.
2. Le standardiste rappelle une seconde fois, dans les mêmes conditions, chacun des $n - X$ correspondants qu'il n'a pas pu joindre au cours de la première série d'appels. On note $Y$ la variable aléatoire représentant le nombre de personnes jointes au cours de la seconde série d'appels.
   1. Soit $i \in \llbracket 0, n\rrbracket$. Déterminer, pour $k \in \N$, $P(Y = k | X = i)$.
   2. Prouver que $Z = X + Y$ suit une loi binomiale dont on déterminera le paramètre.

      **Indication** : on pourra utiliser, sans la prouver, l'égalité suivante : $\dbinom{n - i}{k - i} \dbinom{n}{i} = \dbinom{k}{i} \dbinom{n}{k}$.
   3. Déterminer l'espérance et la variance de $Z$.
"""),
    (99, r"Nombre de tirages pour encadrer une proportion", 2, ["probabilites", "theoremes-limites"], r"""
1. Rappeler, en précisant les hypothèses, l'inégalité de Bienaymé-Tchebychev.
2. Soit $(Y_n)$ une suite de variables aléatoires indépendantes, de même loi et telle que $\forall n \in \N$, $Y_n \in L^2$.

   On pose $S_n = \displaystyle\sum_{k=1}^{n} Y_k$.

   Prouver que : $\forall a \in ]0, +\infty[$, $P\left( \left| \dfrac{S_n}{n} - E(Y_1) \right| \geqslant a \right) \leqslant \dfrac{V(Y_1)}{na^2}$.
3. **Application** : on effectue des tirages successifs, avec remise, d'une boule dans une urne contenant $2$ boules rouges et $3$ boules noires.

   À partir de quel nombre de tirages peut-on garantir à plus de $95 \, \%$ que la proportion de boules rouges obtenues restera comprise entre $0{,}35$ et $0{,}45$ ?

   **Indication** : considérer la suite $(Y_i)$ de variables aléatoires de Bernoulli où $Y_i$ mesure l'issue du $i$-ème tirage.
"""),
    (100, r"Loi $P(X = n) = \frac{\lambda}{n(n + 1)(n + 2)}$", 2, ["probabilites", "variables-aleatoires-discretes"], r"""
Soit $\lambda \in ]0, +\infty[$. Soit $X$ une variable aléatoire discrète à valeurs dans $\N^*$.

On suppose que $\forall n \in \N^*$, $P(X = n) = \dfrac{\lambda}{n(n + 1)(n + 2)}$.

1. Décomposer en éléments simples la fraction rationnelle $R$ définie par $R(x) = \dfrac{1}{x(x + 1)(x + 2)}$.
2. Calculer $\lambda$.
3. Prouver que $X$ admet une espérance finie, puis la calculer.
4. $X$ admet-elle une variance ? Justifier.
"""),
    (101, r"Un animal entre trois points d'eau", 2, ["probabilites", "marches-aleatoires", "reduction"], r"""
Dans une zone désertique, un animal erre entre trois points d'eau $A$, $B$ et $C$. À l'instant $t = 0$, il se trouve au point $A$.

Quand il a épuisé l'eau du point où il se trouve, il part avec équiprobabilité rejoindre l'un des deux autres points d'eau. L'eau du point qu'il vient de quitter se régénère alors.

Soit $n \in \N$. On note $A_n$ l'événement « l'animal est en $A$ après son $n$-ième trajet », $B_n$ l'événement « l'animal est en $B$ après son $n$-ième trajet » et $C_n$ l'événement « l'animal est en $C$ après son $n$-ième trajet ».

On pose $P(A_n) = a_n$, $P(B_n) = b_n$ et $P(C_n) = c_n$.

1. 1. Exprimer, en le justifiant, $a_{n+1}$ en fonction de $a_n$, $b_n$ et $c_n$.
   2. Exprimer, de même, $b_{n+1}$ et $c_{n+1}$ en fonction de $a_n$, $b_n$ et $c_n$.
2. On considère la matrice $A = \begin{pmatrix} 0 & \frac{1}{2} & \frac{1}{2} \\[0.6ex] \frac{1}{2} & 0 & \frac{1}{2} \\[0.6ex] \frac{1}{2} & \frac{1}{2} & 0 \end{pmatrix}$.
   1. Justifier, sans calcul, que la matrice $A$ est diagonalisable.
   2. Prouver que $-\dfrac{1}{2}$ est valeur propre de $A$ et déterminer le sous-espace propre associé.
   3. Déterminer une matrice $P$ inversible et une matrice $D$ diagonale de $\mathcal{M}_3(\R)$ telles que $D = P^{-1}AP$.

      **Remarque** : le calcul de $P^{-1}$ n'est pas demandé.
3. Montrer comment les résultats de la question 2 peuvent être utilisés pour calculer $a_n$, $b_n$ et $c_n$ en fonction de $n$.

   **Remarque** : aucune expression finalisée de $a_n$, $b_n$ et $c_n$ n'est demandée.
"""),
    (102, r"Minimum de $N$ variables géométriques", 2, ["probabilites", "variables-aleatoires-discretes"], r"""
Soit $N \in \N^*$. Soit $p \in ]0, 1[$. On pose $q = 1 - p$.

On considère $N$ variables aléatoires $X_1, X_2, \dots, X_N$ définies sur un même espace probabilisé $(\Omega, \mathcal{A}, P)$, indépendantes et de même loi géométrique de paramètre $p$.

1. Soit $i \in \llbracket 1, N\rrbracket$. Soit $n \in \N^*$. Déterminer $P(X_i \leqslant n)$, puis $P(X_i > n)$.
2. On considère la variable aléatoire $Y$ définie par $Y = \displaystyle\min_{1 \leqslant i \leqslant N} (X_i)$, c'est-à-dire $\forall \omega \in \Omega$, $Y(\omega) = \min\left( X_1(\omega), \dots, X_N(\omega) \right)$, $\min$ désignant « le plus petit élément de ».
   1. Soit $n \in \N^*$. Calculer $P(Y > n)$. En déduire $P(Y \leqslant n)$, puis $P(Y = n)$.
   2. Reconnaître la loi de $Y$. En déduire $E(Y)$.
"""),
    (103, r"Somme de deux lois de Poisson et loi conditionnelle binomiale", 3, ["probabilites", "variables-aleatoires-discretes", "probabilites-conditionnelles"], r"""
**Remarque** : les questions 1 et 2 sont indépendantes.

Soit $(\Omega, \mathcal{A}, P)$ un espace probabilisé.

1. 1. Soit $(\lambda_1, \lambda_2) \in \left( ]0, +\infty[ \right)^2$. Soit $X_1$ et $X_2$ deux variables aléatoires définies sur $(\Omega, \mathcal{A}, P)$. On suppose que $X_1$ et $X_2$ sont indépendantes et suivent des lois de Poisson, de paramètres respectifs $\lambda_1$ et $\lambda_2$.

      Déterminer la loi de $X_1 + X_2$.
   2. En déduire l'espérance et la variance de $X_1 + X_2$.
2. Soit $p \in ]0, 1]$. Soit $\lambda \in ]0, +\infty[$. Soit $X$ et $Y$ deux variables aléatoires définies sur $(\Omega, \mathcal{A}, P)$.

   On suppose que $Y$ suit une loi de Poisson de paramètre $\lambda$. On suppose que $X(\Omega) = \N$ et que, pour tout $m \in \N$, la loi conditionnelle de $X$ sachant $(Y = m)$ est une loi binomiale de paramètre $(m, p)$.

   Déterminer la loi de $X$.
"""),
    (104, r"Nombre de compartiments restés vides", 2, ["probabilites", "variables-aleatoires-discretes", "denombrement"], r"""
Soit $n$ un entier naturel supérieur ou égal à $3$.

On dispose de $n$ boules numérotées de $1$ à $n$ et d'une boîte formée de trois compartiments identiques également numérotés de $1$ à $3$. On lance simultanément les $n$ boules. Elles viennent toutes se ranger aléatoirement dans les $3$ compartiments. Chaque compartiment peut éventuellement contenir les $n$ boules.

On note $X$ la variable aléatoire qui à chaque expérience aléatoire fait correspondre le nombre de compartiments restés vides.

1. Préciser les valeurs prises par $X$.
2. 1. Déterminer la probabilité $P(X = 2)$.
   2. Finir de déterminer la loi de probabilité de $X$.
3. 1. Calculer $E(X)$.
   2. Déterminer $\displaystyle\lim_{n \to +\infty} E(X)$. Interpréter ce résultat.
"""),
    (105, r"Cent dés dont vingt-cinq sont pipés", 2, ["probabilites", "probabilites-conditionnelles"], r"""
1. Énoncer et démontrer la formule de Bayes pour un système complet d'événements.
2. On dispose de $100$ dés dont $25$ sont pipés (c'est-à-dire truqués). Pour chaque dé pipé, la probabilité d'obtenir le chiffre $6$ lors d'un lancer vaut $\dfrac{1}{2}$.
   1. On tire un dé au hasard parmi les $100$ dés. On lance ce dé et on obtient le chiffre $6$. Quelle est la probabilité que ce dé soit pipé ?
   2. Soit $n \in \N^*$. On tire un dé au hasard parmi les $100$ dés. On lance ce dé $n$ fois et on obtient $n$ fois le chiffre $6$. Quelle est la probabilité $p_n$ que ce dé soit pipé ?
   3. Déterminer $\displaystyle\lim_{n \to +\infty} p_n$. Interpréter ce résultat.
"""),
    (106, r"Sup et inf de deux variables de loi $pq^k$", 3, ["probabilites", "variables-aleatoires-discretes"], r"""
$X$ et $Y$ sont deux variables aléatoires indépendantes et à valeurs dans $\N$. Elles suivent la même loi définie par : $\forall k \in \N$, $P(X = k) = P(Y = k) = pq^k$ où $p \in ]0, 1[$ et $q = 1 - p$.

On considère alors les variables $U$ et $V$ définies par $U = \sup(X, Y)$ et $V = \inf(X, Y)$.

1. Déterminer la loi du couple $(U, V)$.
2. Déterminer la loi marginale de $U$.

   On admet que $V(\Omega) = \N$ et que, $\forall n \in \N$, $P(V = n) = pq^{2n}(1 + q)$.
3. Prouver que $W = V + 1$ suit une loi géométrique. En déduire l'espérance de $V$.
4. $U$ et $V$ sont-elles indépendantes ?
"""),
    (107, r"Tirages successifs dans deux urnes", 2, ["probabilites", "probabilites-conditionnelles"], r"""
On dispose de deux urnes $U_1$ et $U_2$. L'urne $U_1$ contient deux boules blanches et trois boules noires. L'urne $U_2$ contient quatre boules blanches et trois boules noires.

On effectue des tirages successifs dans les conditions suivantes : on choisit une urne au hasard et on tire une boule dans l'urne choisie. On note sa couleur et on la remet dans l'urne d'où elle provient. Si la boule tirée était blanche, le tirage suivant se fait dans l'urne $U_1$. Sinon le tirage suivant se fait dans l'urne $U_2$.

Pour tout $n \in \N^*$, on note $B_n$ l'événement « la boule tirée au $n$-ième tirage est blanche » et on pose $p_n = P(B_n)$.

1. Calculer $p_1$.
2. Prouver que : $\forall n \in \N^*$, $p_{n+1} = -\dfrac{6}{35} p_n + \dfrac{4}{7}$.
3. En déduire, pour tout entier naturel $n$ non nul, la valeur de $p_n$.
"""),
    (108, r"Lois marginales d'un couple et probabilité de $X = Y$", 2, ["probabilites", "variables-aleatoires-discretes"], r"""
Soient $X$ et $Y$ deux variables aléatoires définies sur un même espace probabilisé $(\Omega, \mathcal{A}, P)$ et à valeurs dans $\N$. On suppose que la loi du couple $(X, Y)$ est donnée par :

$$\forall (i, j) \in \N^2, \quad P\left( (X = i) \cap (Y = j) \right) = \frac{1}{e \, 2^{i+1} j!}$$

1. Déterminer les lois de $X$ et de $Y$.
2. 1. Prouver que $1 + X$ suit une loi géométrique et en déduire l'espérance et la variance de $X$.
   2. Déterminer l'espérance et la variance de $Y$.
3. Les variables $X$ et $Y$ sont-elles indépendantes ?
4. Calculer $P(X = Y)$.
"""),
    (109, r"Rang de la première boule blanche", 2, ["probabilites", "variables-aleatoires-discretes", "denombrement"], r"""
Soit $n \in \N^*$. Une urne contient $n$ boules blanches numérotées de $1$ à $n$ et deux boules noires numérotées $1$ et $2$.

On effectue le tirage une à une, sans remise, de toutes les boules de l'urne. On suppose que tous les tirages sont équiprobables.

On note $X$ la variable aléatoire égale au rang d'apparition de la première boule blanche. On note $Y$ la variable aléatoire égale au rang d'apparition de la première boule numérotée $1$.

1. Déterminer la loi de $X$.
2. Déterminer la loi de $Y$.
"""),
    (110, r"Fonction génératrice de la loi de Poisson", 3, ["probabilites", "variables-aleatoires-discretes"], r"""
Soit $(\Omega, \mathcal{A}, P)$ un espace probabilisé.

1. Soit $X$ une variable aléatoire définie sur $(\Omega, \mathcal{A}, P)$ et à valeurs dans $\N$. On considère la série entière $\sum t^n P(X = n)$ de variable réelle $t$. On note $R_X$ son rayon de convergence.
   1. Prouver que $R_X \geqslant 1$.

      On pose $G_X(t) = \displaystyle\sum_{n=0}^{+\infty} t^n P(X = n)$ et on note $D_{G_X}$ l'ensemble de définition de $G_X$. Justifier que $[-1, 1] \subset D_{G_X}$.

      Pour tout réel $t$ fixé de $[-1, 1]$, exprimer $G_X(t)$ sous forme d'une espérance.
   2. Soit $k \in \N$. Exprimer, en justifiant la réponse, $P(X = k)$ en fonction de $G_X^{(k)}(0)$.
2. 1. On suppose que $X$ suit une loi de Poisson de paramètre $\lambda$.

      Déterminer $D_{G_X}$ et, pour tout $t \in D_{G_X}$, calculer $G_X(t)$.
   2. Soit $X$ et $Y$ deux variables aléatoires définies sur un même espace probabilisé, indépendantes et suivant des lois de Poisson de paramètres respectifs $\lambda_1$ et $\lambda_2$.

      Déterminer, en utilisant les questions précédentes, la loi de $X + Y$.
"""),
    (111, r"Lois marginales d'un couple défini par sa loi conjointe", 3, ["probabilites", "variables-aleatoires-discretes"], r"""
On admet, dans cet exercice, que : $\forall q \in \N$, $\forall x \in ]-1, 1[$, $\displaystyle\sum_{k \geqslant q} \binom{k}{q} x^{k-q}$ converge et que $\displaystyle\sum_{k=q}^{+\infty} \binom{k}{q} x^{k-q} = \frac{1}{(1 - x)^{q+1}}$.

Soit $p \in ]0, 1[$. Soit $(\Omega, \mathcal{A}, P)$ un espace probabilisé. Soit $X$ et $Y$ deux variables aléatoires définies sur $(\Omega, \mathcal{A}, P)$ et à valeurs dans $\N$.

On suppose que la loi de probabilité du couple $(X, Y)$ est donnée par :

$$\forall (k, n) \in \N^2, \quad P\left( (X = k) \cap (Y = n) \right) = \begin{cases} \dbinom{n}{k} \left( \dfrac{1}{2} \right)^n p(1 - p)^n & \text{si } k \leqslant n \\[1.6ex] 0 & \text{sinon} \end{cases}$$

1. Vérifier que la famille

   $$\left( P\left( (X = k) \cap (Y = n) \right) \right)_{(k, n) \in \N^2}$$

   est une distribution de probabilités discrète.
2. 1. Déterminer la loi de $Y$.
   2. Prouver que $1 + Y$ suit une loi géométrique.
   3. Déterminer l'espérance de $Y$.
3. Déterminer la loi de $X$.
"""),
    (112, r"Couples et triplets de parties d'un ensemble", 2, ["algebre", "denombrement", "ensembles-applications"], r"""
Soit $n \in \N^*$ et $E$ un ensemble possédant $n$ éléments. On désigne par $\mathcal{P}(E)$ l'ensemble des parties de $E$.

1. Déterminer le nombre $a$ de couples $(A, B) \in \left( \mathcal{P}(E) \right)^2$ tels que $A \subset B$.
2. Déterminer le nombre $b$ de couples $(A, B) \in \left( \mathcal{P}(E) \right)^2$ tels que $A \cap B = \emptyset$.
3. Déterminer le nombre $c$ de triplets $(A, B, C) \in \left( \mathcal{P}(E) \right)^3$ tels que $A$, $B$ et $C$ soient deux à deux disjoints et vérifient $A \cup B \cup C = E$.
"""),
]

EXERCISES = [
    {
        "title": title,
        "statement": statement,
        "difficulty": difficulty,
        "primary_level": "MP",
        "levels": ["MP", "MPI"],
        "topics": topics,
        "source_type": "reproduit",
        "source_reference": f"Banque de l'oral du CCINP, filières MP et MPI, session 2027, exercice {number}",
        "license": "CC-BY-NC-SA-3.0-FR",
        "bank": "ccinp",
        "bank_number": number,
    }
    for number, title, difficulty, topics, statement in BANQUE
]
