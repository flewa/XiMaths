---
titre: Formule de Leibniz : dérivée n-ième d'un produit
programmes: MPSI, MP2I, PCSI, PTSI, L1
ordre: 7
notion: derivation
statut: au-programme
titre_seo: Formule de Leibniz : dérivée n-ième d'un produit
description: La formule de Leibniz, sa démonstration par récurrence, une méthode pour calculer une dérivée n-ième, trois exemples complets et la version pour les polynômes.
---

## Énoncé

Dans toute la page, $\K$ désigne $\R$ ou $\C$, et $f^{(k)}$ la dérivée $k$-ième de $f$, avec $f^{(0)} = f$.

> **Théorème (formule de Leibniz).** Soient $I$ un intervalle de $\R$, $n \in \N$, et $f, g : I \to \K$ deux fonctions $n$ fois dérivables sur $I$. Alors $fg$ est $n$ fois dérivable sur $I$, et
>
> $$
> (fg)^{(n)} = \sum_{k=0}^{n} \binom{n}{k} f^{(k)} g^{(n-k)}.
> $$
>
> Si $f$ et $g$ sont de classe $\mathcal{C}^n$, alors $fg$ aussi.

Les premiers cas sont

$$
(fg)' = f'g + fg', \qquad (fg)'' = f''g + 2f'g' + fg''.
$$

## Idée

La formule ressemble à celle du [binôme de Newton](/demonstrations/formule-du-binome-de-newton), et se démontre de la même façon. Dériver $f^{(k)} g^{(n-k)}$ donne deux termes : l'un avec une dérivée de plus sur $f$, l'autre avec une dérivée de plus sur $g$. Chaque terme $f^{(j)} g^{(n+1-j)}$ est alors obtenu deux fois, et la formule de Pascal additionne les deux coefficients.

## Démonstration

On montre par récurrence sur $n \in \N$ la propriété $\mathcal{P}(n)$ : « pour toutes fonctions $f$ et $g$ qui sont $n$ fois dérivables sur $I$, $fg$ est $n$ fois dérivable sur $I$ et la formule est vraie ».

**Initialisation.** Pour $n = 0$, les deux membres valent $fg$.

**Hérédité.** On suppose $\mathcal{P}(n)$ vraie. Soient $f$ et $g$ deux fonctions $n + 1$ fois dérivables sur $I$. Elles sont en particulier $n$ fois dérivables, donc

$$
(fg)^{(n)} = \sum_{k=0}^{n} \binom{n}{k} f^{(k)} g^{(n-k)}.
$$

Pour $0 \leq k \leq n$, les entiers $k$ et $n - k$ sont inférieurs ou égaux à $n$ : $f^{(k)}$ et $g^{(n-k)}$ sont dérivables. Par somme et produit, $(fg)^{(n)}$ est donc dérivable, et

$$
(fg)^{(n+1)} = \sum_{k=0}^{n} \binom{n}{k} f^{(k+1)} g^{(n-k)} + \sum_{k=0}^{n} \binom{n}{k} f^{(k)} g^{(n+1-k)}.
$$

On pose $j = k + 1$ dans la première somme et $j = k$ dans la seconde. Avec la convention $\dbinom{n}{-1} = \dbinom{n}{n+1} = 0$ :

$$
\begin{aligned}
(fg)^{(n+1)} &= \sum_{j=1}^{n+1} \binom{n}{j-1} f^{(j)} g^{(n+1-j)} + \sum_{j=0}^{n} \binom{n}{j} f^{(j)} g^{(n+1-j)} \\
&= \sum_{j=0}^{n+1} \left( \binom{n}{j-1} + \binom{n}{j} \right) f^{(j)} g^{(n+1-j)}.
\end{aligned}
$$

D'après la formule de Pascal, la parenthèse vaut $\dbinom{n+1}{j}$ : c'est $\mathcal{P}(n + 1)$.

