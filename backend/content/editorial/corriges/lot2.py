CORRIGES = {
    "Point fixe d'une fonction continue de $[0, 1]$ dans lui-même": r"""
**Existence d'un point fixe.** On pose $g(x) = f(x) - x$ pour $x \in [0, 1]$. La fonction $g$ est continue, et comme $f$ est à valeurs dans $[0, 1]$ :

$$g(0) = f(0) \geq 0, \qquad g(1) = f(1) - 1 \leq 0.$$

D'après le théorème des valeurs intermédiaires, il existe $c \in [0, 1]$ tel que $g(c) = 0$, c'est-à-dire $f(c) = c$.

**Sur $[0, 1[$, le résultat est faux.** On prend

$$f : [0, 1[ \to [0, 1[, \qquad x \mapsto \frac{1 + x}{2}.$$

Elle est continue, et pour $x \in [0, 1[$ on a bien $\dfrac{1}{2} \leq f(x) < 1$. Mais $f(x) = x$ équivaut à $1 + x = 2x$, soit $x = 1$, qui n'est pas dans $[0, 1[$. Cette fonction n'a donc aucun point fixe.

**Où la preuve échoue.** Sans la borne $1$, on ne dispose plus d'un point où $g$ est négative ou nulle.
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
    "Équation différentielle $y' + 2xy = 2x$": r"""
**Équation homogène.** Une primitive de $x \mapsto 2x$ est $x \mapsto x^2$. Les solutions de $y' + 2xy = 0$ sur $\R$ sont les fonctions $x \mapsto C e^{-x^2}$, avec $C \in \R$.

**Solution particulière.** La fonction constante égale à $1$ convient : sa dérivée est nulle et $2x \cdot 1 = 2x$.

**Solution générale.** Les solutions sur $\R$ sont les fonctions

$$y(x) = 1 + C e^{-x^2}, \qquad C \in \R.$$

**Condition initiale.** $y(0) = 1 + C = 0$ donne $C = -1$. La solution cherchée est

$$y(x) = 1 - e^{-x^2}, \qquad \text{et} \qquad y(1) = 1 - \frac{1}{e}.$$

**Réflexe utile.** Avant de faire varier la constante, on cherche une solution évidente : ici, le second membre est exactement le coefficient de $y$.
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
}
