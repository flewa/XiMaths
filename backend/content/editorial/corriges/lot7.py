CORRIGES = {
    r"Intégrale de $\ln(\sin t)$ sur $]0, \pi/2]$": r"""
**1.** La fonction $t \mapsto \ln(\sin t)$ est continue sur $]0, \frac{\pi}{2}]$. Pour $t \to 0^+$, on écrit

$$\ln(\sin t) = \ln t + \ln\left(\frac{\sin t}{t}\right).$$

Le second terme tend vers $0$, et $\ln$ est intégrable sur $\left]0, \frac{\pi}{2}\right]$. L'intégrale $I$ converge donc.

Le changement de variable $u = \dfrac{\pi}{2} - t$, affine donc sans danger pour la convergence, donne

$$I = \int_0^{\pi/2} \ln\left(\sin\left(\frac{\pi}{2} - u\right)\right) \mathrm{d}u = \int_0^{\pi/2} \ln(\cos u)\, \mathrm{d}u = J.$$

**2.** Pour $t \in \left]0, \frac{\pi}{2}\right[$, $\ln(\sin t) + \ln(\cos t) = \ln\left(\dfrac{\sin 2t}{2}\right) = \ln(\sin 2t) - \ln 2$. Donc

$$I + J = \int_0^{\pi/2} \ln(\sin 2t)\, \mathrm{d}t - \frac{\pi}{2} \ln 2.$$

On pose $u = 2t$ :

$$\int_0^{\pi/2} \ln(\sin 2t)\, \mathrm{d}t = \frac{1}{2} \int_0^{\pi} \ln(\sin u)\, \mathrm{d}u.$$

Comme $\sin(\pi - u) = \sin u$, les intégrales sur $\left]0, \frac{\pi}{2}\right]$ et sur $\left[\frac{\pi}{2}, \pi\right[$ sont égales : cette dernière expression vaut $\dfrac{1}{2} \cdot 2I = I$.

Ainsi $I + J = I - \dfrac{\pi}{2} \ln 2$. Avec $I = J$, on obtient

$$I = -\frac{\pi \ln 2}{2}.$$
""",
    "Polynôme caractéristique d'une matrice compagnon": r"""
**1.** On montre par récurrence sur $n \geq 2$ que

$$\Delta_n(a_0, \dots, a_{n-1}) = \det(X I_n - C) = \begin{vmatrix} X & & & a_0 \\ -1 & \ddots & & \vdots \\ & \ddots & X & a_{n-2} \\ & & -1 & X + a_{n-1} \end{vmatrix}$$

est égal à $X^n + a_{n-1} X^{n-1} + \dots + a_1 X + a_0$.

*Initialisation.* Pour $n = 2$, $X(X + a_1) + a_0 = X^2 + a_1 X + a_0$.

*Hérédité.* Soit $n \geq 3$. On développe selon la première ligne, dont les seuls coefficients non nuls sont $X$ (colonne $1$) et $a_0$ (colonne $n$).

- Le mineur associé à $X$ est $\Delta_{n-1}(a_1, \dots, a_{n-1})$.
- Le mineur associé à $a_0$ est un déterminant triangulaire supérieur d'ordre $n - 1$ dont la diagonale est formée de $-1$ : il vaut $(-1)^{n-1}$.

Donc

$$\Delta_n = X\, \Delta_{n-1}(a_1, \dots, a_{n-1}) + (-1)^{n+1} (-1)^{n-1} a_0 = X \left(X^{n-1} + a_{n-1} X^{n-2} + \dots + a_1\right) + a_0 = P.$$

**2.** Soit $\lambda$ une valeur propre de $C$. Dans $C - \lambda I_n$, on supprime la première ligne et la dernière colonne. Il reste une matrice triangulaire supérieure d'ordre $n - 1$, avec des $1$ sur la diagonale : elle est inversible. Donc

$$\operatorname{rg}(C - \lambda I_n) \geq n - 1,$$

et $\dim \ker(C - \lambda I_n) \leq 1$. Comme $\lambda$ est valeur propre, cette dimension vaut exactement $1$.

**3.** La matrice $C$ est diagonalisable si et seulement si son polynôme caractéristique est scindé sur $\K$ et si la dimension de chaque sous-espace propre est égale à la multiplicité de la valeur propre.

D'après 1, le polynôme caractéristique est $P$. D'après 2, toutes ces dimensions valent $1$. La condition s'écrit donc : $P$ est scindé, et toutes ses racines sont de multiplicité $1$.
""",
}
