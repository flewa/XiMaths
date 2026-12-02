---
titre: Lois de probabilité usuelles
programmes: MP, MPI, PSI, PC, PT, BCPST2, ECG2, L2, L3
ordre: 13
notion: variables-aleatoires-discretes
---

## Cadre et notations

$X$ est une variable aléatoire réelle, $E(X)$ son espérance et $V(X) = E(X^2) - E(X)^2$ sa variance. Pour une variable à valeurs dans $\N$, $G_X(t) = E\left(t^X\right) = \sum_{k \geq 0} P(X = k) t^k$ est sa **fonction génératrice** : $E(X) = G_X'(1)$ et $V(X) = G_X''(1) + G_X'(1) - G_X'(1)^2$ quand ces quantités existent. Dans tout le formulaire, $p \in \, ]0, 1[$, $q = 1 - p$ et $\lambda > 0$.

Le cours : [Variables aléatoires discrètes](/rappels/variables-aleatoires-discretes) et, pour les lois à densité, [Lois à densité et théorèmes limites](/rappels/probabilites-densite-convergences).

## Lois discrètes

Bernoulli $\mathcal{B}(p)$, binomiale $\mathcal{B}(n, p)$, géométrique $\mathcal{G}(p)$, Poisson $\mathcal{P}(\lambda)$ et uniforme sur $[\![1, n]\!]$ :

$$
\begin{array}{lll}
\text{loi} & X(\Omega) & P(X = k) \\[0.8ex] \hline
\mathcal{B}(p) & \{0, 1\} & P(X = 1) = p \\[1.2ex]
\mathcal{B}(n, p) & [\![0, n]\!] & \binom{n}{k} p^k q^{n-k} \\[1.2ex]
\mathcal{G}(p) & \N^* & q^{k-1} p \\[1.2ex]
\mathcal{P}(\lambda) & \N & e^{-\lambda} \frac{\lambda^k}{k!} \\[1.2ex]
\mathcal{U}([\![1, n]\!]) & [\![1, n]\!] & \frac{1}{n}
\end{array}
$$

$$
\begin{array}{lll}
\text{loi} & E(X), \ V(X) & G_X(t) \\[0.8ex] \hline
\mathcal{B}(p) & p, \ pq & q + pt \\[1.2ex]
\mathcal{B}(n, p) & np, \ npq & (q + pt)^n \\[1.2ex]
\mathcal{G}(p) & \frac{1}{p}, \ \frac{q}{p^2} & \frac{pt}{1 - qt} \\[1.2ex]
\mathcal{P}(\lambda) & \lambda, \ \lambda & e^{\lambda(t - 1)} \\[1.2ex]
\mathcal{U}([\![1, n]\!]) & \frac{n + 1}{2}, \ \frac{n^2 - 1}{12} & \frac{t(1 - t^n)}{n(1 - t)}
\end{array}
$$

- **Binomiale** : nombre de succès dans $n$ épreuves de Bernoulli indépendantes de même paramètre $p$ ; c'est une somme de $n$ variables de Bernoulli indépendantes.
- **Géométrique** : rang du premier succès dans une suite d'épreuves indépendantes. $P(X > n) = q^n$, et la loi est **sans mémoire** : $P(X > n + m \mid X > n) = P(X > m)$.
- **Poisson** : nombre d'événements rares, par exemple d'appels à un standard en une heure.

## Lois à densité

$$
\begin{array}{lll}
\text{loi} & \text{densité} & E(X), \ V(X) \\[0.8ex] \hline
\mathcal{U}([a, b]) & \frac{1}{b - a} \mathbf{1}_{[a, b]}(x) & \frac{a + b}{2}, \ \frac{(b - a)^2}{12} \\[1.2ex]
\mathcal{E}(\lambda) & \lambda e^{-\lambda x} \mathbf{1}_{x \geq 0} & \frac{1}{\lambda}, \ \frac{1}{\lambda^2} \\[1.2ex]
\mathcal{N}(m, \sigma^2) & \frac{e^{-(x - m)^2 / (2\sigma^2)}}{\sigma\sqrt{2\pi}} & m, \ \sigma^2
\end{array}
$$

