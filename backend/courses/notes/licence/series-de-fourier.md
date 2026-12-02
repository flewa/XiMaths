---
titre: Séries de Fourier
programmes: L2, L3
ordre: 6
notion: series-de-fourier
---

## Cadre et notations

Dans toute la fiche, $f : \R \to \C$ est $2\pi$-périodique et **continue par morceaux**. Pour une période $T$, on remplace $nt$ par $n\omega t$ avec $\omega = \dfrac{2\pi}{T}$, et $\dfrac{1}{2\pi} \int_{-\pi}^{\pi}$ par $\dfrac{1}{T} \int_{0}^{T}$.

## Coefficients de Fourier

$$
c_n(f) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(t) e^{-int} \, \mathrm{d}t \quad (n \in \Z), \qquad a_n(f) = \frac{1}{\pi} \int_{-\pi}^{\pi} f(t) \cos(nt) \, \mathrm{d}t, \qquad b_n(f) = \frac{1}{\pi} \int_{-\pi}^{\pi} f(t) \sin(nt) \, \mathrm{d}t.
$$

On passe d'une forme à l'autre par $a_n = c_n + c_{-n}$ et $b_n = i(c_n - c_{-n})$ pour $n \geq 1$, et $a_0 = 2c_0$. Les **sommes partielles** de la série de Fourier sont

$$
S_N(f)(x) = \sum_{n=-N}^{N} c_n e^{inx}, \qquad S_N(f)(x) = \frac{a_0}{2} + \sum_{n=1}^{N} (a_n \cos nx + b_n \sin nx).
$$

- Si $f$ est **paire**, $b_n = 0$ et $a_n = \dfrac{2}{\pi} \displaystyle \int_0^\pi f(t) \cos(nt) \, \mathrm{d}t$ ; si $f$ est **impaire**, $a_n = 0$ et $b_n = \dfrac{2}{\pi} \displaystyle \int_0^\pi f(t) \sin(nt) \, \mathrm{d}t$.
- Si $f$ est réelle, $c_{-n} = \overline{c_n}$, et les $a_n$, $b_n$ sont réels.
- Si $f$ est continue et de classe $\mathcal{C}^1$ par morceaux, $c_n(f') = in \, c_n(f)$ : chaque dérivation multiplie les coefficients par $in$.
- **Lemme de Riemann-Lebesgue** : $c_n(f) \to 0$ quand $|n| \to +\infty$.

## Le point de vue hilbertien

Sur l'espace des fonctions $2\pi$-périodiques continues par morceaux, on pose $\langle f, g \rangle = \dfrac{1}{2\pi} \displaystyle \int_{-\pi}^{\pi} f \, \overline{g}$. Les fonctions $e_n : t \mapsto e^{int}$, $n \in \Z$, forment une famille orthonormée, $c_n(f) = \langle f, e_n \rangle$, et $S_N(f)$ est la projection orthogonale de $f$ sur $\operatorname{Vect}(e_{-N}, \dots, e_N)$ : c'est le polynôme trigonométrique de degré $N$ le plus proche de $f$ en moyenne quadratique.

> **Théorème (Parseval).** Pour $f$ continue par morceaux, avec $\|f\|_2^2 = \dfrac{1}{2\pi} \displaystyle \int_{-\pi}^{\pi} |f(t)|^2 \, \mathrm{d}t$ :
>
> $$
> \|f\|_2^2 = \sum_{n \in \Z} |c_n|^2, \qquad \|f\|_2^2 = \frac{|a_0|^2}{4} + \frac{1}{2} \sum_{n=1}^{+\infty} \left( |a_n|^2 + |b_n|^2 \right),
> $$
>
> et $S_N(f)$ converge vers $f$ en moyenne quadratique.

L'inégalité $\sum |c_n|^2 \leq \|f\|_2^2$ (**Bessel**) est immédiate ; l'égalité demande la densité des polynômes trigonométriques.

## Convergence ponctuelle et uniforme

> **Théorème (Dirichlet).** Si $f$ est de classe $\mathcal{C}^1$ par morceaux, alors pour tout réel $x$,
>
> $$
> S_N(f)(x) \xrightarrow[N \to +\infty]{} \frac{f(x^+) + f(x^-)}{2}.
> $$
>
> En particulier, la série de Fourier converge vers $f(x)$ en tout point où $f$ est continue.

> **Théorème (convergence normale).** Si $f$ est **continue** et de classe $\mathcal{C}^1$ par morceaux, alors $\sum |c_n| < +\infty$ et la série de Fourier converge normalement vers $f$ sur $\R$.

**Fejér.** Pour $f$ seulement continue, les moyennes de Cesàro $\dfrac{1}{N} \sum_{k=0}^{N-1} S_k(f)$ convergent uniformément vers $f$. En revanche, la série de Fourier d'une fonction continue peut diverger en un point.

## Exemples classiques

- **Fonction $x$.** Pour $f$ impaire égale à $x$ sur $]{-\pi}, \pi[$ : $b_n = \dfrac{2(-1)^{n+1}}{n}$. Dirichlet en $\dfrac{\pi}{2}$ redonne $\dfrac{\pi}{4} = \sum_{k \geq 0} \dfrac{(-1)^k}{2k + 1}$, et Parseval donne $\dfrac{\pi^2}{3} = \dfrac{1}{2} \sum \dfrac{4}{n^2}$, soit $\displaystyle \sum_{n=1}^{+\infty} \frac{1}{n^2} = \frac{\pi^2}{6}$.
- **Fonction $x^2$.** Pour $f$ paire égale à $x^2$ sur $[-\pi, \pi]$ : $a_0 = \dfrac{2\pi^2}{3}$ et $a_n = \dfrac{4(-1)^n}{n^2}$. Parseval donne $\displaystyle \sum_{n=1}^{+\infty} \frac{1}{n^4} = \frac{\pi^4}{90}$.
- **Signal carré.** Pour $f$ impaire égale à $1$ sur $]0, \pi[$ : $b_n = \dfrac{4}{\pi n}$ pour $n$ impair, $0$ sinon.

## Application : l'équation de la chaleur

Pour $\dfrac{\partial u}{\partial t} = \dfrac{\partial^2 u}{\partial x^2}$ sur $[0, \pi]$ avec $u(t, 0) = u(t, \pi) = 0$ et $u(0, x) = f(x)$, on cherche $u(t, x) = \sum_{n \geq 1} \beta_n(t) \sin(nx)$. L'équation donne $\beta_n' = -n^2 \beta_n$, donc $u(t, x) = \sum_{n \geq 1} b_n e^{-n^2 t} \sin(nx)$, où les $b_n$ sont les coefficients de l'extension impaire de $f$.

## Pièges fréquents

- Le théorème de Dirichlet donne la **demi-somme** des limites à gauche et à droite : en un point de saut, la série ne converge pas vers $f(x)$.
- Une fonction continue par morceaux n'a pas forcément une série de Fourier qui converge partout ; il faut une hypothèse de régularité, comme $\mathcal{C}^1$ par morceaux.
- La convergence normale demande que $f$ soit **continue** sur $\R$ tout entier, y compris aux bords de la période : pour $x$ sur $]{-\pi}, \pi[$, prolongée par périodicité, il y a un saut en $\pi$.
- Près d'un saut, les sommes partielles dépassent la valeur de la fonction d'environ $9 \, \%$ du saut, quel que soit $N$ (phénomène de Gibbs) : la convergence n'est pas uniforme.
