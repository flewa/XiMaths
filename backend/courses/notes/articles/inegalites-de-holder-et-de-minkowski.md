---
titre: Inégalités de Hölder et de Minkowski : démonstration et exercices corrigés
programmes: MP, MPI, L2, L3
ordre: 11
notion: espaces-vectoriels-normes
statut: hors-programme
titre_seo: Inégalités de Hölder et Minkowski : démonstration
description: Preuve complète des inégalités de Young, Hölder et Minkowski : cas d'égalité pour les sommes, version intégrale et quatre exercices corrigés.
---

## Énoncé

Deux réels $p, q > 1$ sont **conjugués** si $\dfrac{1}{p} + \dfrac{1}{q} = 1$. Pour $x = (x_1, \dots, x_n) \in \R^n$ et $p \geq 1$, on note

$$
\|x\|_p = \left( \sum_{k=1}^{n} |x_k|^p \right)^{1/p}.
$$

> **Théorème (inégalité de Hölder).** Soient $p, q > 1$ conjugués. Pour tous $x, y \in \R^n$ :
>
> $$
> \sum_{k=1}^{n} |x_k y_k| \leq \|x\|_p \, \|y\|_q,
> $$
>
> avec égalité si et seulement si les familles $(|x_k|^p)$ et $(|y_k|^q)$ sont proportionnelles, c'est-à-dire si l'une des deux est le produit de l'autre par un réel positif ou nul.

> **Théorème (inégalité de Minkowski).** Soit $p \geq 1$. Pour tous $x, y \in \R^n$ :
>
> $$
> \|x + y\|_p \leq \|x\|_p + \|y\|_p.
> $$
>
> Si $p > 1$, il y a égalité si et seulement si $x$ et $y$ sont positivement colinéaires, c'est-à-dire si l'un des deux est le produit de l'autre par un réel positif ou nul.

Les mêmes inégalités valent pour les intégrales. Si $f$ et $g$ sont continues sur $[a, b]$, avec $a < b$, on a la première pour $p, q > 1$ conjugués et la seconde pour tout $p \geq 1$ :

$$
\int_a^b |f g| \leq \left( \int_a^b |f|^p \right)^{1/p} \left( \int_a^b |g|^q \right)^{1/q}, \qquad \left( \int_a^b |f + g|^p \right)^{1/p} \leq \left( \int_a^b |f|^p \right)^{1/p} + \left( \int_a^b |g|^p \right)^{1/p}.
$$

Pour $p = q = 2$, l'inégalité de Hölder est celle de [Cauchy-Schwarz](/demonstrations/inegalite-de-cauchy-schwarz).

## Idée

On majore chaque produit $|x_k y_k|$ par une somme, grâce à l'inégalité de Young $ab \leq \dfrac{a^p}{p} + \dfrac{b^q}{q}$. Appliquée directement, elle donne une somme au lieu d'un produit de normes. On commence donc par diviser $x$ et $y$ par leurs normes : le membre de droite devient $\dfrac{1}{p} + \dfrac{1}{q} = 1$.

L'inégalité de Minkowski s'obtient en écrivant $|x_k + y_k|^p = |x_k + y_k| \, |x_k + y_k|^{p-1}$ et en appliquant deux fois celle de Hölder.

## Démonstration

On utilise les relations suivantes entre exposants conjugués, qui viennent toutes de $q = \dfrac{p}{p - 1}$ :

$$
(p - 1) q = p, \qquad (q - 1) p = q, \qquad (p - 1)(q - 1) = 1.
$$

### Étape 1 : l'inégalité de Young

> **Lemme.** Soient $p, q > 1$ conjugués. Pour tous réels $a, b \geq 0$, $ab \leq \dfrac{a^p}{p} + \dfrac{b^q}{q}$, avec égalité si et seulement si $a^p = b^q$.

*Preuve.* Si $b = 0$, l'inégalité s'écrit $0 \leq \dfrac{a^p}{p}$, avec égalité si et seulement si $a = 0$.

