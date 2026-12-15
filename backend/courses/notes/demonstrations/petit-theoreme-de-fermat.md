---
titre: Petit théorème de Fermat
programmes: MPSI, MP2I, PCSI, L1, L2
statut: au-programme
ordre: 32
notion: congruences
---

## Énoncé

> **Petit théorème de Fermat.** Soit $p$ un nombre premier.
>
> 1. Pour tout entier $a$, $a^p \equiv a \ [p]$.
> 2. Si $p$ ne divise pas $a$, alors $a^{p-1} \equiv 1 \ [p]$.

## Idée

Deux preuves classiques. La première, par récurrence, repose sur le fait que $p$ divise les coefficients binomiaux $\dbinom{p}{k}$ pour $1 \leq k \leq p - 1$, si bien que $(a + 1)^p \equiv a^p + 1$ modulo $p$. La seconde remarque que multiplier par $a$ permute les restes non nuls modulo $p$.

## Démonstration

### Lemme : $p$ divise $\binom{p}{k}$ pour $1 \leq k \leq p - 1$

On a

$$
k \binom{p}{k} = p \binom{p - 1}{k - 1},
$$

donc $p$ divise $k \dbinom{p}{k}$. Comme $1 \leq k < p$ et $p$ est premier, $p$ est premier avec $k$ : le lemme de Gauss donne $p \mid \dbinom{p}{k}$.

### Première preuve : récurrence sur $a \in \N$

**Initialisation.** Pour $a = 0$, $0^p = 0$.

**Hérédité.** Si $a^p \equiv a \ [p]$, la formule du binôme et le lemme donnent

$$
(a + 1)^p = a^p + \sum_{k=1}^{p-1} \binom{p}{k} a^k + 1 \equiv a^p + 1 \equiv a + 1 \ [p].
$$

**Entiers négatifs.** Pour $a < 0$, on choisit $a' \geq 0$ congru à $a$ modulo $p$ :

$$
a^p \equiv a'^p \equiv a' \equiv a \ [p].
$$

**Le point 2.** Si $p \nmid a$, alors $p$ est premier avec $a$, et

$$
p \mid a^p - a = a \, (a^{p-1} - 1).
$$

Par le lemme de Gauss, $p$ divise $a^{p-1} - 1$.

### Seconde preuve du point 2 : une permutation des restes

Soit $a$ non divisible par $p$. On considère les entiers $a, 2a, \dots, (p - 1)a$.

- Aucun n'est divisible par $p$ (lemme d'Euclide).
- Ils sont deux à deux non congrus modulo $p$ :
  $$
  ia \equiv ja \ [p] \implies p \mid (i - j) a \implies p \mid i - j \implies i = j,
  $$
  puisque $|i - j| < p$.

Leurs restes sont donc exactement $1, 2, \dots, p - 1$, dans un certain ordre, et

$$
a \cdot 2a \cdots (p - 1)a \equiv 1 \cdot 2 \cdots (p - 1) \ [p], \qquad \text{soit} \qquad a^{p-1} (p - 1)! \equiv (p - 1)! \ [p].
$$

Comme $(p - 1)!$ est premier avec $p$, on peut le simplifier : $a^{p-1} \equiv 1 \ [p]$.

## Remarques

- **Calcul de restes.** $3^{100}$ modulo $7$ : $3^6 \equiv 1$, et $100 = 6 \times 16 + 4$, donc $3^{100} \equiv 3^4 = 81 \equiv 4 \ [7]$.
- **Théorème d'Euler.** En termes de groupes, $(\Z/p\Z)^\times$ a $p - 1$ éléments et le théorème de Lagrange donne le point 2. Plus généralement, si $\operatorname{pgcd}(a, n) = 1$, alors $a^{\varphi(n)} \equiv 1 \ [n]$, où $\varphi(n)$ est le nombre d'entiers de $\{1, \dots, n\}$ premiers avec $n$.
- **La réciproque est fausse.** $341 = 11 \times 31$ n'est pas premier, et pourtant $2^{340} \equiv 1 \ [341]$ : c'est un nombre pseudo-premier en base $2$. Le test de Fermat ne prouve donc pas la primalité, mais il sert de premier filtre rapide.
- **Application en cryptographie.** Le chiffrement RSA repose sur le théorème d'Euler pour $n = pq$ : si $ed \equiv 1$ modulo $(p - 1)(q - 1)$, alors $(m^e)^d \equiv m \ [n]$.

Voir aussi : [Théorème de Wilson](/demonstrations/theoreme-de-wilson) et [Théorème de Lagrange sur les groupes finis](/demonstrations/theoreme-de-lagrange-groupes).
