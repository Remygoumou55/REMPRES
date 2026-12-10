# Livre 6 « 360° dans les mines » — Audit 360 et relecture complète

Date : décembre 2026. Demande du client : relire tout le livre en expert, retirer ce qui n'est pas utile (répétitions,
tautologies, détails de faible valeur), corriger les fautes, vérifier que chaque lecteur y gagne, et ramener le livre
entre 200 et 250 pages.

## Résultat

| | Avant l'audit | Après l'audit |
|---|---|---|
| PDF A4 | 293 pages | **244 pages** |
| PDF téléphone | 762 pages | 705 pages |
| Mots (tout le livre, annexes comprises) | 91 192 | 85 189 (−6 000, −6,6 %) |

Les cadres d'images ont déjà leur place dans la mise en page : une image ajoutée prend la place de son cadre.
Comme les fiches se suivent sans saut de page imposé, une image peut décaler un peu la mise en page ; le nombre
de pages sera remesuré à l'intégration des images.

## Ce qui a fait gagner des pages

1. **Fiches métiers en continu** (environ 37 pages) : avant, chaque fiche commençait sur une nouvelle page et sa
   deuxième page n'était remplie qu'à 40 % en moyenne. Maintenant, la fiche suivante commence juste après ;
   l'en-tête de chaque fiche (bandeau, titre, image, « En simple ») reste toujours groupé.
2. **Glossaire sur deux colonnes** (3 pages) : 224 mots, 8 pages au lieu de 11. Le tableau des faux amis, recopié
   du chapitre 6, est remplacé par un renvoi.
3. **Relecture de tous les chapitres** (environ 9 pages) : 6 000 mots retirés.

Essai écarté : un texte plus petit (10,5 au lieu de 11 points) ne faisait gagner aucune page ; la taille actuelle,
plus confortable pour les débutants, est gardée.

## La relecture, partie par partie

| Partie | Mots retirés | Principales coupes |
|---|---|---|
| Ouverture, ch. 1 à 5 | −6,6 % | bloc « Trois chiffres » du ch. 1 (redisait le tableau) ; encadré bauxite du ch. 4 (doublon du ch. 5) ; deux lignes hors sujet du ch. 3 ; doublons entre chapitres remplacés par des renvois |
| Ch. 6 à 13 | −6,5 % | phrases redondantes ; encadrés « Erreur à éviter / Bonne habitude » qui répétaient l'essentiel ; citations anglaises doublant une traduction fidèle (articles gardés) |
| Ch. 14 à 21 | −5,8 % | redites avec les chapitres 2, 4, 5, 7, 8, 9 et 12, remplacées par des renvois ; ch. 21 réaligné sur les vraies rubriques des fiches |
| Fiches 1 à 32 (ch. 22 à 25) | −14,2 % | redite entre « En simple » et « Ce qu'il fait » ; puces fusionnées ; dangers réduits à leur nom avec renvoi aux ch. 13 et 14 ; codes en double avec l'annexe B |
| Fiches 33 à 60 (ch. 26 à 29) | −11,6 % | mêmes coupes ; listes de matériel et de contacts raccourcies ; morales répétées dans les cas fictifs |
| Ch. 30 (30 situations) et annexe C | retouches | 30 corrections (grammaire, redites, phrases plus nettes, cohérence des personnages) ; 4 corrections dans les repères par pays |

Gardé partout, sans exception : chaque règle avec son pays et son article, chaque chiffre avec sa source, la phrase
« À vérifier dans les procédures et consignes de votre site. », les encadrés « L'essentiel à retenir », les checklists,
les « Et si c'était toi ? », les étiquettes « Cas fictif », les phrases clés, les mots expliqués en bas de page, les
avertissements (sujets à haut risque en principes seulement), les 126 emplacements d'images et les 234 renvois de
pages. Aucun fait n'a été ajouté. Un outil de contrôle (`livre/check-src.py`) l'a vérifié sur chaque fichier.

Pourquoi pas plus de mots retirés : les chapitres étaient déjà serrés, et une grande partie du volume est faite de
règles sourcées, de tableaux de chiffres et des mots expliqués. Aller plus loin aurait fait perdre de l'information
utile au lecteur.

## Faits vérifiés ou corrigés pendant l'audit

- **Ghana, chef de poste « 45 ans au plus »** : vérifié dans le texte officiel, L.I. 2182, règl. 45(5)(b) : « not be
  more than forty-five years old ». Juste, gardé.
- **GISTM** (ch. 4) : présentée comme une norme volontaire à laquelle adhèrent des entreprises (et non comme une
  obligation légale) ; le terme *Engineer of Record* est traduit partout « ingénieur attitré ».
- **Mariam** : au ch. 5, le cas fictif parle désormais d'« une aide-laborantine », pour que Mariam reste partout la
  débutante d'Alpha.
- **« 4 textes » sur les sous-traitants** (ch. 8) : cohérent avec le ch. 10 (Ghana, Guinée, Mali, Burkina Faso).
- **Ch. 13** : « bermes » devient « merlons », comme le définit le tableau des mots du chapitre.

## Points restant à vérifier au contrôle qualité final (étape 11)

- Ch. 1 : rangs de 2024 à côté de productions estimées pour 2025 (années affichées, à harmoniser si possible).
- Ch. 8 : la source cite l'art. 18 de la C176, que le texte n'utilise pas ; liste des ratifications africaines de la C176.
- Ch. 9 : le point « obligation générale de sécurité » ne cite pas le Mali ni la RDC ; formulation sur la loi zambienne.
- Ch. 13 : seuil de 1 % de méthane (recueil OIT 2006).
- Ch. 17 : la source cite des règlements sud-africains (16.83, 16.88, 22.4) que le texte n'utilise pas.
- Ch. 19 : chiffre de 7,7 % de femmes lu seulement en extrait d'un rapport d'entreprise.
- Fiches 30 et 32 (Afrique du Sud) : « certificat d'État » sans numéro de règlement.
- Fiche 38 : le repère CNP 14400 décrit l'agent d'expédition plutôt que le conducteur de chargeur.
- Fiches 50 et 56 : « agent de sécurité » employé dans les deux, alors que le livre oppose sécurité et sûreté.
- Ch. 27 : la source cite l'OIT § 413 à 415, le texte n'utilise que les § 414 et 415.

## Ce que chaque lecteur y gagne (et les manques)

- **Celui qui n'est jamais entré dans une mine** : parties 1 et 4 (comment marche une mine, postes d'entrée, âges
  minimums, certificats, premier jour) ; « En simple » et mots expliqués partout.
- **Le nouveau et le travailleur en poste** : partie 3 (dangers, réflexes, droits), sa fiche métier, les 30 situations.
- **Le professionnel (chef, HSE, RH, formateur)** : règles par pays avec articles (parties 2 et 3, annexe C),
  sous-traitance, kits bonus.
- **L'expert** : sources avec niveau de preuve (annexe D), codes officiels des métiers (annexe B), variantes par pays.
- **Manques notés, rien ajouté sans source** : comment postuler et éviter les arnaques à l'embauche ; papiers à
  apporter le premier jour ; troubles musculo-squelettiques et vibrations main-bras ; faire valider son expérience ;
  peu de règles de pays francophones dans les fiches 33 à 60 ; peu de passerelles entre métiers.
