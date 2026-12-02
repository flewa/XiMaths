---
titre: Groupes, anneaux et corps
programmes: L2, L3
ordre: 3
notion: groupes-anneaux
---

## Cadre et notations

Un **groupe** $(G, \cdot)$ est un ensemble muni d'une loi associative, avec un neutre $e$, où tout élément a un inverse. Un **sous-groupe** $H$ est une partie non vide stable par $(x, y) \mapsto xy^{-1}$. Un **morphisme** $f : G \to G'$ vérifie $f(xy) = f(x) f(y)$ ; son **noyau** $\operatorname{Ker} f = f^{-1}(\{e'\})$ est un sous-groupe, et $f$ est injectif si et seulement si $\operatorname{Ker} f = \{e\}$.

## Ordre et théorème de Lagrange

Le sous-groupe **engendré** par $x$ est $\langle x \rangle = \{x^k : k \in \Z\}$. L'**ordre** de $x$ est le plus petit $n \geq 1$ tel que $x^n = e$ (s'il existe) ; c'est le cardinal de $\langle x \rangle$, et $x^k = e \iff n \mid k$.

> **Théorème (Lagrange).** Si $G$ est fini et $H$ un sous-groupe de $G$, alors $|H|$ divise $|G|$. En particulier, l'ordre de tout élément divise $|G|$, et $x^{|G|} = e$.

Conséquences : un groupe d'ordre premier est cyclique ; le **petit théorème de Fermat** $a^{p-1} \equiv 1 \ [p]$ pour $p$ premier ne divisant pas $a$, et le théorème d'Euler $a^{\varphi(n)} \equiv 1 \ [n]$ si $\operatorname{pgcd}(a, n) = 1$.

## Groupes cycliques

- Les sous-groupes de $(\Z, +)$ sont les $n\Z$, $n \in \N$.
- Tout groupe **monogène** est isomorphe à $\Z$ ou à un $\Z/n\Z$ ; un groupe **cyclique** est un groupe monogène fini.
- $\Z/n\Z$ a un unique sous-groupe d'ordre $d$ pour chaque diviseur $d$ de $n$. Ses générateurs sont les $\overline{k}$ avec $\operatorname{pgcd}(k, n) = 1$ : il y en a $\varphi(n)$, et $\sum_{d \mid n} \varphi(d) = n$.
- (**Chinois**) Si $\operatorname{pgcd}(m, n) = 1$, $\Z/mn\Z \simeq \Z/m\Z \times \Z/n\Z$, et $\varphi(mn) = \varphi(m) \varphi(n)$.

## Sous-groupes distingués et quotients

Un sous-groupe $H$ est **distingué** si $gHg^{-1} = H$ pour tout $g \in G$. Le noyau d'un morphisme est distingué, et tout sous-groupe d'un groupe abélien l'est. Si $H$ est distingué, l'ensemble $G/H$ des classes $gH$ est un groupe pour $(gH)(g'H) = gg'H$, d'ordre $[G : H] = |G| / |H|$ si $G$ est fini.

> **Théorème (premier théorème d'isomorphisme).** Si $f : G \to G'$ est un morphisme, alors $G / \operatorname{Ker} f \simeq \operatorname{Im} f$.

## Actions de groupe

Une **action** de $G$ sur un ensemble $X$ est un morphisme de $G$ dans le groupe des bijections de $X$ ; on note $g \cdot x$. L'**orbite** de $x$ est $G \cdot x$, son **stabilisateur** $G_x = \{g : g \cdot x = x\}$ est un sous-groupe.

> **Théorème.** Si $G$ est fini : $|G \cdot x| = [G : G_x] = \dfrac{|G|}{|G_x|}$ (relation orbite-stabilisateur), et le nombre d'orbites vaut $\dfrac{1}{|G|} \displaystyle \sum_{g \in G} |\operatorname{Fix}(g)|$ (formule de Burnside).

Par l'action de $G$ sur lui-même par conjugaison, on obtient l'**équation aux classes** $|G| = |Z(G)| + \sum_i [G : C(x_i)]$. Conséquences : le centre d'un $p$-groupe non trivial n'est pas trivial, tout groupe d'ordre $p^2$ est abélien, et (**Cauchy**) si $p$ premier divise $|G|$, $G$ a un élément d'ordre $p$.

## Groupe symétrique

Toute permutation de $\mathfrak{S}_n$ se décompose en produit de cycles à supports disjoints, de façon unique à l'ordre près ; l'ordre de la permutation est le ppcm des longueurs des cycles. Les transpositions engendrent $\mathfrak{S}_n$.

La **signature** $\varepsilon : \mathfrak{S}_n \to \{-1, 1\}$ est l'unique morphisme non trivial pour $n \geq 2$ ; un cycle de longueur $k$ a pour signature $(-1)^{k-1}$. Son noyau, le groupe **alterné** $\mathfrak{A}_n$, est d'ordre $\dfrac{n!}{2}$ et engendré par les 3-cycles pour $n \geq 3$.

## Anneaux et idéaux

Un **anneau** $(A, +, \times)$ est ici commutatif et unitaire. Un **idéal** $I$ est un sous-groupe additif tel que $ax \in I$ pour tous $a \in A$, $x \in I$ ; le noyau d'un morphisme d'anneaux est un idéal, et $A/I$ est un anneau.

- $A$ est **intègre** si $ab = 0 \implies a = 0$ ou $b = 0$. Un idéal $I$ est **premier** si $A/I$ est intègre, **maximal** si $A/I$ est un corps.
- $A$ est **principal** s'il est intègre et si tout idéal s'écrit $aA$. Un anneau **euclidien** est principal : $\Z$, $\K[X]$ et $\Z[i]$ le sont.
- Dans un anneau principal, on dispose du pgcd, de l'identité de Bézout, du lemme de Gauss et de la décomposition en irréductibles.
- Les éléments inversibles de $\Z/n\Z$ sont les $\overline{k}$ avec $\operatorname{pgcd}(k, n) = 1$.

## Corps

$\Z/n\Z$ est un corps si et seulement si $n$ est premier ; on le note $\mathbb{F}_p$. Si $P \in \K[X]$ est irréductible, $\K[X]/(P)$ est un corps, de dimension $\deg P$ sur $\K$ : par exemple $\R[X]/(X^2 + 1) \simeq \C$, et $\mathbb{F}_2[X]/(X^2 + X + 1)$ est un corps à $4$ éléments.

- La **caractéristique** d'un corps est $0$ ou un nombre premier $p$ ; un corps fini a $p^n$ éléments.
- Le groupe multiplicatif d'un corps fini est **cyclique**.
- Un polynôme de degré $2$ ou $3$ est irréductible sur un corps si et seulement s'il n'a pas de racine.

## Pièges fréquents

- La réciproque du théorème de Lagrange est fausse : $\mathfrak{A}_4$, d'ordre $12$, n'a pas de sous-groupe d'ordre $6$.
- $G/H$ n'est un groupe que si $H$ est **distingué**.
- Un sous-anneau n'est pas un idéal : $\Z$ est un sous-anneau de $\Q$, mais le seul idéal de $\Q$ contenant $1$ est $\Q$.
- Le critère « pas de racine » ne vaut qu'en degré $2$ ou $3$ : $(X^2 + 1)^2$ n'a pas de racine réelle mais est réductible sur $\R$.
- $(\Z/n\Z)^\times$ n'est pas toujours cyclique : $(\Z/8\Z)^\times$ ne l'est pas.
