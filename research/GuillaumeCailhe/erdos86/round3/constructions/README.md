# Erdős 86 : tentatives locales et compositions par blocs

## Résultat

**Aucun contre-exemple asymptotique trouvé et aucune résolution du problème complet.** Cette campagne produit deux barrières prouvées pour des classes explicites de constructions, plus une famille concrète C4-free de densité `1/2 + 3/(4n)` pour tout `n >= 3`. Son excès tend vers zéro : il ne gagne pas la prime et ne réfute pas la conjecture.

Les barrières servent à éliminer des ansatz de recherche, pas à prétendre couvrir tous les sous-graphes de l'hypercube. Aucun caractère inédit de ces observations n'est revendiqué.

## A. Règles « fenêtre locale + poids modulo m »

On ordonne les coordonnées de 0 à n−1. Une arête de direction i est représentée par son extrémité basse x, avec x_i=0. La décision de retenir cette arête est

`F_i(x restreint à S_i, |x| mod m)`,

où `m >= 2`, `r >= 0` et `S_i` est un sous-ensemble de `[i−r,i+r]` privé de i et tronqué aux bornes de l'intervalle des coordonnées. Les tables F_i peuvent être différentes pour chaque i et dépendre arbitrairement de n. Il ne s'agit donc pas seulement de modèles invariants par translation.

### Théorème A : borne finie explicite

Si le sous-graphe est C4-free et

`n >= 4r + m + 1`,

alors sa densité d'arêtes satisfait

`rho <= 1/2 + (2r+1)/(2n) + delta(n−1−2r,m)`,

où delta(N,m) est la distance en variation totale entre `Bin(N,1/2) mod m` et la loi uniforme sur Z/mZ. Cette quantité se calcule exactement :

`delta(N,m) = sum_s | m * sum_{j=s mod m} binom(N,j) − 2^N | / (2m * 2^N)`.

Une seconde borne, parfois meilleure pour m impair, est

`rho <= floor(m/2)/m + (2r+1)/n + delta(n−1−2r,m)`.

En particulier, pour m=2 et N>=1, delta=0 exactement. Pour m fixé et `r=r(n)=o(n)`, l'hypothèse sur n est finalement satisfaite, delta tend vers zéro et `limsup rho <= 1/2`. Cette classe ne peut produire aucun epsilon positif fixe au-dessus de 1/2.

### Preuve : deux motifs éloignés fabriquent un carré

Pour une phase k, appeler i « double » s'il existe un motif local p tel que `F_i(p,k)=F_i(p,k+1)=1`, les phases étant prises modulo m.

Supposons deux directions doubles i,j avec `|i−j|>2r`. Leurs fenêtres locales sont disjointes et ne contiennent ni l'autre direction ni la coordonnée de leur propre arête. On peut donc combiner leurs deux motifs, en fixant x_i=x_j=0.

Il reste au moins `n−2−4r >= m−1` coordonnées libres. Choisir le nombre de 1 parmi ces coordonnées permet de réaliser n'importe quel poids total modulo m, en particulier k. Les quatre arêtes du carré de directions i,j sont alors retenues : chaque décision utilise le même motif local aux deux extrémités concernées, et les deux phases sont k et k+1.

C'est impossible dans un graphe C4-free. Pour chaque k, toutes les directions doubles ont donc diamètre au plus 2r et sont au nombre d'au plus `2r+1`.

### Preuve : compter les phases d'une table

Pour une direction i et un motif local p, noter a_i(p) le nombre de phases retenues, et b_i(p) le nombre de paires de phases consécutives toutes deux retenues. Pour toute suite binaire cyclique de longueur m,

`2a <= m+b`, et aussi `a <= floor(m/2)+b`.

La première inégalité vient de ce que le nombre de transitions 1→0 est au plus le nombre de zéros : `a−b <= m−a`. La seconde en découle par intégralité, avec le cas b=0 traité par l'indépendance sur le cycle des phases.

Sous une phase artificiellement uniforme et indépendante du motif local, ces inégalités donnent

`E[a_i]/m <= 1/2 + E[b_i]/(2m)`.

Pour chaque phase k, seuls au plus `2r+1` indices i peuvent contribuer à b_i, et chaque probabilité de motif est au plus 1. Par conséquent

`sum_i E[b_i] <= m(2r+1)`.

Après moyenne sur les n directions, on obtient la partie `1/2+(2r+1)/(2n)` de la borne. La seconde inégalité cyclique donne de même la borne avec `floor(m/2)/m`.

### Correction de la loi réelle des phases

