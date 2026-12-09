# V2 — Vérification des chiffres et statistiques des rapports M1, M5 et M6

Guide « 360 dans les mines » — vague de vérification. Date d'accès à toutes les sources : 9 décembre 2026.
Rapports contrôlés : M1 (panorama minier), M5 (procédés et exploitations), M6 (accidents, maladies).

---

## 0) Méthode et limites

**Méthode.**
1. Lecture intégrale de M1, M5 et M6 et liste des chiffres importants : rangs mondiaux, productions, emplois, décès, catégories d'accidents, santé, dates, longueurs de voies ferrées, capacités.
2. Téléchargement et lecture des textes originaux (PDF extraits avec `pdftotext`, pages HTML converties en texte) dans `/tmp/claude-0/s/383559782602/scratchpad/dl-V2/` :
   - USGS, *Mineral Commodity Summaries 2026* (MCS 2026), rapport complet, **version 1.3, mai 2026**. Pages lues : Table 7 (p. 30), fiches bauxite (p. 51), chrome (p. 67), cobalt (p. 71), cuivre (p. 73), diamant industriel (p. 75), pierres précieuses (p. 87), or (p. 91), graphite (p. 93), minerai de fer (p. 109), lithium (p. 119), manganèse (p. 125), phosphate (p. 143), métaux du groupe du platine (p. 145).
   - USGS, *Minerals Yearbook 2024, volume III* (publié en 2026), chapitres : Afrique du Sud, Botswana, Gabon, Ghana, Guinée, Mali, Maroc, Mauritanie, Mozambique, Namibie, Niger, RDC, Sénégal, Tanzanie, Zambie, Zimbabwe. Plus des éditions plus anciennes : Mauritanie 2016, Gabon 2020-21, Maroc 2020-21, RDC 2022.
   - ITIE : *Rapport ITIE Guinée 2023* ; *Rapport ITIE RDC 2022* ; *Zambia EITI Report 2023 and 2024*.
   - ICMM : pages officielles « ICMM reports 2025 safety performance of members » (2026), « ICMM reports 2024 safety performance of members » (2025) et *Safety Performance: Benchmarking progress of ICMM company members in 2025*.
   - Mine Health and Safety Council (Afrique du Sud), *Annual Report 2024/25*.
   - MSHA : *Safety Alert – 2025 Fatalities* ; *Fatality Alert* du 12 juillet 2024 ; alerte du 5 novembre 2024 ; tableau « Mine Safety and Health At A Glance » (années fiscales).
   - Banque mondiale : page « The Southern Africa TB in the Mining Sector Initiative ».
3. Environ 6 recherches web pour trouver les URL officielles.

**Limites (accès réseau).** Ces sites ont été **refusés par le proxy ou ont échoué** : www.gov.za, sanews.gov.za, static.pmg.org.za (rapport MHSI), www.dmre.gov.za (connexion coupée), www.mineralscouncil.org.za (page de contrôle Cloudflare), www.cdc.gov (NIOSH, accès refusé par Akamai), pimcore.icmm.com (PDF ICMM 2024), thedocs.worldbank.org et openknowledge.worldbank.org, nora.nerc.ac.uk (PDF du BGS), arlweb.msha.gov, et tous les sites d'entreprises : riotinto.com, ivanhoemines.com, snim.com, ocpgroup.ma, eramet.com, debswana.com, cbg-guinee.com. Sont aussi bloqués world-nuclear.org, les sites du Processus de Kimberley, ghanachamberofmines.org, chamberofmines.org.na et la presse spécialisée (miningweekly.com…).
Conséquences :
- **BGS World Mineral Production** : la page du BGS confirme que la dernière édition couvre 2020-2024, mais le PDF (hébergé sur nora.nerc.ac.uk) n'a pas pu être ouvert. Le BGS n'est donc pas utilisé.
- Les chiffres **absolus** de décès en Afrique du Sud (42 en 2024, 55 en 2023), les données du Minerals Council (Facts & Figures), les chiffres de la Chambre des mines du Ghana et de la Namibie, ceux du Processus de Kimberley et de la WNA, ainsi que les dates et capacités qui ne figurent que sur les sites d'entreprises, restent **NON CONFIRMÉS**.
- Les sujets de santé de M6 qui dépendent de NIOSH, du CIRC ou du Journal officiel sud-africain (bruit, vibrations, diesel, stress thermique) et les accidents majeurs (Jagersfontein, Implats, Lily, Brumadinho) n'ont pas pu être vérifiés dans cette mission.

**Conventions.** CONFIRMÉ = la valeur figure dans le texte lu. CORRIGÉ = le texte lu donne une autre valeur (indiquée). NON CONFIRMÉ = rien trouvé dans un texte lu. CONTRADICTOIRE = des textes officiels lus divergent. « (calcul) » = pourcentage que j'ai calculé à partir des chiffres lus.

---

## 1) Tableau de vérification

### 1.A — M1 : productions, rangs mondiaux, réserves

