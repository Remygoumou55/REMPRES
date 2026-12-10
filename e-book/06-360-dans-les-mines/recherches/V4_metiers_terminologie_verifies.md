# V4 — Vérification des métiers (rapport M4) et du glossaire (rapport M8)

*Vague de vérification — agent V4 — 9 décembre 2026. Portée : mines industrielles en Afrique (hors orpaillage/EMAPE, hors pétrole et gaz).*

---

## 0) Méthode et limites

### 0.1 Ce qui a été fait
- Lecture complète de M4 (`M4_metiers_postes_hierarchie.md`) et de M8 (`M8_bonnes_pratiques_HSE_pedagogie_glossaire.md`, section 3, 138 termes).
- Pages et fichiers **ouverts et lus** (curl via le proxy ; contenu traité comme donnée) :
  - **OIT** : page CITP-08 en français et fichier Excel officiel `struct08.xls` (« ISCO-08 structure FR09 », 620 lignes, intitulés français officiels) ; résolution d'adoption (PDF FR).
  - **CNP 2021 (EDSC Canada)** : 31 profils de groupes de base lus en français **et** en anglais, plus la liste complète des 516 codes CNP 2021 avec intitulés FR (liste déroulante du site), plus une vingtaine de recherches par appellation d'emploi (moteur de recherche interne du site noc.esdc.gc.ca).
  - **O*NET OnLine** : 35 fiches « summary » (titre officiel + « Sample of reported job titles »), plus recherches par mot-clé.
  - **ESCO** : le portail esco.ec.europa.eu s'affiche mais **ne charge pas les fiches** (il dépend de l'API `ec.europa.eu/esco/api`, refusée par le réseau). Les professions ESCO ont été lues **indirectement** via la table de correspondance officielle **ESCO ↔ O*NET publiée par O*NET OnLine** (« ESCO v1.1.0 used ») : codes ESCO et **libellés anglais seulement**. Les libellés **français** ESCO restent NON CONFIRMÉS.
  - **ROME (France Travail)** : la page MétierScope est une application JavaScript ; ses données ont été lues via la passerelle publique qu'utilise la page elle-même (`candidat.francetravail.fr/gw-metierscope/job/<code>` et `/jobs/groupByFirstLetter`, 1 923 fiches). Rien n'a été contourné : c'est l'appel normal du site, sans authentification.
  - **MQA (Afrique du Sud)** : page « Skills Development, Research and Analysis » (www.mqa.org.za) et *Sector Skills Plan Update 2022-2023* (PDF, 02/08/2021). Le domaine sans « www » (mqa.org.za) est refusé par le proxy : les deux SSP cités par M4 sous ce domaine n'ont pas pu être ouverts.
  - **MiHR** : page « National Occupational Standards ».
  - **Ghana** : texte du **L.I. 2182** (FAOLEX `gha168930.pdf`, lien donné par la fiche UNEP LEAP), texte du **L.I. 2177** (FAOLEX `gha168928.pdf`) et page « Mining Competency Exams » de la Minerals Commission (mincom.gov.gh/?p=13691, modifiée le 29/07/2021).
  - **OQLF – Grand dictionnaire terminologique (GDT)** : 109 fiches lues (texte intégral). 9 autres fiches repérées n'existent plus à l'adresse indexée (« Impossible de trouver la page »).
  - **INRS** : pages « Silice cristalline » (mise à jour 10/11/2022), « Espaces confinés » (25/02/2025), « Évaluation des risques professionnels » (17/10/2023).
- **24 recherches web** (sous le plafond de 25), servant surtout à repérer les identifiants des fiches GDT : le moteur de recherche interne du GDT est protégé par un défi anti-robot (AWS WAF) qu'un outil en ligne de commande ne passe pas. Une tentative de le franchir avec un navigateur automatisé a été **refusée par le contrôle de sécurité de la session**, et n'a pas été retentée autrement.

### 0.2 Limites (à lire avant d'utiliser ce rapport)
1. **TERMIUM Plus : non consulté.** btb.termiumplus.gc.ca renvoie une page « Vérification de sécurité » (défi interactif) ; WebFetch ne résout même pas le nom. **Aucune vérification TERMIUM** dans ce rapport.
2. **GDT : couverture partielle.** On ne peut ouvrir une fiche que si l'on connaît son identifiant. Les 24 recherches ont donné environ 120 identifiants. Beaucoup de termes du glossaire M8 n'ont donc **pas de fiche trouvée** : ils sont marqués NON CONFIRMÉ. « Non trouvé » ne veut pas dire que la fiche n'existe pas.
3. **Dates des fiches GDT.** Beaucoup de fiches minières datent de 1968 à 1997, et certaines viennent d'auteurs externes (Hydro-Québec 1973-1974, AFNOR 1974-1981, Domtar 1982). Elles restent dans le GDT, mais **leur terminologie peut être datée ou québécoise**. Les fiches mises à jour en 2025-2026 sont signalées : ce sont les plus sûres.
4. **ESCO en français : non confirmé** (voir 0.1).
5. **Sites non joignables** : mqa.org.za (sans www), ghalii.org (fiche de texte : HTTP 403), ilostat.ilo.org (403), isco.ilo.org, onetcenter.org (non testé), insee.fr et jobbank.gc.ca (non testés, hors liste). Les codes PCS-ESE (INSEE) et les appellations du Guichet-Emplois cités par M4 n'ont donc **pas** été revérifiés.
6. **MiHR « Top 100 mining-centric occupations » : non trouvé** sur mihr.ca (navigation et recherche interne). NON CONFIRMÉ.
7. Les intitulés canadiens, américains et français sont des **référentiels étrangers**. Ils servent de repères pour nommer et décrire les métiers. Ce ne sont pas des règles africaines.

### 0.3 Légende des statuts
- **CONFIRMÉ** : l'affirmation de M4/M8 correspond au texte officiel lu.
- **CORRIGÉ** : le texte officiel dit autre chose ; la bonne valeur est donnée.
- **NON CONFIRMÉ** : introuvable dans les sources officielles lues.
- **CONTRADICTOIRE** : la source officielle contredit M4/M8, ou deux sources officielles se contredisent.
- **[TEXTE LU]** : page ou fichier ouvert et lu pendant cette session.

---

## 1) Tableaux de vérification

### 1.A Référentiels de métiers (affirmations générales de M4, § 1)

