CORRIGES = {
    "L'adhérence d'un sous-espace vectoriel ; un hyperplan est fermé ou dense": r"""
**1.** On a $0 \in F \subset \overline{F}$. Soient $x, y \in \overline{F}$ et $\lambda$ un scalaire. Il existe des suites $(x_n)$ et $(y_n)$ d'éléments de $F$ qui convergent vers $x$ et $y$. Pour tout $n$, $x_n + \lambda y_n \in F$, et

$$x_n + \lambda y_n \xrightarrow[n \to +\infty]{} x + \lambda y.$$

Donc $x + \lambda y \in \overline{F}$ : c'est un sous-espace vectoriel de $E$.

**2.** Montrons d'abord que les seuls sous-espaces de $E$ qui contiennent l'hyperplan $F$ sont $F$ et $E$. Soit $G$ un sous-espace qui contient $F$, avec $G \neq F$, et soit $a \in G \setminus F$. Comme $F$ est un hyperplan et $a \notin F$, on a $E = F \oplus \operatorname{Vect}(a) \subset G$, donc $G = E$.

D'après la question 1, $\overline{F}$ est un sous-espace qui contient $F$. Deux cas sont possibles :

- $\overline{F} = F$, et $F$ est fermé ;
- $\overline{F} = E$, et $F$ est dense dans $E$.

**3.** On prend $E = \R[X]$ avec la norme $\|P\| = \displaystyle\sup_{x \in [0, 1]} |P(x)|$, et

$$F = \{P \in E : P(2) = 0\}.$$

C'est le noyau de la forme linéaire non nulle $P \mapsto P(2)$, donc un hyperplan. On pose $P_n = 1 - \left(\dfrac{X}{2}\right)^n$ pour $n \geq 1$. Alors $P_n(2) = 0$, donc $P_n \in F$, et

$$\|P_n - 1\| = \sup_{x \in [0, 1]} \left(\frac{x}{2}\right)^n = \frac{1}{2^n} \to 0.$$

Le polynôme constant $1$ est donc dans $\overline{F}$, mais pas dans $F$ : $F$ n'est pas fermé. D'après la question 2, il est dense.
""",
    "Théorème de Riesz : la boule unité n'est compacte qu'en dimension finie": r"""
**1.** Soit $a \in E \setminus F$. Comme $F$ est fermé, $\delta = d(a, F)$ est strictement positif. Comme $2\delta > \delta$, il existe $b \in F$ tel que $\delta \leq \|a - b\| \leq 2\delta$. On pose

$$u = \frac{a - b}{\|a - b\|}, \qquad \text{de norme } 1.$$

Soit $x \in F$. Le vecteur $b + \|a - b\|\, x$ appartient à $F$, donc

$$\|u - x\| = \frac{\big\|a - \big(b + \|a - b\|\, x\big)\big\|}{\|a - b\|} \geq \frac{\delta}{2\delta} = \frac{1}{2}.$$

En prenant la borne inférieure sur $x \in F$, $d(u, F) \geq \dfrac{1}{2}$.

**2.** On construit la suite par récurrence. On choisit $u_0$ de norme $1$. Si $u_0, \dots, u_n$ sont construits, on pose $F_n = \operatorname{Vect}(u_0, \dots, u_n)$. Ce sous-espace est de dimension finie, donc fermé, et il est distinct de $E$, qui est de dimension infinie. La question 1 donne $u_{n+1}$ de norme $1$ tel que $d(u_{n+1}, F_n) \geq \dfrac{1}{2}$.

Si $m < n$, alors $u_m \in F_{n-1}$ et $\|u_n - u_m\| \geq d(u_n, F_{n-1}) \geq \dfrac{1}{2}$.

**3.** *Si $E$ est de dimension finie,* la boule unité fermée est fermée et bornée, donc compacte.

*Si $E$ est de dimension infinie,* on prend la suite $(u_n)$ de la question 2, qui est dans la boule unité. Deux termes distincts d'une suite extraite sont toujours à distance au moins $\dfrac{1}{2}$ : aucune suite extraite n'est de Cauchy, donc aucune ne converge. La boule unité fermée n'est pas compacte.
""",
    "Théorème de Banach-Steinhaus par le théorème de Baire": r"""
**1.** Pour $i \in I$, l'application $x \mapsto \|T_i(x)\|$ est continue sur $E$. L'ensemble

$$A_n = \bigcap_{i \in I} \{x \in E : \|T_i(x)\| \leq n\}$$

est donc une intersection de fermés : il est fermé.

Soit $x \in E$. Par hypothèse, $\sup_i \|T_i(x)\|$ est fini : il est majoré par un entier $n$, et $x \in A_n$. Ainsi $E = \displaystyle\bigcup_{n \in \N} A_n$.

L'espace $E$ est complet et non vide. D'après le théorème de Baire, une réunion dénombrable de fermés d'intérieur vide est d'intérieur vide. Comme la réunion des $A_n$ est $E$, l'un d'eux, noté $A_N$, est d'intérieur non vide.

**2.** Il existe $a \in E$ et $r > 0$ tels que la boule fermée de centre $a$ et de rayon $r$ soit incluse dans $A_N$.

Soit $x \in E$ avec $\|x\| \leq 1$. Les vecteurs $a$ et $a + rx$ sont dans $A_N$. Pour tout $i \in I$,

$$r \|T_i(x)\| = \|T_i(a + rx) - T_i(a)\| \leq \|T_i(a + rx)\| + \|T_i(a)\| \leq 2N.$$

Donc $\|T_i\| \leq \dfrac{2N}{r}$ pour tout $i$, et $\displaystyle\sup_{i \in I} \|T_i\| \leq \frac{2N}{r} < +\infty$.

**3.** *Linéarité.* Pour $x, y \in E$ et $\lambda$ scalaire, on passe à la limite dans $T_n(x + \lambda y) = T_n(x) + \lambda T_n(y)$ : on obtient $T(x + \lambda y) = T(x) + \lambda T(y)$.

*Continuité.* Pour tout $x \in E$, la suite $(T_n(x))$ converge, donc elle est bornée. La question 2 s'applique : $M = \displaystyle\sup_n \|T_n\|$ est fini. Alors, pour tous $x \in E$ et $n \in \N$,

$$\|T_n(x)\| \leq M \|x\|,$$

et, en faisant tendre $n$ vers l'infini, $\|T(x)\| \leq M\|x\|$. L'application linéaire $T$ est donc continue.
""",
    "Un nombre premier congru à 1 modulo 4 est somme de deux carrés": r"""
**1.** On pose $m = \dfrac{p-1}{2}$, qui est un entier pair car $p \equiv 1 \pmod 4$. On regroupe les facteurs de $(p-1)!$ en deux moitiés :

$$(p-1)! = \prod_{k=1}^{m} k \cdot \prod_{k=1}^{m} (p - k) \equiv m! \cdot (-1)^m\, m! = a^2 \pmod p.$$

D'après le théorème de Wilson, $a^2 \equiv -1 \pmod p$.

**2.** On pose $s = \lfloor \sqrt{p} \rfloor$. Il y a $(s+1)^2$ couples $(x, y)$, et $s + 1 > \sqrt{p}$, donc $(s+1)^2 > p$. Comme il n'y a que $p$ classes modulo $p$, le principe des tiroirs donne deux couples distincts $(x, y)$ et $(x', y')$ tels que $x - ay \equiv x' - ay' \pmod p$.

**3.** On pose $u = x - x'$ et $v = y - y'$. Alors $u \equiv av \pmod p$, donc

$$u^2 + v^2 \equiv (a^2 + 1) v^2 \equiv 0 \pmod p.$$

Les couples sont distincts, donc $u^2 + v^2 > 0$. De plus $|u| \leq s$ et $|v| \leq s$. Comme $p$ est premier, ce n'est pas un carré, et $s < \sqrt{p}$. Ainsi

$$0 < u^2 + v^2 \leq 2s^2 < 2p.$$

Le seul multiple de $p$ strictement compris entre $0$ et $2p$ est $p$ : donc $u^2 + v^2 = p$.

**4.** Non. Modulo $4$, un carré est congru à $0$ ou à $1$. Une somme de deux carrés est donc congrue à $0$, $1$ ou $2$, jamais à $3$.
""",
    "Distance entre deux droites non coplanaires de l'espace": r"""
**1.** On calcule $\overrightarrow{AB} = (-1, 1, 1)$ et

$$\vec{u} \wedge \vec{v} = (1, 1, 0) \wedge (0, 1, 1) = (1, -1, 1).$$

Alors $\det(\overrightarrow{AB}, \vec{u}, \vec{v}) = \overrightarrow{AB} \cdot (\vec{u} \wedge \vec{v}) = -1 - 1 + 1 = -1$. Ce déterminant n'est pas nul : les droites ne sont pas coplanaires.

**2.** On écrit $H_1 = (1 + s,\, s,\, 0)$ et $H_2 = (0,\, 1 + t,\, 1 + t)$, avec $s, t \in \R$. Alors

$$\overrightarrow{H_1 H_2} = (-1 - s,\ 1 + t - s,\ 1 + t).$$

Les conditions d'orthogonalité donnent

$$\overrightarrow{H_1 H_2} \cdot \vec{u} = t - 2s = 0 \qquad \text{et} \qquad \overrightarrow{H_1 H_2} \cdot \vec{v} = 2 + 2t - s = 0.$$

On remplace $t$ par $2s$ : $2 + 3s = 0$, d'où $s = -\dfrac{2}{3}$ et $t = -\dfrac{4}{3}$. Les points cherchés sont

$$H_1 = \left(\frac{1}{3}, -\frac{2}{3}, 0\right), \qquad H_2 = \left(0, -\frac{1}{3}, -\frac{1}{3}\right).$$

**3.** On trouve $\overrightarrow{H_1 H_2} = \left(-\dfrac{1}{3}, \dfrac{1}{3}, -\dfrac{1}{3}\right)$, de norme $\dfrac{\sqrt{3}}{3}$.

C'est bien la plus petite distance. Si $M_1 \in D_1$ et $M_2 \in D_2$, le vecteur $\overrightarrow{M_1 M_2} = \overrightarrow{M_1 H_1} + \overrightarrow{H_1 H_2} + \overrightarrow{H_2 M_2}$ est la somme de $\overrightarrow{H_1 H_2}$ et d'un vecteur $\vec{w}$ du plan engendré par $\vec{u}$ et $\vec{v}$, qui lui est orthogonal. Le théorème de Pythagore donne

$$M_1 M_2^2 = H_1 H_2^2 + \|\vec{w}\|^2 \geq H_1 H_2^2.$$

La distance entre $D_1$ et $D_2$ est donc $\dfrac{\sqrt{3}}{3}$.
""",
}
