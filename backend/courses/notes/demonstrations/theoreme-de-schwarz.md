---
titre: Théorème de Schwarz
programmes: MP, MPI, PSI, L2
statut: preuve-hors-programme
ordre: 42
notion: fonctions-plusieurs-variables
---

## Énoncé

> **Théorème (Schwarz).** Soient $U$ un ouvert de $\R^2$ et $f : U \to \R$ de classe $\mathcal{C}^2$. Alors, en tout point de $U$,
>
> $$
> \frac{\partial^2 f}{\partial x \, \partial y} = \frac{\partial^2 f}{\partial y \, \partial x}.
> $$

Au programme de MP, la démonstration n'est pas exigible. Le résultat vaut pour $f : U \subset \R^n \to \R$ de classe $\mathcal{C}^2$ et deux variables quelconques, puisqu'on fixe les autres.

## Idée

On considère la « différence seconde » $\Delta(h, k) = f(a + h, b + k) - f(a + h, b) - f(a, b + k) + f(a, b)$. Elle est symétrique en $x$ et $y$. En appliquant deux fois le théorème des accroissements finis, une fois en commençant par $x$, une fois par $y$, on l'écrit $hk$ fois l'une ou l'autre des dérivées croisées, évaluées en des points proches de $(a, b)$. On fait tendre $(h, k)$ vers $(0, 0)$.

## Démonstration

**Notations.** $\partial_x f = \frac{\partial f}{\partial x}$, et $\partial_y \partial_x f = \frac{\partial^2 f}{\partial y \, \partial x}$ est la dérivée par rapport à $y$ de $\partial_x f$.

Soient $(a, b) \in U$ et $r > 0$ tel que la boule ouverte de centre $(a, b)$ et de rayon $r$ soit contenue dans $U$. Pour $0 < |h| < \frac{r}{2}$ et $0 < |k| < \frac{r}{2}$, les points $(a + sh, b + tk)$, $s, t \in [0, 1]$, sont dans cette boule : ils sont à distance au plus $\sqrt{h^2 + k^2} < r$ de $(a, b)$. On pose

$$
\Delta(h, k) = f(a + h, b + k) - f(a + h, b) - f(a, b + k) + f(a, b).
$$

### Étape 1 : en commençant par $x$

Soit $\phi(s) = f(s, b + k) - f(s, b)$, définie et dérivable pour $s$ entre $a$ et $a + h$. On a $\Delta(h, k) = \phi(a + h) - \phi(a)$.

- L'égalité des accroissements finis donne $\theta \in \, ]0, 1[$ tel que
  $$
  \Delta(h, k) = h \, \phi'(a + \theta h) = h \big( \partial_x f(a + \theta h, b + k) - \partial_x f(a + \theta h, b) \big).
  $$
- On l'applique à nouveau à $y \mapsto \partial_x f(a + \theta h, y)$, entre $b$ et $b + k$ : il existe $\theta' \in \, ]0, 1[$ tel que
  $$
  \Delta(h, k) = h k \; \partial_y \partial_x f(a + \theta h, b + \theta' k).
  $$

### Étape 2 : en commençant par $y$

De même, avec $\psi(t) = f(a + h, t) - f(a, t)$, on a $\Delta(h, k) = \psi(b + k) - \psi(b)$, et deux applications des accroissements finis donnent $\theta'', \theta''' \in \, ]0, 1[$ tels que

$$
\Delta(h, k) = h k \; \partial_x \partial_y f(a + \theta''' h, b + \theta'' k).
$$

### Étape 3 : passage à la limite

On égale les deux expressions et on divise par $hk \neq 0$ :

$$
\partial_y \partial_x f(a + \theta h, b + \theta' k) = \partial_x \partial_y f(a + \theta''' h, b + \theta'' k).
$$

- Quand $(h, k) \to (0, 0)$, les deux points tendent vers $(a, b)$, car les $\theta$ sont dans $]0, 1[$.
- Les dérivées croisées sont continues, puisque $f$ est de classe $\mathcal{C}^2$.

À la limite :

$$
\partial_y \partial_x f(a, b) = \partial_x \partial_y f(a, b).
$$

## Remarques

- **L'hypothèse de continuité compte.** Pour $f(x, y) = \dfrac{xy (x^2 - y^2)}{x^2 + y^2}$ et $f(0, 0) = 0$, on calcule $\partial_x f(0, y) = -y$ et $\partial_y f(x, 0) = x$, donc $\partial_y \partial_x f(0, 0) = -1$ et $\partial_x \partial_y f(0, 0) = 1$. Les dérivées secondes existent mais ne sont pas continues en $(0, 0)$.
- **Matrice hessienne.** Pour $f$ de classe $\mathcal{C}^2$ sur un ouvert de $\R^n$, le théorème dit que la matrice hessienne $\left( \frac{\partial^2 f}{\partial x_i \, \partial x_j} \right)$ est symétrique : le théorème spectral s'applique, ce qui sert à étudier les points critiques.
- **Condition nécessaire.** Si un champ $(P, Q)$ de classe $\mathcal{C}^1$ est le gradient d'une fonction $f$, alors $f$ est de classe $\mathcal{C}^2$ et le théorème donne $\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x}$. Un champ qui ne vérifie pas cette égalité n'est donc pas un gradient.

Voir aussi : [Calcul différentiel](/rappels/calcul-differentiel) et [Fonctions de deux variables](/rappels/fonctions-deux-variables).
