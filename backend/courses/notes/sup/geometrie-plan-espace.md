---
titre: Géométrie du plan et de l'espace
programmes: PCSI, PTSI, MPSI, L1
ordre: 27
notion: geometrie-plan-espace
---

## Cadre et notations

Dans toute la fiche, le plan et l'espace sont munis d'un **repère orthonormé** (direct quand il est question de déterminant ou de produit vectoriel). On note $\|\vec{u}\|$ la norme de $\vec{u}$ et $AB = \|\overrightarrow{AB}\|$.

Le cours : [Déterminants](/rappels/determinants), [Espaces préhilbertiens réels](/rappels/espaces-prehilbertiens) et [Nombres complexes et trigonométrie](/rappels/nombres-complexes).

## Produit scalaire, déterminant, produit vectoriel

**Dans le plan.** Pour $\vec{u} = (x, y)$ et $\vec{v} = (x', y')$ non nuls, d'angle orienté $\theta$ :

$$
\vec{u} \cdot \vec{v} = xx' + yy' = \|\vec{u}\| \, \|\vec{v}\| \cos \theta, \qquad \det(\vec{u}, \vec{v}) = xy' - x'y = \|\vec{u}\| \, \|\vec{v}\| \sin \theta.
$$

- $\vec{u}$ et $\vec{v}$ sont **orthogonaux** si et seulement si $\vec{u} \cdot \vec{v} = 0$, et **colinéaires** si et seulement si $\det(\vec{u}, \vec{v}) = 0$.
- L'aire du triangle $ABC$ est $\dfrac{1}{2} \left| \det(\overrightarrow{AB}, \overrightarrow{AC}) \right|$.

**Dans l'espace.** Le **produit vectoriel** de $\vec{u} = (x, y, z)$ et $\vec{v} = (x', y', z')$ est

$$
\vec{u} \wedge \vec{v} = (yz' - zy', \; zx' - xz', \; xy' - yx').
$$

Il est orthogonal à $\vec{u}$ et à $\vec{v}$, de norme $\|\vec{u}\| \, \|\vec{v}\| \, |\sin \theta|$, et nul si et seulement si $\vec{u}$ et $\vec{v}$ sont colinéaires. Le **produit mixte** est $\det(\vec{u}, \vec{v}, \vec{w}) = (\vec{u} \wedge \vec{v}) \cdot \vec{w}$ ; il est nul si et seulement si les trois vecteurs sont coplanaires.

- Aire du triangle $ABC$ : $\dfrac{1}{2} \left\| \overrightarrow{AB} \wedge \overrightarrow{AC} \right\|$.
- Volume du tétraèdre $ABCD$ : $\dfrac{1}{6} \left| \det(\overrightarrow{AB}, \overrightarrow{AC}, \overrightarrow{AD}) \right|$.

## Droites du plan, plans de l'espace

La droite d'équation $ax + by + c = 0$, avec $(a, b) \neq (0, 0)$, a pour vecteur normal $\vec{n} = (a, b)$ et pour vecteur directeur $(-b, a)$. Le plan d'équation $ax + by + cz + d = 0$, avec $(a, b, c) \neq (0, 0, 0)$, a pour vecteur normal $\vec{n} = (a, b, c)$.

> **Proposition (distance).** Dans le plan, la distance de $M_0(x_0, y_0)$ à la droite $\mathcal{D} : ax + by + c = 0$ est
>
> $$
> d(M_0, \mathcal{D}) = \frac{|ax_0 + by_0 + c|}{\sqrt{a^2 + b^2}}.
> $$
>
> Dans l'espace, la distance de $M_0(x_0, y_0, z_0)$ au plan $\mathcal{P} : ax + by + cz + d = 0$ est
>
> $$
> d(M_0, \mathcal{P}) = \frac{|ax_0 + by_0 + cz_0 + d|}{\sqrt{a^2 + b^2 + c^2}}.
> $$

**Projeté orthogonal.** Le projeté de $M_0$ sur $\mathcal{P}$ est $H = M_0 - t \, \vec{n}$ avec $t = \dfrac{ax_0 + by_0 + cz_0 + d}{\|\vec{n}\|^2}$.

