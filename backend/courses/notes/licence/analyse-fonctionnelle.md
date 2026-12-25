---
titre: Analyse fonctionnelle : espaces de Banach et de Hilbert
programmes: M1, M2
ordre: 10
notion: analyse-fonctionnelle
---

## Cadre et notations

$E$ et $F$ sont des espaces vectoriels normés sur $\K = \R$ ou $\C$. On note $\mathcal{L}(E, F)$ l'espace des applications linéaires **continues** de $E$ dans $F$, muni de $\|T\| = \displaystyle \sup_{\|x\| \leq 1} \|T(x)\|$, et $E' = \mathcal{L}(E, \K)$ le **dual** de $E$. Un **espace de Banach** est un espace normé complet. Si $F$ est complet, $\mathcal{L}(E, F)$ l'est aussi.

- $E$ est complet si et seulement si toute série absolument convergente de $E$ converge.
- **Exemples.** $L^p$ et $\ell^p$ pour $1 \leq p \leq +\infty$, et $\mathcal{C}([0, 1])$ avec la norme uniforme.
- **Théorème de Riesz.** La boule unité fermée de $E$ est compacte si et seulement si $\dim E < +\infty$.

Le cours : [Espaces vectoriels normés](/rappels/espaces-vectoriels-normes), [Espaces métriques](/rappels/espaces-metriques) et [Intégrale de Lebesgue](/rappels/integrale-lebesgue). Le premier théorème ci-dessous se déduit du [théorème de Baire](/articles/theoreme-de-baire).

## Les théorèmes de Banach

> **Théorème (Banach-Steinhaus).** Soit $E$ un espace de Banach et $(T_i)_{i \in I}$ une famille de $\mathcal{L}(E, F)$. Si $\displaystyle \sup_{i \in I} \|T_i(x)\| < +\infty$ pour tout $x \in E$, alors $\displaystyle \sup_{i \in I} \|T_i\| < +\infty$.

En particulier, si $(T_n)$ est une suite de $\mathcal{L}(E, F)$ telle que $T_n(x)$ converge pour tout $x \in E$, la limite est linéaire et **continue**.

> **Théorème (application ouverte, graphe fermé).** Soient $E$ et $F$ deux espaces de Banach.
>
> - Si $T \in \mathcal{L}(E, F)$ est surjective, l'image d'un ouvert est un ouvert. Si $T$ est bijective, $T^{-1}$ est continue.
> - Si $T : E \to F$ est linéaire et si son graphe est fermé dans $E \times F$, alors $T$ est continue.

> **Théorème (Hahn-Banach).** Soit $G$ un sous-espace vectoriel de $E$ et $g \in G'$. Il existe $f \in E'$ qui prolonge $g$, avec $\|f\| = \|g\|$.

- Pour tout $x \neq 0$, il existe $f \in E'$ telle que $\|f\| = 1$ et $f(x) = \|x\|$.
- $G$ est dense dans $E$ si et seulement si la seule forme linéaire continue nulle sur $G$ est la forme nulle.
- **Dual de $L^p$.** Pour $1 \leq p < +\infty$ et une mesure $\sigma$-finie, $(L^p)'$ s'identifie à $L^q$, avec $\dfrac{1}{p} + \dfrac{1}{q} = 1$.

## Espaces de Hilbert

Un **espace de Hilbert** $H$ est un espace muni d'un produit scalaire $\langle \cdot, \cdot \rangle$, linéaire à gauche, et complet pour la norme associée.

> **Théorème (projection).** Soit $C$ une partie convexe, fermée et non vide de $H$. Pour tout $x \in H$, il existe un unique $p \in C$ tel que $\|x - p\| = d(x, C)$. C'est l'unique point de $C$ tel que $\operatorname{Re} \langle x - p, y - p \rangle \leq 0$ pour tout $y \in C$.
>
> Si $G$ est un sous-espace vectoriel **fermé**, alors $H = G \oplus G^\perp$.

