# M4 — Métiers, postes, titres et hiérarchie dans les mines industrielles

*Rapport de recherche documentaire — agent M4 — 9 décembre 2026. Portée : mines industrielles en Afrique (hors EMAPE, hors pétrole et gaz).*

---

## 0) Méthode, limites et lacunes (à lire en premier)

### 0.1 Ce qui a été fait
- 18 recherches web (moteur de recherche avec extraits et résumés). Recherches ciblées sur les sites officiels quand c'était possible (noc.esdc.gc.ca, onetonline.org, francetravail.fr, esco.ec.europa.eu).
- Croisement avec les sources déjà relevées dans l'audit du projet (`ETAPE-1-AUDIT-ET-CARTOGRAPHIE-NIVEAU-1.md`, source S5).

### 0.2 Limite majeure : aucune page n'a pu être ouverte
- **Tous les sites ont été refusés** pendant cette session, avec WebFetch comme avec curl : ILO/isco.ilo.org, ESCO (ec.europa.eu), O*NET, NOC Canada, France Travail, MQA, MiHR, openriskmanual.org, ccss.public.lu. Ils ne sont pas autorisés dans les réglages réseau de la session.
- **Conséquence : toutes les sources de ce rapport sont au niveau [EXTRAIT]**. Aucune n'est [TEXTE LU]. Les informations viennent des extraits et résumés du moteur de recherche. Elles sont utiles pour s'orienter, mais **doivent être revérifiées sur la page d'origine avant publication**.
- Pour finir le travail, il faudrait autoriser au minimum : `isco.ilo.org`, `ilostat.ilo.org`, `esco.ec.europa.eu`, `noc.esdc.gc.ca`, `www.onetonline.org`, `candidat.francetravail.fr`, `mqa.org.za`, `mihr.ca`, `www.mincom.gov.gh`, `www.acts.co.za`, `www.goafricaonline.com`.

### 0.3 Légende des codes dans les tableaux
| Marque | Sens |
|---|---|
| ✅ | Code et intitulé vus dans un extrait de la source officielle pendant cette session [EXTRAIT]. |
| ◐ | Code vu par une source secondaire (table de correspondance tierce, ou audit antérieur via un site tiers). |
| ❓ | Code **connu de l'agent mais NON vérifié** pendant cette session. **[DÉDUIT] — à vérifier avant tout usage dans le livre.** Il est donné seulement pour faire gagner du temps au vérificateur. |

### 0.4 Lacunes
1. **ESCO** : aucune fiche métier lue. On a seulement le principe : chaque profession ESCO correspond à un seul code CITP-08 [5]. Les intitulés français ESCO restent à extraire, par exemple avec le fichier CSV téléchargeable d'ESCO.
2. **CITP-08 / ISCO-08 en français** : les intitulés officiels français (OIT) n'ont pas été lus. On sait seulement que l'OIT publie un index CITP-08 en Excel et en CSV [1].
3. **OFO sud-africain** : seulement 3 codes vus (liste des postes difficiles à pourvoir de la MQA, 2019-2020) [30]. Les listes de métiers prioritaires des Sector Skills Plans de la MQA (2022-2023, 2026-2027) existent [31][32], mais leur contenu n'a pas été lu.
4. **MQA (qualifications)** : aucune qualification lue (intitulés, niveaux NQF).
5. **MiHR « Top 100 mining-centric occupations »** : **non trouvé**. On sait seulement que le MiHR tient des normes professionnelles nationales (NOS) pour 7 métiers, dont mineur souterrain et mineur de surface [34][35][36][37].
6. **Organigrammes publics** (rapports NI 43-101 / JORC) : on a repéré des rapports qui ont une section « Manpower » ou « Mine Workforce » (Kubi au Ghana, Wassa, Bibiani, Namoya en RDC) [73], mais **aucun contenu d'organigramme n'a été lu**.
7. **Rôles du permis de travail** (émetteur, receveur, autorité de zone) : non couverts ici, faute de source trouvée. Voir le rapport M8.
8. **Afrique lusophone, Afrique du Nord, RDC** : aucune offre d'emploi ni organigramme trouvé pendant cette session.

---

## 1) Les référentiels de métiers : ce qu'ils sont et ce qu'on en a vérifié

| Référentiel | Organisme / portée | Ce qui a été confirmé (extraits) | Statut |
|---|---|---|---|
| **CITP-08 / ISCO-08** | OIT, international. Version actuelle publiée en 2008, « quatrième itération ». Index téléchargeable en Excel et en CSV [1]. | 1322 *Mining managers* (dans le groupe 132, directeurs de la production, des mines, de la construction et de la distribution) [2] ; 2146 *Mining engineers, metallurgists and related professionals* [3] ; 8111 mineurs et carriers, 3121 superviseurs des mines, 7542 boutefeux, groupe 811 (conducteurs d'installations de mines et de traitement des minerais) — vus dans l'audit via des sites tiers [4]. | ◐ (sources secondaires) |
| **ESCO** | Union européenne, multilingue, dont le français. | Chaque profession ESCO est rattachée à **exactement un** code CITP-08 [5]. | Principe ✅ ; fiches non lues |
| **CNP / NOC 2021** | Canada (EDSC), bilingue. Une version **NOC 2026 v1.0** existe aussi [10]. | 82020, 83100, 84100, 85110, 73402, 73400 (voir § 1.1) [6]–[11] ; intitulés français 82020 et 84100 vus sur Québec.ca [12][13]. | ✅ |
| **O*NET / SOC** | États-Unis (Département du Travail / BLS). | 47-5032, 47-5043, 47-1011, 47-5041, 47-5023, 47-5081, 47-5099 [15]–[21]. Les codes ont changé en 2019 (ex. : boulonneur de toit 47-5061 → 47-5043) [20]. | ✅ |
| **ROME** | France Travail (France). | F1402 « Extraction solide » ; F1302 « Conduite d'engins de terrassement et de carrière » ; F1401 « Extraction liquide et gazeuse » [23]–[27]. | ✅ |
| **PCS-ESE** | INSEE (France). | 621g : ouvriers qualifiés de l'extraction (ex. : abatteur, purgeur) ; 671d : **aides-mineurs** et ouvriers non qualifiés de l'extraction [28][29]. | ✅ |
| **OFO** | Afrique du Sud (DHET / SETA). | 2017-132104 *Engineering Manager* ; 2017-132201 *Mining Operations Manager* ; 2017-214601 *Mining Engineer* (postes difficiles à pourvoir, MQA, 2019-2020) [30]. | ✅ (3 codes seulement) |
| **MQA** | Mining Qualifications Authority, Afrique du Sud. | Publie des Sector Skills Plans avec une liste de métiers prioritaires fondée sur l'OFO, et une liste des « métiers émergents » (2026-2027) [31][32]. Publie aussi un guide des carrières [33]. | Existence ✅ ; contenu non lu |
| **MiHR** | Conseil RH de l'industrie minière, Canada. | 7 NOS, dont mineur souterrain et mineur de surface. Révision environ tous les 5 ans. Utilise la CNP pour définir les métiers [34]–[37]. Publie aussi des études par métier (techniciens miniers, 2024) [38]. | Partiel |

**[DÉDUIT]** La correspondance entre OFO 2017-214601 (*Mining Engineer*) et CITP 2146 laisse penser que l'OFO sud-africain dérive ses codes de la CITP-08 (les 4 premiers chiffres après l'année). C'est à confirmer sur la documentation du DHET.

