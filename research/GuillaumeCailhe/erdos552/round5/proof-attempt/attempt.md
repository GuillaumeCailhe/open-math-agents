# #552(ii) — attaque asymptotique et obstacle analytique explicite

12 décembre 2026. **Aucune preuve de #552(ii).** Résultat de cette passe : un modèle spectral analytique qui empêche de tirer une contradiction des moments de A jusqu'à quatre, des moments de B jusqu'à deux, des intervalles de spectre et des bornes triangulaires moyennées seuls. Ce modèle n'est pas un graphe ; il ne réfute pas la conjecture. Il identifie les contraintes qu'il faut encore exploiter plutôt que rebaptiser une réduction en solution.

## Cible exacte et hypothèses

M(d) est le minimum d'ordre d'un graphe C4-libre de degré minimum au moins d ; L(d)=d²−d+1. Le but primé est équivalent à

`limsup_(d→∞) (M(d)−L(d))/d = +∞`,

par la réduction de Yi Yu, DOI10.5281/zenodo.24722918, 1 décembre 2026, déjà relue dans round2. Cette équivalence n'est pas notre résultat. Pour une preuve positive, il faut, pour chaque C fixé, une infinité de degrés d sans témoin d'ordre ≤L(d)+Cd. Exclure seulement un ordre exact n'implique pas cette assertion ; l'ensemble des ordres possibles n'est pas un intervalle connu. Une contradiction valable pour tous les d serait fausse : les graphes de polarité donnent M(q)≤q²+q+1=L(q)+2q pour toute puissance première q.

Le lemme irrégulier de la passe précédente donne x_v=deg(v)−d, 0≤x_v≤floor(e/(d−1)). Pour e=Cd, il borne les écarts par une constante mais ne les annule pas. Son seuil de régularité est e<d−1. Il ne suffit donc pas à remplacer tous les graphes de petit excès linéaire par des graphes réguliers. Les graphes de polarité d=q, e=2q ont effectivement des degrés q et q+1. Toute preuve utilisant une réduction générale supplémentaire devra démontrer cette réduction ou citer une version auditée avec ses constantes.

Nous étudions ci-dessous la sous-classe d-régulière. Même la contradiction spectrale projetée pour cette sous-classe échoue au niveau des moments relâchés. Un obstacle à une méthode dans une sous-classe ne vaut pas une preuve pour la classe complète.

## Sources effectivement relues pour éviter les doublons

