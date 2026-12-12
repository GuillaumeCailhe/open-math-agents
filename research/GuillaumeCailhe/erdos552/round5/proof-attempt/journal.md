# Journal de l'essai #552(ii)

12 décembre 2026. Objectif : contradiction pour des graphes C4-libres de degré minimum d et ordre au plus d²−d+1+Cd, pour chaque C fixé et une infinité de d. Critère de succès : vraie exclusion d'une bande entière d'ordres sur une suite, pas nouvelle formulation ni exclusion d'un unique cas fini.

1. Relu les copies primaires Yu (1 et 3 décembre) et récupéré à nouveau les notes/proofes zach7036. Le passage aux carrés, la matrice régulière de défaut et le spectre de cycles sont antérieurs. Aucune revendication de priorité sur ces ingrédients.
2. Contrôle du lemme irrégulier : il borne les écarts de degrés par floor(e/(d−1)), mais ne force pas la régularité pour e=Cd, C≥1. Les polarités à e=2d donnent un contre-exemple concret à cette extrapolation.
3. Tentative par moments : calcul exact de tr A², tr A³, tr A⁴ et tr B². Construction d'une distribution jointe spectrale à quatre atomes secondaires qui satisfait ces contraintes pour tout C>0 à grande échelle. C'est une obstruction à cette relaxation, pas un graphe.
4. Tests rationnels : 32 ensembles de paramètres, d de 10 à10 000 et C de 1/10 à10, filtrés par hypothèses explicites ; PASS. Ce contrôle vérifie des identités de l'argument analytique ; il ne balaie aucun graphe et ne certifie pas l'absence d'un témoin.
5. Tentative Bruck–Ryser : inapplicable sans complétion en plan ; le graphe des arêtes du Petersen et la famille des polarités q≡7(mod8) contredisent une condition naïve sur d−1. Aucun théorème de complétion uniforme dans C trouvé/démontré.
6. Voie triangles→hypergraphe Berge-girth≥5 : un résultat primaire de Lazebnik–Verstraëte établit déjà un optimum asymptotique n^(3/2)/6. Cette conversion n'apporte donc pas à elle seule le gain nécessaire dans le terme linéaire.

État : preuve de la conjecture NON obtenue. Prochain prérequis identifiable : nouvelle contrainte intégrale/Galois ou théorème de stabilité dans la bande linéaire, avec contrôle uniforme. Pas de répétition du balayage fini précédent, aucun calcul long, contact, soumission ou publication.
