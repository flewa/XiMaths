---
titre: Lemme de Cesàro
programmes: MPSI, MP2I, PCSI, L1
statut: hors-programme
ordre: 35
notion: suites-numeriques
---

## Énoncé

> **Lemme de Cesàro.** Soit $(u_n)_{n \geq 1}$ une suite réelle, et $v_n = \dfrac{u_1 + u_2 + \dots + u_n}{n}$ la moyenne de ses $n$ premiers termes.
>
> 1. Si $u_n \to \ell \in \R$, alors $v_n \to \ell$.
> 2. Si $u_n \to +\infty$, alors $v_n \to +\infty$ ; de même pour $-\infty$.

La réciproque est fausse : pour $u_n = (-1)^n$, on a $v_n \to 0$ alors que $(u_n)$ n'a pas de limite.

## Idée

On coupe la moyenne en deux. Les premiers termes, en nombre fixé, pèsent de moins en moins quand on divise par $n$. Les termes suivants sont tous proches de $\ell$, donc leur moyenne aussi.

## Démonstration

### Point 1 : limite finie

Soit $\varepsilon > 0$. Il existe $N \geq 1$ tel que

$$
\forall k > N, \quad |u_k - \ell| \leq \varepsilon.
$$

Pour $n > N$, on écrit $v_n - \ell = \dfrac{1}{n} \sum_{k=1}^{n} (u_k - \ell)$ et on sépare la somme en $k \leq N$ et $k > N$ :

$$
\begin{aligned}
\lvert v_n - \ell \rvert &\leq \frac{1}{n} \sum_{k=1}^{N} |u_k - \ell| + \frac{1}{n} \sum_{k=N+1}^{n} |u_k - \ell| \\
&\leq \frac{C}{n} + \frac{n - N}{n} \, \varepsilon \leq \frac{C}{n} + \varepsilon,
\end{aligned}
$$

où $C = \sum_{k=1}^{N} |u_k - \ell|$ ne dépend pas de $n$.

Comme $\frac{C}{n} \to 0$, il existe $N' \geq N$ tel que $\frac{C}{n} \leq \varepsilon$ pour $n > N'$. Alors

$$
\forall n > N', \quad |v_n - \ell| \leq 2\varepsilon :
$$

la suite $(v_n)$ converge vers $\ell$.

### Point 2 : limite infinie

Soit $A \in \R$. Il existe $N \geq 1$ tel que $u_k \geq A + 1$ pour tout $k > N$. Pour $n > N$ :

$$
v_n \geq \underbrace{\frac{1}{n} \sum_{k=1}^{N} u_k}_{\to \, 0} + \underbrace{\frac{n - N}{n} (A + 1)}_{\to \, A + 1}.
$$

Le minorant tend vers $A + 1 > A$ : il dépasse $A$ à partir d'un certain rang, et $v_n$ aussi. Ainsi $v_n \to +\infty$.

Le cas $-\infty$ s'en déduit en remplaçant $u$ par $-u$.

## Remarques

- **Forme utile.** Si $u_{n+1} - u_n \to \ell$, alors $\dfrac{u_n}{n} \to \ell$ : on applique le lemme à la suite des différences, dont les sommes se télescopent, $\dfrac{u_n - u_0}{n} = \dfrac{1}{n} \sum_{k=0}^{n-1} (u_{k+1} - u_k)$.
- **Application classique.** Soit $u_0 \in \, ]0, \pi[$ et $u_{n+1} = \sin u_n$. La suite est positive, décroissante à partir du rang $1$, et tend vers $0$. Le développement $\dfrac{1}{\sin^2 x} = \dfrac{1}{x^2} + \dfrac{1}{3} + o(1)$ en $0$ donne $\dfrac{1}{u_{n+1}^2} - \dfrac{1}{u_n^2} \to \dfrac{1}{3}$, donc $\dfrac{1}{n u_n^2} \to \dfrac{1}{3}$ par la forme précédente, et $u_n \sim \sqrt{\dfrac{3}{n}}$.
- **Moyennes pondérées.** Le même découpage montre que, si $u_n \to \ell$ et si $(a_n)$ est une suite de réels strictement positifs avec $\sum a_n$ divergente, alors $\dfrac{a_1 u_1 + \dots + a_n u_n}{a_1 + \dots + a_n} \to \ell$.
- **Séries.** Le lemme dit que la convergence d'une série entraîne celle de la moyenne de ses sommes partielles, vers la même somme. La sommation de Cesàro prolonge cette idée à des séries divergentes : $\sum (-1)^n$ a pour somme de Cesàro $\frac{1}{2}$.

Voir aussi : [Nombres réels et suites numériques](/rappels/suites-numeriques) et [Sommation des relations de comparaison](/demonstrations/sommation-des-relations-de-comparaison).