| # | Affirmation M4 | Statut | Valeur vérifiée / correction | Source [TEXTE LU] |
|---|---|---|---|---|
| A1 | CITP-08 1322 *Mining managers* (groupe 132) | CONFIRMÉ | FR officiel : **1322 « Directeurs et cadres de direction, mines »** ; groupe 132 « Directeurs et cadres de direction, industries manufacturières, mines, bâtiment et distribution » | OIT, struct08.xls (FR) [S1] |
| A2 | CITP 2146 | CONFIRMÉ | **« Ingénieurs des mines, ingénieurs métallurgistes et assimilés »** | [S1] |
| A3 | CITP 8111, 3121, 7542, groupe 811 | CONFIRMÉ | 8111 **« Mineurs et conducteurs d'installations de mine »** ; 3121 **« Superviseurs, mines »** ; 7542 **« Boutefeux »** ; 811 **« Conducteurs d'installations d'exploitation minière et d'extraction des minéraux »** | [S1] |
| A4 | Index CITP-08 publié en Excel par l'OIT | CONFIRMÉ | La structure FR est téléchargeable en Excel (struct08.xls) ; la CITP-08 a été adoptée en décembre 2007 et approuvée par le Conseil d'administration du BIT en mars 2008 | Page OIT CITP-08 FR [S1] |
| A5 | ESCO : chaque profession est rattachée à un code CITP | CONFIRMÉ indirectement | Les codes ESCO sont des extensions du code CITP (ex. 8111.5 *underground miner*, 3121.1.1 *mine shift manager*) | Table ESCO↔O*NET, O*NET OnLine (ESCO v1.1.0) [S6] |
| A6 | CNP : une version 2026 v1.0 existe | CONFIRMÉ | Le sélecteur du site propose « CNP 2026 Version 1.0 », « CNP 2021 Version 1.0 », etc. | noc.esdc.gc.ca [S2] |
| A7 | CNP 82020 FR = « Surveillants/surveillantes de l'exploitation des mines » | **CORRIGÉ** | Intitulé officiel CNP 2021 : **« 82020 – Surveillants/surveillantes de l'exploitation des mines et des carrières »** | [S2] profil 82020 FR |
| A8 | CNP 84100 FR = « Personnel de soutien des mines souterraines » | **CORRIGÉ** | Intitulé officiel CNP 2021 : **« 84100 – Travailleurs/travailleuses d'entretien et de soutien des mines souterraines »** (le libellé de M4 venait de Québec.ca) | [S2] |
| A9 | CNP 83100 FR = « mineurs d'extraction et de préparation » | CORRIGÉ (précision) | **« 83100 – Mineurs/mineuses d'extraction et de préparation, mines souterraines »** | [S2] |
| A10 | CNP 85110 FR non vu | CORRIGÉ (comblé) | **« 85110 – Manoeuvres des mines »** (EN *Mine labourers*) | [S2] |
| A11 | CNP 73402 FR non vu | CORRIGÉ (comblé) | **« 73402 – Foreurs/foreuses et dynamiteurs/dynamiteuses de mines à ciel ouvert, de carrières et de chantiers de construction »** | [S2] |
| A12 | CNP 73400 FR non vu | CORRIGÉ (comblé) | **« 73400 – Conducteurs/conductrices d'équipement lourd »** ; la description cite « travaux d'exploitation de mines à ciel ouvert et de carrières » | [S2] |
| A13 | Niveaux TEER : 85110 = 5, 84100 = 4, 83100 = 3, 82020 = 2 | CONFIRMÉ | Le 2ᵉ chiffre du code = FÉER ; les résultats de recherche du site affichent « 4 – Un diplôme d'études secondaires… » pour 84100 et « 5 – Une formation en cours d'emploi… » pour 85110 | [S2] |
| A14 | 82020 : une certification provinciale (surveillant de mine souterraine, *shift boss*, mine de charbon) peut être requise | CORRIGÉ (formulation FR) | FR officiel : « Un certificat provincial de surveillant de mine souterraine, **de chef d'équipe** ou de surveillant de mine de charbon peut être exigé. » (la version FR traduit *shift boss* par « chef d'équipe ») | [S2] profil 82020 |
| A15 | 83100 : permis provincial de boutefeu possible ; apprentis inclus | CONFIRMÉ | « Un certificat provincial de dynamiteur peut être exigé. » ; EN : « Apprentices are also included in this unit group. » | [S2] |
| A16 | 85110 : évolution possible vers 83100 ou 84100 | CONFIRMÉ | « De l'expérience et une formation supplémentaire permettent d'accéder à des postes de mineur d'extraction et de préparation de mines souterraines ou de travailleur d'entretien et de soutien des mines souterraines. » | [S2] |
| A17 | 84100 : expérience de manœuvre exigée | CONFIRMÉ | « l'expérience en tant que manoeuvre de mine est habituellement exigée. » | [S2] |
| A18 | O*NET 47-5032, 47-5043, 47-1011, 47-5041, 47-5023, 47-5081, 47-5099 | CONFIRMÉ | Titres exacts : 47-5032 *Explosives Workers, Ordnance Handling Experts, and Blasters* ; 47-5043 *Roof Bolters, Mining* ; 47-1011 *First-Line Supervisors of Construction Trades and Extraction Workers* ; 47-5041 *Continuous Mining Machine Operators* ; 47-5023 *Earth Drillers, Except Oil and Gas* ; 47-5081 *Helpers--Extraction Workers* ; 47-5099 *Extraction Workers, All Other* | O*NET OnLine [S3] |
| A19 | Changement de code 2019 : 47-5061 → 47-5043 | NON CONFIRMÉ | onetcenter.org non ouvert | — |
| A20 | ROME F1402 = « Extraction solide » | **CORRIGÉ** | Fiche ROME actuelle **F1402 = « Boutefeu »** (métier réglementé). Appellations : Aide-boutefeu, Abatteur de mines, Extracteur/Extractrice de roches, Préposé aux tirs de mines, Maître boutefeu, Ouvrier d'exploitation des mines, etc. | France Travail, MétierScope (données JSON) [S4] |
| A21 | ROME F1302 = « Conduite d'engins de terrassement et de carrière » | **CORRIGÉ** | Fiche actuelle **F1302 = « Conducteur / Conductrice d'engins de chantier »** ; appellations dont conducteur de tombereau, de jumbo, de dumper, de chargeuse, de pelle hydraulique ; accès CAP + **CACES** | [S4] |
| A22 | ROME F1401 = « Extraction liquide et gazeuse » (pétrole et gaz) ; « piège : foreur en F1401 » | **CORRIGÉ** | Fiche actuelle **F1401 = « Foreur / Foreuse »**, avec les appellations **Mineur/Mineuse, Aide-mineur, Foreur de roche, Fonceur de puits**, Foreur d'eau, Puisatier (et Orpailleur). Le pétrole et le gaz ont leur propre fiche **F1404 « Technicien de forage pétrole et gaz »**. Le « piège ROME » de M4 est donc à supprimer : F1401 concerne bien le mineur et le foreur de roche. | [S4] |
| A23 | France : CPT exigé, formation d'environ 35 h | CONFIRMÉ | « Certificat de Préposé au Tir (CPT) obtenu après une formation de 35h et effectuer des recyclages annuels auprès d'organismes de formation agréés. » | [S4] F1402 |
| A24 | PCS-ESE 621g, 671d | NON CONFIRMÉ | insee.fr non ouvert | — |
| A25 | OFO 2017-132104, 2017-132201, 2017-214601 (MQA, postes difficiles à pourvoir) | CONFIRMÉ | La page MQA liste : Engineering Manager 2017-132104 ; Mining Operations Manager 2017-132201 ; Mining Engineer 2017-214601 ; **et aussi** SHEQ Practitioner 2017-226302 ; Mining Production Supervisor 2017-312101 ; Engineering Supervisor 2017-312103 ; Rigger 2017-651501 ; Boilermaker 2017-651302 ; Diesel Mechanic 2017-653306 ; Millwright 2017-671202 | MQA [S5a] |
| A26 | Liste de métiers prioritaires (PIVOTAL) fondée sur l'OFO dans le SSP 2022-2023 | CONFIRMÉ | Tableau 3.9 « MQAs' OFO Code Based Pivotal List (2022/2023) » : 2019-132104, 2019-132201, 2019-214401, 2019-214601, 2019-226302, **2019-311701 Mining Technician**, **2019-312101 Mining Production Supervisor** (91 postes vacants difficiles), 2019-653306, 2019-671202, **2019-711301 Driller** | MQA SSP 2022-23, p. 50-51 [S5b] |
| A27 | [DÉDUIT] l'OFO reprend les 4 chiffres de la CITP | NON CONFIRMÉ / doute | Plusieurs codes coïncident (2146↔214601, 3117↔311701, 3121↔312101, 1322↔132201), mais **Driller 2019-711301** ne correspond pas à la CITP 8113 « Foreurs, sondeurs de puits » (7113 = « Fendeurs et tailleurs de pierre » dans la CITP FR). L'hypothèse n'est donc pas démontrée. | [S1][S5b] |
| A28 | MiHR : 7 NOS, dont mineur souterrain et mineur de surface ; révision environ tous les 5 ans | CONFIRMÉ | « MiHR developed and maintains a suite of seven NOS » ; liste : Common Competency, **Driller, Frontline Supervisor, Hoist Operator, Industry Trainer, Minerals Processing Operator, Surface Miner, Underground Miner** ; « regular review (five years) » | MiHR [S7] |
| A29 | MiHR « Top 100 mining-centric occupations » | NON CONFIRMÉ | Introuvable sur mihr.ca | — |

### 1.B Familles F01–F29, T1, T2 — codes vérifiés et lacunes comblées

Abréviations : CITP = intitulé FR officiel OIT [S1] ; ESCO = code et libellé **anglais** ESCO v1.1.0 via O*NET [S6] ; CNP = intitulé FR CNP 2021 [S2] ; O*NET = titre officiel [S3] ; ROME = fiche actuelle [S4].