### 1.1 Détail CNP 2021 (Canada) — la seule échelle « débutant → encadrement » entièrement sourcée
| Code | Intitulé EN | Intitulé FR (Québec.ca) | Niveau FEER/TEER | Ce que disent les extraits |
|---|---|---|---|---|
| 85110 | Mine labourers | (manœuvres des mines — FR non vu) | TEER 5 | Travaux généraux pour aider à l'extraction et aux services souterrains ; peut évoluer vers 83100 ou 84100 avec expérience et formation [9]. |
| 84100 | Underground mine service and support workers | Personnel de soutien des mines souterraines [13] | TEER 4 | Exemples : cheminées à minerai, convoyeurs, construction et entretien des galeries. Expérience de manœuvre des mines généralement exigée. Équivalent CNP 2016 : 8411 [8]. |
| 83100 | Underground production and development miners | (mineurs d'extraction et de préparation — CNP 2016 8231 [12bis]) | TEER 3 | Forent, minent, conduisent des machines d'abattage, creusent galeries et puits. Les apprentis sont inclus. Un **permis provincial de boutefeu** peut être exigé. Évolution possible vers surveillant [7]. |
| 73402 | Drillers and blasters – surface mining, quarrying and construction | — | — | Exclu de 83100 et 84100 (métier distinct, en surface) [8][11]. |
| 73400 | Heavy equipment operators | — | — | Exclu de 82020 [6]. |
| 82020 | Supervisors, mining and quarrying | Surveillants/surveillantes de l'exploitation des mines [12] | TEER 2 | Coordonnent le travail des mineurs, veillent à la sécurité. Plusieurs années d'expérience exigées. Une **certification provinciale** de surveillant de mine souterraine, de *shift boss* ou de surveillant de mine de charbon peut être requise [6]. |

Appellations du Guichet-Emplois (Job Bank) vues dans les extraits : *Bolter Operator – Underground Mining*, *Undercutter Operator – Underground Mining*, *Blaster Helper – Underground Mining*, *Crusher Operator – Underground Mining* [14]. Ce sont des postes peu visibles mais réels.

---

## 2) Tableaux par famille

Colonnes : métier/poste | appellations FR | EN | code(s) | niveau (D = débutant, Q = qualifié, E = encadrement) | source(s).
Rappel : ❓ = non vérifié, à contrôler ; ◐ = source secondaire ; ✅ = extrait de la source officielle.

### F01 Direction du site
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Directeur de mine / directeur général du site | Directeur de mine, directeur général (de site), directeur des opérations | Mine manager, General Manager (GM), Mining Operations Manager | CITP 1322 ◐ ; OFO 2017-132201 ✅ ; CNP 80010 ❓ | E | [2][30] ; offres [52][69] |
| Manager légal (statutaire) | « Manager » au sens de la loi (souvent traduit « directeur ») | Manager (MHSA, Afrique du Sud) ; Mine manager (L.I. 2182, Ghana) | — (désignation légale, pas un code de métier) | E | [60][61][64][65] |
| Directeur adjoint d'usine | Directeur adjoint de l'usine | Deputy plant manager | — | E | [48] (Mali) |

### F02 RH et relations de travail
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Directeur RH | Directeur des ressources humaines (H/F) | HR Manager / Director | CITP 1212 ❓ | E | [68] (offre Guinée, 2024) |
| Chargé de recrutement | Officier acquisition des talents | Talent acquisition officer | CITP 2423 ❓ | Q | publication LinkedIn (Nimba Mining Company, Guinée) [71] |

### F03 Formation et compétences
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Moniteur-formateur engins | Moniteur formateur engins lourds et camions-bennes | Heavy equipment / haul truck trainer | CITP 2320 ou 2424 ❓ | Q | [68] (Guinée) |
| Formateur procédé | (titre anglais utilisé en Côte d'Ivoire) | Senior Process Trainer | — | Q/E | [51] (Lafigué, offre expirée) |
| Superintendant HSE formation | Surintendant HSE opérations et formation | HSE Superintendent – Operations & Training | — | E | [72] (Bouygues Construction) |

### F04 Finance et contrats
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Contrôleur de gestion / comptable de site | Contrôleur de gestion, comptable | Site accountant, cost controller | CITP 2411 ❓ | Q | aucune source minière lue — lacune |
| Contrôleur de documents | Contrôleur de document | Document controller | CITP 4415 ❓ | Q | [46bis] (offre GoAfrica Mali, job-18826) |

### F05 Conformité, juridique, autorités
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Juriste / responsable conformité | Juriste minier, responsable conformité | Legal counsel, compliance officer | CITP 2611 ❓ | Q/E | lacune |
| Inspecteur des mines (côté État, pas employé de la mine) | Inspecteur des mines | Inspector of Mines ; Chief Inspector of Mines (Ghana) | — | E | [53] (certificats délivrés par le Chief Inspector of Mines, Ghana) |
*Remarque : la connaissance du Code minier national est exigée dans certaines offres (ex. : « bonne maîtrise du Code minier malien », surintendant de l'ingénierie minière, B2Gold, Mali) [44].*

### F06 Relations communautaires
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Agent / responsable des relations communautaires | Agent de liaison communautaire, responsable relations communautaires | Community relations officer / superintendent | ❓ | Q/E | **lacune — rien trouvé** |

### F07 Informatique et télécoms
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Technicien informatique / radio | Technicien informatique, technicien télécoms | IT technician, radio/telecom technician | CITP 3512, 7422 ❓ | Q | lacune |

### F08 Exploration et géologie
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Géologue (exploration, mine, contrôle des teneurs) | Géologue, géologue de mine, géologue *grade control* | Geologist, mine geologist | CITP 2114 ❓ ; CNP 21102 ❓ ; O*NET 19-2042 ❓ | Q/E | lacune (codes à vérifier) |
| Technicien géologue | Technicien en géologie | Geological technician / technologist | CNP 22101 ❓ ; O*NET 19-4043 ❓ | Q | lacune |
| Foreur (sondage d'exploration) | Foreur, sondeur | Earth driller (except oil and gas), diamond driller | O*NET 47-5023 ✅ ; CITP 8113 ❓ | Q | [19] |
| Aide-foreur | Aide-foreur | Driller's helper / offsider | O*NET 47-5081 (helpers) ✅ | D | [21] |
⚠️ **Piège ROME** : dans une liste France Travail de 2026, « Foreur / Foreuse » est classé en **F1401 Extraction liquide et gazeuse** (pétrole et gaz), pas en F1402 [25]. Ce n'est donc pas un code à reprendre pour le foreur d'une mine solide.

### F09 Échantillonnage et laboratoire
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Opérateur de laboratoire | Opérateur de laboratoire | Laboratory operator / assayer | CITP 3111 ❓ | D/Q | [68] (Guinée, « quatre opérateurs de laboratoire ») |
| Échantillonneur | Échantillonneur | Sampler | ❓ | D | lacune |

### F10 Topographie
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Topographe de mine | Topographe, géomètre de mine | Mine surveyor | CITP 2165 / 3112 ❓ ; O*NET 17-1022 ❓ | Q | lacune |
| Aide-topographe / porte-mire | Aide-topographe | Survey assistant / chainman | ❓ | D | lacune |

### F11 Ingénierie, géotechnique, planification
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Ingénieur des mines | Ingénieur des mines, ingénieur minier, senior ingénieur des mines | Mining engineer | CITP 2146 ◐ ; OFO 2017-214601 ✅ ; CNP 21330 ❓ ; O*NET 17-2151 ❓ | Q/E | [3][30][52] |
| Technicien minier | Technicien des mines | Mining technician | CITP 3117 ❓ | Q | [38] (MiHR, étude 2024) |
| Surintendant de l'ingénierie minière | Surintendant de l'ingénierie minière | Mining engineering superintendent | — | E | [44] (B2Gold, Mali : ≥ 6 ans d'expérience) |
| Surintendant services techniques / planification | Surintendant des services techniques – planification minière | Technical services superintendent | — | E | [47] (Mali) |
| Directeur de l'ingénierie | — | Engineering Manager | OFO 2017-132104 ✅ | E | [30] |

### F12 Forage et minage (explosifs) ⚠️ principes seulement
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Boutefeu | Boutefeu, préposé au tir (France : titulaire du CPT) | Blaster, shotfirer, powderman | CITP 7542 ◐ ; O*NET 47-5032 ✅ ; ROME F1402 ✅ | Q (habilitation obligatoire) | [4][15][23][24] |
| Aide-boutefeu | Aide-boutefeu | Blaster helper | O*NET 47-5081 ✅ ; Job Bank (Blaster Helper) ✅ | D | [14][21] |
| Foreur-mineur de production (surface) | Foreur de production, foreur-dynamiteur | Driller and blaster – surface mining | CNP 73402 ✅ | Q | [8][11] |
| Surintendant forage et dynamitage | Surintendant forage et dynamitage | Drill & blast superintendent | — | E | [70] (Guinée) |
| Extracteur de roches | Extracteur / extractrice de roches | Rock extraction worker | ROME F1402 ✅ (appellation, décembre 2024) | Q | [26] |
*France : le Certificat de préposé au tir (CPT) est exigé pour la mise en œuvre des explosifs (formation d'environ 35 h selon France Travail) [23][24]. Règle française, à ne pas généraliser à l'Afrique.*

### F13 Extraction et production
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Manœuvre de mine / aide-mineur | Manœuvre des mines, aide-mineur | Mine labourer, mining helper | CNP 85110 ✅ ; PCS 671d ✅ ; O*NET 47-5081 ✅ ; CITP 9311 ❓ | D | [9][21][29] |
| Mineur souterrain (production et développement) | Mineur, mineur de fond, abatteur | Underground production and development miner | CNP 83100 ✅ ; CITP 8111 ◐ ; MiHR NOS ✅ | Q | [4][7][36] |
| Mineur de surface | Mineur de surface | Surface miner | MiHR NOS ✅ | Q | [37] |
| Purgeur | Purgeur (de mines) | Scaler | PCS 621g ✅ | Q | [28] |
| Boulonneur | Boulonneur, opérateur de boulonneuse | Roof bolter, bolter operator | O*NET 47-5043 ✅ ; Job Bank ✅ | Q | [14][16][20] |
| Conducteur de mineur continu (surtout charbon) | Conducteur de mineur continu | Continuous mining machine operator | O*NET 47-5041 ✅ | Q | [18] |
| Conducteur d'engins (pelle, chargeuse, camion) | Conducteur d'engins (de terrassement et de carrière) | Heavy equipment operator, haul truck operator | CNP 73400 ✅ ; ROME F1302 ✅ ; CITP 8342 ❓ | D/Q | [6][27] ; offres [68][74] |
| Chef d'équipe / porion | Chef d'équipe, porion, contremaître | Foreman, mining foreman, shift supervisor | — | E (1er niveau) | [39][53][60] |
| Chef de poste / shift boss | Chef de poste, superviseur de quart | Shift boss, shiftboss, shift supervisor | CITP 3121 ◐ ; CNP 82020 ✅ ; O*NET 47-1011 ✅ | E | [6][17][53]–[57] |
| Mine captain | (pas d'équivalent officiel ; « capitaine de mine » est un calque) | Mine captain | — | E | [53][58][59][62] |
| Surintendant des opérations | Surintendant des opérations mine à ciel ouvert / mine souterraine ; surintendant des mines | Mining / operations superintendent | — | E | [42][43][70] |
| Gestionnaire des opérations minières | Gestionnaire des opérations minières | Mining operations manager | OFO 2017-132201 ✅ | E | [30][69] |

### F14 Transport, circulation, dispatch
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Contrôleur pit | Contrôleur pit (titre vu au Mali, contenu de l'offre non lu) | Pit controller (sens à vérifier) | — | Q | [46] |
| Opérateur de grue | Opérateur/opératrice grue | Crane operator | CITP 8343 ❓ | Q | [68] (Guinée) |
| Dispatcheur | Dispatcheur | Dispatcher | ❓ | Q | lacune |
⚠️ **« Contrôleur » est un faux ami possible** : en français courant, c'est un vérificateur ou un auditeur. Dans une mine, « contrôleur pit » semble désigner une fonction opérationnelle. Le contenu de l'offre n'a pas été lu, donc le sens exact n'est pas établi.

### F15 Services souterrains (ventilation, gaz, lampisterie, remblai)
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Ouvrier de soutien souterrain | Personnel de soutien des mines souterraines | Underground mine service and support worker | CNP 84100 ✅ | Q | [8][13] |
| Préposé aux cheminées / convoyeurs | (inclus dans 84100) | Chute / conveyor operator | CNP 84100 ✅ | Q | [8] |
| Patrouille incendie (souterrain) | — | Fire patrol (L.I. 2182, reg. 49) | — | fonction légale | [60] |
| Préposé ventilation / gaz, lampiste | Agent de ventilation, lampiste | Ventilation officer, gas tester, lamp room attendant | ❓ | Q/D | **lacune** |

### F16 Traitement du minerai
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Opérateur d'usine / de traitement | Opérateur de traitement, opérateur d'usine | Mineral processing plant operator | CITP 811 (groupe) ◐ ; CITP 8112 ❓ ; CNP 94100 ❓ | Q | [4] |
| Opérateur de criblage | Opérateur criblage | Screening operator | — | D/Q | [49] (Burkina) |
| Opérateur de concasseur | Opérateur de concasseur | Crusher operator | Job Bank ✅ ; O*NET 51-9021 ❓ | Q | [14] |
| Superviseur de quart (procédé) | Superviseur de quart processing | Process shift supervisor | CNP 92010 ❓ | E | [71] (Guinée) |
| Superviseur de salle d'or (gold room) | Superviseur de salle d'or | Gold room supervisor | — | E (poste sensible, sûreté) | [71] |
| Surintendant métallurgie | Surintendant métallurgie | Metallurgy superintendent | — | E | extrait de recherche (Endeavour, Houndé, 2024, probablement périmé) |
| Métallurgiste | Ingénieur métallurgiste | Metallurgist | CITP 2146 ◐ | Q/E | [3] |
| Manœuvre de traitement | Manœuvre du traitement | Labourer in mineral processing | CNP 95100 ❓ | D | lacune |

### F17 Pesage, stockage, expédition
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Peseur / agent de pont-bascule | Peseur, agent de pesage | Weighbridge operator | CITP 4321 ❓ | D/Q | **lacune** |

### F18 Maintenance
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Électricien d'engins | Électricien d'engins | Mobile equipment / auto electrician | CITP 7412 ❓ | Q | [68] (Guinée) |
| Mécanicien tourneur | Mécanicien tourneur | Fitter-turner | CITP 7223 / 7233 ❓ | Q | [68] |
| Superviseur mécanique senior | (titre anglais au Burkina) | Mechanical Senior Supervisor | — | E | [49] |
| Surintendant mécanique | Surintendant mécanique | Mechanical superintendent | — | E | [45] (date et lieu de l'annonce incohérents dans les extraits : Mali/Sadiola ou Burkina) |
| Surintendant des équipements mobiles lourds | Surintendant des équipements mobiles lourds | Heavy mobile equipment (HME) superintendent | — | E | [70] (Guinée) |
| Surintendant section électrique | Surintendant section électrique | Electrical superintendent | — | E | [48] (Mali) |

### F19 Énergie et infrastructures
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Directeur de la centrale | Directeur/directrice de la centrale énergétique | Power station manager | — | E | [49] (Burkina) |
| Opérateur de centrale | Opérateur de centrale | Power plant operator | CITP 3131 ❓ | Q | lacune |

### F20 Eau, exhaure, pompage
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Pompiste d'exhaure / opérateur de traitement des eaux | Pompiste, opérateur station de traitement des eaux | Pump attendant, water treatment operator | CITP 3132 ❓ | D/Q | **lacune** |

### F21 SST et hygiène industrielle
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Surintendant HSE | Surintendant HSE | HSE Superintendent | — | E | [72] |
| Surintendant gestion des risques mortels | Surintendant, gestion des risques mortels | Fatal risk management superintendent | — | E | [50] (Barrick, Kéniéba, Mali, sept. 2026 ; détails non vérifiés) |
| Hygiéniste / inspecteur SST | Hygiéniste industriel, agent HSE | Occupational hygienist, safety officer | CITP 2263 / 3257 ❓ | Q | lacune |

### F22 Médecine du travail
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Médecin du travail, infirmier de site | Médecin du travail, infirmier | Occupational physician, site nurse | CITP 2211/2221 ❓ | Q/E | **lacune** |

### F23 Urgences et sauvetage minier ⚠️ principes seulement
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Sauveteur minier | Sauveteur minier (équipe de sauvetage) | Mine rescue team member | — (fonction certifiée) | Q | [62] : au Ghana, le **certificat de sauvetage minier** est exigé pour être mine captain en souterrain |

### F24 Sûreté et contrôle d'accès
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Agent de sûreté | Agent de sécurité / sûreté | Security officer / guard | CITP 5414 ❓ | D | lacune |
| Superviseur salle d'or | voir F16 | Gold room supervisor | — | E | [71] |

### F25 Résidus, stériles, déchets
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Ingénieur résidus / opérateur de parc à résidus | Ingénieur des résidus, opérateur digue | Tailings engineer, TSF operator | ❓ | Q/E | **lacune** (voir M5/M6 pour la norme GISTM) |

### F26 Environnement, réhabilitation, fermeture
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Directeur / responsable environnement | Directeur de l'environnement, responsable environnement | Environmental manager | CITP 2133 ❓ | E | [49bis] (GoAfrica Mali, job-16676) |

### F27 Achats, logistique, magasins
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Magasinier | Magasinier | Storeman, warehouse clerk | CITP 4321 ❓ | D/Q | lacune |
| Acheteur | Acheteur | Buyer / procurement officer | CITP 3323 ❓ | Q | lacune |

### F28 Services aux travailleurs (camp, restauration, transport du personnel)
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Agent de camp, cuisinier, chauffeur de bus | — | Camp attendant, cook, bus driver | CITP 9112, 5120, 8331 ❓ | D | **lacune** (voir M7) |

### F29 Projets et construction
| Métier/poste | FR | EN | Code(s) | Niveau | Sources |
|---|---|---|---|---|---|
| Surintendant HSE (construction) | Surintendant HSE | HSE Superintendent – management systems | — | E | [72] (Bouygues Construction) |
| Entrepreneurs de fonçage, creusement de puits et tunnels | (employés par des entreprises spécialisées) | Mine construction, shaft sinking, tunnelling contractors | CNP 83100 (les employeurs sont inclus dans la description) ✅ | Q | [7] |

### T1 Sous-traitants
| Constat | Sources |
|---|---|
| La CNP 83100 cite comme employeurs les mines **et les entreprises spécialisées** (construction minière, fonçage de puits, tunnels) : le même métier existe chez le propriétaire et chez le sous-traitant. | [7] |
| Exemples africains d'opérations confiées à des sous-traitants : AUMS (African Underground Mining Services) recrute des *underground shift supervisors* en Tanzanie ; Procrest Africa recrute un *shift boss* au Ghana (cabinet de recrutement). | [53][56] |

### T2 Représentation des travailleurs
| Constat | Sources |
|---|---|
| Pas de « métier » au sens des classifications. **Aucune source trouvée** dans cette session (rôles de délégué du personnel, représentant SST, *health and safety representative*). | lacune → voir M2/M3 |

---

## 3) Titres et hiérarchie

### 3.1 Échelle hiérarchique type d'une exploitation (production)
**[DÉDUIT]** à partir des sources citées. L'échelle varie selon l'entreprise, le pays et la taille du site.

| Niveau | Titres anglais vus | Titres français vus / usuels | Preuves |
|---|---|---|---|
| 0. Entrée | Mine labourer, helper, offsider | Manœuvre, aide-mineur, aide-boutefeu, aide-foreur | CNP 85110 (TEER 5) [9] ; O*NET 47-5081 [21] ; PCS 671d [29] |
| 1. Opérateur / ouvrier qualifié | Miner, operator, bolter, driller | Mineur, opérateur, conducteur d'engins, boulonneur, purgeur | CNP 83100/84100 [7][8] ; PCS 621g [28] |
| 2. Premier niveau d'encadrement | Foreman, mining foreman, shift supervisor | Chef d'équipe, **porion**, contremaître | OQLF : porion = *mine foreman* [39] ; Ghana : *mining foreman* certifié [60][62] |
| 3. Encadrement de poste | **Shift boss / shiftboss**, shift supervisor | **Chef de poste**, superviseur de quart | AngloGold Ashanti (Ghana), Barrick (Tanzanie), Gold One (Afrique du Sud) [53]–[57] ; CAWA (Guinée) [71] |
| 4. Encadrement de secteur | **Mine captain** | Pas d'équivalent stabilisé (chef de secteur, chef de mine ?) — **lacune** | Ghana [53][62] ; Zambie [58] ; Kenya [59] |
| 5. Direction de département | Superintendent ; underground manager | **Surintendant** (aussi orthographié « superintendant ») | Mali, Burkina, Guinée [42]–[48][70] ; Ghana [62] |
| 6. Direction fonctionnelle | Manager (mining, engineering, processing) | Directeur / responsable (ex. directeur de l'environnement) | [30][49bis] |
| 7. Direction du site | General Manager, Mine Manager | Directeur de mine, directeur général | [2][30] |

**Échelle légale du Ghana (exemple le mieux documenté)** — selon les extraits de la note de la Minerals Commission [62], non datée, et de l'offre AngloGold Ashanti [53] :
- **Shift boss** : *Shift Boss Certificate of Competency* délivré par la Minerals Commission.
- **Mine captain** : certificat de mine captain délivré par le **Chief Inspector of Mines** + certificat de boutefeu (*blasting certificate*) + certificat de sauvetage minier (en souterrain) + au moins **2 ans** d'expérience pratique après le certificat de shift boss ou de *mine foreman*.
- **Underground manager / mine superintendent** : certificat de mine captain + certificat de shift boss + certificat de boutefeu + examen de **senior mine official**.
- Le règlement L.I. 2182 (2012) organise la désignation du *mine manager* (rég. 33), sa présence permanente sur le site (rég. 34), la désignation et la qualification des *shift bosses* et *mining foremen* (rég. 45), et **interdit au manager ou au mine captain d'agir comme shift boss ou foreman** (rég. 46) [60][61].
- ⚠️ La note de la Minerals Commission est non datée et peut différer du texte en vigueur [62]. **Règle ghanéenne, à ne pas généraliser.**

**Afrique du Sud** : une offre de Gold One (Gauteng) pour *mining shift supervisor* exige un *blasting certificate* valide et un *Shift Supervisor certificate* [57]. Le contenu exact des certificats de compétence (chapitre 2 des règlements MHSA) **n'a pas été trouvé** — lacune.

**Canada (comparaison)** : une certification provinciale de surveillant de mine souterraine ou de *shift boss* « peut être requise » [6].

### 3.2 Les titres réellement utilisés en Afrique (offres d'emploi observées)
*Toutes [OBSERVÉ] [EXTRAIT]. Plusieurs offres sont anciennes ou expirées : elles servent d'exemples de titres, pas d'offres à jour.*

| Pays | Titres vus | Employeur / site (selon l'extrait) | Date | Sources |
|---|---|---|---|---|
| Mali | Surintendant des opérations mine à ciel ouvert (CDI) | SOMISY, Syama (Kadiolo/Sikasso) | 2 mars 2026 | [42] |
| Mali | Surintendant senior des opérations mine souterraine | SOMISY | 11 avril 2026 | [43] |
| Mali | Surintendant de l'ingénierie minière (≥ 6 ans ; Code minier malien) | B2Gold, Kayes | non précisée | [44] |
| Mali | Surintendant des services techniques – planification minière ; contrôleur pit ; directeur adjoint de l'usine ; surintendant section électrique ; contrôleur de document ; directeur de l'environnement | divers | diverses | [46]–[48][49bis] |
| Mali | Surintendant, gestion des risques mortels | Barrick, Kéniéba | sept. 2026 | [50] |
| Mali | Senior ingénieur des mines | Mine de Nampala | non précisée | [52] |
| Burkina Faso | Opérateurs criblage ; surintendant mécanique ; *Mechanical Senior Supervisor* ; directeur/directrice de la centrale énergétique | divers | diverses | [45][49] |
| Guinée | Superviseurs de quart processing ; superviseur de salle d'or | CAWA Guinée | non datée | [71] |
| Guinée | Gestionnaire des opérations minières (BAC+5, ≥ 10 ans dont 5 comme chef d'équipe ou responsable d'exploitation) | CAWA Group, Conakry | 27 août 2026 | [69] |
| Guinée | Surintendant des équipements mobiles lourds ; surintendant forage et dynamitage ; surintendant des mines | « acteur minier » (non nommé) | non datée | [70] |
| Guinée | Moniteur formateur engins lourds et camions-bennes ; opérateurs de laboratoire ; électriciens d'engins ; mécaniciens tourneurs ; opérateurs grue ; DRH | divers | 2024 et avant | [68] |
| Côte d'Ivoire | *Senior Process Trainer* (offre expirée) | Lafigué (Hambol) | — | [51] |
| Ghana | *Shift Boss* ; *Underground Shiftboss* ; *Mine Captain – Production* ; *Shift Supervisor – Production* | AngloGold Ashanti (Prestea, Obuasi), Procrest Africa | Obuasi : clôture 21 juil. 2026 | [53][54] |
| Tanzanie | *Underground Shift Boss* (diplôme ou diplôme avancé en génie minier + 5 ans comme shift boss) ; *Shift Supervisor* ; *Underground Shift Supervisor* | Barrick (North Mara, Kahama), Geita Gold Mine, Shanta, AUMS | 2024–2026 | [55][56] |
| Afrique du Sud | *Mining Shift Supervisor* | Gold One, Gauteng | — | [57] |
| Zambie | *Mine Captain* (diplôme + 5 ans en souterrain dont 3 en encadrement) | non nommé | — | [58] |
| Kenya | *Mine Captain* | via cabinet de recrutement | — | [59] |

**Observations [DÉDUIT] :**
1. En Afrique de l'Ouest francophone, le titre d'encadrement le plus visible dans les offres est **« surintendant »**, calqué sur l'anglais *superintendent* (orthographe « superintendant » aussi vue [70]).
2. **Des titres anglais sont utilisés tels quels en pays francophone** (*Mechanical Senior Supervisor* au Burkina, *Senior Process Trainer* en Côte d'Ivoire, *HSE Superintendent*) [49][51][72]. Le lecteur doit connaître les deux langues.
3. **« Porion » n'apparaît dans aucune offre africaine trouvée.** C'est un terme d'origine française et belge (historique des charbonnages) [39][40][41]. Échantillon très limité : on ne peut pas conclure qu'il n'est jamais utilisé en Afrique.
4. Dans les pays anglophones, **shift boss** et **mine captain** sont des titres courants, et au Ghana ce sont aussi des **niveaux certifiés** par l'État [53][62].

### 3.3 Repères historiques français (pour les équivalences)
- **Porion** : contremaître ou chef d'équipe à la mine ; équivalent anglais *mine foreman* ; termes associés : chef-mineur, maître-mineur (OQLF, Grand dictionnaire terminologique) [39] [OFFICIEL – terminologie Québec].
- **Chef-porion** : présenté comme le grade le plus élevé dans une fosse, coordonnant les travaux de jour et de nuit (site de généalogie) [40] [OBSERVÉ].
- La mine était dirigée par un directeur, avec des ingénieurs sous ses ordres (dossier pédagogique du musée des mines de fer de Lorraine) [41] [RECONNU].
- « Chef de quartier » et « ingénieur divisionnaire » : **aucune définition trouvée** — lacune.

### 3.4 Variantes et faux amis
| Terme | Piège | Sources |
|---|---|---|
| **Surintendant / superintendent** | En Afrique minière, c'est un chef de département ou de service (opérations, mécanique, HSE). Ce n'est pas un titre administratif français courant. Deux orthographes coexistent : « surintendant » et « superintendant ». | [42]–[48][70] |
| **Mine captain** | Ce n'est pas un « capitaine » au sens militaire ou maritime. Au Ghana, c'est un niveau certifié entre shift boss et underground manager. | [53][62] |
| **Shift boss ≠ chef de poste partout** | En français, « poste » veut dire à la fois *shift* (le poste de nuit) et *job* (un poste de travail). « Chef de poste » peut donc prêter à confusion. Le terme « superviseur de quart » est aussi utilisé (Guinée). | [71] [DÉDUIT pour l'ambiguïté] |
| **Manager** | Dans la loi sud-africaine (MHSA, art. 3) et au Ghana (L.I. 2182, rég. 33), le « manager » est une **personne désignée par la loi** et responsable au regard de la loi. Ce n'est pas seulement un titre de poste. | [60][64][65] |
| **Supervisor / superviseur** | Au Canada, « supervisor » (82020) est un niveau TEER 2 qui peut exiger une certification provinciale. En français courant, « superviseur » peut désigner un simple chef d'équipe. | [6] |
| **Foreman / contremaître / porion** | Au Ghana, le *mining foreman* est un rôle désigné et qualifié par le règlement (rég. 45). En français, « contremaître » est un titre interne sans valeur légale (en général). | [60] |
| **Foreur** | En ROME (France), « foreur » est rangé en F1401 (pétrole et gaz). Le foreur de mine relève plutôt de F1402 ou de F1302 selon le cas. | [25][27] |
| **Boutefeu / préposé au tir / blaster** | Le nom du métier et le nom de l'habilitation diffèrent selon le pays (CPT en France, *blasting certificate* au Ghana et en Afrique du Sud). | [23][57][62] |
| **Contrôleur** | « Contrôleur pit » (Mali) ≠ contrôleur de gestion ou auditeur. Le sens exact est à vérifier. | [46] |
| **Ingénieur** | Titre protégé ou non selon les pays (signalé par l'audit, risque R5). Aucune source vérifiée ici. | audit R5 |

---

## 4) Hiérarchie administrative et autorité fonctionnelle

**Idée clé [DÉDUIT, appuyée sur les sources ci-dessous]** : dans une mine, **le titre de poste (organigramme) et l'autorité légale ou fonctionnelle ne coïncident pas toujours**. Certaines fonctions ne peuvent être exercées que par une personne **désignée par écrit** ou **titulaire d'un certificat**, quel que soit son rang.

| Fonction | Ce que disent les sources | Pays | Sources |
|---|---|---|---|
| **Manager (personne responsable légalement)** | « Employer must appoint manager » (MHSA, art. 3). Selon l'extrait, l'employeur peut désigner une personne, **sauf un manager**, pour exercer des fonctions confiées au manager par les articles 2 et 3 (extrait fragmentaire, **à vérifier sur le texte complet**). | Afrique du Sud | [64][65] |
| **Competent person (personne compétente)** | La loi définit la « personne compétente » à l'art. 102 ; un fragment la rattache aux désignations prévues à l'art. 3(1)(a) (définition complète non lue). | Afrique du Sud | [64] |
| **Personne compétente pour le minage** | Le chapitre 22 des règlements fixe qui est « personne compétente » pour le minage (renvoi au titulaire de certificats reconnus par le Département, valables pour la classe de mine). Il a été **remplacé en 2018** (avis R.952 du 14 sept. 2018, « Regulations relating to competent persons for explosives »). | Afrique du Sud | [66][67] |
| **Mine manager** | Désigné (rég. 33) ; un manager doit être présent sur le site en permanence (rég. 34). | Ghana | [60][61] |
| **Shift boss / mining foreman** | Désignation et qualification réglementées (rég. 45) ; fonctions définies (rég. 47) ; le manager ou le mine captain **ne peut pas** remplir ces fonctions (rég. 46). | Ghana | [60][61] |
| **Boutefeu** | Certificat de boutefeu exigé (Ghana : pour mine captain et niveaux supérieurs ; Afrique du Sud : exigé dans l'offre de shift supervisor) ; France : CPT. | Ghana, Afrique du Sud, France | [23][57][62] |
| **Sauveteur minier** | Certificat de sauvetage minier exigé pour un mine captain en souterrain (Ghana). | Ghana | [62] |
| **Patrouille incendie** | Prévue par la rég. 49 du L.I. 2182 en mine souterraine. | Ghana | [60] |
| **Responsable de permis de travail** | **Non documenté ici** (voir M8). | — | — |

**Conséquence pour le livre [DÉDUIT]** : un chef de poste peut avoir sous ses ordres un boutefeu qui, pour le tir, applique des obligations attachées à **son propre certificat**. Inversement, un surintendant sans le certificat requis ne peut pas exercer une fonction réservée. Les règles diffèrent d'un pays à l'autre (voir M2 et M3).

---

## 5) Ce qui est utile pour le livre

### 5.1 Idées de chapitres et d'encadrés
1. **« Les échelons de la mine »** : une échelle visuelle manœuvre → opérateur → chef d'équipe → chef de poste/shift boss → mine captain → surintendant → manager → directeur général, avec les titres FR et EN côte à côte (§ 3.1). Encadré : « l'échelle varie selon l'entreprise ».
2. **Encadré « Titre ≠ autorité »** : désignation légale du manager (Afrique du Sud, Ghana) ; personne compétente ; certificat de boutefeu (§ 4). Principes seulement.
3. **Encadré pays « Ghana : des grades certifiés par l'État »** : shift boss, mine captain, underground manager, avec les certificats exigés (sources [60][62] à revérifier sur le texte en vigueur).
4. **Encadré « Lire une offre d'emploi minière »** : titres anglais en pays francophone, « surintendant », exigences (années d'expérience, diplôme, certificats) — exemples [44][55][58][69].
5. **Encadré « Parcours d'entrée »** : la CNP canadienne décrit noir sur blanc la progression manœuvre (TEER 5) → soutien souterrain (TEER 4) → mineur (TEER 3) → surveillant (TEER 2) [6]–[9]. C'est une illustration, **pas une règle africaine**.
6. **Fiches métiers courtes** pour les postes peu visibles : aide-boutefeu, boulonneur, purgeur, opérateur de criblage, superviseur de salle d'or, contrôleur pit, moniteur-formateur engins, électricien d'engins.

### 5.2 Situations réalistes (« Et si c'était toi ? ») appuyées par les sources
- *Tu es chef de poste. Ton mine captain, débordé, te dit qu'il va « faire ton poste » ce soir.* Au Ghana, le règlement interdit au manager ou au mine captain d'agir comme shift boss (rég. 46) [60]. → Réflexe : connaître qui est désigné pour quoi.
- *Une offre au Mali demande « bonne maîtrise du Code minier malien ».* → Montrer que la connaissance du droit national fait partie des compétences d'encadrement [44].
- *Tu postules au Burkina et l'annonce est en anglais (« Mechanical Senior Supervisor »).* → Lexique FR/EN des titres [49].

### 5.3 Glossaire FR/EN (termes appuyés par une source)
| FR | EN | Source |
|---|---|---|
| Manœuvre des mines, aide-mineur | Mine labourer, mining helper | [9][21][29] |
| Mineur de fond (production et développement) | Underground production and development miner | [7] |
| Personnel de soutien des mines souterraines | Underground mine service and support worker | [8][13] |
| Boulonneur | Roof bolter, bolter operator | [14][16] |
| Purgeur | Scaler | [28] |
| Boutefeu, préposé au tir | Blaster, shotfirer, powderman | [15][23][24] |
| Aide-boutefeu | Blaster helper | [14][21] |
| Foreur (sondage) | Earth driller (except oil and gas) | [19] |
| Conducteur d'engins | Heavy equipment operator | [6][27] |
| Porion, chef d'équipe, contremaître | Mine foreman | [39] |
| Chef de poste, superviseur de quart | Shift boss, shift supervisor | [53][57][71] |
| Surveillant de l'exploitation des mines | Supervisor, mining and quarrying | [6][12] |
| (pas d'équivalent stabilisé) | Mine captain | [53][62] |
| Surintendant | Superintendent | [42]–[48] |
| Directeur de mine | Mining manager / Mine manager / General Manager | [2][30] |
| Personne compétente | Competent person | [64][66] |
| Certificat de compétence | Certificate of competency | [53][62] |
| Salle d'or | Gold room | [71] |

### 5.4 À vérifier en priorité avant rédaction
1. Les intitulés officiels **français** de la CITP-08 (index OIT [1]) et d'ESCO pour toutes les familles.
2. Tous les codes marqués ❓ dans les tableaux.
3. Le texte en vigueur du L.I. 2182 (Ghana), rég. 33 à 49, et la note de la Minerals Commission [60]–[63].
4. Le MHSA (art. 3, 4, 102) et l'avis R.952 de 2018 (Afrique du Sud) [64]–[67].
5. Les listes OFO/MQA (Sector Skills Plans 2022-2023 et 2026-2027) [31][32].
6. Un ou deux organigrammes réels dans un rapport NI 43-101 africain (section *Manpower*, ex. Kubi, Ghana) [73].

---

## Sources

*Toutes consultées le 9 décembre 2026 via le moteur de recherche. Niveau de lecture : **[EXTRAIT] pour toutes** (aucune page n'a pu être ouverte : accès réseau refusé, voir § 0.2).*

**Classifications internationales et nationales**
1. OIT / ILOSTAT — « Classification internationale type des professions (CITP) » (CITP-08, publiée en 2008 ; index en Excel et CSV). International. https://ilostat.ilo.org/fr/methods/concepts-and%20definitions/classification-occupation/ — [OFFICIEL] [EXTRAIT]
2. IHE International — FHIR Profile ODH, CodeSystem ISCO08 (1322 *Mining managers*, groupe 132). https://profiles.ihe.net/PCC/ODH/CodeSystem-ISCO08.html — [RECONNU] [EXTRAIT]
3. KSH (Office central de statistique de Hongrie) — table de correspondance ISCO-08 / FEOR (2146 *Mining engineers, metallurgists and related professionals*). https://portal.ksh.hu/docs/osztalyozasok/feor/fordkulcs_isco_feor_eng.pdf — [OFFICIEL, source secondaire pour la CITP] [EXTRAIT]
4. Audit du projet, source S5 : Open Risk Manual (ISCO 8111, groupe 811) et World of Taxonomy (7542). https://www.openriskmanual.org/wiki/ISCO_Unit_Group_8111_Miners_And_Quarriers ; https://worldoftaxonomy.com/codes/isco_08/7542 — [RECONNU, tiers] (relevé par l'audit, non rouvert ici)
5. Commission européenne — ESCO, pages « Professions » (FR) et « ISCO » (Escopedia) : chaque profession correspond à un seul code CITP-08. https://esco.ec.europa.eu/fr/classification/occupation ; https://esco.ec.europa.eu/en/about-esco/escopedia/escopedia/international-standard-classification-occupations-isco — [OFFICIEL] [EXTRAIT]
6. EDSC Canada — CNP 2021, groupe 82020 *Supervisors, mining and quarrying*. https://noc.esdc.gc.ca/Structure/NOCProfile?GocTemplateCulture=en-CA&code=82020&version=2021.0 — [OFFICIEL] [EXTRAIT]
7. EDSC Canada — CNP 2021, 83100 *Underground production and development miners*. https://noc.esdc.gc.ca/Structure/NOCProfile?GocTemplateCulture=en-CA&code=83100&version=2021.0 — [OFFICIEL] [EXTRAIT]
8. EDSC Canada — CNP 2021, 84100 *Underground mine service and support workers*. https://noc.esdc.gc.ca/Structure/NOCProfile?GocTemplateCulture=en-CA&code=84100&version=2021.0 — [OFFICIEL] [EXTRAIT]
9. EDSC Canada — CNP 2021, 85110 *Mine labourers*. https://noc.esdc.gc.ca/Structure/NOCProfile?GocTemplateCulture=en-CA&code=85110&version=2021.0 — [OFFICIEL] [EXTRAIT]
10. EDSC Canada — CNP, page « Hiérarchie et structure » (mention de NOC 2026 v1.0). https://noc.esdc.gc.ca/Structure/Hierarchy?GoCTemplateCulture=en-CA — [OFFICIEL] [EXTRAIT]
11. EDSC Canada — CNP 2021, 73402 *Drillers and blasters – surface mining, quarrying and construction*. https://noc.esdc.gc.ca/Structure/NOCProfile?GocTemplateCulture=en-CA&code=73402&version=2021.0 — [OFFICIEL] [EXTRAIT]
12. Gouvernement du Québec — « 82020 Surveillants/surveillantes de l'exploitation des mines ». https://www.quebec.ca/emploi/informer-metier-profession/explorer-metiers-professions/82020-surveillants-surveillantes-de-lexploitation-des-mines — [OFFICIEL] [EXTRAIT]
12bis. Gouvernement du Québec — « 8231 Mineurs/mineuses d'extraction et de préparation » (CNP 2016). https://www.quebec.ca/emploi/informer-metier-profession/explorer-metiers-professions/8231-mineurs-mineuses-dextraction-et-de-preparation — [OFFICIEL] [EXTRAIT]
13. Gouvernement du Québec — « 84100 Personnel de soutien des mines souterraines ». https://www.quebec.ca/emploi/informer-metier-profession/explorer-metiers-professions/84100-personnel-de-soutien-des-mines-souterraines — [OFFICIEL] [EXTRAIT]
14. Guichet-Emplois Canada (Job Bank) — *Bolter Operator*, *Undercutter Operator*, *Blaster Helper*, *Crusher Operator – Underground Mining*. https://www.jobbank.gc.ca/marketreport/occupation/8746/ca ; https://www.jobbank.gc.ca/marketreport/summary-occupation/9151/ca ; https://www.jobbank.gc.ca/report-eng.do?area=0005&lang=eng&noc=8411&s=3 — [OFFICIEL] [EXTRAIT]
15. O*NET OnLine (US DOL) — 47-5032.00 *Explosives Workers, Ordnance Handling Experts, and Blasters*. https://www.onetonline.org/link/summary/47-5032.00 — [OFFICIEL] [EXTRAIT]
16. O*NET OnLine — 47-5043.00 *Roof Bolters, Mining*. https://www.onetonline.org/link/summary/47-5043.00 — [OFFICIEL] [EXTRAIT]
17. O*NET OnLine — 47-1011.00 *First-Line Supervisors of Construction Trades and Extraction Workers*. https://www.onetonline.org/link/summary/47-1011.00 — [OFFICIEL] [EXTRAIT]
18. O*NET OnLine — 47-5041.00 *Continuous Mining Machine Operators*. https://www.onetonline.org/link/summary/47-5041.00 — [OFFICIEL] [EXTRAIT]
19. O*NET OnLine — 47-5023.00 *Earth Drillers, Except Oil and Gas*. https://www.onetonline.org/link/summary/47-5023.00 — [OFFICIEL] [EXTRAIT]
20. O*NET Resource Center — « Occupations with code changes » (taxonomie 2019). https://www.onetcenter.org/taxonomy/2019/code_change.html — [OFFICIEL] [EXTRAIT]
21. BLS — *Standard Occupational Classification Manual 2018* (47-5081 *Helpers – Extraction Workers* ; 47-5099). https://www.bls.gov/soc/2018/soc_2018_manual.pdf ; BLS OES 47-0000 https://www.bls.gov/oes/2023/may/oes470000.htm — [OFFICIEL] [EXTRAIT]
22. BLS — *Mining (except Oil and Gas): NAICS 212*. https://www.bls.gov/iag/tgs/iag212.htm — [OFFICIEL] [EXTRAIT]
23. France Travail — Fiche métier ROME F1402 « Extraction solide » (accès CAP/BEP ou expérience ; CPT exigé pour les explosifs). https://candidat.francetravail.fr/marche-du-travail/fichemetierrome?codeRome=F1402 — [OFFICIEL, France] [EXTRAIT]
24. France Travail — Fiche métier « Boutefeu » (F1402 ; CPT après une formation de 35 h). https://candidat.francetravail.fr/metierscope/fiche-metier/F1402/boutefeu — [OFFICIEL, France] [EXTRAIT]
25. France Travail — Open data ROME, arborescence des centres d'intérêt (octobre 2026) : F1402 Boutefeu ; F1401 Foreur. https://www.francetravail.org/files/live/sites/peorg/files/documents/Statistiques-et-analyses/Open-data/ROME/261014-rome_arbocentresdinteret-octobre-2026.xlsx — [OFFICIEL, France] [EXTRAIT]
26. France Travail — Bulletin officiel, décision DG n° 2024-97 du 26 décembre 2024 (liste RFF : « F1402 Extracteur / Extractrice de roches »). https://bo.francetravail.org/bulletinsofficiels/decision-dg-n-2024-97-du-26-decembre-2024-bo-n-2024-70.html — [OFFICIEL, France] [EXTRAIT] (attribution de l'appellation à cette décision précise : à vérifier)
27. France Travail Grand Est — Fiche ROME F1302 « Conduite d'engins de terrassement et de carrière » (2019). https://www.francetravail.fr/files/live/sites/grand-est/files/20190318_F1302.pdf — [OFFICIEL, France] [EXTRAIT]
28. INSEE — PCS-ESE 2017, rubrique 621g (ouvriers qualifiés de l'extraction : abatteur, purgeur). https://www.insee.fr/fr/metadonnees/pcsese2017/rubriqueRegroupee/621g — [OFFICIEL, France] [EXTRAIT]
29. Ministère du Travail (France) — « Fiche technique mine – extraction » (671d aides-mineurs et ouvriers non qualifiés de l'extraction). https://travail-emploi.gouv.fr/sites/travail-emploi/files/files-spip/docx/fiche_technique_mine_extraction.docx — [OFFICIEL, France] [EXTRAIT]
30. MQA (Afrique du Sud) — « Skills Development, Research and Analysis » : postes difficiles à pourvoir 2019-2020 avec codes OFO. https://mqa.org.za/skills-development-research-and-analysis/ ; https://mqa.org.za/?p=734 — [OFFICIEL] [EXTRAIT]
31. MQA — *Sector Skills Plan 2022-2023 Update* (liste de métiers prioritaires fondée sur l'OFO). https://mqa.org.za/wp-content/uploads/2026/05/MQA-Sector-Skills-Plan-2022-2023-Update.pdf — [OFFICIEL] [EXTRAIT]
32. MQA — *2026-2027 Final Sector Skills Plan Update* (liste des métiers émergents). https://mqa.org.za/wp-content/uploads/2026/05/MQA-2026-2027-Final-Sector-Skills-Plan-Update.pdf — [OFFICIEL] [EXTRAIT]
33. MQA — *Career Guide* (2021). https://mqa.org.za/wp-content/uploads/2021/10/Career-Guide-Final-1.pdf — [OFFICIEL] [EXTRAIT]
34. MiHR — « National Occupational Standards » (7 métiers ; révision environ tous les 5 ans). https://mihr.ca/?p=2061 ; https://portal.mihr.ca/cmcp-landing/national-occupational-standards — [RECONNU] [EXTRAIT]
35. MiHR — *Milestones* (2025). https://mihr.ca/wp-content/uploads/2025/02/MiHR-Milestones-EN-2025.pdf — [RECONNU] [EXTRAIT]
36. MiHR — NOS *Underground Miner*. https://mihr.ca/standards-training-recognition/underground-miner — [RECONNU] [EXTRAIT]
37. MiHR — NOS *Surface Miner* (comité 2014). https://portal.mihr.ca/cmcp-landing/national-occupational-standards/surface-miner.pdf — [RECONNU] [EXTRAIT]
38. MiHR — *Occupational Spotlight: Mining Technicians* (2024). https://mihr.ca/wp-content/uploads/2024/04/MiHR-Occ-Spotlight-Mining-Technicians-EN-2024.pdf — [RECONNU] [EXTRAIT]

**Terminologie et histoire (francophone)**
39. OQLF (Québec) — Grand dictionnaire terminologique, fiche « porion, porionne » (= *mine foreman* ; chef-mineur, maître-mineur). https://vitrinelinguistique.oqlf.gouv.qc.ca/fiche-gdt/fiche/10887347/porion — [OFFICIEL, terminologie] [EXTRAIT]
40. Geneawiki — « Métiers de la mine » (chef-porion). https://fr.geneawiki.com/wiki/Métiers_de_la_mine — [OBSERVÉ] [EXTRAIT]
41. Musée des mines de fer de Lorraine — dossier pédagogique (histoire, professeur). https://www.musee-minesdefer-lorraine.com/_assets/divers/dossier_pédagogique_histoire_professeur.pdf — [RECONNU] [EXTRAIT]

**Offres d'emploi — Afrique francophone** (toutes [OBSERVÉ] [EXTRAIT])
42. GoAfrica Mali — Surintendant des opérations mine à ciel ouvert (SOMISY, 2 mars 2026). https://www.goafricaonline.com/ml/emploi/job-17362-surintendant-des-operations-mine-a-ciel-ouvert
43. GoAfrica Mali — Surintendant senior des opérations mine souterraine (11 avril 2026). https://www.goafricaonline.com/ml/emploi/job-18828-surintendant-senior-des-operations-mine-souterraine
44. GoAfrica Mali — Surintendant de l'ingénierie minière (B2Gold, Kayes). https://www.goafricaonline.com/ml/emploi/job-11925-surintendant-de-l-ingenierie-miniere
45. GoAfrica Burkina Faso — « Un (01) surintendant mécanique » (l'extrait cite aussi Sadiola, Mali, 14 juillet 2025 : incohérence à vérifier). https://www.goafricaonline.com/bf/emploi/job-9124-un-01-surintendant-mecanique
46. GoAfrica Mali — Contrôleur pit. https://www.goafricaonline.com/ml/emploi/job-18898-controleur-pit
46bis. GoAfrica Mali — Contrôleur de document. https://www.goafricaonline.com/ml/emploi/job-18826-controleur-de-document
47. GoAfrica Mali — Surintendant des services techniques – planification minière. https://www.goafricaonline.com/ml/emploi/job-6935-surintendant-des-services-techniques-planification-miniere
48. GoAfrica Mali — Directeur adjoint de l'usine ; Surintendant section électrique. https://www.goafricaonline.com/ml/emploi/job-11632-directeur-adjoint-de-l-usine ; https://www.goafricaonline.com/ml/emploi/job-11926-surintendant-section-electrique
49. GoAfrica Burkina Faso — Opérateurs criblage ; *Mechanical Senior Supervisor* ; Directeur/directrice de la centrale énergétique. https://www.goafricaonline.com/bf/emploi/job-10582-operateurs-criblage-3 ; https://www.goafricaonline.com/bf/emploi/job-17930-mechanical-senior-supervisor ; https://www.goafricaonline.com/bf/emploi/job-16411-directeurrice-de-la-centrale-energetique
49bis. GoAfrica Mali — Directeur de l'environnement / responsable environnement. https://www.goafricaonline.com/ml/emploi/job-16676-directeur-de-l-environnement-responsable-environnement
50. L-Frii — « La société minière Barrick Mining recrute pour ce poste – 05 septembre 2026 » (surintendant, gestion des risques mortels, Kéniéba). https://yop.l-frii.com/la-societe-miniere-barrick-mining-recrute-pour-ce-poste-05-septembre-2026/
51. Educarrière (Côte d'Ivoire) — *Senior Process Trainer* (offre 143492, expirée). https://emploi.educarriere.ci/offre-143492-senior-process-trainer.html
52. Africarrières Mali — Mine de Nampala recrute un senior ingénieur des mines. https://africarrieres.com/mali/fr/emplois/mine-de-nampala-recrute-un-senior-ingenieur-des-mines-2

**Offres d'emploi — Afrique anglophone** (toutes [OBSERVÉ] [EXTRAIT])
53. Jobberman Ghana — *Shift Boss* (2 annonces, dont AngloGold Ashanti Prestea : Shift Boss Certificate of Competency de la Minerals Commission ; Procrest Africa) ; *Mine Captain – Production* (certificat du Chief Inspector of Mines) ; *Shift Supervisor – Production*. https://jobberman.com.gh/listings/shift-boss-vw020x ; https://www.jobberman.com.gh/listings/shift-boss-zpm6wv ; https://www.jobberman.com.gh/listings/mine-captain-production-xpr0xw ; https://www.jobberman.com.gh/listings/shift-supervisor-production-np6km0
54. AngloGold Ashanti Careers — *Shiftboss* ; *Underground Shiftboss* ; *Obuasi ShiftBoss* (clôture 21 juillet 2026). https://careers.anglogoldashanti.com/job/Shiftboss/1212125001 ; https://careers.anglogoldashanti.com/job/Underground-Shiftboss/1159235701 ; https://careers.anglogoldashanti.com/job/Obuasi-ShiftBoss/1410434233/
55. ZoomTanzania / Ajiriwa — *Underground Shift Boss* (Barrick, North Mara) ; Geita Gold Mine. https://www.zoomtanzania.net/jobs/administrator/underground-shift-boss-at-barrick-tanzania ; https://www.ajiriwa.net/job-page.php?data=9428 ; https://www.zoomtanzania.net/careers/geita-gold-mine-ggm/job/135762/
56. Mabumbe (Tanzanie) — *Shift Supervisor* (Shanta, juillet 2026) ; *UG Shift Boss* (Barrick, octobre 2024) ; *Underground Shift Supervisor* (AUMS, mai 2026). https://mabumbe.com/jobs/shift-supervisor-job-at-shanta-mining-company-limited-july-2026/ ; https://mabumbe.com/jobs/ug-shift-boss-at-barrick-october-2024/ ; https://mabumbe.com/jobs/underground-shift-supervisor-vacancy-at-aums-geofields-tanzania-limited-may-2026/
57. Careers24 (Afrique du Sud) — *Mining Shift Supervisor*, Gauteng (Gold One). https://www.careers24.com/jobs/adverts/2335831-mining-shift-supervisor-gauteng
58. GoZambiaJobs — *Mine Captain*. https://gozambiajobs.com/jobs/165184072/apply
59. PNet — *Mine Captain*, Kenya (Precision Recruitment International). https://www.pnet.co.za/jobs--Mine-Captain-Kenya-Precision-Recruitment-International--4312443-inline.html

**Textes réglementaires (autorité fonctionnelle)**
60. UNEP LEAP — Ghana, *Minerals and Mining (Health, Safety and Technical) Regulations, 2012* (L.I. 2182, Gazette du 20 mars 2012 ; rég. 33, 34, 45, 46, 47, 49). https://leap.unep.org/en/countries/gh/national-legislation/minerals-and-mining-health-safety-and-technical-regulations-2012 — [OFFICIEL, Ghana] [EXTRAIT]
61. ClientEarth — L.I. 2182 (texte et résumé). https://www.clientearth.org/latest/documents/minerals-and-mining-health-safety-and-technical-regulations-2012-li-2182/ — [RECONNU] [EXTRAIT]
62. Minerals Commission (Ghana) — note sur les certificats (mine captain, underground manager / mine superintendent), non datée. https://www.mincom.gov.gh/?p=13691 — [OFFICIEL, Ghana] [EXTRAIT]
63. FAOLEX — L.I. 2182 (PDF). https://faolex.fao.org/docs/pdf/gha168928.pdf — [OFFICIEL] [EXTRAIT]
64. Acts Online — *Mine Health and Safety Act, 1996* : art. 4 « competent person » et art. 102 définitions. https://www.acts.co.za/mine-health/102__definitions ; https://api.acts.co.za/mine-health-and-safety-act-1996/n28_4__competent_person.php — [OFFICIEL, Afrique du Sud, via éditeur juridique] [EXTRAIT]
65. Laws.Africa / Law Library — *Mine Health and Safety Act, 1996* (version du 15 janvier 1998 ; art. 3). https://lawlibrary.org.za/akn/za/act/1996/29/eng@1998-01-15 — [OFFICIEL] [EXTRAIT] (version ancienne : à comparer avec la version consolidée)
66. Acts Online — Règlements MHSA, chapitre 22 (personnes compétentes pour le minage). https://www.acts.co.za/mine-health/r93_chapter_22__schedules — [OFFICIEL] [EXTRAIT]
67. Gouvernement sud-africain — avis R.952 du 14 septembre 2018 (Gazette 41904), *Regulations relating to competent persons for explosives*. https://www.gov.za/sites/default/files/gcis_document/201809/41904rg10867gon952.pdf — [OFFICIEL] [EXTRAIT]

**Autres offres et documents**
68. GoAfrica Guinée — Moniteur formateur engins lourds et camions-bennes ; Quatre opérateurs de laboratoire ; Électriciens d'engins ; Mécaniciens tourneurs ; Deux opérateurs grue ; Directeur des ressources humaines (2024). https://www.goafricaonline.com/gn/emploi/job-8654-moniteur-formateur-engins-lourds-et-camions-bennes ; https://www.goafricaonline.com/gn/emploi/job-1375-quatre-4-operateurs-de-laboratoire ; https://www.goafricaonline.com/gn/emploi/job-986-des-electriciens-d-engins-hf ; https://www.goafricaonline.com/gn/emploi/job-988-des-mecaniciens-tourneurs-hf ; https://www.goafricaonline.com/gn/emploi/job-909-deux-operateurtrices-grue ; https://www.goafricaonline.com/gn/emploi/job-22952-directeur-des-ressources-humaines-hf — [OBSERVÉ] [EXTRAIT]
69. Simoon CV — Gestionnaire des opérations minières bilingue (CAWA Group, Conakry, 27 août 2026). https://simoon-cv.com/emplois/offre/gestionnaire-des-operations-minieres-bilingue-h-f-26eb8ed9-d3c1-416e-8508-dff94890f4e8 — [OBSERVÉ] [EXTRAIT]
70. Africarrières Guinée — Recrutement secteur minier (surintendants HME, forage et dynamitage, mines). https://africarrieres.com/guinea/fr/jobs/recrutement-secteur-minier-guinee — [OBSERVÉ] [EXTRAIT]
71. Publications LinkedIn relayées sur des profils personnels (CAWA Guinée : superviseurs de quart processing, superviseur de salle d'or ; Nimba Mining Company : officier acquisition des talents). URL de profils personnels non reproduites ici volontairement. — [OBSERVÉ] [EXTRAIT] (fiabilité faible)
72. Bouygues Construction Careers — *HSE Superintendent – Operations & Training* ; *HSE Superintendent – Management Systems and Data Administration*. https://careers.bouygues-construction.com/job/HSE-Superintendent-Operations-&-Training/999-fr_FR — [OBSERVÉ] [EXTRAIT]
73. Rapports techniques NI 43-101 repérés (table des matières seulement) : Kubi Gold Project, Ghana (section 16.14 *Manpower*) https://sedar-filings-primary.thecse.com/00032388/2208310555585739.pdf ; rapport RNS LSE (section 4.7 *Mine Workforce*) https://www.rns-pdf.londonstockexchange.com/rns/1737G_-2015-3-1.pdf ; Wassa (Ghana) https://www.sec.gov/Archives/edgar/data/903571/000127956921000301/ex991.htm ; Bibiani (Ghana) https://minedocs.com/27/Bibiani-TR-12312023.pdf — [RECONNU] [EXTRAIT] (contenu de l'organigramme non lu)
74. Comilog (Eramet, Gabon) — offre « conducteurs d'engins » (12 janvier 2021). https://comilog.eramet.com/wp-content/uploads/sites/4/2021/01/2021-01-12-Comilog-OE-Conducteurs-dengins.pdf — [OBSERVÉ] [EXTRAIT]
