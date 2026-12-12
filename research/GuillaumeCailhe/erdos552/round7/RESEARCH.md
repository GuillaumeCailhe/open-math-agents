# #552(ii), round7 : structure locale uniforme et obstacle pointwise réel

12 décembre 2026. **Pas de solution de la question primée.** Cette passe obtient une contrainte uniforme sur les voisinages de TOUS les ensembles de taille linéaire en d, valable pour les graphes irréguliers et tous les défauts, puis un contrôle des blocs autour de CHAQUE racine. Une modification par appariement des polarités classiques produit aussi une famille infinie à excès<3d qui réfute le renforcement pointwise immédiat. Ce n'est ni un nouveau spectre formel ni une valeur Ramsey isolée. Aucune priorité bibliographique n'est revendiquée pour le comptage de paires ou les polarités.

## Cible et lectures

On cherche toujours `limsup (M(d)−(d²−d+1))/d=∞`, équivalent à #552(ii) par Yu, déjà lu et audité dans round2. Il faut exclure, pour chaque C, TOUS les témoins dans une bande d'ordres, sur une infinité de d. Les lemmes ci-dessous sont structurels mais n'opèrent pas cette exclusion.

Lus : round4/ramsey552/RESEARCH.md, notamment le témoin externe SD16×C3 à48 sommets, défaut non en cliques, et la complétion CONDITIONNELLE ; round6/ramsey-integrality/RESEARCH.md, qui distingue données propres intégrales et vraie matrice binaire. Les contre-exemples antérieurs restent en vigueur.

## 1. Identité de sous-ensemble, pas seulement une trace globale

Soit G simple C4-libre sur N sommets, de degré minimum d≥2 et maximum Delta. Le graphe de défaut B joint deux sommets distincts lorsqu'ils n'ont aucun voisin commun dans G. Pour un ensemble ARBITRAIRE S, posons

`f=|S|`, `t_x=|N_G(x)∩S|`, `M=Σ_(s∈S)deg(s)`, `mu=M/N`.

Alors l'identité exacte est

`Σ_x binom(t_x,2)=binom(f,2)−e_B(S)`.                 (1)

En effet chaque paire de S a zéro ou un voisin commun, et les paires ayant zéro sont exactement les arêtes de B[S]. Par suite

`Var_x(t_x)=f(f−1)/N−2e_B(S)/N+mu−mu²`.             (2)

Cette égalité s'applique séparément à chaque S ; elle contraint la disposition locale du défaut et ne se réduit pas aux traces de A ou B.

Comme df≤M≤Delta f, elle implique la borne finie

`Var_x(t_x)≤ f(Delta−1)/N + f²(N−d²)/N²`.           (3)

Pour disposer d'un majorant explicitement positif on peut remplacer N−d² par max(0,N−d²). Cauchy–Schwarz donne aussi l'expansion

`|N_G(S)|≥ d² f/(f+d−1)` pour f>0.                 (4)

Preuve de (4) : Σt_x²≤f(f−1)+M par (1), donc le support de t a taille au moins M²/[f(f−1)+M]. Cette expression est croissante en M≥0, et M≥df. N_G(S) désigne l'union des voisinages ouverts ; il peut rencontrer S.

Enfin, si df≥N/2, la non-négativité de la variance et la décroissance de u−u²/N pour u≥N/2 donnent une contrainte induite sur le défaut :

`2e_B(S)≤f(d−1)+f²(N−d²)/N`.                       (5)

Aucune régularité de G ni de B n'est supposée dans ces cinq formules.

### Conséquence asymptotique uniforme

Supposons `N=d²−d+1+e`, `0≤e≤Cd`, où C est fixé. Le comptage à deux pas donne

`Delta≤d+floor(e/(d−1))=d+O_C(1)`.

Pour chaque T fixé et TOUS les ensembles S avec f≤Td, uniformément en G et S,

`mu=f/d+O_(C,T)(1/d)`,

`Var_x(t_x)≤f/d+O_(C,T)(1/d)`.                      (6)

Ce sont de véritables majorations uniformes : N=d²+O_C(d) et (3) donnent directement les erreurs affichées. Si f/d→s>0, (4) donne `|N(S)|≥[s/(s+1)+o(1)]d²`. Chaque ensemble de taille Θ(d), avec f≤Td, induit dans B un degré moyen au plus d+O_(C,T)(1), même si le degré maximum du défaut est de l'ordre Cd : si df≥N/2, cela suit de (5) ; sinon, la borne triviale de degré f−1<N/(2d)−1=d/2+O_C(1) suffit. Ces informations ne forcent pas B à être une union de cliques.

