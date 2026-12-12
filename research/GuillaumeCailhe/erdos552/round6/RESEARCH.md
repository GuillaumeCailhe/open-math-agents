# #552(ii), round6 : intégralité, Galois et une barrière géométrique certifiée

12 décembre 2026. **Pas de preuve de la question primée.** Nous ne répétons pas le modèle à multiplicités réelles de round5. Le résultat de cette passe est une famille infinie de données spectrales à multiplicités **entières**, avec un vrai graphe de défaut, qui passe les contraintes Galois et les moments entiers de tous ordres, mais dont la réalisation binaire est impossible pour une infinité de paramètres par un argument géométrique de Bruck–Ryser. Cela isole la différence entre données spectrales intégrales et existence d'une matrice d'adjacence. La complétion sous l'hypothèse de défaut en cliques était déjà démontrée dans round4 ; aucune nouveauté n'est revendiquée pour elle, pour les polarités ni pour Bruck–Ryser.

## Objectif et antécédents lus

Pour M(d), minimum d'ordre d'un graphe C4-libre de degré minimum≥d, et L(d)=d²−d+1, la cible est `limsup (M(d)−L(d))/d=∞`. L'équivalence au prix #552(ii) est de Yu, DOI10.5281/zenodo.24722918. Pour chaque C fixé il faut exclure **toute** la bande d'ordres [L(d),L(d)+Cd] pour une infinité de d, pas seulement un ordre et une structure de défaut particulière.

Lus avant cet essai : round5/prize-fallback/proof-attempt/attempt.md (relaxation de quatre moments A et deux moments B) ; round4/ramsey552/RESEARCH.md (obstruction de réparation depuis polarités, complétion conditionnelle, contre-exemple q=7 au défaut en cliques et fenêtre insuffisante de stabilité He–Ma–Yang). Le seuil de régularité e<d−1 ne s'étend pas à toute la bande Cd. Les résultats ci-dessous concernent explicitement des témoins réguliers d'un ordre fixé et avec un défaut imposé.

## Proposition : données spectrales intégrales mais géométriquement impossibles

Pour chaque d pair≥4, définissons

`N=d²−1`, `e=d−2`, `a=(d²−d−2)/2`.

Prenons comme vrai graphe simple de défaut `B=(d+1)K_(d−1)`. Son spectre est

`e` de multiplicité d+1 et `−1` de multiplicité 2a.

Les données candidates pour A sont

`d` de multiplicité1, `−1` de multiplicité d, `+sqrt(d)` et `−sqrt(d)` de multiplicité a chacune.

Sur le vecteur constant on associe (lambda,mu)=(d,e). Sur les d autres dimensions de l'espace propre mu=e, on associe lambda=−1. Sur l'espace mu=−1, les deux signes de sqrt(d) ont même multiplicité. Chaque dimension satisfait donc exactement la relation spectrale de

`A²=(d−1)I+J−B`.

Cette assertion est une relation entre **données propres jointes** sur des espaces abstraits ; elle ne prétend pas construire A à entrées0/1 ou à diagonale nulle dans la base des sommets de B. Cette distinction est essentielle.

Les polynômes caractéristiques formels sont

`chi_A(x)=(x−d)(x+1)^d (x²−d)^a`,

`chi_B(x)=(x−e)^(d+1)(x+1)^(2a)`.

Ils sont dans Z[x], avec toutes les multiplicités positives entières. Si d n'est pas un carré, les deux conjugués ±sqrt(d) sont équilibrés ; si d est un carré, les valeurs propres sont entières. Les conjugaisons de Galois et l'intégralité des multiplicités ne donnent donc aucune contradiction. B n'est pas un graphe hypothétique : c'est l'union de cliques définie ci-dessus.

Pour k≥1, les traces candidates de A valent

`T_k=d^k+(-1)^k d + (2a d^(k/2) si k est pair ; 0 sinon)`.

Elles sont des entiers à **tout ordre**, avec T_1=0 et T_k≥0. En particulier

`T_2=Nd`, `T_3=Nd`, `T_4=N(2d²−d)`.

T_3/6=d(d−1)(d+1)/6 est entier. Localement, une réalisation devrait avoir exactement d/2 triangles par sommet, entier puisque d est pair ; tous les degrés du défaut et toutes les distances locales requises ci-dessous sont entiers. Le nombre de5-cycles déduit du moment5 serait

`[T_5−5(d−1)T_3]/10 = d(d−1)(d−2)(d−3)(d+1)/10`,

également entier et non négatif. Les traces de B sont celles d'un vrai graphe, donc satisfont bien tous ses moments et toutes leurs divisibilités propres à B. Ce certificat est strictement plus intégral que la relaxation réelle précédente.

### Pourtant aucune réalisation quand d≡6(mod8)

Supposons qu'un graphe d-régulier C4-libre d'ordre N ait ce défaut B. Ses groupes C_i ont taille d−1. Commutation AB=BA implique un nombre entier k_ij de voisins dans chaque groupe C_j, constant sur C_i ; le quotient K est symétrique et K1=d1. Les sommes par blocs de la relation quadratique donnent

`K²=I+(d−1)J`.

