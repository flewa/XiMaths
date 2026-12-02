---
titre: Développements limités usuels
programmes: MPSI, MP2I, PCSI, PTSI, BCPST1, L1
ordre: 27
notion: developpements-limites
---

## Cadre et notations

Une fonction $f$ admet un **développement limité à l'ordre $n$ en $0$** s'il existe des réels $a_0, \dots, a_n$ tels que $f(x) = a_0 + a_1 x + \dots + a_n x^n + o(x^n)$ quand $x \to 0$. Il est unique. Si $f$ est de classe $\mathcal{C}^n$ au voisinage de $0$, la formule de Taylor-Young le donne : $a_k = \dfrac{f^{(k)}(0)}{k!}$.

Tous les développements ci-dessous sont **en $0$**. Le cours : [Analyse asymptotique](/rappels/developpements-limites) ; les équivalents qui s'en déduisent : [Limites et équivalents usuels](/rappels/limites-equivalents-usuels).

## Exponentielle et fonctions hyperboliques

$$
e^x = \sum_{k=0}^{n} \frac{x^k}{k!} + o(x^n), \qquad e^x = 1 + x + \frac{x^2}{2} + \frac{x^3}{6} + o(x^3),
$$

$$
\operatorname{ch} x = \sum_{k=0}^{n} \frac{x^{2k}}{(2k)!} + o\left(x^{2n+1}\right), \qquad \operatorname{sh} x = \sum_{k=0}^{n} \frac{x^{2k+1}}{(2k+1)!} + o\left(x^{2n+2}\right).
$$

## Fonctions trigonométriques

$$
\cos x = \sum_{k=0}^{n} \frac{(-1)^k x^{2k}}{(2k)!} + o\left(x^{2n+1}\right), \qquad \cos x = 1 - \frac{x^2}{2} + \frac{x^4}{24} + o(x^5),
$$

$$
\sin x = \sum_{k=0}^{n} \frac{(-1)^k x^{2k+1}}{(2k+1)!} + o\left(x^{2n+2}\right), \qquad \sin x = x - \frac{x^3}{6} + \frac{x^5}{120} + o(x^6),
$$

$$
\tan x = x + \frac{x^3}{3} + \frac{2x^5}{15} + o(x^6), \qquad \operatorname{th} x = x - \frac{x^3}{3} + \frac{2x^5}{15} + o(x^6).
$$

La parité donne un ordre de plus : le développement d'une fonction paire n'a que des puissances paires, celui d'une fonction impaire que des puissances impaires.

## Logarithme et puissances

$$
\frac{1}{1 - x} = \sum_{k=0}^{n} x^k + o(x^n), \qquad \frac{1}{1 + x} = \sum_{k=0}^{n} (-1)^k x^k + o(x^n),
$$

$$
\ln(1 + x) = \sum_{k=1}^{n} \frac{(-1)^{k+1} x^k}{k} + o(x^n), \qquad \ln(1 + x) = x - \frac{x^2}{2} + \frac{x^3}{3} + o(x^3), \qquad \ln(1 - x) = -\sum_{k=1}^{n} \frac{x^k}{k} + o(x^n).
$$

Pour $\alpha \in \R$, avec $\dbinom{\alpha}{k} = \dfrac{\alpha(\alpha - 1) \cdots (\alpha - k + 1)}{k!}$ :

$$
(1 + x)^\alpha = \sum_{k=0}^{n} \binom{\alpha}{k} x^k + o(x^n), \qquad (1 + x)^\alpha = 1 + \alpha x + \frac{\alpha(\alpha - 1)}{2} x^2 + o(x^2).
$$

$$
\sqrt{1 + x} = 1 + \frac{x}{2} - \frac{x^2}{8} + \frac{x^3}{16} + o(x^3), \qquad \frac{1}{\sqrt{1 + x}} = 1 - \frac{x}{2} + \frac{3x^2}{8} - \frac{5x^3}{16} + o(x^3).
$$

## Fonctions réciproques

On intègre le développement de la dérivée, en ajoutant la valeur en $0$ :

$$
\arctan x = \sum_{k=0}^{n} \frac{(-1)^k x^{2k+1}}{2k + 1} + o\left(x^{2n+2}\right), \qquad \arctan x = x - \frac{x^3}{3} + \frac{x^5}{5} + o(x^6),
$$

$$
\arcsin x = x + \frac{x^3}{6} + \frac{3x^5}{40} + o(x^6), \qquad \arccos x = \frac{\pi}{2} - x - \frac{x^3}{6} + o(x^4).
$$

## Opérations

- **Somme et produit.** On développe chaque facteur au même ordre et on tronque le produit, en ne gardant que les termes de degré au plus $n$.
- **Composition.** Si $u(x) \to 0$, on remplace $u$ dans le développement de $g(u)$ ; comme $u = O(x)$ en général, un développement de $g$ à l'ordre $n$ suffit.
- **Quotient.** On écrit $\dfrac{1}{1 + u}$ avec $u \to 0$ et on utilise $\dfrac{1}{1 + u} = 1 - u + u^2 - \dots$
- **Primitive.** Si $f'(x) = \sum_{k=0}^{n} a_k x^k + o(x^n)$, alors $f(x) = f(0) + \sum_{k=0}^{n} \dfrac{a_k x^{k+1}}{k + 1} + o(x^{n+1})$. On ne dérive pas un développement sans savoir que la dérivée en a un.
- **En un point $a \neq 0$** : on pose $x = a + h$ et on développe en $h \to 0$. **En $+\infty$** : on pose $x = \dfrac{1}{h}$.

Exemple : avec $u = \sin x = x - \dfrac{x^3}{6} + o(x^3)$ et $e^u = 1 + u + \dfrac{u^2}{2} + \dfrac{u^3}{6} + o(u^3)$, on obtient $e^{\sin x} = 1 + x + \dfrac{x^2}{2} + o(x^3)$ : les deux termes en $x^3$ se compensent.

## Règles de calcul sur les $o$

$o(x^n) + o(x^n) = o(x^n)$, $\lambda \, o(x^n) = o(x^n)$, $x^p \, o(x^n) = o(x^{n+p})$, $o(x^p) \, o(x^n) = o(x^{n+p})$, et $o(x^n) = o(x^m)$ si $m \leq n$. En revanche, $o(x^n) - o(x^n)$ n'est pas nul : c'est encore un $o(x^n)$.

## Pièges fréquents

- On ne compose que si la fonction intérieure tend vers $0$ : pour $e^{\cos x}$, on écrit $e^{\cos x} = e \cdot e^{\cos x - 1}$.
- Dans un quotient ou une différence, des termes s'annulent : il faut développer chaque morceau assez loin pour garder l'ordre voulu à la fin.
- $\ln(1 + x)$ commence à $k = 1$, sans terme constant ; $\arccos$ a un terme constant $\dfrac{\pi}{2}$.
- Un développement à l'ordre $n$ ne dit rien des termes d'ordre supérieur : $x^2 \sin \dfrac{1}{x}$ a un développement à l'ordre $1$ en $0$, mais sa dérivée n'a pas de limite en $0$.
