# Livre 6 — « 360 dans les mines » (titre de travail)

Guide pédagogique de référence sur le fonctionnement d'une mine et ses métiers (cahier des charges reçu le 9 déc. 2026, 17 sections, processus en 11 étapes avec validation du client entre chaque étape).

## État
| Étape | Contenu | État |
|---|---|---|
| 1 | Audit du projet | ✅ Livré (v0.1) — `ETAPE-1-AUDIT-ET-CARTOGRAPHIE-NIVEAU-1.md`, partie A |
| 2 | Cartographie niveau 1 (familles) | ✅ Première version livrée — même fichier, partie B (8 domaines, 29 familles, 2 dimensions transversales) |
| 3 | Validation du niveau 1 | ✅ Validé le 9 déc. 2026 (toute l'Afrique, EMAPE exclue, 29 familles + 4 ajouts, pas de relecteur → protocole qualité) — `DECISIONS-ET-PLAN-DE-RECHERCHE.md` |
| Enquête | 8 agents de recherche M1 à M8 | ✅ 8 rapports reçus (~49 000 mots) dans `recherches/`, mais sources vues en extraits seulement (réseau bloqué) |
| Vérification | V1 (textes internationaux), V2 (chiffres), V3 (lois nationales), V4 (métiers + glossaire) : ✅ terminés (~80 sources lues en entier). V5 (loi sud-africaine + Code du cyanure) : ✅ terminé |
| 4 | Cartographie niveau 2 (métiers et postes) | ✅ v0.1 livrée — `ETAPE-4-CARTOGRAPHIE-NIVEAU-2-METIERS.md` (~200 postes, hiérarchie, faux amis) |
| 5 | Validation du niveau 2 | ✅ Validé le 10 déc. 2026 : liste conservée ; fiche complète (20 rubriques) pour ~60 métiers clés, fiche courte pour les autres ; codes officiels en annexe ; encadrés « Le grade ne donne pas toujours l'autorité » et « Lire une offre d'emploi minière » |
| Variantes | W1 (postes, organigrammes), W2 (codes du travail), W3 (site et minerai), W4 (habilitations) | ✅ 4 rapports dans `recherches/` |
| 6-7 | Cartographie niveau 3 (variantes) + mise à jour de la liste (v0.2) | ✅ v0.1 livrée — `ETAPE-6-7-CARTOGRAPHIE-NIVEAU-3-VARIANTES.md` · ⏳ validation du client attendue |
| 6-7 (validation) | Validation de la cartographie complète | ✅ Validé le 10 déc. 2026 (« Ok, je valide ») |
| 8 | Plan détaillé du livre | ✅ v0.1 livrée — `ETAPE-8-PLAN-DETAILLE-DU-LIVRE.md` (6 parties, 30 chapitres, 60 fiches complètes + ~140 courtes, 30 situations, 4 kits, ~150 images, ~250 p. A4) · ⏳ validation du client (décisions D1–D9) |
| 8 (validation) | Validation du plan | ✅ Validé le 10 déc. 2026 (« Ok, je valide, commence par la maquette ») |
| 9 — Bloc 0 | Maquette (couverture, ouverture de chapitre, fiche métier, situation) | ✅ v0.1 — `maquette/` (build : `node e-book/06-360-dans-les-mines/maquette/build.mjs`) → `maquette/dist/*.pdf` (A4 5 p., téléphone 14 p.) · ✅ Validée le 10 déc. 2026 |
| 9 — Bloc 1 | Ouverture + Partie 1 (ch. 1 à 5 : la mine en Afrique, cycle de vie, types de mines, du rocher au produit, 11 fiches minerais) | ✅ v0.1 — `livre/` (build : `node e-book/06-360-dans-les-mines/livre/build.mjs`, `PHONE=1` pour la version téléphone) → `livre/dist/*.pdf`. Vérifié par un agent indépendant (23 points corrigés). · ✅ Validé le 10 déc. 2026 (+ résumé « L'essentiel à retenir », phrases clés surlignées) |
| 9 — Bloc 2 | Partie 2 (ch. 6 à 10 : carte des métiers, hiérarchie et autorité, origine des règles, droits et devoirs par pays, sous-traitance) | ✅ v0.1 — PDF cumulés `livre/dist/360-dans-les-mines-blocs-1-2-*.pdf` (A4 48 p., téléphone 145 p.). Vérifié par un agent indépendant (14 points corrigés). · ✅ Validé le 10 déc. 2026 |
| 9 — Bloc 3 | Partie 3 (ch. 11 à 16 : pourquoi on meurt encore, outils de la sécurité, 10 grands dangers, santé au travail, urgences et après l'accident, environnement et communautés) | ✅ v0.1 — PDF cumulés `livre/dist/360-dans-les-mines-blocs-1-3-*.pdf` (A4 70 p., téléphone 211 p.). Vérifié par un agent indépendant (17 points corrigés, aucun risque juridique). · ✅ Validé le 10 déc. 2026 |
| 9 — Bloc 4 | Partie 4 (ch. 17 à 20 : entrer dans le secteur, premier jour et premières semaines, vie sur le site, évoluer dans la mine) | ✅ v0.1 — PDF cumulés `livre/dist/360-dans-les-mines-blocs-1-4-*.pdf` (A4 83 p., téléphone 255 p.). Vérifié par un agent indépendant (10 points corrigés, aucun risque juridique). · ✅ validé |
| 9 — Bloc 5 | Début de la partie 5 (ch. 21 lire une fiche métier ; ch. 22 domaine I « Piloter et administrer », fiches 1 à 5 + 32 fiches courtes ; ch. 23 domaine II « Connaître le gisement et concevoir la mine », fiches 6 à 13 + 17 fiches courtes) | ✅ v0.1 — PDF cumulés `livre/dist/360-dans-les-mines-blocs-1-5-*.pdf` (A4 117 p., téléphone 328 p.). Vérifié par un agent indépendant (27 points corrigés, dont 2 risques juridiques : employeurs rendus non identifiables). · ✅ validé |
| 9 — Bloc 6 | Ch. 24 domaine III-a « Forer, tirer, extraire » : fiches 14 à 25 (foreur de production, boutefeu, magasinier d'explosifs, manœuvre, conducteur d'engins, mineur, LHD, jumbo, boulonneur-purgeur, chef d'équipe, chef de poste, surintendant) + 10 fiches courtes ; fiches à risque en principes seulement | ✅ v0.1 — PDF cumulés `livre/dist/360-dans-les-mines-blocs-1-6-*.pdf` (A4 143 p., téléphone 380 p.). Vérifié par un agent indépendant (19 points corrigés, aucun risque juridique). · ✅ validé |
| 9 — Bloc 7 | Ch. 25 domaine III-b « Transporter et services du fond » (fiches 26 à 32 : tombereau, dispatch, signaleur, carburant, machiniste d'extraction, ventilation, encageur) et ch. 26 domaine III-c « Traiter et expédier » (fiches 33 à 39 : concassage, usine, salle de contrôle, réactifs, métallurgiste, chargement, train) + 24 fiches courtes | ✅ v0.1 — PDF cumulés `livre/dist/360-dans-les-mines-blocs-1-7-*.pdf` (A4 175 p., téléphone 445 p.). Vérifié par un agent indépendant (17 points corrigés, aucun risque juridique). · ✅ validé |
| 9 — Bloc 8 | Ch. 27 domaine V « Maintenir en état » (fiches 40 à 48), ch. 28 domaine VI « Protéger les personnes » (fiches 49 à 56), ch. 29 domaines VII et VIII « Environnement, rejets, soutien et vie du site » (fiches 57 à 60) + 56 fiches courtes | ✅ v0.1 — PDF cumulés `livre/dist/360-dans-les-mines-blocs-1-8-*.pdf` (A4 226 p., téléphone 546 p.). Vérifié par un agent indépendant (30 points corrigés, aucun risque juridique). · ✅ validé |
| 9 — Bloc 9 | Partie 6, ch. 30 : 30 situations fictives (une page chacune, 12 rubriques du cahier des charges, 3 questions pour les formateurs) + tableau « Ton métier, tes situations » (39 lignes). Texte généré par `livre/gen-ch30.py` | ✅ v0.1 — PDF cumulés `livre/dist/360-dans-les-mines-blocs-1-9-*.pdf` (A4 259 p., téléphone 641 p.). Vérifié par un agent indépendant (1 point bloquant et 2 risques juridiques légers corrigés, ~30 précisions). · ⏳ avis du client |
| 9 à 11 | Rédaction du bloc 10 (annexes et kits), images, contrôle qualité | ⏸ Attend la validation du bloc 9 |

## Règles propres à ce livre
- Ne jamais présenter une procédure de site comme universelle ; mention « À vérifier dans les procédures et consignes de votre site ».
- Marques ✅ confirmé / 🔶 proposé / ❓ à vérifier / ⚠️ haut risque (validation technique obligatoire).
- Aucun mode opératoire pour les tâches à haut risque (explosifs, consignation, espaces confinés, sauvetage).
- Chaque source : lien + date + pays/portée + niveau de vérification (résumé lu ou texte intégral lu).
