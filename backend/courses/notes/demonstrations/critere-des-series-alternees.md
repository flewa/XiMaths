---
titre: Critère spécial des séries alternées
programmes: MP, MPI, PSI, L1, L2
statut: au-programme
ordre: 37
notion: series-numeriques
---

## Énoncé

> **Théorème (critère spécial des séries alternées, ou critère de Leibniz).** Soit $(a_n)_{n \geq 0}$ une suite réelle **décroissante** de **limite nulle**. Alors la série $\sum (-1)^n a_n$ converge. De plus, en notant $S$ sa somme et $R_n = \sum_{k=n+1}^{+\infty} (-1)^k a_k$ son reste d'ordre $n$ :
>
> 1. $S$ est compris entre deux sommes partielles consécutives ;
> 2. $R_n$ est du signe de son premier terme $(-1)^{n+1} a_{n+1}$, et $|R_n| \leq a_{n+1}$.

Une suite décroissante de limite nulle est positive : les termes $(-1)^n a_n$ sont donc bien de signes alternés.

## Idée

Les sommes partielles font des allers-retours de plus en plus courts. Celles d'indice pair descendent, celles d'indice impair montent, et l'écart entre deux sommes consécutives tend vers $0$ : ce sont deux suites adjacentes, qui encadrent la somme.

## Démonstration

On note $S_n = \sum_{k=0}^{n} (-1)^k a_k$ les sommes partielles.

### Étape 1 : deux suites adjacentes

Pour tout $n \in \N$, comme $(a_n)$ décroît :

$$
S_{2n+2} - S_{2n} = a_{2n+2} - a_{2n+1} \leq 0, \qquad S_{2n+3} - S_{2n+1} = a_{2n+2} - a_{2n+3} \geq 0.
$$

- $(S_{2n})$ est décroissante ;
- $(S_{2n+1})$ est croissante ;
- $S_{2n+1} - S_{2n} = -a_{2n+1} \to 0$.

Les deux suites sont adjacentes : elles convergent vers une même limite $S$, et

$$
\forall n \in \N, \quad S_{2n+1} \leq S \leq S_{2n}. \qquad (1)
$$

Les suites extraites $(S_{2n})$ et $(S_{2n+1})$ ont la même limite $S$, donc $(S_n)$ converge vers $S$ : la série converge, de somme $S$.

### Étape 2 : encadrement du reste

On a $R_n = S - S_n$.

- **$n$ pair.** $(1)$ donne $S_{n+1} \leq S \leq S_n$, donc
  $$
  -a_{n+1} = S_{n+1} - S_n \leq R_n \leq 0.
  $$
- **$n$ impair.** $(1)$ donne $S_n \leq S \leq S_{n+1}$, donc
  $$
  0 \leq R_n \leq S_{n+1} - S_n = a_{n+1}.
  $$

Dans les deux cas, $R_n$ a le signe de $(-1)^{n+1}$ et $|R_n| \leq a_{n+1}$.

## Remarques

- **Exemple.** La série harmonique alternée $\sum_{n \geq 1} \frac{(-1)^{n-1}}{n}$ converge, alors que $\sum \frac{1}{n}$ diverge (voir les [séries de Riemann](/demonstrations/series-de-riemann)). Sa somme vaut $\ln 2$, et la majoration du reste dit que $\sum_{k=1}^{n} \frac{(-1)^{k-1}}{k}$ approche $\ln 2$ à $\frac{1}{n+1}$ près.
- **La décroissance est indispensable.** Pour $n \geq 2$, $u_n = \dfrac{(-1)^n}{\sqrt{n} + (-1)^n}$ est de signe alterné et tend vers $0$, mais $|u_n|$ ne décroît pas. Un développement donne $u_n = \dfrac{(-1)^n}{\sqrt{n}} - \dfrac{1}{n} + O\left( \dfrac{1}{n^{3/2}} \right)$ : somme d'une série convergente, d'une série divergente et d'une série absolument convergente, la série $\sum u_n$ diverge.
- **Usage.** Le critère montre souvent une convergence qui n'est pas absolue, comme pour $\sum \frac{(-1)^n}{\sqrt{n}}$ ou $\sum \frac{(-1)^n}{\ln n}$. Il suffit que $(a_n)$ décroisse **à partir d'un certain rang**.
