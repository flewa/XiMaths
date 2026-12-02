---
titre: Développements en série entière usuels
programmes: MP, MPI, PSI, PC, PT, L2
ordre: 12
notion: series-entieres
---

## Cadre et notations

Une fonction $f$ est **développable en série entière** (DSE) sur $]{-r}, r[$ s'il existe une série entière $\sum a_n x^n$ de rayon de convergence $R \geq r$ telle que $f(x) = \sum_{n=0}^{+\infty} a_n x^n$ pour $|x| < r$. Alors $f$ est de classe $\mathcal{C}^\infty$ et $a_n = \dfrac{f^{(n)}(0)}{n!}$ : le développement est unique.

Le cours, avec les théorèmes utilisés ici : [Séries entières](/rappels/series-entieres). Les développements limités s'en déduisent par troncature : [Développements limités usuels](/rappels/formulaire-developpements-limites).

## Exponentielle, fonctions trigonométriques et hyperboliques

Rayon de convergence $+\infty$ : les égalités valent pour tout $x$ réel (et pour tout $z$ complexe pour l'exponentielle).

$$
e^x = \sum_{n=0}^{+\infty} \frac{x^n}{n!}, \qquad \cos x = \sum_{n=0}^{+\infty} \frac{(-1)^n x^{2n}}{(2n)!}, \qquad \sin x = \sum_{n=0}^{+\infty} \frac{(-1)^n x^{2n+1}}{(2n+1)!},
$$

$$
\operatorname{ch} x = \sum_{n=0}^{+\infty} \frac{x^{2n}}{(2n)!}, \qquad \operatorname{sh} x = \sum_{n=0}^{+\infty} \frac{x^{2n+1}}{(2n+1)!}.
$$

## Série géométrique et ses dérivées

Rayon de convergence $1$, pour $|x| < 1$ :

$$
\frac{1}{1 - x} = \sum_{n=0}^{+\infty} x^n, \qquad \frac{1}{1 + x} = \sum_{n=0}^{+\infty} (-1)^n x^n, \qquad \frac{1}{1 + x^2} = \sum_{n=0}^{+\infty} (-1)^n x^{2n},
$$

$$
\frac{1}{(1 - x)^2} = \sum_{n=0}^{+\infty} (n + 1) x^n, \qquad \frac{1}{(1 - x)^{p+1}} = \sum_{n=0}^{+\infty} \binom{n + p}{p} x^n \quad (p \in \N).
$$

## Logarithme et arctangente

Rayon de convergence $1$, pour $|x| < 1$ ; les égalités restent vraies au bord indiqué :

$$
\ln(1 + x) = \sum_{n=1}^{+\infty} \frac{(-1)^{n+1} x^n}{n} \quad \text{sur } ]{-1}, 1], \qquad \ln(1 - x) = -\sum_{n=1}^{+\infty} \frac{x^n}{n} \quad \text{sur } [-1, 1[,
$$

$$
\arctan x = \sum_{n=0}^{+\infty} \frac{(-1)^n x^{2n+1}}{2n + 1} \quad \text{sur } [-1, 1].
$$

En $x = 1$ : $\ln 2 = \sum_{n \geq 1} \dfrac{(-1)^{n+1}}{n}$ et $\dfrac{\pi}{4} = \sum_{n \geq 0} \dfrac{(-1)^n}{2n + 1}$ (théorème d'Abel radial).

## Puissances

Pour $\alpha \in \R \setminus \N$, rayon de convergence $1$, pour $|x| < 1$, avec $\dbinom{\alpha}{n} = \dfrac{\alpha(\alpha - 1) \cdots (\alpha - n + 1)}{n!}$ :

$$
(1 + x)^\alpha = \sum_{n=0}^{+\infty} \binom{\alpha}{n} x^n.
$$

Si $\alpha \in \N$, la somme est finie : c'est la formule du binôme, valable pour tout $x$. Deux cas fréquents, pour $|x| < 1$ :

$$
\frac{1}{\sqrt{1 - x}} = \sum_{n=0}^{+\infty} \binom{2n}{n} \frac{x^n}{4^n}, \qquad \arcsin x = \sum_{n=0}^{+\infty} \binom{2n}{n} \frac{x^{2n+1}}{4^n (2n + 1)}.
$$

## Méthodes pour obtenir un développement

- **Opérations.** Somme, produit de Cauchy, $f(\lambda x)$, $f(x^2)$ : le rayon est au moins le plus petit des rayons.
- **Primitive et dérivée.** On intègre ou on dérive terme à terme sur $]{-R}, R[$, sans changer le rayon. Ainsi $\ln(1 + x)$ vient de $\dfrac{1}{1 + x}$, et $\arctan x$ de $\dfrac{1}{1 + x^2}$.
- **Fraction rationnelle.** On décompose en éléments simples, puis chaque $\dfrac{1}{x - a} = -\dfrac{1}{a} \cdot \dfrac{1}{1 - x/a}$ se développe pour $|x| < |a|$.
- **Équation différentielle.** On cherche une série entière solution, on obtient une relation de récurrence sur les $a_n$, puis on vérifie le rayon et on invoque l'unicité de la solution du problème de Cauchy. Exemple : $(1 + x)^\alpha$ est la solution de $(1 + x) y' = \alpha y$, $y(0) = 1$.

## Pièges fréquents

- Une fonction de classe $\mathcal{C}^\infty$ n'est pas toujours DSE : $x \mapsto e^{-1/x^2}$, prolongée par $0$ en $0$, a toutes ses dérivées nulles en $0$ mais n'est pas nulle.
- Le rayon de $\sum a_n x^{2n}$ n'est pas celui de $\sum a_n x^n$ : si ce dernier vaut $R$, le premier vaut $\sqrt{R}$.
- Le développement de $\dfrac{1}{1 + x^2}$ n'a pour rayon que $1$, bien que la fonction soit définie sur tout $\R$ : ce sont les pôles complexes $\pm i$ qui limitent le rayon.
- Au bord du disque, il faut un argument de plus (convergence de la série et théorème d'Abel radial) : la formule de $\ln(1 + x)$ vaut en $1$, pas en $-1$.
