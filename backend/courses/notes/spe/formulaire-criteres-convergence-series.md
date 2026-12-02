---
titre: Critères de convergence des séries numériques
programmes: MP, MPI, PSI, PC, PT, L1, L2
ordre: 14
notion: series-numeriques
---

## Cadre et notations

On étudie la série $\sum u_n$, de sommes partielles $S_n = \sum_{k=0}^{n} u_k$. Elle **converge** si $(S_n)$ a une limite finie, et **converge absolument** si $\sum |u_n|$ converge ; la convergence absolue entraîne la convergence. Le cours : [Séries numériques et familles sommables](/rappels/series-numeriques).

## Méthode : dans quel ordre essayer

1. **Divergence grossière** : si $u_n \not\to 0$, la série diverge.
2. **Terme positif** (ou de signe constant) : comparer à une série de référence, par équivalent, $O$ ou $o$.
3. **Signe quelconque** : étudier $\sum |u_n|$ ; si elle diverge, chercher une série alternée, ou un développement asymptotique $u_n = a_n + b_n$ avec $\sum a_n$ convergente par un critère et $\sum b_n$ absolument convergente.

## Séries de référence

Séries géométriques et séries de Riemann :

$$
\sum q^n \text{ converge} \iff |q| < 1, \qquad \sum_{n \geq 1} \frac{1}{n^\alpha} \text{ converge} \iff \alpha > 1.
$$

**Bertrand** : $\displaystyle \sum_{n \geq 2} \frac{1}{n^\alpha (\ln n)^\beta}$ converge si et seulement si $\alpha > 1$, ou $\alpha = 1$ et $\beta > 1$.

Sommes à connaître : $\sum_{n \geq 0} q^n = \dfrac{1}{1 - q}$, $\sum_{n \geq 0} \dfrac{x^n}{n!} = e^x$, $\sum_{n \geq 1} \dfrac{1}{n^2} = \dfrac{\pi^2}{6}$, $\sum_{n \geq 1} \dfrac{(-1)^{n+1}}{n} = \ln 2$. La série harmonique diverge : $\sum_{k=1}^{n} \dfrac{1}{k} \sim \ln n$.

## Séries à termes positifs

Soit $u_n, v_n \geq 0$ à partir d'un certain rang.

- **Comparaison** : si $u_n \leq v_n$ et $\sum v_n$ converge, alors $\sum u_n$ converge ; si $\sum u_n$ diverge, $\sum v_n$ diverge.
- **Domination** : si $u_n = O(v_n)$ ou $u_n = o(v_n)$ et $\sum v_n$ converge, alors $\sum u_n$ converge.
- **Équivalents** : si $u_n \sim v_n$, les séries $\sum u_n$ et $\sum v_n$ sont de même nature.
- **Règle de d'Alembert** : si $u_n > 0$ et $\dfrac{u_{n+1}}{u_n} \to \ell$, la série converge si $\ell < 1$ et diverge grossièrement si $\ell > 1$ ; pour $\ell = 1$, on ne peut pas conclure.
- **Règle $n^\alpha u_n$** : si $n^\alpha u_n \to 0$ avec $\alpha > 1$, la série converge ; si $n u_n \to +\infty$, elle diverge.
- **Comparaison série-intégrale** : si $f$ est continue, positive et décroissante sur $[1, +\infty[$, alors $\sum f(n)$ et $\int_1^{+\infty} f$ sont de même nature, et $\displaystyle \int_{1}^{n+1} f \leq \sum_{k=1}^{n} f(k) \leq f(1) + \int_1^n f$.

## Séries de signe quelconque

> **Critère des séries alternées.** Si $(a_n)$ est **décroissante** et tend vers $0$, la série $\sum (-1)^n a_n$ converge, sa somme $S$ est comprise entre deux sommes partielles consécutives, et le reste vérifie $|S - S_n| \leq a_{n+1}$, du signe de $(-1)^{n+1}$.

- **Transformation d'Abel** : si les sommes partielles de $\sum b_n$ sont bornées et si $(a_n)$ décroît vers $0$, alors $\sum a_n b_n$ converge. Exemple : $\sum \dfrac{\cos(n\theta)}{n}$ converge pour $\theta \notin 2\pi\Z$.
- **Développement asymptotique** : pour $u_n = \dfrac{(-1)^n}{\sqrt{n} + (-1)^n}$, on écrit $u_n = \dfrac{(-1)^n}{\sqrt{n}} - \dfrac{1}{n} + O\left(\dfrac{1}{n^{3/2}}\right)$ : somme d'une série alternée convergente, d'une série divergente et d'une série absolument convergente, donc la série **diverge**, bien que $u_n \sim \dfrac{(-1)^n}{\sqrt{n}}$.

## Restes et sommes partielles

- Si $\sum u_n$ converge, son reste $R_n = \sum_{k > n} u_k$ tend vers $0$.
- **Sommation des équivalents** pour $v_n \geq 0$ : si $u_n \sim v_n$ et $\sum v_n$ converge, alors $R_n(u) \sim R_n(v)$ ; si $\sum v_n$ diverge, alors $S_n(u) \sim S_n(v)$. Exemple : $\sum_{k > n} \dfrac{1}{k^2} \sim \dfrac{1}{n}$.
- **Télescopage** : $\sum (a_{n+1} - a_n)$ converge si et seulement si $(a_n)$ converge, et sa somme vaut $\lim a_n - a_0$.

## Pièges fréquents

- $u_n \to 0$ ne suffit pas : la série harmonique diverge.
- Les équivalents ne transmettent la nature que pour des séries **de signe constant** : l'exemple $\dfrac{(-1)^n}{\sqrt{n} + (-1)^n}$ le montre.
- Le critère des séries alternées exige la **décroissance** de $(a_n)$, pas seulement sa limite nulle.
- La règle de d'Alembert ne conclut jamais pour les séries de Riemann ($\ell = 1$) : on compare plutôt directement à $\dfrac{1}{n^\alpha}$.
