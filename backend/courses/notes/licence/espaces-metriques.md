---
titre: Espaces métriques : complétude, compacité, connexité
programmes: L3
ordre: 1
notion: espaces-metriques
---

## Cadre et notations

Une **distance** sur un ensemble $E$ est une application $d : E \times E \to \R_+$ telle que, pour tous $x, y, z \in E$ : $d(x, y) = 0 \iff x = y$, $d(x, y) = d(y, x)$ et $d(x, z) \leq d(x, y) + d(y, z)$. On note $B(a, r) = \{x \in E : d(a, x) < r\}$ la boule ouverte. Une partie $U$ est **ouverte** si elle contient une boule centrée en chacun de ses points, **fermée** si son complémentaire est ouvert. Tout espace vectoriel normé est un espace métrique pour $d(x, y) = \|x - y\|$, et toute partie d'un espace métrique en est un pour la distance induite.

## Suites et continuité

Une suite $(x_n)$ converge vers $\ell$ si $d(x_n, \ell) \to 0$ ; la limite est unique. Une partie $F$ est fermée si et seulement si toute suite de $F$ qui converge dans $E$ a sa limite dans $F$.

> **Définition.** Soit $f : (E, d) \to (E', d')$.
>
> 1. $f$ est **continue** en $a$ si $\forall \varepsilon > 0, \ \exists \delta > 0, \ d(x, a) < \delta \implies d'(f(x), f(a)) < \varepsilon$.
> 2. $f$ est **uniformément continue** si le même $\delta$ convient pour tous les points $a$.
> 3. $f$ est **$k$-lipschitzienne** si $d'(f(x), f(y)) \leq k \, d(x, y)$ pour tous $x, y$.

Lipschitzienne $\implies$ uniformément continue $\implies$ continue. La fonction $f$ est continue si et seulement si l'image réciproque de tout ouvert est un ouvert, si et seulement si elle transforme les suites convergentes en suites convergentes.

## Complétude

Une suite $(x_n)$ est **de Cauchy** si $\forall \varepsilon > 0, \ \exists N, \ \forall p, q \geq N, \ d(x_p, x_q) < \varepsilon$. Toute suite convergente est de Cauchy ; l'espace est **complet** si la réciproque est vraie.

- $\R^n$ et tout espace vectoriel normé de dimension finie sont complets ; $\Q$ ne l'est pas.
- Une partie d'un espace complet est complète si et seulement si elle est fermée.
- Une suite de Cauchy qui a une valeur d'adhérence converge vers elle.
- $\big(\mathcal{C}([a, b]), \|\cdot\|_\infty\big)$ est complet : une limite uniforme de fonctions continues est continue. En revanche, $\big(\mathcal{C}([0, 1]), \|\cdot\|_1\big)$ n'est pas complet.

> **Théorème (point fixe de Banach).** Soit $(E, d)$ complet et $f : E \to E$ une application $k$-lipschitzienne avec $k < 1$. Alors $f$ a un unique point fixe $a$, et pour tout $x_0 \in E$, la suite $x_{n+1} = f(x_n)$ converge vers $a$ avec $d(x_n, a) \leq \dfrac{k^n}{1 - k} d(x_1, x_0)$.

> **Théorème (Baire).** Dans un espace complet, une intersection dénombrable d'ouverts denses est dense. De façon équivalente, une réunion dénombrable de fermés d'intérieur vide est d'intérieur vide.

Conséquences : $\R$ n'est pas dénombrable ; $\Q$ n'est pas une intersection dénombrable d'ouverts de $\R$ ; un espace de Banach de dimension infinie n'a pas de base dénombrable.

## Compacité

> **Définition.** Un espace métrique $K$ est **compact** si de tout recouvrement de $K$ par des ouverts on peut extraire un recouvrement fini (propriété de Borel-Lebesgue).

> **Théorème.** Pour un espace métrique $K$, il y a équivalence entre :
>
> 1. $K$ est compact ;
> 2. toute suite de $K$ a une sous-suite convergente dans $K$ (Bolzano-Weierstrass) ;
> 3. $K$ est complet et **précompact** : pour tout $\varepsilon > 0$, $K$ est recouvert par un nombre fini de boules de rayon $\varepsilon$.

- Un compact est fermé et borné ; une partie fermée d'un compact est compacte.
- Dans $\R^n$, et plus généralement en dimension finie, les compacts sont exactement les fermés bornés.
- En dimension infinie, la boule unité fermée n'est jamais compacte (théorème de Riesz).
- Un produit fini de compacts est compact.

> **Théorème.** Soit $f : K \to E'$ continue, avec $K$ compact.
>
> 1. $f(K)$ est compact. Si $E' = \R$, $f$ est bornée et atteint ses bornes.
> 2. (**Heine**) $f$ est uniformément continue.
> 3. Si $f$ est bijective, sa réciproque est continue : $f$ est un homéomorphisme.

## Connexité

> **Définition.** $E$ est **connexe** s'il n'est pas réunion de deux ouverts disjoints non vides ; de façon équivalente, si toute fonction continue de $E$ dans $\{0, 1\}$ est constante. Il est **connexe par arcs** si deux points quelconques sont reliés par un chemin continu $\gamma : [0, 1] \to E$.

- Les parties connexes de $\R$ sont les intervalles.
- L'image d'un connexe par une application continue est connexe : c'est le théorème des valeurs intermédiaires.
- Connexe par arcs $\implies$ connexe ; la réciproque est fausse en général, mais vraie pour un **ouvert** d'un espace vectoriel normé.
- L'adhérence d'une partie connexe est connexe.

Exemple : $\R$ et $\R^2$ ne sont pas homéomorphes, car $\R^2$ privé d'un point est connexe alors que $\R$ privé d'un point ne l'est pas.

## Pièges fréquents

- Fermé et borné n'entraîne pas compact en dimension infinie, ni dans un espace métrique quelconque : sur $\R$ muni de $d(x, y) = \min(|x - y|, 1)$, $\R$ est fermé et borné, mais pas compact.
- La complétude dépend de la distance, pas seulement de la topologie : $]0, 1[$ est homéomorphe à $\R$, qui est complet, mais $]0, 1[$ ne l'est pas.
- Pour le point fixe de Banach, $d(f(x), f(y)) < d(x, y)$ ne suffit pas sans compacité : $x \mapsto x + \dfrac{1}{x}$ sur $[1, +\infty[$ n'a pas de point fixe.
- Une suite de Cauchy ne converge pas forcément : il faut que l'espace soit complet.
