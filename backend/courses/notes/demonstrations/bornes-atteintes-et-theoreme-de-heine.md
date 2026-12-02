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

**1. $f$ est bornée.** Supposons $f$ non majorée. Pour tout $n \in \N$, il existe $x_n \in [a, b]$ tel que $f(x_n) \geq n$. La suite $(x_n)$ est bornée ; par Bolzano-Weierstrass, elle a une sous-suite $(x_{\varphi(n)})$ qui converge vers un réel $\ell$, et $\ell \in [a, b]$ en passant à la limite dans $a \leq x_{\varphi(n)} \leq b$. Par continuité, $f(x_{\varphi(n)}) \to f(\ell)$, alors que $f(x_{\varphi(n)}) \geq \varphi(n) \geq n \to +\infty$ : contradiction. Donc $f$ est majorée ; de même, elle est minorée.

**1. $f$ atteint sa borne supérieure.** Soit $M = \sup_{[a, b]} f$, qui existe d'après ce qui précède. Par la caractérisation de la borne supérieure, pour tout $n \geq 1$ il existe $x_n \in [a, b]$ tel que $M - \dfrac{1}{n} < f(x_n) \leq M$. Comme ci-dessus, une sous-suite $(x_{\varphi(n)})$ converge vers $d \in [a, b]$, et par continuité $f(x_{\varphi(n)}) \to f(d)$. Or $f(x_{\varphi(n)}) \to M$ par encadrement. Donc $f(d) = M$. On procède de même pour le minimum, ou on applique ce résultat à $-f$.

**2. Théorème de Heine.** Supposons $f$ non uniformément continue : il existe $\varepsilon > 0$ tel que, pour tout $\delta > 0$, on trouve $x, y \in [a, b]$ avec $|x - y| \leq \delta$ et $|f(x) - f(y)| > \varepsilon$. Avec $\delta = \dfrac{1}{n}$, on obtient deux suites $(x_n)$, $(y_n)$ de $[a, b]$ telles que

$$
\lvert x_n - y_n \rvert \leq \frac{1}{n} \qquad \text{et} \qquad |f(x_n) - f(y_n)| > \varepsilon.
$$

Par Bolzano-Weierstrass, une sous-suite $(x_{\varphi(n)})$ converge vers $\ell \in [a, b]$. Alors $y_{\varphi(n)} \to \ell$ aussi, puisque $|y_{\varphi(n)} - x_{\varphi(n)}| \leq \dfrac{1}{\varphi(n)} \to 0$. Par continuité de $f$ en $\ell$, $f(x_{\varphi(n)}) - f(y_{\varphi(n)}) \to f(\ell) - f(\ell) = 0$, ce qui contredit $|f(x_{\varphi(n)}) - f(y_{\varphi(n)})| > \varepsilon$ pour tout $n$.

## Remarques

- **Le segment est indispensable.** Sur $]0, 1]$, $x \mapsto \dfrac{1}{x}$ est continue mais non bornée, et $x \mapsto \sin \dfrac{1}{x}$ est bornée mais pas uniformément continue. Sur $[0, +\infty[$, $x \mapsto x^2$ n'est pas uniformément continue.
- **Utilisation de Heine.** C'est l'argument qui montre qu'une fonction continue sur un segment est intégrable au sens de Riemann, et qu'elle est limite uniforme de fonctions en escalier ou affines par morceaux.
- **Généralisation.** Les deux énoncés restent vrais pour une fonction continue sur un **compact** d'un espace métrique, avec la même preuve, la propriété de Bolzano-Weierstrass étant la définition séquentielle de la compacité.
- Ces théorèmes sont des théorèmes d'existence : ils ne disent pas où le maximum est atteint. Pour le trouver, on étudie les points critiques intérieurs ($f'(x) = 0$) et les bornes $a$ et $b$.
