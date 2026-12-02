---
titre: Intégrale de Lebesgue et théorèmes de convergence
programmes: L3
ordre: 2
notion: integration-lebesgue
---

## Cadre et notations

Une **tribu** sur un ensemble $X$ est une famille $\mathcal{A}$ de parties de $X$ qui contient $X$ et qui est stable par passage au complémentaire et par réunion dénombrable. Une **mesure** est une application $\mu : \mathcal{A} \to [0, +\infty]$ telle que $\mu(\emptyset) = 0$ et $\mu\left(\bigcup_n A_n\right) = \sum_n \mu(A_n)$ pour toute suite $(A_n)$ de parties **deux à deux disjointes** de $\mathcal{A}$. Une propriété vraie hors d'un ensemble de mesure nulle est vraie **presque partout** (p.p.).

La **mesure de Lebesgue** $\lambda$ sur $\R^n$ est l'unique mesure sur la tribu borélienne (engendrée par les ouverts) qui donne à chaque pavé $\prod [a_i, b_i]$ le volume $\prod (b_i - a_i)$. Elle est invariante par translation, et toute partie dénombrable de $\R^n$ est de mesure nulle.

## Fonctions mesurables

Une fonction $f : X \to \R$ est **mesurable** si $f^{-1}(I) \in \mathcal{A}$ pour tout intervalle $I$. Les fonctions continues, les sommes, produits et compositions par une fonction continue de fonctions mesurables, ainsi que les limites simples, $\sup$ et $\inf$ de suites de fonctions mesurables sont mesurables.

## Intégrale des fonctions positives

Une **fonction étagée** positive s'écrit $s = \sum_{i=1}^{k} a_i \mathbf{1}_{A_i}$ avec $a_i \geq 0$ et $A_i \in \mathcal{A}$ ; on pose $\int s \, \mathrm{d}\mu = \sum a_i \mu(A_i)$. Pour $f$ mesurable positive :

$$
\int f \, \mathrm{d}\mu = \sup \left\{ \int s \, \mathrm{d}\mu : s \text{ étagée}, \ 0 \leq s \leq f \right\} \in [0, +\infty].
$$

Si $\int f \, \mathrm{d}\mu = 0$ avec $f \geq 0$, alors $f = 0$ p.p. ; si $\int f \, \mathrm{d}\mu < +\infty$, alors $f < +\infty$ p.p.

> **Théorème (convergence monotone, Beppo Levi).** Si $(f_n)$ est une suite **croissante** de fonctions mesurables positives, de limite $f$, alors $\displaystyle \int f_n \, \mathrm{d}\mu \to \int f \, \mathrm{d}\mu$.

En particulier, pour des $g_n$ mesurables positives, $\displaystyle \int \sum_{n} g_n \, \mathrm{d}\mu = \sum_{n} \int g_n \, \mathrm{d}\mu$, sans aucune hypothèse de convergence.

> **Lemme de Fatou.** Pour toute suite $(f_n)$ de fonctions mesurables positives, $\displaystyle \int \liminf_{n} f_n \, \mathrm{d}\mu \leq \liminf_{n} \int f_n \, \mathrm{d}\mu$.

## Fonctions intégrables

Une fonction mesurable $f$ est **intégrable** si $\int |f| \, \mathrm{d}\mu < +\infty$. On pose alors $\int f = \int f^+ - \int f^-$, avec $f^+ = \max(f, 0)$ et $f^- = \max(-f, 0)$. L'espace $L^1(\mu)$ des fonctions intégrables, où l'on identifie deux fonctions égales p.p., est un espace de Banach pour $\|f\|_1 = \int |f| \, \mathrm{d}\mu$.

> **Théorème (convergence dominée).** Soit $(f_n)$ des fonctions mesurables telles que $f_n \to f$ p.p., et $g$ **intégrable** telle que $|f_n| \leq g$ p.p. pour tout $n$. Alors $f$ est intégrable et
>
> $$
> \int |f_n - f| \, \mathrm{d}\mu \to 0, \qquad \text{donc} \qquad \int f_n \, \mathrm{d}\mu \to \int f \, \mathrm{d}\mu.
> $$

