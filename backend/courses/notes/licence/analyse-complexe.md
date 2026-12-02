---
titre: Analyse complexe : fonctions holomorphes et résidus
programmes: L3
ordre: 5
notion: integrales-generalisees
---

## Cadre et notations

Dans toute la fiche, $U$ est un ouvert de $\C$ et $f : U \to \C$. On écrit $z = x + iy$ et $f = P + iQ$ avec $P, Q$ à valeurs réelles. $D(a, r)$ est le disque ouvert de centre $a$ et de rayon $r$, et $C(a, r)$ son bord, parcouru une fois dans le sens direct.

## Fonctions holomorphes

> **Définition.** $f$ est **holomorphe** sur $U$ si, en tout $z_0 \in U$, le quotient $\dfrac{f(z) - f(z_0)}{z - z_0}$ a une limite $f'(z_0)$ quand $z \to z_0$.

> **Proposition (Cauchy-Riemann).** $f$ est holomorphe sur $U$ si et seulement si $P$ et $Q$ sont différentiables sur $U$ et vérifient $\dfrac{\partial P}{\partial x} = \dfrac{\partial Q}{\partial y}$ et $\dfrac{\partial P}{\partial y} = -\dfrac{\partial Q}{\partial x}$.

Les polynômes, l'exponentielle et les sommes de séries entières (sur leur disque de convergence) sont holomorphes. La fonction $z \mapsto \overline{z}$ ne l'est nulle part.

## Intégrales le long d'un chemin

Pour un chemin $\gamma : [a, b] \to U$ de classe $\mathcal{C}^1$ par morceaux, $\displaystyle \int_\gamma f(z) \, \mathrm{d}z = \int_a^b f(\gamma(t)) \gamma'(t) \, \mathrm{d}t$, et $\displaystyle \left| \int_\gamma f \right| \leq L(\gamma) \sup_\gamma |f|$, où $L(\gamma)$ est la longueur du chemin. Exemple fondamental :

$$
\int_{C(a, r)} (z - a)^n \, \mathrm{d}z = \begin{cases} 2i\pi & \text{si } n = -1, \\ 0 & \text{si } n \in \Z \setminus \{-1\}. \end{cases}
$$

Si $f$ a une primitive $F$ sur $U$, l'intégrale sur un chemin fermé est nulle ; c'est pourquoi $\dfrac{1}{z}$ n'a pas de primitive sur $\C^*$.

## Théorème et formule de Cauchy

> **Théorème (Cauchy).** Si $U$ est **étoilé** et $f$ holomorphe sur $U$, alors $\int_\gamma f = 0$ pour tout chemin fermé $\gamma$ dans $U$, et $f$ a une primitive sur $U$.

> **Formule de Cauchy.** Si $f$ est holomorphe sur $U$ et $\overline{D}(a, r) \subset U$, alors pour tout $z \in D(a, r)$ :
>
> $$
> f(z) = \frac{1}{2i\pi} \int_{C(a, r)} \frac{f(w)}{w - z} \, \mathrm{d}w.
> $$

Conséquences :

- **Analyticité.** $f$ est développable en série entière sur tout disque $D(a, r) \subset U$, donc de classe $\mathcal{C}^\infty$, avec $f^{(n)}(a) = \dfrac{n!}{2i\pi} \displaystyle \int_{C(a, r)} \frac{f(w)}{(w - a)^{n+1}} \, \mathrm{d}w$.
- **Inégalités de Cauchy.** $\left|f^{(n)}(a)\right| \leq \dfrac{n!}{r^n} \sup_{C(a, r)} |f|$.
- **Liouville.** Une fonction holomorphe sur $\C$ et bornée est constante. D'où le **théorème de d'Alembert-Gauss** : tout polynôme non constant a une racine dans $\C$.
- **Zéros isolés.** Si $U$ est connexe et $f$ non nulle, ses zéros sont isolés. Deux fonctions holomorphes qui coïncident sur une partie de $U$ ayant un point d'accumulation dans $U$ sont égales (**prolongement analytique**).
- **Principe du maximum.** Si $U$ est connexe et $|f|$ atteint un maximum local, $f$ est constante.

