CORRIGES = {
    r"Développement limité de $\arcsin x$ à l'ordre 5": r"""
**1.** Au voisinage de $0$, on a $(1 + u)^\alpha = 1 + \alpha u + \dfrac{\alpha(\alpha - 1)}{2} u^2 + o(u^2)$. Avec $\alpha = -\dfrac{1}{2}$ et $u = -x^2$, qui tend vers $0$ :

$$\frac{1}{\sqrt{1 - x^2}} = 1 + \frac{1}{2} x^2 + \frac{3}{8} x^4 + o(x^4).$$

En effet $\dfrac{\alpha(\alpha-1)}{2} = \dfrac{1}{2} \cdot \left(-\dfrac{1}{2}\right) \cdot \left(-\dfrac{3}{2}\right) = \dfrac{3}{8}$.

**2.** La fonction $\arcsin$ est dérivable sur $]-1, 1[$, et sa dérivée est $x \mapsto \dfrac{1}{\sqrt{1 - x^2}}$. Un développement limité de la dérivée s'intègre terme à terme, en ajoutant la valeur de la fonction en $0$. Comme $\arcsin 0 = 0$ :

$$\arcsin x = x + \frac{x^3}{6} + \frac{3}{40} x^5 + o(x^5).$$

**3.** Le coefficient de $x^5$ est $\dfrac{3}{40}$.

**À retenir.** On intègre un développement limité sans précaution, mais on ne le dérive pas en général : l'ordre des calculs compte.
""",
    r"$\sqrt{2} + \sqrt{3}$ est irrationnel": r"""
**1.** On a $a^2 = 2 + 2\sqrt{6} + 3 = 5 + 2\sqrt{6}$. Donc $(a^2 - 5)^2 = 24$, soit $a^4 - 10a^2 + 1 = 0$. Le polynôme

$$P = X^4 - 10X^2 + 1$$

est unitaire, de degré $4$, à coefficients entiers, et $P(a) = 0$.

**2.** Soit $Q = X^n + c_{n-1} X^{n-1} + \dots + c_1 X + c_0$ à coefficients entiers, avec $n \geq 1$, et $r = \dfrac{u}{v}$ une racine rationnelle, avec $u \in \Z$, $v \geq 1$ et $u$ et $v$ premiers entre eux. On multiplie $Q(r) = 0$ par $v^n$ :

$$u^n = -v \left(c_{n-1} u^{n-1} + c_{n-2} u^{n-2} v + \dots + c_0 v^{n-1}\right).$$

Donc $v$ divise $u^n$. Comme $v$ est premier avec $u$, il l'est avec $u^n$, et $v = 1$ : $r = u$ est un entier.

On écrit alors $c_0 = -u\left(u^{n-1} + c_{n-1} u^{n-2} + \dots + c_1\right)$ : $u$ divise $c_0$.

**3.** Si $a$ était rationnel, ce serait d'après 2 un entier qui divise $1$, donc $1$ ou $-1$. Or $P(1) = P(-1) = -8 \neq 0$. Donc $a$ est irrationnel.
""",
    r"Le polynôme dérivé d'un polynôme scindé sur $\R$ est scindé": r"""
On note $\alpha_1 < \dots < \alpha_r$ les racines réelles distinctes de $P$, et $m_1, \dots, m_r \geq 1$ leurs multiplicités. Comme $P$ est scindé sur $\R$,

$$m_1 + \dots + m_r = n.$$

On compte les racines réelles de $P'$, avec multiplicité.

**Les racines multiples de $P$.** Pour chaque $i$, $\alpha_i$ est racine de $P'$ de multiplicité $m_i - 1$ (ce n'est pas une racine si $m_i = 1$). Cela fait au total

$$\sum_{i=1}^{r} (m_i - 1) = n - r \text{ racines.}$$

**Les racines données par le théorème de Rolle.** Pour $1 \leq i \leq r - 1$, la fonction $P$ est dérivable sur $[\alpha_i, \alpha_{i+1}]$ et s'annule aux deux bornes. Il existe donc $\beta_i \in \, ]\alpha_i, \alpha_{i+1}[$ tel que $P'(\beta_i) = 0$. Ces $r - 1$ réels sont distincts entre eux, et distincts des $\alpha_i$.

**Conclusion.** On a trouvé au moins $(n - r) + (r - 1) = n - 1$ racines réelles de $P'$, comptées avec multiplicité. Or $P'$ est de degré $n - 1$ : il n'en a pas d'autre, et il est scindé sur $\R$.
""",
    r"Raccordement des solutions de $xy' - 2y = 0$ sur $\R$": r"""
**1.** Sur $]0, +\infty[$, l'équation équivaut à $y' = \dfrac{2}{x} y$. Une primitive de $x \mapsto \dfrac{2}{x}$ est $x \mapsto 2 \ln x$, et $e^{2 \ln x} = x^2$. Les solutions sont les fonctions $x \mapsto A x^2$, avec $A \in \R$.

Sur $]-\infty, 0[$, on fait de même avec $x \mapsto 2 \ln |x|$ : les solutions sont les fonctions $x \mapsto B x^2$, avec $B \in \R$.

**2.** *Analyse.* Soit $y$ une solution sur $\R$. D'après la question 1, il existe $A$ et $B$ tels que $y(x) = A x^2$ pour $x > 0$ et $y(x) = B x^2$ pour $x < 0$. L'équation prise en $x = 0$ donne $-2y(0) = 0$, soit $y(0) = 0$.

*Synthèse.* Soient $A, B \in \R$ et

$$y(x) = \begin{cases} A x^2 & \text{si } x \geq 0, \\ B x^2 & \text{si } x < 0. \end{cases}$$

Cette fonction est dérivable sur $\R^*$. En $0$, le taux d'accroissement $\dfrac{y(x) - y(0)}{x}$ vaut $Ax$ ou $Bx$ : il tend vers $0$, donc $y$ est dérivable en $0$ et $y'(0) = 0$. Elle vérifie l'équation pour $x \neq 0$ d'après la question 1, et en $0$ car $0 \cdot y'(0) - 2y(0) = 0$.

Les solutions sur $\R$ sont donc exactement ces fonctions, pour tous les couples $(A, B)$.

**3.** L'application qui envoie $(A, B)$ sur la solution correspondante est linéaire et bijective de $\R^2$ sur l'espace des solutions. Cet espace est donc de dimension $2$.

**Remarque.** Pour une équation $y' = a(x) y$ avec $a$ continue sur un intervalle, on trouverait la dimension $1$. Ici, le coefficient $x$ devant $y'$ s'annule en $0$, et les deux morceaux se choisissent librement.
""",
}