## 2. Blocs autour de chaque racine, y compris le cas irrégulier

Fixons v, écrivons ses r voisins u_1,...,u_r et définissons

`X_i=N_G(u_i) \ N_G[v]`, `X=union_i X_i`, `F=V(G) \ (N_G[v] union X)`.

F est exactement l'ensemble à distance≥3 de v. Les X_i sont disjoints, car un sommet commun à deux blocs créerait un C4. G[N(v)] est un appariement plus des isolés, donc

`|X_i|=deg(u_i)−1−a_i`, avec a_i∈{0,1},

`d−2≤|X_i|≤Delta−1`.

Le comptage du rayon2 donne `|F|≤e`, pour CHAQUE v. Plus explicitement, si tau_v est le nombre de triangles par v,

`|F|=N−1−Σ_(u∈N(v))deg(u)+2tau_v`

et `2tau_v≤r`, `Σdeg(u)≥dr`, d'où `|F|≤N−1−(d−1)r≤e`.

Pour x∈X_i, x possède exactement un voisin dans N(v), à savoir u_i, et au plus un voisin dans CHAQUE X_j. Si u_i,u_j sont appariés dans N(v), il n'existe aucune arête entre X_i et X_j, car elle fermerait un C4. Notons `b_x=|N_G(x)∩F|`. Le nombre de blocs occupés par les voisins de x est exactement

`deg(x)−1−b_x`,

donc son nombre de blocs manquants est

`m_x=r−deg(x)+1+b_x≤K+1+b_x`, `K=floor(e/(d−1))`.    (7)

Appliquons (2)–(3) à S=F. Soit V_F le majorant positif de variance défini après (3), et mu_F=Σ_(s∈F)deg(s)/N. Pour tout epsilon>0, Chebyshev montre que tous sauf au plus epsilon N sommets x∈X vérifient

`m_x≤K+1+mu_F+sqrt(V_F/epsilon)`.

Dans la bande e≤Cd, cela donne uniformément en la racine

`m_x≤2C+1+sqrt(C/epsilon)+o_(C,epsilon)(1)`            (8)

en dehors d'au plus epsilon N exceptions. Le coefficient est volontairement non optimisé. Les formules exactes permettent d'éviter toute O-notation. Il s'agit d'une structure à blocs et trous bornés sur la plupart des points, et non d'une vraie net complète.

## 3. Obstacle infini au renforcement pointwise : supprimer un appariement

Voici un mécanisme valable pour TOUT graphe C4-libre G dès que v,x sont non adjacents avec un unique voisin commun z. Pour chaque `u∈N_G(x)\{z}`, supprimons l'unique éventuelle arête de u vers N_G(v).

Ces arêtes forment un APPARIEMENT : chaque cible u possède au plus un voisin dans N(v), et chaque a∈N(v) possède au plus un voisin dans N(x), sinon une paire aurait deux voisins communs. Les deux ensembles d'extrémités sont disjoints puisque N(v)∩N(x)={z} et z est exclu des cibles. Aucun sommet ne perd donc plus d'une arête. Ni v ni x n'est une extrémité supprimée, et les arêtes vz,xz restent présentes.

Dans H obtenu, x est encore à distance2 de v par z. Mais chaque u∈N_H(x)\{z} n'appartient pas à N_H[v] et n'a plus de voisin dans N_H(v) : tous ces u sont dans F_v(H). Ainsi x appartient au bloc X_z de H et n'a de voisin dans AUCUN bloc X_i. Son nombre de blocs manquants est r=deg_G(v), qui peut tendre vers l'infini.

### Une famille réellement dans la bande e<3d

Prenons le graphe classique q-régulier C4-libre sur q²−1 sommets pour q=2^k≥4, obtenu de la polarité orthogonale en supprimant sa droite de points absolus et son pôle. Son défaut est `(q+1)K_(q−1)`, rappelé et vérifié dans round4, avec source primaire Bachratý2021, proposition3.2.1(e). Choisissons v,x non adjacents dans des groupes de défaut distincts ; ils ont un unique voisin commun z. De tels x existent puisque chaque autre groupe a q−1 sommets, dont un seul voisin de v.

