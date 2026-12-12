# #86 : passages à l’asymptotique et obstacles, 12 décembre 2026

**Conclusion : aucun lifting fournissant un ε fixe n’a été établi.** Une méthode publique fournit un pont exact par gluing de couches, mais il lui manque une propriété uniforme de déficit de matching. Deux obstacles ont été prouvés ici : les produits cartésiens non triviaux créent des carrés ; les règles à dépendances locales et incidence bornées ont une densité qui tend vers zéro. Ces arguments ne résolvent pas la conjecture et leur nouveauté bibliographique n’est pas certifiée.

## Sources primaires récentes et périmètres

1. [Wang, arXiv2611.14906v1, 11 novembre2026](https://arxiv.org/html/2611.14906v1), copie `frustrated.html` : graphes issus de signings complètement frustrés, dont le complément est aussi sans carré. Le gain est de l’ordre√n·2^n, donc la densité tend vers1/2. La borne spectrale associée exclut un ε fixe dans cette famille. Piste exclue de cette attaque, conformément au mandat.
2. [Zhou, Ma, Yang, Ren, Yang, Li, arXiv2611.27284v2, 29 novembre2026](https://arxiv.org/html/2611.27284v2), copie `upper.html` : annonce ex(Q7,C4)=304, 682≤ex(Q8,C4)≤683 et densité asymptotique<0.59088405. La preuve utilise des certificats de satisfaisabilité et des inégalités de flags avec fréquences d’extensions de faces. C’est une borne supérieure partielle ; elle ne donne ni construction de densité fixe>1/2 ni preuve de l’égalité1/2. Certificats non réexécutés ici. Le papier renvoie au dépôt zhelizhou/hypercube-c4.
3. [R.Wrona, brouillon v2, 11 mai2026](https://github.com/rafalwronapl/erdos86-hypercube-c4/blob/main/PAPER_V2.md), copie `wrona-paper.md` : certificats finis Q9–Q15 par gluing de couches puis réparation ILP. Son §3.1 donne déjà le pont par indépendant d’une intersection ; ce mécanisme est crédité à cette source, pas revendiqué nouveau. Les paramètres publics sont conservés dans `lift-params.json` ; les listes finales d’arêtes n’ont pas été vérifiées ici.

L’index aiXiv est distinct d’arXiv et peut omettre des travaux récents. Les références ci-dessus sont les pages ou manuscrits des auteurs. Les résultats de daisies/hypergraph products concernant le **vertex-Turán** et le problème de toucher tous les sous-cubes ne passent pas automatiquement au problème **edge-Turán C4** étudié ici.

## Gluing de couches : critère asymptotique exact

Soit G⊂Q_n sans carré, avec m arêtes, et g un automorphisme du cube. Placer G et gG dans les deux couches de Q_(n+1), puis conserver les arêtes verticales aux sommets d’un ensemble I. Un carré qui traverse les couches apparaît exactement lorsqu’une arête uv appartient à G∩gG et que u,v∈I. Donc I doit et peut être un indépendant de H=G∩gG. Le nombre d’arêtes est exactement

    m_(n+1) = 2m_n + α(H_n).

Le graphe H_n est biparti. Par König, α(H_n)=2^n−ν(H_n), où ν est la taille d’un matching maximum. Ceci fournit un lifting valide pour toute dimension, sans recours à une condition de courbure constante.

Écrivons p_n=m_n/(n·2^(n−1)), q_n=n(p_n−1/2), et δ_n=α(H_n)/2^n−1/2. Un calcul exact donne

    q_(n+1)=q_n+δ_n,
    p_N−1/2 = [n0(p_n0−1/2)+Σ_(n=n0)^(N−1) δ_n]/N.

Ainsi ce pont fournit un contre-exemple asymptotique **si et seulement si** la moyenne de ses δ_n a une limsup strictement positive. Une condition suffisante concrète serait ν(H_n)≤(1/2−ε)2^n à chaque étape d’une infinité cohérente de lifts, ou sur une proportion positive des étapes avec des déficits uniformes. La simple existence d’un indépendant plus grand que la moitié à chaque étape ne suffit pas : les gains peuvent être sommables ou sous-linéaires.

Comme α(H_n)≥2^(n−1), les lifts peuvent toujours conserver q_n. Mais garder q_n constant ne conserve que p_n=1/2+O(1/n). Plus généralement, si δ_n=O(n^(−β)), β>0, alors p_N−1/2→0 ; c’est O(N^(−β)) pour β<1, O(log N/N) pour β=1, O(1/N) pour β>1. Ces conclusions suivent directement de la somme, sans hypothèse statistique.

Les paramètres publics donnent δ8=0.05078125, δ9=0.06640625, δ10=0.021484375, puis δ14=0.00616455078125. Cela ne prouve aucune loi de décroissance. Surtout, les parents intermédiaires et réparations changent : **ces sept lignes ne sont pas une chaîne brute à additionner**. Le tableau dérivé `lift-gains.json` identifie les comptes parentaux impliqués par chaque ligne. Une réparation ajoutant r_n arêtes après un lift ajoute r_n/2^n à q_(n+1) ; il faudrait encore contrôler sa moyenne asymptotique.

Une campagne utile viserait donc une classe fermée sous ce gluing et une borne uniforme du déficit de matching. Optimiser α seulement à Q9 ou Q15 ne fournit pas ce théorème de fermeture. Cette condition reste non démontrée ici.

### Lemme : la réflexion dans la nouvelle coordonnée ne crée aucun gain suivant

Supposons que le lift K utilise un indépendant **maximum** I de H=G∩gG. Alors K possède un matching parfait. Plus fortement, K∩τK possède un matching parfait, où τ flippe **la coordonnée nouvellement créée** et aucune autre. Donc α(K∩τK)=2^n : ce choix pour le prochain lift donne δ_(n+1)=0 exactement.

Preuve. Posons C=V(Q_n)\I. Par König, C est un vertex-cover minimum et |C|=ν(H). Choisissons un matching maximum P de H. Chaque arête de P rencontre C ; les |C| arêtes sont disjointes et C contient exactement |C| sommets. Donc chacune contient exactement un sommet de C, tous les sommets de C sont saturés, et l’autre extrémité appartient à I. Notons B⊂I l’ensemble de ces autres extrémités. Dans chacune des deux couches, recopions P, puis ajoutons les arêtes verticales aux sommets de I\B. Chaque sommet est couvert exactement une fois. Les copies de P appartiennent à H dans les deux couches, et les verticales appartiennent à K et sont fixes par τ. Ce matching parfait est donc contenu dans K∩τK, comme annoncé.

Le lemme requiert I maximum ; il ne vaut pas pour un indépendant arbitraire. Il ne conclut rien pour un autre automorphisme, en particulier une permutation qui mélange la nouvelle direction avec les anciennes. Un automorphisme stabilisant un matching parfait déjà contenu dans K donne également un gain nul, puisque ce matching reste dans l’intersection. Le résultat ciblé exclut un mécanisme récursif naturel ; il n’exclut pas tous les lifts Wrona.

### Condition nécessaire d’hétérogénéité de l’intersection

Pour un graphe biparti équilibré H sur V=2^n sommets, de degré moyen h>0, le déficit δ=α(H)/V−1/2 vérifie

    δ ≤ [Σ_v |deg_H(v)−h|]/(2hV).

En effet, par la forme déficitaire de Hall, Vδ=max_(S⊂L)(|S|−|N_H(S)|). Pour T=N_H(S), la somme des degrés sur S est au plus celle sur T. En soustrayant h|S| et h|T|, on obtient h(|S|−|T|)≤Σ_L(h−deg)_+ + Σ_R(deg−h)_+. Les sommes des écarts sur chaque côté sont nulles, donc ce majorant est la moitié de la somme totale des écarts absolus. Cette preuve vaut pour tout S.

Par conséquent, des intersections dont l’écart absolu moyen est o(h) n’engendrent que δ=o(1), insuffisant en moyenne pour un ε fixe. Comme h≥(2p_n−1)n pour H=G∩gG, une densité p_n≥1/2+ε et un gain δ≥η imposent un écart absolu moyen≥4εηn. Ce critère est nécessaire, pas un invariant de fermeture positif.

## Produit de blocs : obstruction immédiate

Le produit cartésien G□H, avec G⊂Q_a et H⊂Q_b, est un sous-graphe de Q_(a+b). S’il existe une arête uv dans G et une arête xy dans H, les quatre sommets (u,x),(v,x),(v,y),(u,y) donnent un carré. Donc G□H est sans carré exactement lorsqu’au moins un facteur est sans arêtes et l’autre est sans carré.

En particulier, répéter indépendamment un bon bloc G_b sur plusieurs groupes de coordonnées ne fonctionne pas. Conserver des copies sur un seul bloc, et ignorer toutes les directions des autres, donne une densité au plus b/N, qui tend vers zéro pour b fixe. Une composition utile doit **coupler** les blocs et contrôler les carrés mixtes ; elle ne peut hériter naïvement de la densité du bloc.

## Règles locales : théorème de densité nulle

On considère des indicatrices f_i des arêtes de direction i, indépendantes de x_i comme il convient à une arête non orientée. Supposons que f_i ne dépende que des coordonnées S_i et posons T_i=S_i∪{i}. Supposons |T_i|≤k, et que chaque coordonnée appartienne à au plus D de ces supports. Si le graphe est C4-libre, alors

    densité ≤ kD/n.

Preuve. Appelons i actif lorsque f_i n’est pas identiquement nulle. Si T_i et T_j sont disjoints pour deux directions actives, on peut simultanément réaliser une affectation où f_i=1 et une où f_j=1. Flipper i ou j ne change aucune des deux valeurs. Les quatre arêtes du carré (i,j) sont donc présentes, contradiction. Les supports actifs se rencontrent deux à deux. Fixons-en un T_i : chacun des autres doit contenir un de ses au plus k éléments, et chaque élément appartient à au plus D supports. Il y a donc au plus kD directions actives. Chacune contient au plus2^(n−1) arêtes, d’où la borne.

Conséquence : une règle de fenêtre fixe sur un ordre cyclique des coordonnées, avec rayon r, a k,D≤2r+1 ; sa densité est au plus(2r+1)²/n. Une règle non triviale répétée dans chaque fenêtre ne peut être C4-libre pour n arbitrairement grand.

Extension : autorisons c coordonnées de contrôle globales, et conditionnons sur leurs valeurs. Si les autres supports locaux satisfont les mêmes bornes k,D après conditionnement, le raisonnement s’applique dans chaque fibre. Les directions de contrôle ajoutent au plus c/n à la densité ; ainsi p_n≤(c+kD)/n. Des c,k,D fixes ne suffisent pas. **Cette preuve ne vise pas une parité globale de tous les bits, un état agrégé dépendant de n coordonnées, une machine à mémoire globale, ou des supports dont les incidences croissent avec n.** Ces mécanismes sortent de ses hypothèses et restent disponibles pour d’autres attaques.

## Pourquoi les petits cubes et les flags ne donnent pas un lifting

En notant p*_n=ex(Q_n,C4)/(n·2^(n−1)), l’échantillonnage uniforme d’une face Q_k dans Q_n montre p*_n≤p*_k pour k≤n : chaque arête est comptée avec la même multiplicité. La limite existe donc par monotonie. Une grande densité sur Q_k est une donnée finie et une borne supérieure sur cette suite optimale ; elle n’est pas une borne inférieure pour les grandes dimensions.

Les méthodes de flags imposent des compatibilités de distributions locales qui renforcent les bornes supérieures. Réaliser une distribution finie admissible par une suite cohérente de graphes C4-libres dans toutes les dimensions est une étape constructive supplémentaire. Aucun passage de ce type avec densité>1/2 n’a été trouvé dans les sources examinées.

## Validation et verdict

`python check_lifting.py` : 100 gluings indépendamment reconstruits sur Q2–Q6, vérification de tous leurs carrés, de l’identité de comptes et de la récurrence en fractions exactes ; 225 paires de sous-graphes C4-libres de Q2 contrôlent l’obstruction au produit. Tout passe (`checks.json`). La preuve générale porte la validité du pont ; les contrôles ne certifient pas une propriété de fermeture asymptotique.

Le vérificateur contrôle aussi, pour chacun des100 lifts, le matching parfait du lift et de son intersection avec la réflexion dans la nouvelle coordonnée. `search_matching_invariant.py` construit trois chaînes finies Q4→Q11. L'intégration a renforcé le filtre des graines : un contrôle direct exige qu'elles soient hors des **deux** classes déjà exclues (parités de carrés constantes par paire et règle commune de poids préfixe/suffixe), en plus du filtre de switching initial. Leurs listes d'arêtes sont sauvegardées. Le programme choisit chaque fois le meilleur de26à44 automorphismes structurés ou aléatoires (735 candidats au total). Tous les carrés sont contrôlés sur les21 lifts choisis ; les graines restent des tranches de chaque lift, donc leurs violations des deux classes persistent. Le gain final δ10 vaut respectivement1/128,7/512,3/1024 ; les densités finales sont845/1408,3371/5632,6775/11264. Les trois chaînes ne donnent aucun invariant asymptotique. Les21 contrôles rationnels du majorant par écarts de degrés et les21 contrôles de réflexion passent (`matching-experiments.json`).

Les pistes restées ouvertes sont les états globaux dont la taille ou les incidences croissent avec n, ou une famille où les intersections G∩gG ont durablement un déficit linéaire de matching. Aucune construction satisfaisant cette dernière propriété n’a été obtenue. Pas de résolution, de prime revendiquée, de publication ou de message externe.