Sur la diagonale, sum_j k_ij²=d ; la somme de la ligne est aussi d. Puisque k_ij≥0 est entier, tous sont0 ou1 : K=J−P pour une matrice de permutation symétrique P. Les groupes ont taille impaire car d est pair. Un degré interne1 serait un appariement parfait d'un ensemble impair ; donc k_ii=0 et P=I.

Ajoutons un sommet a_i adjacent à tout C_i, un sommet z adjacent à tous les a_i et une boucle sur chaque a_i. La matrice symétrique binaire obtenue C a ordre d²+d+1, somme de ligne d+1 et satisfait

`C²=dI+J`.

Vérification des paires : deux anciens sommets d'un même groupe n'avaient aucun voisin commun et gagnent a_i ; deux groupes distincts avaient déjà un voisin commun et n'en gagnent pas ; un ancien sommet de C_i et a_j ont un voisin commun dans C_j si i≠j, ou la boucle a_i si i=j ; les autres paires passent par z ou le a_i approprié. C est une matrice d'incidence de plan projectif d'ordre d. C'est exactement le pont déjà établi dans round4, réécrit pour préciser où l'intégralité des **entrées** intervient, au-delà du spectre.

Pour d≡6(mod8), d≡2(mod4) et d n'est pas une somme de deux carrés (les carrés modulo8 valent0,1,4). Le théorème original de Bruck–Ryser interdit donc ce plan. Il y a une infinité de tels d, et le défaut e/d=1−2/d reste borné et tend vers1.

**Conclusion de la proposition.** Les polynômes caractéristiques et données propres jointes ci-dessus satisfont intégralité/Galois et tous moments entiers pour chaque d pair, mais ne peuvent être réalisés par le graphe voulu pour chaque d≡6(mod8). Une méthode utilisant seulement ces conditions spectrales ne peut donc certifier la faisabilité, ni remplacer la géométrie d'incidence. Cette conclusion porte sur la suffisance de ces données ; elle ne prouve pas que toute approche spectrale enrichie serait vouée à l'échec.

## Ce que cela apporte, et ce que cela n'apporte pas à la prime

La non-existence obtenue exige l'**hypothèse très forte** B=(d+1)K_(d−1) et le seul ordre N=d²−1. Elle n'exclut ni d'autres défauts au même ordre, ni d'autres ordres dans une bande Cd, ni les graphes irréguliers. Round4 possède déjà un témoin externe q=7,N=48 dont le défaut n'est pas en cliques ; on ne peut donc insérer l'hypothèse de complétion gratuitement. Un argument de stabilité forçant ces cliques dans toute la bande serait un nouveau théorème substantiel, non établi ici.

Le théorème de stabilité primaire He–Ma–Yang, arXiv:1912.00986, déjà examiné round4, exige une proximité en nombre d'arêtes qui manque par un terme d'ordre d² sous la seule hypothèse de degré minimum. Le résultat récent de Garbe, [arXiv:2611.26037](https://arxiv.org/abs/2611.26037), consulté dans cette passe, concerne des graphes de **girth au moins7 ou11**. Un graphe C4-libre peut contenir des triangles ; même sans triangle il n'a que girth≥5. Aucune transformation préservant les degrés et le coût d'ordre au bon niveau n'a été démontrée. Son amélioration additive ne peut donc pas être importée comme une borne sur M(d).

Les deux pistes testées (intégralité/Galois seuls ; transfert d'un nouveau Moore bound) n'apportent pas l'exclusion asymptotique requise. Le travail s'arrête à ce manque exact plutôt que relancer des classifications finies ou présenter un spectre formel comme un graphe.

## Contrôle exact et sources

`python work/prize-round6/ramsey-integrality/check_formal_spectrum.py` vérifie les identités pour 49 paramètres pairs de4 à100, et teste en supplément les nombres primitifs issus d'Ihara jusqu'à longueur40 : aucun échec de divisibilité ou de positivité. **Cette dernière vérification est finie et ne constitue pas un théorème tous ordres sur Ihara** ; l'intégralité de T_k pour tous k suit en revanche de la formule affichée, sans test. Aucun graphe recherché ou nouveau témoin prétendu.

Source arithmétique primaire effectivement lue : R.H. Bruck, H.J. Ryser, *The Nonexistence of Certain Finite Projective Planes*, Canadian J. Math.1 (1949),88–93, Theorem1 p.88, [DOI10.4153/CJM-1949-009-2](https://doi.org/10.4153/CJM-1949-009-2), [PDF éditeur](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2A2E0D91C8E872232A01C7519F14D705/S0008414X00028686a.pdf/the-nonexistence-of-certain-finite-projective-planes.pdf). Le théorème interdit les ordres1 ou2 modulo4 dont la partie sans carré a un facteur premier3 modulo4. Pas de citation textuelle longue reproduite.

Crédit du modèle géométrique réalisable pour d=2^k et de sa structure : Bachratý, résumé de thèse2021, proposition3.2.1(e), déjà primaire dans round4. La complétion ci-dessus reste le résultat conditionnel de round4 ; le présent certificat spectral explicite sert à auditer les limites d'une nouvelle approche, pas à revendiquer une découverte classique. Aucune priorité bibliographique revendiquée pour ces paramètres.

Statut final : conjecture ouverte dans ce dossier ; aucune prime gagnée ou demandée ; aucune publication, contact, dépense ou modification hors ramsey-integrality/.
