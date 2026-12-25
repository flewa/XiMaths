---
titre: Courbes paramétrées et coniques
programmes: PT, PTSI, L2
ordre: 12
notion: courbes-coniques
---

## Cadre et notations

Le plan est muni d'un repère orthonormé direct. Un **arc paramétré** est une application $M : t \mapsto (x(t), y(t))$ définie sur un intervalle $I$, supposée de classe $\mathcal{C}^k$ avec $k$ assez grand. Le point $M(t)$ est **régulier** si $M'(t) \neq 0$, et **stationnaire** sinon.

Le cours : [Analyse asymptotique](/rappels/developpements-limites) pour l'étude locale, [Intégration sur un segment](/rappels/calcul-integral) pour les longueurs, et [Réduction](/rappels/reduction) pour l'équation d'une conique.

## Étude locale

En un point régulier, la tangente est dirigée par $M'(t)$. Plus généralement, soit $p \geq 1$ le plus petit entier tel que $M^{(p)}(t_0) \neq 0$ : la tangente en $M(t_0)$ est dirigée par $M^{(p)}(t_0)$. Soit $q > p$ le plus petit entier tel que $\left( M^{(p)}(t_0), M^{(q)}(t_0) \right)$ soit libre. La formule de Taylor-Young donne la position de la courbe :

- $p$ impair, $q$ pair : point **ordinaire**, la courbe reste d'un côté de sa tangente ;
- $p$ impair, $q$ impair : point d'**inflexion**, la courbe traverse sa tangente ;
- $p$ pair, $q$ impair : **rebroussement de première espèce**, avec une branche de chaque côté de la tangente ;
- $p$ pair, $q$ pair : **rebroussement de seconde espèce**, avec les deux branches du même côté.

**Branches infinies.** Quand $t \to t_0$ : si $x(t) \to a$ et $y(t) \to \pm\infty$, la droite $x = a$ est asymptote. Si $x$ et $y$ tendent vers l'infini, on étudie $\dfrac{y}{x}$. Si $\dfrac{y}{x} \to m \in \R$ et $y - mx \to b \in \R$, la droite $y = mx + b$ est asymptote.

**Courbe d'équation $f(x, y) = 0$.** Si $f$ est de classe $\mathcal{C}^1$ et $\nabla f(x_0, y_0) \neq 0$, le gradient est normal à la courbe en $(x_0, y_0)$, et la tangente a pour équation

$$
\frac{\partial f}{\partial x}(x_0, y_0) \, (x - x_0) + \frac{\partial f}{\partial y}(x_0, y_0) \, (y - y_0) = 0.
$$

## Longueur et courbure

La **longueur** de l'arc entre $t = a$ et $t = b$, avec $a < b$, est $L = \displaystyle \int_a^b \|M'(t)\| \, \mathrm{d}t$. Une **abscisse curviligne** est une fonction $s$ telle que $s'(t) = \|M'(t)\|$.

Pour un arc régulier, on pose $\vec{T} = \dfrac{M'}{\|M'\|}$, et $\vec{N}$ est le vecteur obtenu en tournant $\vec{T}$ de $\dfrac{\pi}{2}$.

> **Théorème (formules de Frenet).** Il existe une fonction $\gamma$, la **courbure**, telle que
>
> $$
> \frac{\mathrm{d}\vec{T}}{\mathrm{d}s} = \gamma \vec{N}, \qquad \frac{\mathrm{d}\vec{N}}{\mathrm{d}s} = -\gamma \vec{T}, \qquad \gamma = \frac{\det(M', M'')}{\|M'\|^3}.
> $$

- Pour un graphe $y = f(x)$ : $\gamma = \dfrac{f''}{(1 + f'^2)^{3/2}}$. Pour un cercle de rayon $R$ parcouru dans le sens direct : $\gamma = \dfrac{1}{R}$.
- Là où $\gamma \neq 0$, le **rayon de courbure** est $R = \dfrac{1}{\gamma}$ et le **centre de courbure** est $I = M + R \vec{N}$.
- La **développée** est la courbe décrite par $I$. C'est aussi l'enveloppe des normales.

## Coniques

Soient $F$ un point, $\mathcal{D}$ une droite ne passant pas par $F$, et $e > 0$. La conique de foyer $F$, de directrice $\mathcal{D}$ et d'**excentricité** $e$ est l'ensemble des points $M$ tels que $MF = e \, d(M, \mathcal{D})$.

> **Théorème (équations réduites).** Dans un repère orthonormé bien choisi :
>
> - si $e < 1$, c'est une **ellipse** : $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$ avec $a > b > 0$, $c^2 = a^2 - b^2$ ;
> - si $e = 1$, c'est une **parabole** : $y^2 = 2px$ avec $p > 0$ ;
> - si $e > 1$, c'est une **hyperbole** : $\dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1$ avec $a, b > 0$, $c^2 = a^2 + b^2$.

- **Ellipse et hyperbole.** Foyers $(\pm c, 0)$, $e = \dfrac{c}{a}$, directrices $x = \pm \dfrac{a^2}{c}$.
- **Ellipse.** $MF + MF' = 2a$. Paramétrage $(a \cos t, b \sin t)$, aire $\pi a b$, tangente en $(x_0, y_0)$ : $\dfrac{x x_0}{a^2} + \dfrac{y y_0}{b^2} = 1$.
- **Hyperbole.** $|MF - MF'| = 2a$. Asymptotes $y = \pm \dfrac{b}{a} x$.
- **Parabole.** Foyer $\left( \dfrac{p}{2}, 0 \right)$, directrice $x = -\dfrac{p}{2}$, tangente en $(x_0, y_0)$ : $y y_0 = p(x + x_0)$.

**Équation du second degré.** Pour $ax^2 + 2bxy + cy^2 + dx + ey + f = 0$, on diagonalise $S = \begin{pmatrix} a & b \\ b & c \end{pmatrix}$ dans une base orthonormée, puis on déplace l'origine. La courbe est du genre ellipse si $\det S > 0$, hyperbole si $\det S < 0$, parabole si $\det S = 0$, et elle peut être dégénérée (vide, point ou droites).

## Exemples

- **Cycloïde.** Pour $M(t) = (R(t - \sin t), R(1 - \cos t))$, $\|M'(t)\| = 2R \left| \sin \dfrac{t}{2} \right|$. La longueur d'une arche est $\displaystyle \int_0^{2\pi} 2R \sin \frac{t}{2} \, \mathrm{d}t = 8R$. En $t = 0$, $M''(0) = (0, R)$ et $M'''(0) = (R, 0)$ : c'est un rebroussement de première espèce, à tangente verticale.
- **Ellipse tournée.** Pour $x^2 + xy + y^2 = 1$, $S$ a pour valeurs propres $\dfrac{3}{2}$ et $\dfrac{1}{2}$. L'équation devient $\dfrac{3}{2} X^2 + \dfrac{1}{2} Y^2 = 1$ : c'est une ellipse de demi-axes $\sqrt{2}$ et $\sqrt{\dfrac{2}{3}}$, d'aire $\dfrac{2\pi}{\sqrt{3}}$.

## Pièges fréquents

- Un point stationnaire peut avoir une tangente : on dérive jusqu'au premier vecteur non nul.
- La courbure définie ici est **algébrique** : elle change de signe quand on inverse le sens de parcours.
- $\det S > 0$ ne garantit pas une ellipse : $x^2 + y^2 + 1 = 0$ n'a aucun point réel.
- Pour l'ellipse $c^2 = a^2 - b^2$, pour l'hyperbole $c^2 = a^2 + b^2$.
