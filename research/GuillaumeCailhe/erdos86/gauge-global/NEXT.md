# Prochaine piste : conditionnement biparti et certificat de norme

**Décision : GO pour un unique test Q5 très réduit; NO-GO pour une nouvelle recherche massive ou une théorie d'échange sans mécanisme supplémentaire.** Aucun calcul n'est lancé par cette note. Les pistes delta-matroïde et lopsided sont déjà réfutées et ne sont pas réutilisées.

L'approche distincte consiste à conditionner les spins d'une bipartition du cube. Pour ces spins fixés, l'énergie est linéaire dans les spins de l'autre côté. Chaque face de flux impair est automatiquement admissible. Chaque face de flux pair produit soit aucune restriction, soit une clause binaire interdisant une affectation de ses deux sommets de l'autre côté. L'optimisation devient donc un problème de poids sous contraintes 2-CNF, puis une optimisation extérieure sur la première bipartition. **L'optimisation pondérée d'un 2-CNF général n'est pas réputée facile ici**; l'intérêt est d'exploiter la géométrie particulière des clauses, pas de confondre faisabilité 2-SAT et optimisation.

## Lemme précis visé

Pour une matrice d'adjacence signée A du cube, notons F les spins donnant un graphe C4-free et E*=max_F[n2^n/4−epsilon^T A epsilon/4]. Chercher un certificat montrant

    min{ ||A epsilon||² : epsilon dans F, E(epsilon)=E* } ≤ n2^n.

C'est exactement le lemme de gauge encore ouvert, reformulé pour une preuve énergétique; cette reformulation n'est pas une avancée démontrée. Elle doit utiliser **l'optimisation extérieure**, car une affectation arbitraire fixée d'une bipartition ne satisfait pas forcément la borne. Il faut contrôler une norme parmi les optimums globaux, pas seulement obtenir une solution admissible ou la valeur de l'énergie.

## Plus petit test utile au-delà de Q4

Prendre Q5 avec la signature pleinement frustrée

    J(v,v xor 2^i)=(-1)^(sum_(j<i) v_j),

puis inverser seulement le signe de l'arête0–1. Ses quatre faces incidentes sont les seules de flux pair. Fixer les16 spins du côté pair, avec celui de0 ancré : **2^15 affectations**. Les clauses actives sur l'autre côté forment une étoile, centrée en1 et de feuilles2,4,8,16.

Pour chaque affectation extérieure, essayer les **deux** valeurs du spin central1. Chaque feuille a au plus une clause, donc elle est soit forcée, soit choisie pour minimiser sa contribution linéaire à l'énergie. Les autres sommets du côté impair sont indépendants. Les champs sont des sommes de cinq signes, donc jamais nuls : chaque choix libre est unique. Ainsi **2^16 candidats seulement** suffisent à inclure tous les optimums globaux de cette orbite; pas besoin de parcourir2^31 gauges. Garder toutes les égalités d'énergie et minimiser ensuite la norme. Vérifier directement les80 arêtes,80 faces et le D de chaque témoin retenu.

Un résultat minD>0 à l'énergie maximale serait une vraie réfutation finie du lemme, et non un simple mauvais maximiseur. Un résultat minD≤0 ne démontrerait que cette orbite à une arête défectueuse; cette restriction n'est pas proposée comme solution générale.

## Suite autorisée par les résultats

Si le test réfute le lemme, archiver le certificat et arrêter cette formulation forte. S'il passe, poursuivre seulement si la décomposition conditionnelle suggère une inégalité de norme valable pour une géométrie **arbitraire** de clauses. Sans cette inégalité, arrêter après ce test : augmenter le nombre de défauts ou les dimensions donnerait surtout davantage d'évidence finie. La possibilité asymptotique plus faible D=o(n²2^n) reste distincte, mais aucune preuve de celle-ci n'est proposée ici.