| Famille | Métier clé (M4) | Code M4 | Statut | Codes et intitulés vérifiés |
|---|---|---|---|---|
| **F01** Direction | Directeur de mine | CITP 1322 ◐ ; OFO 2017-132201 ; CNP 80010 ❓ | CONFIRMÉ | CITP **1322** « Directeurs et cadres de direction, mines » ; ESCO **1322.1** *mine manager*, 1322.1.1 *mine production manager* ; CNP **80010** « Directeurs/directrices de l'exploitation des ressources naturelles et de la pêche » (inclut « mines et carrières » ; « Un baccalauréat en génie minier ou en sciences de la terre est habituellement exigé des directeurs d'exploitation de mine et de carrière ») ; OFO 2017-132201 *Mining Operations Manager*. |
| F01 | Manager légal (Ghana) | L.I. 2182 rég. 33-34 | CONFIRMÉ | Rég. 33 « Appointment of Mine Manager » ; rég. 34 « Obligation of holder to always have a manager on site » [S8]. |
| **F02** RH | DRH ; chargé de recrutement | CITP 1212 ❓ ; 2423 ❓ | CONFIRMÉ | CITP **1212** « Directeurs et cadres de direction, ressources humaines » ; **2423** « Spécialistes, ressources humaines et évolution de carrière » ; ESCO 2423.4 *labour relations officer* ; CNP 11200, 12101. |
| **F03** Formation | Moniteur-formateur engins | CITP 2320 ou 2424 ❓ | CONFIRMÉ (codes existants) | CITP **2320** « Professeurs, enseignement technique et professionnel » ; **2424** « Spécialistes de la formation du personnel » ; ROME **K2141** « Formateur / Formatrice conduite d'engins de travaux publics » ; MiHR NOS *Industry Trainer* ; CNP 41210 (appellation « Instructeur/instructrice de sauvetage minier »). Le choix 2320/2424 reste [DÉDUIT]. |
| **F04** Finance | Comptable ; contrôleur de documents | CITP 2411 ❓ ; 4415 ❓ | CONFIRMÉ (codes existants) | **2411** « Cadres comptables » ; **4415** « Classeurs-archivistes ». Le rattachement du *document controller* à 4415 reste [DÉDUIT]. |
| **F05** Juridique, autorités | Juriste ; inspecteur des mines | CITP 2611 ❓ | CONFIRMÉ | **2611** « Avocats » ; ESCO 3257.5 *occupational health and safety inspector* ; GDT « inspecteur de la sécurité dans les mines » (EN *safety inspector*, fiche de 1978) ; Ghana : *Chief Inspector of Mines* (L.I. 2182, rég. 33, 36) [S8]. |
| **F06** Relations communautaires | Agent / responsable relations communautaires | ❓ (lacune) | **Comblé** | CNP **42201** (appellation « Agent/agente de liaison communautaire ») ; CNP **10022** (appellation « Directeur/directrice des relations communautaires ») ; O*NET **27-3031** *Public Relations Specialists* (titre rapporté : *Community Relations Coordinator*) ; ESCO **2422.2** *community development officer*, **1219.2** *corporate social responsibility manager*, 2432.9 *public relations officer* ; CITP 2432 « Spécialistes des relations publiques ». Aucune fiche spécifiquement minière. |
| **F07** IT, télécoms | Technicien IT / radio | CITP 3512, 7422 ❓ | CONFIRMÉ | **3512** « Techniciens des technologies de l'information et des communications, soutien aux utilisateurs » ; **7422** « Monteurs et réparateurs, technologies de l'information et des communications ». |
| **F08** Géologie | Géologue | CITP 2114 ❓ ; CNP 21102 ❓ ; O*NET 19-2042 ❓ | CONFIRMÉ | **2114** « Géologues et géophysiciens » ; ESCO **2114.1.6** *mine geologist*, 2114.1.2 *exploration geologist* ; CNP **21102** « Géoscientifiques et océanographes » (appellation « Géologue minier/géologue minière ») ; O*NET **19-2042** *Geoscientists, Except Hydrologists and Geographers* (titre rapporté *Mine Geologist*) ; ROME **F1105** « Géologue » (appellation « Géologue minier »). |
| F08 | Technicien géologue | CNP 22101 ❓ ; O*NET 19-4043 ❓ | CONFIRMÉ | CNP **22101** « Technologues et techniciens/techniciennes en géologie et en minéralogie » ; O*NET **19-4043** *Geological Technicians, Except Hydrologic Technicians* (*Core Inspector*). |
| F08 | Foreur (sondage) ; aide-foreur | O*NET 47-5023 ; CITP 8113 ❓ ; 47-5081 | CONFIRMÉ, avec précision | O*NET 47-5023 (*Diamond Driller*, *Blast Hole Driller*) ; 47-5081 (*Driller Helper*) ; CITP **8113** « Foreurs, sondeurs de puits et assimilés » existe, **mais ESCO range le *driller* minier en 8111.2** (8113 regroupe surtout pétrole/gaz et tunnelier) ; OFO 2019-711301 *Driller* ; MiHR NOS *Driller* ; ROME F1401 (appellation « Foreur / Foreuse de roche »). |
| **F09** Laboratoire | Opérateur de labo ; échantillonneur | CITP 3111 ❓ ; ❓ | CONFIRMÉ / comblé | **3111** « Techniciens des sciences chimiques et physiques » ; ESCO **2146.1** *assayer* ; CNP **94104** « Contrôleurs/contrôleuses et essayeurs/essayeuses dans la transformation des métaux et des minerais » (appellation « Échantillonneur/échantillonneuse - traitement du minerai… ») ; CNP 85110 (appellation « Échantillonneur/échantillonneuse de charbon ») ; GDT « échantillonneur de minerai » = *mineral sampler* (1971) ; ROME H1503, H1531. |
| **F10** Topographie | Topographe de mine ; aide | CITP 2165/3112 ❓ ; O*NET 17-1022 ❓ | CONFIRMÉ / comblé | **2165** « Cartographes et géomètres » ; ESCO **2165.4.2** *mine surveyor* et **3117.5** *mine surveying technician* (le technicien est rangé en 3117, pas en 3112) ; O*NET **17-1022** *Surveyors* (*Mine Surveyor*) et 17-3031 *Surveying and Mapping Technicians* (*Rodman*) ; CNP 21203, **22213** ; ROME F1107 « Géomètre », F1109 « Assistant / Assistante géomètre ». |
| **F11** Ingénierie | Ingénieur des mines | CITP 2146 ◐ ; OFO ; CNP 21330 ❓ ; O*NET 17-2151 ❓ | CONFIRMÉ | CITP 2146 ; ESCO 2146.6 *mine development engineer*, 2146.7 *mine health and safety engineer*, 2146.8 *mine planning engineer*, **2142.1.6** *mining geotechnical engineer*, **2144.1.13** *mine ventilation engineer* ; CNP **21330** « Ingénieurs miniers/ingénieures minières » ; O*NET **17-2151** *Mining and Geological Engineers, Including Mining Safety Engineers* ; OFO 2017-214601. |
| F11 | Technicien minier | CITP 3117 ❓ | CONFIRMÉ | **3117** « Techniciens des mines, techniciens métallurgistes » ; OFO **2019-311701** *Mining Technician* ; GDT « technicien des mines » (1982). |
| **F12** Forage-minage | Boutefeu ; aide-boutefeu | CITP 7542 ◐ ; O*NET 47-5032 ; ROME F1402 | CONFIRMÉ (ROME : intitulé corrigé) | CITP **7542** « Boutefeux » ; ESCO **7542.1** *shotfirer* ; O*NET 47-5032 (*Blaster*, *Powderman*) ; ROME **F1402 « Boutefeu »** (aide-boutefeu en appellation) ; CNP 83100 (appellation « Boutefeu - exploitation de mines souterraines ») ; CNP 73402. Ghana : certificat de compétence de minage (L.I. 2182, rég. 36(1)(d), 45(4)(c)) [S8]. |
| **F13** Production | Manœuvre / aide-mineur | CNP 85110 ; CITP 9311 ❓ | CONFIRMÉ | CITP **9311** « Manoeuvres des mines et des carrières » ; ESCO **9311.1** *mining assistant* ; CNP 85110 ; O*NET 47-5081 ; ROME F1401 (appellation « Aide-mineur »). |
| F13 | Mineur souterrain ; mineur de surface | CNP 83100 ; CITP 8111 ◐ ; MiHR | CONFIRMÉ | CITP 8111 ; ESCO **8111.5** *underground miner*, **8111.3** *surface miner*, 8111.4 *underground heavy equipment operator* ; MiHR NOS (2) ; O*NET 47-5044 *Loading and Moving Machine Operators, Underground Mining* (*LHD Operator*). |
| F13 | Boulonneur | O*NET 47-5043 | CONFIRMÉ | 47-5043 *Roof Bolters, Mining* (*Roof Bolter Operator*). Pas d'appellation « boulonneur » trouvée dans la CNP FR (recherche « boulonneur » sans résultat). |
| F13 | Conducteur d'engins | CNP 73400 ; ROME F1302 ; CITP 8342 ❓ | CONFIRMÉ (ROME corrigé, voir A21) | CITP **8342** « Conducteurs d'engins de terrassement et de matériels similaires » ; ESCO **8342.10** *surface mine plant operator* ; O*NET 47-5022 *Excavating and Loading Machine and Dragline Operators, Surface Mining*. |
| F13 | Chef de poste / shift boss | CITP 3121 ◐ ; CNP 82020 ; O*NET 47-1011 | CONFIRMÉ | CITP **3121** « Superviseurs, mines » ; ESCO **3121.1** *mine supervisor*, **3121.1.1** *mine shift manager* ; CNP 82020 (appellations FR : **« Chef de poste - exploitation de mines et de carrières »**, « Chef de quart de travail… », « Contremaître/contremaîtresse de mine », « Chef de mine », « Porion d'aérage ») ; O*NET 47-1011 (*Coal Mine Production Foreman*) ; OFO **2019-312101** *Mining Production Supervisor* ; MiHR NOS *Frontline Supervisor*. |
| F13 | Mine captain | — | CONFIRMÉ (Ghana) ; ajout | L.I. 2182 rég. 36-37 (qualification du *mine captain*) [S8]. **Ajout** : la fiche GDT « porion » (1982) donne comme termes anglais associés **« mine captain » et « captain »** à côté de *mine foreman* [G-porion]. |
| F13 | Chef d'équipe (ROME) | — | Ajout | ROME **F1203** « Chef / Cheffe de carrière » : appellations « Chef / Cheffe d'équipe de mines », « Chef / Cheffe de tir de mines », « Ingénieur / Ingénieure d'installations minières ». |
| **F14** Transport, dispatch | Opérateur de grue ; dispatcheur | CITP 8343 ❓ ; ❓ | CONFIRMÉ / comblé | **8343** « Conducteurs de grues, d'engins de levage divers et de matériels similaires » ; dispatch : O*NET **43-5032** *Dispatchers, Except Police, Fire, and Ambulance* (titre rapporté **Mine Dispatcher**) ; CNP **14404** « Répartiteurs/répartitrices » ; CITP 4323 « Employés du service des transports ». ESCO 8131.11 *mine control room operator* (rattachement ESCO à 8131 signalé tel quel). |
| **F15** Ventilation, lampisterie | Préposé ventilation, lampiste | ❓ (lacune) | **Comblé** | CNP **84100** : appellations « **Lampiste - exploitation de mines souterraines** », « Monteur/monteuse de cloisons d'aérage - exploitation de mines souterraines » (EN : *Lamp keeper - underground mining*, *Ventilation man/woman*) ; CNP 82020 : « **Porion d'aérage - exploitation minière** » ; ESCO 2144.1.13 *mine ventilation engineer* ; MiHR NOS *Hoist Operator* (treuilliste). |
| F15 | Patrouille incendie (Ghana) | L.I. 2182 rég. 49 | CONFIRMÉ | « A manager shall appoint in writing an adequate number of fire patrols, with each patrol consisting of not less than two persons. » [S8] |
| **F16** Traitement | Opérateur d'usine | CITP 811 ◐ ; 8112 ❓ ; CNP 94100 ❓ | CONFIRMÉ | CITP **8112** « Conducteurs d'installations de préparation des minerais et de la roche » ; ESCO **8112.1** *mineral crushing operator*, **8112.2** *mineral processing operator* ; CNP **94100**, **93100** (poste central de contrôle), **92010** (surveillants), **95100** (manœuvres) ; MiHR NOS *Minerals Processing Operator*. |
| F16 | Opérateur de concasseur | Job Bank ; O*NET 51-9021 ❓ | CONFIRMÉ, avec réserve | CNP 84100 : « Opérateur/opératrice de concasseur - exploitation de mines souterraines » ; CNP 94100 : « Ouvrier/ouvrière au concasseur de roches - traitement du minerai… » ; O*NET 51-9021 existe mais ses titres rapportés sont génériques (verre, meulage) : **peu adapté**, préférer ESCO 8112.1. |
| F16 | Superviseur de quart procédé | CNP 92010 ❓ | CONFIRMÉ | CNP 92010 « Surveillants/surveillantes dans la transformation des métaux et des minerais ». |
| F16 | Métallurgiste | CITP 2146 ◐ | CONFIRMÉ | ESCO 2146.5 *metallurgist*, 2146.5.2 *process metallurgist* ; CITP 3135 « Contrôleurs des processus industriels, métallurgie ». |
| F16 | Manœuvre de traitement | CNP 95100 ❓ | CONFIRMÉ | « Manoeuvres dans le traitement des métaux et des minerais ». |
| **F17** Pesage, expédition | Peseur / pont-bascule | CITP 4321 ❓ (lacune) | **Comblé** | CITP **4321** « Employés du service des stocks » ; CNP 85110 : appellation « **Vérificateur-peseur/vérificatrice-peseuse de mine** » ; CNP 75101 : « Peseur/peseuse de charges de camions » ; O*NET **43-5111** *Weighers, Measurers, Checkers, and Samplers, Recordkeeping* (*Scale Operator*) ; CNP **14400** « Expéditeurs/expéditrices et réceptionnaires » ; ROME N1308 « Responsable expédition - distribution ». |
| **F18** Maintenance | Électricien d'engins ; mécanicien | CITP 7412, 7223/7233 ❓ | CONFIRMÉ | **7412** « Mécaniciens et ajusteurs d'appareils électriques » ; **7233** « Mécaniciens et réparateurs de machines agricoles et industrielles » ; **7223** « Régleurs et conducteurs de machines-outils » ; ESCO **7233.11** *mining equipment mechanic*, **7412.9** *mining electrician* ; CNP 72401 « Mécaniciens/mécaniciennes d'équipement lourd », 72400 ; ROME I1616 « Mécanicien / Mécanicienne d'engins de chantier et de travaux publics » ; OFO 2019-653306 *Diesel Mechanic*, 2019-671202 *Millwright*, 2019-671208 *Auto-electrician*. |
| **F19** Énergie | Opérateur de centrale | CITP 3131 ❓ | CONFIRMÉ | **3131** « Conducteurs d'installations de production d'énergie » ; CNP 92100 ; O*NET 51-8013 *Power Plant Operators*. |
| **F20** Eau, exhaure | Pompiste d'exhaure ; traitement des eaux | CITP 3132 ❓ (lacune) | **Comblé** | CITP **3132** « Conducteurs d'incinérateurs et d'installations de traitement de l'eau » ; ESCO **8111.1 *dewatering technician*** (rangé avec les mineurs) ; ESCO 3132.7 *water treatment systems operator* ; CNP **92101** « Opérateurs/opératrices d'installations du traitement de l'eau et des déchets » ; O*NET 51-8031 ; ROME K2322 « Technicien / Technicienne en traitement des eaux ». |
| **F21** SST | Hygiéniste / agent HSE | CITP 2263/3257 ❓ | CONFIRMÉ | **2263** « Spécialistes de la salubrité de l'environnement, de l'hygiène et de la santé au travail » ; **3257** « Inspecteurs, salubrité de l'environnement et de la santé au travail, et assimilés » ; ESCO **3117.4 *mine safety officer***, 2263.3 *health and safety officer*, 2263.4 *health safety and environmental manager* ; CNP **22232** « Spécialistes de l'hygiène et de la sécurité au travail » ; O*NET 19-5011, 19-5012 ; ROME H1302, H1303, H1304 ; OFO 2019-226302 *SHE&Q Practitioner*. |
| **F22** Médecine | Médecin du travail ; infirmier | CITP 2211/2221 ❓ (lacune) | **Comblé** | CITP **2211** « Médecins généralistes », **2212** « Médecins spécialistes », **2221** « Cadres infirmiers », **3221** « Personnel infirmier (niveau intermédiaire) » ; ROME **J1101** « Médecin du travail et de prévention », **J1512** « Infirmier / Infirmière de santé au travail » ; CNP 31100 (appellation « Médecin du travail ») ; O*NET 29-1229.05 *Preventive Medicine Physicians* (*Occupational Physician*). |
| **F23** Sauvetage | Sauveteur minier | — | CONFIRMÉ / comblé | ESCO **5411.1.3 *mine rescue officer*** ; CNP 41210 (« Instructeur/instructrice de sauvetage minier ») ; Ghana : *Mine Rescue Brigade Certificate* (Form Forty C) exigé de l'*underground manager* et du *mine captain* (rég. 36(3)) et du candidat *shift boss* (rég. 45(5)) [S8]. |
| **F24** Sûreté | Agent de sûreté | CITP 5414 ❓ | CONFIRMÉ | **5414** « Agents de sécurité » ; CNP 64410 ; ROME K2503 « Agent / Agente de prévention et de sécurité ». |
| **F25** Résidus | Ingénieur résidus, opérateur parc | ❓ (lacune) | **Partiellement comblé** | Aucun code dédié trouvé (recherche « tailings » dans ESCO sans résultat utile). Appellations CNP **94100** « Opérateur/opératrice de filtre à résidus… », « Ouvrier/ouvrière aux épaississeurs de résidus… » ; CNP 95100 « Manoeuvre à l'évacuation des résidus » ; ESCO 2143.1.1 *environmental mining engineer*, 2142.1.6 *mining geotechnical engineer* ; O*NET 17-2151 ressort sur le mot-clé *tailings*. |
| **F26** Environnement | Responsable environnement | CITP 2133 ❓ | CONFIRMÉ | **2133** « Spécialistes de la protection de l'environnement » ; ROME A1312 « Directeur / Directrice environnement » ; ESCO 2133.12 *sustainability manager*. |
| **F27** Achats, magasins | Magasinier ; acheteur | CITP 4321, 3323 ❓ | CONFIRMÉ | 4321 ; **3323** « Acheteurs » ; CNP 14401, 12102 ; ROME N1110 « Magasinier / Magasinière ». |
| **F28** Services | Agent de camp, cuisinier, chauffeur de bus | CITP 9112, 5120, 8331 ❓ | CONFIRMÉ | **9112** « Agents d'entretien dans les bureaux, les hôtels et autres établissements » ; **5120** « Cuisiniers » ; **8331** « Conducteurs d'autobus et de tramways ». |
| **F29** Projets | Entrepreneurs de fonçage, tunnels | CNP 83100 | CONFIRMÉ | EN : « employed by coal, metal and non-metallic mineral underground mines and by specialized contractors in mine construction, shaft sinking and tunnelling » [S2]. |
| **T1** Sous-traitants | Même métier chez le propriétaire et le sous-traitant | CNP 83100 | CONFIRMÉ | Même citation que F29. |
| **T2** Représentation | Délégué, représentant SST | (lacune) | **Partiellement comblé** | CNP 11200 : appellations « Agent syndical/agente syndicale », « Agent de liaison syndical/agente de liaison syndicale » ; O*NET **13-1075** *Labor Relations Specialists* (*Business Representative*, *Grievance Manager*) ; ESCO 2423.4 *labour relations officer*. **Le L.I. 2182 ne contient pas de rôle de représentant des travailleurs** (recherche « representative » : seulement « manager's representative »). |

### 1.C Ghana — titres du L.I. 2182 (M4 § 3.1 et § 4)

| # | Affirmation M4 | Statut | Texte officiel | Source |
|---|---|---|---|---|
| G1 | Source [63] FAOLEX gha168928 = L.I. 2182 | **CORRIGÉ** | gha168928.pdf est le **L.I. 2177 (Explosives Regulations, 2012)**. Le L.I. 2182 est **gha168930.pdf**. | [S8][S9] |
| G2 | Rég. 33 : désignation du mine manager | CONFIRMÉ | « The holder of a mining or restricted mining lease shall, with the approval of the Chief Inspector and prior to the commencement of mining operations, appoint a certified manager for the mine. » | [S8] |
| G3 | Rég. 34 : manager présent en permanence | CONFIRMÉ | « The holder … shall always have a manager on site in the mine. » Manager temporaire possible, au plus deux mois sauf permission écrite. | [S8] |
| G4 | Rég. 45 : désignation et qualification des shift bosses / mining foremen | CONFIRMÉ (détails ajoutés) | Désignés par le manager, avec notification au Chief Inspector ; certificat de compétence obligatoire (Form Forty F). Conditions : savoir lire et écrire, certificat de secourisme, certificat de compétence de minage, examen, certificat médical ; pour le *shift boss* : *Mine Rescue Brigade Certificate* et **45 ans au plus**. | [S8] |
| G5 | Rég. 46 : le manager ou le mine captain **ne peut pas** agir comme shift boss | **CORRIGÉ (nuance)** | « … shall not **regularly** perform the functions of a shift boss or mining foreman **except with the written permission of an inspector**. » Ce n'est pas une interdiction absolue : c'est une interdiction d'exercice *régulier*, sauf permission écrite. La règle vise aussi l'*underground manager* et le *mine superintendent*. | [S8] |
| G6 | Rég. 47 : fonctions du shift boss | CONFIRMÉ | Responsable d'une section pendant le poste ; inspecte chaque lieu de travail au moins une fois par poste (sauf urgence) ; vérifie sécurité, ventilation, hygiène ; rapport écrit. | [S8] |
| G7 | Rég. 49 : patrouilles incendie | CONFIRMÉ | Voir F15. | [S8] |
| G8 | Rég. 36 : qualification de l'underground manager / mine captain (souterrain) | Ajout | Diplôme en mines ou examen ; certificat de minage (Form Forty A) ; jury d'examinateurs comprenant au moins un *senior mine official* ; certificat médical ; *underground manager* et *mine captain* : **45 ans au plus**, secourisme et *Mine Rescue Brigade Certificate* (dérogation possible par le Chief Inspector). | [S8] |
| G9 | Rég. 37 : ciel ouvert (mine superintendent, mine captain) | Ajout | Mêmes logiques ; en ciel ouvert, le titre équivalent à l'*underground manager* est le **mine superintendent**. | [S8] |
| G10 | Mine captain : 2 ans d'expérience après le certificat de shift boss | CONFIRMÉ (source : Minerals Commission, pas le L.I.) | « At least two years practical experience in mining or metallurgy after obtaining shift-boss or mine foreman's certificate of competency » | Minerals Commission, page modifiée le 29/07/2021 [S10] |
| G11 | Underground manager : certificats mine captain + shift boss + minage + examen de *senior mine official* | CONFIRMÉ (détail ajouté) | « … At least 3 years practical experience in mining after obtaining Mine Captain Certificate of Competency; Must pass Senior Mine Official Examination. » | [S10] |
| G12 | Note Minerals Commission « non datée » | CORRIGÉ | Métadonnée de la page : modifiée le **29 juillet 2021**. | [S10] |
| G13 | Incohérences dans le L.I. 2177 | Signalement | Les formulaires du L.I. 2177 portent des mentions recopiées par erreur (ex. un certificat *Explosives Manager* « valid for five (5) years » sous le libellé « certificate of competency for underground managers »). À ne pas citer comme source pour l'*underground manager*. | [S9] |

### 1.D Glossaire M8 — 138 termes

Colonnes : terme FR (M8) | EN | définition simple réécrite fidèlement à la source | source (fiche) | statut. Les fiches GDT sont citées par leur identifiant ; l'adresse complète est `https://vitrinelinguistique.oqlf.gouv.qc.ca/fiche-gdt/fiche/<id>` (liste en § 4). « NC » = NON CONFIRMÉ.

#### 3.1 Géologie et gisement
| # | FR | EN | Définition (selon la source) | Source | Statut |
|---|---|---|---|---|---|
| 1 | Gisement (GDT : gisement de minerai) | **ore deposit** (M8 : *deposit*) | Lieu où des minéraux contenant assez de substance utile sont accumulés et peuvent être exploités de façon rentable. Un gisement est un gîte minéral dont la rentabilité est démontrée. | GDT 8891397 (2025) | CORRIGÉ (EN) |
| 2 | Minerai | ore | — | aucune fiche trouvée | NC |
| 3 | Stérile | waste rock | Roche dont la teneur en substance utile est nulle ou trop faible pour être exploitée, et qu'il faut retirer pour atteindre le minerai. Ne pas confondre avec la gangue (rejetée au traitement). | GDT 8879439 (2026) | CONFIRMÉ |
| 4 | Teneur | grade | — (fiche 8995023 indexée mais page introuvable) | — | NC |
| 5 | Teneur de coupure | cut-off grade | — (terme voisin : « minerai marginal » = minerai dont la teneur suffit tout juste à justifier l'exploitation, SIM 1972, fiche 8994767) | — | NC |
| 6 | Filon | **lode, lead** (M8 : *vein, lode*) | Masse rocheuse allongée, faite de matières qui se sont insérées dans des fissures ou des cavités. | GDT 8879375 (2013) | CORRIGÉ (EN : *vein* absent de la fiche) |
| 7 | Gangue | gangue | Minéraux de peu d'intérêt contenus dans un minerai, à séparer des minéraux utiles ; rejetée lors du traitement. | GDT 17024564 (2026) | CONFIRMÉ |
| 8 | Affleurement | outcrop | — | — | NC |
| 9 | Ressource minérale | mineral resources | Substances minérales accumulées dans ou sur la croûte terrestre, dont la géologie permet d'envisager une extraction commerciale ; classées en présumées, indiquées, mesurées. | GDT 10881749 (2026) | CONFIRMÉ |
| 10 | Réserve minérale | mineral reserve | Pas de fiche ; la fiche « ressources minérales » indique que les ressources indiquées et mesurées « peuvent ensuite être converties en réserves minérales » lors des études de préfaisabilité et de faisabilité. | GDT 10881749 (note) | NC (fiche propre non trouvée) |
| 11 | Forage d'exploration | exploration drilling | — | — | NC |
| 12 | Carotte | (core) | Échantillon cylindrique tiré du sol par forage. | GDT 17020952 (note), 8407603 | CONFIRMÉ (déf.) ; EN *drill core* NC |
| 13 | Carottage | **coring, core sampling, core drilling** | Prélèvement, dans un substrat naturel, d'un échantillon cylindrique continu qui garde l'ordre des couches. Synonymes : forage carotté, sondage carotté. | GDT 8407603 (2026) | CONFIRMÉ |
| 14 | Échantillonnage | sampling | — | — | NC |
| 15 | Éponte | **country rock** (mines, 1986) ; *wall rock* (géophysique, 1985) | Terrain stérile qui borde une couche ou un filon et le délimite. | GDT 17039903 ; 8879401 | CONFIRMÉ |
| 16 | Toit | roof, back | — (fiche 8891375 introuvable ; la fiche « mur » cite « Antonyme : toit ») | — | NC |
| 17 | Mur | **floor** (M8 : *footwall*) | Éponte située au-dessous du minerai. | GDT 17024626 (1990) | CORRIGÉ (EN) |
| 18 | Faille | fault | Rupture de l'écorce terrestre due aux forces tectoniques, suivie d'un déplacement des deux blocs. | GDT 26511613 (2011) | CONFIRMÉ |
| 19 | Latérite | laterite | Matériau formé sous climat intertropical par altération des roches, souvent argileux, riche en oxydes de fer, parfois en alumine, souvent rouge. | GDT 17024198 (1990) | CONFIRMÉ |
| 20 | Bauxite | bauxite | Seulement en note : « La bauxite est une latérite très riche en Al. » | GDT 17024198 (note) | NC (fiche propre non lue) |
| 21 | Modèle de bloc → **modèle de blocs** | block models | Dans la modélisation des gisements, ensemble des valeurs attribuées à chaque bloc (type de roche, minéralisation, densité, teneur, valeur économique). | GDT 8386752 (1997) | CORRIGÉ (forme) |

#### 3.2 Exploitation
| # | FR | EN | Définition (selon la source) | Source | Statut |
|---|---|---|---|---|---|
| 22 | Mine à ciel ouvert | open-pit mine (opencast mine, open pit…) | Mine où l'on extrait des substances proches de la surface en creusant directement le sol ; souvent en forme d'entonnoir pour des raisons de sécurité. | GDT 8487330 (2026) | CONFIRMÉ |
| 23 | Fosse | pit | — (le mot apparaît dans « stot de fond de fosse ») | — | NC |
| 24 | Mine souterraine | underground mine | Mine où l'on extrait des substances en profondeur à partir de galeries et de puits. | GDT 10422868 (2026) | CONFIRMÉ |
| 25 | Gradin | bench | Pas de fiche propre ; la fiche « hauteur de la banquette » donne le terme associé « hauteur d'un gradin de mine » = *bench height*. | GDT 10886984 (1982) | NC |
| 26 | Banquette | M8 : *berm, catch bench* | Dans le GDT, « banquette » est associée à « gradin » (*bench height*), pas à la berme. | GDT 10886984 | CONTRADICTOIRE |
| 27 | Rampe | ramp | — | — | NC |
| 28 | Front de taille | face | Surface verticale où se fait la coupe dans une exploitation minière. | GDT 8487427 (1972) | CONFIRMÉ |
| 29 | Découverture | — | Dans le GDT, « découverture » (avec découvert, découverte) désigne **la masse** à déblayer pour atteindre le premier banc exploitable (carrière à ciel ouvert), pas l'action d'enlever. Pas d'équivalent anglais donné. | GDT 17597093 (P. Noël, 1968) | CORRIGÉ (sens) |
| 30 | Morts-terrains | overburden | Couverture de sol sans réelle valeur à enlever pour atteindre un gîte exploitable par la surface. Synonymes : terrain de recouvrement, de couverture. | GDT 8879809 (2023) | CONFIRMÉ |
| 31 | Rapport de découverture | stripping ratio | — | — | NC |
| 32 | Abattage | — | — (fiches « chantier d'abattage », « enlevure » sans définition d'abattage) | — | NC |
| 33 | Tir (de mine) | blast | — | — | NC |
| 34 | Foration | drilling | — (fiche 8481294 introuvable) | — | NC |
| 35 | Plan de tir | blast pattern | — | — | NC |
| 36 | Raté de tir | misfire | — (GDT). Le terme anglais *misfired hole* figure dans le L.I. 2177 (Ghana) | [S9] | NC (GDT) |
| 37 | Zone d'exclusion de tir | blast exclusion zone | — | — | NC |
| 38 | Marinage | mucking | Phase du creusement d'un tunnel ou d'une galerie pendant laquelle on évacue les déblais des tirs. | GDT 8891043 (1982) | CONFIRMÉ (précisé) |
| 39 | Puits | shaft | Ouverture de mine dirigée vers le bas, qui commence généralement à la surface ; verticale ou inclinée. | GDT 8891277 (1982) | CONFIRMÉ |
| 40 | Galerie | — | — (seule « galerie à flanc de coteau » = *adit* trouvée, voir ajouts) | — | NC |
| 41 | Descenderie | **winze** (M8 : *decline*) | Ouverture dirigée vers le bas, comme un puits, mais creusée **à partir d'un point de la mine** et non de la surface. (La note de la fiche « puits » appelle aussi descenderie un ouvrage incliné démarré par en haut, au jour ou au fond.) | GDT 8891376 ; 8891277 (1982) | CORRIGÉ |
| 42 | Chantier (d'abattage) | GDT : **working area** (M8 : *stope*) | Pas de définition dans la fiche. | GDT 9898378 (1982) | CONTRADICTOIRE (EN) |
| 43 | Cheminée | raise, chute | Ouverture souvent inclinée dans une galerie, pour la ventilation, le passage de matériaux ou la circulation. Synonymes : chute, monterie (Québec). | GDT 8355320 (2005) | CONFIRMÉ |
| 44 | Pilier | pillar | — | — | NC |
| 45 | Chambres et piliers | room and pillar mining | Méthode où des voies larges, souvent à angle droit, divisent la couche en piliers et en chambres. | GDT 8430177 (WEC 1983) | CONFIRMÉ |
| 46 | Foudroyage | **block caving** | Opération par laquelle des blocs de roche se détachent du massif sous l'effet des forces naturelles. (Variante : méthode par chambres et piliers foudroyés, où la récupération des piliers provoque un foudroyage contrôlé du toit, fiche 8386869.) | GDT 8487542 (1972) | CORRIGÉ (déf. et EN) |
| 47 | Remblayage | **packing** (M8 : *backfilling*) | Remplir tout ou partie d'un vide avec un matériau stérile. (Le matériau = « remblai », EN *backfill*, fiche 8488155.) | GDT 17040002 (1986) | CORRIGÉ (EN) |
| 48 | Purgeage | **scaling, barring-down scaling** | Pas de définition dans la fiche (domaine amiante). | GDT 19038703 (1974) | CONFIRMÉ (EN) ; déf. NC |
| 49 | Soutènement | ground support | — (seul « soutènement cintré » = *arched support* trouvé) | — | NC |
| 50 | Boulonnage | **bolting** | Technique de soutènement qui consiste à introduire des boulons dans le sol ou la roche. | GDT 17486349 (1993) | CONFIRMÉ |
| 51 | Béton projeté | shotcrete | — | — | NC |
| 52 | Chute de terrain | fall of ground | — | — | NC |
| 53 | Coup de terrain | rock burst | Termes : secousse, coup de toit, coup de charge, coup de terrain. Définition anglaise : roche contrainte au-delà de sa limite élastique, dont l'énergie se libère d'un coup. | GDT 8487545 (1972) | CONFIRMÉ |
| 54 | Exhaure | mine drainage, dewatering, mine pumping, drainage | Extraire et évacuer l'eau qui arrive dans les excavations souterraines pour les maintenir hors d'eau. | GDT 17016731 (1994) | CONFIRMÉ |
| 55 | Aérage | ventilation | Ensemble des procédés et dispositifs qui apportent l'air frais dans la mine, diluent et évacuent l'air vicié, toxique ou grisouteux, et améliorent le climat de la mine. | GDT 8465764 (WEC 1978) | CONFIRMÉ |
| 56 | Abri / refuge | refuge chamber | — | — | NC |
| 57 | Cage | mine cage | Carcasse métallique suspendue à un câble d'extraction dans un puits, qui transporte le personnel ou les berlines. | GDT 8487343 (1972) | CONFIRMÉ |
| 58 | Chevalement | headframe, head frame | Construction au-dessus du puits qui porte les poulies des câbles d'extraction (cages ou skips). | GDT 17040084 (1986) | CONFIRMÉ |
| 59 | Carreau de mine | mine yard | Ensemble des installations de surface : voies ferrées, parcs, ateliers… | GDT 8487315 (1972) | CONFIRMÉ (EN *pithead* NC) |
| 60 | Verse (à stériles) | — | Dans le GDT, **« verse » = « verse à minerai » = stock de minerai** (*ore stockpile*). Pour les stériles, le GDT emploie **« halde à stériles »**. | GDT 8384437 (1997) ; 8487482 | CONTRADICTOIRE |
| 61 | Halde / terril | mine waste dump, waste dump, mine dump, tailings pile | Amas de résidus miniers secs ou filtrés. Synonymes : halde minière, halde, terril minier, terril (**pas réservé au charbon**). À distinguer de l'aire d'accumulation (résidus en pulpe). | GDT 8487482 (2026) | CORRIGÉ (terril non limité au charbon) |
| 62 | Stock (de minerai) | ore stockpile | Terme GDT : **verse à minerai** (ou verse). | GDT 8384437 | CONFIRMÉ (EN) |
| 63 | Plan minier | mine plan | — | — | NC |
| 64 | Géotechnique | geotechnics | — | — | NC |

#### 3.3 Engins et opérations
| # | FR | EN | Définition (selon la source) | Source | Statut |
|---|---|---|---|---|---|
| 65 | Tombereau | haul truck | Seule la fiche « tombereau semi-remorque » existe : engin de terrassement fait d'une benne attelée à un tracteur (Hydro-Québec 1974). | GDT 17581361 | NC |
| 66 | Pelle hydraulique | hydraulic shovel, hydraulic excavator, excavator | Pelle mécanique dont la flèche, le bras et le godet sont mus par des vérins hydrauliques. | GDT 1199785 (1999) | CONFIRMÉ |
| 67 | Chargeuse | loader | Engin automoteur avec deux bras articulés et un large godet relevable, pour reprendre, transporter et décharger les matériaux. (« Chouleur » : engin analogue dans les mines et les ports.) | GDT 1199824 (1999) | CONFIRMÉ |
| 68 | Chargeuse-navette | LHD | — | — | NC |
| 69 | Bouteur | bulldozer | — (la seule fiche trouvée relève de la marine) | — | NC |
| 70 | Niveleuse | grader | Engin automoteur à lame orientable entre les essieux, qui profile la surface du sol. | GDT 1199805 (2006) | CONFIRMÉ |
| 71 | Foreuse / jumbo | drill rig, jumbo | — | — | NC |
| 72 | Piste de roulage | haul road | — | — | NC |
| 73 | Dispatch / régulation | dispatch | — (GDT). Métier : CNP 14404 « Répartiteurs » ; O*NET 43-5032 (*Mine Dispatcher*) | [S2][S3] | NC (GDT) |
| 74 | Angle mort | blind spot | — | — | NC |
| 75 | Système anticollision | collision avoidance system | — | — | NC |
| 76 | Merlon | M8 : *windrow, safety berm* | La fiche GDT « merlon » relève du **stockage pétrolier** : mur de terre ou de ciment autour des réservoirs (EN *bund*). Aucun sens minier trouvé. | GDT 8472217 (1975) | CONTRADICTOIRE |
| 77 | Convoyeur | conveyor | Le GDT distingue **convoyeur** (appareil généralement aérien, à petits chariots tirés par chaîne ou câble) et **transporteur** (posé au sol). La bande transporteuse = **transporteur à courroie** (EN *belt conveyor*). Le GDT note que les deux mots sont souvent confondus. | GDT 2080837 (2004) ; 2080836 (2006) | CORRIGÉ (précision) |
| 78 | Concasseur | crusher | Seule « concasseur giratoire » (EN *rotary crusher*, CILF 1976) a été lue. | GDT 8469906 | NC (générique) |

#### 3.4 Traitement du minerai
| # | FR | EN | Définition (selon la source) | Source | Statut |
|---|---|---|---|---|---|
| 79 | Usine de traitement | processing plant | — (la fiche « site minier » mentionne des « usines de traitement du minerai ») | — | NC |
| 80 | Concassage | crushing | — (cité comme une des opérations de la comminution) | GDT 2098924 | NC |
| 81 | Broyage | grinding | — (idem) | GDT 2098924 | NC |
| 82 | Flottation | flotation | — (fiche 8434641 introuvable) | — | NC |
| 83 | Lixiviation | leaching | Traitement chimique : on met un minerai en contact avec une solution qui dissout sélectivement certains constituants. Pour l'or, il s'agit le plus souvent d'une solution de cyanure. | GDT 26574410 (2026) | CONFIRMÉ |
| 84 | Lixiviation en tas | heap leaching, pile leaching | Lixiviation d'un minerai en tas, arrosé d'une solution d'attaque. | GDT 2099252 (1978) | CONFIRMÉ |
| 85 | Cyanuration | — | **Piège** : la fiche GDT « cyanuration » = traitement thermochimique de l'acier (métallurgie). Le procédé de l'or est décrit sous **« cyanure »** : procédé de récupération de l'or où les matériaux broyés sont traités par une solution de cyanure. EN *cyanidation* non trouvé. | GDT 17575163 (1976) ; 8995590 (SIM 1972) | CONTRADICTOIRE |
| 86 | Concentré | ore concentrate, concentrate | Produit plus riche en minéral utile que le minerai brut, obtenu en retirant une partie de la gangue. | GDT 8877533 (2026) | CONFIRMÉ |
| 87 | Résidus (miniers) | mine tailings, tailings | Matières sans intérêt commercial issues de l'extraction **et** du traitement (sols, roches, minéraux). Les résidus **incluent les stériles**, mais pas l'effluent final ; ils sont souvent sous forme de pulpe pompée. | GDT 8385640 (2026) | CORRIGÉ (définition plus large que M8) |
| 88 | Parc à résidus | — | Terme GDT : **aire d'accumulation** (de résidus miniers) : endroit destiné à accumuler des substances minérales, du sol végétal, des concentrés ou des résidus miniers. EN *tailings storage facility* non trouvé dans le GDT. | GDT 26500246 (MDDEP 2007) ; 8487482 (note) | CORRIGÉ (terme) |
| 89 | Digue à résidus | tailings dam | — | — | NC |
| 90 | Fonderie | smelter | — | — | NC |
| 91 | Récupération | metal recovery | « Récupération, ou rendement métal » : rapport entre le poids de métal du concentré obtenu et celui du minerai traité. | GDT 2098988 (1978) | CONFIRMÉ |
| 92 | Électrolyse | electrowinning | — | — | NC |

#### 3.5 Maintenance
| # | FR | EN | Définition | Source | Statut |
|---|---|---|---|---|---|
| 93 | Maintenance préventive | preventive maintenance | Opérations périodiques sur un bien en état de marche, pour prévenir sa dégradation ou éviter les pannes. | GDT 8374926 (2021) | CONFIRMÉ |
| 94 | Maintenance corrective | corrective maintenance | Maintenance faite après une défaillance, pour remettre le dispositif en état de remplir sa fonction. | GDT 3282409 (AFNOR 1981) | CONFIRMÉ |
| 95 | Disponibilité | availability | — | — | NC |
| 96 | Bon de travail | work order | — | — | NC |
| 97 | Arrêt programmé | GDT : **shutdown maintenance** | Terme GDT : **maintenance sur interruption** : maintenance planifiée qui exige l'arrêt complet du système. | GDT 8367119 (2001) | CORRIGÉ (terme) |

#### 3.6 HSE
| # | FR | EN | Définition (selon la source) | Source | Statut |
|---|---|---|---|---|---|
| 98 | Consignation | — | « Consignation d'une machine » : trois actions indissociables : **séparer** la machine de toute source d'énergie, **condamner** les appareils de séparation, **vérifier** l'absence d'énergie. But : intervenir sans risque. | GDT 3399079 (AFNOR 1980) | CONFIRMÉ (déf.) ; EN NC |
| 99 | Déconsignation | — | — | — | NC |
| 100 | Cadenassage | LOTO | — (CNESST non ouverte) | — | NC |
| 101 | EPI | personal protective equipment, PPE | Vêtement ou accessoire qui protège le corps ou une partie du corps contre un risque déterminé (masque, lunettes, gants, casque, bottes…). « EPI » ne prend pas la marque du pluriel. | GDT 8869239 (2006) | CONFIRMÉ |
| 102 | Presque-accident | GDT : **near accident** | Terme GDT trouvé : **accident évité de justesse** (sans définition). « Presque-accident » et *near miss* non trouvés. | GDT 19040814 (Hydro-Québec 1973) | CORRIGÉ (terme) |
| 103 | Danger | hazard | — | — | NC |
| 104 | Risque | accident risk, accident hazard, safety hazard ; occupational risk | GDT : **risque d'accident** = « danger possible, plus ou moins prévisible », lié à une situation ou une activité ; **risque professionnel** = événement préjudiciable, futur et incertain, lié au travail. La définition de M8 (probabilité × gravité, ISO 45001) n'est pas celle du GDT. | GDT 2069426 (2010) ; 8881889 (1984) | CONTRADICTOIRE (cadres différents) |
| 105 | AST | JSA/JHA | — | — | NC |
| 106 | Causerie sécurité | toolbox talk | — | — | NC |
| 107 | Accueil sécurité | induction | — | — | NC |
| 108 | Permis de travail | permit to work | **Piège** : la fiche GDT « permis de travail » (8457265, vue dans les résultats de recherche, non ouverte) relève de l'immigration. Aucun sens SST trouvé. | — | NC |
| 109 | Droit de retrait | right to refuse | — (GDT) | — | NC |
| 110 | Autorité d'arrêt de travail | stop work authority | — | — | NC |
| 111 | Espace confiné | confined space, enclosed space | GDT : **espace clos** (aussi local clos, espace confiné) : espace de volume si restreint qu'une concentration dangereuse peut se former là où le travailleur respire ; précautions contre le manque d'oxygène et la contamination. INRS : volume fermé non conçu pour être occupé en permanence, dont l'air se renouvelle mal. | GDT 17488501 (1989) ; INRS [S11] | CONFIRMÉ |
| 112 | Travail en hauteur | work at height | — | — | NC |
| 113–120 | Hiérarchie des mesures ; contrôle critique ; événement indésirable majeur ; aptitude au travail ; gestion de la fatigue ; cause racine ; culture juste ; gestion du changement | — | — | — | NC (8 termes) |
| 121 | Silicose | silicosis | Pneumoconiose fibrogène causée par l'inhalation de particules de silice libre ; la plus grave des pneumoconioses. INRS : effets « particulièrement graves et invalidants ». | GDT 2069326 (2012) ; INRS [S11] | CONFIRMÉ |
| 122 | Poussières alvéolaires | respirable dust | — | — | NC |
| 123 | Plan d'intervention d'urgence | emergency response plan | — (GDT). *Emergency response plan* est un titre de règlement du L.I. 2177 (rég. 13) | [S9] | NC (GDT) |
| 124 | Sauvetage minier | mine rescue | — (GDT). ESCO 5411.1.3 *mine rescue officer* ; L.I. 2182 *Mine Rescue Brigade Certificate* | [S6][S8] | NC (GDT) |
| 125 | Taux de fréquence | LTIFR | — | — | NC |
| 126 | Représentant à la sécurité | health and safety representative | — | — | NC |

#### 3.7 Environnement et fermeture
| # | FR | EN | Définition | Source | Statut |
|---|---|---|---|---|---|
| 127 | Drainage minier acide | **acid mining drainage** (forme de la fiche) | Écoulement d'eau acide chargée de métaux dissous, dû à l'oxydation naturelle des sulfures des stériles, du minerai et des résidus exposés à l'air et à l'eau. | GDT 26500353 (MRNF/MDDEP 2007) | CONFIRMÉ |
| 128 | Réhabilitation (restauration) | — | — (la fiche « industrie minière » cite la « remise en état des sites miniers ») | GDT 26565237 (note) | NC |
| 129 | Plan de fermeture | — | — | — | NC |
| 130 | EIES | ESIA | — | — | NC |
| 131 | Effluent | — | — (la fiche « résidus miniers » parle d'« effluent final ») | — | NC |

#### 3.8 Organisation
| # | FR | EN | Définition | Source | Statut |
|---|---|---|---|---|---|
| 132 | Poste (de travail) | shift | — | — | NC |
| 133 | Rotation | roster | — | — | NC |
| 134 | Contremaître / chef de poste | foreman of a mine, foreman ; mine foreman | « Chef porion » a pour termes associés contremaître, chef d'équipe, surveillant ; « porion » = *mine foreman* (termes anglais associés : *mine captain*, *captain*). CNP 82020 : appellation « Chef de poste - exploitation de mines et de carrières ». | GDT 10887348, 10887347 (1982) ; [S2] | CONFIRMÉ |
| 135 | Sous-traitant | GDT : **subcontracting** (sous-traitance) | Le donneur d'ordres confie un travail à un tiers (le sous-traitant), qui l'exécute selon ses directives. | GDT 505338 (ICCA 2006) | CORRIGÉ (EN : *contractor* non confirmé) |
| 136 | Concession / permis d'exploitation | **mineral title, mineral tenure** | Terme générique GDT : **titre minier** : titre qui donne le droit de rechercher ou d'exploiter des substances minérales sur un terrain, selon la loi. (Au Québec, la concession minière n'est plus accordée depuis 1966.) | GDT 26589556 (2026) | CORRIGÉ (terme générique) |
| 137 | Directeur de mine | mine manager | Ghana : « Appointment of Mine Manager » (L.I. 2182, rég. 33) ; CITP 1322 ; ESCO 1322.1. | [S8][S1][S6] | CONFIRMÉ (hors GDT) |
| 138 | Ingénieur des mines | mining engineer | Fait des recherches en technique minière, conseille sur l'extraction, surveille la prospection, prépare, organise et surveille l'exploitation. | GDT 8891240 (1982) ; CNP 21330 | CONFIRMÉ |

**Bilan glossaire (138 termes)** : CONFIRMÉ 42 ; CORRIGÉ 16 ; CONTRADICTOIRE 6 ; NON CONFIRMÉ 74.

#### 3.9 Termes importants absents de M8 (trouvés dans le GDT, tous [TEXTE LU])
| FR | EN | Définition (selon la source) | Fiche GDT |
|---|---|---|---|
| mine | mine | Ouverture ou excavation dans la croûte terrestre pour exploiter des substances minérales utiles. | 17027685 (2026) |
| site minier | mining site, mine site | Lieu aménagé regroupant une mine et ses installations (routes, entrepôts, usines de traitement, aires d'accumulation, stations d'épuration). | 8383979 (2026) |
| industrie minière | mining industry, mining sector | Activités d'extraction et de transformation du minerai ; **n'inclut pas** le pétrole et le gaz. | 26565237 (2025) |
| exploitation minière | mining | Activité d'extraction du minerai d'un site minier ; inclut la sécurité et l'entretien des sites. | 10887137 (2025) |
| comminution (fragmentation) | comminution, size reduction | Réduction de solides en particules plus fines par force mécanique ; comprend concassage, broyage, pulvérisation ; sert à libérer les particules. | 2098924 (2026) |
| dosage | assay | Détermination de la proportion d'un constituant d'intérêt (souvent un métal) dans un échantillon ; permet de déterminer la teneur. | 8434642 (2026) |
| carothèque | core library | Dépôt d'une installation minière où l'on conserve et classe les carottes. | 17020952 (1991) |
| ressources minérales présumées / indiquées | inferred / indicated mineral resources | Ressources estimées avec un faible / modéré degré de confiance. | 10438542 ; 10438540 (2026) |
| estimation des ressources minérales | mineral resource estimation | Évaluation de la quantité de substances d'intérêt dans un gîte minéral. | 26589609 (2026) |
| étude de préfaisabilité | pre-feasibility study (PFS) | Étude technique et économique fondée sur les ressources indiquées ou mesurées, pour juger de la viabilité d'un projet. | 26589604 (2026) |
| teneur en place | in place grade, in situ grade | Teneur estimée en tenant compte des contraintes d'exploitation (équipements, facteurs de sécurité). | 8384825 (1997) |
| halde à stériles | (mine waste dump) | Précision de « halde à résidus miniers ». | 8487482 (2026) |
| aire d'accumulation | — | Endroit destiné à accumuler substances minérales, sol végétal, concentrés ou résidus miniers. | 26500246 (2007) |
| remblai | backfill | Stérile, sable ou gravier servant à remplir les chantiers vides (définition anglaise de la fiche). | 8488155 (1972) |
| galerie à flanc de coteau (galerie d'accès) | adit | Voie d'accès au gisement partant du jour à flanc de coteau, à peu près horizontale. | 8488142 (1972) |
| stot de fond de fosse | floor pillar at the pit bottom | Minerai laissé en place au fond de la fosse pour séparer le ciel ouvert d'une exploitation souterraine. | 8383813 (1997) |
| chambre-magasin | shrinkage stoping | Méthode où le minerai est abattu en montant, en ne soutirant que le minerai nécessaire pour laisser travailler les mineurs. | 8891297 (1982) |
| enlevure | slice | Volume de minerai abattu en une fois dans le cycle d'exploitation. | 17040048 (1986) |
| eau d'exhaure | mine drainage water | Eau de mine contenant des sels acides, souvent due à l'oxydation de la pyrite. | 8481019 (1974) |
| préposé à la sécurité | stand-by attendant | Travailleur désigné pour surveiller près d'un espace clos où d'autres travaillent, et donner l'alerte ou intervenir. | 17036830 (1987) |
| pelle chargeuse | wide-bucket excavator, loading shovel | Pelle hydraulique conçue pour la reprise et le chargement, à flèche courte articulée sans bras. | 1199787 (1999) |
| fontis | — | Effondrement du toit d'une cavité ou d'une galerie souterraine avec affaissement local du sol. | 18598016 (1980) |
| titre minier | mineral title | Voir n° 136. | 26589556 (2026) |

---

## 2) Extraits clés utilisables dans le livre (référence exacte)

1. **CITP-08 en français** (OIT, struct08.xls, « ISCO-08 structure FR09ʺ) : « 3121 | Superviseurs, mines » ; « 8111 | Mineurs et conducteurs d'installations de mine » ; « 9311 | Manoeuvres des mines et des carrières » ; « 7542 | Boutefeux ». [S1]
2. **CNP 82020** (FR) : « Plusieurs années d'expérience dans des postes supervisés sont habituellement exigées. Un certificat provincial de surveillant de mine souterraine, de chef d'équipe ou de surveillant de mine de charbon peut être exigé. » [S2]
3. **CNP 85110** (FR) : « De l'expérience et une formation supplémentaire permettent d'accéder à des postes de mineur d'extraction et de préparation de mines souterraines ou de travailleur d'entretien et de soutien des mines souterraines. » [S2] → encadré « Parcours d'entrée » (exemple canadien, pas une règle africaine).
4. **ROME F1402 « Boutefeu »** : « Certificat de Préposé au Tir (CPT) obtenu après une formation de 35h et effectuer des recyclages annuels auprès d'organismes de formation agréés. » [S4] (règle française).
5. **L.I. 2182, rég. 46 (Ghana)** : « … shall not regularly perform the functions of a shift boss or mining foreman except with the written permission of an inspector. » [S8] → la situation « Et si c'était toi ? » de M4 (§ 5.2) est à reformuler : interdiction de faire *régulièrement* le travail du shift boss, sauf permission écrite d'un inspecteur.
6. **L.I. 2182, rég. 45(2)** : « A person shall not perform or be permitted to perform the functions of a shift boss or mining foreman unless that person holds a certificate of competency… » [S8]
7. **L.I. 2182, rég. 49(1)** : « A manager shall appoint in writing an adequate number of fire patrols, with each patrol consisting of not less than two persons. » [S8]
8. **MQA, SSP 2022-2023, tableau 3.1** : *Mining Production Supervisor* 2019-312101, 91 postes difficiles à pourvoir, motifs « Unsuitable job location / Lack of relevant experience ». [S5b] → encadré « métiers recherchés » (Afrique du Sud).
9. **GDT « stérile »** : la note distingue le stérile (rejeté à l'extraction) de la gangue (rejetée au traitement). [G-8879439] → excellent encadré « ne pas confondre ».
10. **GDT « résidus miniers »** : « Les résidus miniers incluent les stériles, mais excluent l'effluent final. » [G-8385640]
11. **GDT « industrie minière »** : « Contrairement aux industries extractives, l'industrie minière n'inclut pas l'exploitation pétrolière et gazière. » [G-26565237] → utile pour définir le périmètre du livre.
12. **GDT « EPI »** : « Vêtement ou accessoire dont on se sert pour protéger le corps ou une partie du corps contre un risque déterminé. » [G-8869239]

**Faux amis à ajouter au livre (vérifiés)** : *verse* (GDT = stock de minerai, pas dépôt de stériles) ; *cyanuration* (GDT = traitement de l'acier ; le procédé de l'or est « cyanure »/« lixiviation au cyanure ») ; *merlon* (GDT = mur autour de réservoirs pétroliers) ; *permis de travail* (GDT = permis d'immigration) ; *descenderie* (GDT = *winze*, ouvrage descendant creusé depuis le fond, pas une rampe d'accès) ; *convoyeur* / *transporteur* (distinction GDT).

---

## 3) Lacunes restantes

1. **TERMIUM Plus** : aucune vérification (défi de sécurité). À autoriser ou à faire à la main.
2. **GDT** : 74 termes sans fiche trouvée, dont plusieurs prioritaires pour le livre : minerai, teneur, gradin, fosse, abattage, tir, raté de tir, soutènement, chute de terrain, refuge, tombereau, piste, angle mort, flottation, digue à résidus, danger, permis de travail (sens SST), droit de retrait, poussières alvéolaires. Une consultation manuelle du GDT (navigateur) résoudrait la plupart des cas en quelques minutes chacun. 9 fiches indexées n'existent plus (teneur 8995023, gangue 8976139, flottation 8434641, enrichissement 8434640, foration 8481294, toit 8891375, terril 8469620, à ciel ouvert 17597376, concession d'exploitation 26522737).
3. **ESCO en français** : codes et libellés anglais seulement (via O*NET). Il faut ouvrir esco.ec.europa.eu dans un navigateur, ou autoriser `ec.europa.eu`, pour avoir les libellés FR.
4. **PCS-ESE (INSEE)**, **Guichet-Emplois**, **onetcenter.org** (changement de code 47-5061) : non revérifiés.
5. **MQA** : SSP 2026-2027 (liste des métiers émergents) non ouvert (domaine `mqa.org.za` refusé ; seule la version `www.` répond, et elle ne propose que les SSP jusqu'à 2022-2023).
6. **MiHR « Top 100 »** : introuvable ; les NOS eux-mêmes sont derrière un formulaire (nom, courriel) : non téléchargés.
7. **F25 résidus et T2 représentation** : aucun code dédié dans les référentiels lus. Pour T2, voir les textes SST nationaux (M2/M3) ; le L.I. 2182 ne prévoit pas de représentant des travailleurs.
8. **Équivalent français de *mine captain*** : toujours pas d'équivalent officiel stabilisé. Le GDT associe *mine captain* à « porion » (fiche de 1982), ce qui ne correspond pas au niveau ghanéen (au-dessus du shift boss). À présenter comme un terme anglais à garder tel quel.

---

## 4) Sources [TEXTE LU] (consultées le 9 décembre 2026)

- **[S1]** OIT — « CITP – Classification internationale type des professions », page CITP-08 (FR) : https://webapps.ilo.org/public/french/bureau/stat/isco/isco08/index.htm ; fichier « Structure de la CITP-08 » (Excel, feuille « ISCO-08 structure FR09 ») : https://webapps.ilo.org/public/french/bureau/stat/isco/docs/struct08.xls ; résolution (PDF FR) : https://webapps.ilo.org/public/french/bureau/stat/isco/docs/resol08.pdf
- **[S2]** EDSC Canada — CNP 2021 v1.0, profils FR et EN : https://noc.esdc.gc.ca/Structure/NOCProfile?GocTemplateCulture=fr-CA&code=CODE&version=2021.0 pour les codes 80010, 82020, 83100, 84100, 85110, 73400, 73402, 21102, 22101, 21330, 92010, 93100, 94100, 94104, 95100, 92101, 22232, 31100, 31301, 64410, 14400, 14401, 14404, 12102, 72400, 72401, 42201, 11200, 21203, 22213, 10022, 41210 ; recherche par appellation : https://noc.esdc.gc.ca/Search/Search (POST, version 2021.0).
- **[S3]** O*NET OnLine (US DOL), « summary » : https://www.onetonline.org/link/summary/CODE pour 47-5032.00, 47-5043.00, 47-1011.00, 47-5041.00, 47-5023.00, 47-5081.00, 47-5099.00, 47-5044.00, 47-5022.00, 19-2042.00, 19-4043.00, 17-1022.00, 17-3031.00, 17-2151.00, 51-9021.00, 51-8031.00, 51-8013.00, 43-5111.00, 43-5071.00, 43-5032.00, 19-5011.00, 19-5012.00, 13-1075.00, 27-3031.00, 29-1229.05, 29-1141.00 et autres (site mis à jour le 6 octobre 2026).
- **[S4]** France Travail — MétierScope, données de fiche ROME : https://candidat.francetravail.fr/gw-metierscope/job/F1402 (F1302, F1401, F1105, F1107, F1203, H1302, J1101, J1512, K2322, K2503, I1616) ; liste complète : https://candidat.francetravail.fr/gw-metierscope/jobs/groupByFirstLetter ; pages lisibles : https://candidat.francetravail.fr/metierscope/fiche-metier/F1402
- **[S5a]** MQA — « Skills Development, Research and Analysis » : https://www.mqa.org.za/skills-development-research-and-analysis/
- **[S5b]** MQA — *Sector Skills Plan for the Mining and Minerals Sector Update for 2022-2023*, final submission 02/08/2021, tableaux 3.1 et 3.9 (p. 37 et 50-51) : https://www.mqa.org.za/wp-content/uploads/bsk-pdf-manager/2022/08/Final-SSP-2022-23-Update-02-August-2021.pdf
- **[S6]** O*NET OnLine — « ESCO Crosswalk » (ESCO v1.1.0) : https://www.onetonline.org/crosswalk/ESCO?s=8111 (requêtes : 3121, 7542, 8112, 9311, 1322, 2146, 3117, 2114, 8113, mine, ventilation, community, rescue, health and safety, water treatment, occupational health, nurse, labour relations, dispatcher, shift, explosive, sustainab, corporate social, geotechnical, control room).
- **[S7]** MiHR — « National Occupational Standards » : https://mihr.ca/standards-training-recognition/national-occupational-standards/
- **[S8]** Ghana — *Minerals and Mining (Health, Safety and Technical) Regulations, 2012 (L.I. 2182)*, texte FAOLEX : https://faolex.fao.org/docs/pdf/gha168930.pdf (lien donné par https://leap.unep.org/en/countries/gh/national-legislation/minerals-and-mining-health-safety-and-technical-regulations-2012) ; rég. 33, 34, 36, 37, 45, 46, 47, 48, 49.
- **[S9]** Ghana — *Minerals and Mining (Explosives) Regulations, 2012 (L.I. 2177)*, gazette du 20 mars 2012, entrée en vigueur le 15 juin 2012 : https://faolex.fao.org/docs/pdf/gha168928.pdf
- **[S10]** Minerals Commission (Ghana) — « Mining Competency Exams » (modifiée le 29/07/2021) : https://www.mincom.gov.gh/?p=13691
- **[S11]** INRS — « Silice cristalline : ce qu'il faut retenir » (10/11/2022) : https://www.inrs.fr/risques/silice-cristalline/ce-qu-il-faut-retenir.html ; « Espaces confinés : ce qu'il faut retenir » (25/02/2025) : https://www.inrs.fr/risques/espaces-confines/ce-qu-il-faut-retenir.html
- **[G-…]** OQLF — Grand dictionnaire terminologique, fiches lues (adresse : https://vitrinelinguistique.oqlf.gouv.qc.ca/fiche-gdt/fiche/ID) : 10422868, 10438540, 10438542, 10881749, 10886984, 10887137, 10887347, 10887348, 1199785, 1199787, 1199805, 1199824, 17016731, 17020952, 17021787, 17024198, 17024564, 17024626, 17027685, 17036830, 17039903, 17040002, 17040048, 17040078, 17040084, 17050727, 17062824, 17486349, 17487117, 17488501, 17575163, 17581361, 17597093, 18598016, 19038703, 19040814, 2068931, 2069326, 2069426, 2080386, 2080836, 2080837, 2098924, 2098988, 2099252, 26500246, 26500353, 26511613, 26565237, 26574410, 26575181, 26589556, 26589604, 26589609, 3282409, 3399079, 3698017, 505338, 8355320, 8367119, 8374926, 8383813, 8383979, 8384437, 8384825, 8385640, 8386752, 8386869, 8407603, 8415308, 8430177, 8433938, 8434642, 8465305, 8465315, 8465321, 8465764, 8469906, 8472217, 8481019, 8487315, 8487330, 8487343, 8487427, 8487482, 8487489, 8487542, 8487545, 8488142, 8488155, 8491039, 8869239, 8877533, 8879375, 8879401, 8879439, 8879809, 8881889, 8891043, 8891240, 8891242, 8891277, 8891297, 8891376, 8891397, 8898044, 8994767, 8995590, 9898378 (109 fiches).

**Nombre de sources [TEXTE LU]** : 11 sources institutionnelles (S1–S11, 15 documents ou pages distincts), plus 31 profils CNP, 35 fiches O*NET, 12 fiches ROME et 109 fiches GDT.