- Yu, reformulation, copie effective round2/reformulation.txt : l'équivalence limsup, le passage aux carrés et la suppression d'ordre exact sont déjà présents.
- Yu, [DOI10.5281/zenodo.24764746](https://zenodo.org/records/24764746), 3 décembre, copie round2/bound.txt : l'excès traité est **e=2**, donc B est une union de cycles. La classification cyclotomique, les traces signées et la dernière obstruction de demi-tour/rotation sont propres à cette structure. L'annonce de borne partielle n'est pas une preuve de la conjecture.
- [zach7036, R_C4_K1_51.md](https://github.com/zach7036/c4-star-ramsey/blob/main/R_C4_K1_51.md), récupéré à nouveau aujourd'hui : même matrice de défaut, Galois/sign-balance, puis test de normes pour une union de cycles. [NOTES.md](https://github.com/zach7036/c4-star-ramsey/blob/main/NOTES.md) contient les contraintes triangulaires et les blocs de distance pour le degré 7. Ces techniques et ces valeurs exactes ne sont pas de nouvelles découvertes ici.
- Lazebnik–Verstraëte, [On Hypergraphs of Girth Five](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v10i1r25/pdf), EJC10 (2003), R25, théorème2.1 : le nombre maximal de triples d'un hypergraphe 3-uniforme de Berge-girth≥5 atteint asymptotiquement n^(3/2)/6. Ainsi convertir les triangles en hyperarêtes ne fournit pas automatiquement une amélioration du terme dominant ; une stabilité avec contrôle du terme linéaire serait nécessaire. Ce résultat externe est contexte, pas une étape cachée de notre preuve.

Plus précisément, si toutes les arêtes d'un graphe d-régulier C4-libre appartiennent à un triangle, l'hypergraphe de ses triangles est linéaire et de Berge-girth≥5 : un Berge-triangle distinct d'une hyperarête ferait partager une arête à deux triangles, et un Berge-C4 donnerait un C4 du graphe. Il possède Nd/6 hyperarêtes. Le théorème2.1 donne exactement `d≤sqrt(N−3/4)+1/2`, soit **N≥d²−d+1**, notre borne initiale. Même cette borne hypergraphique plus précise, appliquée directement dans ce cas favorable, ne produit donc aucun gain d'excès.

## Contraintes régulières à satisfaire

Soit A la matrice d'adjacence d'un témoin d-régulier, N=L(d)+e, et B la matrice du graphe des paires sans voisin commun. Alors

`A²=(d−1)I+J−B`, `B 1=e 1`, `AB=BA`.

Les moments nécessaires sont

`tr A=0`, `tr A²=Nd`, `tr A⁴=N(2d²−d)`,

`tr B=0`, `tr B²=Ne`.

La formule du quatrième moment vient de la diagonale (A²)_vv=d et des exactement d(d−1) entrées hors diagonale égales à1 par ligne. Sur 1-perp, si μ est une valeur propre de B, les valeurs de A vérifient λ²=d−1−μ. Tout μ appartient à [−e,e]. Les triangles sont disjoints en arêtes et N(v) est un appariement :

`0≤tr A³≤Nd`.

Avec f_v le nombre de sommets à distance≥3 et t_v le nombre de triangles contenant v, l'identité locale est f_v=e−d+2t_v. Elle impose aussi

`tr A³ ≥ N max(0,d−e)`.

Ces deux inégalités sont seulement les conséquences **moyennées** ; les t_v réels sont des entiers et chaque sommet doit satisfaire l'identité. Le modèle suivant ne prétend pas réaliser ces données locales entières.

## Théorème : ces contraintes relâchées restent faisables pour e=Cd

Supposons d≥4 et `2≤e≤(d−2)²/2`. Posons

`N=d²−d+1+e`, `W=(N−1)/2`,

`m=−e/(N−1)`, `s²=N e(N−1−e)/(N−1)²`,

`μ_+=m+s`, `μ_−=m−s`, `a_±=sqrt(d−1−μ_±)`.

Le modèle joint a un atome principal (λ,μ)=(d,e), de poids1. Pour chacun des deux indices j∈{+,−}, il a deux atomes `(a_j,μ_j)` et `(-a_j,μ_j)` de poids respectifs

`w_j^+=(W−d/(2a_j))/2`, `w_j^-=(W+d/(2a_j))/2`.

Tous ces poids sont strictement positifs et leur total est N. Ils sont des **multiplicités réelles**, pas nécessairement entières : c'est volontairement une relaxation des conditions sur un graphe.

### Réalité, positivité et intervalles

On a 0<e<N−1, et s²<2e≤(d−2)². Donc a_j²>d−1−s>1. En outre N−1≥d, si bien que W>d/(2a_j), d'où la positivité des quatre poids. Pour borner |μ_j|, il suffit de s+e/(N−1)≤e. Après élévation au carré, cette condition est

`N(N−1−e)≤e(N−2)²`.

Elle suit de e≥2 et N≥7 : le membre de gauche est inférieur à N², et le membre de droite est au moins 2(N−2)²≥N². Les μ_j sont donc dans l'intervalle permis [−e,e]. Les λ_j satisfont exactement λ_j²=d−1−μ_j.

### Moments exacts

Chaque paire j a poids W et contribution signée à tr A égale à −d/2. Ainsi tr A=0. De plus

`e+(N−1)m=0`,

`e²+(N−1)(m²+s²)=Ne`,

ce qui donne les deux moments de B. En notant h=d−1−m, les moments pairs de A sont

`tr A²=d²+(N−1)h=Nd`,

`tr A⁴=d⁴+(N−1)(h²+s²)=N(2d²−d)`.

Toutes ces égalités sont des identités rationnelles après substitution des définitions ; aucune approximation asymptotique n'est utilisée. Enfin

`T:=tr A³=d³−dh=d³−d²+d−de/(N−1)`.

On obtient `Nd−T=de(1+1/(N−1))>0`, et T>0 puisque h<d. Pour la borne triangulaire inférieure si e<d,

`T−N(d−e)=e[N−d−d/(N−1)]≥0`.

Les deux contraintes triangulaires moyennées sont donc satisfaites.

Pour chaque C>0 fixé, e=floor(Cd) vérifie les hypothèses dès que d est assez grand. **Il n'existe donc aucune contradiction fondée seulement sur ces contraintes relâchées : moments de A jusqu'à quatre et de B jusqu'à deux, relation quadratique et bornes indiquées.** Cela ne dit rien d'une méthode exploitant davantage de moments (en particulier tr B³ et tr B⁴ ne sont pas imposés), la multiplicité entière, les conjugaisons de Galois, les entrées binaires ou les identités locales non moyennées. Aucune priorité bibliographique n'est revendiquée pour cette observation de relaxation.

## Deux autres ponts testés et rejetés

**Extrapoler e=2 à e=Cd.** Pour e=2, B est une union de cycles et son spectre est cyclotomique ; c'est l'ingrédient déterminant chez Yu/zach. Pour e=floor(Cd), son degré tend vers l'infini ; ni la liste des μ ni le test de normes cyclotomiques ne subsistent. Même une preuve excluant chaque e fixé avec un seuil d_0(e) ne prouve pas e/d non borné : il faudrait un contrôle uniforme dans le régime e≈Cd.

**Appliquer Bruck–Ryser directement à d−1.** La condition de plan projectif requiert une matrice d'incidence avec une intersection constante entre toutes les lignes distinctes. Ici les trous sont précisément B ; elle n'a pas cette propriété. Le graphe des arêtes du Petersen donne déjà un témoin d-régulier d=4,N=15,e=2, mais d−1=3 n'est pas somme de deux carrés. Même sans régularité, les graphes de polarité pour les primes q≡7(mod8) donnent d=q,e=2d et d−1≡6(mod8), également non somme de deux carrés. Cette famille existe pour une infinité de q (Dirichlet). Une assertion de Bruck–Ryser portant directement sur d−1 dans toute la bande e≤2d serait donc fausse. Il faudrait d'abord un vrai théorème de complétion en plan avec un autre paramètre, pas le supposer.

Une limitation arithmétique plus générale : fixons un module m et une classe a. Pour une infinité de primes q≡1(mod m), prenons s∈{0,...,m−1} tel que 1−s≡a(mod m), puis d=q−s. La même polarité donne

`(M(d)−L(d))/d ≤ 2(s+1)+s(s+1)/d ≤ 2m+o(1)`.

Ainsi chaque classe modulo un module fixé contient une infinité de degrés à excès normalisé borné. Une obstruction qui voudrait exclure **tous** les degrés assez grands de cette classe avec C>2m serait fausse. Cela n'empêche pas d'exclure une sous-suite dans la classe, ou d'utiliser un module croissant avec C ; cela interdit seulement le raccourci uniforme à congruence fixée.

## Bilan de l'attaque

Le mécanisme recherché pour une preuve n'a pas émergé. Le lemme irrégulier ne donne pas la réduction régulière dans la bande utile ; les traces relâchées admettent le modèle explicite ci-dessus ; le calcul cyclotomique de petit excès n'est pas uniforme ; l'obstruction de plan projectif n'est pas transférable telle quelle. Ce sont des obstacles documentés, pas un argument que la conjecture serait inaccessible ou fausse.

Une suite utile exigerait un nouvel ingrédient précis, par exemple un théorème de stabilité/complétion pour les graphes à excès Cd avec constantes uniformes, ou une contrainte intégrale/Galois qui exclut la relaxation pour une suite d. Aucun de ces ingrédients n'est démontré ici. Aucun nouveau grand calcul ni classification finie n'est lancé pour masquer ce manque.

Contrôle : check_moment_model.py vérifie les identités et les inégalités sans nombres flottants sur plusieurs échelles et valeurs de C. La preuve ci-dessus est le résultat général ; le script ne la remplace pas. Aucune résolution, prime réclamée, publication ni contact externe.
