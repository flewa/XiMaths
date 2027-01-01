CORRIGES = {
    "Forme exponentielle d'un quotient de nombres complexes": r"""
**1.** On écrit le numérateur et le dénominateur sous forme exponentielle :

$$1 + i = \sqrt{2}\, e^{i\pi/4}, \qquad 1 - i\sqrt{3} = 2\, e^{-i\pi/3}.$$

On divise les modules et on soustrait les arguments :

$$z = \frac{\sqrt{2}}{2}\, e^{i\left(\frac{\pi}{4} + \frac{\pi}{3}\right)} = \frac{1}{\sqrt{2}}\, e^{7i\pi/12}.$$

**2.** Le module de $z^{12}$ est $\left( \dfrac{1}{\sqrt{2}} \right)^{12} = \dfrac{1}{2^6} = \dfrac{1}{64}$. Son argument est $12 \cdot \dfrac{7\pi}{12} = 7\pi$, et $e^{7i\pi} = -1$. Donc $z^{12} = -\dfrac{1}{64}$.
""",
    "Équation du second degré à coefficients complexes": r"""
**Discriminant.**

$$\Delta = (3 + 2i)^2 - 4(5 + i) = 9 + 12i - 4 - 20 - 4i = -15 + 8i.$$

**Racine carrée de $\Delta$.** On cherche $\delta = x + iy$, avec $x, y \in \R$, tel que $\delta^2 = \Delta$. En comparant les parties réelles, les modules et les parties imaginaires,

$$\begin{cases} x^2 - y^2 = -15 \\ x^2 + y^2 = |-15 + 8i| = 17 \\ 2xy = 8. \end{cases}$$

Donc $x^2 = 1$ et $y^2 = 16$, avec $x$ et $y$ de même signe. On prend $\delta = 1 + 4i$.

**Solutions.**

$$z_1 = \frac{3 + 2i + 1 + 4i}{2} = 2 + 3i, \qquad z_2 = \frac{3 + 2i - 1 - 4i}{2} = 1 - i.$$

**Vérification.** $z_1 + z_2 = 3 + 2i$ et $z_1 z_2 = (2 + 3i)(1 - i) = 5 + i$.
""",
    r"Méthode de Héron pour approcher $\sqrt{2}$": r"""
**1.** $u_0 = 1 > 0$, et si $u_n > 0$, alors $u_{n+1} > 0$. Par récurrence, $u_n > 0$ pour tout $n$. Ensuite,

$$u_{n+1} - \sqrt{2} = \frac{u_n^2 - 2\sqrt{2}\, u_n + 2}{2u_n} = \frac{(u_n - \sqrt{2})^2}{2u_n} \geq 0.$$

Donc $u_n \geq \sqrt{2}$ pour tout $n \geq 1$.

**2.** Pour $n \geq 1$, $u_{n+1} - u_n = \dfrac{2 - u_n^2}{2u_n} \leq 0$, car $u_n \geq \sqrt{2}$. La suite $(u_n)_{n \geq 1}$ est décroissante et minorée par $\sqrt{2}$ : elle converge vers un réel $\ell \geq \sqrt{2}$. On passe à la limite dans la relation :

$$\ell = \frac{1}{2}\left( \ell + \frac{2}{\ell} \right), \qquad \text{donc} \qquad \ell^2 = 2, \qquad \ell = \sqrt{2}.$$

**3.** L'égalité a été établie à la question 1. Comme $u_n \geq \sqrt{2} > 1$ pour $n \geq 1$,

$$0 \leq u_{n+1} - \sqrt{2} \leq \frac{1}{2} (u_n - \sqrt{2})^2.$$

L'erreur est à peu près élevée au carré à chaque étape : le nombre de décimales exactes double. Par exemple, $u_3 \approx 1{,}414216$ a déjà cinq décimales exactes.
""",
    "Borne supérieure de l'ensemble des $1/n - 1/m$": r"""
**$A$ est bornée.** Pour $n, m \in \N^*$, $0 < \dfrac{1}{n} \leq 1$ et $0 < \dfrac{1}{m} \leq 1$. Donc $-1 < \dfrac{1}{n} - \dfrac{1}{m} < 1$.

**Borne supérieure.** $1$ est un majorant de $A$. Pour $n = 1$, les éléments $1 - \dfrac{1}{m}$ de $A$ tendent vers $1$ quand $m \to +\infty$ : aucun réel strictement inférieur à $1$ n'est un majorant. Donc $\sup A = 1$.

**Borne inférieure.** Si $a \in A$, alors $-a \in A$, en échangeant $n$ et $m$. Donc $\inf A = -\sup A = -1$.

**Sont-elles atteintes ?** Non. On a montré que $-1 < a < 1$ pour tout $a \in A$. L'ensemble $A$ n'a ni plus grand ni plus petit élément.
""",
    "Intégrale de $x e^{2x}$ par intégration par parties": r"""
On intègre par parties, avec $u(x) = x$ et $v(x) = \dfrac{e^{2x}}{2}$, qui sont de classe $C^1$ sur $[0, 1]$ :

$$\int_0^1 x\, e^{2x}\,\mathrm{d}x = \left[ \frac{x\, e^{2x}}{2} \right]_0^1 - \frac{1}{2} \int_0^1 e^{2x}\,\mathrm{d}x = \frac{e^2}{2} - \frac{1}{2} \left[ \frac{e^{2x}}{2} \right]_0^1.$$

Donc

$$\int_0^1 x\, e^{2x}\,\mathrm{d}x = \frac{e^2}{2} - \frac{e^2 - 1}{4} = \frac{e^2 + 1}{4}.$$
""",
    "Polynôme ayant 1 pour racine double": r"""
**1.** $1$ est racine au moins double de $P$ si et seulement si $P(1) = 0$ et $P'(1) = 0$. Or $P' = 4X^3 + a$. On obtient

$$\begin{cases} 1 + a + b = 0 \\ 4 + a = 0, \end{cases} \qquad \text{donc} \qquad a = -4, \quad b = 3.$$

**2.** $P = X^4 - 4X + 3$ est divisible par $(X - 1)^2 = X^2 - 2X + 1$. On effectue la division :

$$X^4 - 4X + 3 = (X - 1)^2 (X^2 + 2X + 3).$$

Le trinôme $X^2 + 2X + 3$ a pour discriminant $4 - 12 = -8 < 0$ : il est irréductible dans $\R[X]$. C'est la factorisation cherchée.
""",
    "Dérivée $n$-ième par la formule de Leibniz": r"""
On applique la formule de Leibniz au produit de $x \mapsto e^x$, dont toutes les dérivées sont $e^x$, et de $x \mapsto x^2$, dont les dérivées successives sont $2x$, $2$, puis $0$. Pour $n \geq 2$, il ne reste que trois termes :

$$f^{(n)}(x) = \binom{n}{0} x^2 e^x + \binom{n}{1} 2x\, e^x + \binom{n}{2} 2\, e^x = \left( x^2 + 2nx + n(n - 1) \right) e^x.$$

En particulier, $f^{(n)}(0) = n(n - 1)$.
""",
    "Équation diophantienne $21x + 15y = 6$": r"""
$\operatorname{pgcd}(21, 15) = 3$, et $3$ divise $6$ : l'équation a des solutions. On la simplifie par $3$ :

$$7x + 5y = 2.$$

**Solution particulière.** $x = 1$ et $y = -1$ conviennent, car $7 - 5 = 2$.

**Toutes les solutions.** Le couple $(x, y)$ est solution si et seulement si $7x + 5y = 7 \cdot 1 + 5 \cdot (-1)$, c'est-à-dire

$$7(x - 1) = -5(y + 1).$$

Donc $5$ divise $7(x - 1)$. Comme $5$ et $7$ sont premiers entre eux, $5$ divise $x - 1$ d'après le lemme de Gauss. On écrit $x = 1 + 5k$, avec $k \in \Z$, et on obtient $y = -1 - 7k$.

Réciproquement, ces couples conviennent : $7(1 + 5k) + 5(-1 - 7k) = 2$. L'ensemble des solutions est

$$\{ (1 + 5k, \, -1 - 7k) \mid k \in \Z \}.$$
""",
    "Point fixe d'une fonction continue de $[0, 1]$ dans lui-même": r"""
**Existence d'un point fixe.** On pose $g(x) = f(x) - x$ pour $x \in [0, 1]$. La fonction $g$ est continue, et comme $f$ est à valeurs dans $[0, 1]$ :

$$g(0) = f(0) \geq 0, \qquad g(1) = f(1) - 1 \leq 0.$$

D'après le théorème des valeurs intermédiaires, il existe $c \in [0, 1]$ tel que $g(c) = 0$, c'est-à-dire $f(c) = c$.

**Sur $[0, 1[$, le résultat est faux.** On prend

$$f : [0, 1[ \to [0, 1[, \qquad x \mapsto \frac{1 + x}{2}.$$

Elle est continue, et pour $x \in [0, 1[$ on a bien $\dfrac{1}{2} \leq f(x) < 1$. Mais $f(x) = x$ équivaut à $1 + x = 2x$, soit $x = 1$, qui n'est pas dans $[0, 1[$. Cette fonction n'a donc aucun point fixe.

**Où la preuve échoue.** Sans la borne $1$, on ne dispose plus d'un point où $g$ est négative ou nulle.
""",
    r"Linéarisation de $\sin^3 x$ par les formules d'Euler": r"""
**1.** On part de $\sin x = \dfrac{e^{ix} - e^{-ix}}{2i}$ et on développe avec la formule du binôme :

$$\sin^3 x = \frac{e^{3ix} - 3e^{ix} + 3e^{-ix} - e^{-3ix}}{(2i)^3} = \frac{2i \sin(3x) - 6i \sin x}{-8i} = \frac{3 \sin x - \sin(3x)}{4}.$$

**2.** On intègre cette expression :

$$\int_0^{\pi} \sin^3 x\,\mathrm{d}x = \left[ -\frac{3}{4} \cos x + \frac{1}{12} \cos(3x) \right]_0^{\pi} = \left( \frac{3}{4} - \frac{1}{12} \right) - \left( -\frac{3}{4} + \frac{1}{12} \right) = \frac{4}{3}.$$
""",
    r"Somme $\arctan x + \arctan(1/x)$": r"""
**Pour $x > 0$.** On pose $f(x) = \arctan x + \arctan \dfrac{1}{x}$ sur $]0, +\infty[$. Cette fonction est dérivable, et

$$f'(x) = \frac{1}{1 + x^2} + \frac{-1/x^2}{1 + 1/x^2} = \frac{1}{1 + x^2} - \frac{1}{x^2 + 1} = 0.$$

Comme $]0, +\infty[$ est un intervalle, $f$ y est constante, égale à

$$f(1) = 2 \arctan 1 = 2 \cdot \frac{\pi}{4} = \frac{\pi}{2}.$$

**Pour $x < 0$.** La fonction $\arctan$ est impaire. En posant $t = -x > 0$,

$$\arctan x + \arctan \frac{1}{x} = -\left(\arctan t + \arctan \frac{1}{t}\right) = -\frac{\pi}{2}.$$

**Le piège.** La dérivée est nulle sur $\R^*$ tout entier, et pourtant la somme prend deux valeurs. Une fonction de dérivée nulle n'est constante que sur un intervalle, et $\R^*$ n'en est pas un.
""",
    r"Calcul de $\arctan(1/2) + \arctan(1/3)$": r"""
On pose $\alpha = \arctan \dfrac{1}{2}$ et $\beta = \arctan \dfrac{1}{3}$. La formule d'addition donne

$$\tan(\alpha + \beta) = \frac{\frac{1}{2} + \frac{1}{3}}{1 - \frac{1}{2} \cdot \frac{1}{3}} = \frac{5/6}{5/6} = 1.$$

**Il reste à situer l'angle.** La fonction arctangente est strictement croissante, donc $0 < \alpha < \arctan 1 = \dfrac{\pi}{4}$, et de même pour $\beta$. Ainsi $0 < \alpha + \beta < \dfrac{\pi}{2}$. Le seul angle de cet intervalle dont la tangente vaut $1$ est $\dfrac{\pi}{4}$. Donc

$$\arctan \frac{1}{2} + \arctan \frac{1}{3} = \frac{\pi}{4}.$$
""",
    r"Équation $\operatorname{ch} x = 2$ et fonctions hyperboliques": r"""
$\operatorname{ch} x = \dfrac{e^x + e^{-x}}{2}$. On pose $X = e^x > 0$. L'équation s'écrit

$$X + \frac{1}{X} = 4, \qquad \text{c'est-à-dire} \qquad X^2 - 4X + 1 = 0.$$

Le discriminant est $12$, et les racines sont $2 + \sqrt{3}$ et $2 - \sqrt{3}$, toutes deux strictement positives. Donc $x = \ln(2 + \sqrt{3})$ ou $x = \ln(2 - \sqrt{3})$.

Comme $(2 + \sqrt{3})(2 - \sqrt{3}) = 1$, ces deux solutions sont opposées, ce qui est normal puisque $\operatorname{ch}$ est paire. La solution positive est $\ln(2 + \sqrt{3})$.
""",
    "Un nombre pseudo-premier : $2^{340}$ modulo 341": r"""
**1.** $341 = 11 \times 31$.

**2.** On raisonne modulo $11$, puis modulo $31$.

- **Modulo 11.** $11$ est premier et ne divise pas $2$. D'après le petit théorème de Fermat, $2^{10} \equiv 1 \pmod{11}$. Donc $2^{340} = (2^{10})^{34} \equiv 1 \pmod{11}$.
- **Modulo 31.** $2^5 = 32 \equiv 1 \pmod{31}$. Donc $2^{340} = (2^5)^{68} \equiv 1 \pmod{31}$.

Ainsi $11$ et $31$ divisent $2^{340} - 1$. Ils sont premiers entre eux : leur produit $341$ divise $2^{340} - 1$, c'est-à-dire $2^{340} \equiv 1 \pmod{341}$.

L'entier $n = 341$ vérifie donc $2^{n-1} \equiv 1 \pmod n$ sans être premier.
""",
    r"Limite de $1/\sin^2 x - 1/x^2$ en 0": r"""
On réduit au même dénominateur, pour $x$ voisin de $0$ et non nul :

$$\frac{1}{\sin^2 x} - \frac{1}{x^2} = \frac{x^2 - \sin^2 x}{x^2 \sin^2 x}.$$

**Dénominateur.** $\sin x \sim x$, donc $x^2 \sin^2 x \sim x^4$. Il faut développer le numérateur à l'ordre $4$.

**Numérateur.** $\sin x = x - \dfrac{x^3}{6} + o(x^4)$, donc $\sin^2 x = x^2 - \dfrac{x^4}{3} + o(x^4)$. Ainsi $x^2 - \sin^2 x = \dfrac{x^4}{3} + o(x^4) \sim \dfrac{x^4}{3}$.

Le quotient est équivalent à $\dfrac{1}{3}$ : la limite est $\dfrac{1}{3}$.
""",
    r"Développement limité de $\ln(1 + \sin x)$ à l'ordre 3": r"""
On compose les développements limités en $0$

$$\sin x = x - \frac{x^3}{6} + o(x^3) \qquad \text{et} \qquad \ln(1 + u) = u - \frac{u^2}{2} + \frac{u^3}{3} + o(u^3).$$

Avec $u = \sin x$, qui tend vers $0$, on calcule à l'ordre $3$ :

$$u = x - \frac{x^3}{6} + o(x^3), \qquad u^2 = x^2 + o(x^3), \qquad u^3 = x^3 + o(x^3).$$

Donc

$$\ln(1 + \sin x) = x - \frac{x^3}{6} - \frac{x^2}{2} + \frac{x^3}{3} + o(x^3) = x - \frac{x^2}{2} + \frac{x^3}{6} + o(x^3).$$

Le coefficient de $x^3$ est $\dfrac{1}{6}$.
""",
    "Image réciproque, image directe et intersection": r"""
**1.** Soit $x \in E$. On raisonne par équivalences :

$$x \in f^{-1}(A \cap B) \iff f(x) \in A \text{ et } f(x) \in B \iff x \in f^{-1}(A) \cap f^{-1}(B).$$

**2.** Soit $y \in f(C \cap D)$. Il existe $x \in C \cap D$ tel que $y = f(x)$. Comme $x \in C$, $y \in f(C)$. Comme $x \in D$, $y \in f(D)$. Donc $y \in f(C) \cap f(D)$.

**Exemple d'inclusion stricte.** Soient $f : \R \to \R$, $x \mapsto x^2$, $C = \{-1\}$ et $D = \{1\}$. Alors $f(C \cap D) = f(\varnothing) = \varnothing$, mais $f(C) \cap f(D) = \{1\}$.

**3.** On suppose $f$ injective. Soit $y \in f(C) \cap f(D)$. Il existe $c \in C$ et $d \in D$ tels que $y = f(c) = f(d)$. Par injectivité, $c = d$. Cet élément est dans $C \cap D$, donc $y \in f(C \cap D)$. Avec l'inclusion de la question 2, on obtient l'égalité.
""",
    r"Relation d'équivalence $x - y \in \Z$": r"""
**1.**

- **Réflexive.** $x - x = 0 \in \Z$.
- **Symétrique.** Si $x - y \in \Z$, alors $y - x = -(x - y) \in \Z$.
- **Transitive.** Si $x - y \in \Z$ et $y - z \in \Z$, alors $x - z = (x - y) + (y - z) \in \Z$.

$\mathcal{R}$ est donc une relation d'équivalence.

**2. Existence.** Soit $x \in \R$. On pose $y = x - \lfloor x \rfloor$. Alors $y \in [0, 1[$ et $x - y = \lfloor x \rfloor \in \Z$ : $y$ est dans la classe de $x$.

**Unicité.** Soient $y, y' \in [0, 1[$ dans une même classe. Alors $y - y' \in \Z$ et $-1 < y - y' < 1$. Le seul entier de cet intervalle est $0$, donc $y = y'$.
""",
    "Nombre de chemins monotones dans une grille": r"""
Pour aller de $(0, 0)$ à $(6, 4)$, il faut faire $6$ pas $(1, 0)$ et $4$ pas $(0, 1)$, dans un ordre quelconque : $10$ pas en tout.

Un chemin est déterminé par la position des $4$ pas $(0, 1)$ parmi les $10$, et toute position convient. Le nombre de chemins est donc

$$\binom{10}{4} = \frac{10 \times 9 \times 8 \times 7}{4 \times 3 \times 2 \times 1} = 210.$$
""",
    r"Générateurs du groupe $\Z/12\Z$": r"""
La classe $\overline{k}$ engendre $\Z/12\Z$ si et seulement si $k$ est premier avec $12$.

**Pourquoi.** $\overline{k}$ engendre le groupe si et seulement si $\overline{1}$ est un multiple de $\overline{k}$, c'est-à-dire s'il existe $u, v \in \Z$ tels que $ku + 12v = 1$. D'après le théorème de Bézout, cela équivaut à $\operatorname{pgcd}(k, 12) = 1$.

Les entiers de $\{0, \dots, 11\}$ premiers avec $12 = 2^2 \times 3$ sont ceux qui ne sont divisibles ni par $2$ ni par $3$ : $1$, $5$, $7$ et $11$. Les générateurs sont donc $\overline{1}, \overline{5}, \overline{7}, \overline{11}$. Il y en a $4$.
""",
    "Dernier chiffre de $7^{2026}$": r"""
Le chiffre des unités est le reste modulo $10$. On calcule

$$7^2 = 49 \equiv -1 \pmod{10}, \qquad \text{donc} \qquad 7^4 \equiv 1 \pmod{10}.$$

On divise l'exposant par $4$ : $2026 = 4 \times 506 + 2$. Donc

$$7^{2026} = (7^4)^{506} \times 7^2 \equiv 49 \equiv 9 \pmod{10}.$$

Le chiffre des unités de $7^{2026}$ est $9$.
""",
    "Nombre d'anagrammes du mot MISSISSIPPI": r"""
Le mot a $11$ lettres : $4$ fois I, $4$ fois S, $2$ fois P et $1$ fois M.

On place les lettres une sorte après l'autre. On choisit les $4$ places des I parmi $11$, puis les $4$ places des S parmi les $7$ restantes, puis les $2$ places des P parmi les $3$ restantes. La lettre M prend la dernière place. Le nombre de mots est

$$\binom{11}{4} \binom{7}{4} \binom{3}{2} = 330 \times 35 \times 3 = 34\,650.$$

C'est aussi $\dfrac{11!}{4!\, 4!\, 2!}$ : parmi les $11!$ ordres possibles, ceux qui échangent des lettres identiques donnent le même mot.
""",
    "Équation différentielle $y' + 2xy = 2x$": r"""
**Équation homogène.** Une primitive de $x \mapsto 2x$ est $x \mapsto x^2$. Les solutions de $y' + 2xy = 0$ sur $\R$ sont les fonctions $x \mapsto C e^{-x^2}$, avec $C \in \R$.

**Solution particulière.** La fonction constante égale à $1$ convient : sa dérivée est nulle et $2x \cdot 1 = 2x$.

**Solution générale.** Les solutions sur $\R$ sont les fonctions

$$y(x) = 1 + C e^{-x^2}, \qquad C \in \R.$$

**Condition initiale.** $y(0) = 1 + C = 0$ donne $C = -1$. La solution cherchée est

$$y(x) = 1 - e^{-x^2}, \qquad \text{et} \qquad y(1) = 1 - \frac{1}{e}.$$

**Réflexe utile.** Avant de faire varier la constante, on cherche une solution évidente : ici, le second membre est exactement le coefficient de $y$.
""",
    "Formule de Bayes : fiabilité d'un test de dépistage": r"""
On note $M$ l'évènement « la personne est malade » et $T$ l'évènement « le test est positif ». L'énoncé donne $P(M) = 0{,}01$, $P(T \mid M) = 0{,}99$ et $P(T \mid \overline{M}) = 0{,}05$.

D'après la formule des probabilités totales,

$$P(T) = 0{,}01 \times 0{,}99 + 0{,}99 \times 0{,}05 = 0{,}0099 + 0{,}0495 = 0{,}0594.$$

La formule de Bayes donne

$$P(M \mid T) = \frac{P(M)\, P(T \mid M)}{P(T)} = \frac{0{,}0099}{0{,}0594} = \frac{1}{6}.$$

Une personne dont le test est positif n'a qu'une chance sur six d'être malade. La maladie est rare : les $5\,\%$ de faux positifs parmi les personnes saines sont bien plus nombreux que les malades.
""",
    "Intégrale de $1/(x^2 + x + 1)$ sur $[0, 1]$": r"""
On met le dénominateur sous forme canonique : $x^2 + x + 1 = \left( x + \dfrac{1}{2} \right)^2 + \dfrac{3}{4}$. Une primitive de $\dfrac{1}{u^2 + a^2}$ est $\dfrac{1}{a} \arctan \dfrac{u}{a}$. Avec $a = \dfrac{\sqrt{3}}{2}$,

$$\int_0^1 \frac{\mathrm{d}x}{x^2 + x + 1} = \left[ \frac{2}{\sqrt{3}} \arctan\left( \frac{2x + 1}{\sqrt{3}} \right) \right]_0^1 = \frac{2}{\sqrt{3}} \left( \arctan \sqrt{3} - \arctan \frac{1}{\sqrt{3}} \right).$$

Donc l'intégrale vaut $\dfrac{2}{\sqrt{3}} \left( \dfrac{\pi}{3} - \dfrac{\pi}{6} \right) = \dfrac{\pi}{3\sqrt{3}}$.
""",
    r"Encadrement de $\ln(1 + x)$ par les accroissements finis": r"""
**1.** Soit $x > 0$. La fonction $\ln$ est continue sur $[1, 1 + x]$ et dérivable sur $]1, 1 + x[$. D'après le théorème des accroissements finis, il existe $c \in \, ]1, 1 + x[$ tel que

$$\ln(1 + x) = \ln(1 + x) - \ln 1 = \frac{x}{c}.$$

Comme $1 < c < 1 + x$ et $x > 0$, $\dfrac{x}{1 + x} < \dfrac{x}{c} < x$. C'est l'encadrement demandé.

**2.** On applique l'encadrement à $x = \dfrac{1}{n}$, puis on multiplie par $n$ :

$$\frac{n}{n + 1} < n \ln\left( 1 + \frac{1}{n} \right) < 1.$$

D'après le théorème des gendarmes, $n \ln\left( 1 + \dfrac{1}{n} \right) \to 1$. L'exponentielle est continue, donc

$$\left( 1 + \frac{1}{n} \right)^n = \exp\left( n \ln\left( 1 + \frac{1}{n} \right) \right) \longrightarrow e.$$
""",
    r"Somme des $k \binom{n}{k}$": r"""
Pour $1 \leq k \leq n$, on a

$$k \binom{n}{k} = \frac{n!}{(k-1)!\,(n-k)!} = n \cdot \frac{(n-1)!}{(k-1)!\,\big((n-1) - (k-1)\big)!} = n \binom{n-1}{k-1}.$$

Le terme $k = 0$ est nul. En posant $j = k - 1$, puis avec la formule du binôme,

$$\sum_{k=0}^{n} k \binom{n}{k} = n \sum_{j=0}^{n-1} \binom{n-1}{j} = n\, 2^{n-1}.$$

**Autre méthode.** On dérive l'égalité $(1 + x)^n = \displaystyle\sum_{k=0}^{n} \binom{n}{k} x^k$ :

$$n (1 + x)^{n-1} = \sum_{k=1}^{n} k \binom{n}{k} x^{k-1}.$$

Pour $x = 1$, on retrouve $n\, 2^{n-1}$.
""",
    "Somme télescopique de $1/(k(k+1)(k+2))$": r"""
On remarque que

$$\frac{1}{k(k + 1)} - \frac{1}{(k + 1)(k + 2)} = \frac{(k + 2) - k}{k(k + 1)(k + 2)} = \frac{2}{k(k + 1)(k + 2)}.$$

La somme est donc télescopique :

$$S_n = \frac{1}{2} \sum_{k=1}^{n} \left( \frac{1}{k(k + 1)} - \frac{1}{(k + 1)(k + 2)} \right) = \frac{1}{2} \left( \frac{1}{2} - \frac{1}{(n + 1)(n + 2)} \right) = \frac{1}{4} - \frac{1}{2(n + 1)(n + 2)}.$$

**Vérification.** Pour $n = 1$, on trouve $\dfrac{1}{4} - \dfrac{1}{12} = \dfrac{1}{6}$, qui est bien $\dfrac{1}{1 \cdot 2 \cdot 3}$.
""",
    "Vitesse de convergence de $(1 + 1/n)^n$ vers $e$": r"""
On passe à l'exponentielle et on développe le logarithme à l'ordre $2$ :

$$\left( 1 + \frac{1}{n} \right)^n = \exp\left( n \ln\left( 1 + \frac{1}{n} \right) \right), \qquad n \ln\left( 1 + \frac{1}{n} \right) = 1 - \frac{1}{2n} + o\left( \frac{1}{n} \right).$$

Donc

$$\left( 1 + \frac{1}{n} \right)^n = e \cdot \exp\left( -\frac{1}{2n} + o\left( \frac{1}{n} \right) \right) = e \left( 1 - \frac{1}{2n} + o\left( \frac{1}{n} \right) \right).$$

Ainsi $n \left( e - \left( 1 + \dfrac{1}{n} \right)^n \right) = \dfrac{e}{2} + o(1)$, et la limite est $\dfrac{e}{2}$.

L'écart avec $e$ est de l'ordre de $\dfrac{e}{2n}$ : la convergence est lente.
""",
    "Équation différentielle à racine double $y'' + 2y' + y = 0$": r"""
**Équation caractéristique.** $r^2 + 2r + 1 = (r + 1)^2$ a pour racine double $-1$. Les solutions sont

$$y(x) = (A + Bx)\, e^{-x}, \qquad (A, B) \in \R^2.$$

**Conditions initiales.** $y(0) = A = 1$. De plus, $y'(x) = (B - A - Bx)\, e^{-x}$, donc $y'(0) = B - A = 0$ et $B = 1$. La solution cherchée est

$$y(x) = (1 + x)\, e^{-x}, \qquad \text{et} \qquad y(1) = \frac{2}{e}.$$
""",
    r"Équation différentielle $y'' + y = \cos x$ : la résonance": r"""
**Équation homogène.** L'équation caractéristique $r^2 + 1 = 0$ a pour racines $i$ et $-i$. Les solutions de $y'' + y = 0$ sont les fonctions $x \mapsto A \cos x + B \sin x$, avec $A, B \in \R$.

**Solution particulière.** Le second membre $\cos x$ est lui-même solution de l'équation homogène : c'est la résonance. On cherche donc une solution avec un facteur $x$, sous la forme $y_p(x) = \lambda x \sin x$. On a

$$y_p''(x) = \lambda (2 \cos x - x \sin x), \qquad \text{donc} \qquad y_p''(x) + y_p(x) = 2\lambda \cos x.$$

Il suffit de prendre $\lambda = \dfrac{1}{2}$.

**Solution générale.** $y(x) = A \cos x + B \sin x + \dfrac{x \sin x}{2}$.

**Conditions initiales.** $y(0) = A = 0$. De plus $y'(x) = -A \sin x + B \cos x + \dfrac{\sin x + x \cos x}{2}$, donc $y'(0) = B = 0$. La solution est

$$y(x) = \frac{x \sin x}{2}, \qquad \text{et} \qquad y\left(\frac{\pi}{2}\right) = \frac{\pi}{4}.$$

**Ce que dit le résultat.** L'amplitude $\dfrac{x}{2}$ croît sans limite : le système est excité à sa propre fréquence.
""",
    r"Noyau et image d'une application linéaire de $\R^3$": r"""
**Noyau.** $f(x, y, z) = 0$ équivaut à $y = -x$, $z = -y = x$ et $x - z = 0$, qui est alors vérifiée. Donc $\operatorname{Ker} f = \operatorname{Vect}\big((1, -1, 1)\big)$ : le vecteur $(1, -1, 1)$ en forme une base.

**Rang.** D'après le théorème du rang, $\operatorname{rg} f = 3 - 1 = 2$.

**Image.** Soit $(a, b, c) = (x + y, y + z, x - z)$. On remarque que $a - b = x - z = c$. Donc $\operatorname{Im} f$ est incluse dans le plan d'équation $a - b - c = 0$. Ces deux espaces sont de dimension $2$ : ils sont égaux. Une équation de l'image est

$$a - b - c = 0.$$
""",
    "Rang d'une matrice selon un paramètre": r"""
On calcule le déterminant. En ajoutant les colonnes $2$ et $3$ à la première, puis en factorisant $a + 2$ :

$$\det A = (a + 2) \begin{vmatrix} 1 & 1 & a \\ 1 & a & 1 \\ 1 & 1 & 1 \end{vmatrix} = (a + 2) \begin{vmatrix} 1 & 1 & a \\ 0 & a - 1 & 1 - a \\ 0 & 0 & 1 - a \end{vmatrix} = -(a + 2)(a - 1)^2.$$

- **Si $a \neq 1$ et $a \neq -2$**, le déterminant n'est pas nul : $\operatorname{rg} A = 3$.
- **Si $a = 1$**, tous les coefficients valent $1$ : $\operatorname{rg} A = 1$.
- **Si $a = -2$**, le déterminant est nul, donc $\operatorname{rg} A \leq 2$. Les deux premières lignes $(1, 1, -2)$ et $(1, -2, 1)$ ne sont pas colinéaires : $\operatorname{rg} A = 2$.
""",
    "Puissance $n$-ième d'une matrice par la formule du binôme": r"""
On écrit $A = 2I_2 + N$, avec $N = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$. On a $N^2 = 0$, et $N$ commute avec $2I_2$ : la formule du binôme s'applique. Il ne reste que les deux premiers termes :

$$A^n = \sum_{k=0}^{n} \binom{n}{k} N^k (2I_2)^{n-k} = 2^n I_2 + n\, 2^{n-1} N = \begin{pmatrix} 2^n & n\, 2^{n-1} \\ 0 & 2^n \end{pmatrix}.$$

Le coefficient en position $(1, 2)$ est $n\, 2^{n-1}$.
""",
    "Nature et aire de la conique $x^2 + xy + y^2 = 1$": r"""
**Nature.** La forme quadratique $x^2 + xy + y^2$ a pour matrice $\begin{pmatrix} 1 & 1/2 \\ 1/2 & 1 \end{pmatrix}$, symétrique réelle. Ses valeurs propres sont $\dfrac{3}{2}$, associée à $(1, 1)$, et $\dfrac{1}{2}$, associée à $(1, -1)$.

Dans le repère orthonormé dirigé par $\dfrac{1}{\sqrt{2}}(1, 1)$ et $\dfrac{1}{\sqrt{2}}(1, -1)$, de coordonnées $(X, Y)$, l'équation devient

$$\frac{3}{2} X^2 + \frac{1}{2} Y^2 = 1.$$

Les deux valeurs propres sont strictement positives : la courbe est une ellipse, de centre $O$. Ses axes de symétrie sont les droites $y = x$ et $y = -x$.

**Aire.** Les demi-axes sont $a = \sqrt{\dfrac{2}{3}}$ et $b = \sqrt{2}$. L'aire du domaine est

$$\pi a b = \pi \sqrt{\frac{4}{3}} = \frac{2\pi}{\sqrt{3}}.$$
""",
    "Intégrale de $1/(x^2 - 1)$ par décomposition en éléments simples": r"""
On décompose en éléments simples :

$$\frac{1}{x^2 - 1} = \frac{1}{(x - 1)(x + 1)} = \frac{1}{2} \left( \frac{1}{x - 1} - \frac{1}{x + 1} \right).$$

Sur $[2, 3]$, $x - 1$ et $x + 1$ sont strictement positifs. Donc

$$\int_2^3 \frac{\mathrm{d}x}{x^2 - 1} = \frac{1}{2} \left[ \ln \frac{x - 1}{x + 1} \right]_2^3 = \frac{1}{2} \left( \ln \frac{1}{2} - \ln \frac{1}{3} \right) = \frac{1}{2} \ln \frac{3}{2}.$$
""",
    "Longueur de l'astroïde": r"""
On calcule $x'(t) = -3 \cos^2 t \sin t$ et $y'(t) = 3 \sin^2 t \cos t$. Donc

$$x'(t)^2 + y'(t)^2 = 9 \cos^2 t \sin^2 t\, (\cos^2 t + \sin^2 t) = 9 \cos^2 t \sin^2 t,$$

et $\sqrt{x'(t)^2 + y'(t)^2} = 3\, |\cos t \sin t|$. Il ne faut pas oublier la valeur absolue.

La fonction $t \mapsto |\cos t \sin t|$ est $\dfrac{\pi}{2}$-périodique. La longueur est donc quatre fois celle de l'arc correspondant à $\left[0, \dfrac{\pi}{2}\right]$, où le produit est positif :

$$L = 4 \int_0^{\pi/2} 3 \cos t \sin t\,\mathrm{d}t = 12 \left[ \frac{\sin^2 t}{2} \right]_0^{\pi/2} = 6.$$
""",
    "Somme de la série de terme général $(n + 1)/n!$": r"""
On sépare la somme en deux séries, dont on vérifie la convergence :

$$\frac{n + 1}{n!} = \frac{n}{n!} + \frac{1}{n!}.$$

- $\displaystyle\sum_{n=0}^{+\infty} \frac{1}{n!} = e$.
- Le terme $\dfrac{n}{n!}$ est nul pour $n = 0$ et vaut $\dfrac{1}{(n - 1)!}$ pour $n \geq 1$. Donc $\displaystyle\sum_{n=0}^{+\infty} \frac{n}{n!} = \sum_{n=1}^{+\infty} \frac{1}{(n - 1)!} = e$.

Les deux séries convergent, et la somme cherchée vaut $e + e = 2e$.
""",
    "Convergence simple mais non uniforme de $nx e^{-nx}$": r"""
**1.** Pour $x = 0$, $f_n(0) = 0$. Pour $x > 0$, $nx \to +\infty$ quand $n \to +\infty$, donc $nx\, e^{-nx} \to 0$ par croissances comparées. La suite $(f_n)$ converge simplement vers la fonction nulle.

**2.** On pose $u = nx$. Quand $x$ décrit $[0, +\infty[$, $u$ aussi, donc $\displaystyle\sup_{x \geq 0} f_n(x) = \sup_{u \geq 0} u e^{-u}$. La dérivée de $u \mapsto u e^{-u}$ est $(1 - u) e^{-u}$ : le maximum est atteint en $u = 1$ et vaut $\dfrac{1}{e}$.

Ainsi $\displaystyle\sup_{x \geq 0} |f_n(x) - 0| = \frac{1}{e}$ ne tend pas vers $0$ : la convergence n'est pas uniforme sur $[0, +\infty[$.

**3.** Soit $a > 0$. La fonction $f_n$ est décroissante sur $\left[ \dfrac{1}{n}, +\infty \right[$. Dès que $n \geq \dfrac{1}{a}$, elle l'est sur $[a, +\infty[$, donc

$$\sup_{x \geq a} |f_n(x)| = f_n(a) \xrightarrow[n \to +\infty]{} 0.$$

La convergence est uniforme sur $[a, +\infty[$.
""",
    "Somme des $1/n^2$ par une série de Fourier": r"""
**1.** $f$ est paire : $b_n = 0$ pour tout $n$. Ensuite,

$$a_0 = \frac{1}{2\pi} \int_{-\pi}^{\pi} x^2\,\mathrm{d}x = \frac{\pi^2}{3}.$$

Pour $n \geq 1$, deux intégrations par parties donnent

$$a_n = \frac{2}{\pi} \int_0^{\pi} x^2 \cos(nx)\,\mathrm{d}x = -\frac{4}{\pi n} \int_0^{\pi} x \sin(nx)\,\mathrm{d}x = \frac{4}{\pi n} \cdot \frac{\pi \cos(n\pi)}{n} = \frac{4(-1)^n}{n^2}.$$

**2.** $f$ est continue sur $\R$, car $f(-\pi) = f(\pi)$, et de classe $C^1$ par morceaux. D'après le théorème de Dirichlet, sa série de Fourier converge vers $f$ en tout point : pour tout $x \in [-\pi, \pi]$,

$$x^2 = \frac{\pi^2}{3} + 4 \sum_{n=1}^{+\infty} \frac{(-1)^n}{n^2} \cos(nx).$$

**3.** On prend $x = \pi$, où $\cos(n\pi) = (-1)^n$ :

$$\pi^2 = \frac{\pi^2}{3} + 4 \sum_{n=1}^{+\infty} \frac{1}{n^2}, \qquad \text{donc} \qquad \sum_{n=1}^{+\infty} \frac{1}{n^2} = \frac{\pi^2}{6}.$$
""",
    "Série de Leibniz : somme des $(-1)^n/(2n + 1)$": r"""
**1.** Pour $t \in [0, 1]$, la somme géométrique de raison $-t^2 \neq 1$ donne

$$\sum_{n=0}^{N} (-1)^n t^{2n} = \frac{1 - (-t^2)^{N+1}}{1 + t^2}.$$

On intègre sur $[0, 1]$. La somme est finie, et $\displaystyle\int_0^1 t^{2n}\,\mathrm{d}t = \frac{1}{2n + 1}$ : on obtient la formule demandée.

**2.** On sépare l'intégrale :

$$\sum_{n=0}^{N} \frac{(-1)^n}{2n + 1} = \int_0^1 \frac{\mathrm{d}t}{1 + t^2} - \int_0^1 \frac{(-t^2)^{N+1}}{1 + t^2}\,\mathrm{d}t.$$

La première intégrale vaut $\arctan 1 = \dfrac{\pi}{4}$. La seconde se majore :

$$\left| \int_0^1 \frac{(-t^2)^{N+1}}{1 + t^2}\,\mathrm{d}t \right| \leq \int_0^1 t^{2N+2}\,\mathrm{d}t = \frac{1}{2N + 3} \xrightarrow[N \to +\infty]{} 0.$$

La série converge donc, et $\displaystyle\sum_{n=0}^{+\infty} \frac{(-1)^n}{2n + 1} = \frac{\pi}{4}$.
""",
    r"Fonction Gamma : relation fonctionnelle et $\Gamma(5/2)$": r"""
**1.** Soit $x > 0$. La fonction $t \mapsto t^{x-1} e^{-t}$ est continue et positive sur $]0, +\infty[$.

- En $0$, elle est équivalente à $t^{x-1} = \dfrac{1}{t^{1-x}}$, avec $1 - x < 1$ : elle est intégrable sur $]0, 1]$.
- En $+\infty$, $t^2 \cdot t^{x-1} e^{-t} \to 0$, donc elle est négligeable devant $\dfrac{1}{t^2}$ : elle est intégrable sur $[1, +\infty[$.

**2.** On intègre par parties $\Gamma(x + 1) = \displaystyle\int_0^{+\infty} t^x e^{-t}\,\mathrm{d}t$. Le crochet $\left[ -t^x e^{-t} \right]_0^{+\infty}$ est nul, car $x > 0$. Donc

$$\Gamma(x + 1) = \int_0^{+\infty} x\, t^{x-1} e^{-t}\,\mathrm{d}t = x\, \Gamma(x).$$

De plus, $\Gamma(1) = \displaystyle\int_0^{+\infty} e^{-t}\,\mathrm{d}t = 1 = 0!$. Si $\Gamma(n) = (n - 1)!$, alors $\Gamma(n + 1) = n\, \Gamma(n) = n!$. Par récurrence, $\Gamma(n + 1) = n!$ pour tout $n \in \N$.

**3.** On pose $t = u^2$, changement de variable de classe $C^1$, bijectif de $]0, +\infty[$ sur lui-même, avec $\mathrm{d}t = 2u\,\mathrm{d}u$ :

$$\Gamma\left(\tfrac{1}{2}\right) = \int_0^{+\infty} \frac{e^{-t}}{\sqrt{t}}\,\mathrm{d}t = \int_0^{+\infty} \frac{e^{-u^2}}{u}\, 2u\,\mathrm{d}u = 2 \cdot \frac{\sqrt{\pi}}{2} = \sqrt{\pi}.$$

On applique deux fois la relation de la question 2 :

$$\Gamma\left(\tfrac{5}{2}\right) = \tfrac{3}{2}\, \Gamma\left(\tfrac{3}{2}\right) = \tfrac{3}{2} \cdot \tfrac{1}{2}\, \Gamma\left(\tfrac{1}{2}\right) = \frac{3\sqrt{\pi}}{4}.$$
""",
    "Un groupe d'ordre premier est cyclique": r"""
Comme $p$ est premier, $p \geq 2$ : $G$ contient au moins un élément $x$ différent du neutre $e$. On montre que tout élément de cette sorte engendre $G$.

Soit $H = \langle x \rangle$ le sous-groupe engendré par $x$. D'après le théorème de Lagrange, l'ordre de $H$ divise $p$, qui est premier. Il vaut donc $1$ ou $p$.

Or $H$ contient $e$ et $x$, qui sont distincts : l'ordre de $H$ n'est pas $1$. Il est donc égal à $p$, et $H = G$.

Ainsi $G$ est engendré par $x$ : il est cyclique, et tout élément autre que le neutre l'engendre.
""",
    r"Série de terme général $\ln(1 + (-1)^n/\sqrt{n})$": r"""
Comme $\dfrac{(-1)^n}{\sqrt{n}} \to 0$, on développe le logarithme à l'ordre $2$ :

$$u_n = \frac{(-1)^n}{\sqrt{n}} - \frac{1}{2n} + O\left( \frac{1}{n^{3/2}} \right).$$

- La série de terme général $\dfrac{(-1)^n}{\sqrt{n}}$ converge, d'après le théorème des séries alternées.
- La série de terme général $-\dfrac{1}{2n}$ diverge : c'est un multiple de la série harmonique.
- La série dont le terme général est un $O\left( \dfrac{1}{n^{3/2}} \right)$ converge absolument.

La somme de deux séries convergentes et d'une série divergente diverge. Donc $\sum u_n$ diverge, et ses sommes partielles tendent vers $-\infty$.

**L'équivalent ne suffit pas** : le théorème de comparaison par équivalents demande des termes de signe constant. Ici, le signe alterne. Le terme $-\dfrac{1}{2n}$, négligeable devant $\dfrac{(-1)^n}{\sqrt{n}}$, est justement celui qui fait diverger la série.
""",
    "Somme de la série entière de terme général $x^n/(n(n + 1))$": r"""
**1.** Pour $x \neq 0$, $\left| \dfrac{x^{n+1}}{(n + 1)(n + 2)} \cdot \dfrac{n(n + 1)}{x^n} \right| = \dfrac{n}{n + 2} |x| \to |x|$. Le rayon de convergence est $R = 1$.

**2.** On décompose $\dfrac{1}{n(n + 1)} = \dfrac{1}{n} - \dfrac{1}{n + 1}$. Pour $0 < |x| < 1$, les deux séries convergent :

$$\sum_{n=1}^{+\infty} \frac{x^n}{n} = -\ln(1 - x), \qquad \sum_{n=1}^{+\infty} \frac{x^n}{n + 1} = \frac{1}{x} \sum_{m=2}^{+\infty} \frac{x^m}{m} = \frac{-\ln(1 - x) - x}{x}.$$

Par différence,

$$S(x) = -\ln(1 - x) + \frac{\ln(1 - x)}{x} + 1 = 1 + \frac{(1 - x) \ln(1 - x)}{x}.$$

**3.** $S\left(\frac{1}{2}\right) = 1 + \ln \dfrac{1}{2} = 1 - \ln 2$.
""",
    "Intégrale à paramètre et arctangente": r"""
**1.** On pose $h(x, t) = e^{-t} \dfrac{\sin(xt)}{t}$ pour $t > 0$.

- Comme $|\sin(xt)| \leq |x| t$, on a $|h(x, t)| \leq |x| e^{-t}$ : la fonction $t \mapsto h(x, t)$ est intégrable, et $F$ est définie sur $\R$.
- $h$ admet une dérivée partielle $\dfrac{\partial h}{\partial x}(x, t) = e^{-t} \cos(xt)$, continue en $x$, et $\left| \dfrac{\partial h}{\partial x}(x, t) \right| \leq e^{-t}$, qui est intégrable et ne dépend pas de $x$.

D'après le théorème de dérivation sous l'intégrale, $F$ est de classe $C^1$ sur $\R$.

**2.** Pour tout $x \in \R$,

$$F'(x) = \int_0^{+\infty} e^{-t} \cos(xt)\,\mathrm{d}t = \operatorname{Re} \int_0^{+\infty} e^{(-1 + ix)t}\,\mathrm{d}t = \operatorname{Re} \frac{1}{1 - ix} = \frac{1}{1 + x^2}.$$

Comme $F(0) = 0$, $F(x) = \arctan x$.

**3.** $F(1) = \arctan 1 = \dfrac{\pi}{4}$.
""",
    r"Deux normes non équivalentes sur $\R[X]$": r"""
**1. $N_1$.** Les sommes sont finies. L'homogénéité et l'inégalité triangulaire viennent de celles de la valeur absolue, coefficient par coefficient. Si $N_1(P) = 0$, tous les coefficients de $P$ sont nuls.

**$N_\infty$.** $P$ est continue sur le segment $[0, 1]$, donc bornée. L'homogénéité et l'inégalité triangulaire sont celles de la borne supérieure. Si $N_\infty(P) = 0$, $P$ est nulle sur $[0, 1]$ : elle a une infinité de racines, donc $P = 0$.

**Comparaison.** Pour $x \in [0, 1]$, $|P(x)| \leq \displaystyle\sum_k |a_k| x^k \leq \sum_k |a_k| = N_1(P)$. Donc $N_\infty \leq N_1$.

**2.** Soit $P_n = (1 - X)^n$. Pour $x \in [0, 1]$, $0 \leq P_n(x) \leq 1$, et $P_n(0) = 1$. Donc $N_\infty(P_n) = 1$. D'autre part,

$$N_1(P_n) = \sum_{k=0}^{n} \binom{n}{k} = 2^n.$$

Le quotient $\dfrac{N_1(P_n)}{N_\infty(P_n)} = 2^n$ n'est pas majoré : il n'existe pas de constante $C$ telle que $N_1 \leq C N_\infty$. Les deux normes ne sont pas équivalentes.
""",
    "La distance à un fermé est atteinte en dimension finie": r"""
On pose $\delta = d(a, F)$, qui est fini car $F$ n'est pas vide.

**Une suite minimisante.** Par définition de la borne inférieure, pour tout $n \in \N$, il existe $y_n \in F$ tel que

$$\delta \leq \|a - y_n\| \leq \delta + \frac{1}{n + 1}.$$

**Une sous-suite convergente.** $\|y_n\| \leq \|a\| + \|a - y_n\| \leq \|a\| + \delta + 1$ : la suite $(y_n)$ est bornée. Comme $E$ est de dimension finie, elle admet, d'après le théorème de Bolzano-Weierstrass, une sous-suite $(y_{\varphi(n)})$ qui converge vers un vecteur $y_0 \in E$.

**Conclusion.** $F$ est fermé et les $y_{\varphi(n)}$ sont dans $F$, donc $y_0 \in F$. La norme est continue : on passe à la limite dans l'encadrement, et $\|a - y_0\| = \delta = d(a, F)$.
""",
    "Nombre moyen de lancers pour obtenir deux 6 consécutifs": r"""
On note $T$ le nombre de lancers.

**L'espérance est finie.** On groupe les lancers deux par deux. Chaque groupe donne deux 6 avec la probabilité $\dfrac{1}{36}$, indépendamment des autres. Donc $P(T > 2n) \leq \left(\dfrac{35}{36}\right)^n$, et la série $\sum P(T > n)$ converge.

**Deux situations.** On note $E_0$ le nombre moyen de lancers restants quand le dernier lancer n'est pas un 6 (ou au départ), et $E_1$ ce nombre quand le dernier lancer est un 6. On regarde le lancer suivant.

- À partir de la première situation, on passe dans la seconde avec la probabilité $\dfrac{1}{6}$, et on y reste sinon :

$$E_0 = 1 + \frac{1}{6} E_1 + \frac{5}{6} E_0.$$

- À partir de la seconde, on a fini avec la probabilité $\dfrac{1}{6}$, et on revient à la première sinon :

$$E_1 = 1 + \frac{5}{6} E_0.$$

**Résolution.** La première équation s'écrit $E_0 = 6 + E_1$. Avec la seconde, $E_0 = 7 + \dfrac{5}{6} E_0$, donc

$$E(T) = E_0 = 42.$$

**Pour comparer.** Il faut $6$ lancers en moyenne pour un premier 6. Deux 6 de suite en demandent $42 = 6 + 6^2$, plus que les $36$ auxquels on pourrait s'attendre.
""",
    r"Nombre d'inversibles de $\Z/360\Z$": r"""
La classe $\overline{k}$ est inversible dans $\Z/360\Z$ si et seulement si $k$ est premier avec $360$. Le nombre cherché est donc $\varphi(360)$, où $\varphi$ est l'indicatrice d'Euler.

On décompose $360 = 2^3 \times 3^2 \times 5$. L'indicatrice est multiplicative sur les entiers premiers entre eux, et $\varphi(p^\alpha) = p^\alpha - p^{\alpha - 1}$ pour $p$ premier. Donc

$$\varphi(360) = (8 - 4)(9 - 3)(5 - 1) = 4 \times 6 \times 4 = 96.$$

L'anneau $\Z/360\Z$ compte $96$ éléments inversibles.
""",
    r"Suite récurrente $u_{n+1} = \sin u_n$ : équivalent": r"""
**1.** Comme $u_0 \in \, ]0, \pi[$, $u_1 = \sin u_0 \in \, ]0, 1]$. Or $\sin(]0, 1]) \subset \, ]0, 1]$, donc $u_n \in \, ]0, 1]$ pour tout $n \geq 1$.

Pour $x > 0$, $\sin x < x$, donc $u_{n+1} < u_n$ : la suite est décroissante et minorée par $0$. Elle converge vers $\ell \in [0, 1]$. Par continuité, $\sin \ell = \ell$, donc $\ell = 0$.

**2.** Quand $x \to 0$, $\sin^2 x = x^2 - \dfrac{x^4}{3} + o(x^4)$. Donc

$$\frac{1}{\sin^2 x} - \frac{1}{x^2} = \frac{x^2 - \sin^2 x}{x^2 \sin^2 x} \sim \frac{x^4 / 3}{x^4} = \frac{1}{3}.$$

Comme $u_n \to 0$ avec $u_n \neq 0$, $\dfrac{1}{u_{n+1}^2} - \dfrac{1}{u_n^2} \to \dfrac{1}{3}$.

**3.** D'après le lemme de Cesàro, la moyenne de ces différences tend aussi vers $\dfrac{1}{3}$. La somme est télescopique :

$$\frac{1}{n} \sum_{k=0}^{n-1} \left( \frac{1}{u_{k+1}^2} - \frac{1}{u_k^2} \right) = \frac{1}{n u_n^2} - \frac{1}{n u_0^2} \longrightarrow \frac{1}{3}.$$

Le terme $\dfrac{1}{n u_0^2}$ tend vers $0$. Donc $\dfrac{1}{n u_n^2} \to \dfrac{1}{3}$, et $n u_n^2 \to 3$.
""",
    r"Une matrice $2 \times 2$ non diagonalisable et ses puissances": r"""
**1.** $\operatorname{tr} A = 4$ et $\det A = 3 + 1 = 4$, donc $\chi_A = X^2 - 4X + 4 = (X - 2)^2$. La seule valeur propre est $2$.

Si $A$ était diagonalisable, elle serait semblable à $2I_2$, donc égale à $2I_2$. Ce n'est pas le cas.

**2.** On écrit $A = 2I_2 + N$, avec $N = \begin{pmatrix} -1 & 1 \\ -1 & 1 \end{pmatrix}$. On vérifie que $N^2 = 0$. Comme $N$ commute avec $2I_2$, la formule du binôme donne

$$A^n = 2^n I_2 + n\, 2^{n-1} N = \begin{pmatrix} 2^n - n\, 2^{n-1} & n\, 2^{n-1} \\ -n\, 2^{n-1} & 2^n + n\, 2^{n-1} \end{pmatrix}.$$

Le coefficient en position $(1, 2)$ est $n\, 2^{n-1}$.
""",
    "Problème du collectionneur : compléter une collection de 6 images": r"""
Pour $k \in \{1, \dots, 6\}$, on note $T_k$ le nombre de paquets ouverts pour passer de $k - 1$ à $k$ images différentes. Le nombre total de paquets est $T = T_1 + \dots + T_6$.

Quand on possède $k - 1$ images différentes, chaque nouveau paquet apporte une image nouvelle avec probabilité $\dfrac{6 - (k - 1)}{6} = \dfrac{7 - k}{6}$, indépendamment des précédents. Donc $T_k$ suit la loi géométrique de paramètre $\dfrac{7 - k}{6}$, et $E(T_k) = \dfrac{6}{7 - k}$.

Par linéarité de l'espérance,

$$E(T) = \sum_{k=1}^{6} \frac{6}{7 - k} = 6 \left( 1 + \frac{1}{2} + \frac{1}{3} + \frac{1}{4} + \frac{1}{5} + \frac{1}{6} \right) = \frac{147}{10} = 14{,}7.$$
""",
    "Covariance nulle sans indépendance": r"""
**1.** $E(X) = \dfrac{-1 + 0 + 1}{3} = 0$. De plus, $XY = X^3 = X$, car $X$ ne prend que les valeurs $-1$, $0$ et $1$. Donc $E(XY) = E(X) = 0$, et

$$\operatorname{Cov}(X, Y) = E(XY) - E(X) E(Y) = 0.$$

**2.** Non. $P(X = 0, Y = 1) = 0$, puisque $X = 0$ entraîne $Y = 0$. Mais $P(X = 0) P(Y = 1) = \dfrac{1}{3} \cdot \dfrac{2}{3} \neq 0$.

Deux variables indépendantes, qui ont chacune une variance, ont une covariance nulle. La réciproque est fausse.
""",
    r"Intégrale de $1/(1 + x^3)$ sur $[0, +\infty[$": r"""
**Convergence.** La fonction $x \mapsto \dfrac{1}{1 + x^3}$ est continue sur $[0, +\infty[$ et équivalente à $\dfrac{1}{x^3}$ en $+\infty$ : elle est intégrable.

**Décomposition.** $1 + x^3 = (1 + x)(x^2 - x + 1)$, et

$$\frac{1}{1 + x^3} = \frac{1}{3} \left( \frac{1}{x + 1} - \frac{x - 2}{x^2 - x + 1} \right), \qquad \frac{x - 2}{x^2 - x + 1} = \frac{1}{2} \cdot \frac{2x - 1}{x^2 - x + 1} - \frac{3}{2} \cdot \frac{1}{\left( x - \frac{1}{2} \right)^2 + \frac{3}{4}}.$$

**Primitive.** On en déduit la primitive

$$H(x) = \frac{1}{3} \ln(x + 1) - \frac{1}{6} \ln(x^2 - x + 1) + \frac{1}{\sqrt{3}} \arctan\left( \frac{2x - 1}{\sqrt{3}} \right).$$

**Limites.** Les logarithmes se regroupent en $\dfrac{1}{6} \ln \dfrac{(x + 1)^2}{x^2 - x + 1}$, qui tend vers $0$ en $+\infty$ et vaut $0$ en $0$. Donc

$$\int_0^{+\infty} \frac{\mathrm{d}x}{1 + x^3} = \frac{1}{\sqrt{3}} \left( \frac{\pi}{2} + \frac{\pi}{6} \right) = \frac{2\pi}{3\sqrt{3}}.$$
""",
    r"Diagonalisation d'une matrice $3 \times 3$ avec une valeur propre double": r"""
**1.** On remarque que

$$A - I_3 = \begin{pmatrix} -1 & 1 & 1 \\ -1 & 1 & 1 \\ -1 & 1 & 1 \end{pmatrix}$$

est de rang $1$. Donc $1$ est valeur propre, et son sous-espace propre, d'équation $x = y + z$, est de dimension $2$. Une base est $\big((1, 1, 0), (1, 0, 1)\big)$.

La multiplicité de $1$ est donc au moins $2$. La somme des trois valeurs propres est $\operatorname{tr} A = 4$ : la troisième est $2$. On vérifie que $A \begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix} = \begin{pmatrix} 2 \\ 2 \\ 2 \end{pmatrix}$ : le vecteur $(1, 1, 1)$ est une base du sous-espace propre associé à $2$, de dimension $1$.

**2.** La somme des dimensions des sous-espaces propres est $2 + 1 = 3$ : $A$ est diagonalisable, semblable à $\operatorname{diag}(1, 1, 2)$. Donc $A^n$ est semblable à $\operatorname{diag}(1, 1, 2^n)$, et

$$\operatorname{tr}(A^n) = 2^n + 2.$$
""",
    "Un projecteur est diagonalisable et son rang est sa trace": r"""
**1.** $A^2 = A$ signifie que le polynôme $X^2 - X = X(X - 1)$ annule $A$. Il est scindé à racines simples : $A$ est diagonalisable. Les valeurs propres de $A$ sont des racines de ce polynôme, donc elles sont dans $\{0, 1\}$.

**2.** $A$ est semblable à une matrice diagonale dont les coefficients sont $r$ fois $1$ et $n - r$ fois $0$. Le rang de cette matrice est $r$, et sa trace est $r$.

Deux matrices semblables ont le même rang et la même trace. Donc $\operatorname{rg}(A) = r = \operatorname{tr}(A)$.
""",
    "Rayon de convergence d'une série entière lacunaire": r"""
La série ne contient que des puissances paires : on applique la règle de d'Alembert aux termes $u_n = \dfrac{n^2 + 1}{3^n} x^{2n}$, avec $x \neq 0$, et non aux coefficients.

$$\left| \frac{u_{n+1}}{u_n} \right| = \frac{(n + 1)^2 + 1}{n^2 + 1} \cdot \frac{x^2}{3} \xrightarrow[n \to +\infty]{} \frac{x^2}{3}.$$

- Si $|x| < \sqrt{3}$, cette limite est strictement inférieure à $1$ : la série converge absolument.
- Si $|x| > \sqrt{3}$, elle est strictement supérieure à $1$ : la série diverge.

Le rayon de convergence est donc $R = \sqrt{3}$.
""",
    "Intégrale de Gauss par la méthode de l'intégrale à paramètre": r"""
**1.** Le domaine d'intégration est un segment, et $(x, t) \mapsto \dfrac{e^{-x^2(1 + t^2)}}{1 + t^2}$ est de classe $C^1$ sur $\R \times [0, 1]$ : on peut dériver sous l'intégrale. Pour $x \in \R$,

$$F'(x) = -2x \int_0^1 e^{-x^2(1 + t^2)}\,\mathrm{d}t = -2 e^{-x^2} \int_0^1 e^{-(xt)^2}\, x\,\mathrm{d}t = -2 e^{-x^2} \int_0^x e^{-u^2}\,\mathrm{d}u,$$

avec $u = xt$. D'autre part, $G'(x) = 2 e^{-x^2} \displaystyle\int_0^x e^{-t^2}\,\mathrm{d}t$. Donc $F' + G' = 0$ : $F + G$ est constante sur $\R$. En $0$,

$$F(0) + G(0) = \int_0^1 \frac{\mathrm{d}t}{1 + t^2} + 0 = \arctan 1 = \frac{\pi}{4}.$$

**2.** Pour tout $x \in \R$, $0 \leq F(x) \leq e^{-x^2} \displaystyle\int_0^1 \frac{\mathrm{d}t}{1 + t^2} \leq e^{-x^2}$, donc $F(x) \to 0$ quand $x \to +\infty$. Ainsi $G(x) \to \dfrac{\pi}{4}$. Comme $\displaystyle\int_0^x e^{-t^2}\,\mathrm{d}t \geq 0$ pour $x \geq 0$,

$$\int_0^{+\infty} e^{-t^2}\,\mathrm{d}t = \sqrt{\frac{\pi}{4}} = \frac{\sqrt{\pi}}{2}.$$
""",
    "Somme de trois dés et fonction génératrice": r"""
La fonction génératrice d'un dé est $G(t) = \dfrac{t + t^2 + \dots + t^6}{6} = \dfrac{t}{6} \cdot \dfrac{1 - t^6}{1 - t}$. Les dés sont indépendants : celle de la somme $S$ est

$$G_S(t) = G(t)^3 = \frac{t^3}{216}\, (1 - t^6)^3\, (1 - t)^{-3}.$$

$P(S = 10)$ est le coefficient de $t^{10}$ dans $G_S$, donc $\dfrac{1}{216}$ fois le coefficient de $t^7$ dans $(1 - t^6)^3 (1 - t)^{-3}$.

Pour $|t| < 1$, $(1 - t)^{-3} = \displaystyle\sum_{n=0}^{+\infty} \binom{n + 2}{2} t^n$, et $(1 - t^6)^3 = 1 - 3t^6 + \dots$, les termes suivants étant de degré au moins $12$. Le coefficient de $t^7$ est

$$\binom{9}{2} - 3 \binom{3}{2} = 36 - 9 = 27.$$

Donc $P(S = 10) = \dfrac{27}{216} = \dfrac{1}{8}$.
""",
    "Matrices symétriques et antisymétriques sont orthogonales": r"""
**1. Orthogonalité.** Soient $S \in S_n(\R)$ et $A \in A_n(\R)$. Alors $(S \mid A) = \operatorname{tr}(S^\top A) = \operatorname{tr}(SA)$. Une matrice et sa transposée ont la même trace, donc

$$\operatorname{tr}(SA) = \operatorname{tr}\big((SA)^\top\big) = \operatorname{tr}(A^\top S^\top) = -\operatorname{tr}(AS) = -\operatorname{tr}(SA).$$

Ainsi $(S \mid A) = 0$.

**Supplémentaires.** Deux sous-espaces orthogonaux ont une intersection réduite à $\{0\}$. De plus, toute matrice $M$ s'écrit

$$M = \frac{M + M^\top}{2} + \frac{M - M^\top}{2},$$

où le premier terme est symétrique et le second antisymétrique. Donc $M_n(\R) = S_n(\R) \oplus A_n(\R)$.

**2.** Le projeté orthogonal de $M$ sur $S_2(\R)$ est $\dfrac{M + M^\top}{2}$. La distance est donc la norme de l'autre terme :

$$\frac{M - M^\top}{2} = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}, \qquad d(M, S_2(\R)) = \sqrt{0 + 1 + 1 + 0} = \sqrt{2}.$$
""",
    "Équation d'Euler $x^2 y'' + x y' - y = 0$": r"""
**Solutions de la forme $x^r$.** Pour $y(x) = x^r$, l'équation s'écrit $\big(r(r - 1) + r - 1\big) x^r = 0$, c'est-à-dire $r^2 = 1$. Les fonctions $x \mapsto x$ et $x \mapsto \dfrac{1}{x}$ sont solutions sur $]0, +\infty[$.

**Toutes les solutions.** Sur $]0, +\infty[$, le coefficient $x^2$ ne s'annule pas : l'ensemble des solutions est un espace vectoriel de dimension $2$. Les deux solutions trouvées ne sont pas proportionnelles, donc elles en forment une base :

$$y(x) = ax + \frac{b}{x}, \qquad (a, b) \in \R^2.$$

**Conditions initiales.** $y(1) = a + b = 2$ et $y'(1) = a - b = 0$, donc $a = b = 1$. Ainsi $y(x) = x + \dfrac{1}{x}$, et $y(2) = \dfrac{5}{2}$.
""",
    "Système différentiel linéaire à coefficients constants": r"""
On pose $s = x + y$ et $d = x - y$. En additionnant, puis en soustrayant les deux équations,

$$s' = 3x + 3y = 3s, \qquad d' = -x + y = -d.$$

Avec $s(0) = 1$ et $d(0) = 1$, on obtient $s(t) = e^{3t}$ et $d(t) = e^{-t}$. Donc

$$x(t) = \frac{e^{3t} + e^{-t}}{2}, \qquad y(t) = \frac{e^{3t} - e^{-t}}{2}.$$

En $t = \ln 2$, $e^{3t} = 8$ et $e^{-t} = \dfrac{1}{2}$, donc $x(\ln 2) = \dfrac{8 + \frac{1}{2}}{2} = \dfrac{17}{4}$.

**Lien avec la diagonalisation.** La matrice $\begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$ a pour valeurs propres $3$ et $-1$, de vecteurs propres $(1, 1)$ et $(1, -1)$ : ce sont les combinaisons $s$ et $d$.
""",
    "Extremums de $f(x, y) = x^3 + y^3 - 3xy$": r"""
**1.** La fonction $f$ est polynomiale, donc de classe $\mathcal{C}^2$ sur $\R^2$. Un point $(x, y)$ est critique si et seulement si

$$\frac{\partial f}{\partial x} = 3x^2 - 3y = 0 \qquad \text{et} \qquad \frac{\partial f}{\partial y} = 3y^2 - 3x = 0,$$

c'est-à-dire $y = x^2$ et $x = y^2$. Alors $x = x^4$, soit $x(x^3 - 1) = 0$, et $x \in \{0, 1\}$ puisque $x$ est réel. Les points critiques sont $(0, 0)$ et $(1, 1)$.

**2.** La matrice hessienne de $f$ est

$$H(x, y) = \begin{pmatrix} 6x & -3 \\ -3 & 6y \end{pmatrix}.$$

- En $(0, 0)$, $\det H = -9 < 0$ : c'est un point col, sans extremum.
- En $(1, 1)$, $\det H = 36 - 9 = 27 > 0$ et $\operatorname{tr} H = 12 > 0$ : les deux valeurs propres sont strictement positives, donc $f$ admet un minimum local strict.

Ce minimum local vaut $f(1, 1) = 1 + 1 - 3 = -1$.

**3.** Non. On a $f(x, 0) = x^3 \to -\infty$ quand $x \to -\infty$ : la fonction n'est pas minorée.
""",
    "Aire d'une ellipse par la formule de Green-Riemann": r"""
Si le bord $\Gamma$ d'un domaine $D$ est parcouru dans le sens direct, la formule de Green-Riemann, appliquée à $P = -\dfrac{y}{2}$ et $Q = \dfrac{x}{2}$, donne

$$\iint_D \mathrm{d}x\,\mathrm{d}y = \iint_D \left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right) \mathrm{d}x\,\mathrm{d}y = \frac{1}{2} \oint_\Gamma (x\,\mathrm{d}y - y\,\mathrm{d}x).$$

On paramètre l'ellipse dans le sens direct par $x = 3 \cos t$, $y = 2 \sin t$, pour $t \in [0, 2\pi]$. Alors

$$x\, y'(t) - y\, x'(t) = 3 \cos t \cdot 2 \cos t + 2 \sin t \cdot 3 \sin t = 6.$$

L'aire est donc $\dfrac{1}{2} \displaystyle\int_0^{2\pi} 6\,\mathrm{d}t = 6\pi$.
""",
    "Absence de mémoire de la loi géométrique": r"""
$X$ est le rang du premier succès dans une suite d'épreuves indépendantes, chacune ayant une probabilité $p$ de réussir.

**1.** On pose $q = 1 - p$. Pour $n \in \N$, on somme une série géométrique :

$$P(X > n) = \sum_{k=n+1}^{+\infty} p\, q^{k-1} = p\, q^n \cdot \frac{1}{1 - q} = q^n = (1 - p)^n.$$

Autrement dit, les $n$ premières épreuves ont échoué.

**2.** Soient $n, k \in \N$. L'évènement $(X > n + k)$ est inclus dans $(X > n)$, donc

$$P(X > n + k \mid X > n) = \frac{P(X > n + k)}{P(X > n)} = \frac{(1 - p)^{n+k}}{(1 - p)^n} = (1 - p)^k = P(X > k).$$

Avoir déjà échoué $n$ fois ne change rien à la suite des épreuves.
""",
    "Espérance et variance d'une loi binomiale par la fonction génératrice": r"""
**1.** D'après le théorème de transfert et la formule du binôme, pour tout $t \in \R$,

$$G_X(t) = \sum_{k=0}^{n} \binom{n}{k} p^k (1 - p)^{n-k}\, t^k = (1 - p + pt)^n.$$

**2.** On dérive : $G_X'(t) = np\,(1 - p + pt)^{n-1}$ et $G_X''(t) = n(n - 1) p^2 (1 - p + pt)^{n-2}$. En $1$,

$$E(X) = G_X'(1) = np, \qquad E(X(X - 1)) = G_X''(1) = n(n - 1) p^2.$$

Comme $E(X^2) = E(X(X - 1)) + E(X)$,

$$V(X) = n(n - 1) p^2 + np - n^2 p^2 = np - np^2 = np(1 - p).$$
""",
    "Maximum d'une forme quadratique sur le cercle unité": r"""
**1.** D'après le théorème spectral, il existe une base orthonormée $(e_1, \dots, e_n)$ de vecteurs propres, avec $A e_i = \lambda_i e_i$. Soit $X = \displaystyle\sum_{i=1}^{n} x_i e_i$. Alors

$$X^\top A X = \sum_{i=1}^{n} \lambda_i x_i^2, \qquad \|X\|^2 = \sum_{i=1}^{n} x_i^2.$$

Pour tout $i$, $\lambda_1 x_i^2 \leq \lambda_i x_i^2 \leq \lambda_n x_i^2$. On somme sur $i$ : c'est l'encadrement demandé.

**2.** $2x^2 + 2xy + 2y^2 = X^\top A X$, avec $X = \begin{pmatrix} x \\ y \end{pmatrix}$ et $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$. Les valeurs propres de $A$ sont $1$ et $3$, car $\operatorname{tr} A = 4$ et $\det A = 3$.

Sur le cercle, $\|X\| = 1$, donc l'expression est majorée par $3$. Cette valeur est atteinte pour un vecteur propre unitaire associé à $3$, par exemple $\dfrac{1}{\sqrt{2}}(1, 1)$. Le maximum est $3$.
""",
    "Convergence dominée : limite de l'intégrale de $(1 - x/n)^n e^{x/2}$": r"""
On pose, pour $x \geq 0$,

$$f_n(x) = \begin{cases} \left( 1 - \dfrac{x}{n} \right)^n e^{x/2} & \text{si } x \leq n, \\ 0 & \text{si } x > n, \end{cases}$$

de sorte que l'intégrale étudiée est $\displaystyle\int_0^{+\infty} f_n(x)\,\mathrm{d}x$.

**Convergence simple.** Soit $x \geq 0$. Pour $n > x$, $f_n(x) = \exp\left( n \ln\left( 1 - \dfrac{x}{n} \right) \right) e^{x/2} \to e^{-x} e^{x/2} = e^{-x/2}$.

**Domination.** Pour tout $u > -1$, $\ln(1 + u) \leq u$. Donc, pour $0 \leq x < n$, $\left( 1 - \dfrac{x}{n} \right)^n \leq e^{-x}$, et $0 \leq f_n(x) \leq e^{-x/2}$ pour tout $x \geq 0$. La fonction $x \mapsto e^{-x/2}$ est intégrable sur $[0, +\infty[$.

**Conclusion.** D'après le théorème de convergence dominée,

$$\lim_{n \to +\infty} \int_0^n \left( 1 - \frac{x}{n} \right)^n e^{x/2}\,\mathrm{d}x = \int_0^{+\infty} e^{-x/2}\,\mathrm{d}x = 2.$$
""",
    r"Intégrale de $\ln x/(1 + x)$ sur $[0, 1]$": r"""
**Développement.** Pour $x \in [0, 1]$ et $N \in \N$,

$$\frac{1}{1 + x} = \sum_{n=0}^{N} (-1)^n x^n + \frac{(-1)^{N+1} x^{N+1}}{1 + x}.$$

Une intégration par parties donne, pour tout $n \in \N$, $\displaystyle\int_0^1 x^n \ln x\,\mathrm{d}x = -\frac{1}{(n + 1)^2}$. Donc

$$\int_0^1 \frac{\ln x}{1 + x}\,\mathrm{d}x = \sum_{n=0}^{N} \frac{(-1)^{n+1}}{(n + 1)^2} + R_N, \qquad |R_N| \leq \int_0^1 x^{N+1} |\ln x|\,\mathrm{d}x = \frac{1}{(N + 2)^2} \longrightarrow 0.$$

On fait tendre $N$ vers $+\infty$ : c'est la première égalité.

**Calcul de la somme.** La série $\displaystyle\sum \frac{1}{n^2}$ converge absolument : on peut séparer les termes pairs.

$$\sum_{n=1}^{+\infty} \frac{(-1)^n}{n^2} = -\sum_{n=1}^{+\infty} \frac{1}{n^2} + 2 \sum_{p=1}^{+\infty} \frac{1}{(2p)^2} = -\frac{\pi^2}{6} + \frac{2}{4} \cdot \frac{\pi^2}{6} = -\frac{\pi^2}{12}.$$

L'intégrale vaut donc $-\dfrac{\pi^2}{12}$.
""",
    r"Éléments d'ordre 2 du groupe symétrique $\mathfrak{S}_4$": r"""
L'ordre d'une permutation est le plus petit commun multiple des longueurs des cycles de sa décomposition en cycles à supports disjoints. Une permutation est donc d'ordre $2$ si et seulement si c'est un produit non vide de transpositions à supports disjoints. Dans $\mathfrak{S}_4$, il y en a une ou deux.

- **Une transposition.** On choisit deux éléments parmi quatre : $\dbinom{4}{2} = 6$ permutations.
- **Deux transpositions disjointes.** On répartit les quatre éléments en deux paires, sans ordre entre les paires : $\dfrac{1}{2} \dbinom{4}{2} = 3$ permutations. Ce sont $(1\ 2)(3\ 4)$, $(1\ 3)(2\ 4)$ et $(1\ 4)(2\ 3)$.

Il y a donc $6 + 3 = 9$ éléments d'ordre $2$.
""",
    "Transformée de Fourier de la gaussienne par une équation différentielle": r"""
**1.** On pose $h(\xi, x) = e^{-x^2} e^{-ix\xi}$. Alors $\left| \dfrac{\partial h}{\partial \xi}(\xi, x) \right| = |x| e^{-x^2}$, qui est intégrable sur $\R$ et ne dépend pas de $\xi$. On peut dériver sous l'intégrale :

$$\hat{f}'(\xi) = \int_\R -ix\, e^{-x^2} e^{-ix\xi}\,\mathrm{d}x = \frac{i}{2} \int_\R \left( -2x\, e^{-x^2} \right) e^{-ix\xi}\,\mathrm{d}x.$$

On intègre par parties. Le terme $\left[ e^{-x^2} e^{-ix\xi} \right]_{-\infty}^{+\infty}$ est nul, donc

$$\hat{f}'(\xi) = -\frac{i}{2} \int_\R e^{-x^2}\, (-i\xi)\, e^{-ix\xi}\,\mathrm{d}x = -\frac{\xi}{2}\, \hat{f}(\xi).$$

**2.** C'est une équation différentielle linéaire du premier ordre. Ses solutions sont $\hat{f}(\xi) = C e^{-\xi^2/4}$, et $C = \hat{f}(0) = \displaystyle\int_\R e^{-x^2}\,\mathrm{d}x = \sqrt{\pi}$. Donc

$$\hat{f}(\xi) = \sqrt{\pi}\, e^{-\xi^2/4}, \qquad \hat{f}(2) = \frac{\sqrt{\pi}}{e}.$$
""",
    "Une isométrie d'un compact dans lui-même est surjective": r"""
On raisonne par l'absurde : on suppose qu'il existe $y \in K$ tel que $y \notin f(K)$.

**Une distance strictement positive.** $f$ est une isométrie, donc elle est continue. L'image $f(K)$ est compacte, donc fermée dans $K$. Comme $y \notin f(K)$, $\delta = d(y, f(K)) > 0$.

**Une suite.** On pose $y_n = f^n(y)$, l'image de $y$ après $n$ applications de $f$, avec $y_0 = y$. Soient $n < m$. Comme $f^n$ conserve les distances,

$$d(y_n, y_m) = d\big( f^n(y), f^n(y_{m-n}) \big) = d(y, y_{m-n}).$$

Or $m - n \geq 1$, donc $y_{m-n} \in f(K)$, et $d(y_n, y_m) \geq \delta$.

**Contradiction.** Les termes de la suite $(y_n)$ sont deux à deux à distance au moins $\delta$. Aucune sous-suite n'est de Cauchy, donc aucune ne converge. C'est impossible, car $K$ est compact.

Donc $f(K) = K$ : $f$ est surjective.
""",
    "L'opérateur de Volterra n'a aucune valeur propre": r"""
**1.** Si $f$ est continue, $V(f)$ est de classe $C^1$, donc $V(f) \in E$. La linéarité est celle de l'intégrale. Pour $x \in [0, 1]$, $|V(f)(x)| \leq x \|f\|_\infty \leq \|f\|_\infty$ : $V$ est continu.

**Valeurs propres.** Soient $\lambda \in \R$ et $f \in E$ tels que $V(f) = \lambda f$.

- Si $\lambda = 0$, $V(f) = 0$. En dérivant, $f = 0$.
- Si $\lambda \neq 0$, $f = \dfrac{1}{\lambda} V(f)$ est de classe $C^1$, avec $f(0) = 0$ et $f' = \dfrac{1}{\lambda} f$. Donc $f(x) = f(0) e^{x/\lambda} = 0$.

Dans les deux cas, $f = 0$ : $V$ n'a aucune valeur propre.

**2.** On raisonne par récurrence. Pour $n = 0$, l'inégalité est claire. Si elle est vraie au rang $n$,

$$|V^{n+1}(f)(x)| \leq \int_0^x |V^n(f)(t)|\,\mathrm{d}t \leq \|f\|_\infty \int_0^x \frac{t^n}{n!}\,\mathrm{d}t = \frac{x^{n+1}}{(n + 1)!} \|f\|_\infty.$$

Donc $\|V^n\| \leq \dfrac{1}{n!}$. Or $e^n = \displaystyle\sum_{k=0}^{+\infty} \frac{n^k}{k!} \geq \frac{n^n}{n!}$, d'où $\dfrac{1}{n!} \leq \left( \dfrac{e}{n} \right)^n$. Ainsi

$$0 \leq \|V^n\|^{1/n} \leq \frac{e}{n} \xrightarrow[n \to +\infty]{} 0.$$
""",
    "Minimum de $n$ variables uniformes : convergence en loi": r"""
**1.** Soit $x \geq 0$. Le minimum est strictement supérieur à $\dfrac{x}{n}$ si et seulement si toutes les variables le sont. Par indépendance,

$$P(n M_n > x) = P\left( U_1 > \frac{x}{n} \right)^n = \begin{cases} \left( 1 - \dfrac{x}{n} \right)^n & \text{si } x \leq n, \\ 0 & \text{si } x > n. \end{cases}$$

**2.** On fixe $x \geq 0$. Pour $n > x$, $\left( 1 - \dfrac{x}{n} \right)^n = \exp\left( n \ln\left( 1 - \dfrac{x}{n} \right) \right) \to e^{-x}$. Donc

$$P(n M_n \leq x) \longrightarrow 1 - e^{-x}.$$

Pour $x < 0$, $P(n M_n \leq x) = 0$. La limite est la fonction de répartition de la loi exponentielle de paramètre $1$, qui est continue : $n M_n$ converge en loi vers cette loi.

Pour $x = 1$, $\displaystyle\lim_{n \to +\infty} P(n M_n > 1) = \frac{1}{e}$.
""",
    "Processus de Poisson : nombre d'arrivées sur un intervalle": r"""
**1.** Le nombre d'arrivées en $2$ minutes, noté $N$, suit la loi de Poisson de paramètre $2$ :

$$P(N = 3) = e^{-2}\, \frac{2^3}{3!} = \frac{4}{3}\, e^{-2} \approx 0{,}18.$$

**2.** On note $N_1$ et $N_2$ les nombres d'arrivées pendant la première et la seconde minute. Ils sont indépendants, de loi de Poisson de paramètre $1$. Si $N = 3$ et $N_1 = 0$, alors $N_2 = 3$. Donc

$$P(N_1 = 0 \mid N = 3) = \frac{P(N_1 = 0)\, P(N_2 = 3)}{P(N = 3)} = \frac{e^{-1} \cdot e^{-1}\, \frac{1}{3!}}{e^{-2}\, \frac{2^3}{3!}} = \frac{1}{8}.$$

C'est $\left( \dfrac{1}{2} \right)^3$ : sachant qu'il y a eu trois arrivées, chacune a une chance sur deux d'être tombée dans la seconde minute, indépendamment des autres.
""",
    "Dérivées de la valeur absolue au sens des distributions": r"""
Soit $\varphi \in \mathcal{D}(\R)$, de classe $C^\infty$ à support compact.

**Calcul de $T'$.** Par définition, $\langle T', \varphi \rangle = -\langle T, \varphi' \rangle = -\displaystyle\int_\R |x|\, \varphi'(x)\,\mathrm{d}x$. On sépare en $0$ et on intègre par parties, les termes de bord étant nuls :

$$\langle T', \varphi \rangle = \int_{-\infty}^0 x\, \varphi'(x)\,\mathrm{d}x - \int_0^{+\infty} x\, \varphi'(x)\,\mathrm{d}x = -\int_{-\infty}^0 \varphi(x)\,\mathrm{d}x + \int_0^{+\infty} \varphi(x)\,\mathrm{d}x.$$

$T'$ est la distribution associée à la fonction signe : $-1$ sur $]{-\infty}, 0[$ et $1$ sur $]0, +\infty[$.

**Calcul de $T''$.**

$$\langle T'', \varphi \rangle = -\langle T', \varphi' \rangle = \int_{-\infty}^0 \varphi'(x)\,\mathrm{d}x - \int_0^{+\infty} \varphi'(x)\,\mathrm{d}x = \varphi(0) + \varphi(0) = 2\varphi(0).$$

Donc $T'' = 2\delta_0$. Le facteur $2$ est le saut de la fonction signe en $0$.
""",
    "Inégalité de Poincaré sur $]0, 1[$ et sa constante optimale": r"""
**1.** Comme $u(0) = 0$, $u(x) = \displaystyle\int_0^x u'(t)\,\mathrm{d}t$. L'inégalité de Cauchy-Schwarz donne, pour $x \in [0, 1]$,

$$u(x)^2 \leq \int_0^x 1\,\mathrm{d}t \cdot \int_0^x u'(t)^2\,\mathrm{d}t \leq x \int_0^1 u'^2.$$

On intègre sur $[0, 1]$ : $\displaystyle\int_0^1 u^2 \leq \frac{1}{2} \int_0^1 u'^2$.

**2.** On prolonge $u$ en une fonction impaire et $2$-périodique. Comme $u(0) = u(1) = 0$, ce prolongement est de classe $C^1$. Ses coefficients de Fourier sont les $b_k$, et ceux de $u'$ s'obtiennent par dérivation : la série de $u'$ est $\displaystyle\sum_{k \geq 1} k\pi\, b_k \cos(k\pi x)$. La formule de Parseval donne

$$\int_0^1 u^2 = \frac{1}{2} \sum_{k=1}^{+\infty} b_k^2, \qquad \int_0^1 u'^2 = \frac{1}{2} \sum_{k=1}^{+\infty} k^2 \pi^2\, b_k^2.$$

Pour tout $k \geq 1$, $k^2 \pi^2 \geq \pi^2$. Donc $\displaystyle\int_0^1 u'^2 \geq \pi^2 \int_0^1 u^2$, et la constante $C = \dfrac{1}{\pi^2}$ convient.

Elle est la meilleure possible : pour $u(x) = \sin(\pi x)$, $\displaystyle\int_0^1 u^2 = \frac{1}{2}$ et $\displaystyle\int_0^1 u'^2 = \frac{\pi^2}{2}$, il y a donc égalité.
""",
}
