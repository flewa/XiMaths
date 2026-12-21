---
titre: Théorème de la limite monotone et suites adjacentes : démonstration
programmes: MPSI, MP2I, L1
ordre: 3
notion: suites-numeriques
statut: au-programme
titre_seo: Théorème de la limite monotone : preuve, suites adjacentes
description: Démonstration du théorème de la limite monotone par la borne supérieure, puis des suites adjacentes et du cas des fonctions, avec e et la moyenne de Gauss.
---

## Énoncé

> **Théorème 1 (limite monotone).** Soit $(u_n)_{n \in \N}$ une suite réelle **croissante**.
>
> 1. Si $(u_n)$ est majorée, elle converge, et sa limite est $\ell = \sup \{ u_n : n \in \N \}$. En particulier, $u_n \leq \ell$ pour tout $n \in \N$.
> 2. Si $(u_n)$ n'est pas majorée, elle tend vers $+\infty$.
>
> De même, une suite décroissante et minorée converge vers la borne inférieure de ses termes, et une suite décroissante non minorée tend vers $-\infty$.

> **Théorème 2 (suites adjacentes).** Soient $(u_n)$ une suite croissante et $(v_n)$ une suite décroissante, telles que $v_n - u_n \to 0$. Alors $(u_n)$ et $(v_n)$ convergent vers une même limite $\ell$, et
> $$u_n \leq \ell \leq v_n \quad \text{pour tout } n \in \N.$$

