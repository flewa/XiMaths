---
titre: Critère d'Eisenstein : démonstration, exemples et exercices corrigés
programmes: L3
ordre: 9
notion: groupes-anneaux
statut: hors-programme
titre_seo: Critère d'Eisenstein : démonstration, exercices corrigés
description: Critère d'irréductibilité d'Eisenstein : preuve complète avec le lemme de Gauss, méthode, polynômes cyclotomiques, exercices corrigés et contre-exemples.
---

## Énoncé

> **Théorème (critère d'Eisenstein).** Soit $P = a_n X^n + a_{n-1} X^{n-1} + \dots + a_1 X + a_0$ un polynôme à coefficients **entiers**, de degré $n \geq 1$. On suppose qu'il existe un nombre **premier** $p$ tel que
>
> 1. $p$ ne divise pas $a_n$ ;
> 2. $p$ divise $a_0, a_1, \dots, a_{n-1}$ ;
> 3. $p^2$ ne divise pas $a_0$.
>
> Alors $P$ est irréductible dans $\Q[X]$.

Rappel : un polynôme de $\Q[X]$ de degré au moins $1$ est **irréductible** dans $\Q[X]$ s'il n'est pas le produit de deux polynômes de $\Q[X]$ de degrés au moins $1$.

Par exemple, $X^5 - 6X + 3$ est irréductible dans $\Q[X]$ : on prend $p = 3$.

Le critère se rencontre en L3, avec les anneaux de polynômes. Il ne figure pas au programme de MP et MPI (2021), qui précise que l'étude des irréductibles de $\K[X]$ pour un corps autre que $\R$ ou $\C$ n'est pas un objectif.

## Idée

Modulo $p$, le polynôme $P$ se réduit à $\overline{a_n} X^n$. Si $P$ se factorisait, ses deux facteurs se réduiraient à des monômes, donc leurs coefficients constants seraient tous deux divisibles par $p$. Leur produit $a_0$ serait divisible par $p^2$.

Pour réduire modulo $p$, il faut des facteurs à coefficients entiers, alors que l'énoncé parle de $\Q[X]$ : c'est le rôle du lemme de Gauss.

## Démonstration

### Étape 1 : le lemme de Gauss

> **Lemme (Gauss).** Soit $P \in \Z[X]$ non nul. Si $P = QR$ avec $Q, R \in \Q[X]$, il existe $Q_1, R_1 \in \Z[X]$, de mêmes degrés que $Q$ et $R$, tels que $P = Q_1 R_1$.

Le **contenu** $c(S)$ d'un polynôme non nul $S \in \Z[X]$ est le pgcd (positif) de ses coefficients. On dit que $S$ est **primitif** si $c(S) = 1$.

*Le produit de deux polynômes primitifs est primitif.* Soient $S$ et $T$ primitifs. Si $ST$ ne l'était pas, un nombre premier $\ell$ diviserait tous ses coefficients. En réduisant modulo $\ell$, on aurait $\overline{S} \, \overline{T} = 0$ dans $(\Z/\ell\Z)[X]$. Cet anneau est intègre, car $\Z/\ell\Z$ est un corps : on aurait $\overline{S} = 0$ ou $\overline{T} = 0$. Alors $\ell$ diviserait tous les coefficients de $S$, ou tous ceux de $T$, ce qui est exclu.

*Preuve du lemme.* En réduisant les coefficients de $Q$ au même dénominateur, puis en mettant leur pgcd en facteur, on écrit $Q = \alpha Q_0$ avec $\alpha \in \Q$, $\alpha > 0$, et $Q_0 \in \Z[X]$ primitif. De même, $R = \beta R_0$. Écrivons $\alpha \beta = \dfrac{u}{v}$ avec $u, v \in \N^*$. Alors

$$
v P = u \, Q_0 R_0.
$$

Prenons les contenus. À gauche, on trouve $v \, c(P)$ ; à droite, $u$, puisque $Q_0 R_0$ est primitif. Donc $\alpha \beta = \dfrac{u}{v} = c(P)$ est un entier, et $P = \big( c(P) \, Q_0 \big) R_0$ est la factorisation cherchée.

### Étape 2 : réduction modulo p

Supposons, par l'absurde, que $P$ n'est pas irréductible dans $\Q[X]$. D'après l'étape 1, $P = QR$ avec

$$
Q = b_q X^q + \dots + b_0 \in \Z[X], \qquad R = c_r X^r + \dots + c_0 \in \Z[X], \qquad q, r \geq 1, \quad q + r = n,
$$

où $b_q c_r = a_n$. Réduisons modulo $p$. D'après l'hypothèse 2,

$$
\overline{Q} \, \overline{R} = \overline{a_n} \, X^n \qquad \text{dans } (\Z/p\Z)[X],
$$

avec $\overline{a_n} \neq 0$ d'après l'hypothèse 1. Comme $p$ ne divise pas $b_q c_r$, il ne divise ni $b_q$ ni $c_r$ : $\overline{Q}$ est de degré $q$ et $\overline{R}$ de degré $r$.

L'anneau $(\Z/p\Z)[X]$ est l'anneau des polynômes sur un corps, donc la décomposition en facteurs irréductibles y est unique. Les seuls diviseurs de $\overline{a_n} X^n$ sont les $\lambda X^i$, avec $\lambda \neq 0$ et $0 \leq i \leq n$. Donc

$$
\overline{Q} = \overline{b_q} \, X^q \qquad \text{et} \qquad \overline{R} = \overline{c_r} \, X^r.
$$

Comme $q \geq 1$ et $r \geq 1$, les coefficients constants sont nuls modulo $p$ : $p \mid b_0$ et $p \mid c_0$. Alors $p^2 \mid b_0 c_0 = a_0$, ce qui contredit l'hypothèse 3. Donc $P$ est irréductible dans $\Q[X]$.

### Variante de l'étape 2 : avec les seuls coefficients

On part de la même factorisation $P = QR$ dans $\Z[X]$. Le nombre premier $p$ divise $a_0 = b_0 c_0$, mais $p^2$ ne le divise pas : $p$ divise un seul des deux entiers $b_0$ et $c_0$. Quitte à échanger $Q$ et $R$, supposons $p \mid b_0$ et $p \nmid c_0$.

Comme $p \nmid a_n = b_q c_r$, $p$ ne divise pas $b_q$. Soit $i$ le plus petit indice tel que $p \nmid b_i$ : on a $1 \leq i \leq q < n$. En convenant que $c_j = 0$ si $j > r$,

$$
a_i = b_i c_0 + b_{i-1} c_1 + \dots + b_0 c_i.
$$

Tous les termes sauf le premier sont divisibles par $p$, et $p \nmid b_i c_0$. Donc $p \nmid a_i$, avec $i < n$ : l'hypothèse 2 est contredite.

## Méthode

1. **Se ramener à des coefficients entiers** : multiplier $P$ par un rationnel non nul ne change pas son irréductibilité dans $\Q[X]$.
2. **Chercher $p$ parmi les facteurs premiers de $a_0$** qui y figurent avec l'exposant $1$, puis vérifier les hypothèses 1 et 2.
3. **Si aucun $p$ ne convient, translater** : essayer $P(X + a)$ avec $a \in \Z$, souvent $a = 1$ ou $a = -1$. Si $P = QR$, alors $P(X + a) = Q(X + a) R(X + a)$, avec les mêmes degrés. Donc $P$ est irréductible si et seulement si $P(X + a)$ l'est.
4. **Ou renverser les coefficients** : si $a_0 \neq 0$, $P$ est irréductible si et seulement si $X^n P\left( \dfrac{1}{X} \right) = a_0 X^n + a_1 X^{n-1} + \dots + a_n$ l'est. En effet, si $P = QR$ avec $\deg Q = q$ et $\deg R = r$, ce polynôme est le produit de $X^q Q\left( \dfrac{1}{X} \right)$ et de $X^r R\left( \dfrac{1}{X} \right)$, de degrés $q$ et $r$ car $Q(0) R(0) = a_0 \neq 0$ ; et renverser deux fois redonne $P$. Par exemple, $2X^3 + 4X + 1$ se renverse en $X^3 + 4X^2 + 2$, auquel le critère s'applique avec $p = 2$.

## Exercices corrigés

### Trois applications directes

*Montrer que les polynômes suivants sont irréductibles dans $\Q[X]$ : $A = X^4 - 10X^2 + 5X + 15$, $B = \dfrac{1}{3} X^3 - \dfrac{5}{2} X + \dfrac{5}{6}$ et $C = X^n - 12$, où $n \geq 1$.*

- Pour $A$, on prend $p = 5$ : il divise $15$, $5$, $-10$ et $0$ (le coefficient de $X^3$), il ne divise pas $1$, et $25 \nmid 15$. Le nombre premier $3$, lui, ne convient pas, car il ne divise pas $5$.
- Pour $B$, on multiplie par $6$ : $6B = 2X^3 - 15X + 5$, et $p = 5$ convient.
- Pour $C$, $p = 3$ convient, car $9 \nmid 12$. Avec $p = 2$, le critère ne dit rien, puisque $4 \mid 12$.

### Racines n-ièmes et degré d'une extension

*Soient $p$ un nombre premier et $n \geq 2$. Montrer que $\sqrt[n]{p}$ est irrationnel, et trouver la dimension de $\Q(\sqrt[n]{p})$ comme espace vectoriel sur $\Q$.*

Le critère s'applique à $X^n - p$ avec le nombre premier $p$ : ce polynôme est irréductible dans $\Q[X]$. S'il avait une racine rationnelle $s$, il serait divisible par $X - s$, donc réductible, car $n \geq 2$. Donc $\sqrt[n]{p}$ est irrationnel (pour $n = p = 2$, c'est l'[irrationalité de √2](/demonstrations/irrationalite-de-racine-de-2)).

De plus, $X^n - p$ est unitaire, irréductible et s'annule en $\sqrt[n]{p}$ : c'est son polynôme minimal sur $\Q$. Donc $\Q(\sqrt[n]{p})$ est de dimension $n$ sur $\Q$, de base $1, \sqrt[n]{p}, \dots, \sqrt[n]{p}^{\, n-1}$.

En particulier, $\Q[X]$ contient des polynômes irréductibles de tout degré $n \geq 1$, alors que ceux de $\R[X]$ sont de degré $1$ ou $2$.

### Polynômes cyclotomiques d'indice premier

*Soit $p$ un nombre premier. Montrer que $\Phi_p = X^{p-1} + X^{p-2} + \dots + X + 1$ est irréductible dans $\Q[X]$.*

Le coefficient constant vaut $1$ : le critère ne s'applique pas directement. On translate. Comme $(X - 1) \Phi_p = X^p - 1$, on a $X \, \Phi_p(X + 1) = (X + 1)^p - 1$, et la [formule du binôme](/demonstrations/formule-du-binome-de-newton) donne

$$
\Phi_p(X + 1) = \sum_{k=1}^{p} \binom{p}{k} X^{k-1} = X^{p-1} + p X^{p-2} + \dots + \binom{p}{2} X + p.
$$

- Le coefficient dominant est $1$.
- Pour $1 \leq k \leq p - 1$, $p$ divise $\dbinom{p}{k}$. En effet, $k \dbinom{p}{k} = p \dbinom{p-1}{k-1}$ et $p$ est premier avec $k$.
- Le coefficient constant est $p$, que $p^2$ ne divise pas.

Donc $\Phi_p(X + 1)$ est irréductible, et $\Phi_p$ aussi.

L'hypothèse « $p$ premier » compte : $X^3 + X^2 + X + 1 = (X + 1)(X^2 + 1)$ est réductible. L'exercice est à chercher sur le site : [critère d'Eisenstein et polynômes cyclotomiques](/exercices/284).

### Le polynôme X⁴ + 1

*Montrer que $P = X^4 + 1$ est irréductible dans $\Q[X]$, mais que sa réduction modulo $\ell$ est réductible pour tout nombre premier $\ell$.*

**Sur $\Q$.** On translate : $P(X + 1) = X^4 + 4X^3 + 6X^2 + 4X + 2$, et le critère s'applique avec $p = 2$.

**Modulo $2$.** $X^4 + 1 = (X + 1)^4$.

**Modulo $\ell$ impair.** Dans le groupe $(\Z/\ell\Z)^\times$, les carrés forment un sous-groupe d'indice $2$, car le morphisme $x \mapsto x^2$ a pour noyau $\{-1, 1\}$, de cardinal $2$. Donc le produit de deux non-carrés est un carré. Ainsi, l'un au moins des trois éléments $-1$, $2$ et $-2 = (-1) \times 2$ est un carré.

- Si $-1 = s^2$, alors $X^4 + 1 = (X^2 - s)(X^2 + s)$.
- Si $2 = s^2$, alors $X^4 + 1 = (X^2 + 1)^2 - (sX)^2 = (X^2 + sX + 1)(X^2 - sX + 1)$.
- Si $-2 = s^2$, alors $X^4 + 1 = (X^2 - 1)^2 - (sX)^2 = (X^2 + sX - 1)(X^2 - sX - 1)$.

Un polynôme peut donc être irréductible dans $\Q[X]$ sans l'être modulo aucun nombre premier.

### L'exponentielle tronquée à un ordre premier

*Soit $p$ un nombre premier. Montrer que $E_p = \displaystyle\sum_{k=0}^{p} \frac{X^k}{k!}$ est irréductible dans $\Q[X]$.*

On multiplie par $p!$ : $p! \, E_p = \displaystyle\sum_{k=0}^{p} \frac{p!}{k!} X^k$. Le coefficient dominant est $1$. Pour $0 \leq k \leq p - 1$, l'entier $\dfrac{p!}{k!} = p (p-1) \cdots (k+1)$ est divisible par $p$. Enfin, le coefficient constant est $p! = p \times (p-1)!$, et $p$ ne divise pas $(p-1)!$, produit d'entiers strictement compris entre $0$ et $p$ : $p^2$ ne divise pas $p!$. Le critère s'applique.

## Pièges

- **Chaque hypothèse compte.** Les polynômes suivants sont réductibles dans $\Q[X]$ :
  - $X^2 - 4 = (X - 2)(X + 2)$ : avec $p = 2$, seule manque la condition $p^2 \nmid a_0$ ;
  - $X^2 + X - 2 = (X - 1)(X + 2)$ : avec $p = 2$, seule manque la condition $p \mid a_1$ ;
  - $2X^2 - 2 = 2(X - 1)(X + 1)$ : avec $p = 2$, seule manque la condition $p \nmid a_n$ ;
  - $X^2 - 4$ encore : l'entier $4$ divise $0$ et $-4$, il ne divise pas $1$, et $4^2 \nmid -4$. Mais $4$ n'est pas premier.
- **Le critère n'est pas nécessaire.** S'il ne s'applique pas, on ne peut rien conclure. Même les translations ne suffisent pas toujours : $X^2 + 4$ est irréductible dans $\Q[X]$ (degré $2$, sans racine réelle), et pourtant aucun $P(X + a) = X^2 + 2aX + a^2 + 4$, avec $a \in \Z$, ne vérifie les hypothèses. En effet, si $p$ divise $2a$ et $a^2 + 4$, soit $p$ est impair, donc $p \mid a$ puis $p \mid 4$, ce qui est impossible ; soit $p = 2$, donc $a$ est pair et $4 \mid a^2 + 4$.
- **Irréductible dans $\Q[X]$ ne veut pas dire irréductible dans $\Z[X]$.** Le critère s'applique à $3X^2 - 6$ avec $p = 2$. Mais $3X^2 - 6 = 3(X^2 - 2)$ est réductible dans $\Z[X]$, où $3$ n'est pas inversible. Si de plus $P$ est primitif, par exemple unitaire, il est aussi irréductible dans $\Z[X]$.
- **« Pas de racine » ne suffit pas** à partir du degré $4$ : $X^4 + 4 = (X^2 + 2X + 2)(X^2 - 2X + 2)$ n'a aucune racine réelle.

## Remarques

- **Dans un anneau factoriel.** Soient $A$ un anneau factoriel, $K$ son corps des fractions et $p$ un élément irréductible de $A$. Si $P \in A[X]$, de degré $n \geq 1$, vérifie les trois hypothèses, il est irréductible dans $K[X]$. Le lemme de Gauss se démontre de la même façon (les contenus sont définis à un inversible près, et on réduit modulo l'idéal premier engendré par un élément irréductible $\ell$), et la variante de l'étape 2 ne change pas.
- **Exemple à deux variables.** Pour tout corps $k$, le polynôme $Y^2 - X^3 + X$ est irréductible dans $k[X, Y]$. On le voit comme un polynôme en $Y$ à coefficients dans $A = k[X]$ : l'élément irréductible $X$ divise $-X^3 + X = -X(X^2 - 1)$, mais $X^2$ ne le divise pas. Le polynôme est donc irréductible dans $k(X)[Y]$, puis dans $k[X, Y]$, car il est unitaire en $Y$.
- **Un peu d'histoire.** Theodor Schönemann a publié en 1846, dans le journal de Crelle, un critère un peu plus général, dont celui-ci se déduit. Gotthold Eisenstein a publié le sien dans le même journal en 1850. L'histoire est racontée par [David Cox](https://dacox.people.amherst.edu/normat.pdf).

Voir aussi : [Groupes, anneaux et corps](/rappels/groupes-anneaux-corps), [Théorème de d'Alembert-Gauss](/demonstrations/theoreme-de-d-alembert-gauss) et les [exercices sur les groupes et les anneaux](/chapitres/groupes-anneaux).
