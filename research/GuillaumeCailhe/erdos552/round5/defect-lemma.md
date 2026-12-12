# Lemme exact de défaut pour #552(ii)

Soit G un graphe simple C4-libre, d=δ(G)≥2, N son ordre, L=d²−d+1 et e=N−L. Posons x_v=deg(v)−d≥0. Définissons B comme le graphe simple qui joint deux sommets distincts s'ils n'ont aucun voisin commun dans G. La lettre B désigne aussi sa matrice d'adjacence ; A est celle de G, J la matrice toute à 1, X=diag(x).

Alors :

1. `A² = J + (d−1)I + X − B`.
2. `deg_B(v) = e − (d−1)x_v − Σ_(u∈N(v)) x_u`.
3. `Σ_v deg_B(v) = Ne − (2d−1)Σ_v x_v − Σ_v x_v²`.
4. `0 ≤ x_v ≤ floor(e/(d−1))`.
5. `(AB−BA)_(u,v) = (x_u−x_v)(1−A_(u,v))`.

En particulier, si e<d−1, G est d-régulier, B est e-régulier et commute avec A. Sur l'orthogonal du vecteur constant, chaque vecteur propre commun vérifie λ²=d−1−μ, où λ est la valeur propre de A et μ celle de B. Si e≤C(d−1) avec C fixé, seuls les degrés d,...,d+floor(C) sont possibles ; même lorsque le graphe n'est pas régulier, il n'y a qu'un nombre borné de types de degrés.

Preuve. Deux sommets distincts ont au plus un voisin commun, car deux voisins communs créeraient un C4. Hors diagonale A² vaut donc 1−B ; sa diagonale vaut d+x_v, d'où (1). La somme hors diagonale de la ligne v de A² vaut Σ_(u∈N(v))(deg(u)−1), d'où (2). Sommer (2), puis utiliser Σ_v Σ_(u∈N(v))x_u=Σ_u(d+x_u)x_u donne (3). La non-négativité de chaque degré de B donne (4), et force x=0 lorsque e<d−1. Enfin A commute avec A² ; [A,J]_(u,v)=x_u−x_v et [A,X]_(u,v)=A_(u,v)(x_v−x_u), ce qui donne (5).

La même preuve donne e≥0 (borne de Moore C4-libre). Chaque composante a au moins L sommets ; donc N<2L impose la connexité. Ce dernier point interdit de remplir artificiellement les ordres proches de L par unions disjointes et rappelle que l'ordre exact, pas seulement le minimum d'ordre, compte dans l'identité Ramsey.

## Portée et crédit

La matrice de défaut régulière est déjà utilisée dans les preuves publiques de R(C4,K1,51)=59 et R(C4,K1,39)=46, [zach7036/c4-star-ramsey](https://github.com/zach7036/c4-star-ramsey/blob/main/R_C4_K1_51.md). Ce document redérive les identités générales et vérifie leur implémentation ; il n'en revendique ni priorité ni nouveauté bibliographique. La réduction aux carrés et le pont vers les graphes réguliers ont déjà des annonces antérieures examinées dans round2.

Le seuil e<d−1 n'agit que sur un excès normalisé inférieur à 1. Le problème primé exige un excès normalisé arbitrairement grand le long d'une suite. Même une classification complète au-dessous de ce seuil ne constituerait pas une résolution de la prime. Une étape indépendante possible est un certificat exact d'impossibilité pour une famille infinie avec e≤C(d−1), puis un mécanisme qui fait croître C ; **ce deuxième mécanisme manque**. Pas de balayage fini présenté comme substitut.

## Contrôles

check_defect.py parcourt tous les graphes étiquetés de 3 à 6 sommets, puis 100 graphes maximaux C4-libres construits aléatoirement, quatre graphes de polarité sur F3,F5,F7,F11 et le graphe des arêtes du Petersen. Arithmétique entière Python sans tolérance. Il contrôle les identités sommet par sommet, le commutateur entrée par entrée, les bornes, la régularité lorsque pertinente et la connexité au seuil annoncé. defect-checks.json : 33 969 graphes examinés, 651 graphes C4-libres de degré minimum≥2, 6 106 identités de sommets, 118 426 entrées du commutateur ; PASS. Deux exemples du régime de régularité : triangle et graphe des arêtes du Petersen. Ce sont des contrôles, la preuve générale est ci-dessus.
