---
titre: Théorème de Baire : démonstration et applications
programmes: L3
ordre: 1
notion: espaces-metriques
statut: hors-programme
titre_seo: Théorème de Baire : preuve, applications, contre-exemples
description: Dans un espace métrique complet, une intersection dénombrable d'ouverts denses est dense. La preuve, quatre applications et un contre-exemple par hypothèse.
---

## Énoncé

> **Théorème (Baire).** Soit $(E, d)$ un espace métrique **complet**.
>
> 1. Si $(U_n)_{n \in \N}$ est une suite d'ouverts **denses** dans $E$, alors $\displaystyle\bigcap_{n \in \N} U_n$ est dense dans $E$.
> 2. De façon équivalente, si $(F_n)_{n \in \N}$ est une suite de fermés d'intérieur vide, alors $\displaystyle\bigcup_{n \in \N} F_n$ est d'intérieur vide.

On s'en sert le plus souvent sous la forme suivante : si $E$ est complet, non vide, et réunion d'une suite de fermés $F_n$, alors l'un des $F_n$ est d'intérieur non vide.

Le théorème est hors programme en classes préparatoires : le programme de MP et MPI (2021) exclut les suites de Cauchy et les espaces de Banach. On le rencontre en L3, en topologie et en analyse fonctionnelle.

## Idée

Pour montrer qu'une partie est dense, on montre qu'elle rencontre tout ouvert non vide $W$. On construit une suite de boules fermées emboîtées, la $n$-ième contenue dans $U_n$ et de rayon au plus $2^{-n}$. Leurs centres forment une suite de Cauchy ; sa limite, qui existe parce que $E$ est complet, est dans toutes les boules, donc dans $W$ et dans tous les $U_n$.

## Démonstration

On note $B(x, r) = \{y \in E : d(x, y) < r\}$ la boule ouverte et $B'(x, r) = \{y \in E : d(x, y) \leq r\}$ la boule fermée, qui est une partie fermée de $E$. Une remarque sert à chaque étape : si $V$ est un ouvert non vide, il contient une boule fermée $B'(x, r)$ de rayon $r > 0$ aussi petit qu'on veut. En effet, $V$ contient une boule ouverte $B(x, \rho)$ avec $\rho > 0$, et $B'(x, r) \subset B(x, \rho)$ dès que $0 < r < \rho$.

### Étape 1 : forme 1

Soit $W$ un ouvert non vide de $E$. Il s'agit de montrer que $W \cap \bigcap_n U_n$ n'est pas vide.

**Le premier pas.** $U_0$ est dense et $W$ est un ouvert non vide, donc $U_0 \cap W$ est un ouvert non vide. D'après la remarque, on choisit $x_0 \in U_0 \cap W$ et $r_0 \in \, ]0, 1]$ tels que $B'(x_0, r_0) \subset U_0 \cap W$.

**Le pas suivant.** Supposons $x_{n-1}$ et $r_{n-1} > 0$ construits, pour un $n \geq 1$. La boule ouverte $B(x_{n-1}, r_{n-1})$ est un ouvert non vide et $U_n$ est dense : $U_n \cap B(x_{n-1}, r_{n-1})$ est un ouvert non vide. D'après la remarque, on choisit $x_n \in U_n \cap B(x_{n-1}, r_{n-1})$ et $r_n \in \, ]0, 2^{-n}]$ tels que

$$
B'(x_n, r_n) \subset U_n \cap B(x_{n-1}, r_{n-1}).
$$

**Les boules sont emboîtées.** Pour tout $n \geq 1$, $B'(x_n, r_n) \subset B(x_{n-1}, r_{n-1}) \subset B'(x_{n-1}, r_{n-1})$. Par récurrence, $B'(x_p, r_p) \subset B'(x_n, r_n)$ dès que $p \geq n$.

**Les centres forment une suite de Cauchy.** Pour $p \geq n$, $x_p \in B'(x_p, r_p) \subset B'(x_n, r_n)$, donc

$$
d(x_p, x_n) \leq r_n \leq 2^{-n}.
$$

Pour $p, q \geq n$, l'inégalité triangulaire donne $d(x_p, x_q) \leq d(x_p, x_n) + d(x_n, x_q) \leq 2^{1-n}$, qui tend vers $0$. Comme $E$ est complet, $(x_p)$ converge vers un point $x \in E$.

**La limite est dans toutes les boules.** Fixons $n$. Pour $p \geq n$, $x_p$ appartient à $B'(x_n, r_n)$, qui est fermée : la limite $x$ y appartient aussi. Donc $x \in B'(x_n, r_n) \subset U_n$ pour tout $n$, et $x \in B'(x_0, r_0) \subset W$. Ainsi $x \in W \cap \bigcap_n U_n$, qui n'est pas vide.

### Étape 2 : forme 2

Pour une partie $A$ de $E$, $A$ est d'intérieur vide si et seulement si son complémentaire $E \setminus A$ est dense : les deux disent qu'aucun ouvert non vide n'est contenu dans $A$. Soient $(F_n)$ des fermés d'intérieur vide. Les $U_n = E \setminus F_n$ sont des ouverts denses, et