Conditionnellement au motif local en S_i, le poids restant suit une binomiale de paramètre `N_i=n−1−|S_i| >= n−1−2r`, à un décalage fixe près. La variation totale vers l'uniforme ne change pas sous ce décalage. Elle décroît quand on ajoute un bit de Bernoulli, par contraction de la convolution ; elle est donc majorée par delta(n−1−2r,m).

Remplacer la phase artificiellement uniforme par la vraie phase ne change la probabilité de rétention d'une direction que d'au plus cette quantité. Cela prouve les deux bornes finies annoncées.

Pour m fixé, une borne de Fourier élémentaire est

`delta(N,m) <= (m−1)/2 * cos(pi/m)^N`.

En effet les coefficients de Fourier non triviaux de la binomiale sont `((1+exp(2pi*i*k/m))/2)^N`, de module au plus `cos(pi/m)^N`. Cela suffit au passage asymptotique. Si m dépend également de n, une condition suffisante pour conserver la conclusion est `m(n)^2 log(m(n)) = o(n−2r(n))`, en plus des hypothèses finies ; on ne prétend pas exclure les modules croissant plus vite.

### Corollaire strictement local, sans phase globale

Si la décision ne dépend que de la fenêtre locale, deux directions actives distantes de plus de 2r fabriquent directement un C4 en combinant leurs motifs. Il y a donc au plus `2r+1` directions actives et la densité est au plus `(2r+1)/n`. Pour un rayon sous-linéaire, elle tend même vers zéro.

Cette conclusion ne concerne pas un automate dont l'état résume un long préfixe : sa dépendance n'est pas bornée à une fenêtre locale. Ces modèles non locaux sont étudiés dans un autre atelier.

## B. Compositions par blocs avec parité extérieure

Partitionner les coordonnées en au moins deux blocs B non vides, de tailles quelconques. Pour une arête de direction i dans B, la règle peut dépendre de tous les bits du bloc B et de la parité des bits hors de B, mais de rien d'autre à l'extérieur. Cela revient à choisir deux sous-graphes locaux H_B,0 et H_B,1 du cube sur B. Le cas d'un seul bloc encode directement le graphe entier et n'apporte aucune réduction ; les bornes moyennes ci-dessous supposent l'extérieur non vide.

Appeler un bloc exceptionnel s'il possède une arête locale présente à la fois dans H_B,0 et H_B,1.

### Théorème B : au plus un bloc exceptionnel

Dans un graphe C4-free de cette classe, il y a au plus un bloc exceptionnel. En effet, prendre une arête commune aux deux parités dans chacun de deux blocs différents. Les motifs locaux se combinent librement. Dans leur carré croisé, retourner la direction du deuxième bloc ne modifie pas le premier motif local mais retourne sa parité extérieure ; comme l'arête est présente pour les deux parités, elle reste retenue. Les quatre arêtes sont présentes, contradiction.

Tout bloc non exceptionnel retient au plus la moitié de ses arêtes en moyenne : chaque arête locale est retenue sous au plus une des deux parités, et la parité extérieure est uniforme et indépendante des bits locaux dès que l'extérieur n'est pas vide.

Si la taille du bloc exceptionnel est b*, la densité globale est donc au plus

`rho <= 1/2 + b*/(2n)`.

La borne reste valable avec une borne supérieure b sur la taille des blocs. Les tailles peuvent varier avec n. Si `b(n)=o(n)`, aucun gain epsilon fixe n'est possible.

### Grand bloc : une échappatoire circulaire, pas une preuve générale

Noter delta_b le maximum de densité d'un sous-graphe C4-free de Q_b. Les deux sous-graphes H_B,0 et H_B,1 d'un bloc exceptionnel sont eux-mêmes C4-free, en fixant les bits extérieurs à la parité voulue. La borne affinée est

`rho <= 1/2 + (b*/n)(delta_b* − 1/2)`.

Si `b* ≈ c n`, cette borne **n'exclut pas** un gain constant. Mais un graphe global de densité au moins `1/2+epsilon` fournit alors, dans un des deux graphes conditionnels du gros bloc, une densité au moins `1/2+epsilon*n/b*`. Il faudrait donc déjà disposer d'un nouveau gadget dense dans une dimension non bornée : la composition ne crée pas ni n'amplifie ce gain à partir d'un gadget fini.

Répéter exactement le même gadget dans au moins deux blocs est encore plus restrictif : leur intersection H_0∩H_1 doit être vide, donc leur densité moyenne ne dépasse pas 1/2. Les couplages par plusieurs bits extérieurs ou par l'état complet d'autres gros blocs sortent de cette classe ; cette preuve ne les élimine pas.

