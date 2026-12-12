# Campagne8 #86 : un produit linéaire-quadratique avec offset affine

12 décembre 2026. **Résultat principal : théorème en toute dimension pour la classe q_i=L_i Q_i+ell_i**, avec L_i,ell_i affines, Q_i quadratique de rang arbitraire, et graphe positif C4-libre. Sa densité limite supérieure est≤1/2. La preuve est dans PROOF.md, avec borne finie explicite sur le nombre de directions p_i>1/2+delta pour chaque delta fixé. Il ne s'agit pas d'une preuve pour tous les cubiques ni pour le problème Erdős86 sans restriction. Aucune nouveauté bibliographique ou prime n'est revendiquée.

## Ce qui change depuis les ateliers précédents

Le résultat round5 exigeait une perturbation dépendant d'un nombre borné de parités ajoutée à une phase quadratique. Le produit L_i Q_i peut avoir une dimension de support de Fourier arbitrairement grande avec un biais positif fixé : il n'est pas couvert par ce contrôle individuel. Round6/7 avaient des hypothèses d'alignement ou de faible interaction des contrôles ; elles ne sont pas insérées ici.

La nouvelle preuve fait un Ramsey à quatre couleurs sur les DEUX coefficients croisés des portes affines L_i. Sur un ensemble homogène :

- type00 : les portes sont constantes sur chaque fibre, donc retour au théorème quadratique fini déjà prouvé ;
- type11 : les arêtes positives de mauvaise branche forment un appariement, donnant sum p_i≤m/2+1 ;
- types triangulaires01/10 : une mauvaise branche positive tardive exige que toutes les portes précédentes valent1 ; leur rang triangulaire donne une queue géométrique et sum p_i≤m/2+3/2−2^(−m+1).

La première porte du cas triangulaire est expressément traitée comme constante, et non équilibrée. Les constantes affines quelconques sont permises. Les fibres ne sont pas supposées individuellement à biais positif : la moyenne uniforme ramène exactement les densités directionnelles originales.

L'extension avec ell_i affine vient d'une trichotomie proposée par le coordinateur puis vérifiée ici. Sur L_i=0, ell_i est soit0 (produit pur), soit1 (direction non haute), soit affine non constante et donc équilibrée. Dans ce dernier cas, un biais de signe>2delta force un biais quadratique>4delta sur L_i=1 ; la branche se réduit à un nombre borné de parités et se recolle à la branche affine avec L_i et ell_i. Le théorème ancien de sunflower traite cette classe séparément. Remplacer ell_i par un OFFSET QUADRATIQUE quelconque invaliderait précisément cette trichotomie : aucun tel passage n'est revendiqué.

## Littérature primaire et recherche bornée

- [Haramaty–Shpilka, arXiv0908.2853, Theorem1](https://arxiv.org/pdf/0908.2853), relu : le biais cubique sur un corps premier, y compris F2, fournit une somme bornée de produits linéaire×quadratique avec un résidu dépendant d'un nombre borné de formes linéaires. Il ne fournit ni un produit UNIQUE pour tous les cubiques, ni l'offset affine requis ici, ni l'indépendance des évaluations. Notre théorème est donc une sous-classe réelle de cette structure, pas un corollaire couvrant tous les cubiques.
- [Zhou, Ma, Yang, Ren, Yang, Li, arXiv2611.27284v2](https://arxiv.org/abs/2611.27284), notice primaire relue : révision du29 novembre2026, borne inconditionnelle annoncée<0.59088405 par inégalités de faces et extensions enracinées. Notre argument ne modifie pas cette borne générale.
- [Baber, arXiv1201.0209v2](https://arxiv.org/abs/1201.0209), notice primaire consultée : antécédent de bornes par flag-algebras. Aucun nouveau calcul de certificat général lancé ici.

Les notes round5/beyond-quadratic et round7/alignment ont été relues, et une recherche rg a évité de représenter leur exemple à biais décroissants comme un nouveau contre-exemple à seuil fixé. Nous ne relançons pas les recherches de densité dans les familles all-odd/prefix-suffix exclues : la famille ci-dessous sert exclusivement à réfuter un raccourci structurel précis.

## Réfutation graphique, à biais FIXÉ, d'un contrôle individuel de support

Une observation de jauge réalise n'importe quelle fonction P(w) dans une direction d'un VRAI graphe C4-libre. Sur les coordonnées t,w, partons des phases canoniques `ell_i=sum_(j<i)x_j`, toutes courbures de carré égales à1 dans F2. Appliquons la jauge de sommet `R=tP(w)`. La direction t a alors exactement phase P ; toutes les courbures restent impaires, donc les graphes des deux signes sont C4-libres. Si P est cubique, R est de degré≤4 et toutes les phases d'arête restent de degré≤3.

Prenons `P_r=z sum_(a=1)^r u_a v_a` et n=2r+2, dans l'ordre t,z,u1,v1,... . Ce P_r était déjà l'obstruction fonctionnelle de round5. La nouveauté du contrôle présent est sa réalisation graphique à biais fixé dans TOUTES les faces, pas son existence comme fonction. Après inversion constante du signe de la direction u1, les biais de signe exacts sont

`mu_t=(1+2^(−r))/2`, `mu_z=(1−2^(−r))/2`,

`mu_u1=mu_v1=1/4`, toutes les autres directions équilibrées.

Ainsi quatre directions ont densité≥5/8 pour tout r, la direction t a densité≥3/4, et

`p(H_n)=1/2+3/(4n)`.

Le support de Fourier de la direction t engendre une dimension2r+1. Preuve déjà donnée fonctionnellement round5 : P_r n'a aucune période additive non nulle (une translation de z laisse le terme quadratique non dégénéré ; sans translation de z, son polaire force la translation w à être nulle). Or une fonction d'un espace de parités V est invariante par V-perp. Donc même C4-freeness graphique, degré cubique et biais directionnel FIXÉ n'imposent pas une dimension de support individuelle bornée.

Cela ne réfute PAS l'alignement des seules directions hautes : ici elles sont seulement quatre et peuvent être contrôlées par un nombre borné de formes. Cela ne donne pas non plus une densité limite>1/2. Le mécanisme de jauge est classique et n'est pas présenté comme une nouvelle construction dense. Une annexe de limite explique aussi pourquoi une proximité unate automatique ne peut être supposée ; elle ne sert pas à la preuve principale.

## Contrôles exacts et limites

verify.py : PASS, 2 688 affectations d'arêtes de mauvaise branche dans les trois patrons et toutes les constantes surQ3 (792 admissibles), 28 672 cas de trichotomie d'offset affine, les256 fonctions prescrites sur une direction deQ4, et la famille à biais fixé r=1..4 jusqu'àQ10. Toutes les faces de ces graphes ont courbure impaire, la formule de densité et les biais sont exacts, les phases ont degré≤3 et le rang du support Walsh de la direction prescrite est vérifié. Les104 fonctions unates sur trois variables contrôlent seulement l'ingrédient de l'annexe. Mono-CPU BelowNormal, arithmétique entière/rationnelle, aucun grand balayage.

La preuve générale est symbolique et ne découle pas de ces dimensions finies. L'input fini quadratique/sunflower déjà relu demeure une dépendance explicite. Pas de preuve pour une somme de deux produits, un offset quadratique général, tous les cubiques ou des graphes sans hypothèse structurelle. Aucun compte, contact, dépense, PR, site ou publication modifié depuis cet atelier.