**Classe $\mathcal{C}^n$.** Si $f$ et $g$ sont de classe $\mathcal{C}^n$, toutes les fonctions $f^{(k)}$ et $g^{(n-k)}$, pour $0 \leq k \leq n$, sont continues. La formule montre que $(fg)^{(n)}$ l'est aussi.

## Méthode

1. **Appelle $f$ le facteur polynomial**, s'il y en a un. Ses dérivées s'annulent au-delà de son degré : il ne reste que quelques termes, quel que soit $n$.
2. **Écris les dérivées de l'autre facteur** à tous les ordres. Si elles ne sont pas usuelles, démontre-les par récurrence.
3. **Vérifie les petites valeurs de $n$.** Pour $n = 0$ et $n = 1$, le résultat doit redonner la fonction et sa dérivée.

Les dérivées $n$-ièmes qui servent le plus, pour $n \in \N$ et $a \in \R$ :

- $x \mapsto e^{ax}$ : $a^n e^{ax}$ ;
- $x \mapsto \sin x$ : $\sin\left( x + n \dfrac{\pi}{2} \right)$, et $x \mapsto \cos x$ : $\cos\left( x + n \dfrac{\pi}{2} \right)$ ;
- $x \mapsto \dfrac{1}{x - a}$ : $\dfrac{(-1)^n \, n!}{(x - a)^{n+1}}$ ;
- $x \mapsto \ln x$ : $\dfrac{(-1)^{n-1} (n - 1)!}{x^n}$, seulement pour $n \geq 1$ ;
- $x \mapsto x^p$, avec $p \in \N$ : $\dfrac{p!}{(p - n)!} \, x^{p-n}$ si $n \leq p$, et $0$ si $n > p$.

## Exemples

### Un polynôme fois un sinus

*Calculer la dérivée $n$-ième de $h : x \mapsto (x^2 + 1) \sin x$ sur $\R$.*

On prend $f(x) = x^2 + 1$ et $g(x) = \sin x$. On a $f'(x) = 2x$, $f''(x) = 2$, et $f^{(k)} = 0$ pour $k \geq 3$. Pour tout $n \in \N$,

$$
\begin{aligned}
h^{(n)}(x) = {} & (x^2 + 1) \sin\left( x + n \tfrac{\pi}{2} \right) + 2nx \sin\left( x + (n - 1) \tfrac{\pi}{2} \right) \\
& + n(n - 1) \sin\left( x + (n - 2) \tfrac{\pi}{2} \right).
\end{aligned}
$$

Les coefficients $\dbinom{n}{1} = n$ et $\dbinom{n}{2} = \dfrac{n(n-1)}{2}$ sont nuls quand le terme n'existe pas : la formule vaut aussi pour $n = 0$ et $n = 1$. Comme $\sin\left( \theta - \frac{\pi}{2} \right) = -\cos \theta$ et $\sin(\theta - \pi) = -\sin \theta$, elle se simplifie en

$$
h^{(n)}(x) = \big( x^2 + 1 - n(n - 1) \big) \sin\left( x + n \tfrac{\pi}{2} \right) - 2nx \cos\left( x + n \tfrac{\pi}{2} \right).
$$

### Une somme alternée qui se simplifie

