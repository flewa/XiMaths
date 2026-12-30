---
titre: Diagonale de Cantor : R n'est pas dénombrable, démonstration
programmes: MP, MPI, L1, L2
ordre: 10
notion: ensembles-applications
statut: preuve-hors-programme
titre_seo: Diagonale de Cantor : démonstration, R non dénombrable
description: L'argument diagonal de Cantor expliqué sur un exemple, la preuve complète que R n'est pas dénombrable, une preuve sans décimales et des exercices corrigés.
---

## Énoncé

Un ensemble est **dénombrable** s'il est en bijection avec $\N$. Un ensemble non vide est fini ou dénombrable si et seulement si on peut ranger tous ses éléments dans une suite $x_1, x_2, x_3, \dots$, avec répétitions éventuelles.

> **Théorème (Cantor).** Soit $(x_n)_{n \geq 1}$ une suite d'éléments de $[0, 1[$. Il existe un réel $x \in [0, 1[$ tel que $x \neq x_n$ pour tout $n \geq 1$.
>
> Donc $[0, 1[$ n'est pas dénombrable, et $\R$ non plus.

En MP et MPI, le résultat est au programme (2021), mais sa démonstration n'est pas exigible.

## Idée

Une suite de réels de $[0, 1[$ se présente comme une liste de développements décimaux. Par exemple :

$$
\begin{array}{l}
x_1 = 0{,}\boxed{5}\,1\,0\,5\,1 \dots \\
x_2 = 0{,}1\,\boxed{4}\,1\,5\,9 \dots \\
x_3 = 0{,}3\,3\,\boxed{3}\,3\,3 \dots \\
x_4 = 0{,}7\,1\,8\,\boxed{2}\,8 \dots \\
x_5 = 0{,}0\,0\,0\,0\,\boxed{0} \dots
\end{array}
$$

On lit la diagonale, $5, 4, 3, 2, 0, \dots$, et on change **chaque** chiffre : un $5$ devient un $4$, tout autre chiffre devient un $5$. On obtient

$$
x = 0{,}4\,5\,5\,5\,5 \dots
$$

Ce nombre n'est pas $x_1$, car leurs premières décimales diffèrent. Ce n'est pas $x_2$, car leurs deuxièmes décimales diffèrent. Et ainsi de suite : $x$ n'est nulle part dans la liste.

Un seul point demande du soin : deux écritures décimales différentes peuvent donner le même nombre, comme $0{,}4999\dots = 0{,}5$. C'est l'objet de l'étape 1, et la raison du choix des chiffres $4$ et $5$.

## Démonstration

### Étape 1 : quand deux écritures donnent le même nombre

> **Lemme.** Soient $(a_k)_{k \geq 1}$ et $(b_k)_{k \geq 1}$ deux suites différentes de chiffres de $\{0, 1, \dots, 9\}$, telles que $\displaystyle\sum_{k=1}^{+\infty} \frac{a_k}{10^k} = \sum_{k=1}^{+\infty} \frac{b_k}{10^k}$. Alors l'une des deux suites ne comporte que des $0$ à partir d'un certain rang, et l'autre que des $9$.

*Preuve.* Soit $m$ le plus petit indice tel que $a_m \neq b_m$. Quitte à échanger les suites, supposons $a_m < b_m$, donc $b_m - a_m \geq 1$. Alors

$$
0 = \sum_{k=1}^{+\infty} \frac{b_k - a_k}{10^k} = \frac{b_m - a_m}{10^m} + \sum_{k=m+1}^{+\infty} \frac{b_k - a_k}{10^k} \geq \frac{1}{10^m} - \sum_{k=m+1}^{+\infty} \frac{9}{10^k} = \frac{1}{10^m} - \frac{1}{10^m} = 0.
$$

L'inégalité est donc une égalité. Chacun des termes minorés est alors égal à son minorant : $b_k - a_k = -9$ pour tout $k > m$, c'est-à-dire $b_k = 0$ et $a_k = 9$.

En particulier, **une écriture décimale où ne figurent que des $4$ et des $5$ est la seule écriture du nombre qu'elle représente**.

### Étape 2 : l'argument diagonal

Tout réel de $[0, 1[$ a un développement décimal. Pour chaque $n \geq 1$, on en choisit un pour $x_n$ (par exemple celui qui ne finit pas par des $9$) :

$$
x_n = \sum_{k=1}^{+\infty} \frac{d_{n,k}}{10^k}, \qquad d_{n,k} \in \{0, 1, \dots, 9\}.
$$

On pose, pour tout $n \geq 1$,

$$
c_n = \begin{cases} 4 & \text{si } d_{n,n} = 5, \\ 5 & \text{si } d_{n,n} \neq 5, \end{cases}
\qquad \text{et} \qquad x = \sum_{k=1}^{+\infty} \frac{c_k}{10^k}.
$$

Les chiffres $c_k$ sont compris entre $4$ et $5$, donc $\dfrac{4}{9} \leq x \leq \dfrac{5}{9}$ : on a bien $x \in [0, 1[$.

Soit $n \geq 1$. Si $x$ était égal à $x_n$, les suites $(c_k)_{k \geq 1}$ et $(d_{n,k})_{k \geq 1}$ seraient deux écritures du même nombre. La première ne contient que des $4$ et des $5$ : d'après l'étape 1, les deux suites seraient égales. On aurait $c_n = d_{n,n}$, ce que le choix de $c_n$ exclut. Donc $x \neq x_n$.

### Étape 3 : de [0, 1[ à R

Si $[0, 1[$ était dénombrable, une bijection de $\N$ sur $[0, 1[$ donnerait une suite contenant tous les éléments de $[0, 1[$, ce que l'étape 2 interdit.

Supposons maintenant que $\R$ est dénombrable, et soit $(y_n)_{n \geq 1}$ une suite qui contient tous les réels. On pose $x_n = y_n$ si $y_n \in [0, 1[$, et $x_n = 0$ sinon. La suite $(x_n)$ est à valeurs dans $[0, 1[$ et en contient tous les éléments, ce qui est encore impossible. Donc $\R$ n'est pas dénombrable.

## Une autre preuve, sans décimales

Cette preuve n'utilise que les segments emboîtés. Elle montre directement que **tout segment $[a, b]$ avec $a < b$** est non dénombrable.

Soit $(x_n)_{n \geq 1}$ une suite de réels. On pose $I_0 = [a, b]$. On construit par récurrence des segments $I_n$, de longueur $\dfrac{b - a}{3^n}$, tels que $I_n \subset I_{n-1}$ et $x_n \notin I_n$. Si $I_{n-1}$ est construit, on le coupe en trois segments de même longueur. Celui de gauche et celui de droite sont disjoints, donc l'un des deux au moins ne contient pas $x_n$ : on le prend pour $I_n$ (celui de gauche si les deux conviennent).

Les extrémités gauches des $I_n$ forment une suite croissante, les extrémités droites une suite décroissante, et la longueur tend vers $0$ : ces deux suites sont [adjacentes](/articles/theoreme-de-la-limite-monotone). Leur limite commune $x$ appartient à tous les $I_n$. Or, pour tout $n \geq 1$, $x \in I_n$ et $x_n \notin I_n$, donc $x \neq x_n$. Ainsi $x$ est un élément de $[a, b]$ qui n'est pas dans la suite.

## Le théorème de Cantor : E et l'ensemble de ses parties

> **Théorème.** Soit $E$ un ensemble. Il n'existe pas de surjection de $E$ sur l'ensemble $\mathcal{P}(E)$ de ses parties.

*Preuve.* Soit $f : E \to \mathcal{P}(E)$. On pose $A = \{x \in E, \ x \notin f(x)\}$. Supposons que $A = f(a)$ avec $a \in E$.

- Si $a \in A$, alors $a \notin f(a)$ par définition de $A$, c'est-à-dire $a \notin A$ : contradiction.
- Si $a \notin A$, alors $a \notin f(a)$, donc $a \in A$ par définition de $A$ : contradiction.

Donc $A$ n'a pas d'antécédent, et $f$ n'est pas surjective.

C'est encore l'argument diagonal. Pour $E = \N$, on écrit sur la ligne $n$ la suite de $0$ et de $1$ dont le terme d'indice $k$ vaut $1$ si $k \in f(n)$, et $0$ sinon. L'ensemble $A$ correspond à la diagonale, où l'on a échangé les $0$ et les $1$.

En particulier, **$\mathcal{P}(\N)$ n'est pas dénombrable**, et l'ensemble $\{0, 1\}^{\N}$ des suites de $0$ et de $1$ non plus. L'exercice est à chercher sur le site : [théorème de Cantor](/exercices/224).

## Exercices corrigés

On utilise ces résultats, au programme de MP et MPI : une partie d'un ensemble dénombrable est finie ou dénombrable ; une réunion finie ou dénombrable d'ensembles finis ou dénombrables est finie ou dénombrable.

### Les irrationnels

*Montrer que $\R \setminus \Q$ n'est pas dénombrable.*

$\Q$ est dénombrable. Si $\R \setminus \Q$ était dénombrable, $\R = \Q \cup (\R \setminus \Q)$ le serait aussi, comme réunion de deux ensembles dénombrables : c'est faux.

### L'existence de nombres transcendants

*Un nombre réel est algébrique s'il est racine d'un polynôme non nul à coefficients rationnels, et transcendant sinon. Montrer qu'il existe des réels transcendants.*

Pour chaque $n \in \N$, l'ensemble $\Q_n[X]$ est en bijection avec $\Q^{n+1}$, donc dénombrable. La réunion $\Q[X]$ des $\Q_n[X]$ est infinie, donc dénombrable. Chaque polynôme non nul n'a qu'un nombre fini de racines, donc l'ensemble des réels algébriques est une réunion dénombrable d'ensembles finis : il est fini ou dénombrable. Comme $\R$ ne l'est pas, il existe des réels transcendants, et leur ensemble n'est même pas dénombrable.

Rédigé ainsi, l'argument prouve leur existence sans en montrer un seul. Mais en appliquant l'étape 2 à une liste explicite des réels algébriques de $[0, 1[$, on en construirait un, décimale par décimale.

La dénombrabilité des nombres algébriques est à chercher sur le site, pour les nombres complexes : [l'ensemble des nombres algébriques est dénombrable](/exercices/192).

### Parties finies de N

*Montrer que l'ensemble des parties finies de $\N$ est dénombrable.*

À une partie finie $A$ de $\N$, on associe l'entier $\displaystyle\sum_{k \in A} 2^k$, avec $0$ pour la partie vide. Tout entier naturel s'écrit d'une seule façon comme somme de puissances de $2$ distinctes (son écriture en base $2$) : cette application est une bijection sur $\N$.

Par exemple, $\{0, 1, 3\}$ donne $1 + 2 + 8 = 11$. Ce sont donc les parties **infinies** de $\N$ qui rendent $\mathcal{P}(\N)$ non dénombrable.

### Le plan privé d'une partie dénombrable

*Soit $D$ une partie dénombrable de $\R^2$. Montrer que $\R^2 \setminus D$ est connexe par arcs.*

Soient $A$ et $B$ deux points de $\R^2 \setminus D$. On cherche une ligne brisée de $A$ à $B$ qui évite $D$.

Un point de $D$ est sur une seule droite passant par $A$, puisque $A \notin D$. Donc les droites passant par $A$ qui rencontrent $D$ sont en quantité finie ou dénombrable, et leurs pentes (quand elles ne sont pas verticales) forment un ensemble $S_A$ fini ou dénombrable. De même, on définit $S_B$ avec les droites passant par $B$.

Comme $\R$ n'est pas dénombrable, on peut choisir un réel $s \notin S_A$, puis un réel $t \notin S_B \cup \{s\}$. La droite de pente $s$ passant par $A$ et la droite de pente $t$ passant par $B$ ne sont pas parallèles : elles se coupent en un point $C$. Aucune des deux ne rencontre $D$, donc les segments $[A, C]$ et $[C, B]$ relient $A$ à $B$ dans $\R^2 \setminus D$.

Par exemple, $\R^2 \setminus \Q^2$ est connexe par arcs, alors que $\Q^2$ est dense dans $\R^2$.

## Pièges

- **Changer les chiffres n'importe comment.** Prenons la règle « on retire $1$ au chiffre, et $0$ devient $9$ », avec la suite $x_1 = 0{,}5$ et $x_n = 0$ pour $n \geq 2$. La diagonale est $5, 0, 0, 0, \dots$ et l'on obtient $0{,}4999\dots = 0{,}5 = x_1$ : le nombre construit est dans la liste. En n'utilisant que des $4$ et des $5$, on évite les écritures qui finissent par des $0$ ou des $9$.
- **Croire que l'argument s'applique à $\Q$.** On peut ranger les rationnels de $[0, 1[$ dans une suite et construire $x$ de la même façon. Il n'y a pas de contradiction : on a seulement prouvé que $x$ n'est pas rationnel. Pour $[0, 1[$, l'argument conclut parce que $x$ est bien un élément de $[0, 1[$.
- **« Il suffit d'ajouter $x$ à la liste. »** La nouvelle suite a, elle aussi, son nombre oublié. Le théorème porte sur **toutes** les suites : aucune ne contient tous les réels de $[0, 1[$.
- **Confondre « dense » et « non dénombrable ».** $\Q$ est [dense dans $\R$](/demonstrations/densite-de-q-dans-r) et dénombrable. L'[ensemble triadique de Cantor](/exercices/14) est non dénombrable, et pourtant il n'est dense dans aucun intervalle ouvert non vide.
- **Croire qu'un ensemble infini est forcément non dénombrable.** $\N$, $\Z$, $\Q$ et $\N^2$ sont infinis et dénombrables.

## Remarques

- **Tous les intervalles.** Un intervalle qui contient au moins deux points contient un segment $[a, b]$ avec $a < b$ : il n'est pas dénombrable. Il contient donc des irrationnels, et même des nombres transcendants.
- **Par le théorème de Baire.** $\R$ n'est pas dénombrable, car il serait sinon une réunion dénombrable de singletons, fermés d'intérieur vide : voir le [théorème de Baire](/articles/theoreme-de-baire).
- **Des réels aux parties de $\N$.** L'application qui à $A \subset \N$ associe $\displaystyle\sum_{k \in A} \frac{1}{10^{k+1}}$ est injective : ces écritures ne contiennent que des $0$ et des $1$, donc aucun $9$, et le lemme de l'étape 1 s'applique. Comme $\mathcal{P}(\N)$ n'est pas dénombrable, on retrouve que $\R$ ne l'est pas.
- **Un peu d'histoire.** Georg Cantor a publié une première preuve en 1874, dans le journal de Crelle : elle ne passe pas par la diagonale. L'argument diagonal date de son article de 1891. Voir sa [biographie](https://mathshistory.st-andrews.ac.uk/DSB/Cantor.pdf) (en anglais).

Voir aussi : [Raisonnement et vocabulaire ensembliste](/rappels/raisonnement-ensembles), [Irrationalité de √2](/demonstrations/irrationalite-de-racine-de-2) et les [exercices sur les ensembles et les applications](/chapitres/ensembles-applications).
