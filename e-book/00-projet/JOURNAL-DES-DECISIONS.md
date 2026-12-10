# Journal des décisions (chronologie)

Le détail mot pour mot est dans `conversations/HISTORIQUE-CONVERSATIONS.md`.

## 5 novembre 2026 — Démarrage
- Le client veut transformer 10 à 15 formations en e-books vendus comme produits digitaux, puis en vidéos pour les meilleurs.
- Règles fixées (voir CONTEXTE-PROJET.md) : français très simple, 55–80 pages, A4 + téléphone, 3 kits, lexique, chaque chapitre sur une nouvelle page, pas d'espaces vides, cas concrets, niveaux débutant/expert.

## 5–6 novembre — Livre 1 « Briser la peur d'importer »
- Recherches 01 à 05 (Alibaba, logistique/douane, paiements, produits/fournisseurs, familles de produits 2026) → `01-alibaba-briser-la-peur/recherches-du-livre/`.
- Livre écrit : 64 p. A4 / 129 p. téléphone, 32 illustrations (prompts ChatGPT, images contrôlées et corrigées), 3 kits, ZIP.
- Prix : ~~5 000~~ **3 900 F CFA** sur Chariow ; dans les pubs on dit « Commander maintenant » (pas « Chariow »).

## 6 novembre — Communication du livre 1
- Recherches 06 concurrence, 07 peurs de l'audience, 08 créatives qui vendent → `communication/recherches/`.
- 3 avatars : débutant perdu dans les vidéos TikTok ; vendeur du marché local qui a peur d'Alibaba ; importateur qui laisse le transitaire tout calculer (et se fait surfacturer).
- Stratégie : 3 vidéos (A transitaire, B grossiste, C débutant) × 3 accroches, voix off ElevenLabs « Hugo », motion design maison (engine.js + Playwright + ffmpeg), musique originale (music.py).
- Corrections client : désynchronisation voix/images corrigée, effets sonores baissés ; garder les 9 versions ; faire 3 vidéos « combinées » avec les 2 meilleures accroches :
  - A = « Ne paie plus jamais ton transitaire sans vérifier ce calcul » + « Ton transitaire calcule, toi tu payes, mais qui vérifie ? »
  - B = « Ton grossiste achète sur Alibaba. Pourquoi pas toi ?… » avec les personnages Kouamé (grossiste debout dans l'entrepôt) et Moussa (jeune homme assis sur un carton, inquiet)
  - C = « Tu ne manques pas de vidéos… tu manques d'un ordre » + « Arrête de regarder des vidéos… »
- Kit de lancement (page artifact) avec les 3 vidéos finales, plan Meta en 8 étapes, budgets (A 3 000 F/j, B 2 500, C 2 000) : `communication/06-kit-de-lancement.html`.
- 12 prompts visuels (V01–V07 boutique, P01–P05 pubs) : `communication/05-prompts-visuels-boutique-et-pubs.txt`. Le client les a générés — **pas encore envoyés pour contrôle**.
- Analyse honnête avant de payer la pub : couverture trop tardive, vidéos trop longues (40–51 s). Proposition : versions courtes 25–30 s + petit test (~22 500 F sur 3 jours). **Réponse du client en attente.** Lien de la page Chariow demandé, pas reçu.

## 6 novembre — Choix du prochain e-book
- 3 agents : demande par métier, problèmes par secteur, marché des produits digitaux → `00-choix-des-sujets/`.
- Mon top 3 : poulets, terrain, gestion de boutique. **Le client a choisi** : 1) Terrain et construction, 2) Élevage de poulets, 3) Créer son entreprise + financement — à étudier « de fond en comble », avec les vraies réalités, sans émotion.
- Pays : Guinée, Côte d'Ivoire, Sénégal, Cameroun, Bénin, Gabon, Togo, toute l'Afrique, et **surtout la diaspora** (Europe, Amérique, Canada) qui veut investir mais doute (famille pas fiable, agences arnaqueuses).

## 6–7 novembre — Enquête Terrain et construction
- 1ʳᵉ série : 7 agents (T1 à T6) — sites bloqués, quota épuisé, résultats partiels.
- Le client a ajouté les sites de presse dans les réglages réseau. Découverte : WebFetch refusé mais `curl` fonctionne.
- 2ᵉ série : T7 Guinée complet, T8 frais + procuration, T9/T11 chantier, T10 vérification des faits + voix de la diaspora.
- Synthèse + plan du livre proposés → `02-terrain-construction/SYNTHESE-ENQUETE.md` et `PLAN-DU-LIVRE.md`.
- Questionnaire d'interviews donné au client.

