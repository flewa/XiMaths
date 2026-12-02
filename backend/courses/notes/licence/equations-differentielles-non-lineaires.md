---
titre: Équations différentielles : Cauchy-Lipschitz et solutions maximales
programmes: L3
ordre: 9
notion: equations-differentielles
---

## Cadre et notations

On étudie l'équation $y' = f(t, y)$, où $f : U \to \R^n$ est continue sur un ouvert $U$ de $\R \times \R^n$. Une **solution** est un couple $(I, y)$ formé d'un intervalle $I$ et d'une fonction $y : I \to \R^n$ dérivable, avec $(t, y(t)) \in U$ et $y'(t) = f(t, y(t))$ pour tout $t \in I$. Le **problème de Cauchy** ajoute une condition initiale $y(t_0) = y_0$. Une équation d'ordre $p$ se ramène à l'ordre $1$ en posant $Y = (y, y', \dots, y^{(p-1)})$.

## Forme intégrale

Une fonction continue $y$ est solution du problème de Cauchy sur $I$ si et seulement si, pour tout $t \in I$,

$$
y(t) = y_0 + \int_{t_0}^{t} f(s, y(s)) \, \mathrm{d}s.
$$

C'est sous cette forme qu'on démontre l'existence et l'unicité, par un argument de point fixe.

## Théorème de Cauchy-Lipschitz

$f$ est **localement lipschitzienne en $y$** si tout point de $U$ a un voisinage $V$ et une constante $k$ tels que $\|f(t, y) - f(t, z)\| \leq k \|y - z\|$ pour $(t, y), (t, z) \in V$. C'est le cas dès que $f$ est de classe $\mathcal{C}^1$.

> **Théorème (Cauchy-Lipschitz).** Si $f$ est continue et localement lipschitzienne en $y$, alors pour tout $(t_0, y_0) \in U$ :
>
> 1. le problème de Cauchy a une solution sur un intervalle ouvert contenant $t_0$ ;
> 2. deux solutions coïncident sur l'intersection de leurs intervalles de définition ;
> 3. il existe une unique **solution maximale**, qui n'est la restriction d'aucune autre solution, et son intervalle est ouvert.

Conséquence : deux trajectoires distinctes ne se croisent jamais. Par exemple, une solution de $y' = y(1 - y)$ qui vaut $\dfrac{1}{2}$ en $0$ reste strictement entre les solutions constantes $0$ et $1$.

Sans hypothèse lipschitzienne, il y a existence (théorème de **Cauchy-Peano**) mais pas forcément unicité : $y' = 2\sqrt{|y|}$, $y(0) = 0$, a pour solutions $y = 0$ et $y(t) = t^2$ pour $t \geq 0$, nulle pour $t < 0$.

## Sortie de tout compact et explosion

> **Théorème (sortie de tout compact).** Soit $(]\alpha, \beta[, y)$ une solution maximale, avec $\beta < +\infty$. Alors, pour tout compact $K \subset U$, $(t, y(t))$ sort de $K$ pour $t$ proche de $\beta$. En particulier, si $U = I \times \R^n$ et $\beta$ est intérieur à $I$, alors $\|y(t)\| \to +\infty$ quand $t \to \beta$ : la solution **explose**.

- **Solutions globales** : si $f$ est définie sur $I \times \R^n$ et vérifie $\|f(t, y)\| \leq a(t) \|y\| + b(t)$ avec $a, b$ continues, toute solution maximale est définie sur $I$ entier. C'est le cas des **équations linéaires**.
- **Exemple d'explosion** : $y' = y^2$, $y(0) = 1$ a pour solution maximale $y(t) = \dfrac{1}{1 - t}$ sur $]{-\infty}, 1[$.
- **Méthode** : pour montrer qu'une solution est globale, on la borne a priori (inégalité d'énergie, fonction de Lyapunov, ou lemme de Grönwall), puis on applique le théorème de sortie de tout compact.

## Lemme de Grönwall et dépendance aux conditions initiales

> **Lemme de Grönwall.** Si $\varphi$ est continue, positive sur $[t_0, T]$ et vérifie $\varphi(t) \leq a + b \int_{t_0}^{t} \varphi(s) \, \mathrm{d}s$ avec $a, b \geq 0$, alors $\varphi(t) \leq a \, e^{b(t - t_0)}$.

Si $f$ est $k$-lipschitzienne en $y$, deux solutions $y$ et $z$ vérifient $\|y(t) - z(t)\| \leq \|y(t_0) - z(t_0)\| \, e^{k|t - t_0|}$ : la solution dépend continûment de la condition initiale, mais l'écart peut croître exponentiellement.

## Équations autonomes et méthodes de résolution

- **Variables séparables** $y' = g(t) h(y)$ : là où $h(y) \neq 0$, on écrit $\dfrac{y'}{h(y)} = g(t)$ et on intègre ; les zéros de $h$ donnent des solutions constantes, que les autres ne croisent pas.
- **Équation autonome** $y' = h(y)$ en dimension $1$ : les solutions sont monotones, et une solution bornée et globale tend vers un zéro de $h$.
- **Équation de Bernoulli** $y' = a(t) y + b(t) y^m$ : le changement $z = y^{1-m}$ la rend linéaire.
- **Systèmes conservatifs** : pour $x'' = -V'(x)$, l'énergie $\dfrac{x'^2}{2} + V(x)$ est constante le long des solutions.

## Pièges fréquents

- Une équation non linéaire peut avoir des solutions qui ne sont pas définies sur tout l'intervalle où $f$ l'est : ne jamais supposer qu'une solution est globale sans le démontrer.
- Pour séparer les variables, il faut d'abord justifier que $h(y(t))$ ne s'annule pas, en général par l'unicité de Cauchy-Lipschitz.
- L'unicité est **locale** en temps puis se propage, mais elle exige l'hypothèse lipschitzienne : la continuité seule ne suffit pas.
- Le théorème de sortie de tout compact ne dit pas que $y$ a une limite en $\beta$ : la solution peut aussi osciller ou s'approcher du bord de $U$.
