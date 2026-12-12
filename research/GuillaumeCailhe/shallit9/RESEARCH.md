# Troisième cible : Shallit nº9, offre historique £50

**Cible réelle et encore ouverte dans la source de son auteur du10 décembre2026.** L’offre personnelle £50 figure dans les slides originales de2014. Sa disponibilité actuelle et sa procédure de paiement ne sont pas reconfirmées : aucune règle détaillée d’IA, d’arbitrage ou de paiement n’a été trouvée. Le dossier ne promet pas un encaissement. La politique Combinatorics Foundation relative aux prix d’Erdős ne s’applique pas à cette offre.

La fiche structurée est `target.json`. [Slides officielles](https://cs.uwaterloo.ca/~shallit/Talks/bc4.pdf), page35 pour l’offre et page32 pour le déterminant décalé ; PDF téléchargé de401109octets, extraction des deux pages et capture `shallit9-offer.png` personnellement inspectée. La [page des conférences du sponsor](https://cs.uwaterloo.ca/~shallit/talks.html) date la conférence du10 avril2014 à Loughborough et signale des paiements pour d’autres problèmes. Cette dernière information ne reconfirme pas la disponibilité de ce prix.

## Énoncé exact et veille récente

Soit a le point fixe commençant par1 du morphisme μ :1→12,2→23,3→14,4→32. On demande si

    D(k,n)=det(a[k+i+j])_(0≤i,j<n) ≠0 pour tout k≥0,n≥1.

Une seule matrice singulière **sur les entiers** réfuterait l’énoncé ; un résidu nul modulo p ne suffit pas.

[Cora Shallit et Jeffrey Shallit, arXiv2612.10148v2,10 décembre2026](https://arxiv.org/html/2612.10148v2#S4), §4, mentionnent explicitement ce candidat comme encore non prouvé. Ils annoncent une vérification pour k+n≤20000, et pour tous les décalages lorsque n≤4000. Leur nouvelle construction sur8 puis7 entiers, ainsi que la solution antérieure sur3 réels, ne résolvent pas ce candidat à4 valeurs. Les petites expériences de2014 ne sont donc pas l’état actuel des vérifications.

## Certificat fini et contrôles indépendants

`hankel_scan.py` utilise l’identité entière de Desnanot–Jacobi

    D(k,n+1)D(k+2,n−1)=D(k,n)D(k+2,n)−D(k+1,n)².

Une récurrence modulo un nombre premier, tant que tous les dénominateurs précédents sont non nuls, produit exactement les résidus des déterminants entiers. Chaque résidu non nul prouve donc la non-nullité du déterminant correspondant. Un inverse de produit par ligne donne tous les inverses nécessaires ; aucune arithmétique flottante n’intervient.

Le scanner s’arrête aux résidus nuls pour éviter une division invalide, et les étiquette comme simples candidats. Ce comportement ne constitue pas la fin de l’enquête : ils doivent être testés avec une autre arithmétique.

Premier essai : préfixe65536, ordres≤16384, module2147483647. Les805322752 déterminants du domaine fini sont certifiés non nuls, en61.19s. Ce domaine ne couvre pas tous les décalages infinis aux ordres élevés.

Deuxième essai : préfixe409600, objectif ordres≤8192 pour tous les décalages par le lemme suivant. Au module2147483647, tous les ordres≤7670 passent ; trois résidus nuls apparaissent à l’ordre7671, aux décalages94791,160327,291399. **Ce ne sont pas des contre-exemples.** Vérification par second module et continuation prévues dans le journal et les fichiers de résultats.

Le second module2147483629 a maintenant terminé :3288342528 résidus non nuls, ordres≤8192,224.08s. Les trois candidats modulaires précédents sont donc **des faux positifs démontrés**. Le certificat `scan-all-shifts8192-second-coverage.json`, produit par `coverage_certificate.py`, applique le lemme de langage et établit D(k,n)≠0 pour tous k≥0 et1≤n≤8192. C’est une borne finie plus grande que4000 annoncée dans la source citée ; sa priorité bibliographique globale n’est pas certifiée et elle ne règle pas le problème infini.

Le grand essai de longueur1638400 et ordre32768 est **terminé** au module2^61−1 :52613382144 résidus non nuls, en2000.47s (33min20s), un CPU BelowNormal, pic mémoire217436160octets (207.36MiB). Exit code0. Son résultat final est `scan-all-shifts32768.json` ; `scan-all-shifts32768-coverage.json` applique la preuve de langage et certifie D(k,n)≠0 pour **tous k≥0 et1≤n≤32768**. Le problème pour tous les ordres demeure ouvert. Aucune prime n’est gagnée par cette borne finie.

`check_scan.py` compare390 cellules31bits et156 cellules61bits avec une élimination de Bareiss entière indépendante (ordres2 à40), et contrôle un cas singulier réel ainsi qu’un entier non nul divisible par le module. Les préfixes sont aussi vérifiés via l’automate de décimation, indépendamment de la substitution explicite. Tous ces tests passent.

## Réduction prouvée de tous les décalages à un préfixe fini

Les9 bigrammes légaux sont12,14,21,22,23,31,32,41,42. Preuve : commencer par les quatre images de lettres (toutes les lettres apparaissent), puis fermer sous la jonction dernière(μ(a))première(μ(b)). La fermeture est exactement cette liste. Elle est incluse dans le langage du mot car chaque étape provient de l’image d’un bigramme déjà légal ; elle contient tous les bigrammes puisque toute paire se trouve à l’intérieur d’une image ou traverse une jonction. Les neuf apparaissent dans le préfixe de longueur25.

Si L=2^t et ℓ≤L+1, chaque facteur de longueurℓ traverse au plus deux blocs μ^t(a),μ^t(b), donc apparaît dans μ^t(ab) pour un bigramme légal. Toutes ces images se trouvent dans μ^t(préfixe25), qui est le préfixe de longueur25L du mot infini. Ainsi vérifier les déterminants représentés dans ce préfixe jusqu’à n avec2n−1≤L+1 couvre **tous** les décalages k≥0 pour ces ordres. Pour n≤8192, L=16384 et25L=409600 suffisent ; pour n≤32768, L=65536 et25L=1638400 suffisent.

Ce lemme standard de facteurs de morphisme donne une couverture mathématique, et ne transforme pas une borne finie en preuve pour tous les ordres.

## Attaque par décimation2-adique et Hankels auxiliaires

Posons E=(1,2,1,3), O=(2,3,4,2), vus comme fonctions sur les lettres1,2,3,4. Alors a(2j)=E(a(j)), a(2j+1)=O(a(j)). Pour toute fonction F sur ces lettres, notons H_F(k;m,r) la matrice rectangulaire de coefficients F(a(k+i+j)). Les matrices carrées H_F(k;m,m) sont notées H_F(k,m).

Réordonner lignes et colonnes par parité donne les identités exactes :

    H_a(2k,2m) ≃ [[H_E(k,m), H_O(k,m)],
                   [H_O(k,m), H_E(k+1,m)]],
    H_a(2k+1,2m) ≃ [[H_O(k,m), H_E(k+1,m)],
                     [H_E(k+1,m), H_O(k+1,m)]].

Pour2m+1, les blocs pairs ont taille m+1 et les impairs taille m, avec la même règle d’indices. La permutation simultanée des lignes et colonnes ne change pas le déterminant.

Il existe exactement79 fonctions de sortie dans le2-kernel du mot, obtenues par F→F∘E et F→F∘O. La clôture et les chemins sont conservés dans `kernel-output-maps.json` et `kernel-constants.json` ; les4 lettres apparaissant dans le mot, deux fonctions distinctes donnent bien deux suites distinctes.

Cette famille inclut des constantes :

    a(64j+12)=1 ; a(128j+25)=2 ;
    a(256j+51)=3 ; a(512j+103)=4.

Les égalités résultent de la composition des fonctions sur les quatre lettres, donc valent pour tout j, et pas seulement les termes testés. Les déterminants auxiliaires des suites constantes sont nuls dès l’ordre2. Une induction qui affirmerait la non-nullité de toutes les familles du kernel est donc impossible. Ces sous-suites arithmétiques ne sont pas les Hankels contigus de l’énoncé : ce ne sont pas des réfutations.

Autre obstruction : les blocs ne commutent pas. Dès k=0,m=2,

    A=H_E(0,2)=[[1,2],[2,2]], B=H_O(0,2)=[[2,3],[3,3]],
    AB−BA=[[0,−1],[1,0]].

La formule abusive det[[A,B],[B,C]]=det(AC−B²) donne7 pour le premier cas4×4, alors que D(0,4)=2 exactement. Une fermeture valable doit donc inclure des déterminants couplés/bordés ou utiliser des opérations unimodulaires justifiées ;79 sorties ne donnent pas automatiquement79 récurrences scalaires fermées.

Le sondage entier `structural_probe.py` vérifie49280 cellules non nulles, jusqu’à l’ordre128 dans le préfixe512. Les valuations2-adiques croissent déjà jusqu’à63 à l’ordre128. Des témoins détaillés pour2,3,5,7,11 sont sauvegardés. Ils ne prouvent pas une loi générale de valuation. L’identité supplémentaire E(a_j)+O(a_j)=5−2·1_(a_j=1) montre une complémentarité modulo2, mais n’élimine pas les familles singulières et les termes de bord.

## Préparation d’une preuve de singularité finie si un candidat apparaît

`kernel_candidate.py` propose un noyau via Berlekamp–Massey moduloM61, contrôle le produit matriciel moduloM61, tente les coefficients entiers centrés puis une reconstruction rationnelle bornée, et vérifie **chaque ligne sur les entiers**. Il ne déclare un contre-exemple que si un vecteur entier non nul annule réellement toute la matrice. Un échec de reconstruction est inconclusif ; davantage de modules ou une autre normalisation peuvent être nécessaires.

Contrôles :510 matrices comparées à Bareiss,56singulières ; un faux positif modulaire de déterminant entierM61 rejeté ; un vrai noyau nécessitant la normalisation rationnelle−3/2 reconstruit et vérifié. Le grand faux positif31bits à(k,n)=(94791,7671) n’a aucun noyau moduloM61 (environ6s avec démarrage Python). Aucun candidatM61 n’est apparu dans le grand run.

## Précautions d’arithmétique et de charge

Le module31bits permet les produits natifs signés64bits sans dépassement. Pour2^61−1, `mul61` décompose chaque opérande en base2^31 : produits bas, croisés et hauts sont recombinés en utilisant2^61≡1. Chaque intermédiaire est strictement inférieur à3·2^61<2^63. Les10081 tests de multiplication et100 inverses sont comparés aux entiers arbitraires Python ; Lucas–Lehmer certifie le module premier. Ce backend doit être utilisé pour le grand essai afin de réduire les faux positifs modulaires.

Plus précisément, pour a=a0+2^31a1 et b=b0+2^31b1, posons u=a0b0, v=a0b1+a1b0, w=a1b1. Un représentant congruent au produit est (u mod2^61)+⌊u/2^61⌋+2^31(v mod2^30)+⌊v/2^30⌋+2w. Les trois produits u,v,w sont respectivement<2^62,<2^62,<2^60. Leur recombinaison est<3·2^61. Une réduction binaire puis au plus une soustraction du module suffisent.

Tous les scanners et sondages numériques sont limités à un seul processeur logique et priorité BelowNormal, avec threads numériques fixés à1. Les dépendances locales (`vendor/`, NumPy installé et Numba/llvmlite isolés) sont des outils de travail, pas des pièces à publier. Aucun tiers contacté ; aucune soumission ni prime revendiquée.

La source effectivement exécutée du grand run est conservée dans `hankel_scan_before_cli_guard.py`, SHA2560783bff72ae83e8a908f9beedd5cffff42441f8f8224dc53d1f04b607173d8d1. Une gardeCLI `prime>4` a été ajoutée ensuite, sans modificationAST des fonctions arithmétiques. La version courante rejette donc les modules2/3 initialement incompatibles avec les quatre symboles ; cela n’affecte aucun des modules utilisés dans les résultats ci-dessus. L’audit indépendant par un autre agent comprend192comparaisons gaussiennesM61 avec générationMSB et shifts128bits (dossier voisin `shallit-audit/`).
