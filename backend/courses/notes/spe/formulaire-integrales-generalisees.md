---
titre: Intégrales généralisées : intégrales de référence et critères
programmes: MP, MPI, PSI, PC, PT, L1, L2
ordre: 15
notion: integrales-generalisees
---

## Cadre et notations

Soit $f$ continue par morceaux sur $[a, b[$, avec $b \in \R \cup \{+\infty\}$. L'intégrale $\int_a^b f$ **converge** si $x \mapsto \int_a^x f$ a une limite finie quand $x \to b$. Sur $]a, b[$, on coupe en un point intermédiaire et on demande la convergence des deux morceaux. $f$ est **intégrable** si $\int_a^b |f|$ converge ; l'intégrabilité entraîne la convergence. Le cours : [Intégration sur un intervalle quelconque](/rappels/integrales-generalisees).

## Intégrales de référence

$$
\int_1^{+\infty} \frac{\mathrm{d}t}{t^\alpha} \text{ converge} \iff \alpha > 1, \qquad \int_0^1 \frac{\mathrm{d}t}{t^\alpha} \text{ converge} \iff \alpha < 1 \quad \text{(Riemann)},
$$

$$
\int_0^{+\infty} e^{-\lambda t} \, \mathrm{d}t = \frac{1}{\lambda} \quad (\lambda > 0), \qquad \int_0^1 \ln t \, \mathrm{d}t = -1, \qquad \int_a^b \frac{\mathrm{d}t}{(t - a)^\alpha} \text{ converge} \iff \alpha < 1.
$$

**Bertrand** : $\displaystyle \int_2^{+\infty} \frac{\mathrm{d}t}{t^\alpha (\ln t)^\beta}$ converge si et seulement si $\alpha > 1$, ou $\alpha = 1$ et $\beta > 1$.

Valeurs classiques :

$$
\int_0^{+\infty} e^{-t^2} \, \mathrm{d}t = \frac{\sqrt{\pi}}{2}, \qquad \int_{-\infty}^{+\infty} \frac{\mathrm{d}t}{1 + t^2} = \pi, \qquad \int_0^{+\infty} \frac{\sin t}{t} \, \mathrm{d}t = \frac{\pi}{2}, \qquad \Gamma(x) = \int_0^{+\infty} t^{x-1} e^{-t} \, \mathrm{d}t \quad (x > 0),
$$

avec $\Gamma(x + 1) = x \Gamma(x)$, $\Gamma(n + 1) = n!$ et $\Gamma\left(\dfrac{1}{2}\right) = \sqrt{\pi}$.

## Fonctions positives

Soit $f, g$ continues par morceaux et **positives** sur $[a, b[$.

- **Comparaison** : si $f \leq g$ et $\int_a^b g$ converge, alors $\int_a^b f$ converge.
- **Domination** : si $f = O(g)$ ou $f = o(g)$ au voisinage de $b$ et $\int_a^b g$ converge, alors $\int_a^b f$ converge.
- **Équivalents** : si $f \sim g$ au voisinage de $b$, les intégrales sont de même nature.
- **Règle $t^\alpha f(t)$** en $+\infty$ : si $t^\alpha f(t) \to 0$ avec $\alpha > 1$, l'intégrale converge ; si $t f(t) \to \ell > 0$, elle diverge. En $0^+$ : si $t^\alpha f(t) \to 0$ avec $\alpha < 1$, l'intégrale converge.

Exemples : $\displaystyle \int_0^{+\infty} \frac{\mathrm{d}t}{\sqrt{t}(1 + t)}$ converge (en $0$, $\sim t^{-1/2}$ ; en $+\infty$, $\sim t^{-3/2}$) ; $\displaystyle \int_0^{+\infty} t^n e^{-t} \, \mathrm{d}t$ converge, car $t^2 \cdot t^n e^{-t} \to 0$.

## Fonctions de signe quelconque

- Si $f$ est **intégrable**, $\int_a^b f$ converge et $\left| \int_a^b f \right| \leq \int_a^b |f|$.
- Une intégrale peut converger sans que $f$ soit intégrable : $\displaystyle \int_1^{+\infty} \frac{\sin t}{t} \, \mathrm{d}t$ converge (par une intégration par parties, qui la ramène à $\int_1^{+\infty} \frac{\cos t}{t^2} \, \mathrm{d}t$), mais $\displaystyle \int_1^{+\infty} \frac{|\sin t|}{t} \, \mathrm{d}t$ diverge, puisque $|\sin t| \geq \sin^2 t = \dfrac{1 - \cos 2t}{2}$.

## Calculs

- **Intégration par parties** : on la fait sur un segment $[a, x]$, puis on passe à la limite ; si le crochet a une limite finie, les deux intégrales sont de même nature.
- **Changement de variable** : si $\varphi : ]\alpha, \beta[ \to ]a, b[$ est une bijection $\mathcal{C}^1$ strictement monotone, $\int_a^b f(t) \, \mathrm{d}t$ et $\int_\alpha^\beta f(\varphi(u)) |\varphi'(u)| \, \mathrm{d}u$ sont de même nature et égales en cas de convergence.
- **Lien avec les séries** : pour $f$ positive décroissante, $\sum f(n)$ et $\int_1^{+\infty} f$ sont de même nature.
- **Faux problème** : si $f$ a une limite finie en $b \in \R$, l'intégrale converge.

## Pièges fréquents

- Pour une intégrale sur $]0, +\infty[$, il y a **deux** bornes à étudier : $\displaystyle \int_0^{+\infty} \frac{\mathrm{d}t}{t^\alpha}$ diverge pour tout $\alpha$.
- On n'écrit pas $\int_a^b (f + g) = \int_a^b f + \int_a^b g$ avant d'avoir vérifié que les deux intégrales de droite convergent.
- Les équivalents et les $O$ ne s'utilisent que pour des fonctions de **signe constant** au voisinage de la borne.
- La convergence de $\int_1^{+\infty} f$ n'entraîne pas $f(t) \to 0$ : une fonction faite de pics de plus en plus étroits, de hauteur $1$, peut avoir une intégrale convergente.
