---
titre: Sous-groupes additifs de ℝ
programmes: MP, MPI, L2
statut: hors-programme
ordre: 18
notion: groupes-anneaux
---

## Énoncé

> **Théorème.** Soit $G$ un sous-groupe de $(\R, +)$. Alors, ou bien il existe un unique $a \geq 0$ tel que $G = a\Z$, ou bien $G$ est **dense** dans $\R$.
>
> **Corollaire.** Pour $\alpha \in \R$, le sous-groupe $\Z + \alpha\Z = \{ p + q\alpha : p, q \in \Z \}$ est dense dans $\R$ si et seulement si $\alpha$ est irrationnel.

## Idée

Tout se joue sur $a = \inf \left( G \cap \, ]0, +\infty[ \right)$. Si $a > 0$, c'est un élément de $G$ et tout élément de $G$ est un multiple de $a$, par une division euclidienne. Si $a = 0$, $G$ contient des éléments positifs aussi petits qu'on veut, et leurs multiples remplissent tous les intervalles.

## Démonstration

Si $G = \{0\}$, alors $G = 0\Z$. On suppose désormais $G \neq \{0\}$. Si $x \in G$ est non nul, $x$ ou $-x$ est un élément strictement positif de $G$, donc

$$
G_+ = G \cap \, ]0, +\infty[
$$

est non vide et minoré par $0$. Soit $a = \inf G_+ \geq 0$.

### Cas $a > 0$

**$a$ appartient à $G$.** Sinon, par la caractérisation de la borne inférieure :

- il existe $x \in G_+$ tel que $a < x < 2a$ (puisque $x \neq a$) ;
- puis $y \in G_+$ tel que $a < y < x$.

Alors $x - y \in G$ et $0 < x - y < 2a - a = a$ : c'est un élément de $G_+$ strictement inférieur à $a$, contradiction.

**$G = a\Z$.**

- $a \in G$, donc tous ses multiples entiers sont dans $G$ : $a\Z \subset G$.
- Réciproquement, soient $g \in G$ et $n = \left\lfloor \frac{g}{a} \right\rfloor$. Alors
  $$
  r = g - na \in G, \qquad 0 \leq r < a.
  $$
  Si $r > 0$, $r$ serait un élément de $G_+$ strictement inférieur à $a$ : donc $r = 0$, et $g = na \in a\Z$.

**Unicité.** $a$ est alors le plus petit élément strictement positif de $G$.

### Cas $a = 0$

Soit $]x, y[$ un intervalle avec $x < y$. Comme $\inf G_+ = 0 < y - x$, il existe $g \in G_+$ tel que $0 < g < y - x$. On pose

$$
n = \left\lfloor \frac{x}{g} \right\rfloor + 1, \qquad \text{de sorte que} \qquad n - 1 \leq \frac{x}{g} < n.
$$

Alors

$$
x < ng \leq x + g < y.
$$

L'élément $ng$ de $G$ appartient à $]x, y[$ : $G$ rencontre tout intervalle ouvert non vide, il est dense dans $\R$.

### Corollaire

- **$\alpha$ rationnel.** Si $\alpha = \frac{p}{q}$ avec $p \in \Z$ et $q \in \N^*$, alors $\Z + \alpha\Z \subset \frac{1}{q}\Z$, qui ne rencontre pas l'intervalle $\left] 0, \frac{1}{q} \right[$ : il n'est pas dense.
- **$\alpha$ irrationnel.** Supposons $\Z + \alpha\Z = a\Z$ avec $a \geq 0$. Alors $a > 0$, car $1 \in a\Z$, et il existe des entiers $m \neq 0$ et $m'$ tels que
  $$
  1 = ma, \qquad \alpha = m'a, \qquad \text{donc} \qquad \alpha = \frac{m'}{m} \in \Q,
  $$
  ce qui est contradictoire. Par le théorème, $\Z + \alpha\Z$ est dense.

## Remarques

- **Application.** $\pi$ est irrationnel, donc $\Z + 2\pi\Z$ est dense dans $\R$. Pour tout $t \in \R$, il existe donc des entiers $p_k$, $q_k$ avec $p_k + 2\pi q_k \to t$, d'où $\cos p_k = \cos(p_k + 2\pi q_k) \to \cos t$ : l'ensemble $\{ \cos n : n \in \Z \}$ est dense dans $[-1, 1]$.
- **Sous-groupes de $\Z$.** La même démonstration, dans le cas $a > 0$, montre que les sous-groupes de $(\Z, +)$ sont les $n\Z$, $n \in \N$ : c'est le point de départ de l'arithmétique.

Voir aussi : [Densité de ℚ et des irrationnels dans ℝ](/demonstrations/densite-de-q-dans-r) et [Irrationalité de e et de π](/demonstrations/irrationalite-de-e-et-de-pi).
