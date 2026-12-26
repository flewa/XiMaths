---
titre: Déterminant d'une matrice, pas à pas
titre_seo: Calcul de déterminant en ligne, pas à pas (2×2 à 5×5)
description: Entre une matrice carrée de taille 2 à 5, avec des entiers ou des fractions : son déterminant par le pivot de Gauss, chaque opération sur les lignes écrite.
ordre: 2
niveaux: L1, L2, MPSI, MP2I, PCSI, PTSI
notion: determinants
relu: 2026-12-26
---

Remplis la matrice avec des entiers, des décimaux ou des fractions comme $1/2$. La page la rend triangulaire par le pivot de Gauss et écrit chaque opération, en valeur exacte.

## Les opérations permises

- **Ajouter à une ligne un multiple d'une autre** : le déterminant ne change pas.
- **Échanger deux lignes** : le déterminant change de signe.
- **Multiplier une ligne par $\lambda$** : le déterminant est multiplié par $\lambda$.

Les mêmes règles valent pour les colonnes, car $\det(A^{\mathsf{T}}) = \det A$. Quand la matrice est triangulaire, son déterminant est le produit des coefficients diagonaux.

## Quelle méthode choisir

- **Taille 2** : $\begin{vmatrix} a & b \\ c & d \end{vmatrix} = ad - bc$.
- **Taille 3** : la règle de Sarrus va vite sur des nombres. Elle ne vaut **que** pour la taille 3.
- **Une ligne ou une colonne presque nulle** : développe le déterminant par rapport à elle.
- **Taille 4 et plus** : crée des zéros par des opérations, puis développe ou termine le pivot.
- **Avec un paramètre** : cherche d'abord un facteur commun, souvent en ajoutant toutes les lignes à la première. Un déterminant déjà factorisé dit tout de suite quand la matrice est inversible.

## Les erreurs qui reviennent

- $L_1 \leftarrow 2L_1 - L_2$ n'est pas une opération gratuite : elle multiplie le déterminant par $2$.
- Faire en même temps $L_1 \leftarrow L_1 - L_2$ et $L_2 \leftarrow L_2 - L_1$ est faux : la deuxième opération doit utiliser la **nouvelle** ligne $L_1$.
- $\det(\lambda A) = \lambda^n \det A$ pour une matrice de taille $n$, et non $\lambda \det A$.
- $\det(A + B)$ n'est pas $\det A + \det B$ en général.

## S'entraîner sans la machine

@cours determinants, determinant-de-vandermonde
@exercices
- Déterminant tridiagonal : 2 sur la diagonale, −1 à côté
- Déterminant de Vandermonde
- Rang d'une matrice selon un paramètre