| # | Affirmation (M1) | Statut | Valeur lue et source [TEXTE LU] | Citation exacte (< 40 mots) |
|---|---|---|---|---|
| 1 | RDC, cobalt : ~230 000 t sur ~310 000 t (2025e), 1er, ~73 % | **CONFIRMÉ** | MCS 2026, Cobalt, p. 71 : RDC 226 000 t (2024), 230 000 t (2025e) ; monde 302 000 t et 310 000 t. La Table 7 (p. 30) donne 74 %. | « Congo (Kinshasa) was the world's leading source of mined cobalt and accounted for an estimated 73% of world total » |
| 2 | RDC, réserves de cobalt : ~6 Mt sur ~12 Mt (~50 %) | **CONFIRMÉ** | MCS 2026, p. 71 : 6 000 000 t sur 12 000 000 t | (tableau) |
| 3 | RDC, cuivre : ~3,2 Mt (USGS), 1er en Afrique | **CONFIRMÉ** (USGS) | MCS 2026, Cuivre, p. 73 : production minière 2 990 kt (2024) et 3 200 kt (2025e). Zambie : 940 kt. Au niveau mondial, la RDC est **2e** après le Chili (5 300 kt). Les chiffres de 3,4 à 3,5 Mt ne sont pas confirmés. | (tableau) |
| 4 | Zambie, cuivre : 890 346 t (2025, ministère) ou ~940 000 t (USGS) | **CONFIRMÉ** pour 940 kt (USGS 2025e) ; 890 346 t **NON CONFIRMÉ** | MCS 2026, p. 73 : 823 kt (2024), 940 kt (2025e). MYB 2024 Zambie : **8e producteur mondial en 2024, 3,6 %**. ZEITI 2023-2024 : 822 824 t en 2024. | « Copper production increased from 763,550 metric tons in 2022 to 822,824 metric tons in 2024 » (ZEITI) |
| 5 | Zambie : objectif de 3 Mt de cuivre en 2031 | **CONFIRMÉ** | ZEITI 2023-2024 | « Aiming to increase copper production to 3 million metric tons annually by 2031 » |
| 6 | Afrique du Sud, platine : ~120 000 kg sur ~170 000 kg (2025e), 1er, ~71 % | **CONFIRMÉ** | MCS 2026, PGM, p. 145 : 126 000 kg (2024), 120 000 kg (2025e) ; Table 7 : 71 %. Le MYB 2024 indique 70 % pour 2024. | (tableau) |
| 7 | Afrique du Sud, palladium : ~70 000 kg sur ~190 000 kg, 2e après la Russie, ~36 % | **CONFIRMÉ** | MCS 2026, p. 145 : 70 000 kg (2025e) contre 84 000 kg pour la Russie ; 70/190 = 37 % (calcul) | (tableau) |
| 8 | Afrique du Sud : 83 % des réserves mondiales de PGM (> 76 Mkg) | **CONFIRMÉ** | MCS 2026, p. 145 : 63 000 000 kg sur > 76 000 000 kg = 83 % (calcul) | (tableau) |
| 9 | Production de PGM sud-africaine en baisse d'environ 9 % en 2025 | **CONFIRMÉ** | MCS 2026, p. 145 | « production of PGMs in South Africa… decreased by an estimated 9% compared with that in 2024 » |
| 10 | Afrique du Sud, manganèse : ~7,6 Mt de Mn contenu sur ~20 Mt, 1er, ~38 % | **CORRIGÉ** (part seulement) | MCS 2026, Manganèse, p. 125 : 7 600 kt sur 20 000 kt ; Table 7 : **37 %** (le MYB 2024 donne 40 % pour 2024). Le rang de 1er est confirmé. | (tableau) |
| 11 | Gabon, manganèse : ~5,0 Mt de Mn contenu, 2e, ~25 % | **CONFIRMÉ** | MCS 2026, p. 125 : 4 640 kt (2024), 5 000 kt (2025e). MYB 2024 Gabon : « second-ranked producer… 25% ». **Origine de la série « 3,6-4,7 Mt »** : c'est le Mn contenu de 2020-2022 (2024 : 4,6 Mt de Mn, 10,3 Mt de minerai brut). Comilog : environ 6,8 Mt de minerai en 2024. | « Gabon was the world's second-ranked producer of manganese accounting for 25% of global production » |
| 12 | Ghana, manganèse : parmi les premiers producteurs (sans chiffre) | **CONFIRMÉ, chiffre ajouté** | MCS 2026 : 1 280 kt (2024), 2 000 kt (2025e) de Mn contenu. MYB 2024 Ghana : **4e mondial, 7 %** ; minerai 5,0 Mt (+67 %). | « Ghana was estimated to be the world's fourth-ranked producer of manganese, accounting for 7% » |
| 13 | Afrique du Sud, chromite : 2 428 640 t (2024) | **CORRIGÉ** | MCS 2026, Chrome, p. 67 : **22 900 kt (2024), 23 000 kt (2025e)** sur 51 000 kt ; Table 7 : **45 %** ; **1er mondial**. Le chiffre de M1 est environ dix fois trop faible. | « South Africa was the leading chromite ore producer » |
| 14 | Guinée, bauxite : ~150 Mt (2025e), rang non confirmé, « un tiers » | **CONFIRMÉ, rang ajouté** | MCS 2026, p. 51 : 142 000 kt (2024), 150 000 kt (2025e) ; Table 7 : **1er mondial, 34 %**. MYB 2024 Guinée : 141,7 Mt (base sèche) en 2024, 33,2 %. Réserves : 7,4 Gt. | « the country was the world's leading producer, accounting for 33.2% of global output » |
| 15 | Guinée : exportations de bauxite de 182,8 Mt en 2025 | **NON CONFIRMÉ** | Aucun texte officiel lu pour 2025. ITIE Guinée 2023 : production de 123 067 415 t et exportations de 126 587 724 t **en 2023**. MYB 2024 : 70 % des exportations vont à la Chine. | (tableaux 2 et 3 de l'ITIE) |
| 16 | Maroc, phosphate : 36 Mt (2025e), 35,3 Mt (2024), 2e, ~15 % | **CONFIRMÉ** | MCS 2026, p. 143 : 35 300 et 36 000 kt (Chine : 110 000 kt). MYB 2024 Maroc : 2e mondial, environ 15 % ; 32,1 Mt en 2023. | « In 2024, phosphate rock production was estimated to have increased to 35.3 Mt in 2024 from 32.1 Mt in 2023 » |
| 17 | Maroc : 50 Gt de réserves, ~70 % du monde | **CONFIRMÉ** (en arrondissant) | MCS 2026, p. 143 : 50 000 000 kt sur 73 000 000 kt = **68 %** (calcul) | (tableau) |
| 18 | Namibie, uranium : 7 333 tU (2024), 3e, ~12 % | **CONFIRMÉ** pour 7 333 t et 12 % ; rang de 3e **NON CONFIRMÉ** | MYB 2024 Namibie (qui cite la WNA). Le site de la WNA est bloqué ; le total mondial de 60 213 tU n'est pas vérifié. | « In 2024, Namibia produced 7,333 metric tons (t) of uranium compared with 6,988 t in 2023 » ; « Namibia produced about 12% of the world's uranium output » |
| 19 | Niger, uranium : 962 tU (2024), 8e | **CONFIRMÉ** pour 962 t ; rang **NON CONFIRMÉ** | MYB 2024 Niger, tableau de production : 2 991 t (2020) → 962 t (2024) ; environ 1,6 % du monde ; aucune exportation en 2024 | « uranium, accounting for about 1.6% of total global production » |
| 20 | Madagascar, graphite : ~80 000 t, 2e, ~4,4 % | **CONFIRMÉ** | MCS 2026, p. 93 : 85 000 t (2024), 80 000 t (2025e) sur 1 800 000 t | (tableau) |
| 21 | Tanzanie, graphite : ~75 000 t, 3e, production plus que doublée | **CONFIRMÉ** | MCS 2026, p. 93 : 27 000 t (2024, estimation) → 75 000 t (2025e) | (tableau) |
| 22 | Mozambique, graphite : ~60 000 t (2025e), 39 000 t (2024), ~5e ; redémarrage de Balama en juin 2025 | **CONFIRMÉ** | MCS 2026, p. 93 : 39 000 et 60 000 t, 5e en 2025. Le MYB 2024 classe le Mozambique 4e en 2024. | « Balama Mine in June after being suspended since late 2024 » |
| 23 | Chine : ~78 % du graphite naturel | **CONTRADICTOIRE** (à l'intérieur de l'USGS) | Table 7 de la MCS 2026 : 78 % ; texte de la fiche graphite (p. 93) : **82 %** | « China was the world's leading natural graphite supplier, producing an estimated 82% » |
| 24 | Zimbabwe, lithium : ~28 000 t (Energy Institute), « non confirmé USGS » | **CORRIGÉ** (l'USGS le confirme) | MCS 2026, p. 119 : 20 000 t (2024), **28 000 t (2025e)**. MYB 2024 : **4e mondial (hors États-Unis), 9 %** | (tableau) |
| 25 | Mali, lithium (Goulamina) | **CONFIRMÉ** | MCS 2026, p. 119 : 770 t (2024), 9 400 t (2025e) | « for Mali based on two new operations started in 2024 » |
| 26 | Botswana, diamant : 18,1 Mct **ou** 28,2 Mct (2024) | **18,1 CONFIRMÉ ; 28,2 à retirer** | MYB 2024 Botswana : gemmes 12 700 kct et industriels 5 440 kct en 2024, soit **18,14 Mct** (calcul). Rang : 2e mondial en volume total (calcul, après la Russie), mais **3e pour les gemmes** en 2024 (Russie 20 900, Canada 13 300, Botswana 12 700 kct ; MCS p. 87). | (tableaux) |
| 27 | Angola, diamant : ~14,0 Mct (2024) | **CORRIGÉ** | MCS 2026 : gemmes 12 600 kct + industriels environ 1 000 kct = **~13,6 Mct** (calcul) | (tableaux p. 75 et 87) |
| 28 | RDC, diamant : ~9,8 Mct (2024) | **CORRIGÉ** | MCS 2026 : gemmes 1 960 kct + industriels 7 000 kct = **~9,0 Mct** (calcul) | idem |
| 29 | Afrique du Sud, diamant : ~5,3 Mct (2024) | **CORRIGÉ** | MCS 2026 : 2 140 + 3 000 kct = **~5,1 Mct** (calcul) | idem |
| 30 | Namibie, diamant : ~2,3 Mct (2024) | **CONFIRMÉ** | MCS 2026 : 2 320 kct de gemmes. MYB 2024 : 5e producteur mondial de gemmes, 3,4 % | idem |
| 31 | Ghana, or : 159 à 187 t (2025), 1er en Afrique | **CORRIGÉ** | MCS 2026, p. 91 : **149 t (2024), 150 t (2025e)** ; c'est le 1er pays africain parmi ceux que liste la MCS (Afrique du Sud 90 t). MYB 2024 : 6e mondial, 5 % ; grandes mines 90 695 kg, artisanal 59 090 kg. | « gold production by large-scale companies remained similar to that in 2023 at 90,695 kilograms » |
| 32 | Afrique du Sud, or : ~99-100 t (2025) | **CORRIGÉ** | MCS 2026, p. 91 : **90 t** (2024 et 2025e). MYB 2024 : 12e mondial | (tableau) |
| 33 | Burkina Faso, or : ~60-94 t | **NON CONFIRMÉ** | Absent des textes lus (le pays ne figure pas dans la MCS) | — |
| 34 | Mali, or : ~65-83 t (2025), 100 t (2024) | **CORRIGÉ** | MYB 2024 Mali : **51 000 kg en 2024** (67 000 kg en 2023), sans l'orpaillage (> 6 000 kg). Rien de lu pour 2025. | « Excludes artisanal gold production, which was estimated to be more than 6,000 kilograms » |
| 35 | Afrique du Sud : 1re mondiale pour le chrome, le manganèse et le platine | **CONFIRMÉ** | MYB 2024 Afrique du Sud | « South Africa was the world's leading producer of andalusite, chromium, manganese, platinum, and vermiculite » |
| 36 | Simandou : capacité visée ~120 Mt/an | **CONFIRMÉ** | ITIE Guinée 2023 : 60 Mt/an pour Simfer (blocs 3-4) et 60 Mt/an pour WCS (blocs 1-2) ; l'État guinéen détient 15 % | « avec une capacité de production potentielle maximale de 120 millions de tonnes par an une fois pleinement opérationnel » |
| 37 | Simandou : ~650 km de voie ferrée | **CONTRADICTOIRE** | ITIE Guinée 2023 : ligne principale à double voie d'**environ 536 km**, plus des raccordements de 70 km (Simfer) et 16 km (WCS), soit environ 552 km de système codéveloppé. Le même rapport cite ailleurs « 670 km » et « 600 km ». | « WCS construira la ligne ferroviaire principale à double voie d'environ 536 kilomètres » |
| 38 | Simandou : 1re cargaison (~200 000 t) partie le 2 déc. 2025, arrivée en Chine le 17 janv. 2026 ; montée en puissance sur 30 mois | **NON CONFIRMÉ** | Sites de Rio Tinto et de la presse bloqués | — |
| 39 | SNIM : ~14,7 Mt (2025, record) ; ventes visées de 15,5 Mt en 2026 ; 45 Mt/an en 2031 | **NON CONFIRMÉ** | USGS : **14,3 Mt (2024)** et 15 Mt (2025e, MCS p. 109). MYB 2024 : capacité de SNIM portée de 12 à 18 Mt/an avec le projet F'Derick | « SNIM's annual production capacity will increase to 18 Mt from 12 Mt through the development of the F'Derick project » |
| 40 | Kisanfu ~21,5 % et Tenke Fungurume ~4,8 % du cobalt mondial | **NON CONFIRMÉ** | Absent des textes lus | — |

### 1.B — M1 : emploi

| # | Affirmation (M1) | Statut | Valeur lue et source [TEXTE LU] | Citation |
|---|---|---|---|---|
| 41 | Afrique du Sud : 473 484 emplois (2024) | **CONFIRMÉ** | MYB 2024 Afrique du Sud | « employed 473,484 people in 2024 compared with 479,228 in 2023 » |
| 42 | Afrique du Sud : 481 775 fin 2023 ; 468 898 (Stats SA) ; 471 464 (DMPR) ; −12 877 emplois | **CONTRADICTOIRE / NON CONFIRMÉ** | Le MYB donne 479 228 pour 2023, et non 481 775. Les autres chiffres n'ont pas été lus (sites du Minerals Council, de Stats SA et du DMPR bloqués). | — |
| 43 | Afrique du Sud : répartition de l'emploi minier | (ajout) | MYB 2024 : PGM 37 %, charbon 21 %, or 19 %, fer et chromite 5 % chacun, diamant et manganèse 3 % chacun, autres 7 % | « platinum-group-metals (PGMs) mining accounted for about 37% of the mineral industry's employment » |
| 44 | Zambie : 73 353 emplois (mines et carrières, 2023) | **CONFIRMÉ** (avec détail) | ZEITI 2023-2024, tableau 53 : grandes mines 69 720, petites mines et artisanat 3 633 ; **environ la moitié sont des sous-traitants** (35 445). 65 409 en 2022. | « The mining and quarrying sector employed 73,353, which represents an increase in the workforce in the sector of 12% (2022- 65,409) » |
| 45 | Zambie : Mopani, 12 684 salariés (déc. 2024) | **NON CONFIRMÉ** | ZEITI, tableau 54 (données déclarées par l'entreprise) : Mopani 5 677 | — |
| 46 | RDC : part de l'emploi de 24,73 % (2021) et 19,38 % (2022), pas de chiffre absolu | **CONFIRMÉ, mais interprétation CORRIGÉE** | ITIE RDC 2022, tableau 85 : ce pourcentage porte sur l'**emploi déclaré à l'ONEM** (total 678 205 en 2021, 137 490 en 2022), et non sur l'emploi national. Chiffres absolus : 167 720 (2021) ; 26 646 (2022, ONEM, non exhaustif) ; **83 538** déclarés par les entreprises en 2022. | « Les statistiques 2022 déclarées par l'ONEM apparaissent comme non exhaustives » |
| 47 | Guinée : emploi non trouvé | **COMPLÉTÉ** | ITIE Guinée 2023, tableau 59 : secteur minier **17 835** (moyenne mensuelle, Bulletin statistique 2023) ; emplois nationaux de 14 615 (janv.) à 16 378 (nov. 2023) ; CBG environ 2 200 salariés | (tableaux 59 à 61) |
| 48 | Ghana : 13 819 (2025), 11 372 (2024), 12 674 (2023) | **NON CONFIRMÉ** | Site de la Chambre des mines bloqué | — |
| 49 | Namibie : 20 843 (2024), 97 % de nationaux | **NON CONFIRMÉ** | Site de la Chambre des mines bloqué | — |
| 50 | Botswana : 16 762 (2019) ; Mali : ~10 000 emplois directs | **NON CONFIRMÉ** | Non lus | — |

### 1.C — M5 : exploitations, dates, voies ferrées, capacités

| # | Affirmation (M5) | Statut | Valeur lue et source [TEXTE LU] | Citation |
|---|---|---|---|---|
| 51 | SNIM : voie ferrée Zouérate–Nouadhibou d'environ 704 km (environ 700 km selon l'USGS) | **CONFIRMÉ pour ~700 km** ; 704 km NON CONFIRMÉ | MYB 2016 Mauritanie | « SNIM also owned and operated a 700-kilometer (km) heavy-haul railway and a shipping terminal at Nouadhibou Port » |
| 52 | SNIM : production de 12,501 Mt en 2020 | **CORRIGÉ** | MYB 2024 Mauritanie, tableau : **12 515 000 t** (2020) ; 14 307 000 t (2024) | (tableau) |
| 53 | SNIM : mines exploitées | (ajout) | MYB 2024 : Guelb el Rhein, Kedia d'Idjill, M'Haoudat, TO14 | « SNIM operated the Guelb el Rhein Mine, the Kedia d'Idjill Mine, the M'Haoudat Mine, the TO14 Mine » |
| 54 | SNIM : usine des Guelbs (2015, Guelb II, +4 Mt/an) | **NON CONFIRMÉ** | — | — |
| 55 | CBG : voie ferrée de 120, 130 ou 135 km | **NON CONFIRMÉ** | ITIE Guinée 2023 : les **135 km** désignent la ligne **Boffa–Boké du consortium SMB-Winning**, pas celle de la CBG. Aucune longueur n'est donnée pour la ligne CBG. Attention à la confusion. | « Cette ligne ferroviaire, d'une longueur de 135 kilomètres, comprend la construction de 23 ponts » (SMB-Winning) |
| 56 | CBG : projet d'extension à 18,5 Mt/an | **CORRIGÉ / à reformuler** | ITIE Guinée 2023 : production d'environ 17 Mt ; 18,28 Mt en 2022 (exportations 16,24 Mt) ; phases prévues à 19,5 Mt (2018), 24,5 Mt (2022) et 28 Mt (2027). Le MYB 2024 indique une capacité estimée de 50 Mt pour Sangarédi (estimation USGS, qui contredit l'ITIE). | « La production de la CBG a atteint en 2022 18,28 Mt alors que les exportations sont de l'ordre de 16,24 Mt » |
| 57 | Kamsar : installations portuaires | (ajout) | ITIE Guinée 2023 : quai minéralier de 270 m, chenal de 17 km, capacité de 300 navires par an ; infrastructures concédées à la CBG (accord de 1996, renouvelé le 15 janvier 2015 pour 22 ans) | « avec une capacité de 23 bateaux par mois et 300 bateaux par an » |
| 58 | CBG : 1er navire le 2 août 1973 ; 85-90 % des fosses de Bidikoum/Silidara ; trains de 100 wagons, 5-6 trains par jour ; séchage à 3 % | **NON CONFIRMÉ** | — | — |
| 59 | Kamoa-Kakula : concentrateur de phase 3 en production commerciale le 19 août 2024 ; phase 4 de 5 Mt/an | **Partiellement confirmé** | MYB 2024 RDC : concentrateur **achevé en juin 2024**, capacité portée à environ 600 000 t/an de cuivre (450 000 t/an en 2023) ; 437 061 t de cuivre en 2024. La date du 19 août et la phase 4 ne sont pas confirmées. | « A concentrator completed in June 2024 expanded annual production capacity to about 600,000 t/yr of copper from 450,000 t/yr in 2023 » |
| 60 | Tenke Fungurume : mise en service en 2009 ; 8 000 t/an d'hydroxyde de cobalt au départ | **NON CONFIRMÉ** | MYB 2022 RDC : 254 286 t de cuivre en 2022 (donnée récente seulement) | — |
| 61 | Comilog : Transgabonais jusqu'à Owendo ; concession Setrag de 2005 pour 30 ans | **Transgabonais CONFIRMÉ** ; dates de concession NON CONFIRMÉES | MYB 2020-21 Gabon : 670 km de Libreville à Franceville, appartenant à une filiale de Comilog et à l'État. MYB 2024 : fosse de Moanda (capacité estimée à 11 Mt), usine d'agglomération de Moanda, Eramet 63,7 % | « The Trans-Gabon Railway ran from Libreville to Franceville [670 kilometers (km)] » |
| 62 | Comilog : plateau d'Okouma ouvert en 2020 ou 2023 | **NON CONFIRMÉ** | — | — |
| 63 | OCP : pipeline de pulpe de 187 km, capacité de 38 Mt/an, 2014 | **NON CONFIRMÉ** | Absent des MYB 2020-21 et 2024. MYB 2024 : 12,3 Mt d'engrais solides produits par l'OCP en 2024 | — |
| 64 | Jwaneng : exploitée depuis 1982 ; Cut 8 ; trieurs XRT en 2018 | **NON CONFIRMÉ** | MYB 2024 Botswana : projet **Cut-9**, production prévue d'ici 2027, environ 9 Mct/an ; capacité de Jwaneng 30 Mct (tableau des installations) | « The expansion project, which was planned to begin production by 2027, was expected to produce about 9 million carats per year » |
| 65 | Moatize : 11 Mt/an ; corridor de Nacala de 912 km ; vente à Vulcan (Jindal) | **NON CONFIRMÉ** | Absent du MYB 2024 Mozambique | — |
| 66 | Goulamina : en production depuis 2024 ; phase I de 506 000 t/an | **Date CONFIRMÉE ; capacité CORRIGÉE** | MCS 2026 (démarrage en 2024) ; MYB 2024 Mali : capacité de **510 000 t** (Lithium du Mali SA, Ganfeng 65 %) | (tableau des installations) |
| 67 | Arcadia : usine de sulfate de lithium | **NON CONFIRMÉ** (ajout) | MYB 2024 Zimbabwe : démarrage début 2023, capacité nominale d'environ 450 000 t/an de concentrés (250 000 t de spodumène et 200 000 t de pétalite) | « began production at the Arcadia Mine in early 2023 with a design capacity of about 450,000 t/yr of lithium concentrates » |
| 68 | Balama : ouverte fin 2017 ; capacité de 356 000 t/an | **Capacité CORRIGÉE** ; date NON CONFIRMÉE | MYB 2024 Mozambique : capacité de 350 000 t ; mine inactive pendant toute l'année 2024 | « the mine remained inactive through 2024 » |
| 69 | GCO (Sénégal) : Eramet 90 % ; 983 kt de concentrés en 2025 ; exploitation depuis 2014 | **90 % CONFIRMÉ** ; 2025 et 2014 NON CONFIRMÉS | MYB 2024 Sénégal : **883 000 t** de concentrés de minéraux lourds en 2024 ; système de dunes de plus de 100 km, à 50 km au nord-est de Dakar ; TiZir (Eramet 90 %) | « In 2024, the GCO Mine produced 883,000 metric tons (t) of heavy mineral concentrates » |
| 70 | Rössing, Husab (Namibie) | (ajout) | MYB 2024 Namibie : Rössing a produit 2 600 t d'oxyde d'uranium en 2024 ; production de Rössing et Husab réduite par le manque d'eau | — |
| 71 | Sishen UHDMS (11,2 milliards de rands, 2026, 2028) | **NON CONFIRMÉ** | — | — |

### 1.D — M6 : décès, catégories d'accidents, santé

| # | Affirmation (M6) | Statut | Valeur lue et source [TEXTE LU] | Citation |
|---|---|---|---|---|
| 72 | ICMM : 33 décès en 2022 | **CONFIRMÉ** | Page ICMM 2024 | « This compares to 36 in 2023 and 33 in 2022 » |
| 73 | ICMM : 36 décès en 2023 | **CORRIGÉ : 35** | Page ICMM 2025 : un décès de 2023 (Alunorte, Brésil) a été reclassé comme non lié au travail | « Therefore, fatalities for 2023 are 35, from the previous 36 disclosed » |
| 74 | ICMM 2024 : 42 ou 43 décès (contradiction) | **RÉSOLU : 43** (42 publié au départ) | Page ICMM 2025 : un décès d'African Rainbow Minerals a été confirmé par le DMPR en juillet 2025 | « bring the number of total fatalities in 2024 to 43 instead of 42 » |
| 75 | ICMM 2024 : 9 décès liés aux engins mobiles et au transport, 5 aux chutes de terrain ; Afrique du Sud 15 (35 %) ; 9 membres sur 24 sans décès | **CONFIRMÉ** | Page ICMM 2024 | « nine of these fatalities were related to mobile equipment and transportation, and five fatalities were caused by fall of ground » |
| 76 | ICMM 2025 : 39 décès ; chute de terrain 10, engins mobiles 10, travail en hauteur 7, coup d'eau/irruption 7, soit 34 sur 39 | **CONFIRMÉ** (87 %) | *Benchmarking 2025* (ICMM) | « Together, these four hazards were responsible for 34 fatalities, representing 87% of the total recorded in 2025 » |
| 77 | « 13 sur 39 » (Canadian Mining Journal), présenté comme une contradiction | **RÉSOLU, pas de contradiction** | Les 13 morts sont ceux de deux événements catastrophiques : une chute de terrain au Chili (6 morts) et une irruption en Indonésie (7 morts) | « Of the 39 fatalities, 13 were caused by two catastrophic events which involved fall of ground and an inrush/outburst event » |
| 78 | ICMM 2025 : 14 membres sur 26 sans décès ; 6 183 blessures enregistrables, le plus bas niveau ; collecte depuis 2008 ou 2012 | **CONFIRMÉ** ; début de la collecte : **2008** | Page ICMM 2025 | « the lowest number recorded since ICMM began collecting member safety performance data in 2008 » |
| 79 | (ajouts ICMM 2025) | (ajout) | Sous-traitants : 27 décès sur 39 (69 %), pour 59 % des heures travaillées ; 11 décès en Afrique et 11 en Amérique du Sud ; 6 décès en Afrique du Sud | « contractors accounted for 27 of the 39 fatalities recorded, representing 69% of total fatalities » |
| 80 | Afrique du Sud : 42 décès en 2024 contre 55 en 2023 (−24 %), plus bas niveau historique | **−24 % CONFIRMÉ** ; nombres absolus **NON CONFIRMÉS** (sites bloqués) | MHSC, rapport annuel 2024/25 : baisse de 24 %, blessures −16 %, aucun accident de type catastrophe, maladies professionnelles −17 %. (55 → 42 donne bien −23,6 %, ce qui est cohérent.) | « In 2024, the mining industry recorded a twenty-four percent (24%) reduction in fatalities » |
| 81 | Afrique du Sud : la chute de terrain est la 1re cause | **CONFIRMÉ** | MHSC, rapport annuel 2024/25 | « Falls of ground, caused by gravity or seismic activity, remain the leading cause of mining-related fatalities over the past 40 years » |
| 82 | Afrique du Sud : chutes de terrain 15 → 13 ; charbon 7 → 6 ; autres mines 6 et 6 ; MHSI 39 % / 34 % / 20 % | **NON CONFIRMÉ** | Sources bloquées. Les extraits de recherche donnent 12 **ou** 13 décès par chute de terrain en 2024 : point à vérifier. | — |
| 83 | MSHA, juillet 2024 : 10e décès de l'année, 5e classé *powered haulage* | **CONFIRMÉ** | MSHA, *Fatality Alert* du 12 juillet 2024 | « This is the tenth fatality reported in 2024, and the fifth classified as "Powered Haulage." » |
| 84 | MSHA 2024 : 28 décès provisoires (au 2 décembre 2024) ; *powered haulage* en tête | **NON CONFIRMÉ tel quel** | MSHA « At A Glance » : **31 décès pour l'année fiscale 2024** (charbon 11, métaux/non-métaux 20) et 28 pour l'année fiscale 2025. Alerte du 5 novembre 2024 : 26e décès, 11e en *power haulage*. | « This is the 26th fatality reported in 2024, and the 11th classified as "Power Haulage." » |
| 85 | MSHA, début 2025 : *powered haulage* en tête, puis machines et chute de front ; 4 décès liés au terrain ou aux parements | **CONFIRMÉ** (précisé) | *Safety Alert – 2025 Fatalities* : 10 décès entre le 3 janvier et le 5 mars 2025 ; *powered haulage* 4, machines 2, chute de front/parement 2 | « Accidents classified as Powered Haulage remain the most common with four fatalities, followed by Machinery (two fatalities) » |
| 86 | Autres classes d'accidents de la MSHA (liste) | **NON CONFIRMÉ** | — | — |
| 87 | Tuberculose : 2 500 à 3 000 cas pour 100 000 mineurs, 10 fois le seuil d'urgence de l'OMS (Banque mondiale) | **CONFIRMÉ** | Banque mondiale, page de la *Southern Africa TB in the Mining Sector Initiative* : environ 3 fois l'incidence de la population générale ; environ 500 000 mineurs, dont environ 40 % venant du Mozambique, du Swaziland et du Lesotho | « TB rates within the mining workforce are estimated at 2,500-3,000 cases per 100,000 individuals. This incidence is 10 times the WHO threshold for a health emergency » |
| 88 | Tuberculose : « incidence la plus élevée de toutes les populations au travail » ; jusqu'à 7 000 pour 100 000 | **NON CONFIRMÉ** | Documents de la Banque mondiale sur thedocs et openknowledge bloqués | — |
| 89 | Silice et tuberculose : MHSC | (ajout) | Rapport annuel 2024/25 du MHSC : valeurs limites mises à jour pour 49 polluants (dont les particules diesel) ; guide sur la tuberculose latente | « setting revised occupational exposure limits for forty-nine (49) airborne pollutants, including diesel particulate matter and chromium compounds » |
| 90 | Ghana : décès (1 → 7 → 7 → 3) ; NIOSH (bruit 1 sur 4, 76 % ; vibrations) ; CIRC diesel 2012 ; GN R146 ; Jagersfontein ; Implats ; Lily ; Brumadinho | **NON CONFIRMÉ** (hors d'atteinte) | Sites bloqués (cdc.gov, iarc, gov.za, dws.gov.za, presse) | — |

---

## 2) Extraits clés utilisables dans le livre (avec référence exacte)

1. **Cobalt** : « Congo (Kinshasa) was the world's leading source of mined cobalt and accounted for an estimated 73% of world total, followed by Indonesia, which accounted for 14%. » — USGS, MCS 2026, Cobalt, p. 71.
2. **Platine** : Afrique du Sud, 120 000 kg sur 170 000 kg en 2025 (71 %) ; « production of PGMs in South Africa… decreased by an estimated 9% ». — MCS 2026, p. 145 et Table 7, p. 30.
3. **Chrome** : « South Africa was the leading chromite ore producer » ; 23 Mt sur 51 Mt (45 %). — MCS 2026, p. 67.
4. **Bauxite** : Guinée, 150 Mt en 2025, 1re mondiale (34 %). — MCS 2026, p. 51 et Table 7 ; « the world's leading producer, accounting for 33.2% of global output » (2024) — MYB 2024 Guinée.
5. **Manganèse** : Afrique du Sud 7,6 Mt (37 %), Gabon 5,0 Mt (2e, 25 %), Ghana 2,0 Mt de Mn contenu. — MCS 2026, p. 125 ; MYB 2024 Gabon et Ghana.
6. **Phosphate** : Maroc, 36 Mt (2e après la Chine) ; 50 Gt de réserves sur 73 Gt. — MCS 2026, p. 143.
7. **Cuivre** : RDC 3,2 Mt (2e mondial, 1er africain) ; Zambie 940 kt (USGS, estimation 2025) ou 822 824 t (ZEITI, 2024). — MCS 2026, p. 73 ; ZEITI 2023-2024.
8. **Or** : Ghana 150 t et Afrique du Sud 90 t en 2025 (estimations) ; Mali 51 t en 2024 (sans l'orpaillage). — MCS 2026, p. 91 ; MYB 2024 Mali.
9. **Graphite, lithium** : Madagascar 80 000 t, Tanzanie 75 000 t, Mozambique 60 000 t ; Zimbabwe 28 000 t de lithium, Mali 9 400 t. — MCS 2026, p. 93 et 119.
10. **Simandou** : « capacité de production potentielle maximale de 120 millions de tonnes par an » ; ligne principale d'environ 536 km. — ITIE Guinée 2023.
11. **SNIM** : « a 700-kilometer (km) heavy-haul railway » — MYB 2016 Mauritanie ; 14,3 Mt en 2024 — MYB 2024 Mauritanie.
12. **Emploi** : Afrique du Sud, 473 484 (2024) — MYB 2024 ; Zambie, 73 353 (2023), dont environ la moitié de sous-traitants — ZEITI ; Guinée, 17 835 (2023) — ITIE Guinée 2023 ; RDC, 83 538 déclarés par les entreprises (2022) — ITIE RDC 2022.
13. **ICMM 2025** : « Together, these four hazards were responsible for 34 fatalities, representing 87% of the total recorded in 2025 » (chute de terrain 10, engins mobiles 10, travail en hauteur 7, coup d'eau/irruption 7) ; sous-traitants : 27 décès sur 39. — ICMM, *Benchmarking 2025*.
14. **ICMM, séries révisées** : 2023 = 35 décès ; 2024 = 43 décès ; 2025 = 39 décès. — ICMM, « 2025 safety performance ».
15. **Afrique du Sud** : « a twenty-four percent (24%) reduction in fatalities » en 2024 ; les chutes de terrain sont « the leading cause of mining-related fatalities over the past 40 years ». — MHSC, rapport annuel 2024/25.
16. **Tuberculose** : « 2,500-3,000 cases per 100,000 individuals… 10 times the WHO threshold for a health emergency ». — Banque mondiale, page TB in the Mining Sector Initiative.
17. **MSHA** : « Accidents classified as Powered Haulage remain the most common » (début 2025). — MSHA, *Safety Alert – 2025 Fatalities*.

---

## 3) Lacunes restantes

- **Afrique du Sud** : chiffres absolus de décès (42 et 55) et répartition par cause (DMPR, Minerals Council, MHSI). À vérifier dès que gov.za, dmre.gov.za, mineralscouncil.org.za et static.pmg.org.za seront accessibles.
- **BGS World Mineral Production 2020-2024** : PDF sur nora.nerc.ac.uk, non lu.
- **Processus de Kimberley** (diamant en valeur et en volume total) et **WNA** (rangs de l'uranium) : sites bloqués.
- **Chambres des mines du Ghana et de la Namibie** : emploi et décès non vérifiés.
- **Sites d'entreprises** (Rio Tinto/Simandou, SNIM, OCP, Comilog, Debswana, Ivanhoe, CBG) : dates de première cargaison, longueur du pipeline de l'OCP, voie ferrée de la CBG, capacités. Il faudra les rapports annuels publics.
- **Santé (M6)** : chiffres de NIOSH (bruit, vibrations), CIRC (diesel), GN R146 (stress thermique), et les accidents majeurs. À confier à une autre vérification (cdc.gov et iarc.who.int bloqués).
- **MSHA** : bilan définitif de l'année civile 2024 par catégorie (arlweb.msha.gov bloqué).
- Emploi au Burkina Faso, en Côte d'Ivoire, en Tanzanie, au Maroc, au Gabon, etc. : non traité.

---

## 4) Sources [TEXTE LU]

1. USGS, *Mineral Commodity Summaries 2026*, version 1.3, mai 2026 — https://pubs.usgs.gov/periodicals/mcs2026/mcs2026.pdf (pages 30, 51, 67, 71, 73, 75, 87, 91, 93, 109, 119, 125, 143, 145).
2. USGS, *Minerals Yearbook 2024, vol. III*, chapitre Guinée (août 2026) — https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-guinea.pdf
3. idem, Mauritanie — https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-mauritania.pdf
4. idem, Gabon — https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-gabon.pdf
5. idem, Maroc — https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-morocco.pdf
6. idem, Botswana — https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-botswana.pdf
7. idem, Afrique du Sud — https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-south-africa.pdf
8. idem, Zambie — https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-zambia.pdf
9. idem, Ghana — https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-ghana.pdf
10. idem, RDC — https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-congo-kinshasa.pdf
11. idem, Mozambique — https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-mozambique.pdf
12. idem, Namibie — https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-namibia.pdf
13. idem, Sénégal — https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-senegal.pdf
14. idem, Mali — https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-mali.pdf
15. idem, Niger — https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-niger.pdf
16. idem, Zimbabwe — https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-zimbabwe.pdf
17. idem, Tanzanie (graphite, consulté pour contexte) — https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-tanzania.pdf
18. USGS, *Minerals Yearbook 2016*, Mauritanie — https://pubs.usgs.gov/myb/vol3/2016/myb3-2016-mauritania.pdf
19. USGS, *Minerals Yearbook 2020-21*, Gabon — https://pubs.usgs.gov/myb/vol3/2020-21/myb3-2020-21-gabon.pdf
20. USGS, *Minerals Yearbook 2020-21*, Maroc — https://pubs.usgs.gov/myb/vol3/2020-21/myb3-2020-21-morocco.pdf
21. USGS, *Minerals Yearbook 2022*, RDC — https://pubs.usgs.gov/myb/vol3/2022/myb3-2022-congo-kinshasa.pdf
22. ITIE Guinée, *Rapport ITIE 2023* (Moore Insight) — https://eiti.org/sites/default/files/Rapport%20ITIE%20Guin%C3%A9e%202023.pdf (p. 9, 27, 72, 110-111 ; sections 4.4.4 et projets)
23. ITIE RDC, *Rapport ITIE RDC 2022* — https://eiti.org/sites/default/files/Rapport%20ITIE%20RDC%202022.pdf (section 6.3.5, tableau 85)
24. ZEITI, *Zambia EITI Report 2023 and 2024* — https://eiti.org/sites/default/files/Zambia%20EITI%202023%20%20and%202024%20report.pdf (section 7.3.4, tableaux 53 et 54 ; p. 96)
25. ICMM, « ICMM reports 2025 safety performance of members » (2026) — https://www.icmm.com/en-gb/news/2026/2025-safety-performance
26. ICMM, *Safety Performance: Benchmarking progress of ICMM company members in 2025* — https://www.icmm.com/en-gb/research/health-safety/benchmarking-2025-safety-data
27. ICMM, « ICMM reports 2024 safety performance of members » (2025) — https://www.icmm.com/en-gb/news/2025/2024-safety-performance
28. Mine Health and Safety Council, *Annual Report 2024/25* — https://www.mhsc.org.za/wp-content/uploads/2025/12/MHSC-Annual-Report-2024-25-Final.pdf (message du président ; section 2.4.7)
29. MSHA, *Safety Alert – 2025 Fatalities* — https://www.msha.gov/sites/default/files/Alerts%20and%20Hazards/Safety%20Alert%20-%20Ten%20Fatalities%20in%202025.pdf
30. MSHA, *Fatality Alert*, 12 juillet 2024 — https://www.msha.gov/sites/default/files/Data_Reports/Fatals/Enforcement/2024/July%20_12_2024-Fatality_Alert.pdf
31. MSHA, alerte du 5 novembre 2024 — https://www.msha.gov/data-reports/fatality-reports/2024/november-5-2024-fatality/fatality-alert
32. MSHA, « Mine Safety and Health At A Glance – Fiscal Year » — https://www.msha.gov/mine-safety-and-health-glance-fiscal-year
33. Banque mondiale, « The Southern Africa TB in the Mining Sector Initiative » — https://www.worldbank.org/en/programs/the-southern-africa-tb-in-the-mining-sector-initiative
34. BGS, page World Mineral Statistics (existence de l'édition 2020-2024 seulement) — https://www.bgs.ac.uk/mineralsuk/statistics/world-mineral-statistics/

---

## 5) Synthèse : chiffres publiables et chiffres à retirer

### Publiables (confirmés par un texte lu ; citer la source et l'année)
- RDC : cobalt 230 000 t sur 310 000 t (73 %, 2025e) ; réserves 6 Mt sur 12 Mt ; cuivre 3,2 Mt (2e mondial, 1er africain).
- Zambie : cuivre 940 kt (USGS 2025e) ou 822 824 t (ZEITI 2024) ; 8e mondial en 2024 ; objectif de 3 Mt en 2031 ; emploi 73 353 (2023), dont environ la moitié de sous-traitants.
- Afrique du Sud : platine 120 000 kg (71 %), palladium 70 000 kg (2e) ; 83 % des réserves de PGM ; PGM −9 % en 2025 ; chromite 23 Mt (1re, 45 %) ; manganèse 7,6 Mt (1er, 37 %) ; or 90 t ; emploi 473 484 (2024).
- Gabon : manganèse 5,0 Mt (2e, 25 %) ; Transgabonais de 670 km.
- Ghana : manganèse 4e mondial (7 %) ; or 150 t (2025e), 6e mondial.
- Guinée : bauxite 150 Mt (1re mondiale, 34 %) ; Simandou 120 Mt/an (60 + 60) ; emploi minier 17 835 (2023).
- Maroc : phosphate 36 Mt (2e) ; réserves de 50 Gt (environ 68-70 %).
- Namibie : uranium 7 333 t (2024), environ 12 %. Niger : 962 t (2024).
- Madagascar, Tanzanie, Mozambique : graphite 80 000, 75 000 et 60 000 t ; redémarrage de Balama en juin 2025.
- Zimbabwe : lithium 28 000 t (2025e) ; Mali : 9 400 t, Goulamina en production depuis 2024 (capacité 510 000 t).
- Botswana : environ 18,1 Mct (2024). Namibie : 2,3 Mct.
- SNIM : voie ferrée d'environ 700 km ; 14,3 Mt (2024) ; 12,515 Mt (2020).
- Kamoa-Kakula : environ 600 000 t/an de capacité après le concentrateur de juin 2024 ; 437 061 t de cuivre en 2024.
- GCO : 883 kt de concentrés (2024), Eramet 90 %.
- ICMM : 33 (2022), 35 (2023), 43 (2024), 39 (2025) décès ; 2025 : 10/10/7/7, soit 34 décès (87 %) ; 13 décès dans deux catastrophes ; sous-traitants 27 sur 39 ; 14 membres sur 26 sans décès ; 6 183 blessures enregistrables ; collecte depuis 2008 ; 2024 : 9 engins mobiles, 5 chutes de terrain, Afrique du Sud 15 (35 %).
- Afrique du Sud : décès −24 % en 2024 ; chute de terrain = 1re cause depuis 40 ans (MHSC).
- MSHA : *powered haulage* = 1re catégorie (2024 et début 2025) ; 31 décès sur l'année fiscale 2024.
- Tuberculose : 2 500 à 3 000 cas pour 100 000 mineurs sud-africains, 10 fois le seuil d'urgence de l'OMS (Banque mondiale).

### À retirer ou à corriger avant publication
- Chromite sud-africaine « 2 428 640 t » → remplacer par 22,9 Mt (2024).
- Ghana or « 159-187 t » → 150 t ; Afrique du Sud or « 99-100 t » → 90 t ; Mali « 100 t (2024) » → 51 t ; Burkina « 60-94 t » → retirer.
- Botswana « 28,2 Mct » → retirer ; Angola 14,0 → ~13,6 ; RDC 9,8 → ~9,0 ; Afrique du Sud 5,3 → ~5,1 Mct.
- Zimbabwe lithium « non confirmé USGS » → l'USGS le confirme (28 000 t).
- ICMM 2023 « 36 » → 35 ; ICMM 2024 « 42 à 43 » → 43 (révisé) ; contradiction « 13/39 » → retirer, elle est expliquée.
- RDC « 24,73 % / 19,38 % de l'emploi » → préciser qu'il s'agit de l'emploi déclaré à l'ONEM ; ne pas présenter comme part de l'emploi national.
- Simandou « ~650 km » → écrire « environ 550 à 620 km selon le décompte (ligne principale de 536 km + raccordements) » ou retirer la longueur.
- CBG « 120/130/135 km » → retirer (les 135 km désignent la ligne SMB-Winning) ; « 18,5 Mt/an » → remplacer par les phases de l'ITIE.
- SNIM « 704 km » → « environ 700 km » ; « 12,501 Mt » → 12,515 Mt.
- Balama « 356 000 t » → 350 000 t ; Goulamina « 506 000 t » → 510 000 t.
- Afrique du Sud emploi « 481 775 fin 2023 » → contradictoire avec l'USGS (479 228) ; ne garder qu'un seul chiffre sourcé.
- Chine graphite « 78 % » → préciser « 78 à 82 % selon les pages de l'USGS ».
- **À ne publier qu'après une nouvelle vérification** (non confirmés) : exportations guinéennes de 182,8 Mt ; dates de la première cargaison de Simandou ; objectifs de la SNIM (14,7 / 15,5 / 45 Mt) ; parts de Kisanfu et Tenke ; emploi au Ghana, en Namibie, au Botswana et au Mali ; décès sud-africains en valeur absolue et par catégorie ; pipeline de l'OCP ; dates de Jwaneng, Moatize, Tenke, Comilog-Setrag ; rangs WNA de la Namibie (3e) et du Niger (8e) ; chiffres sur la tuberculose (7 000 pour 100 000) ; données NIOSH, CIRC et GN R146 ; décès au Ghana.