> **Théorème 3 (limite monotone pour les fonctions).** Soient $a < b$ dans $\R \cup \{-\infty, +\infty\}$ et $f : \, ]a, b[ \, \to \R$ une fonction croissante. Alors $f$ a une limite en $b$, égale à $\sup_{]a, b[} f$ : elle est finie si $f$ est majorée, et vaut $+\infty$ sinon. De même, $f$ a une limite en $a$, égale à $\inf_{]a, b[} f$ : finie si $f$ est minorée, égale à $-\infty$ sinon.

Les trois résultats sont au programme de MPSI et de MP2I (programme de 2021), pour les suites comme pour les fonctions.

## Idée

Une suite croissante et majorée n'a qu'un candidat pour limite : la borne supérieure de ses termes, qui existe parce que toute partie non vide et majorée de $\R$ a une borne supérieure. Par définition de cette borne, la suite finit par dépasser $\ell - \varepsilon$ ; comme elle croît sans dépasser $\ell$, elle reste ensuite entre $\ell - \varepsilon$ et $\ell$. Les suites adjacentes s'en déduisent : chacune borne l'autre.

## Démonstration

### Étape 1 : une suite croissante et majorée converge

Supposons $(u_n)$ croissante et majorée. L'ensemble $A = \{ u_n : n \in \N \}$ est une partie non vide et majorée de $\R$ : il a une borne supérieure $\ell$. Comme $\ell$ majore $A$, $u_n \leq \ell$ pour tout $n$.

Soit $\varepsilon > 0$. Le réel $\ell - \varepsilon$ est strictement plus petit que $\ell$, le plus petit des majorants de $A$ : ce n'est donc pas un majorant de $A$. Il existe un rang $N$ tel que $u_N > \ell - \varepsilon$. Pour tout $n \geq N$, la croissance de $(u_n)$ donne

$$
\ell - \varepsilon < u_N \leq u_n \leq \ell,
$$

donc $\lvert u_n - \ell \rvert < \varepsilon$. Ainsi $(u_n)$ converge vers $\ell$.

### Étape 2 : une suite croissante non majorée tend vers $+\infty$

Supposons $(u_n)$ croissante et non majorée. Soit $M \in \R$. Comme $M$ ne majore pas la suite, il existe $N$ tel que $u_N > M$, et pour tout $n \geq N$, $u_n \geq u_N > M$. Donc $u_n \to +\infty$.

Pour une suite $(u_n)$ décroissante, on applique les étapes 1 et 2 à la suite croissante $(-u_n)$ : on obtient la borne inférieure, ou $-\infty$.

### Étape 3 : les suites adjacentes

Soient $(u_n)$ croissante, $(v_n)$ décroissante, et $w_n = v_n - u_n$, avec $w_n \to 0$.

**L'écart est positif.** Pour tout $n$, $w_{n+1} - w_n = (v_{n+1} - v_n) - (u_{n+1} - u_n) \leq 0$ : la suite $(w_n)$ est décroissante. S'il existait un rang $N$ tel que $w_N < 0$, on aurait $w_n \leq w_N$ pour tout $n \geq N$, et le passage à la limite dans cette inégalité large donnerait $0 \leq w_N < 0$ : c'est impossible. Donc $u_n \leq v_n$ pour tout $n$.

**Les deux suites convergent.** Pour tout $n$, $u_n \leq v_n \leq v_0$ : la suite $(u_n)$ est croissante et majorée par $v_0$, elle converge vers un réel $\ell$ par l'étape 1. De même, $v_n \geq u_n \geq u_0$ : la suite $(v_n)$ est décroissante et minorée par $u_0$, elle converge vers un réel $\ell'$.

**Les limites sont égales.** Par différence, $\ell' - \ell = \lim (v_n - u_n) = 0$.

**L'encadrement.** D'après l'étape 1, $\ell$ est la borne supérieure des $u_n$, donc $u_n \leq \ell$ ; et $\ell = \ell'$ est la borne inférieure des $v_n$, donc $\ell \leq v_n$.

### Étape 4 : les fonctions monotones

Soit $f : \, ]a, b[ \, \to \R$ croissante.

**Si $f$ est majorée**, l'ensemble $f(]a, b[)$ est non vide et majoré ; soit $S$ sa borne supérieure. Soit $\varepsilon > 0$. Comme à l'étape 1, $S - \varepsilon$ ne majore pas $f(]a, b[)$ : il existe $x_0 \in \, ]a, b[$ tel que $f(x_0) > S - \varepsilon$. Pour tout $x \in \, ]x_0, b[$, la croissance de $f$ donne

$$
S - \varepsilon < f(x_0) \leq f(x) \leq S.
$$

Si $b$ est réel, on pose $\delta = b - x_0 > 0$ : pour tout $x$ tel que $b - \delta < x < b$, c'est-à-dire $x \in \, ]x_0, b[$, on a $\lvert f(x) - S \rvert < \varepsilon$. Si $b = +\infty$, l'encadrement vaut pour tout $x > x_0$. Dans les deux cas, $f(x) \to S$ quand $x$ tend vers $b$.

**Si $f$ n'est pas majorée**, pour tout réel $M$ il existe $x_0$ tel que $f(x_0) > M$, et alors $f(x) \geq f(x_0) > M$ pour tout $x \in \, ]x_0, b[$ : $f$ tend vers $+\infty$ en $b$.

La limite en $a$ s'obtient en appliquant ce qui précède à $x \mapsto -f(-x)$, croissante sur $]{-b}, -a[$.

## Remarques

- **La limite est la borne supérieure, pas un majorant quelconque.** Une erreur fréquente consiste à écrire : « $(u_n)$ est croissante et majorée par $M$, donc elle converge vers $M$ ». La suite $u_n = -\frac{1}{n + 1}$ est croissante, majorée par $1$, et converge vers $0$. Le théorème donne seulement $\ell \leq M$. De même, $u_n < M$ pour tout $n$ ne donne pas $\ell < M$ : ici $u_n < 0$ et $\ell = 0$. Le passage à la limite transforme les inégalités strictes en inégalités larges.
- **L'existence de la borne supérieure est indispensable.** Le théorème est faux dans $\Q$. Soit $u_n$ la troncature de $\sqrt{2}$ à $n$ décimales : $u_0 = 1$, $u_1 = 1{,}4$, $u_2 = 1{,}41$, $u_3 = 1{,}414$… Cette suite de rationnels est croissante, majorée par $2$, et converge vers $\sqrt{2}$, qui n'est pas rationnel (voir l'[irrationalité de √2](/demonstrations/irrationalite-de-racine-de-2)). Elle n'a donc pas de limite dans $\Q$. Dans un corps totalement ordonné, le théorème de la limite monotone est d'ailleurs équivalent à la propriété de la borne supérieure : c'est une des façons d'exprimer que $\R$ « n'a pas de trou ». Le sens réciproque, admis ici, passe par le fait qu'une telle suite force le corps à être archimédien : dans un corps ordonné non archimédien, la suite $(n)$ est croissante et majorée, et ne converge pas.
- **L'écart doit tendre vers $0$.** Les suites $u_n = 0$ et $v_n = 1 + \frac{1}{n + 1}$ sont croissante et décroissante, et convergent, mais vers $0$ et $1$. Sans l'hypothèse $v_n - u_n \to 0$, on obtient seulement deux limites $\ell \leq \ell'$.
- **Application : une série à termes positifs converge si et seulement si ses sommes partielles sont majorées.** Si $a_n \geq 0$, la suite des sommes partielles $S_n = a_0 + \dots + a_n$ est croissante : c'est le théorème 1. Tout le chapitre des séries à termes positifs repose là-dessus, des [séries de Riemann](/demonstrations/series-de-riemann) aux théorèmes de comparaison.
- **Application : le nombre $e$.** Pour $n \geq 1$, posons
  $$u_n = \sum_{k=0}^{n} \frac{1}{k!} \quad \text{et} \quad v_n = u_n + \frac{1}{n \cdot n!}.$$
  La suite $(u_n)$ est strictement croissante. Pour $(v_n)$, en réduisant au dénominateur commun $n (n + 1) (n + 1)!$,
  $$v_{n+1} - v_n = \frac{1}{(n + 1)!} + \frac{1}{(n + 1) (n + 1)!} - \frac{1}{n \cdot n!} = \frac{n (n + 1) + n - (n + 1)^2}{n (n + 1) (n + 1)!} = -\frac{1}{n (n + 1) (n + 1)!} < 0.$$
  Enfin $v_n - u_n = \frac{1}{n \cdot n!} \to 0$ : les suites sont adjacentes. Elles ne commencent qu'au rang $1$, mais le théorème 2 vaut pour des suites définies à partir d'un rang $n_0$, avec la même preuve ($v_{n_0}$ majore les $u_n$, $u_{n_0}$ minore les $v_n$). Leur limite commune est $e$, puisque $u_n \to e$ (formule de Taylor appliquée à l'exponentielle en $1$). Comme les deux suites sont strictement monotones, l'encadrement est strict : $u_n < e < v_n$. Avec $n = 6$, on obtient $\frac{1957}{720} < e < \frac{11743}{4320}$, donc $2{,}718 < e < 2{,}7183$. C'est aussi le point de départ de la preuve de l'[irrationalité de $e$](/demonstrations/irrationalite-de-e-et-de-pi).
- **Application : la moyenne arithmético-géométrique.** Soient $a \geq b > 0$. On pose $a_0 = a$, $b_0 = b$ et, pour tout $n$,
  $$a_{n+1} = \frac{a_n + b_n}{2}, \qquad b_{n+1} = \sqrt{a_n b_n}.$$
  Par récurrence, $a_n$ et $b_n$ sont strictement positifs, et
  $$a_{n+1} - b_{n+1} = \frac{a_n + b_n - 2 \sqrt{a_n b_n}}{2} = \frac{\big( \sqrt{a_n} - \sqrt{b_n} \big)^2}{2} \geq 0.$$
  Donc $b_n \leq a_n$ pour tout $n$ (pour $n = 0$, c'est l'hypothèse $b \leq a$). On en déduit $a_{n+1} \leq \frac{a_n + a_n}{2} = a_n$ et $b_{n+1} \geq \sqrt{b_n b_n} = b_n$ : $(a_n)$ décroît et $(b_n)$ croît. Enfin $a_{n+1} - b_{n+1} \leq a_{n+1} - b_n = \frac{a_n - b_n}{2}$, donc $0 \leq a_n - b_n \leq \frac{a - b}{2^n}$, qui tend vers $0$. Les suites sont adjacentes : elles ont une limite commune, la moyenne arithmético-géométrique de $a$ et $b$. Pour $a = 2$ et $b = 1$, dès $n = 3$, on lit $b_3 \approx 1{,}45679101$ et $a_3 \approx 1{,}45679105$, donc la limite est comprise entre $1{,}4567910$ et $1{,}4567911$. La convergence est bien plus rapide que la majoration en $2^{-n}$ ne l'annonce : comme $\big( \sqrt{a_n} + \sqrt{b_n} \big)^2 \geq 4 b_n$, l'égalité ci-dessus donne
  $$a_{n+1} - b_{n+1} = \frac{(a_n - b_n)^2}{2 \big( \sqrt{a_n} + \sqrt{b_n} \big)^2} \leq \frac{(a_n - b_n)^2}{8 \, b_n},$$
  et le nombre de décimales exactes double à peu près à chaque étape.
- **Les autres suites adjacentes du site.** La démonstration du [théorème des valeurs intermédiaires](/demonstrations/theoreme-des-valeurs-intermediaires) fabrique deux suites adjacentes par dichotomie ; celle du [critère des séries alternées](/demonstrations/critere-des-series-alternees) montre que les sommes partielles d'indices pairs et impairs sont adjacentes. Le [théorème de Bolzano-Weierstrass](/demonstrations/theoreme-de-bolzano-weierstrass) repose sur le théorème 1, appliqué à une sous-suite monotone.
- **Pour les fonctions, une conséquence utile.** Si $f$ est croissante sur un intervalle ouvert $I$ et $x_0 \in I$, le théorème 3, appliqué à $f$ sur les intervalles à gauche et à droite de $x_0$ (où $f$ est majorée, ou minorée, par $f(x_0)$), donne des limites finies à gauche et à droite en $x_0$, avec $\lim_{x \to x_0^-} f(x) \leq f(x_0) \leq \lim_{x \to x_0^+} f(x)$. Une fonction monotone n'a donc que des discontinuités « par saut ».

Voir aussi : [Nombres réels et suites numériques](/rappels/suites-numeriques), [Limites et continuité](/rappels/limites-continuite) et les [exercices sur les suites](/chapitres/suites-numeriques).