## C. Tentative constructive conservée : gadget Q3

L'énumération exacte des 4096 sous-graphes de Q3 trouve 2902 graphes C4-free, avec maximum de 9 arêtes, atteint par 8 graphes. Choisir un tel gadget H sur les trois premières coordonnées. Dans les autres directions, retenir les arêtes dont l'extrémité basse a un poids total pair.

Tout carré entièrement dans le gadget est absent par choix de H. Un carré croisé avec une direction extérieure perd nécessairement une des deux arêtes de cette direction, car le poids total change de parité. Les carrés entièrement extérieurs sont également cassés par la règle de parité. Cette construction est donc C4-free pour tout n>=3.

Son nombre d'arêtes est

`9*2^(n−3) + (n−3)*2^(n−2)`,

soit une densité exacte

`rho_n = 1/2 + 3/(4n)`.

La densité dépasse 1/2 en chaque dimension finie, mais son excès tend vers zéro. C'est précisément le type de faux succès asymptotique qu'il faut éviter. Aucune nouveauté ni meilleur record n'est revendiqué.

## Évaluations, mesures et journal

Les évaluations ne s'appuient sur aucun optimum MILP flottant.

| ID | Travail | Résultat | Décision |
|---|---|---|---|
| C01 | Théorème A, compatibilité de deux fenêtres | Hypothèse exacte `n>=4r+m+1`, borne TV rationnelle | Barrière asymptotique retenue, sous-classe explicitée |
| C02 | Toutes règles rayon0, module2, n=2..5 | 16+64+256+1024 règles testées directement ; maxima `(n+1)/(2n)` | La borne rayon0 est atteinte, mais excès seulement1/(2n) |
| C03 | Deux directions doubles éloignées | C4 explicites trouvés par le vérificateur de graphes | Modification rejetée |
| C04 | Théorème B et gros blocs | Au plus un bloc exceptionnel ; gain sublinéaire nul ; gros bloc réduit au problème original | Ne pas répéter les mêmes gadgets |
| C05 | Q3 exhaustif puis extension | 9 arêtes locales ; densité `1/2+3/(4n)` | Meilleure famille de cette tentative conservée, mais pas contre-exemple |
| C06 | Contrôle indépendant | Graphes jusqu'à n=12 contrôlés via nombres de voisins communs ; aucun C4 | Vérification réussie |
| C07 | Contrôles scalaires | 8188 suites binaires cycliques,60 distributions binomiales modulo, motifs éloignés combinés explicitement | Pas de contre-exemple aux étapes des preuves |

Les paramètres, comptes entiers et fractions sont dans `local-evaluation.json`, `block-evaluation.json` et `independent-check.json`. Les valeurs décimales de bornes servent uniquement à l'affichage ; les décisions utilisent des fractions exactes.

## Reproduction et limites

```
python evaluate_local.py
python block_attempt.py
python check_independent.py
```

Python standard suffit. Les calculs sont courts, sur un seul fil. Le second vérificateur ne réimporte pas les constructeurs ; pour les graphes blocs il vérifie qu'aucun couple de sommets n'a deux voisins communs, une condition équivalente à l'absence de C4, au lieu de réutiliser le test par faces.

Le meilleur résultat est la famille Q3-gadget et sa preuve pour tout n, pas la tentative invalide avec deux directions doubles. La nouveauté, la généralisation à tous les graphes et la formalisation Lean ne sont pas affirmées. Aucun compte externe modifié, aucune soumission ni revendication de prime. Tous les calculs sont terminés.

## Contexte extérieur

Le problème est celui de la densité limite `ex(Q_n,C4)/(n*2^(n−1))`. Les constructions classiques par couches donnent1/2 ; des gains finis de l'ordre1/sqrt(n) existent et ne réfutent pas la conjecture. Références consultées pour ce contexte :

- Baber, *Turán densities of hypercubes*, https://arxiv.org/abs/1201.3587 .
- Axenovich et al., *Generalized Turán densities in the hypercube*, https://www.math.kit.edu/iag6/~axenovich/seite/publications/media/cycles-hypercube-2022-01-12.pdf .
- La page de prime et la vérification de son financeur sont traitées par l'atelier financier ; aucun montant n'est certifié dans cette note.

Les preuves A et B sont données intégralement ci-dessus et ne reposent pas sur une hypothèse de validité de ces sources ni sur des sorties de solveur.
