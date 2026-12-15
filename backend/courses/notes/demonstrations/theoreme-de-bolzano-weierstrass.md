---
titre: Théorème de Bolzano-Weierstrass
programmes: MPSI, MP2I, PCSI, PTSI, L1
statut: au-programme
ordre: 24
notion: suites-numeriques
---

## Énoncé

> **Théorème (Bolzano-Weierstrass).** Toute suite réelle bornée admet une sous-suite convergente.

Plus généralement, toute suite bornée de $\C$, ou de $\R^n$ muni de n'importe quelle norme, admet une sous-suite convergente.

## Idée

On montre d'abord que **toute** suite réelle a une sous-suite monotone, en regardant ses « pics » : les termes plus grands que tous les suivants. Une sous-suite monotone et bornée converge, par le théorème de la limite monotone.

## Démonstration

Soit $(u_n)$ une suite réelle. On dit que l'indice $n$ est un **pic** si

$$
\forall m > n, \quad u_n \geq u_m :
$$

aucun terme ultérieur ne dépasse $u_n$.

### Étape 1 : une sous-suite monotone

**Premier cas : une infinité de pics.** On les range dans l'ordre croissant, $n_0 < n_1 < n_2 < \cdots$. Comme $n_k$ est un pic et $n_{k+1} > n_k$ :

$$
u_{n_k} \geq u_{n_{k+1}} :
$$

la sous-suite $(u_{n_k})$ est décroissante.

**Second cas : un nombre fini de pics.** Il existe un indice $N$ au-delà duquel aucun indice n'est un pic. On pose $n_0 = N$.

- $n_0$ n'est pas un pic : il existe $n_1 > n_0$ tel que $u_{n_1} > u_{n_0}$.
- $n_1 > N$ n'est pas un pic : il existe $n_2 > n_1$ tel que $u_{n_2} > u_{n_1}$.
- Et ainsi de suite : on construit par récurrence une suite d'indices strictement croissante $(n_k)$ telle que $(u_{n_k})$ soit strictement croissante.

### Étape 2 : convergence

Dans les deux cas, $(u_n)$ a une sous-suite monotone. Si $(u_n)$ est bornée, cette sous-suite est monotone et bornée, donc convergente par le théorème de la limite monotone, qui repose sur l'existence de la borne supérieure dans $\R$.

### Extension à $\C$ et à $\R^n$

Soit $(z_n)$ une suite bornée de $\C$ ; les suites $(\operatorname{Re} z_n)$ et $(\operatorname{Im} z_n)$ sont bornées.

- On extrait de la première une sous-suite convergente $(\operatorname{Re} z_{\varphi(n)})$.
- On extrait de $(\operatorname{Im} z_{\varphi(n)})$ une sous-suite convergente $(\operatorname{Im} z_{\varphi(\psi(n))})$.
- Alors $(z_{\varphi(\psi(n))})$ converge, car ses deux parties convergent.

On procède de même coordonnée par coordonnée dans $\R^n$ ; toutes les normes y étant équivalentes, le résultat vaut pour chacune.

## Remarques

- **Autre preuve, par dichotomie.** Si $(u_n)$ est à valeurs dans $[a, b]$, l'une des deux moitiés de $[a, b]$ contient $u_n$ pour une infinité d'indices ; on la garde et on recommence. Les intervalles emboîtés obtenus ont une longueur qui tend vers $0$ et définissent, par le théorème des segments emboîtés, la limite d'une sous-suite.
- Le théorème est faux dans $\Q$ : les approximations décimales de $\sqrt{2}$ forment une suite bornée de rationnels sans sous-suite convergente dans $\Q$. Il repose sur la **complétude** de $\R$.
- Il est faux en dimension infinie : dans $\ell^2$, la suite $(e_n)$ des vecteurs de base est bornée, mais $\|e_n - e_m\| = \sqrt{2}$ pour $n \neq m$, donc aucune sous-suite n'est de Cauchy.
- Conséquence : une suite bornée qui n'a qu'une seule valeur d'adhérence converge vers elle.

Voir aussi : [Nombres réels et suites numériques](/rappels/suites-numeriques) et [Fonctions continues sur un segment : bornes atteintes et théorème de Heine](/demonstrations/bornes-atteintes-et-theoreme-de-heine).
