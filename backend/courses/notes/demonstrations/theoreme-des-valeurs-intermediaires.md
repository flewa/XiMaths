---
titre: Théorème des valeurs intermédiaires
programmes: MPSI, MP2I, PCSI, PTSI, BCPST1, L1
statut: au-programme
ordre: 29
notion: limites-continuite
---

## Énoncé

> **Théorème des valeurs intermédiaires.** Soit $f : [a, b] \to \R$ continue, avec $a < b$. Pour tout réel $y$ compris entre $f(a)$ et $f(b)$, il existe $c \in [a, b]$ tel que $f(c) = y$.

Forme équivalente : l'image d'un intervalle par une fonction continue est un intervalle.

## Idée

On se ramène à $f(a) \leq 0 \leq f(b)$ et on cherche un zéro par **dichotomie** : on coupe l'intervalle en deux et on garde la moitié aux bornes de laquelle $f$ change encore de signe. Les deux suites de bornes sont adjacentes, et leur limite commune est un zéro par continuité.

## Démonstration

**Réduction.** Quitte à remplacer $f$ par $f - y$ ou par $y - f$, on peut supposer

$$
f(a) \leq 0 \leq f(b),
$$

et chercher $c \in [a, b]$ tel que $f(c) = 0$.

### Étape 1 : construction par dichotomie

On pose $a_0 = a$ et $b_0 = b$. Supposons $a_n$ et $b_n$ construits, avec $f(a_n) \leq 0 \leq f(b_n)$, et notons $m_n = \dfrac{a_n + b_n}{2}$ :

- si $f(m_n) \leq 0$ : $a_{n+1} = m_n$ et $b_{n+1} = b_n$ ;
- sinon, $f(m_n) > 0$ : $a_{n+1} = a_n$ et $b_{n+1} = m_n$.

Dans les deux cas :

$$
f(a_{n+1}) \leq 0 \leq f(b_{n+1}), \qquad a_n \leq a_{n+1} \leq b_{n+1} \leq b_n, \qquad b_{n+1} - a_{n+1} = \frac{b_n - a_n}{2}.
$$

### Étape 2 : passage à la limite

- $(a_n)$ est croissante, $(b_n)$ est décroissante ;
- $b_n - a_n = \dfrac{b - a}{2^n} \longrightarrow 0$.

Les deux suites sont donc **adjacentes** : elles convergent vers une même limite $c \in [a, b]$. Par continuité de $f$ en $c$ :

$$
f(a_n) \longrightarrow f(c) \qquad \text{et} \qquad f(b_n) \longrightarrow f(c).
$$

On passe à la limite dans les inégalités larges :

$$
f(a_n) \leq 0 \implies f(c) \leq 0, \qquad f(b_n) \geq 0 \implies f(c) \geq 0.
$$

Donc $f(c) = 0$.

### Forme « intervalle »

Soient $I$ un intervalle et $u < v$ deux valeurs de $f$ sur $I$ : $u = f(x)$ et $v = f(x')$ avec $x, x' \in I$. Le théorème, appliqué à $f$ sur le segment d'extrémités $x$ et $x'$, donne

$$
\forall y \in [u, v], \quad \exists c \in I, \quad f(c) = y.
$$

Donc $f(I)$ est un intervalle.

## Remarques

- **Algorithme.** La preuve est constructive : après $n$ étapes, $c$ est connu à $\dfrac{b - a}{2^n}$ près. Dix étapes divisent l'incertitude par environ mille.
- **Autre preuve, par la borne supérieure.** Avec $f(a) \leq 0 \leq f(b)$, on pose $c = \sup\{x \in [a, b] : f(x) \leq 0\}$ et on montre par continuité que $f(c) = 0$. Les deux preuves reposent sur la complétude de $\R$ ; le théorème est faux sur $\Q$ : $x \mapsto x^2 - 2$ change de signe sur $[0, 2] \cap \Q$ sans s'y annuler.
- **Applications.** Un polynôme réel de degré impair a une racine réelle ; une fonction continue et injective sur un intervalle est strictement monotone ; une fonction continue de $[0, 1]$ dans $[0, 1]$ a un point fixe (appliquer le théorème à $x \mapsto f(x) - x$).
- La continuité ne peut pas être affaiblie en « $f$ prend toutes les valeurs intermédiaires » pour obtenir la réciproque : une dérivée vérifie la propriété des valeurs intermédiaires (théorème de Darboux) sans être forcément continue.

Voir aussi : [Limites et continuité](/rappels/limites-continuite) et [Fonctions continues sur un segment : bornes atteintes et théorème de Heine](/demonstrations/bornes-atteintes-et-theoreme-de-heine).