> **Théorème (représentation de Riesz).** Pour toute $f \in H'$, il existe un unique $a \in H$ tel que $f(x) = \langle x, a \rangle$ pour tout $x \in H$. De plus $\|f\| = \|a\|$.

> **Théorème (Lax-Milgram).** Soit $H$ un espace de Hilbert réel, $a$ une forme bilinéaire continue sur $H$ et $\alpha > 0$ tel que $a(u, u) \geq \alpha \|u\|^2$ pour tout $u \in H$. Pour toute $\ell \in H'$, il existe un unique $u \in H$ tel que $a(u, v) = \ell(v)$ pour tout $v \in H$, et $\|u\| \leq \dfrac{\|\ell\|}{\alpha}$.

**Bases hilbertiennes.** Une famille orthonormée $(e_n)_{n \in \N}$ est une base hilbertienne si $\operatorname{Vect}(e_n)_{n \in \N}$ est dense dans $H$. Alors, pour tout $x \in H$,

$$
x = \sum_{n=0}^{+\infty} \langle x, e_n \rangle e_n, \qquad \|x\|^2 = \sum_{n=0}^{+\infty} |\langle x, e_n \rangle|^2.
$$

**Convergence faible.** On écrit $x_n \rightharpoonup x$ si $\langle x_n, y \rangle \to \langle x, y \rangle$ pour tout $y \in H$. Alors $(x_n)$ est bornée et $\|x\| \leq \liminf \|x_n\|$. De toute suite bornée, on extrait une suite faiblement convergente. Si de plus $\|x_n\| \to \|x\|$, alors $x_n \to x$ en norme.

## Opérateurs compacts et spectre

$T \in \mathcal{L}(E, F)$ est **compact** si l'image de la boule unité est relativement compacte. Si $F$ est complet, les opérateurs compacts forment un sous-espace fermé de $\mathcal{L}(E, F)$. En particulier, une limite d'opérateurs de rang fini est compacte.

Le **spectre** de $T \in \mathcal{L}(E)$ est l'ensemble des $\lambda \in \K$ tels que $T - \lambda \operatorname{Id}$ ne soit pas bijectif. Pour un espace de Banach complexe non nul, il est compact, non vide, et contenu dans le disque de rayon $\|T\|$.

> **Théorème spectral.** Soit $H$ un espace de Hilbert séparable et $T \in \mathcal{L}(H)$ compact et autoadjoint. Il existe une base hilbertienne de $H$ formée de vecteurs propres de $T$. Les valeurs propres sont réelles, celles qui sont non nulles ont une multiplicité finie, et s'il y en a une infinité, elles tendent vers $0$.

**Alternative de Fredholm.** Si $E$ est un espace de Banach et $T \in \mathcal{L}(E)$ est compact, $\operatorname{Id} - T$ est injectif si et seulement s'il est surjectif.

## Exemples

- **Suite faiblement convergente.** Dans $H$, si $(e_n)$ est une base hilbertienne, $e_n \rightharpoonup 0$ d'après l'égalité de Parseval, alors que $\|e_n\| = 1$.
- **Opérateur de Volterra.** Sur $L^2([0, 1])$, $T(f)(x) = \displaystyle \int_0^x f(t) \, \mathrm{d}t$ est compact. Il n'a aucune valeur propre : si $T(f) = \lambda f$ avec $\lambda \neq 0$, alors $\lambda f' = f$ et $f(0) = 0$, donc $f = 0$. Si $T(f) = 0$, alors $f = 0$ presque partout. Son spectre est $\{0\}$.

## Pièges fréquents

- En dimension infinie, une application linéaire peut ne pas être continue, et la borne supérieure qui définit $\|T\|$ peut ne pas être atteinte.
- Injectif n'implique pas surjectif : le décalage $(x_0, x_1, \dots) \mapsto (0, x_0, x_1, \dots)$ de $\ell^2$ est injectif et n'est pas surjectif.
- L'égalité $H = G \oplus G^\perp$ demande que $G$ soit **fermé**. Sinon, $G^\perp$ peut être nul alors que $G \neq H$.
- Le dual de $L^\infty$ est en général strictement plus grand que $L^1$.