$$
E \setminus \bigcup_{n \in \N} F_n = \bigcap_{n \in \N} U_n
$$

est dense par la forme 1 : $\bigcup_n F_n$ est d'intérieur vide. La réciproque se montre de la même façon, en passant aux complémentaires.

Enfin, si $E$ est non vide et $E = \bigcup_n F_n$, la réunion est d'intérieur $E \neq \emptyset$ : l'un des $F_n$ n'est pas d'intérieur vide.

## Remarques

- **Chaque hypothèse compte.**
  - *Complet.* Dans $\Q$, muni de la distance $\lvert x - y \rvert$, numérotons les rationnels : $\Q = \{q_n, \ n \in \N\}$. Chaque singleton $\{q_n\}$ est fermé et d'intérieur vide dans $\Q$, car toute boule $]q_n - \varepsilon, q_n + \varepsilon[ \, \cap \, \Q$ de $\Q$ contient d'autres rationnels que $q_n$. Pourtant leur réunion est $\Q$ tout entier. L'espace $\Q$ n'est pas complet, et la conclusion tombe.
  - *Dénombrable.* $\R = \bigcup_{x \in \R} \{x\}$ est une réunion de fermés d'intérieur vide, mais la famille n'est pas dénombrable.
  - *Ouverts.* $\Q$ et $\R \setminus \Q$ sont denses dans $\R$, et leur intersection est vide : des parties denses qui ne sont pas ouvertes ne suffisent pas, même au nombre de deux.
- **$\R$ n'est pas dénombrable.** Si l'on avait $\R = \{x_n, \ n \in \N\}$, $\R$ serait une réunion dénombrable de singletons, fermés et d'intérieur vide, ce que le théorème interdit puisque $\R$ est complet et non vide. Le même argument montre qu'un espace métrique complet non vide sans point isolé n'est pas dénombrable : un singleton $\{x\}$ est fermé, et d'intérieur vide si et seulement si $x$ n'est pas un point isolé.
- **$\Q$ n'est pas une intersection dénombrable d'ouverts de $\R$ (ce n'est pas un $G_\delta$).** Supposons $\Q = \bigcap_n U_n$ avec $U_n$ ouvert. Chaque $U_n$ contient $\Q$, donc est dense. Les $V_q = \R \setminus \{q\}$, pour $q \in \Q$, sont aussi des ouverts denses, en quantité dénombrable. L'intersection de tous les $U_n$ et de tous les $V_q$ vaut $\Q \cap (\R \setminus \Q) = \emptyset$, ce qui contredit le théorème de Baire dans $\R$.
- **Aucune fonction $f : \R \to \R$ n'est continue exactement sur $\Q$.** Pour $k \geq 1$, soit $O_k$ l'ensemble des $x$ pour lesquels il existe $\delta > 0$ tel que $\lvert f(y) - f(z) \rvert < \frac{1}{k}$ pour tous $y, z \in \, ]x - \delta, x + \delta[$. Chaque $O_k$ est ouvert : si $x \in O_k$ avec un certain $\delta$ et $\lvert x' - x \rvert < \delta$, le rayon $\delta - \lvert x' - x \rvert$ convient pour $x'$. Et $f$ est continue en $x$ si et seulement si $x \in \bigcap_k O_k$. L'ensemble des points de continuité est donc toujours une intersection dénombrable d'ouverts, ce que $\Q$ n'est pas. À l'inverse, il existe des fonctions continues exactement sur $\R \setminus \Q$ (la fonction de Thomae).
- **$\R[X]$ n'a aucune norme qui le rende complet.** Pour n'importe quelle norme, chaque $\R_n[X]$ est de dimension finie, donc complet (toutes les normes y sont équivalentes, voir l'[équivalence des normes en dimension finie](/demonstrations/equivalence-des-normes)), donc fermé. Il est aussi d'intérieur vide : un sous-espace qui contient une boule $B(a, r)$ contient $B(0, r)$ par translation, puis tout l'espace par homothétie. Un sous-espace strict est donc d'intérieur vide, et c'est le cas de $\R_n[X]$, qui ne contient pas $X^{n+1}$. Comme $\R[X] = \bigcup_n \R_n[X]$, le théorème de Baire interdit que $\R[X]$ soit complet. Plus généralement, un espace de Banach de dimension infinie n'a pas de base algébrique dénombrable.
- **En analyse fonctionnelle**, Baire est l'outil des grands théorèmes sur les espaces de Banach : Banach-Steinhaus (voir l'exercice [Banach-Steinhaus par le théorème de Baire](/exercices/142)), l'application ouverte, le graphe fermé.
- **Lien avec le point fixe.** La démonstration utilise la complétude comme celle du [théorème du point fixe](/demonstrations/theoreme-du-point-fixe) : on fabrique une suite de Cauchy dont on ne connaît pas la limite à l'avance.

Voir aussi : [Espaces métriques : complétude, compacité, connexité](/rappels/espaces-metriques) et les [exercices de topologie](/chapitres/topologie).