Pour $X \sim \mathcal{E}(\lambda)$, $P(X > t) = e^{-\lambda t}$ pour $t \geq 0$. Pour $X \sim \mathcal{N}(m, \sigma^2)$, $\dfrac{X - m}{\sigma} \sim \mathcal{N}(0, 1)$. La loi exponentielle est la seule loi à densité **sans mémoire**. Pour $Z \sim \mathcal{N}(0, 1)$ : $P(|Z| \leq 1) \approx 0{,}683$, $P(|Z| \leq 1{,}96) \approx 0{,}95$ et $P(|Z| \leq 3) \approx 0{,}997$.

## Sommes de variables indépendantes

Si $X$ et $Y$ sont **indépendantes** :

- $X \sim \mathcal{B}(n, p)$ et $Y \sim \mathcal{B}(m, p)$ donnent $X + Y \sim \mathcal{B}(n + m, p)$ ;
- $X \sim \mathcal{P}(\lambda)$ et $Y \sim \mathcal{P}(\mu)$ donnent $X + Y \sim \mathcal{P}(\lambda + \mu)$ ;
- $X \sim \mathcal{N}(m_1, \sigma_1^2)$ et $Y \sim \mathcal{N}(m_2, \sigma_2^2)$ donnent $X + Y \sim \mathcal{N}(m_1 + m_2, \sigma_1^2 + \sigma_2^2)$ ;
- $X \sim \mathcal{G}(p)$ et $Y \sim \mathcal{G}(p')$ donnent $\min(X, Y) \sim \mathcal{G}\big(1 - (1 - p)(1 - p')\big)$ ;
- $X \sim \mathcal{E}(\lambda)$ et $Y \sim \mathcal{E}(\mu)$ donnent $\min(X, Y) \sim \mathcal{E}(\lambda + \mu)$.

Les démonstrations passent par le produit des fonctions génératrices ($G_{X+Y} = G_X G_Y$), ou par $P(\min(X, Y) > t) = P(X > t) \, P(Y > t)$.

## Approximations

- **Binomiale par Poisson** : si $n$ est grand et $p$ petit, $\mathcal{B}(n, p)$ est proche de $\mathcal{P}(np)$. En pratique : $n \geq 30$, $p \leq 0{,}1$ et $np \leq 10$.
- **Binomiale par la loi normale** : si $n$ est grand, $\dfrac{X - np}{\sqrt{npq}}$ suit presque la loi $\mathcal{N}(0, 1)$ (théorème central limite). En pratique : $np \geq 5$ et $nq \geq 5$.
- **Inégalité de Bienaymé-Tchebychev** : $P\big(|X - E(X)| \geq \varepsilon\big) \leq \dfrac{V(X)}{\varepsilon^2}$, valable pour toute loi qui a une variance.

## Pièges fréquents

- Il existe deux conventions pour la loi géométrique : sur $\N^*$ (rang du premier succès, espérance $\dfrac{1}{p}$) ou sur $\N$ (nombre d'échecs avant le premier succès, espérance $\dfrac{q}{p}$). Celle de ce formulaire est la première.
- Le paramètre de la loi exponentielle est l'inverse de sa moyenne : $\mathcal{E}(2)$ a pour espérance $\dfrac{1}{2}$.
- $\mathcal{N}(m, \sigma^2)$ s'écrit avec la **variance** : $\mathcal{N}(0, 4)$ a pour écart type $2$.
- Les formules de somme exigent l'**indépendance** : $X + X = 2X$ ne suit pas $\mathcal{P}(2\lambda)$ si $X \sim \mathcal{P}(\lambda)$, puisqu'elle ne prend que des valeurs paires.