**Plan passant par trois points.** Si $A$, $B$ et $C$ ne sont pas alignés, $\vec{n} = \overrightarrow{AB} \wedge \overrightarrow{AC}$ est normal au plan $(ABC)$.

## Droites de l'espace

Une droite est donnée par un point $A$ et un vecteur directeur $\vec{u}$, ou par **deux** équations de plans non parallèles.

- Distance d'un point $M$ à la droite $(A, \vec{u})$ : $\dfrac{\| \overrightarrow{AM} \wedge \vec{u} \|}{\|\vec{u}\|}$.
- Distance entre deux droites non parallèles $(A, \vec{u})$ et $(B, \vec{v})$ : $\dfrac{| \det(\vec{u}, \vec{v}, \overrightarrow{AB}) |}{\| \vec{u} \wedge \vec{v} \|}$. Elles sont coplanaires si et seulement si ce déterminant est nul.

## Cercles et sphères

L'équation $x^2 + y^2 - 2ax - 2by + c = 0$ équivaut à $(x - a)^2 + (y - b)^2 = a^2 + b^2 - c$. C'est le cercle de centre $(a, b)$ et de rayon $\sqrt{a^2 + b^2 - c}$ si $a^2 + b^2 > c$, un point en cas d'égalité, l'ensemble vide sinon. On procède de même pour une sphère.

- **Diamètre.** Le point $M$ est sur le cercle (ou la sphère) de diamètre $[AB]$ si et seulement si $\overrightarrow{MA} \cdot \overrightarrow{MB} = 0$.
- **Sphère et plan.** Soit $d$ la distance du centre d'une sphère de rayon $R$ à un plan. Si $d < R$, l'intersection est un cercle de rayon $\sqrt{R^2 - d^2}$, centré au projeté orthogonal du centre. Si $d = R$, le plan est tangent. Si $d > R$, l'intersection est vide.

## Dans le plan complexe

Soient $A$, $B$ et $C$ deux à deux distincts, d'affixes $a$, $b$ et $c$.

- $\dfrac{c - a}{b - a}$ a pour module $\dfrac{AC}{AB}$ et pour argument l'angle $(\overrightarrow{AB}, \overrightarrow{AC})$. Les points sont alignés si ce quotient est réel, et l'angle en $A$ est droit s'il est imaginaire pur.
- La rotation de centre $\omega$ et d'angle $\theta$ est $z \mapsto \omega + e^{i\theta}(z - \omega)$. L'homothétie de centre $\omega$ et de rapport $k \in \R^*$ est $z \mapsto \omega + k(z - \omega)$.

## Exemple

Soit $\mathcal{P}$ le plan passant par $A(1, 0, 0)$, $B(0, 2, 0)$ et $C(0, 0, 2)$. On calcule $\overrightarrow{AB} \wedge \overrightarrow{AC} = (-1, 2, 0) \wedge (-1, 0, 2) = (4, 2, 2)$. Le vecteur $(2, 1, 1)$ est donc normal à $\mathcal{P}$, qui a pour équation $2x + y + z = 2$.

La distance de l'origine à $\mathcal{P}$ est $\dfrac{2}{\sqrt{6}}$, et son projeté est $H = \dfrac{2}{6} (2, 1, 1) = \left( \dfrac{2}{3}, \dfrac{1}{3}, \dfrac{1}{3} \right)$. L'aire de $ABC$ est $\dfrac{1}{2} \sqrt{16 + 4 + 4} = \sqrt{6}$.

## Pièges fréquents

- Dans l'espace, **une seule** équation $ax + by + cz + d = 0$ décrit un plan, jamais une droite.
- Le produit vectoriel n'est ni commutatif ($\vec{v} \wedge \vec{u} = -\vec{u} \wedge \vec{v}$) ni associatif.
- Les formules de distance et l'expression $xx' + yy'$ du produit scalaire demandent un repère **orthonormé**.
- Dans l'espace, deux droites sans point commun ne sont pas forcément parallèles : elles peuvent ne pas être coplanaires.