## Singularités et résidus

Si $f$ est holomorphe sur $D(a, r) \setminus \{a\}$, elle s'écrit $f(z) = \sum_{n \in \Z} c_n (z - a)^n$ (**série de Laurent**). Le point $a$ est une singularité **effaçable** si $c_n = 0$ pour tout $n < 0$, un **pôle d'ordre $m$** si $c_{-m} \neq 0$ et $c_n = 0$ pour $n < -m$, une singularité **essentielle** sinon. Le **résidu** est $\operatorname{Res}(f, a) = c_{-1}$.

- Pôle simple : $\operatorname{Res}(f, a) = \lim_{z \to a} (z - a) f(z)$ ; si $f = \dfrac{g}{h}$ avec $g(a) \neq 0$, $h(a) = 0$ et $h'(a) \neq 0$, alors $\operatorname{Res}(f, a) = \dfrac{g(a)}{h'(a)}$.
- Pôle d'ordre $m$ : $\operatorname{Res}(f, a) = \dfrac{1}{(m - 1)!} \lim_{z \to a} \dfrac{\mathrm{d}^{m-1}}{\mathrm{d}z^{m-1}} \big((z - a)^m f(z)\big)$.

> **Théorème des résidus.** Soit $f$ holomorphe sur un ouvert étoilé $U$ privé d'un nombre fini de points $a_1, \dots, a_p$, et $\gamma$ un lacet de $U$ qui ne passe par aucun $a_k$. Alors
>
> $$
> \int_\gamma f(z) \, \mathrm{d}z = 2i\pi \sum_{k=1}^{p} \operatorname{Ind}_\gamma(a_k) \operatorname{Res}(f, a_k),
> $$
>
> où l'indice $\operatorname{Ind}_\gamma(a)$ compte les tours de $\gamma$ autour de $a$ ; il vaut $1$ pour un point intérieur à un cercle parcouru une fois dans le sens direct.

## Calcul d'intégrales réelles

- **Fractions rationnelles en $\cos \theta$, $\sin \theta$.** Avec $z = e^{i\theta}$, $\cos \theta = \dfrac{z + z^{-1}}{2}$, $\sin \theta = \dfrac{z - z^{-1}}{2i}$ et $\mathrm{d}\theta = \dfrac{\mathrm{d}z}{iz}$, l'intégrale sur $[0, 2\pi]$ devient une intégrale sur $C(0, 1)$. Ainsi $\displaystyle \int_0^{2\pi} \frac{\mathrm{d}\theta}{a + \cos \theta} = \frac{2\pi}{\sqrt{a^2 - 1}}$ pour $a > 1$.
- **Fractions rationnelles sur $\R$.** Si $\deg Q \geq \deg P + 2$ et $Q$ n'a pas de racine réelle, on intègre sur le demi-cercle supérieur de rayon $R \to +\infty$ : $\displaystyle \int_{-\infty}^{+\infty} \frac{P}{Q} = 2i\pi \sum_{\operatorname{Im} a > 0} \operatorname{Res}\left(\frac{P}{Q}, a\right)$. Exemple : $\displaystyle \int_{-\infty}^{+\infty} \frac{\mathrm{d}x}{1 + x^2} = 2i\pi \cdot \frac{1}{2i} = \pi$.

## Pièges fréquents

- Holomorphe n'est pas « différentiable de $\R^2$ dans $\R^2$ » : il faut en plus les équations de Cauchy-Riemann.
- Le théorème de Cauchy demande un ouvert sans trou (étoilé, ou simplement connexe) : sur $\C^*$, $\int_{C(0, 1)} \dfrac{\mathrm{d}z}{z} = 2i\pi \neq 0$.
- Dans la méthode du demi-cercle, il faut montrer que l'intégrale sur l'arc tend vers $0$, en majorant $|f|$ sur l'arc par la longueur $\pi R$.
- Les zéros isolés exigent un ouvert **connexe** : sur la réunion de deux disques disjoints, une fonction peut être nulle sur l'un et pas sur l'autre.
