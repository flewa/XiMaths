---
titre: Théorème de Lagrange sur les groupes finis
programmes: MP, MPI, L2
statut: au-programme
ordre: 39
notion: groupes-anneaux
---

## Énoncé

> **Théorème (Lagrange).** Soit $G$ un groupe fini, noté multiplicativement, de neutre $e$.
>
> 1. Si $H$ est un sous-groupe de $G$, alors $|H|$ divise $|G|$.
> 2. L'ordre de tout élément $x$ de $G$ divise $|G|$ ; en particulier, $x^{|G|} = e$.

Le programme de MP demande la démonstration du point 2 lorsque $G$ est commutatif. On donne cette preuve, puis la preuve générale par les classes à gauche.

## Idée

Dans le cas commutatif, multiplier par $x$ permute les éléments de $G$ : le produit de tous les éléments ne change pas, ce qui force $x^{|G|} = e$. Dans le cas général, on découpe $G$ en « translatés » $xH$ du sous-groupe, qui ont tous $|H|$ éléments.

## Démonstration

On note $n = |G|$.

**Rappel sur l'ordre.** L'ordre $d$ d'un élément $x$ est le plus petit entier $d \geq 1$ tel que $x^d = e$, et

$$
\forall m \in \Z, \quad x^m = e \iff d \mid m.
$$

En effet, si $m = dq + r$ avec $0 \leq r < d$, alors $x^r = x^m (x^d)^{-q} = x^m$, et $x^r = e$ force $r = 0$ par minimalité de $d$.

### Point 2, cas commutatif

Soit $x \in G$. L'application $y \mapsto xy$ est une bijection de $G$ sur $G$, de réciproque $y \mapsto x^{-1} y$. Le produit de tous les éléments de $G$ est donc aussi le produit des $xy$, $y \in G$. Comme $G$ est commutatif, on peut regrouper les facteurs $x$ :

$$
\prod_{y \in G} y = \prod_{y \in G} (xy) = x^n \prod_{y \in G} y.
$$

On simplifie par l'élément $\prod_{y \in G} y$ : $x^n = e$, donc l'ordre de $x$ divise $n$.

### Point 1, cas général

Pour $x \in G$, on note $xH = \{ xh : h \in H \}$ la **classe à gauche** de $x$ modulo $H$.

- **Chaque classe a $|H|$ éléments.** L'application $h \mapsto xh$ est injective (on simplifie par $x$), donc bijective de $H$ sur $xH$.
- **Deux classes sont égales ou disjointes.** Si $z \in xH \cap yH$, on écrit $z = xh = yh'$, d'où $x = y h' h^{-1}$. Alors
  $$
  \forall k \in H, \quad xk = y (h' h^{-1} k) \in yH,
  $$
  donc $xH \subset yH$ ; par symétrie, $xH = yH$.
- **Les classes recouvrent $G$.** $x = xe \in xH$.

Les classes distinctes forment donc une partition de $G$ en $r$ parties de $|H|$ éléments chacune :

$$
n = r \, |H|.
$$

### Point 2, cas général

Soit $x \in G$ d'ordre $d$. Le sous-groupe engendré par $x$ est

$$
\langle x \rangle = \{ e, x, \dots, x^{d-1} \},
$$

et ces $d$ éléments sont distincts : si $x^i = x^j$ avec $0 \leq i < j < d$, alors $x^{j-i} = e$ avec $0 < j - i < d$, ce qui contredit la minimalité de $d$. Le point 1, appliqué à $H = \langle x \rangle$, donne $d \mid n$, et

$$
x^n = (x^d)^{n/d} = e.
$$

## Remarques

- **Fermat et Euler.** Dans le groupe $(\Z/n\Z)^\times$ des inversibles, qui a $\varphi(n)$ éléments, le point 2 donne $a^{\varphi(n)} \equiv 1 \ [n]$ pour $a$ premier avec $n$. Pour $n = p$ premier, c'est le [petit théorème de Fermat](/demonstrations/petit-theoreme-de-fermat).
- **Groupes d'ordre premier.** Si $|G| = p$ est premier, tout élément $x \neq e$ a un ordre qui divise $p$ et diffère de $1$ : il vaut $p$, donc $G = \langle x \rangle$ est cyclique.
- **La réciproque est fausse.** Un diviseur de $|G|$ n'est pas toujours le cardinal d'un sous-groupe : le groupe alterné $\mathfrak{A}_4$, d'ordre $12$, n'a aucun sous-groupe d'ordre $6$. Elle est vraie pour les groupes cycliques, et, pour les diviseurs premiers, c'est le théorème de Cauchy.
- **Indice.** Le nombre $r = \frac{|G|}{|H|}$ de classes s'appelle l'**indice** de $H$ dans $G$.