## 7 novembre — Sauvegarde
- Le client craint la fin de l'abonnement : tout est rangé dans le dossier `e-book/` (ancien `ebooks/`) sur GitHub, avec l'historique complet des conversations, pour qu'un autre agent reprenne exactement ici.

## 7 novembre — Retour du client sur le plan du livre 2
- Titre/sous-titre/couverture/couleurs provisoires ; pages et nombre de kits non fixés (selon le contenu) ; prix visé 9 à 20 $ (5 000 F jugé trop bas) ; tout doit être réel ; français très simple (niveau 10e année) ; mots expliqués en simple et en pro ; personnages Mamadou et Aïcha validés. Détail : `02-terrain-construction/PLAN-DU-LIVRE.md` (section « Décisions du client »).

## 7 novembre — Le client n'a pas les moyens de payer un avocat
- Le client (élève, jeune, sans moyens) ne peut pas payer de relecture juridique et exige zéro risque de poursuite.
- Proposition faite : **option B « faits réels anonymisés »** pour toutes les affaires qui touchent des personnes (sans pays, sans ville, sans nom, sans montant exact, sans source nommée : « dans un pays d'Afrique de l'Ouest, en 2026… », montants arrondis en ordre de grandeur), en gardant les **fiches pays** sur les lois et procédures (information publique, sans risque), et aucune mention de démolitions/décisions d'État nommées. Option A (pays + source, sans noms) jugée à risque très faible mais non nul. **En attente du choix du client.**

## 9 décembre 2026 — Livre 6 « 360 dans les mines »
- Cahier des charges reçu (guide des métiers de la mine, processus en 11 étapes avec validation entre chaque étape).
- Étape 1 livrée : audit + cartographie niveau 1 (8 domaines, 29 familles, 2 dimensions transversales) → `06-360-dans-les-mines/ETAPE-1-AUDIT-ET-CARTOGRAPHIE-NIVEAU-1.md`.
- Décisions attendues du client : pays prioritaires, mine artisanale (EMAPE) incluse ou non, ajouts/fusions de familles, relecteurs professionnels.
- Réponse du client : toute l'Afrique (pays très miniers), EMAPE exclue, 29 familles + F07/F15/F29/T2 validées, aucun relecteur professionnel (Claude seul responsable), minerais : or, bauxite, fer et tous les autres. Livre dense et ultra professionnel, 3 niveaux de langue, mises en situation à chaque chapitre. → 8 agents de recherche lancés (M1–M8).
- Enquête M1–M8 terminée : toutes les sources vues en extraits (réseau bloqué). Le client a approuvé l'ouverture de 54 sites officiels (OIT, USGS, ICMM, IFC, régulateurs, bases de lois, terminologie, référentiels métiers). Vague de vérification V1–V4 lancée.