*Soit $n \geq 1$. Montrer que la dérivée $n$-ième de $x \mapsto x^{n-1} \ln x$ sur $]0, +\infty[$ est $x \mapsto \dfrac{(n - 1)!}{x}$.*

On prend $f(x) = x^{n-1}$ et $g(x) = \ln x$. Le terme $k = n$ est nul, car $f$ est un polynôme de degré $n - 1$. Pour $0 \leq k \leq n - 1$, on a $n - k \geq 1$ et

$$
\begin{aligned}
f^{(k)}(x) \, g^{(n-k)}(x) &= \frac{(n - 1)!}{(n - 1 - k)!} \, x^{n-1-k} \times \frac{(-1)^{n-k-1} (n - k - 1)!}{x^{n-k}} \\
&= (-1)^{n-k-1} \, \frac{(n - 1)!}{x}.
\end{aligned}
$$

Donc la dérivée $n$-ième en $x$ vaut

$$
\frac{(n - 1)!}{x} \sum_{k=0}^{n-1} (-1)^{n-k-1} \binom{n}{k}.
$$

Or, par la formule du binôme, $\displaystyle\sum_{k=0}^{n} (-1)^{n-k} \binom{n}{k} = (1 - 1)^n = 0$, donc $\displaystyle\sum_{k=0}^{n-1} (-1)^{n-k} \binom{n}{k} = -1$. En changeant les signes, la somme cherchée vaut $1$, ce qui donne le résultat.

### Dériver une équation : les dérivées d'arctangente en 0

*Calculer $\arctan^{(n)}(0)$ pour tout $n \in \N$.*

La fonction $f = \arctan$ est de classe $\mathcal{C}^\infty$ sur $\R$ et vérifie

$$
(1 + x^2) f'(x) = 1.
$$

Soit $n \geq 1$. On dérive $n$ fois cette égalité, avec la formule de Leibniz appliquée à $x \mapsto 1 + x^2$ et à $f'$ :

$$
(1 + x^2) f^{(n+1)}(x) + 2nx f^{(n)}(x) + n(n - 1) f^{(n-1)}(x) = 0.
$$

En $x = 0$, il reste $f^{(n+1)}(0) = -n(n - 1) f^{(n-1)}(0)$. Comme $f(0) = 0$ et $f'(0) = 1$, une récurrence donne, pour tout $p \in \N$,

$$
\arctan^{(2p)}(0) = 0, \qquad \arctan^{(2p+1)}(0) = (-1)^p \, (2p)!.
$$

La méthode évite de calculer les dérivées successives d'une fraction, dont la forme se complique à chaque étape.

## Pour les polynômes

La même preuve, avec la dérivée formelle, donne pour tous $P, Q \in \K[X]$ :

$$
(PQ)^{(n)} = \sum_{k=0}^{n} \binom{n}{k} P^{(k)} Q^{(n-k)}.
$$

On en tire un lien entre multiplicité et dérivées. Soient $a \in \K$, $m \geq 1$ et $P = (X - a)^m Q$. Pour $0 \leq j \leq m$, la dérivée $j$-ième de $(X - a)^m$ est $\dfrac{m!}{(m - j)!} (X - a)^{m-j}$, et elle s'annule en $a$ si $j < m$. La formule de Leibniz donne donc

$$
P(a) = P'(a) = \dots = P^{(m-1)}(a) = 0 \qquad \text{et} \qquad P^{(m)}(a) = m! \, Q(a).
$$

Si $a$ est racine de multiplicité **exactement** $m$, alors $Q(a) \neq 0$ et $P^{(m)}(a) \neq 0$.

## Remarques

- **Les fonctions doivent être dérivables $n$ fois toutes les deux.** Le produit peut l'être sans qu'elles le soient : avec $f(x) = g(x) = \lvert x \rvert$, on a $f(x) g(x) = x^2$, de classe $\mathcal{C}^\infty$ sur $\R$, alors que $f$ n'est pas dérivable en $0$. La formule ne s'applique pas.
- **Pour un quotient**, on se ramène à un produit. Si $h = \dfrac{f}{g}$, on dérive l'égalité $f = gh$ : on obtient une relation entre les dérivées successives de $h$, comme dans l'exemple de l'arctangente.
- **Une fraction rationnelle se dérive autrement.** On la décompose d'abord en éléments simples, puis on dérive chaque terme $\dfrac{1}{x - a}$.
- **D'autres énoncés portent le même nom.** La « règle de Leibniz » pour dériver $x \mapsto \displaystyle\int_J h(x, t) \, dt$ est le théorème de dérivation sous le signe intégral : voir [Intégrales à paramètre](/rappels/integrales-a-parametre). La « formule de Leibniz » qui écrit un déterminant comme une somme sur les permutations est dans la fiche [Déterminants](/rappels/determinants).

Voir aussi : [Dérivation et convexité](/rappels/derivation), [Polynômes](/rappels/polynomes) et les [exercices sur la dérivation](/chapitres/derivation).
