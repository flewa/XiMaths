---
titre: Séries de Riemann et série harmonique
programmes: MPSI, MP2I, MP, L1, L2
statut: au-programme
ordre: 36
notion: series-numeriques
---

## Énoncé

> **Théorème.** Soit $\alpha \in \R$. La série de Riemann $\displaystyle \sum_{n \geq 1} \frac{1}{n^\alpha}$ converge si et seulement si $\alpha > 1$.
>
> En particulier, la **série harmonique** $\sum \frac{1}{n}$ diverge, et ses sommes partielles $H_n = \sum_{k=1}^{n} \frac{1}{k}$ vérifient $H_n \sim \ln n$.

## Idée

Pour $\alpha > 0$, la fonction $t \mapsto \frac{1}{t^\alpha}$ décroît : chaque terme $\frac{1}{k^\alpha}$ est encadré par l'intégrale de cette fonction sur $[k, k+1]$ et sur $[k-1, k]$. On compare ainsi les sommes partielles à des intégrales que l'on sait calculer : c'est la **comparaison série-intégrale**.

## Démonstration

On note $S_n = \sum_{k=1}^{n} \frac{1}{k^\alpha}$.

### Cas $\alpha \leq 0$

Le terme général $\frac{1}{n^\alpha} = n^{-\alpha}$ vaut $1$ ou tend vers $+\infty$ : il ne tend pas vers $0$, et la série diverge grossièrement.

### Encadrement par une intégrale, pour $\alpha > 0$

La fonction $f : t \mapsto t^{-\alpha}$ est décroissante sur $]0, +\infty[$. Pour $k \geq 1$ et $t \in [k, k+1]$, $f(k+1) \leq f(t) \leq f(k)$ ; en intégrant sur $[k, k+1]$ :

$$
\frac{1}{(k+1)^\alpha} \leq \int_k^{k+1} \frac{dt}{t^\alpha} \leq \frac{1}{k^\alpha}.
$$

On somme la seconde inégalité pour $k$ de $1$ à $n$, et la première pour $k$ de $1$ à $n - 1$ :

$$
\int_1^{n+1} \frac{dt}{t^\alpha} \leq S_n \leq 1 + \int_1^{n} \frac{dt}{t^\alpha}. \qquad (1)
$$

### Cas $0 < \alpha \leq 1$

Le minorant de $(1)$ vaut

$$
\int_1^{n+1} \frac{dt}{t^\alpha} = \begin{cases} \ln(n+1) & \text{si } \alpha = 1, \\[1ex] \dfrac{(n+1)^{1-\alpha} - 1}{1 - \alpha} & \text{si } \alpha < 1. \end{cases}
$$

Dans les deux cas, il tend vers $+\infty$, donc $S_n \to +\infty$ : la série diverge.

### Cas $\alpha > 1$

Le majorant de $(1)$ vérifie

$$
1 + \int_1^{n} \frac{dt}{t^\alpha} = 1 + \frac{1 - n^{1-\alpha}}{\alpha - 1} \leq 1 + \frac{1}{\alpha - 1}.
$$

La suite $(S_n)$ est croissante (les termes sont positifs) et majorée : elle converge, et la série converge.

### Équivalent de $H_n$

Pour $\alpha = 1$, l'encadrement $(1)$ s'écrit

$$
\ln(n+1) \leq H_n \leq 1 + \ln n.
$$

On divise par $\ln n$, pour $n \geq 2$. Comme $\ln(n+1) = \ln n + \ln\left( 1 + \frac{1}{n} \right)$, les deux bornes tendent vers $1$. Donc $H_n \sim \ln n$.

## Remarques

- **Sans intégrale.** La divergence de la série harmonique se voit aussi en groupant les termes : $H_{2n} - H_n = \sum_{k=n+1}^{2n} \frac{1}{k} \geq n \times \frac{1}{2n} = \frac{1}{2}$. Si $(H_n)$ convergeait vers $H$, on aurait $H_{2n} - H_n \to H - H = 0$, ce qui est impossible.
- **Constante d'Euler.** La suite $a_n = H_n - \ln n$ est décroissante, car $a_{n+1} - a_n = \frac{1}{n+1} - \ln\left( 1 + \frac{1}{n} \right) \leq 0$ (on utilise $\ln(1 + x) \geq \frac{x}{1 + x}$ pour $x > -1$), et positive d'après $(1)$. Elle converge donc vers un réel $\gamma \approx 0{,}5772$, et $H_n = \ln n + \gamma + o(1)$.
- **Reste.** Pour $\alpha > 1$, le même encadrement appliqué aux restes donne $\sum_{k=n+1}^{+\infty} \frac{1}{k^\alpha} \sim \frac{1}{(\alpha - 1) n^{\alpha - 1}}$.
- **Usage.** Les séries de Riemann servent d'étalon : on compare une série positive à $\sum \frac{1}{n^\alpha}$ par équivalent ou par domination. Par exemple, $\sum \frac{1}{n^2 + n}$ converge et $\sum \frac{1}{\sqrt{n}}$ diverge. La valeur exacte de $\sum \frac{1}{n^2}$ fait l'objet du [problème de Bâle](/demonstrations/probleme-de-bale).
