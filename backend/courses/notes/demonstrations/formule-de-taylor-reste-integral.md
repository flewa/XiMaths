---
titre: Formule de Taylor avec reste intégral et inégalité de Taylor-Lagrange
programmes: MPSI, MP2I, PCSI, PTSI, L1
statut: au-programme
ordre: 27
notion: developpements-limites
---

## Énoncé

> **Théorème (Taylor avec reste intégral).** Soit $n \in \N$, $I$ un intervalle et $f : I \to \R$ de classe $\mathcal{C}^{n+1}$. Pour tous $a, b \in I$ :
>
> $$
> f(b) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!} (b - a)^k + \int_a^b \frac{(b - t)^n}{n!} f^{(n+1)}(t) \, \mathrm{d}t.
> $$

> **Corollaire (inégalité de Taylor-Lagrange).** Si de plus $\left|f^{(n+1)}\right| \leq M$ sur le segment d'extrémités $a$ et $b$, alors
>
> $$
> \left| f(b) - \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!} (b - a)^k \right| \leq \frac{M |b - a|^{n+1}}{(n + 1)!}.
> $$

## Idée

Pour $n = 0$, la formule est le théorème fondamental de l'analyse : $f(b) = f(a) + \int_a^b f'(t) \, \mathrm{d}t$. On passe de l'ordre $n - 1$ à l'ordre $n$ par une intégration par parties sur le reste, qui en extrait un terme du polynôme de Taylor.

## Démonstration

On raisonne par récurrence sur $n$, en notant

$$
R_n = \int_a^b \frac{(b - t)^n}{n!} f^{(n+1)}(t) \, \mathrm{d}t.
$$

### Étape 1 : initialisation ($n = 0$)

Si $f$ est de classe $\mathcal{C}^1$, $f$ est une primitive de la fonction continue $f'$, donc

$$
f(b) - f(a) = \int_a^b f'(t) \, \mathrm{d}t = R_0.
$$

### Étape 2 : hérédité

Soient $n \geq 1$ et $f$ de classe $\mathcal{C}^{n+1}$. Elle est en particulier de classe $\mathcal{C}^n$, et l'hypothèse de récurrence donne

$$
f(b) = \sum_{k=0}^{n-1} \frac{f^{(k)}(a)}{k!} (b - a)^k + \int_a^b \frac{(b - t)^{n-1}}{(n - 1)!} f^{(n)}(t) \, \mathrm{d}t.
$$

On intègre par parties le reste, avec

$$
u(t) = -\frac{(b - t)^n}{n!}, \qquad u'(t) = \frac{(b - t)^{n-1}}{(n - 1)!},
$$

et $v = f^{(n)}$, de classe $\mathcal{C}^1$ :

$$
\begin{aligned}
\int_a^b \frac{(b - t)^{n-1}}{(n - 1)!} f^{(n)}(t) \, \mathrm{d}t &= \left[ -\frac{(b - t)^n}{n!} f^{(n)}(t) \right]_a^b + \int_a^b \frac{(b - t)^n}{n!} f^{(n+1)}(t) \, \mathrm{d}t \\
&= \frac{(b - a)^n}{n!} f^{(n)}(a) + R_n.
\end{aligned}
$$

En reportant, on obtient la formule à l'ordre $n$.

### Étape 3 : inégalité de Taylor-Lagrange

On suppose $a \leq b$, l'autre cas étant symétrique. Pour $t \in [a, b]$, $(b - t)^n \geq 0$, donc

$$
\lvert R_n \rvert \leq \int_a^b \frac{(b - t)^n}{n!} M \, \mathrm{d}t = M \left[ -\frac{(b - t)^{n+1}}{(n + 1)!} \right]_a^b = \frac{M (b - a)^{n+1}}{(n + 1)!}.
$$

## Remarques

- **Application : la série de l'exponentielle.** Pour $f = \exp$, $a = 0$ et $b = x$, on a $\left|f^{(n+1)}\right| \leq e^{|x|}$ entre $0$ et $x$, donc $\left| e^x - \sum_{k=0}^{n} \dfrac{x^k}{k!} \right| \leq \dfrac{e^{|x|} |x|^{n+1}}{(n + 1)!} \to 0$. Ainsi $e^x = \sum_{k=0}^{+\infty} \dfrac{x^k}{k!}$ pour tout réel $x$ ; de même pour $\cos$ et $\sin$, avec $M = 1$.
- **Taylor-Young** donne seulement $f(b) = \sum_{k \leq n} \dfrac{f^{(k)}(a)}{k!}(b - a)^k + o\big((b - a)^n\big)$ quand $b \to a$ : c'est un résultat local, qui sert aux développements limités. Taylor-Lagrange et le reste intégral sont **globaux** : ils contrôlent l'erreur pour tout $b$.
- L'hypothèse $\mathcal{C}^{n+1}$ est nécessaire pour écrire le reste intégral ; pour l'inégalité de Taylor-Lagrange, il suffit que $f$ soit $n + 1$ fois dérivable avec $f^{(n+1)}$ bornée.
- La formule vaut aussi pour une fonction à valeurs complexes ou vectorielles, contrairement à l'égalité de Taylor-Lagrange avec un point intermédiaire $c$.

Voir aussi : [Analyse asymptotique](/rappels/developpements-limites) et [Théorème de Rolle et égalité des accroissements finis](/demonstrations/theoreme-de-rolle-et-accroissements-finis).
