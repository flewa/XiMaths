---
titre: Intégrale de Gauss
programmes: MP, MPI, PSI, L2
statut: hors-programme
ordre: 38
notion: integrales-a-parametre
---

## Énoncé

> **Théorème.** L'intégrale de Gauss converge et
>
> $$
> \int_0^{+\infty} e^{-t^2} \, dt = \frac{\sqrt{\pi}}{2}, \qquad \text{donc} \qquad \int_{-\infty}^{+\infty} e^{-t^2} \, dt = \sqrt{\pi}.
> $$

La fonction $t \mapsto e^{-t^2}$ n'a pas de primitive qui s'exprime avec les fonctions usuelles : on calcule l'intégrale sans primitive. On donne ici la preuve par une intégrale à paramètre sur un segment.

## Idée

On introduit deux fonctions de $x$ : le carré de l'intégrale partielle $\int_0^x e^{-t^2} \, dt$, et une intégrale à paramètre sur $[0, 1]$ bien choisie. Leurs dérivées sont opposées, donc leur somme est constante. La seconde tend vers $0$ en $+\infty$, ce qui donne la limite de la première.

## Démonstration

Pour $x \in \R$, on pose

$$
G(x) = \left( \int_0^x e^{-t^2} \, dt \right)^2, \qquad F(x) = \int_0^1 \frac{e^{-x^2 (1 + t^2)}}{1 + t^2} \, dt.
$$

### Étape 1 : dérivée de $G$

La fonction $t \mapsto e^{-t^2}$ est continue, donc $x \mapsto \int_0^x e^{-t^2} \, dt$ est de classe $\mathcal{C}^1$, de dérivée $x \mapsto e^{-x^2}$. Ainsi

$$
G'(x) = 2 e^{-x^2} \int_0^x e^{-t^2} \, dt.
$$

### Étape 2 : dérivée de $F$

Soit $h(x, t) = \dfrac{e^{-x^2 (1 + t^2)}}{1 + t^2}$.

- $h$ et $\dfrac{\partial h}{\partial x}(x, t) = -2x \, e^{-x^2 (1 + t^2)}$ sont continues sur $\R \times [0, 1]$.
- Domination : pour $|x| \leq a$, $\left| \dfrac{\partial h}{\partial x}(x, t) \right| \leq 2a$, fonction intégrable sur le segment $[0, 1]$.

Par le théorème de dérivation sous le signe intégrale, $F$ est de classe $\mathcal{C}^1$ sur $\R$, et

$$
F'(x) = -2x \, e^{-x^2} \int_0^1 e^{-x^2 t^2} \, dt.
$$

**Lien avec $G'$.** Pour $x > 0$, le changement de variable $u = xt$ donne

$$
x \int_0^1 e^{-x^2 t^2} \, dt = \int_0^x e^{-u^2} \, du, \qquad \text{donc} \qquad F'(x) = -2 e^{-x^2} \int_0^x e^{-u^2} \, du = -G'(x).
$$

Pour $x = 0$, $F'(0) = 0 = G'(0)$.

### Étape 3 : la somme est constante

$(F + G)' = 0$ sur l'intervalle $[0, +\infty[$, donc $F + G$ y est constante :

$$
\forall x \geq 0, \quad F(x) + G(x) = F(0) + G(0) = \int_0^1 \frac{dt}{1 + t^2} + 0 = \arctan 1 = \frac{\pi}{4}.
$$

### Étape 4 : passage à la limite

Pour $x \geq 0$ et $t \in [0, 1]$, $0 \leq h(x, t) \leq \dfrac{e^{-x^2}}{1 + t^2}$, donc

$$
0 \leq F(x) \leq \frac{\pi}{4} e^{-x^2} \xrightarrow[x \to +\infty]{} 0, \qquad \text{d'où} \qquad G(x) \xrightarrow[x \to +\infty]{} \frac{\pi}{4}.
$$

La fonction $x \mapsto \int_0^x e^{-t^2} \, dt$ est positive et croissante sur $[0, +\infty[$, et son carré $G$ tend vers $\frac{\pi}{4}$ : elle tend donc vers $\sqrt{\frac{\pi}{4}} = \frac{\sqrt{\pi}}{2}$.

L'intégrale converge et vaut $\frac{\sqrt{\pi}}{2}$. Par parité de $t \mapsto e^{-t^2}$, l'intégrale sur $\R$ vaut $\sqrt{\pi}$.

## Remarques

- **Avec une intégrale double.** La preuve la plus connue passe en coordonnées polaires : $\left( \int_\R e^{-x^2} \, dx \right)^2 = \iint_{\R^2} e^{-(x^2 + y^2)} \, dx \, dy = \int_0^{2\pi} \int_0^{+\infty} e^{-r^2} r \, dr \, d\theta = \pi$. Elle demande le théorème de Fubini et le changement de variables en dimension $2$, qui ne sont pas au programme de MP.
- **Loi normale.** Par le changement de variable $t = \frac{x - m}{\sigma \sqrt{2}}$, on obtient $\int_{-\infty}^{+\infty} \frac{1}{\sigma \sqrt{2\pi}} e^{-\frac{(x - m)^2}{2\sigma^2}} \, dx = 1$ : c'est ce qui fait de cette fonction une densité de probabilité.
- **Fonction Gamma.** Le changement de variable $x = t^2$ donne $\Gamma\left( \frac{1}{2} \right) = \int_0^{+\infty} x^{-1/2} e^{-x} \, dx = 2 \int_0^{+\infty} e^{-t^2} \, dt = \sqrt{\pi}$.
- **Lien avec Stirling.** Les intégrales de Wallis, utilisées dans la [formule de Stirling](/demonstrations/formule-de-stirling), donnent une autre preuve, par l'encadrement $1 - t^2 \leq e^{-t^2} \leq \frac{1}{1 + t^2}$.