Si $b > 0$, on fixe $b$ et on étudie, sur $[0, +\infty[$, la fonction $\varphi : a \mapsto \dfrac{a^p}{p} + \dfrac{b^q}{q} - ab$. Sa dérivée est $\varphi'(a) = a^{p-1} - b$. Elle est strictement négative avant $a_0 = b^{1/(p-1)} = b^{q-1}$ et strictement positive après. Donc $\varphi$ atteint son minimum en $a_0$, et seulement là. Comme $a_0^p = b^{(q-1)p} = b^q$ et $a_0 b = b^q$,

$$
\varphi(a_0) = \frac{b^q}{p} + \frac{b^q}{q} - b^q = 0.
$$

Ainsi $\varphi \geq 0$, et $\varphi(a) = 0$ si et seulement si $a = a_0$, c'est-à-dire $a^p = b^q$.

### Étape 2 : l'inégalité de Hölder

Si $x = 0$ ou $y = 0$, les deux membres sont nuls, et les deux familles sont proportionnelles. On suppose donc $x \neq 0$ et $y \neq 0$, si bien que $\|x\|_p > 0$ et $\|y\|_q > 0$. L'inégalité de Young avec $a = \dfrac{|x_k|}{\|x\|_p}$ et $b = \dfrac{|y_k|}{\|y\|_q}$ donne, pour tout $k$,

$$
\frac{|x_k y_k|}{\|x\|_p \, \|y\|_q} \leq \frac{1}{p} \frac{|x_k|^p}{\|x\|_p^p} + \frac{1}{q} \frac{|y_k|^q}{\|y\|_q^q}.
$$

On somme sur $k$. Comme $\sum |x_k|^p = \|x\|_p^p$ et $\sum |y_k|^q = \|y\|_q^q$, on obtient

$$
\frac{1}{\|x\|_p \, \|y\|_q} \sum_{k=1}^{n} |x_k y_k| \leq \frac{1}{p} + \frac{1}{q} = 1.
$$

**Cas d'égalité.** Il y a égalité dans la somme si et seulement s'il y a égalité pour chaque $k$, donc, d'après l'étape 1, si et seulement si

$$
\frac{|x_k|^p}{\|x\|_p^p} = \frac{|y_k|^q}{\|y\|_q^q} \quad \text{pour tout } k.
$$

Les familles $(|x_k|^p)$ et $(|y_k|^q)$ sont alors proportionnelles. Réciproquement, si $|x_k|^p = \lambda |y_k|^q$ pour tout $k$, on somme : $\|x\|_p^p = \lambda \|y\|_q^q$, et on retrouve les égalités ci-dessus.

### Étape 3 : l'inégalité de Minkowski

Si $p = 1$, on additionne les inégalités $|x_k + y_k| \leq |x_k| + |y_k|$.

Soit $p > 1$, et soit $q$ son exposant conjugué. Si $x + y = 0$, l'inégalité est évidente. Sinon, on pose $z = x + y$. Pour tout $k$,

$$
\lvert z_k \rvert^p = |x_k + y_k| \, |z_k|^{p-1} \leq |x_k| \, |z_k|^{p-1} + |y_k| \, |z_k|^{p-1}.
$$

On somme, puis on applique l'inégalité de Hölder à chacune des deux sommes. Comme $(p - 1) q = p$,

$$
\left( \sum_{k=1}^{n} |z_k|^{(p-1)q} \right)^{1/q} = \left( \sum_{k=1}^{n} |z_k|^p \right)^{1/q} = \|z\|_p^{p/q} = \|z\|_p^{p-1},
$$

et on obtient

$$
\|z\|_p^p \leq \left( \|x\|_p + \|y\|_p \right) \|z\|_p^{p-1}.
$$

Comme $\|z\|_p > 0$, on divise par $\|z\|_p^{p-1}$ : $\|x + y\|_p \leq \|x\|_p + \|y\|_p$.

**Cas d'égalité, pour $p > 1$.** Si $y = \lambda x$ avec $\lambda \geq 0$, les deux membres valent $(1 + \lambda) \|x\|_p$ ; de même si $x = \lambda y$.

Réciproquement, supposons qu'il y a égalité. Si $x = 0$ ou $y = 0$, il n'y a rien à prouver. Sinon $\|z\|_p = \|x\|_p + \|y\|_p > 0$, et toutes les inégalités utilisées sont des égalités. Le cas d'égalité de Hölder, avec $|z_k|^{(p-1)q} = |z_k|^p$, donne pour tout $k$

$$
\frac{|x_k|}{\|x\|_p} = \frac{|z_k|}{\|z\|_p} = \frac{|y_k|}{\|y\|_p}.
$$

Si $z_k = 0$, alors $x_k = y_k = 0$. Si $z_k \neq 0$, l'égalité $|x_k + y_k| = |x_k| + |y_k|$ montre que $x_k$ et $y_k$ sont de même signe. Dans tous les cas, $\dfrac{x_k}{\|x\|_p} = \dfrac{y_k}{\|y\|_p}$ : les vecteurs $x$ et $y$ sont positivement colinéaires.

### Étape 4 : les intégrales

Soient $f, g$ continues sur $[a, b]$, $F = \left( \int_a^b |f|^p \right)^{1/p}$ et $G = \left( \int_a^b |g|^q \right)^{1/q}$. Si $F = 0$, la fonction $|f|^p$ est continue, positive et d'intégrale nulle, donc $f = 0$ et l'inégalité de Hölder est vraie ; de même si $G = 0$. Sinon, on applique l'inégalité de Young à $\dfrac{|f(t)|}{F}$ et $\dfrac{|g(t)|}{G}$, et on intègre sur $[a, b]$ :

$$
\frac{1}{FG} \int_a^b |f g| \leq \frac{1}{p} + \frac{1}{q} = 1.
$$

L'inégalité de Minkowski s'en déduit comme à l'étape 3, en remplaçant les sommes par des intégrales : si $\int_a^b |f + g|^p = 0$, elle est évidente ; sinon, on applique celle de Hölder à la fonction $|f + g|^{p-1}$, qui est continue car $p - 1 > 0$.

## Conséquence : la norme p

Pour tout $p \geq 1$, $\|\cdot\|_p$ est une **norme** sur $\R^n$. L'inégalité triangulaire est celle de Minkowski ; l'homogénéité et la séparation sont immédiates. De même, $f \mapsto \left( \int_a^b |f|^p \right)^{1/p}$ est une norme sur $\mathcal{C}([a, b], \R)$, la séparation venant de la continuité.

**Ce n'est plus vrai pour $0 < p < 1$, dès que $n \geq 2$.** Avec $x = (1, 0, \dots, 0)$ et $y = (0, 1, 0, \dots, 0)$, la même formule donne $1$ pour $x$ et pour $y$, mais $2^{1/p} > 2$ pour $x + y$. Par exemple, $p = \dfrac{1}{2}$ donne $4 > 1 + 1$.

Les deux énoncés sont à chercher sur le site : [inégalité de Hölder](/exercices/181) et [inégalité de Minkowski](/exercices/182).

## Exercices corrigés

### Trouver un minimum sous contrainte

*Trouver le minimum de $x^3 + y^3$ pour $x, y \geq 0$ tels que $x + 4y = 9$.*

On applique l'inégalité de Hölder avec $p = 3$ et $q = \dfrac{3}{2}$ aux couples $(x, y)$ et $(1, 4)$. Comme $4^{3/2} = 8$,

$$
9 = x \cdot 1 + y \cdot 4 \leq (x^3 + y^3)^{1/3} \left( 1 + 4^{3/2} \right)^{2/3} = (x^3 + y^3)^{1/3} \cdot 9^{2/3}.
$$

On élève au cube : $9^3 \leq 9^2 (x^3 + y^3)$, donc $x^3 + y^3 \geq 9$.

Il y a égalité si et seulement si $(x^3, y^3)$ est proportionnel à $(1, 8)$, c'est-à-dire $y = 2x$. Avec $x + 4y = 9$, cela donne $x = 1$ et $y = 2$, et l'on a bien $1 + 8 = 9$. Le minimum est $9$, atteint seulement en $(1, 2)$.

### Comparer les normes p

*Soient $1 \leq p < r$. Montrer que $\|x\|_r \leq \|x\|_p \leq n^{\frac{1}{p} - \frac{1}{r}} \|x\|_r$ pour tout $x \in \R^n$.*

On suppose $x \neq 0$, sinon tout est nul.

*Inégalité de gauche.* Par homogénéité, on peut supposer $\|x\|_p = 1$. Alors $|x_k| \leq 1$ pour tout $k$, donc $|x_k|^r \leq |x_k|^p$. En sommant, $\|x\|_r^r \leq 1$, donc $\|x\|_r \leq 1 = \|x\|_p$.

*Inégalité de droite.* On applique l'inégalité de Hölder aux familles $(|x_k|^p)$ et $(1, \dots, 1)$, avec l'exposant $\dfrac{r}{p} > 1$. L'inverse de son conjugué est $1 - \dfrac{p}{r}$, donc

$$
\sum_{k=1}^{n} |x_k|^p \cdot 1 \leq \left( \sum_{k=1}^{n} |x_k|^r \right)^{p/r} n^{1 - \frac{p}{r}}.
$$

On élève à la puissance $\dfrac{1}{p}$ et on obtient le résultat.

Les constantes sont les meilleures possibles : $x = (1, 0, \dots, 0)$ donne l'égalité à gauche, et $x = (1, \dots, 1)$ l'égalité à droite. Voir aussi l'exercice sur les [constantes optimales entre les normes 1, 2 et infinie](/exercices/257).

### La limite quand p tend vers l'infini

*Montrer que $\|x\|_p \to \|x\|_\infty = \max_k |x_k|$ quand $p \to +\infty$.*

Dans la somme $\sum |x_k|^p$, le plus grand terme vaut $\|x\|_\infty^p$, et chacun des $n$ termes est au plus égal à lui. Donc $\|x\|_\infty^p \leq \|x\|_p^p \leq n \|x\|_\infty^p$, puis

$$
\|x\|_\infty \leq \|x\|_p \leq n^{1/p} \, \|x\|_\infty.
$$

Comme $n^{1/p} = e^{\frac{\ln n}{p}} \to 1$, on conclut par encadrement. C'est ce qui explique la notation $\|\cdot\|_\infty$.

### Une inégalité entre trois intégrales

*Soit $f$ continue sur $[a, b]$. Montrer que $\displaystyle\int_a^b f^2 \leq \left( \int_a^b |f| \right)^{2/3} \left( \int_a^b f^4 \right)^{1/3}$.*

On cherche à faire apparaître $|f|$ et $f^4$ : on écrit $f^2 = |f|^{2/3} \cdot |f|^{4/3}$, et on applique l'inégalité de Hölder avec $p = \dfrac{3}{2}$ et $q = 3$, qui sont conjugués car $\dfrac{2}{3} + \dfrac{1}{3} = 1$. Comme $\left( |f|^{2/3} \right)^{3/2} = |f|$ et $\left( |f|^{4/3} \right)^{3} = f^4$, c'est l'inégalité demandée.

Par exemple, pour $f(t) = t$ sur $[0, 1]$, elle s'écrit $\dfrac{1}{3} \leq \left( \dfrac{1}{2} \right)^{2/3} \left( \dfrac{1}{5} \right)^{1/3} = \dfrac{1}{\sqrt[3]{20}} \approx 0{,}368$.

## Pièges

- **Prendre des exposants qui ne sont pas conjugués.** Avec $p = q = 3$, $n = 8$ et $x = y = (1, \dots, 1)$, la somme vaut $8$ alors que $\|x\|_3 \, \|y\|_3 = 8^{1/3} \cdot 8^{1/3} = 4$.
- **Diviser par une norme nulle.** Les cas $x = 0$, $y = 0$ et, pour Minkowski, $x + y = 0$ se traitent à part.
- **Croire que l'égalité dans Hölder demande $x$ et $y$ colinéaires.** Ce sont les familles $(|x_k|^p)$ et $(|y_k|^q)$ qui sont proportionnelles. Dans le premier exercice, l'égalité a lieu pour $(1, 2)$ et $(1, 4)$.
- **Étendre à $p = 1$ le cas d'égalité de Minkowski.** Pour $x = (1, 0)$ et $y = (0, 1)$, $\|x + y\|_1 = 2 = \|x\|_1 + \|y\|_1$, et pourtant $x$ et $y$ ne sont pas colinéaires.

## Remarques

- **Au programme ou non.** Les deux inégalités ne figurent ni dans le programme de MPSI et MP2I, ni dans celui de MP et MPI (2021), mais l'inégalité de Jensen est au programme de première année. Elle donne une autre preuve de l'inégalité de Young pour $a, b > 0$ : par convexité de l'exponentielle, $ab = e^{\frac{1}{p} \ln(a^p) + \frac{1}{q} \ln(b^q)} \leq \dfrac{a^p}{p} + \dfrac{b^q}{q}$. À l'écrit ou à l'oral, il faut donc savoir redémontrer ces inégalités.
- **Le cas limite $p = 1$, $q = \infty$.** On a directement $\sum |x_k y_k| \leq \|x\|_1 \, \|y\|_\infty$.
- **La norme p comme un maximum.** Pour $p, q > 1$ conjugués, $\|x\|_p = \max \left\{ \sum x_k y_k, \ \|y\|_q = 1 \right\}$. L'inégalité de Hölder donne $\sum x_k y_k \leq \|x\|_p$. Si $x \neq 0$, il y a égalité pour $y_k = \varepsilon_k \dfrac{|x_k|^{p-1}}{\|x\|_p^{p-1}}$, où $\varepsilon_k = 1$ si $x_k \geq 0$ et $\varepsilon_k = -1$ sinon.
- **Nombres complexes.** Les deux inégalités restent vraies dans $\C^n$, avec la même preuve, où $|\cdot|$ désigne le module. Dans le cas d'égalité de Minkowski, « de même signe » devient « de même argument ».
- **Un peu d'histoire.** Leonard James Rogers a publié l'inégalité de Hölder en 1888, sous une forme un peu différente. Otto Hölder l'a retrouvée sous une autre forme en 1889, en citant Rogers. Voir la [biographie de Rogers](https://mathshistory.st-andrews.ac.uk/Biographies/Rogers_James/) (en anglais).

Voir aussi : [Inégalités classiques](/rappels/inegalites-classiques), [Espaces vectoriels normés](/rappels/espaces-vectoriels-normes) et les [exercices sur les espaces vectoriels normés](/chapitres/espaces-vectoriels-normes).
