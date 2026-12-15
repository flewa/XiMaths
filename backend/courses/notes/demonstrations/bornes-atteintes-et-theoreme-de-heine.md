---
titre: Fonctions continues sur un segment : bornes atteintes et théorème de Heine
programmes: MPSI, MP2I, PCSI, PTSI, L1
statut: au-programme
ordre: 30
notion: limites-continuite
---

## Énoncé

> **Théorème.** Soit $f : [a, b] \to \R$ continue sur un segment.
>
> 1. (**Bornes atteintes**) $f$ est bornée et atteint ses bornes : il existe $c, d \in [a, b]$ tels que $f(c) = \min_{[a, b]} f$ et $f(d) = \max_{[a, b]} f$.
> 2. (**Heine**) $f$ est uniformément continue : pour tout $\varepsilon > 0$, il existe $\delta > 0$ tel que, pour tous $x, y \in [a, b]$, $|x - y| \leq \delta \implies |f(x) - f(y)| \leq \varepsilon$.

Avec le théorème des valeurs intermédiaires, on obtient : l'image d'un segment par une fonction continue est un segment.

## Idée

Les deux preuves raisonnent par l'absurde et fabriquent une suite de points du segment ; le théorème de Bolzano-Weierstrass en extrait une sous-suite convergente, dont la limite reste dans $[a, b]$ parce qu'un segment est fermé, et la continuité en ce point donne la contradiction.

## Démonstration

Les trois parties reposent sur le théorème de Bolzano-Weierstrass, appliqué à des suites du segment $[a, b]$. Si une sous-suite $(x_{\varphi(n)})$ d'une telle suite converge vers $\ell$, alors $\ell \in [a, b]$, en passant à la limite dans $a \leq x_{\varphi(n)} \leq b$.

### Étape 1 : $f$ est bornée

Supposons $f$ non majorée. Alors

$$
\forall n \in \N, \quad \exists x_n \in [a, b], \quad f(x_n) \geq n.
$$

La suite $(x_n)$ est bornée : par Bolzano-Weierstrass, une sous-suite $(x_{\varphi(n)})$ converge vers un réel $\ell \in [a, b]$. Alors :

- par continuité de $f$ en $\ell$, $f(x_{\varphi(n)}) \to f(\ell)$ ;
- mais $f(x_{\varphi(n)}) \geq \varphi(n) \geq n$, donc $f(x_{\varphi(n)}) \to +\infty$.

C'est contradictoire : $f$ est majorée. De même, $f$ est minorée.

### Étape 2 : $f$ atteint ses bornes

Soit $M = \sup_{[a, b]} f$, qui existe d'après l'étape 1. Par la caractérisation de la borne supérieure :

$$
\forall n \geq 1, \quad \exists x_n \in [a, b], \quad M - \frac{1}{n} < f(x_n) \leq M.
$$

Une sous-suite $(x_{\varphi(n)})$ converge vers un réel $d \in [a, b]$. Alors :

- par continuité, $f(x_{\varphi(n)}) \to f(d)$ ;
- par encadrement, $f(x_{\varphi(n)}) \to M$.

Donc $f(d) = M$. Pour le minimum, on procède de même, ou on applique ce résultat à $-f$.

### Étape 3 : théorème de Heine

Supposons $f$ non uniformément continue :

$$
\exists \varepsilon > 0, \quad \forall \delta > 0, \quad \exists x, y \in [a, b], \quad |x - y| \leq \delta \quad \text{et} \quad |f(x) - f(y)| > \varepsilon.
$$

Avec $\delta = \dfrac{1}{n}$, on obtient deux suites $(x_n)$ et $(y_n)$ de $[a, b]$ telles que, pour tout $n \geq 1$,

$$
\lvert x_n - y_n \rvert \leq \frac{1}{n} \qquad \text{et} \qquad |f(x_n) - f(y_n)| > \varepsilon.
$$

Par Bolzano-Weierstrass, une sous-suite $(x_{\varphi(n)})$ converge vers un réel $\ell \in [a, b]$. Alors :

- $y_{\varphi(n)} \to \ell$ aussi, puisque $|y_{\varphi(n)} - x_{\varphi(n)}| \leq \dfrac{1}{\varphi(n)} \to 0$ ;
- par continuité de $f$ en $\ell$,
  $$
  f(x_{\varphi(n)}) - f(y_{\varphi(n)}) \longrightarrow f(\ell) - f(\ell) = 0.
  $$

Cela contredit $|f(x_{\varphi(n)}) - f(y_{\varphi(n)})| > \varepsilon$ pour tout $n$ : $f$ est uniformément continue.

## Remarques

- **Le segment est indispensable.** Sur $]0, 1]$, $x \mapsto \dfrac{1}{x}$ est continue mais non bornée, et $x \mapsto \sin \dfrac{1}{x}$ est bornée mais pas uniformément continue. Sur $[0, +\infty[$, $x \mapsto x^2$ n'est pas uniformément continue.
- **Utilisation de Heine.** C'est l'argument qui montre qu'une fonction continue sur un segment est intégrable au sens de Riemann, et qu'elle est limite uniforme de fonctions en escalier ou affines par morceaux.
- **Généralisation.** Les deux énoncés restent vrais pour une fonction continue sur un **compact** d'un espace métrique, avec la même preuve, la propriété de Bolzano-Weierstrass étant la définition séquentielle de la compacité.
- Ces théorèmes sont des théorèmes d'existence : ils ne disent pas où le maximum est atteint. Pour le trouver, on étudie les points critiques intérieurs ($f'(x) = 0$) et les bornes $a$ et $b$.

Voir aussi : [Théorème de Bolzano-Weierstrass](/demonstrations/theoreme-de-bolzano-weierstrass) et [Limites et continuité](/rappels/limites-continuite).
