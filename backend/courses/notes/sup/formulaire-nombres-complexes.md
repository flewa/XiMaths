---
titre: Formulaire des nombres complexes
programmes: MPSI, MP2I, PCSI, PTSI, BCPST1, L1
ordre: 28
notion: nombres-complexes
---

## Cadre et notations

Tout complexe s'écrit $z = a + ib$ avec $a = \operatorname{Re} z$ et $b = \operatorname{Im} z$ réels, et $i^2 = -1$. Son **conjugué** est $\overline{z} = a - ib$ et son **module** $|z| = \sqrt{a^2 + b^2} = \sqrt{z \overline{z}}$. On identifie $z$ au point de coordonnées $(a, b)$ du plan.

Le cours : [Nombres complexes et trigonométrie](/rappels/nombres-complexes) ; les formules de trigonométrie : [Formulaire de trigonométrie](/rappels/formulaire-trigonometrie).

## Conjugué et module

$$
\overline{z + w} = \overline{z} + \overline{w}, \qquad \overline{zw} = \overline{z} \, \overline{w}, \qquad \operatorname{Re} z = \frac{z + \overline{z}}{2}, \qquad \operatorname{Im} z = \frac{z - \overline{z}}{2i},
$$

$$
\lvert zw \rvert = |z| \, |w|, \qquad \left| \frac{z}{w} \right| = \frac{|z|}{|w|}, \qquad \frac{1}{z} = \frac{\overline{z}}{|z|^2} \quad (z \neq 0),
$$

$$
\big| |z| - |w| \big| \leq |z + w| \leq |z| + |w|, \qquad |z + w|^2 = |z|^2 + 2 \operatorname{Re}(z \overline{w}) + |w|^2.
$$

$z$ est réel si et seulement si $z = \overline{z}$, imaginaire pur si et seulement si $z = -\overline{z}$. Égalité dans l'inégalité triangulaire, pour $z, w \neq 0$ : si et seulement si $\dfrac{w}{z}$ est un réel strictement positif.

## Forme exponentielle

Pour $\theta \in \R$, $e^{i\theta} = \cos \theta + i \sin \theta$, de module $1$. Tout $z \neq 0$ s'écrit $z = r e^{i\theta}$ avec $r = |z| > 0$ ; $\theta$ est **un argument** de $z$, défini à $2\pi$ près.

$$
e^{i\theta} e^{i\theta'} = e^{i(\theta + \theta')}, \qquad \overline{e^{i\theta}} = e^{-i\theta} = \frac{1}{e^{i\theta}}, \qquad e^{i\theta} = 1 \iff \theta \in 2\pi\Z,
$$

$$
\arg(zw) \equiv \arg z + \arg w, \qquad \arg \frac{z}{w} \equiv \arg z - \arg w, \qquad \arg \overline{z} \equiv -\arg z \quad [2\pi].
$$

Pour $a > 0$, $\arg(a + ib) \equiv \arctan \dfrac{b}{a}$ ; pour $a = 0$ et $b > 0$, l'argument vaut $\dfrac{\pi}{2}$. Exemple : $1 + i = \sqrt{2} \, e^{i\pi/4}$, $1 + i\sqrt{3} = 2 e^{i\pi/3}$.

## Formules de Moivre et d'Euler

Pour $\theta \in \R$ et $n \in \Z$ :

$$
(\cos \theta + i \sin \theta)^n = \cos(n\theta) + i \sin(n\theta), \qquad \cos \theta = \frac{e^{i\theta} + e^{-i\theta}}{2}, \qquad \sin \theta = \frac{e^{i\theta} - e^{-i\theta}}{2i}.
$$

**Angle moitié** : $e^{ia} + e^{ib} = 2\cos\left(\dfrac{a - b}{2}\right) e^{i(a + b)/2}$ et $e^{ia} - e^{ib} = 2i \sin\left(\dfrac{a - b}{2}\right) e^{i(a + b)/2}$. Utile pour $1 + e^{i\theta}$ et pour les sommes $\sum \cos(k\theta)$.

**Exponentielle complexe** : $e^{a + ib} = e^a e^{ib}$, et $e^z = e^w \iff z - w \in 2i\pi\Z$.

## Racines $n$-ièmes

Pour $n \geq 1$, les **racines $n$-ièmes de l'unité** sont les $n$ complexes $\omega_k = e^{2ik\pi/n}$, $k \in \{0, \dots, n - 1\}$. Elles forment le groupe $\mathbb{U}_n$ et :

$$
\sum_{k=0}^{n-1} \omega_k = 0 \quad (n \geq 2), \qquad \prod_{k=0}^{n-1} (X - \omega_k) = X^n - 1, \qquad 1 + j + j^2 = 0 \text{ avec } j = e^{2i\pi/3}.
$$

Si $a = r e^{i\theta}$ avec $r > 0$, les racines $n$-ièmes de $a$ sont les $\sqrt[n]{r} \, e^{i(\theta + 2k\pi)/n}$, $k \in \{0, \dots, n - 1\}$.

## Équations du second degré

Pour $az^2 + bz + c = 0$ avec $a, b, c \in \C$ et $a \neq 0$, on pose $\Delta = b^2 - 4ac$ et on cherche $\delta$ tel que $\delta^2 = \Delta$. Les solutions sont $\dfrac{-b \pm \delta}{2a}$, de somme $-\dfrac{b}{a}$ et de produit $\dfrac{c}{a}$.

**Racines carrées de $u + iv$** : on cherche $\delta = x + iy$ avec $x^2 - y^2 = u$, $x^2 + y^2 = \sqrt{u^2 + v^2}$ et $2xy = v$ (cette dernière équation donne le signe relatif de $x$ et $y$).

## Géométrie

- Distance : $AB = |z_B - z_A|$. Milieu : $\dfrac{z_A + z_B}{2}$.
- Angle orienté : $(\overrightarrow{AB}, \overrightarrow{AC}) \equiv \arg \dfrac{z_C - z_A}{z_B - z_A} \ [2\pi]$.
- $A, B, C$ distincts sont **alignés** si et seulement si $\dfrac{z_C - z_A}{z_B - z_A} \in \R$ ; $(AB) \perp (AC)$ si et seulement si ce quotient est imaginaire pur.
- Translation : $z \mapsto z + b$ ; rotation de centre $\Omega$ et d'angle $\theta$ : $z \mapsto z_\Omega + e^{i\theta}(z - z_\Omega)$ ; homothétie : $z \mapsto z_\Omega + k(z - z_\Omega)$ avec $k \in \R^*$.
- Une **similitude directe** s'écrit $z \mapsto az + b$ avec $a \neq 0$ : si $a \neq 1$, son centre est le point fixe, son rapport $|a|$ et son angle $\arg a$.

## Pièges fréquents

- Il n'y a pas d'ordre sur $\C$ : on ne compare que des modules ou des parties réelles.
- $\sqrt{z}$ n'a pas de sens pour un complexe : tout $z \neq 0$ a **deux** racines carrées opposées.
- $\arg(a + ib) = \arctan \dfrac{b}{a}$ n'est vrai que pour $a > 0$ : pour $a < 0$, il faut ajouter $\pi$.
- $|z + w| = |z| + |w|$ seulement dans le cas d'égalité : en général, le module d'une somme n'est pas la somme des modules.
