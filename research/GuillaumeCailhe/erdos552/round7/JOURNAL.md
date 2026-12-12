# Journal campagne7

1. Lu round4 et round6 avant nouvelles hypothèses : défaut en cliques non forcé, régularité limitée, spectre intégral non suffisant.
2. Dérivé identité exacte pour chaque S via ses paires à unique voisin commun. Conséquences : variance uniforme≤|S|/d+o(1) pour |S|=O(d), expansion macroscopique depuis un ensemble linéaire, borne induite sur le graphe de défaut. Valable irrégulier/tous défauts.
3. Enracinement en blocs X_i disjoints, taille d+O(C), |F_v|≤e, formule exacte du nombre de blocs manquants. Chebyshev donne des trous bornés pour la plupart des points pour CHAQUE racine. Pas de prétention de vraie net.
4. Testé le renforcement pointwise par une modification combinatoire. Suppression d'un appariement entre N(v) et N(x) hors leur voisin commun : baisse du degré minimum≤1 mais un point de bloc perd tous ses blocs voisins. Appliqué aux polarités classiques q=2^k : famille infinie d=q−1,N=q²−1,e=3d−1, nombre de blocs manquants d+1. Raccourci pointwise CERTIFIÉ FAUX.
5. Recherché puis lu primaire Bruck1963 pp421–424 : complète une vraie net, pas les blocs approximatifs obtenus. Les hypothèses ne sont pas établies. La seule variance laisse trop d'exceptions pour la réparation immédiate projetée.
6. Validation exacte : local-checks.json PASS (10graphes,1020ensembles,1113racines,216192points) ; matching-obstruction-checks.json PASS q4/8/16. CPU1 BelowNormal, aucun calcul long.

État : nouvelle contrainte locale uniforme comme outil, mais pas d'exclusion de la bande d'ordres exigée par la prime. Une étape de stabilité/réparation manque et la version pointwise naïve est réfutée. Aucun contact, compte ou publication.