Pour une série : si $\sum_n \int |g_n| \, \mathrm{d}\mu < +\infty$, alors $\sum_n g_n$ converge p.p., et on peut intégrer terme à terme.

## Intégrales à paramètre

Soit $F(t) = \int f(t, x) \, \mathrm{d}\mu(x)$ pour $t$ dans un intervalle $I$.

> **Théorème.**
>
> 1. **Continuité.** Si $t \mapsto f(t, x)$ est continue pour presque tout $x$, et s'il existe $g$ intégrable telle que $|f(t, x)| \leq g(x)$ pour tous $t$ et presque tout $x$, alors $F$ est continue.
> 2. **Dérivation.** Si de plus $t \mapsto f(t, x)$ est dérivable et $\left|\dfrac{\partial f}{\partial t}(t, x)\right| \leq h(x)$ avec $h$ intégrable, alors $F$ est dérivable et $F'(t) = \displaystyle \int \frac{\partial f}{\partial t}(t, x) \, \mathrm{d}\mu(x)$.

Il suffit que la domination ait lieu sur chaque segment de $I$.

## Intégrales multiples

> **Théorème (Fubini-Tonelli).** Soit $f$ mesurable sur $\R^p \times \R^q$.
>
> 1. **Tonelli.** Si $f \geq 0$, $\displaystyle \iint f \, \mathrm{d}\lambda = \int \left( \int f(x, y) \, \mathrm{d}y \right) \mathrm{d}x = \int \left( \int f(x, y) \, \mathrm{d}x \right) \mathrm{d}y$, dans $[0, +\infty]$.
> 2. **Fubini.** Si $\displaystyle \iint |f| \, \mathrm{d}\lambda < +\infty$, les mêmes égalités ont lieu, et toutes les intégrales sont finies.

On vérifie donc l'intégrabilité avec Tonelli appliqué à $|f|$, puis on calcule avec Fubini. Changement de variables : si $\varphi : U \to V$ est un $\mathcal{C}^1$-difféomorphisme entre ouverts de $\R^n$, $\displaystyle \int_V f \, \mathrm{d}\lambda = \int_U f \circ \varphi \, |\det J_\varphi| \, \mathrm{d}\lambda$. En polaires, $\mathrm{d}x \, \mathrm{d}y = r \, \mathrm{d}r \, \mathrm{d}\theta$.

## Lien avec l'intégrale de Riemann

Une fonction Riemann-intégrable sur $[a, b]$ est Lebesgue-intégrable, avec la même intégrale. Sur un intervalle quelconque, une fonction continue par morceaux est Lebesgue-intégrable si et seulement si son intégrale généralisée est **absolument** convergente. La fonction $\mathbf{1}_{\Q \cap [0, 1]}$ n'est pas Riemann-intégrable, mais elle est Lebesgue-intégrable, d'intégrale nulle.

## Pièges fréquents

- La convergence simple ne suffit pas : $f_n = n \mathbf{1}_{]0, 1/n[}$ tend vers $0$ partout, mais $\int f_n = 1$ pour tout $n$. Aucune fonction intégrable ne domine les $f_n$.
- La convergence monotone exige des fonctions **positives** et une suite **croissante** : $f_n = \mathbf{1}_{[n, +\infty[}$ décroît vers $0$, mais $\int f_n = +\infty$.
- La dominante $g$ ne doit pas dépendre de $n$ (ni de $t$ pour une intégrale à paramètre).
- Sans intégrabilité de $|f|$, les deux intégrales itérées peuvent différer : pour $f(x, y) = \dfrac{x^2 - y^2}{(x^2 + y^2)^2}$ sur $]0, 1]^2$, elles valent $\dfrac{\pi}{4}$ et $-\dfrac{\pi}{4}$.
- $\dfrac{\sin x}{x}$ a une intégrale généralisée convergente sur $]0, +\infty[$, mais n'est pas Lebesgue-intégrable.