L'appariement supprimé est non vide sans utiliser la structure triangulaire du germe : dans G, le comptage de rayon2 donne `|F_v(G)|≤e_original=q−2`. S'il n'y avait aucune arête à supprimer, les q−1 sommets de `N_G(x)\{z}` seraient tous hors de N_G[v] et sans voisin dans N_G(v), donc tous dans F_v(G), contradiction. Par conséquent H a exactement degré minimum `d=q−1`, et v,x gardent degré q. Son ordre et son excès sont

`N=q²−1`, `e=N−(d²−d+1)=3d−1`.

Pour la racine v et le point x∈X_z, le nombre de blocs manquants est `q=d+1`, et x a `q−1=d` voisins dans F_v(H). Tout reste C4-libre par suppression d'arêtes. Cette famille infinie **réfute** l'affirmation selon laquelle e≤Cd imposerait m_x=O_C(1) pour chaque racine et chaque point des blocs, même avec le seul C=3. Il ne s'agit pas seulement d'un spectre cohérent ou d'un exemple fini exceptionnel.

Le germe de polarité est classique ; aucune nouveauté bibliographique n'est revendiquée pour lui ni pour la modification élémentaire. Notre usage est un certificat d'échec du raccourci pointwise envisagé ici, pas une construction qui réfuterait #552.

## 4. Pourquoi la complétion en net ne suit toujours pas

Une net d'ordre q possède exactement q² points et des classes de lignes qui partitionnent ces mêmes points, avec intersections exactement prescrites. Nos blocs sont de tailles légèrement variables, portent seulement des appariements partiels, et (8) laisse epsilon N points exceptionnels. Ni l'existence de classes complètes ni la réparation simultanée des trous n'est démontrée.

Source primaire nouvelle consultée : R.H. Bruck, [Finite nets. II. Uniqueness and imbedding](https://msp.org/pjm/1963/13-2/pjm-v13-n2-p05-p.pdf), Pacific J. Math.13 (1963),421–457, [DOI10.2140/pjm.1963.13.421](https://doi.org/10.2140/pjm.1963.13.421). Les hypothèses géométriques et la conclusion de complétion apparaissent dès pp.421–424, le théorème de complétion en §4. Il concerne une **net déjà existante** avec petite déficience, pas une collection de blocs approximatifs. Son critère croît comme la quatrième puissance de la déficience ; la formule exacte n'est pas importée ici pour éviter toute convention de paramètres. Aucune application de ce théorème à G n'est justifiée à ce stade.

Quantitativement, la seule borne de variance (6) donne au mieux O_C(N/K²) exceptions lorsqu'on exige b_x≤mu_F+K. Une stratégie qui ne supprimerait que O(d) points pour rester dans une erreur linéaire d'ordre demanderait K de taille au moins sqrt(d) dans cette estimation. Cette précision ne fournit pas la déficience bornée exigée par le pont projeté. Ce constat décrit la limite de NOS majorations ; il ne prouve pas qu'aucune réparation plus intelligente ne pourrait réussir. La famille de §3 interdit déjà la version pointwise sans exceptions.

## Vérification et état final

`check_local.py` : 10 graphes (témoin externe SD16×C3 non-clique, polarités sur corps premiers et suppressions d'un sommet), 1 020 ensembles, 1 113 racines, 216 192 contrôles de points de blocs : PASS en arithmétique exacte. Identité (1), variance, expansion, inégalité induite, tailles et occupation des blocs vérifiées ; aucune classification de nouvelles valeurs Ramsey.

`matching_obstruction.py` : germe caractéristique2 construit directement puis appariement supprimé, q=4,8,16. Ordres15,63,255 ; degrés minimaux3,7,15 ; excès8,20,44 ; blocs manquants4,8,16 ; C4-freeness contrôlée par toutes les paires de voisinages. PASS. Le mécanisme prouvé donne la famille infinie ; ces trois exemples ne la remplacent pas.

Lemmes uniformes positifs obtenus, raccourci pointwise réfuté. Il manque toujours un théorème de réparation/stabilité applicable à tous défauts dans toute la bande, ou une autre contradiction locale sur une suite de degrés. Aucun règlement de #552(ii), priorité scientifique, prime, publication, compte, contact ou dépense revendiqué.
