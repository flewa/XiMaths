---
titre: Inégalité de Cauchy-Schwarz
programmes: MPSI, MP2I, PCSI, PTSI, L1, L2
statut: au-programme
ordre: 22
notion: espaces-euclidiens
---

## Énoncé

> **Théorème (inégalité de Cauchy-Schwarz).** Soit $E$ un espace préhilbertien réel, de produit scalaire $\langle \cdot, \cdot \rangle$ et de norme associée $\|x\| = \sqrt{\langle x, x \rangle}$. Pour tous $x, y \in E$ :
>
> $$
> |\langle x, y \rangle| \leq \|x\| \, \|y\|,
> $$
>
> avec égalité si et seulement si $x$ et $y$ sont colinéaires.

Appliquée à $\R^n$ muni du produit scalaire usuel, puis à $\mathcal{C}([a, b], \R)$ muni de $\langle f, g \rangle = \int_a^b fg$, elle donne

$$
\left( \sum_{k=1}^{n} a_k b_k \right)^2 \leq \sum_{k=1}^{n} a_k^2 \sum_{k=1}^{n} b_k^2, \qquad \left( \int_a^b f g \right)^2 \leq \int_a^b f^2 \int_a^b g^2.
$$

## Idée

Pour $y \neq 0$, la fonction $\lambda \mapsto \|x + \lambda y\|^2$ est un trinôme du second degré en $\lambda$, positif sur $\R$ : son discriminant est donc négatif ou nul. C'est exactement l'inégalité.

## Démonstration

Si $y = 0$, les deux membres sont nuls et $x$, $y$ sont colinéaires : tout est vrai. On suppose désormais $y \neq 0$.

### Étape 1 : un trinôme positif

Pour tout réel $\lambda$, par bilinéarité et symétrie du produit scalaire :

$$
0 \leq \|x + \lambda y\|^2 = \langle x + \lambda y, x + \lambda y \rangle = \|y\|^2 \lambda^2 + 2 \langle x, y \rangle \lambda + \|x\|^2.
$$

Comme $\|y\|^2 > 0$, c'est un trinôme du second degré en $\lambda$ qui ne prend que des valeurs positives ou nulles. Il a donc au plus une racine réelle, et son discriminant est négatif ou nul :

$$
\Delta = 4 \langle x, y \rangle^2 - 4 \|x\|^2 \|y\|^2 \leq 0.
$$

Donc $\langle x, y \rangle^2 \leq \|x\|^2 \|y\|^2$, et, en prenant les racines carrées,

$$
\lvert \langle x, y \rangle \rvert \leq \|x\| \, \|y\|.
$$

### Étape 2 : cas d'égalité

- **Si $x = \mu y$**, alors $|\langle x, y \rangle| = |\mu| \, \|y\|^2 = \|x\| \, \|y\|$.
- **Réciproquement**, si $|\langle x, y \rangle| = \|x\| \, \|y\|$, alors $\Delta = 0$ : le trinôme a une racine double $\lambda_0$, et
  $$
  \|x + \lambda_0 y\|^2 = 0.
  $$
  Par la propriété de séparation du produit scalaire, $x + \lambda_0 y = 0$, donc $x = -\lambda_0 y$ : $x$ et $y$ sont colinéaires.

## Remarques

- On en déduit l'**inégalité triangulaire** $\|x + y\| \leq \|x\| + \|y\|$ : il suffit de développer $\|x + y\|^2 = \|x\|^2 + 2\langle x, y \rangle + \|y\|^2$ et de majorer $\langle x, y \rangle$ par $\|x\| \, \|y\|$. C'est ce qui fait de $\|\cdot\|$ une norme.
- Sans valeur absolue, $\langle x, y \rangle = \|x\| \, \|y\|$ a lieu si et seulement si $x$ et $y$ sont **positivement** colinéaires.
- Pour un produit scalaire hermitien sur un espace complexe, l'énoncé reste vrai ; dans la preuve, on remplace $\lambda$ par $\lambda e^{i\theta}$ avec $\theta$ choisi pour que $e^{-i\theta}\langle x, y \rangle$ soit un réel positif.
- La preuve n'utilise que la **positivité** du produit scalaire : l'inégalité reste vraie pour une forme bilinéaire symétrique positive, par exemple $(X, Y) \mapsto E(XY)$ pour des variables aléatoires, ce qui donne $|\operatorname{Cov}(X, Y)| \leq \sigma(X) \sigma(Y)$.

Voir aussi : [Espaces préhilbertiens réels](/rappels/espaces-prehilbertiens) et [Inégalités classiques](/rappels/inegalites-classiques).