## 10 décembre 2026
- Vérification V1–V4 terminée (environ 80 sources lues en entier ; nombreuses corrections des rapports M). V5 lancé (loi sud-africaine MHSA, Code du cyanure).
- Étape 4 livrée : cartographie niveau 2, environ 200 métiers et postes dans 29 familles + T1/T2, hiérarchie indicative (exemple ghanéen vérifié), faux amis. Décisions demandées : liste, fiches complètes pour environ 60 métiers clés, codes en annexe.
- Client : « Ok » → étape 4 validée avec les recommandations (liste conservée, ~60 fiches complètes + fiches courtes, codes en annexe, encadrés « grade ≠ autorité » et « lire une offre d'emploi »). Lancement de l'étape 6 (variantes) avec 4 agents W1–W4.
- Rapports W1–W4 reçus (postes confirmés, codes du travail de 9 pays, variantes site × minerai, habilitations par pays).
- Étapes 6-7 livrées : `ETAPE-6-7-CARTOGRAPHIE-NIVEAU-3-VARIANTES.md` (7 facteurs de variation, liste des métiers v0.2, matrices site et minerai, habilitations et codes du travail par pays, sous-traitance, tri général/pays/site/variante, limites). Décisions D1–D6 demandées au client.
- Client : « Ok, je valide, passe à l'étape 8 » → étapes 6-7 validées avec les recommandations D1–D6.
- Étape 8 livrée : `ETAPE-8-PLAN-DETAILLE-DU-LIVRE.md` (6 parties, 30 chapitres, 60 fiches complètes, 30 situations, 4 kits, ~150 images dont 25 schémas codés, sites fictifs Alpha/Bêta/Gamma, 4 personnages fictifs, ~250 p. A4). Décisions D1–D9 demandées.
- Client : « Ok, je valide, commence par la maquette » → plan (étape 8) validé avec D1–D9.
- Maquette v0.1 livrée (`06-360-dans-les-mines/maquette/`) : couverture, ouverture du ch. 3, fiche 26 « Conducteur de tombereau » (2 p.), situation 1. Charte anthracite + jaune sécurité, Inter + Charter. A4 5 p. et téléphone 14 p.
- Client : « Ok, je valide la maquette, passe au bloc 1 » → maquette validée.
- Bloc 1 v0.1 livré (`06-360-dans-les-mines/livre/`) : ouverture (avertissement, mode d'emploi, sites et personnages fictifs, parcours, sommaire) + chapitres 1 à 5 (dont 11 fiches minerais). Vérification par un agent indépendant contre les rapports V/W : aucune erreur franche, 23 points non sourcés ou imprécis corrigés (drague de GCO, tri aux rayons X, superviseur de salle d'or, références sud-africaines ajoutées…). A4 27 p., téléphone 77 p.
- Client : bloc 1 validé (« tu peux continuer les autres chapitres »). Demandes appliquées à tout le livre : encadré « L'essentiel à retenir » (résumé du chapitre) juste avant la checklist ; phrases clés en gras italique surlignées (classe `.cle`) ; vigilance renforcée sur les informations sensibles (sources publiques seulement, rien de confidentiel, aucune accusation, cas fictifs signalés — ajouté dans l'avertissement). Structure des 3 niveaux mélangés dans chaque chapitre conservée (choix du client).
- Bloc 2 v0.1 livré : partie 2, ch. 6 à 10 (carte des 29 familles, hiérarchie et personnes désignées par la loi, 4 étages des règles et C176, droits et devoirs comparés dans 8 pays, sous-traitance et coactivité). Entreprises citées seulement de façon anonyme (« une mine d'or de Mauritanie »…). Vérification par un agent indépendant : aucune erreur grave ni risque juridique, 14 points de précision corrigés. PDF cumulés blocs 1-2 : A4 48 p., téléphone 145 p.
- Client : « Ok, je valide le bloc 2, passe au bloc 3 » → bloc 2 validé.
- Bloc 3 v0.1 livré : partie 3, ch. 11 à 16 (chiffres ICMM 2023-2025 et MHSC, culture sécurité et presque-accidents ; 8 outils du quotidien ; 10 grands dangers avec contrôles critiques, en principes seulement ; santé : silice, bruit, chaleur, fatigue, produits chimiques, radon, tuberculose ; urgences, secours, lieux de l'accident, déclaration et enquête ; eau, poussière, résidus GISTM, fermeture, communautés). Encadrés « Ce que tu ne dois jamais faire en urgence » et « Les signes qu'une digue ne va pas bien » (sourcé : recueil OIT 2018, § 297). Vérification par un agent indépendant : aucun risque juridique, 17 points corrigés (paragraphes OIT 612-615 et 299, règl. sud-africaine 9.2 = mesurages et non protections, EoR pas forcément extérieur, citations SFI complétées, consignes de prudence renforcées sur les explosifs trouvés et les espaces confinés…). PDF cumulés blocs 1-3 : A4 70 p., téléphone 211 p.
- Client : « Ok, je valide le bloc 3, passe au bloc 4 » → bloc 3 validé.
- Bloc 4 v0.1 livré : partie 4, ch. 17 à 20 (21 postes d'entrée, âges minimums lus en Guinée et au Ghana, certificats par pays, contenu local et quotas d'emploi national, « expatrié régional », offre d'emploi fictive décortiquée ; premier jour de Mariam, induction, visite médicale, EPI, règles d'or, à qui poser ses questions ; durée du travail, repos et nuit comparés dans 8 codes du travail, camp, fatigue, femmes dans la mine, respect dans l'équipe ; progressions, certificats qui ouvrent l'encadrement en Afrique du Sud et au Ghana, rôle de chef, parcours fictif de Kwame). Encadré « arnaques au recrutement » non écrit, faute de source fiable (comme prévu au plan). Vérification par un agent indépendant : aucun risque juridique, 10 points corrigés (dérogations guinéennes au travail de nuit des femmes, art. 136.2 ; « young person » ghanéen = 18 à 21 ans ; obligation zambienne ; visite d'embauche et EPI non généralisés ; quotas guinéens à toutes les phases…). PDF cumulés blocs 1-4 : A4 83 p., téléphone 255 p.
- Client : « Ok, je valide le bloc 4, passe au bloc 5 » → bloc 4 validé.
- Bloc 5 v0.1 livré : ch. 21 (comment lire une fiche métier, d'où viennent les descriptions) ; ch. 22 domaine I (fiches 1 à 5 : directeur de mine et manager désigné, RH et recrutement, induction et formation, contrats et sous-traitants, liaison communautaire ; 32 fiches courtes) ; ch. 23 domaine II (fiches 6 à 13 : géologue de mine, technicien géologue, foreur de sondage, échantillonneur, technicien de labo, topographe, ingénieur des mines, géotechnique ; 17 fiches courtes). Descriptions appuyées sur les classifications CNP 2021 et O*NET (présentées comme repères, pas comme règles africaines), les lois lues et des offres d'emploi anonymisées. Vérification par un agent indépendant : 27 points corrigés (certificat sud-africain de directeur de mine, règl. 2.5.2.1 ; obligations ghanéennes du titulaire, règl. 33-34 et 36-37 ; L.I. 2177 = règlement explosifs ; codes CNP 12101 et 22101 ; OIT § 678 ; Côte d'Ivoire art. 29 complété ; 3 cas fictifs ajoutés…), dont 2 risques juridiques (employeurs potentiellement identifiables dans les fiches 4 et 5, formulations rendues générales). PDF cumulés blocs 1-5 : A4 117 p., téléphone 328 p.
- Client : « Ok, je valide le bloc 5, passe au bloc 6 » → bloc 5 validé. Bloc 6 = ch. 24 (domaine III-a), conformément à l'ordre de rédaction du plan (§ 10).
- Bloc 6 v0.1 livré : ch. 24 « Forer, tirer, extraire », fiches 14 à 25 + 10 fiches courtes. Fiches à risque (explosifs, fond, terrains) marquées « Risque élevé » et rédigées en principes seulement (aucune manœuvre, procédure des ratés renvoyée aux personnes certifiées). Sources : Ghana L.I. 2177 (explosifs) et L.I. 2182, règlements sud-africains (4.2, 4.4, 8.10.23, 14.1, 22.4), CNP 2021 et O*NET. Vérification par un agent indépendant : aucun risque juridique, 19 points corrigés (interdiction absolue de forer dans un fond de trou ; au Ghana seul le boutefeu charge ; règle sud-africaine 14.1 sur l'entrée au front reformulée ; surintendant = CNP 80010 ; mine captain distinct du surintendant ; renvois aux situations de la partie 6…). PDF cumulés blocs 1-6 : A4 143 p., téléphone 380 p.
- Client : « Ok, je valide le bloc 6, passe au bloc 7 » → bloc 6 validé.
- Bloc 7 v0.1 livré : ch. 25 (domaine III-b, fiches 26 à 32) et ch. 26 (domaine III-c, fiches 33 à 39), 24 fiches courtes. La fiche 26 reprend la fiche de la maquette, sans l'exemple d'un projet réel (règle d'anonymat). Sources : Ghana L.I. 2182 (circulation, convoyeurs, carburant au fond, air du fond, puits et machinistes, cyanure), règlement sud-africain 8.10.23, OIT 2018 § 414, CNP 2021 et O*NET. Vérification par un agent indépendant : aucun risque juridique, 17 points corrigés, dont un point de sécurité important (on n'entre jamais dans un air dangereux pour secourir : seule l'équipe de sauvetage équipée y entre, règl. 181(2)) ; licence sud-africaine des engins précisée ; doublons de fiches courtes retirés. PDF cumulés blocs 1-7 : A4 175 p., téléphone 445 p.
- Client : « Ok, je valide le bloc 7, passe au bloc 8 » → bloc 7 validé.
- Bloc 8 v0.1 livré : ch. 27 (domaine V, fiches 40 à 48), ch. 28 (domaine VI, fiches 49 à 56) et ch. 29 (domaines VII et VIII, fiches 57 à 60), 56 fiches courtes dont la famille F29 (projets). Fiches électricité, levage, pneus, secours et digues en principes seulement ; fiche sûreté prudente (calme, droits humains, Principes volontaires de 2000 cités de façon générale). Sources : Ghana L.I. 2182 (électricité, levage, consignation, soudage, secourisme, brigades de sauvetage, résidus, eau, vestiaires, stockage), règlements sud-africains 9.2, 16.5, 22.16, 24.7, OIT 2018 § 413-415, GISTM 8.5, 9.1 et 11.5, CNP 2021, O*NET, ESCO, OFO. Vérification par un agent indépendant : aucun point bloquant, aucun risque juridique, 30 points corrigés (renvoi consignation = ch. 12 ; périmètre exact de la règl. 523 ; « devrait » de l'OIT ; seuils de la règl. 9.2 ; employeur et manager désigné ; doublons d'appellations « pompiste », « mécanicien de locomotive », « banksman » ; fréquence « tous les jours » non sourcée retirée ; EoR = ingénieur attitré…). PDF cumulés blocs 1-8 : A4 226 p., téléphone 546 p.
