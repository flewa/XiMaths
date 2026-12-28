/**
 * Les vrai ou faux des fiches de cours, tirés de leurs « Pièges fréquents » : une affirmation,
 * sa réponse, et la raison ou le contre-exemple qui la justifie.
 *
 * Ils vivent ici, et non dans le texte des fiches : une fiche dont le texte change repasse en
 * brouillon jusqu'à ce qu'un admin la relise (backend/courses).
 */
export type Affirmation = { enonce: string; vrai: boolean; raison: string };

const V = (enonce: string, raison: string): Affirmation => ({ enonce, vrai: true, raison });
const F = (enonce: string, raison: string): Affirmation => ({ enonce, vrai: false, raison });
const t = String.raw;

export const VRAI_FAUX: Record<string, Affirmation[]> = {
  // Première année
  "applications-lineaires": [
    F(t`Dans $\R^2$, la droite $\operatorname{Vect}\big((1, 0)\big)$ a un seul supplémentaire.`, t`Toute autre droite vectorielle du plan en est un.`),
    V(t`Si $u : \R^3 \to \R^3$ est linéaire et injective, alors $u$ est surjective.`, t`D'après le théorème du rang, $\operatorname{rg} u = 3 - 0 = 3$.`),
    F(t`Si $E$ est de dimension finie et $u \in \mathcal{L}(E)$, alors $E = \operatorname{Ker} u \oplus \operatorname{Im} u$.`, t`Pour $u : (x, y) \mapsto (y, 0)$ sur $\R^2$, le noyau et l'image sont la même droite.`),
    F(t`Une application linéaire injective de $\R^2$ dans $\R^3$ est surjective.`, t`Son image est de dimension $2$ : elle ne remplit pas $\R^3$.`),
  ],
  arithmetique: [
    F(t`Si $6$ divise $ab$, alors $6$ divise $a$ ou $6$ divise $b$.`, t`$6$ divise $3 \times 4$, mais ni $3$ ni $4$.`),
    V(t`Si $7$ divise $ab$, alors $7$ divise $a$ ou $7$ divise $b$.`, t`$7$ est premier : c'est le lemme d'Euclide.`),
    V(t`Si $3a \equiv 3b \ [4]$, alors $a \equiv b \ [4]$.`, t`$4$ divise $3(a - b)$ et il est premier avec $3$ : par le lemme de Gauss, il divise $a - b$.`),
    F(t`Si $2a \equiv 2b \ [4]$, alors $a \equiv b \ [4]$.`, t`$2 \times 3 \equiv 2 \times 1 \ [4]$, mais $3 \not\equiv 1 \ [4]$.`),
    F(t`Un seul couple d'entiers $(u, v)$ vérifie $5u + 3v = 1$.`, t`$(-1, 2)$ et $(2, -3)$ conviennent, et il y en a une infinité.`),
  ],
  "calcul-algebrique": [
    F(t`Pour tout réel $x$, $\lfloor -x \rfloor = -\lfloor x \rfloor$.`, t`Pour $x = \frac{1}{2}$, le membre de gauche vaut $-1$ et celui de droite $0$.`),
    V(t`$\displaystyle\prod_{k=1}^{0} k = 1$.`, t`Un produit vide vaut $1$ par convention, et c'est pourquoi $0! = 1$.`),
    F(t`Si $\cos a = \cos b$, alors $a \equiv b \ [2\pi]$.`, t`$\cos \frac{\pi}{3} = \cos\left(-\frac{\pi}{3}\right)$ : on peut aussi avoir $a \equiv -b \ [2\pi]$.`),
    F(t`Si $x < y$, alors $ax < ay$ pour tout réel $a$.`, t`L'inégalité se renverse si $a < 0$, et devient une égalité si $a = 0$.`),
    V(t`$\displaystyle\sum_{i=1}^{n} \sum_{j=i}^{n} a_{i,j} = \sum_{j=1}^{n} \sum_{i=1}^{j} a_{i,j}$.`, t`Les deux membres parcourent les couples $(i, j)$ tels que $1 \leq i \leq j \leq n$.`),
  ],
  "calcul-integral": [
    F(t`Si $f$ et $g$ sont continues sur $\R$ et $f \leq g$, alors $\int_a^b f \leq \int_a^b g$ pour tous réels $a$ et $b$.`, t`Il faut $a \leq b$. Si $a > b$, l'inégalité se renverse.`),
    V(t`Si $f$ est continue et impaire sur $[-1, 1]$, alors $\int_{-1}^{1} f = 0$.`, t`Le changement de variable $u = -t$ montre que cette intégrale est égale à son opposée.`),
    F(t`Deux primitives de $x \mapsto \frac{1}{x}$ sur $\R^*$ diffèrent toujours d'une constante.`, t`$\R^*$ n'est pas un intervalle : l'écart peut valoir $0$ sur $]{-}\infty, 0[$ et $1$ sur $]0, +\infty[$.`),
    V(t`$\displaystyle\int_0^2 t e^{t^2}\,dt = \frac{1}{2} \int_0^4 e^u\,du$.`, t`On pose $u = t^2$ : alors $du = 2t\,dt$, et les bornes $0$ et $2$ deviennent $0$ et $4$.`),
  ],
  "calcul-matriciel": [
    F(t`Pour toutes matrices $A$ et $B$ de $\mathcal{M}_2(\R)$, $(A + B)^2 = A^2 + 2AB + B^2$.`, t`On obtient $A^2 + AB + BA + B^2$ : il faut que $A$ et $B$ commutent.`),
    F(t`Si $AB = AC$ et $A \neq 0$, alors $B = C$.`, t`Avec $A = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$, $B = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}$ et $C = 0$, on a $AB = AC = 0$.`),
    V(t`Si $A$ est inversible et $AB = AC$, alors $B = C$.`, t`On multiplie à gauche par $A^{-1}$.`),
    F(t`Les colonnes de la matrice de passage de $\mathcal{B}$ à $\mathcal{B}'$ sont les vecteurs de $\mathcal{B}$ exprimés dans $\mathcal{B}'$.`, t`C'est l'inverse : les vecteurs de la nouvelle base $\mathcal{B}'$, exprimés dans l'ancienne.`),
  ],
  denombrement: [
    F(t`Il y a $10 \times 9 \times 8$ façons de choisir $3$ personnes parmi $10$.`, t`Ce produit compte l'ordre du choix. On divise par $3!$ : il y en a $120$.`),
    V(t`Il y a $10^4$ codes secrets à quatre chiffres.`, t`Ce sont les listes de quatre chiffres, répétitions permises.`),
    F(t`Pour deux ensembles finis $A$ et $B$, $|A \cup B| = |A| + |B|$.`, t`Les éléments de $A \cap B$ sont comptés deux fois : il faut retrancher $|A \cap B|$.`),
    V(t`Un ensemble à $n$ éléments a autant de parties à $p$ éléments que de parties à $n - p$ éléments, si $0 \leq p \leq n$.`, t`Le passage au complémentaire est une bijection des unes vers les autres.`),
  ],
  derivation: [
    F(t`Si $f' \geq 0$ sur un intervalle, alors $f$ y est strictement croissante.`, t`Une fonction constante vérifie $f' \geq 0$.`),
    F(t`Si $f$ est dérivable et strictement croissante sur $\R$, alors $f'(x) > 0$ pour tout $x$.`, t`$x \mapsto x^3$ est strictement croissante, et sa dérivée s'annule en $0$.`),
    V(t`Si $f$ est dérivable sur $]0, 1[$ et y atteint son maximum en $a$, alors $f'(a) = 0$.`, t`Le point $a$ est à l'intérieur de l'intervalle, et $f$ y est dérivable.`),
    F(t`Si $f'(a) = 0$, alors $f$ a un extremum local en $a$.`, t`$x \mapsto x^3$ n'en a pas en $0$.`),
  ],
  "derivees-primitives-usuelles": [
    F(t`Sur $]0, +\infty[$, une primitive de $x \mapsto \frac{1}{x^2}$ est $x \mapsto \ln(x^2)$.`, t`Celle-ci a pour dérivée $\frac{2}{x}$. Une primitive est $x \mapsto -\frac{1}{x}$.`),
    V(t`Sur $\left]{-}\frac{\pi}{2}, \frac{\pi}{2}\right[$, une primitive de $\tan$ est $x \mapsto -\ln(\cos x)$.`, t`Sa dérivée est $-\frac{-\sin x}{\cos x} = \tan x$.`),
    F(t`$\displaystyle\int_{-1}^{1} \frac{dx}{x} = \ln|1| - \ln|{-1}| = 0$.`, t`Cette intégrale n'existe pas : on n'intègre pas $\frac{1}{x}$ à travers $0$.`),
    V(t`Sur $]0, +\infty[$, une primitive de $\ln$ est $x \mapsto x \ln x - x$.`, t`Sa dérivée est $\ln x + 1 - 1 = \ln x$.`),
  ],
  determinants: [
    F(t`Pour $A \in \mathcal{M}_3(\R)$, $\det(2A) = 2 \det A$.`, t`Chacune des trois colonnes est doublée : $\det(2A) = 8 \det A$.`),
    V(t`Ajouter à une colonne le double d'une autre colonne ne change pas le déterminant.`, t`Le déterminant est linéaire par rapport à chaque colonne, et nul quand deux colonnes sont égales.`),
    F(t`Remplacer $C_1$ par $2C_1 + C_2$ ne change pas le déterminant.`, t`Il est multiplié par $2$, le coefficient de $C_1$.`),
    F(t`Pour $A$ et $B$ de $\mathcal{M}_2(\R)$, $\det(A + B) = \det A + \det B$.`, t`Pour $A = B = I_2$, on obtient $4$ d'un côté et $2$ de l'autre.`),
    V(t`Pour $A$ et $B$ de $\mathcal{M}_n(\R)$, $\det(AB) = \det(BA)$.`, t`Les deux sont égaux à $\det A \times \det B$, même si $AB \neq BA$.`),
  ],
  "developpements-limites": [
    F(t`En $0$, $\sin x \sim x$ et $\tan x \sim x$, donc $\sin x - \tan x = o(x^3)$.`, t`On ne soustrait pas des équivalents : $\sin x - \tan x \sim -\frac{x^3}{2}$.`),
    V(t`En $0$, la différence de deux fonctions négligeables devant $x^2$ est négligeable devant $x^2$.`, t`C'est ce que veut dire $o(x^2) - o(x^2) = o(x^2)$ : cette différence n'est pas nulle en général.`),
    F(t`Le développement de $\cos$ à l'ordre $2$ suffit pour trouver la limite en $0$ de $\dfrac{\cos x - 1 + \frac{x^2}{2}}{x^4}$.`, t`Il faut aller à l'ordre $4$ : la limite est $\frac{1}{24}$.`),
    V(t`Si $f$ est définie au voisinage de $a$ et a un développement limité à l'ordre $1$ en $a$, alors $f$ est dérivable en $a$.`, t`Le coefficient de $(x - a)$ est la limite du taux d'accroissement.`),
    F(t`Si $f$ a un développement limité à l'ordre $2$ en $0$, alors $f$ est deux fois dérivable en $0$.`, t`$x \mapsto x^3 \sin\frac{1}{x}$, prolongée par $0$, est un $o(x^2)$, mais n'est pas deux fois dérivable en $0$.`),
  ],
  "equations-differentielles": [
    F(t`Pour $y'' - 3y' + 2y = e^x$, on trouve une solution particulière de la forme $x \mapsto a e^x$.`, t`$1$ est racine de $r^2 - 3r + 2$ : on cherche $x \mapsto a x e^x$.`),
    V(t`La différence de deux solutions de $y' + a(x) y = b(x)$ est solution de $y' + a(x) y = 0$.`, t`Les deux seconds membres se retranchent.`),
    F(t`La solution de $y' + y = 1$ telle que $y(0) = 2$ est $x \mapsto 2e^{-x} + 1$.`, t`Elle vaut $3$ en $0$. On règle la constante sur la solution complète : $x \mapsto e^{-x} + 1$.`),
    V(t`Les solutions réelles de $y'' + y = 0$ sont les $x \mapsto A \cos x + B \sin x$, avec $A$ et $B$ réels.`, t`Les racines de $r^2 + 1$ sont $i$ et $-i$.`),
    F(t`Les solutions sur $\R$ de $x y' = 2y$ sont les $x \mapsto C x^2$, avec $C \in \R$.`, t`La constante peut différer avant et après $0$ : $x \mapsto x|x|$ est aussi solution.`),
  ],
  "espaces-prehilbertiens": [
    F(t`$(P, Q) \mapsto P(0)Q(0) + P(1)Q(1)$ est un produit scalaire sur $\R_2[X]$.`, t`Il n'est pas défini : pour $P = X(X - 1)$, on trouve $0$ alors que $P \neq 0$.`),
    V(t`Deux vecteurs $x$ et $y$ d'un espace préhilbertien réel sont orthogonaux si et seulement si $\|x + y\|^2 = \|x\|^2 + \|y\|^2$.`, t`La différence des deux membres est $2 \langle x, y \rangle$.`),
    F(t`Dans $\R^3$, deux droites orthogonales sont supplémentaires.`, t`Leur somme est de dimension $2$ : c'est un plan.`),
    F(t`Si $(e_1, e_2)$ est une base de $F$, le projeté orthogonal de $x$ sur $F$ est $\langle x, e_1 \rangle e_1 + \langle x, e_2 \rangle e_2$.`, t`Il faut une base orthonormée. Avec $e_1 = (1, 0)$, $e_2 = (1, 1)$ et $x = (1, 0)$, on trouverait $(2, 1)$ au lieu de $x$.`),
    V(t`Une famille orthogonale de vecteurs non nuls est libre.`, t`On fait le produit scalaire d'une combinaison nulle avec chaque vecteur : tous les coefficients sont nuls.`),
  ],
  "fonctions-deux-variables": [
    F(t`Si $f$ a des dérivées partielles en $(0, 0)$, alors $f$ est continue en $(0, 0)$.`, t`$f(x, y) = \frac{xy}{x^2 + y^2}$, avec $f(0, 0) = 0$, a des dérivées partielles nulles en $(0, 0)$ mais vaut $\frac{1}{2}$ sur la droite $y = x$, sauf à l'origine.`),
    F(t`Si $(a, b)$ est un point critique de $f$, de classe $\mathcal{C}^1$ sur $\R^2$, alors $f$ a un extremum local en $(a, b)$.`, t`$(x, y) \mapsto x^2 - y^2$ a un point critique en $(0, 0)$, qui est un col.`),
    F(t`Le maximum de $(x, y) \mapsto x + y$ sur le disque $x^2 + y^2 \leq 1$ est atteint en un point critique.`, t`Le gradient $(1, 1)$ ne s'annule jamais : le maximum $\sqrt{2}$ est atteint au bord.`),
    V(t`Si $f$ est de classe $\mathcal{C}^1$ sur $\R^2$ et si son gradient est nul partout, alors $f$ est constante.`, t`Le long du segment qui joint deux points, la dérivée de $f$ est nulle.`),
  ],
  "fonctions-usuelles": [
    F(t`$\arcsin(\sin \pi) = \pi$.`, t`$\arcsin 0 = 0$ : $\arcsin$ prend ses valeurs dans $\left[ -\frac{\pi}{2}, \frac{\pi}{2} \right]$.`),
    V(t`Pour tout $x \in [-1, 1]$, $\sin(\arcsin x) = x$.`, t`$\arcsin x$ est justement un réel dont le sinus est $x$.`),
    F(t`La fonction $\arccos$ est impaire.`, t`$\arccos(1) = 0$ et $\arccos(-1) = \pi$. En fait, $\arccos(-x) = \pi - \arccos x$.`),
    V(t`Pour tout réel $x$, $\operatorname{ch} x > |\operatorname{sh} x|$.`, t`$\operatorname{ch} x > 0$ et $\operatorname{ch}^2 x = 1 + \operatorname{sh}^2 x$.`),
  ],
  "formulaire-trigonometrie": [
    F(t`Pour tous réels $a$ et $b$, $\cos(a + b) = \cos a + \cos b$.`, t`Pour $a = b = 0$, on aurait $1 = 2$.`),
    F(t`Les solutions de $\sin x = \frac{1}{2}$ sont les réels $\frac{\pi}{6} + 2k\pi$, avec $k \in \Z$.`, t`Il manque les réels $\frac{5\pi}{6} + 2k\pi$.`),
    V(t`$\arccos\left( \cos\left( -\frac{\pi}{3} \right) \right) = \frac{\pi}{3}$.`, t`$\frac{\pi}{3}$ est le réel de $[0, \pi]$ qui a le même cosinus que $-\frac{\pi}{3}$.`),
    V(t`Pour tout réel $x$, $\cos^2 x = \frac{1 + \cos 2x}{2}$.`, t`C'est la formule $\cos 2x = 2\cos^2 x - 1$, écrite dans l'autre sens.`),
  ],
  "geometrie-plan-espace": [
    F(t`Dans l'espace, $x + y = 1$ est l'équation d'une droite.`, t`C'est celle d'un plan : $z$ y est quelconque.`),
    F(t`Dans l'espace, deux droites sans point commun sont parallèles.`, t`Elles peuvent ne pas être coplanaires, comme deux arêtes bien choisies d'un cube.`),
    V(t`Dans l'espace, $\vec{u} \wedge \vec{v} = \vec{0}$ si et seulement si $\vec{u}$ et $\vec{v}$ sont colinéaires.`, t`La norme de $\vec{u} \wedge \vec{v}$ est l'aire du parallélogramme construit sur les deux vecteurs.`),
    V(t`Dans un repère orthonormé, l'origine est à la distance $2$ du plan $x + 2y + 2z = 6$.`, t`$\frac{|-6|}{\sqrt{1 + 4 + 4}} = 2$.`),
    F(t`Le produit vectoriel est associatif.`, t`Dans une base orthonormée directe, $\vec{\imath} \wedge (\vec{\imath} \wedge \vec{\jmath}) = -\vec{\jmath}$, mais $(\vec{\imath} \wedge \vec{\imath}) \wedge \vec{\jmath} = \vec{0}$.`),
  ],
  "inegalites-classiques": [
    F(t`Si $a \leq b$, alors $a^2 \leq b^2$.`, t`$-3 \leq 2$, mais $9 > 4$.`),
    V(t`Si $0 < a \leq b$, alors $\frac{1}{b} \leq \frac{1}{a}$.`, t`La fonction inverse est décroissante sur $]0, +\infty[$.`),
    F(t`Si $a \leq b$ et $c \leq d$, alors $a - c \leq b - d$.`, t`Avec $a = b = c = 0$ et $d = 1$, on aurait $0 \leq -1$.`),
    V(t`Pour tous réels $a_1, \dots, a_n$, $\left( a_1 + \dots + a_n \right)^2 \leq n \left( a_1^2 + \dots + a_n^2 \right)$.`, t`C'est l'inégalité de Cauchy-Schwarz avec la liste $(1, \dots, 1)$.`),
    F(t`Pour tout $x \geq 0$, $\sin x \geq \frac{2}{\pi} x$.`, t`C'est vrai sur $\left[ 0, \frac{\pi}{2} \right]$ seulement : en $x = \pi$, on aurait $0 \geq 2$.`),
  ],
  "limites-continuite": [
    F(t`Si $f$ est continue sur $\R^*$ avec $f(-1) < 0 < f(1)$, alors $f$ s'annule.`, t`$x \mapsto \frac{1}{x}$ ne s'annule pas. Le théorème des valeurs intermédiaires demande un intervalle.`),
    V(t`Une fonction continue sur un segment est bornée.`, t`C'est le théorème des bornes atteintes.`),
    F(t`Une fonction continue et bornée sur $]0, 1[$ atteint ses bornes.`, t`$x \mapsto x$ n'atteint ni $0$ ni $1$ sur $]0, 1[$.`),
    V(t`Un polynôme réel de degré impair a au moins une racine réelle.`, t`Ses limites en $-\infty$ et en $+\infty$ sont infinies et de signes contraires : il s'annule entre les deux.`),
  ],
  "limites-equivalents-usuels": [
    F(t`En $+\infty$, $x + 1 \sim x$, donc $e^{x+1} \sim e^x$.`, t`Le quotient des deux exponentielles est constant, égal à $e$.`),
    V(t`$x^2 + x \sim x^2$ en $+\infty$, et $x^2 + x \sim x$ en $0$.`, t`Un équivalent dépend du point où l'on se place.`),
    F(t`En $+\infty$, $\sin x \sim x$.`, t`$\frac{\sin x}{x}$ tend vers $0$. Cet équivalent n'est vrai qu'en $0$.`),
    V(t`Si $f \sim g$ en $a$, alors $f^2 \sim g^2$ en $a$.`, t`Les équivalents se multiplient, donc s'élèvent au carré.`),
  ],
  "nombres-complexes": [
    F(t`Pour tout complexe $z$, $|z|^2 = z^2$.`, t`Pour $z = i$, on a $|z|^2 = 1$ et $z^2 = -1$. La bonne formule est $|z|^2 = z \overline{z}$.`),
    V(t`Un complexe non nul a exactement deux racines carrées, opposées l'une de l'autre.`, t`Si $w^2 = z$, alors $X^2 - z = (X - w)(X + w)$.`),
    F(t`Si $e^z = e^w$, alors $z = w$.`, t`$e^{2i\pi} = e^0$. On sait seulement que $z - w$ est de la forme $2ik\pi$, avec $k \in \Z$.`),
    V(t`Un complexe $z$ est réel si et seulement si $z = \overline{z}$.`, t`$z - \overline{z} = 2i \operatorname{Im}(z)$.`),
  ],
  polynomes: [
    F(t`Un polynôme réel de degré $4$ a quatre racines réelles, comptées avec multiplicité.`, t`$X^4 + 1$ n'en a aucune. C'est vrai dans $\C$.`),
    V(t`Un polynôme de degré au plus $n$ qui s'annule en $n + 1$ points distincts est nul.`, t`Un polynôme non nul de degré $d$ a au plus $d$ racines distinctes.`),
    F(t`Pour tous polynômes $P$ et $Q$, $\deg(P + Q) = \max(\deg P, \deg Q)$.`, t`Avec $P = X$ et $Q = -X$, la somme est nulle. On a seulement $\leq$.`),
    V(t`Si $P(a) = P'(a) = 0$, alors $(X - a)^2$ divise $P$.`, t`On écrit $P = (X - a) Q$ : alors $P'(a) = Q(a)$, donc $a$ est racine de $Q$.`),
  ],
  "probabilites-univers-fini": [
    F(t`Deux événements incompatibles de probabilités non nulles sont indépendants.`, t`$P(A \cap B) = 0$, alors que $P(A) P(B) \neq 0$ : ils ne le sont jamais.`),
    V(t`$E(X + Y) = E(X) + E(Y)$, même si $X$ et $Y$ ne sont pas indépendantes.`, t`L'espérance est linéaire, sans condition.`),
    F(t`$P_A(B) = P_B(A)$.`, t`On lance un dé. Sachant qu'il est pair, on a fait $6$ avec probabilité $\frac{1}{3}$ ; sachant qu'on a fait $6$, il est pair à coup sûr.`),
    F(t`$V(X + Y) = V(X) + V(Y)$ pour toutes variables $X$ et $Y$.`, t`Si $Y = X$, le membre de gauche vaut $4V(X)$ et celui de droite $2V(X)$.`),
    V(t`Si $A$ et $B$ sont indépendants, alors $A$ et le contraire de $B$ le sont aussi.`, t`$P(A) - P(A)P(B) = P(A)\big(1 - P(B)\big)$.`),
  ],
  "raisonnement-ensembles": [
    F(t`La négation de « tous les élèves ont réussi » est « aucun élève n'a réussi ».`, t`C'est « au moins un élève n'a pas réussi ».`),
    V(t`Une implication et sa contraposée sont vraies en même temps.`, t`$P \implies Q$ et $(\text{non } Q) \implies (\text{non } P)$ sont équivalentes. Avec la réciproque, ce n'est pas le cas.`),
    F(t`L'ensemble $f^{-1}(B)$ n'a de sens que si $f$ est bijective.`, t`C'est l'ensemble des $x$ tels que $f(x) \in B$ : il existe pour toute application $f$.`),
    V(t`Pour toute application $f$, $f(A \cup B) = f(A) \cup f(B)$.`, t`Pour l'intersection, on a seulement $f(A \cap B) \subset f(A) \cap f(B)$.`),
    F(t`Si $\mathcal{P}(0)$ est vraie, et si pour tout $n$, $\mathcal{P}(n)$ et $\mathcal{P}(n + 1)$ entraînent $\mathcal{P}(n + 2)$, alors $\mathcal{P}(n)$ est vraie pour tout $n$.`, t`Il faut aussi vérifier $\mathcal{P}(1)$ : sans elle, on ne peut pas obtenir $\mathcal{P}(2)$.`),
  ],
  "sommes-usuelles": [
    F(t`La somme $\displaystyle\sum_{k=3}^{10} a_k$ a $7$ termes.`, t`Elle en a $10 - 3 + 1 = 8$.`),
    V(t`Pour tout $n \geq 1$, $\displaystyle\sum_{k=1}^{n} k^3 = \left( \sum_{k=1}^{n} k \right)^2$.`, t`Les deux membres valent $\frac{n^2(n + 1)^2}{4}$.`),
    F(t`$\left( \displaystyle\sum_{k=1}^{n} a_k \right)^2 = \sum_{k=1}^{n} a_k^2$.`, t`Avec $a_1 = a_2 = 1$, on obtient $4$ et $2$ : il manque les doubles produits.`),
    F(t`Pour tout réel $q$, $\displaystyle\sum_{k=0}^{n} q^k = \frac{1 - q^{n+1}}{1 - q}$.`, t`Pour $q = 1$, le quotient n'est pas défini, et la somme vaut $n + 1$.`),
    V(t`$\displaystyle\sum_{k=1}^{n} a_k = \sum_{j=2}^{n+1} a_{j-1}$.`, t`On a posé $j = k + 1$ : les deux bornes sont décalées aussi.`),
  ],
  "statistique-descriptive": [
    F(t`Si l'on ajoute $5$ à toutes les valeurs d'une série, son écart type augmente de $5$.`, t`La moyenne augmente de $5$, mais les écarts à la moyenne ne changent pas, ni donc l'écart type.`),
    V(t`Dans une série d'au moins trois valeurs, augmenter la plus grande ne change pas la médiane.`, t`L'ordre des valeurs reste le même, et celles du milieu aussi. La moyenne, elle, augmente.`),
    F(t`Si le coefficient de corrélation est nul, il n'y a aucun lien entre $x$ et $y$.`, t`Il n'y a pas de lien affine. Pour $x \in \{-1, 0, 1\}$ et $y = x^2$, il est nul alors que $y$ dépend de $x$.`),
    V(t`La droite de régression de $y$ en $x$ passe par le point moyen $(\overline{x}, \overline{y})$.`, t`Son ordonnée à l'origine est $b = \overline{y} - a \overline{x}$.`),
    F(t`La moyenne de deux classes réunies est la moyenne de leurs deux moyennes.`, t`Il faut pondérer par les effectifs, sauf si les deux classes ont le même.`),
  ],
  "structures-algebriques": [
    F(t`Dans $\mathcal{M}_2(\R)$, si $AB = 0$, alors $A = 0$ ou $B = 0$.`, t`Pour $A = B = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$, on a $AB = 0$.`),
    V(t`$x \mapsto e^x$ est un morphisme de groupes de $(\R, +)$ dans $(\R_+^*, \times)$.`, t`$e^{x + y} = e^x \times e^y$ : la relation suit la loi de chaque groupe.`),
    F(t`$\N$ est un sous-groupe de $(\Z, +)$.`, t`Il contient $1$, mais pas son opposé $-1$.`),
    V(t`Un morphisme de groupes est injectif si et seulement si son noyau est réduit au neutre.`, t`$f(x) = f(y)$ équivaut à $x y^{-1} \in \operatorname{Ker} f$.`),
  ],
  "suites-numeriques": [
    F(t`Toute suite croissante converge.`, t`La suite de terme général $n$ tend vers $+\infty$. Il faut qu'elle soit majorée.`),
    V(t`Toute suite convergente est bornée.`, t`À partir d'un certain rang, ses termes sont à moins de $1$ de la limite, et il n'y en a qu'un nombre fini avant.`),
    F(t`Si $u_n < v_n$ pour tout $n$ et si les deux suites convergent, alors $\lim u_n < \lim v_n$.`, t`$0 < \frac{1}{n + 1}$, mais les deux limites sont nulles. L'inégalité devient large.`),
    F(t`Si $u_{n+1} = f(u_n)$ et $f(\ell) = \ell$, alors $(u_n)$ converge vers $\ell$.`, t`Avec $f(x) = 2x$ et $u_0 = 1$, $\ell = 0$ est un point fixe, mais $u_n = 2^n$.`),
    V(t`Si $(u_{2n})$ et $(u_{2n+1})$ convergent vers la même limite, alors $(u_n)$ converge.`, t`Tous les termes, pairs ou impairs, finissent par être aussi proches qu'on veut de cette limite.`),
  ],

  // Deuxième année
  "calcul-differentiel": [
    F(t`Si $f$ a des dérivées partielles en $(0, 0)$, alors $f$ est différentiable en $(0, 0)$.`, t`$f(x, y) = \frac{xy}{x^2 + y^2}$, avec $f(0, 0) = 0$, n'y est même pas continue.`),
    V(t`Une fonction de classe $\mathcal{C}^1$ sur un ouvert y est différentiable.`, t`C'est la continuité des dérivées partielles qui le garantit.`),
    F(t`En un point critique où la hessienne est positive, $f$ a un minimum local.`, t`$(x, y) \mapsto x^2 - y^4$ n'en a pas en $(0, 0)$, où sa hessienne est positive mais pas définie positive.`),
    V(t`Si $f$ est de classe $\mathcal{C}^2$ et si sa hessienne en un point critique est définie positive, alors $f$ y a un minimum local strict.`, t`La formule de Taylor-Young à l'ordre $2$ le montre.`),
  ],
  "courbes-coniques": [
    F(t`Un arc paramétré n'a jamais de tangente en un point stationnaire.`, t`$t \mapsto (t^2, t^3)$ en a une en $t = 0$, dirigée par sa dérivée seconde $(2, 0)$.`),
    V(t`Un cercle de rayon $R$, parcouru dans le sens direct, a pour courbure $\frac{1}{R}$.`, t`Dans l'autre sens, elle vaut $-\frac{1}{R}$.`),
    F(t`$x^2 + y^2 + 1 = 0$ est l'équation d'une ellipse du plan.`, t`Aucun point réel ne la vérifie, alors que $\det S > 0$.`),
    V(t`L'ellipse $\frac{x^2}{4} + y^2 = 1$ a pour excentricité $\frac{\sqrt{3}}{2}$.`, t`$a = 2$, $b = 1$, $c = \sqrt{a^2 - b^2} = \sqrt{3}$ et $e = \frac{c}{a}$.`),
    F(t`Pour l'hyperbole $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$, $c^2 = a^2 - b^2$.`, t`C'est la relation de l'ellipse. Pour l'hyperbole, $c^2 = a^2 + b^2$.`),
  ],
  "espaces-euclidiens": [
    F(t`Toute matrice symétrique à coefficients complexes est diagonalisable.`, t`$\begin{pmatrix} 1 & i \\ i & -1 \end{pmatrix}$ est non nulle et de carré nul. Le théorème spectral porte sur les matrices réelles.`),
    V(t`Si $F$ est un sous-espace vectoriel d'un espace euclidien $E$, alors $E = F \oplus F^\perp$.`, t`$F$ est de dimension finie : tout vecteur a un projeté orthogonal sur $F$.`),
    F(t`Si la matrice de $u$ dans une base est symétrique, alors $u$ est autoadjoint.`, t`Il faut une base orthonormée. Si $u$ a pour matrice $\operatorname{diag}(1, 2)$ dans la base $\big((1, 0), (1, 1)\big)$, sa matrice dans la base canonique est $\begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix}$.`),
    V(t`Les valeurs propres d'une matrice orthogonale réelle sont de module $1$.`, t`Une matrice orthogonale conserve la norme hermitienne de $\C^n$ : si $AX = \lambda X$ avec $X \neq 0$, alors $|\lambda| = 1$.`),
  ],
  "espaces-vectoriels-normes": [
    F(t`Une partie de $\R$ qui n'est pas ouverte est fermée.`, t`$[0, 1[$ n'est ni l'un ni l'autre.`),
    V(t`$\R$ est à la fois ouvert et fermé dans $\R$.`, t`Son complémentaire, l'ensemble vide, est ouvert lui aussi.`),
    F(t`Une intersection quelconque d'ouverts est ouverte.`, t`L'intersection des intervalles $\left]{-}\frac{1}{n}, \frac{1}{n}\right[$ est $\{0\}$. C'est vrai pour une intersection finie.`),
    V(t`Dans un espace normé de dimension finie, une partie fermée et bornée est compacte.`, t`En dimension infinie, c'est faux : la boule unité fermée n'y est jamais compacte.`),
    F(t`Sur l'espace des fonctions continues de $[0, 1]$ dans $\R$, les normes $\|\cdot\|_1$ et $\|\cdot\|_\infty$ sont équivalentes.`, t`Pour $f_n(x) = x^n$, $\|f_n\|_\infty = 1$, mais $\|f_n\|_1 = \frac{1}{n + 1}$ tend vers $0$.`),
  ],
  "integrales-a-parametre": [
    F(t`Pour la continuité, il suffit que $|f(x, t)| \leq \varphi(x, t)$, avec $t \mapsto \varphi(x, t)$ intégrable pour chaque $x$.`, t`Le majorant ne doit pas dépendre de $x$ : sinon, ce n'est pas une domination.`),
    V(t`Pour prouver la continuité sur $]0, +\infty[$, il suffit d'une domination sur chaque segment $[a, b] \subset \, ]0, +\infty[$.`, t`La continuité se vérifie au voisinage de chaque point.`),
    F(t`Pour dériver sous le signe intégral, il suffit de dominer $f$.`, t`C'est $\frac{\partial f}{\partial x}$ qu'il faut dominer.`),
    V(t`$(x, t) \mapsto \frac{\sin(xt)}{1 + t^2}$ est dominée sur $\R \times [0, +\infty[$ par $t \mapsto \frac{1}{1 + t^2}$.`, t`Ce majorant ne dépend pas de $x$, et il est intégrable sur $[0, +\infty[$.`),
  ],
  "integrales-generalisees": [
    F(t`Si $f$ est continue et si $\int_0^{+\infty} f$ converge, alors $f$ tend vers $0$ en $+\infty$.`, t`$\int_0^{+\infty} \sin(t^2)\,dt$ converge, et $\sin(t^2)$ n'a pas de limite.`),
    V(t`$\displaystyle\int_1^{+\infty} \frac{dt}{t^\alpha}$ converge si et seulement si $\alpha > 1$.`, t`Critère de Riemann en $+\infty$. En $0$, c'est l'inverse : $\alpha < 1$.`),
    F(t`$\displaystyle\int_{-\infty}^{+\infty} \frac{t}{1 + t^2}\,dt = 0$, car la fonction est impaire.`, t`L'intégrale diverge : $\int_0^A \frac{t}{1 + t^2}\,dt = \frac{1}{2} \ln(1 + A^2)$ tend vers $+\infty$.`),
    F(t`Si $f \sim g$ en $+\infty$, alors $\int_1^{+\infty} f$ et $\int_1^{+\infty} g$ sont toujours de même nature.`, t`Il faut que les fonctions gardent un signe constant au voisinage de $+\infty$.`),
    V(t`Si $f$ est continue et si $\int_0^{+\infty} |f|$ converge, alors $\int_0^{+\infty} f$ converge.`, t`La convergence absolue entraîne la convergence.`),
  ],
  reduction: [
    F(t`Une matrice qui a une valeur propre double n'est pas diagonalisable.`, t`$I_2$ a pour seule valeur propre $1$, double, et elle est diagonale.`),
    V(t`Une matrice de $\mathcal{M}_n(\K)$ qui a $n$ valeurs propres distinctes dans $\K$ est diagonalisable.`, t`Des vecteurs propres associés à des valeurs propres distinctes forment une famille libre.`),
    F(t`Toute racine d'un polynôme annulateur de $A$ est une valeur propre de $A$.`, t`$(X - 1)(X - 2)$ annule $I_2$, et $2$ n'en est pas valeur propre. C'est l'inverse qui est vrai.`),
    F(t`$\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ n'est pas diagonalisable dans $\mathcal{M}_2(\C)$.`, t`Elle l'est : ses valeurs propres sont $i$ et $-i$. C'est dans $\mathcal{M}_2(\R)$ qu'elle ne l'est pas.`),
    V(t`Si $A^2 = A$, alors $A$ est diagonalisable.`, t`$X(X - 1)$ annule $A$, et il est scindé à racines simples.`),
  ],
  "series-entieres": [
    F(t`Si une série entière diverge en $z = R$, elle diverge en tout point du cercle $|z| = R$.`, t`$\sum \frac{z^n}{n}$ a pour rayon $1$ : elle diverge en $1$ et converge en $-1$.`),
    V(t`Si $\sum a_n 2^n$ converge, alors $R \geq 2$.`, t`Au-delà du rayon de convergence, la série diverge.`),
    F(t`Une fonction de classe $\mathcal{C}^\infty$ sur $\R$ est égale à la somme de sa série de Taylor au voisinage de $0$.`, t`$x \mapsto e^{-1/x^2}$, prolongée par $0$ en $0$, a une série de Taylor nulle.`),
    V(t`$\sum a_n z^n$ et $\sum n a_n z^{n-1}$ ont le même rayon de convergence.`, t`C'est pourquoi on peut dériver terme à terme sur l'intervalle ouvert de convergence.`),
  ],
  "series-numeriques": [
    F(t`Si $u_n \to 0$, alors $\sum u_n$ converge.`, t`$\frac{1}{n} \to 0$, et la série harmonique diverge.`),
    V(t`Si $\sum u_n$ converge, alors $u_n \to 0$.`, t`$u_n$ est la différence de deux sommes partielles consécutives, qui ont la même limite.`),
    V(t`$\displaystyle\sum_{n \geq 1} \frac{(-1)^n}{\sqrt{n}}$ converge, mais pas absolument.`, t`Le théorème des séries alternées s'applique, et $\sum \frac{1}{\sqrt{n}}$ diverge.`),
    F(t`Si $u_n \sim v_n$, alors $\sum u_n$ et $\sum v_n$ sont toujours de même nature.`, t`Il faut un signe constant : $\frac{(-1)^n}{\sqrt{n}} \sim \frac{(-1)^n}{\sqrt{n}} + \frac{1}{n}$, mais seule la première série converge.`),
    F(t`Si $a_n \geq 0$ et $a_n \to 0$, alors $\sum (-1)^n a_n$ converge.`, t`Il faut que $(a_n)$ soit décroissante. Contre-exemple : $a_n = \frac{1}{n}$ si $n$ est pair, $0$ sinon.`),
  ],
  "suites-series-fonctions": [
    F(t`La suite $f_n : x \mapsto x^n$ converge uniformément vers $0$ sur $[0, 1[$.`, t`Elle converge simplement, mais $\sup_{[0, 1[} |f_n| = 1$ pour tout $n$.`),
    V(t`Cette même suite converge uniformément vers $0$ sur $[0, a]$, pour tout $a \in [0, 1[$.`, t`$\sup_{[0, a]} |f_n| = a^n$ tend vers $0$.`),
    F(t`Une limite uniforme de fonctions dérivables est dérivable.`, t`$x \mapsto \sqrt{x^2 + \frac{1}{n}}$ converge uniformément vers $x \mapsto |x|$.`),
    V(t`Si des fonctions continues sur $I$ convergent uniformément vers $f$ sur tout segment de $I$, alors $f$ est continue sur $I$.`, t`La continuité se vérifie au voisinage de chaque point.`),
  ],
  "systemes-differentiels-lineaires": [
    F(t`Pour toutes matrices carrées $A$ et $B$ de même taille, $e^{A + B} = e^A e^B$.`, t`C'est vrai si $A$ et $B$ commutent, faux en général.`),
    V(t`Pour toute matrice carrée $A$, $e^A$ est inversible.`, t`$A$ et $-A$ commutent, donc $e^A e^{-A} = e^0 = I_n$.`),
    F(t`La seule solution de $t^2 y'' - 2t y' + 2y = 0$ sur $\R$ telle que $y(0) = y'(0) = 0$ est la fonction nulle.`, t`$t \mapsto t^2$ convient aussi. Le coefficient de $y''$ s'annule en $0$ : le théorème de Cauchy linéaire ne s'applique pas.`),
    V(t`Si $A$ est continue de $I$ dans $\mathcal{M}_n(\K)$, les solutions de $X' = A(t) X$ sur $I$ forment un espace de dimension $n$.`, t`Une solution est déterminée par sa valeur en un point, et cette valeur est quelconque dans $\K^n$.`),
  ],
  "variables-aleatoires-discretes": [
    F(t`Toute variable aléatoire à valeurs dans $\N$ a une espérance finie.`, t`Si $P(X = n) = \frac{1}{n(n + 1)}$ pour $n \geq 1$, la série $\sum \frac{1}{n + 1}$ diverge.`),
    V(t`Si $X$ suit la loi géométrique de paramètre $p$ sur $\N^*$, alors $E(X) = \frac{1}{p}$.`, t`$X$ est le rang du premier succès. Le nombre d'échecs qui le précèdent a pour espérance $\frac{1}{p} - 1$.`),
    F(t`Si $\operatorname{Cov}(X, Y) = 0$, alors $X$ et $Y$ sont indépendantes.`, t`Si $X$ est uniforme sur $\{-1, 0, 1\}$ et $Y = X^2$, la covariance est nulle, mais $Y$ dépend de $X$.`),
    V(t`Si $X$ et $Y$ sont indépendantes et ont une variance, alors $V(X - Y) = V(X) + V(Y)$.`, t`$V(-Y) = V(Y)$ : les variances s'ajoutent, même pour une différence.`),
  ],
};
