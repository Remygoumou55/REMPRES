# V3 — Lois minières et de santé-sécurité : vérification sur les textes officiels

Agent : V3 — Date de lecture de toutes les sources : 9 décembre 2026
Rapports contrôlés : M2 (pays anglophones/lusophones), M3 (pays francophones et Afrique du Nord), M7 § 2 (sous-traitance et contenu local).
Portée : mines industrielles (hors orpaillage, hors pétrole et gaz).

---

## 0) Méthode et limites

**Méthode.** Téléchargement des PDF officiels (surtout FAOLEX, `faolex.fao.org/docs/pdf/…`, repérés via les fiches UNEP LEAP ; site de la Minerals Commission du Ghana), extraction du texte avec `pdftotext`, et OCR (tesseract) pour deux PDF scannés (Ghana L.I. 2431, Zambie Act 40 of 2026). Recherche par mot-clé dans le texte, puis lecture des articles. 11 recherches web, servant uniquement à trouver les URL des textes. Les citations ci-dessous sont recopiées du texte extrait. Les fautes d'OCR évidentes ont été corrigées, sans rien changer au sens.

**Statuts employés.** CONFIRMÉ / CORRIGÉ (avec la bonne valeur) / NON CONFIRMÉ (absent du texte lu, ou texte inaccessible : la raison est précisée) / CONTRADICTOIRE. « NOUVEAU » = disposition trouvée dans le texte, absente des rapports M ou signalée par eux comme « non trouvée ».

**Limites importantes.**
1. **Afrique du Sud : le texte du Mine Health and Safety Act n'a PAS pu être lu.** lawlibrary.org.za, ghalii.org/zambialii.org (pages profondes) et saflii.org renvoient une page de contrôle anti-robot Cloudflare (HTTP 403) ; gov.za, polity.org.za, parliament.gov.za, mhsc.org.za et dmpr.gov.za sont refusés par le proxy réseau de la session. Aucune affirmation de M2 sur l'Afrique du Sud n'est donc vérifiée. Pour la suite, il faut autoriser `www.gov.za`, `mhsc.org.za`, `www.dmpr.gov.za` et `www.parliament.gov.za`. lawlibrary.org.za et saflii.org sont déjà autorisés, mais leur protection anti-robot bloque l'accès automatisé.
2. **Zambie** : le SI 42 de 2025 (mise en vigueur de la loi de 2024) et le SI 68 de 2025 (contenu local) n'ont pas été lus (zambialii.org et media.zambialii.org bloqués).
3. **UEMOA (Règlement 02/2023/CM/UEMOA)** et **Maroc, loi 22-16 (explosifs)** : non lus (vie-publique.sn refusé par le proxy ; connexion à adala.justice.gov.ma coupée).
4. **Guinée** : le texte lu est la **version consolidée de Droit-Afrique** (« Modifié par la loi n°2013-53 du 8 avril 2013 »), hébergée par FAOLEX. Ce n'est pas le Journal officiel lui-même. Le PDF de la loi d'amendement de 2013 (FAOLEX gui202867) est scanné et n'a pas été passé à l'OCR.
5. **Côte d'Ivoire, Sénégal** : PDF scannés avec une OCR d'origine imparfaite. Les citations ont été relues, et leurs accents rétablis.
6. Les codes du travail nationaux (comités d'hygiène et sécurité, droit de retrait, délégués) **n'ont pas été lus**. Les affirmations de M3 sur les décrets CHSCT ivoirien (96-206) et sénégalais (94-244) restent NON CONFIRMÉES.

---

## 1) Tableau de vérification

### 1.1 Afrique du Sud (M2 § 1.1)

| # | Affirmation (M2) | Statut | Source / remarque |
|---|---|---|---|
| ZA-1 | MHSA = Act 29 of 1996, modifié par l'Act 72/1997 et l'Act 74/2008 | NON CONFIRMÉ (texte inaccessible) | Voir § 0, limite 1 |
| ZA-2 | Manager nommé en vertu de l'art. 3(1)(a) | NON CONFIRMÉ (texte inaccessible) | — |
| ZA-3 | Art. 11 : enquête commencée dans les 10 jours, rapport dans les 30 jours | NON CONFIRMÉ (texte inaccessible) | — |
| ZA-4 | Art. 23 : droit de quitter un lieu de travail dangereux | NON CONFIRMÉ (texte inaccessible) | — |
| ZA-5 | Art. 25 : représentants santé-sécurité dans les mines de 20 salariés ou plus | NON CONFIRMÉ (texte inaccessible) | — |
| ZA-6 | Règlements, chapitre 23 : déclaration des accidents | NON CONFIRMÉ (texte inaccessible) | — |
| ZA-7 | Certificats de compétence (MMCC, Mine Overseer, 3 certificats de boutefeu) | NON CONFIRMÉ (texte inaccessible) | — |
| ZA-8 | Projet de loi B10-2026 | NON CONFIRMÉ (texte inaccessible) | — |

### 1.2 Ghana (M2 § 1.2 ; M7 § 2.2)

Texte lu A : *Minerals and Mining (Health, Safety and Technical) Regulations, 2012 (L.I. 2182)*, FAOLEX https://faolex.fao.org/docs/pdf/gha168930.pdf (FAOLEX précise que les formulaires des annexes ne sont pas inclus). Texte lu B : *Minerals and Mining (Local Content and Local Participation) Regulations, 2020 (L.I. 2431)*, Minerals Commission https://www.mincom.gov.gh/wp-content/uploads/2021/06/Minerals-and-Mining-Local-Content-and-Local-Participation-Regulations-2020-LI-2431.pdf (copie scannée du texte imprimé par Ghana Publishing ; OCR).

| # | Affirmation | Statut | Article et citation |
|---|---|---|---|
| GH-1 | L.I. 2182 prise en vertu de l'art. 110 de l'Act 703 ; abroge les Mining Regulations 1970 (L.I. 665) | CONFIRMÉ | Préambule : « section 110 of the Minerals and Mining Act, (Act 703), 2006, these Regulations are made this 19th day of June, 2012 ». Règl. 561(1) : « The Mining Regulations, 1970 (LI 665) are hereby revoked. » |
| GH-2 | Règlement sur les explosifs = **L.I. 2183** (M2) | **CORRIGÉ : L.I. 2177** | Règl. 38(b) : « Minerals and Mining (Explosives) Regulations 2012 (L.I. 2177) ». La page « Regulations » de mincom.gov.gh propose le fichier « Minerals-and-Mining-Explosives-Regulations-2012-L.I.-2177.pdf ». |
| GH-3 | Manager, underground manager et mine captain doivent satisfaire le Chief Inspector (diplôme ou examens) | CONFIRMÉ, et précisé | Règl. 36(1) (mines souterraines) : « unless that person proves to the satisfaction of the Chief Inspector of mines » ; il faut aussi un certificat de boutefeu (d), un jury d'examen (e) et un certificat médical (f). Règl. 37 : même régime pour manager, **mine superintendent** et mine captain en mine à ciel ouvert. |
| GH-4 | Le shift boss et le mining foreman vérifient la sécurité, l'aérage, l'hygiène, les gaz et les poussières | CONFIRMÉ | Règl. 47(5) : « shall ascertain the conditions of safety, ventilation, sanitation, the presence of gases and dust ». S'y ajoutent (NOUVEAU) : au moins une inspection de chaque lieu de travail par poste (47(4)), présence physique et responsabilité de l'évacuation (47(9)), rapport en cahier en fin de poste (47(10)). |
| GH-5 | Le shift boss et le foreman doivent avoir un certificat | NOUVEAU (M2 : « non trouvé ») | Règl. 45(2) : « holds a certificate of competency granted by the Chief Inspector ». Conditions (45(4)) : savoir lire et écrire, certificat de premiers secours, certificat de boutefeu, examen, certificat médical. Le shift boss a en plus un certificat de brigade de sauvetage et au plus 45 ans (45(5)). |
| GH-6 | Inspecteur : cessation des opérations et retrait des personnes | CONFIRMÉ | Règl. 2(5)(a) : « the cessation of operations in, and the withdrawal of any or all persons from the mine or part of the mine » |
| GH-7 | Déclaration des accidents « non trouvée » (M2) | **CORRIGÉ : elle existe** | Règl. 26 (accidents) et 27 (événements dangereux). Voir extraits, § 2.2. |
| GH-8 | Devoirs des travailleurs « non trouvés » (M2) | **CORRIGÉ : ils existent** | Règl. 550 à 559 (« Duties of workmen regarding safety ») |
| GH-9 | Représentants, comités de sécurité, droit de retrait | NON CONFIRMÉ dans la L.I. 2182 | Aucune occurrence de « safety representative », « committee » (au sens SST) ou d'un droit de refus. Le plus proche : règl. 185, obligation de soustraire un collègue exposé à des gaz, poussières ou températures nocives, puis d'informer le manager. La loi du travail ghanéenne n'a pas été lue. |
| GH-10 | Responsabilité du manager pour le personnel des sous-traitants (M7 § 2.3 : « aucun texte africain trouvé ») | **CORRIGÉ : ce texte existe** | Règl. 55 : « The manager of a mine is not relieved of any personal responsibility … because of the employment by a contractor ». Règl. 47(7) : le sous-traitant qui exploite une section nomme ses propres shift bosses et mining foremen. |
| GH-11 | L.I. 2431 en vigueur le 22 décembre 2020 | CONFIRMÉ | Dernière page : « Date of Gazette notification: 16th October, 2020. Entry into force: 22 December, 2020. » Règlement signé le 15 octobre 2020. |
| GH-12 | Champ : titulaires de droits miniers, licenciés à l'export, prestataires de services miniers enregistrés | CONFIRMÉ | Règl. 2(a) à (c) |
| GH-13 | Liste d'achats locaux publiée et revue chaque année | CONFIRMÉ | Règl. 7(1) (publication au Gazette, sur le site de la Commission et dans un journal) ; 7(3) : « review the local procurement list annually » |
| GH-14 | Services réservés aux sociétés « strictly incorporated in Ghana » (M7) | CORRIGÉ (formulation) | Règl. 14(1) : services fournis « only by a citizen » : restauration et gestion de camp ; transport vers et depuis les sites, y compris du personnel ; sécurité ; exploitation sous-traitée pour la petite mine ; carburant. 14(2) et (3) : autres services réservés aux citoyens enregistrés, sans financement ni personnel expatrié. |
| GH-15 | Édition en vigueur de la liste d'achats (4e, 5e ou 6e) | NON CONFIRMÉ | La page Local Content de mincom.gov.gh propose les 4e (avril 2022), 5e (déc. 2022) et 6e (2025) éditions. La 6e n'a pas été ouverte. |

### 1.3 Zambie (M2 § 1.3 ; M7 § 2.2)

Textes lus : *Minerals Regulation Commission Act, 2024 (No. 14 of 2024)*, FAOLEX https://faolex.fao.org/docs/pdf/zam233737.pdf ; *Mines and Minerals Development Act, 2015 (No. 11 of 2015)*, FAOLEX https://faolex.fao.org/docs/pdf/zam191114.pdf ; *Minerals Regulation Commission (Amendment) Act, 2026 (No. 40 of 2026)*, FAOLEX https://faolex.fao.org/docs/pdf/zam245543.pdf (OCR).

| # | Affirmation | Statut | Article et citation |
|---|---|---|---|
| ZM-1 | L'Act 14 of 2024 abroge et remplace l'Act 11 of 2015 et crée un Mining Appeals Tribunal | CONFIRMÉ | Intitulé : « establish the Mining Appeals Tribunal; repeal and replace the Mines and Minerals Development Act, 2015 ». Art. 97(1) : « The Mines and Minerals Development Act, 2015 is repealed. » Art. 78 : Tribunal. Daté du 26 décembre 2024. |
| ZM-2 | En vigueur le 13 juin 2025 (ou ordre signé le 3 juin) | NON CONFIRMÉ (SI non lu) | Art. 1 : entrée en vigueur « on the date appointed by the Minister, by statutory instrument ». Le SI n° 42 de 2025 (Commencement Order) est repéré mais n'a pas été lu. |
| ZM-3 | La Commission regroupe Director of Mines, Director of Mines Safety, etc. | NON CONFIRMÉ dans le texte | L'Act 14/2024 ne nomme pas ces directions. Il confie à la Commission (art. 6(g)) : « in collaboration with other relevant authorities, carry out inspections or investigations on safety, health and environmental issues ». |
| ZM-4 | Dispositions SST détaillées de la loi de 2024 | PRÉCISÉ | La loi pose un principe (art. 4(c) : « the exploitation of minerals shall ensure safety, health and environmental protection ») et renvoie le détail à des règlements (art. 96(1)(l) travail et machines, (n) hygiène et santé, (o) « reporting of cases of accident and death »). Elle ne contient aucune disposition sur la désignation d'un manager. |
| ZM-5 | Ancienne loi, art. 5 : Director of Mines Safety nommé par la Public Service Commission, responsable de l'environnement, de la santé publique et de la sécurité | CONFIRMÉ | Art. 5(1)(b) et 5(4) : « shall have responsibility for matters concerning the environment, public health and safety » |
| ZM-6 | Ancienne loi, art. 102 : nommer un manager qualifié | CONFIRMÉ | « shall appoint a qualified person as a manager to supervise the general operations » |
| ZM-7 | Ancienne loi, art. 104 : interdiction de détériorer ou détourner les équipements de sécurité | CORRIGÉ (plus large) | Art. 104(1) : interdit (a) d'endommager ou de détourner « wilfully » un équipement de santé-sécurité, (b) de mettre en danger la vie d'autrui, (c) de négliger d'utiliser l'équipement fourni. Jusqu'à 10 ans d'emprisonnement (104(2)). |
| ZM-8 | NOUVEAU : loi modificative de 2026 | NOUVEAU | Act No. 40 of 2026, sanctionné le 4 juin 2026 : remplace l'art. 7 (composition du Board). N'a pas d'effet sur la SST. |
| ZM-9 | SI 68 de 2025 (contenu local) : 20 % des achats, etc. (M7) | NON CONFIRMÉ (texte non lu) | Introuvable sur FAOLEX ou LEAP ; zambialii.org bloqué. |

### 1.4 RDC (M3 § 2.1 ; M7 § 2.2)

Textes lus : *Loi n° 007/2002 du 11 juillet 2002 portant Code minier* (version d'origine), FAOLEX https://faolex.fao.org/docs/pdf/cng46321.pdf ; *Loi n° 18/001 du 9 mars 2018* (JO n° spécial du 28 mars 2018), FAOLEX https://faolex.fao.org/docs/pdf/cng197058.pdf ; *Décret n° 038/2003 du 26 mars 2003 portant Règlement minier tel que modifié et complété par le décret n° 18/024 du 08 juin 2018 (textes coordonnés)*, JO n° spécial du 12 juin 2018, FAOLEX https://faolex.fao.org/docs/pdf/cng212783.pdf ; *Loi n° 17/001 du 08 février 2017 fixant les règles applicables à la sous-traitance dans le secteur privé*, JO n° 4 du 15 février 2017, FAOLEX https://faolex.fao.org/docs/pdf/Cng174367.pdf.

| # | Affirmation | Statut | Article et citation |
|---|---|---|---|
| CD-1 | Code minier : loi 007/2002 modifiée par la loi 18/001 du 9 mars 2018, JO spécial du 28 mars 2018 | CONFIRMÉ | En-tête du JO : « Kinshasa – 28 mars 2018 … Loi n°18/001 du 09 mars 2018 modifiant et complétant la Loi n° 007/2002 du 11 juillet 2002 » |
| CD-2 | Règlement minier : décret 18/024 du 8 juin 2018, JO spécial du 12 juin 2018 | CONFIRMÉ | En-tête : « DECRET N° 038/2003 DU 26 MARS 2003 PORTANT REGLEMENT MINIER TEL QUE MODIFIE ET COMPLETE PAR LE DECRET N° 18/024 DU 08 JUIN 2018 » |
| CD-3 | L'exploitation est soumise aux mesures « édictées par des règlements spéciaux » | CONFIRMÉ | Code, art. 207 : « L'exploitation des mines est soumise aux mesures de sécurité, d'hygiène et de protection édictées par des règlements spéciaux. » Cet article n'est pas modifié par la loi 18/001. |
| CD-4 | « Avant les travaux, le titulaire doit élaborer un règlement HSE » (M3, d'après un commentaire) | **CORRIGÉ** | Introuvable dans les art. 204 à 212 du Code ou dans le chapitre V du Règlement. Le Code impose de **publier des consignes de sécurité** (art. 210 : « Tout titulaire … est tenu de publier les consignes de sécurité au regard des conditions particulières de son exploitation »), et le Règlement (art. 493) prévoit leur publication « dans les formes approuvées par la Direction de Mines ». La formule « avant tous travaux… règlement relatif à la sécurité et à l'hygiène » est celle de l'**art. 138 du Code minier ivoirien** (voir CI-3) : confusion probable de la source. |
| CD-5 | « Le ministère peut suspendre les activités en cas de risque grave et imminent » | CORRIGÉ (formulation) | Art. 210, al. 4 : « En cas de péril imminent, les agents de l'Administration des Mines habilités à cet effet prennent immédiatement les mesures nécessaires pour écarter le danger ». Ils ont qualité d'OPJ (art. 210, al. 5). |
| CD-6 | Art. 285 bis : responsabilité « même en l'absence de toute faute ou négligence » | CONFIRMÉ | Loi 18/001, art. 285 bis : responsable des dommages causés « aux personnes, aux biens et à l'environnement du fait de ses activités minières, même en l'absence de toute faute ou négligence » ; exonération seulement par une « cause étrangère ». |
| CD-7 | Règlement minier : chapitre V « Sécurité et hygiène », art. 492 | CONFIRMÉ | Chapitre V « De la sécurité et de l'hygiène », art. 492 à 494. L'art. 492 renvoie à « une réglementation particulière ». |
| CD-8 | La liste des maladies imputables à l'activité minière est fixée par le Règlement minier | **CORRIGÉ** | Règlement, art. 405 quater : la liste « est déterminée par un arrêté interministériel des Ministres ayant les Mines et la Santé dans leurs attributions » |
| CD-9 | Déclaration des accidents : contenu « non obtenu » | **CORRIGÉ : contenu lu** | Code, art. 209 : « Tout accident grave ou mortel … doit être porté, sans délai et par les moyens de communication les plus rapides, à la connaissance de la Direction des Mines et des autorités administratives et judiciaires du ressort. » Règlement, art. 497 : les accidents sont consignés dans le **journal de chantier**. |
| CD-10 | Explosifs : « non trouvé » | **CORRIGÉ** | Code, art. 211 : réglementation spéciale « annexée au Règlement Minier ». Règlement, art. 494, et **annexe XV** « Réglementation spéciale sur les produits explosifs » (référence à AFRIDEX et au B.A. n° 50 du 10 décembre 1955). |
| CD-11 | Loi 17/001 du 8 février 2017, JO du 15 février 2017 | CONFIRMÉ | En-tête du JO, 1re partie, n° 4 |
| CD-12 | Entrée en vigueur le 16 ou le 17 mars 2017 | CORRIGÉ (règle exacte) | Dernier article : « La présente loi entre en vigueur trente jours après sa publication au Journal officiel ». La date du 17 mars 2017 est seulement [DÉDUITE]. |
| CD-13 | Art. 6 : sous-traitance réservée aux entreprises à capitaux congolais, dirigées par des Congolais, ayant leur siège en RDC | CONFIRMÉ (citation exacte) | Art. 6 : « L'activité de sous-traitance est réservée aux entreprises à capitaux congolais promues par les congolais, quelle que soit leur forme juridique, dont le siège social est situé sur le territoire national. » Exception : si l'expertise est indisponible, recours possible à une autre entreprise « pour autant que l'activité ne dépasse pas six mois ; à défaut, elle crée une société de droit congolais ». |
| CD-14 | **Seuil de capital congolais : 50 %, 50,1 % ou 51 % ?** (M7) | **CORRIGÉ : la loi 17/001 ne fixe aucun pourcentage** | Aucun chiffre de capital dans le texte (art. 1 à 33). Le chiffre de 51 % est attribué par des sources secondaires (Deloitte, presse) au **décret d'application du 24 mai 2018** (n° 18/018 ou 18/019), qui n'a pas été lu : **seuil NON CONFIRMÉ**. |
| CD-15 | NOUVEAU : définition minière du sous-traitant | NOUVEAU | Code (loi 18/001), art. 1er, point 48 : « toute personne morale de droit congolais à capitaux congolais fournissant du matériel ou effectuant des travaux et/ou prestations des services nécessaires pour le compte du titulaire » ; art. 108 quinquies : renvoi à la loi 17/001. |
| CD-16 | NOUVEAU : plafond de sous-traitance | NOUVEAU | Loi 17/001 : « Est interdite, la sous-traitance de plus de quarante pourcent de la valeur globale d'un marché » (art. 11 d'après la mise en page en colonnes du JO). |
| CD-17 | Délai d'un an pour les contrats existants | CONFIRMÉ | Disposition transitoire : « Dans les douze mois de l'entrée en vigueur de la présente loi… » |
| CD-18 | M7, source 12 : « texte (FAOLEX) : cng212783.pdf » pour la loi 17/001 | **CORRIGÉ** | cng212783 est le **Règlement minier** (JO du 12 juin 2018). La loi 17/001 est **Cng174367**. |
| CD-19 | NOUVEAU : quotas d'emploi de Congolais | NOUVEAU | Règlement, art. 405 quinquies (tableau) ; art. 405 sexies (plan de formation transmis à la CTCPM). Voir § 2.4. |

### 1.5 Guinée (M3 § 2.2 ; M7 § 2.2)

Texte lu : *Loi n°2011-06 du 9 septembre 2011 portant Code minier de la République de Guinée, modifié par la loi n°2013-53 du 8 avril 2013* (version consolidée Droit-Afrique), FAOLEX https://faolex.fao.org/docs/pdf/gui202782.pdf.

| # | Affirmation | Statut | Article et citation |
|---|---|---|---|
| GN-1 | L/2011/006/CNT du 9 septembre 2011 amendée par L/2013/053/CNT du 8 avril 2013 | CONFIRMÉ (version consolidée) | Mention : « Modifié par la loi n°2013-53 du 8 avril 2013 ». Le décret de promulgation D/2013/075/PRG/SGG n'a pas été vérifié. |
| GN-2 | Hygiène et sécurité : « non trouvé » | **CORRIGÉ** | Art. 145 (normes et règlement du titulaire, approuvé par la DNM, affiché, opposable aux sous-traitants), art. 146 (carence, péril imminent), art. 147 (moins de 18 ans), art. 148 (explosifs), art. 149, art. 199 (accidents) |
| GN-3 | Obligations de formation et quotas d'emploi « sans chiffres » | **CORRIGÉ : chiffres lus** | Art. 108 (tableau des quotas ; DG adjoint guinéen dès la première production, DG guinéen après 5 ans) ; art. 109 (plan de formation soumis à l'ONFPP ; plans de carrière et de succession) |
| GN-4 | Art. 153 : identité des titulaires et sous-traitants directs à fournir au CPDM | CONFIRMÉ | Art. 153 « Obligation d'identification des titulaires » : « sous-traitants directs ont l'obligation de fournir au CPDM, l'identité de toutes les parties » |
| GN-5 | Article sur la sous-traitance « non lu » (M7) | CORRIGÉ | Art. 107 (préférence aux entreprises guinéennes et parts minimales des PME guinéennes) ; art. 181-I à III (régime des sous-traitants directs) ; art. 145, al. 4 (règles d'hygiène et sécurité opposables aux sous-traitants) |
| GN-6 | Fermeture | NOUVEAU | Art. 131 (préavis de 12 mois, plan de fermeture 6 mois avant) ; art. 144 (compte fiduciaire de réhabilitation) |

### 1.6 Mali (M3 § 2.3)

Textes lus : *Loi n°2023-040 du 29 août 2023 portant Code minier*, JO, FAOLEX https://faolex.fao.org/docs/pdf/mli219801.pdf ; *Loi n°2023-041 du 29 août 2023 relative au contenu local dans le secteur minier*, JO, FAOLEX https://faolex.fao.org/docs/pdf/mli219811.pdf.

| # | Affirmation | Statut | Article et citation |
|---|---|---|---|
| ML-1 | Loi 2023-040 du 29 août 2023, qui remplace l'ordonnance 2019-022/P-RM | CONFIRMÉ | Art. 220 : « abroge toutes dispositions antérieures contraires, notamment celles de l'Ordonnance n°2019-022/P-RM du 27 septembre 2019 ». M3 citait l'article sans l'ordonnance. |
| ML-2 | Hygiène et sécurité, explosifs, accidents : « non trouvé » | **CORRIGÉ** | Art. 167 (règles de sécurité et d'hygiène, explosifs et produits chimiques, opposables aux sous-traitants) ; art. 185 (accident grave, interdiction de modifier les lieux, péril imminent). L'art. 186 reprend presque mot pour mot le texte de l'art. 185 dans le PDF du JO : doublon apparent. Art. 49 et 168 (logement, accidents du travail et maladies professionnelles, syndicats). |
| ML-3 | Loi 2023-041, art. 6 : programme de recrutement et de formation des Maliens soumis au SPCL | CONFIRMÉ | « l'opérateur minier soumet pour approbation au « SPCL » le programme de recrutement et de formation des maliens » |
| ML-4 | SPCL = « structure de promotion du contenu local » | **CORRIGÉ** | Le texte développe le sigle en « Secrétariat Permanent du Contenu local » |
| ML-5 | NOUVEAU : définition de l'entreprise locale et plafonds d'expatriés | NOUVEAU | Art. 1er, 2 : capital détenu « au moins cinquante un pour cent (51%) » par des Maliens ; art. 6 c) : part du personnel étranger d'au plus 10 % (3 premières années) puis 5 % ; 8.6 : tout sous-traitant étranger cède « au minimum trente-cinq pour cent (35%) » à des associés maliens |
| ML-6 | Décret d'application du 9 juillet 2024 | NON CONFIRMÉ | Numéro 2024-0396/PT-RM vu seulement dans un extrait de recherche |

### 1.7 Burkina Faso (M3 § 2.4)

Texte lu : *Loi n°016-2024/ALT portant Code minier du Burkina Faso* (séance du 18 juillet 2024), FAOLEX https://faolex.fao.org/docs/pdf/Bkf232251.pdf.

| # | Affirmation | Statut | Article et citation |
|---|---|---|---|
| BF-1 | Loi 016-2024/ALT du 18 juillet 2024, qui abroge la loi 036-2015/CNT | CONFIRMÉ | Article final : « abroge toutes autres dispositions antérieures contraires, notamment la loi n°036-2015/CNT du 26 juin 2015 ». La promulgation du 31 juillet 2024 ne figure pas dans la copie lue : NON CONFIRMÉE. |
| BF-2 | Hygiène et sécurité, explosifs, accidents : « non trouvé » | **CORRIGÉ** | Chapitre 4 « De l'hygiène, de la santé et de la sécurité au travail dans les mines et les carrières », art. 147 à 151 (voir § 2.7) |
| BF-3 | Loi 016-2025/ALT (source universitaire) | CORRIGÉ (coquille) | Le texte FAOLEX porte bien « 016-2024/ALT » |
| BF-4 | Loi 017-2024/ALT (contenu local) | NON CONFIRMÉ | Non lue |

### 1.8 Côte d'Ivoire (M3 § 2.5)

Textes lus : *Loi n° 2014-138 du 24 mars 2014 portant Code minier*, FAOLEX https://faolex.fao.org/docs/pdf/ivc146577.pdf ; *Décret n° 2014-397 du 25 juin 2014 déterminant les modalités d'application*, JO du 14 août 2014, FAOLEX https://faolex.fao.org/docs/pdf/ivc146578.pdf.

| # | Affirmation | Statut | Article et citation |
|---|---|---|---|
| CI-1 | Le Code a une partie « sécurité, hygiène et mesures à prendre en cas d'accident » | CONFIRMÉ | Chapitre V, art. 137 à 139 |
| CI-2 | Le décret 2014-397 a un volet « Hygiène et sécurité dans les mines » | CONFIRMÉ | Titre X « Hygiène et sécurité dans les mines et les carrières », art. 141 à 150. L'abrogation du décret 96-634 n'a pas été vérifiée. |
| CI-3 | NOUVEAU : règlement de sécurité préalable | NOUVEAU | Code, art. 138 : « Avant d'entreprendre quelques travaux que ce soit… le titulaire ou le bénéficiaire élabore un règlement relatif à la sécurité et à l'hygiène spécifique aux travaux envisagés », approuvé par l'Administration des Mines |
| CI-4 | Responsable légal du site : « aucune source trouvée » (M3) | **CORRIGÉ** | Code, art. 19 (permis de recherche) et art. 29 (permis d'exploitation) : « la disponibilité d'un responsable technique des travaux ayant au moins sept (7) années d'expérience » ; tout changement est soumis à l'approbation de l'Administration des Mines |
| CI-5 | Emploi local, sous-traitance : « non trouvé » | **CORRIGÉ** | Code, art. 131 (sous-traitance sous la responsabilité du titulaire, contrats communiqués, sous-traitants agréés), art. 133 (préférence aux entreprises ivoiriennes), art. 134 (emploi prioritaire du personnel ivoirien et programme de formation) |
| CI-6 | Explosifs : « non trouvé » | **CORRIGÉ** | Décret, art. 145 à 147 (dépôts autorisés par arrêté, autorisation préalable pour toute utilisation ou tout mouvement) |
| CI-7 | Décret 96-206 (CHSCT au-delà de 50 salariés) | NON CONFIRMÉ | Non lu |

### 1.9 Sénégal (M3 § 2.6)

Textes lus : *Loi n° 2016-32 du 08 novembre 2016 portant Code minier*, FAOLEX https://faolex.fao.org/docs/pdf/Sen182180.pdf ; *Loi n° 2022-17 du 23 mai 2022 relative au contenu local dans le secteur minier*, JO n° 7536 du 4 juin 2022, FAOLEX https://faolex.fao.org/docs/pdf/sen216265.pdf.

| # | Affirmation | Statut | Article et citation |
|---|---|---|---|
| SN-1 | Loi 2016-32 du 8 novembre 2016 | CONFIRMÉ | Page de titre |
| SN-2 | Priorité au personnel et aux sous-traitants locaux à qualification égale (M3) | **CORRIGÉ : dispositions abrogées** | Elles figuraient aux art. 85 et 109 du Code de 2016, mais la loi 2022-17, art. 9, dispose : « Les articles 85 et 109 de la loi n° 2016-32 du 08 novembre 2016 portant Code minier sont abrogés. » Les obligations de contenu local sont désormais fixées « par décret » (art. 6 de la loi 2022-17 ; décret non lu). |
| SN-3 | Hygiène et sécurité | NOUVEAU (M3 : « non lu ») | Code, art. 108 (voir § 2.9) |
| SN-4 | Décret 94-244 (comité dès 50 salariés) | NON CONFIRMÉ | Non lu |

### 1.10 Maroc (M3 § 2.7)

Texte lu : *Dahir n° 1-15-76 du 14 ramadan 1436 (1er juillet 2015) portant promulgation de la loi n°33-13 relative aux mines*, FAOLEX https://faolex.fao.org/docs/pdf/mor196094.pdf.

| # | Affirmation | Statut | Article et citation |
|---|---|---|---|
| MA-1 | Loi 33-13, dahir 1-15-76 du 1er juillet 2015 | CONFIRMÉ | Titre du texte. La référence au BO n° 6384 n'est pas dans la copie lue. |
| MA-2 | Statut de l'ancien règlement minier : « non tranché » | **CORRIGÉ (en partie)** | Art. 122 : la loi entre en vigueur à la publication du texte d'application des art. 18 et 19 ; « Sont abrogées, à compter de cette date, les dispositions du dahir du 9 rejeb 1370 (16 avril 1951) portant règlement minier … à l'exception de son article 6 ». Le statut d'éventuels textes de « police des mines » distincts du dahir de 1951 reste NON VÉRIFIÉ. |
| MA-3 | Dispositions de sécurité « non clairement identifiées » | CORRIGÉ | Art. 52, 56, 57, 61, 94 (voir § 2.10) |
| MA-4 | Loi 22-16 (explosifs à usage civil) | NON CONFIRMÉ | Texte non lu (adala inaccessible) |

### 1.11 UEMOA

| # | Affirmation | Statut | Remarque |
|---|---|---|---|
| UE-1 | Règlement 02/2023/CM/UEMOA du 16 juin 2023, qui abroge le règlement 18/2003 | NON CONFIRMÉ | Texte inaccessible (vie-publique.sn refusé par le proxy) |

---

## 2) Extraits clés utilisables dans le livre (référence exacte)

### 2.1 Afrique du Sud
Aucun extrait vérifié. Ne rien publier sur les art. 3, 11, 22, 23 et 25 du MHSA sans relecture du texte.

### 2.2 Ghana — L.I. 2182 (2012)
- **Le manager, pivot légal.** Règl. 33(1) : le titulaire nomme, « with the approval of the Chief Inspector and prior to the commencement of mining operations, … a certified manager ». Règl. 34(1) : « shall always have a manager on site ». Règl. 35 : « The manager of a mine shall control the working of the mine ». Règl. 39(2) : une délégation écrite « shall not relieve the substantive manager of personal responsibilities ».
- **Chaîne hiérarchique nommée par le texte** : manager, underground manager, mine captain (règl. 36) ; mine superintendent (règl. 37) ; shift boss, mining foreman (règl. 45 à 47) ; resident engineer (règl. 50 et 51).
- **Accidents (règl. 26).** Mort, fracture du crâne, d'un membre ou de la colonne, perte d'un membre, choc électrique, brûlures, ou plus de deux blessés : déclaration « immediately … by telephone or the quickest means » au Chief Inspector et à l'inspecteur le plus proche. Incapacité de plus de 14 jours : déclaration dans les 3 jours. Incapacité de plus de 3 jours ouvrables et de moins de 14 jours : déclaration dans les 7 jours. Rapport écrit dans les 7 jours (26(2)). Police prévenue immédiatement en cas de décès (26(3)). Lieux laissés en l'état jusqu'à la visite de l'inspecteur, sauf sauvetage ou danger (26(4) et (5)).
- **Événements dangereux (règl. 27(2))**, à déclarer immédiatement par téléphone : explosion, incendie, coup de terrain, éboulement anormal, coup d'eau, perte de connaissance due à la chaleur ou aux fumées, défaillance d'un équipement d'extraction, etc.
- **Devoirs du travailleur.** Règl. 550(1) : « take reasonable care to ensure that the health and safety of that person and of any other person employed in the mine is not adversely affected ». 550(3) : pas de responsabilité si l'acte a été fait « at the direction of a supervisor ». Règl. 551 : ne pas neutraliser un équipement de sécurité. Règl. 555 : alcool et drogues interdits ; le manager refuse l'accès à une personne soupçonnée d'être sous influence. Règl. 557 : interdiction de dormir en service. Règl. 559(2) : un blessé qui ne portait pas ses EPI « is deemed to have contributed to the injury ».
- **Solidarité face au danger.** Règl. 185(1) : quiconque voit un collègue exposé sans le savoir à des gaz, fumées, poussières ou températures nocives « shall take steps that are necessary to remove the other person from the exposure », puis informe le manager.
- **Sous-traitants.** Règl. 55 : le manager reste personnellement responsable du personnel employé par un sous-traitant. Règl. 47(7) : le sous-traitant nomme ses shift bosses et foremen.

### 2.3 Ghana — L.I. 2431 (2020)
- Règl. 5(2)(b) : expatriés limités à 10 % des cadres supérieurs (« senior staff ») pendant les trois premières années d'exploitation, puis 5 %, puis réduction continue « to attain full Ghanaian participation ». Règl. 5(3) : pas d'expatrié à un poste non qualifié ou administratif.
- Règl. 4(6) : pas d'approbation d'un expatrié tant qu'un Ghanéen a « the requisite qualification and experience ».
- Règl. 6(10) et quatrième annexe : marge de préférence de 2,5 % à 10 % selon le montant de l'offre, au profit de l'offre la plus ghanéenne.
- Règl. 14(1) : restauration et camp, transport, sécurité et carburant sont réservés aux citoyens.

### 2.4 RDC
- Code, art. 209 (2002, non modifié en 2018) : accident grave ou mortel signalé « sans délai et par les moyens de communication les plus rapides » à la Direction des Mines et aux autorités administratives et judiciaires.
- Code, art. 210 : publication des consignes de sécurité, transmises à la Direction des Mines et « portées à la connaissance de son personnel ».
- Règlement minier, art. 405 quinquies : « A compétences égales, le titulaire … recrutent en priorité des nationaux ». Quotas minimaux d'employés congolais :

| Catégorie | Recherche | Développement et construction | Production, années 1 à 5 | Années 6 à 10 | Année 11 et au-delà |
|---|---|---|---|---|---|
| Cadres de direction | 20 % | 25 % | 60 % | 65 % | 70 % |
| Cadres de maîtrise | 30 % | 35 % | 70 % | 75 % | 80 % |
| Ouvriers qualifiés | 60 % | 40 % | 80 % | 85 % | 90 % |
| Manœuvres | 80 % | 85 % | 90 % | 95 % | 100 % |

- Loi 17/001, art. 6 : réservation de la sous-traitance (citation en CD-13). Le texte ne fixe aucun pourcentage de capital.

### 2.5 Guinée
- Art. 145 : « Tout titulaire … est tenu de respecter les normes d'hygiène et de sécurité les plus avancées ». Si ses normes ailleurs sont plus élevées, « ces dernières prévalent ». Le règlement du titulaire est approuvé par la DNM et affiché « dans les endroits les plus visibles pour les travailleurs ». Il s'impose à l'entrepreneur ou au sous-traitant.
- Art. 199 : tout accident est signalé à la DNM dans les 72 heures ; un accident grave ou mortel est signalé à la DNM, aux autorités administratives et judiciaires dans les 24 heures. Interdiction de modifier les lieux avant constat, en présence de l'Inspection générale du travail et de la DNM, sauf sauvetage.
- Art. 147 : aucune personne de moins de 18 ans sous terre, au front de taille, aux engins de levage ou « préposée au dynamitage ».
- Art. 108 : quotas minimaux d'employés guinéens :

| Catégorie | Recherche | Développement | Exploitation, années 1 à 5 | Années 6 à 10 | Années 11 à 15 |
|---|---|---|---|---|---|
| Cadres de direction | 33 % | 20 % | 60 % | 80 % | 90 % |
| Encadrement | 50 % | 30 % | 80 % | 90 % | 100 % |
| Ouvriers qualifiés | 66 % | 40 % | 80 % | 95 % | 100 % |
| Ouvriers non qualifiés | 100 % | 100 % | 100 % | 100 % | 100 % |

- Art. 107 : part minimale des PME et entreprises guinéennes dans les fournitures : 10 % (recherche), 20 % (développement), 15 %, 25 % puis 30 % (exploitation).
- Art. 109 : stages de 6 mois pour les diplômés ; plan de carrière et de succession.
- Art. 131 : fermeture annoncée « au minimum douze mois avant », plan de fermeture « six mois avant ».

### 2.6 Mali
- Code, art. 167 : titulaires « et leurs sous-traitants » respectent « les règles de sécurité et d'hygiène », les règles relatives aux risques de santé et aux explosifs et produits chimiques, conformément « aux normes nationales ou internationales admises ».
- Code, art. 185 : accident grave porté « par les voies les plus rapides » à la connaissance de l'administration des mines ; lieux laissés en l'état ; en cas de péril imminent, le ministre peut prendre les mesures nécessaires.
- Loi 2023-041, art. 6 : plafonds d'étrangers, 10 % puis 5 % de l'effectif, 30 % puis 20 % de la masse salariale.

### 2.7 Burkina Faso (loi 016-2024/ALT)
- Art. 149 : travaux exécutés « dans les règles de l'art, de façon à garantir la sécurité et la santé des travailleurs, y compris les sous-traitants et les populations impactées » ; règles de santé et sécurité au travail fixées par voie réglementaire.
- Art. 150 : le titulaire met en place un **système de gestion de la sécurité et santé au travail**, approuvé par les ministères des mines, de la santé, de l'environnement et du travail. Plan d'urgence radiologique avant toute exposition aux rayonnements.
- Art. 151 : tout accident « et tout risque imminent identifié » est porté « immédiatement » à la connaissance de l'Administration des mines et du ministère du travail. Mesures d'office en cas de péril.

### 2.8 Côte d'Ivoire
- Code, art. 138 : règlement de sécurité et d'hygiène établi **avant tous travaux** et approuvé par l'Administration des Mines (citation en CI-3).
- Code, art. 139 : en cas d'accident ou de danger identifié, mesures pour « circonscrire ou prévenir le sinistre » et information immédiate de l'Administration des Mines.
- Code, art. 29 : responsable technique des travaux ayant au moins 7 ans d'expérience ; tout changement doit être approuvé.
- Décret 2014-397, art. 149 : tout accident fait l'objet d'un rapport écrit au ministre des Mines, « sous réserve de la réglementation en vigueur relative aux déclarations d'accidents du travail ». Art. 150 : en cas d'accident mortel, mesures conservatoires et saisine immédiate de l'autorité administrative et de l'administration des Mines. Art. 148 : fermeture possible par arrêté d'une exploitation délabrée qui menace la sécurité.

### 2.9 Sénégal
- Code, art. 108 : « Tout accident survenu lors d'une opération minière ainsi que tout danger identifié doivent être portés immédiatement à la connaissance du Ministre chargé des mines et de l'autorité administrative compétente, de l'inspecteur régional du travail et de la sécurité sociale, du procureur de la république. » Règles d'hygiène, de sécurité et d'explosifs fixées par décret.
- Code, art. 86 : un sous-traitant étranger qui travaille plus d'un an pour un titulaire doit créer une société de droit sénégalais.

### 2.10 Maroc
- Loi 33-13, art. 56 : obligation de respecter la réglementation « en matière de santé, d'hygiène, de sécurité et de protection de l'environnement ». Art. 57 : en cas d'incident, « mesures immédiates nécessaires à la protection des vies humaines ». Art. 61 : l'administration peut prescrire toute mesure de « protection de la santé du personnel ». Art. 94 : contrôle par des agents commissionnés et assermentés.

---

## 3) Tableau comparatif vérifié et principes communs

### 3.1 Tableau comparatif (uniquement ce qui a été lu)

| Pays (texte lu) | Responsable désigné | Règlement ou consignes HSE du titulaire | Déclaration des accidents | Pouvoir d'arrêt en cas de péril | Explosifs | Sous-traitants couverts par l'HSE | Emploi local chiffré | Droits SST des travailleurs (retrait, représentants) |
|---|---|---|---|---|---|---|---|---|
| Afrique du Sud | non lu | non lu | non lu | non lu | non lu | non lu | non lu | non lu |
| Ghana (L.I. 2182, L.I. 2431) | Oui : manager certifié approuvé par le Chief Inspector (r. 33-36) ; chaîne jusqu'au foreman | Codes de travail sûr (r. 515, non lu en détail) | Oui, délais de 3 et 7 jours, immédiat pour les cas graves (r. 26-27) | Oui : cessation et retrait des personnes (r. 2(5)) | L.I. 2177 (séparée) | Oui (r. 47(7), 55) | Oui : expatriés limités à 10 % puis 5 % des cadres supérieurs (L.I. 2431 r. 5) | Devoirs seulement (r. 550-559) ; pas de représentants trouvés |
| Zambie (Act 14/2024) | Non dans la loi de 2024 (était à l'art. 102 de l'Act 2015) | Renvoi à des règlements (art. 96) | Renvoi à des règlements (art. 96(1)(o)) | Inspections SST par la Commission (art. 6(g)) | Renvoi à des règlements (art. 96(1)(d)) | — | SI 68/2025 non lu | — |
| RDC (Code, Règlement, loi 17/001) | Non trouvé | Consignes de sécurité publiées (art. 210 ; RM art. 493) | Oui, sans délai (art. 209) | Oui, agents des mines (art. 210) | Annexe XV du RM | — | Oui (RM art. 405 quinquies) | Non (renvoi au droit du travail) |
| Guinée (Code 2011/2013) | Non trouvé (DG adjoint et DG guinéens : art. 108) | Oui, approuvé et affiché (art. 145) | Oui, 72 h / 24 h (art. 199) | Oui (art. 146) | Arrêté conjoint (art. 148) | Oui (art. 145) | Oui (art. 107-108) | Non trouvé |
| Mali (lois 2023-040 et 041) | Non trouvé | Règlements de protection appliqués (art. 167) | Oui, voies les plus rapides (art. 185) | Oui, ministre (art. 185) | Art. 167 | Oui (art. 167) | Oui (loi 2023-041 art. 6) | Syndicats : art. 49 et 168 |
| Burkina Faso (loi 016-2024) | Non trouvé | Système de gestion SST approuvé (art. 150) | Oui, immédiatement, y compris les risques imminents (art. 151) | Oui (art. 151) | Art. 149 | Oui (art. 149) | Loi 017-2024 non lue | Non trouvé |
| Côte d'Ivoire (Code 2014, décret 2014-397) | Oui : responsable technique des travaux, 7 ans d'expérience (art. 19, 29) | Oui, avant tous travaux, approuvé (art. 138) | Oui, immédiatement (art. 139) ; rapport écrit (décret art. 149) | Oui (art. 139 ; décret art. 148) | Décret art. 145-147 | Non explicite | Priorité, sans chiffres (art. 134) | Non lu |
| Sénégal (Code 2016, loi 2022-17) | Non trouvé | Mesures préventives de l'administration (art. 108) | Oui, immédiatement, y compris inspecteur du travail et procureur (art. 108) | Mesures préventives (art. 108) | Par décret (art. 108) | — | Art. 109 abrogé ; renvoi à un décret (loi 2022-17) | Non lu |
| Maroc (loi 33-13) | Non trouvé (personnel qualifié pour les documents : art. 58) | — | — | Prescriptions de l'administration (art. 61) | Loi 22-16 non lue | — | Non trouvé | Non lu |

### 3.2 Principes communs réellement présents dans plusieurs textes lus

1. **Déclaration immédiate des accidents graves à l'administration des mines** : Ghana (r. 26), RDC (art. 209), Guinée (art. 199), Mali (art. 185), Burkina Faso (art. 151), Côte d'Ivoire (art. 139), Sénégal (art. 108). Sept textes.
2. **Interdiction de modifier les lieux d'un accident avant le constat officiel (sauf sauvetage ou danger)** : Ghana (r. 26(4)), Guinée (art. 199), Mali (art. 185). Trois textes.
3. **Pouvoir de l'administration d'agir d'office en cas de péril imminent, aux frais de l'exploitant** : Ghana (r. 2(5)), RDC (art. 210), Guinée (art. 146), Mali (art. 185), Burkina Faso (art. 151), Côte d'Ivoire (art. 139), Maroc (art. 61). Sept textes.
4. **Règles de sécurité propres au site, établies par l'exploitant, approuvées ou publiées, et portées à la connaissance du personnel** : RDC (consignes, art. 210), Guinée (art. 145), Côte d'Ivoire (art. 138), Burkina Faso (système de gestion SST, art. 150), Mali (art. 167, avec affichage des règlements à l'art. 49). Cinq textes.
5. **Les sous-traitants sont soumis aux mêmes règles HSE** : Ghana (r. 47(7), 55), Guinée (art. 145), Mali (art. 167), Burkina Faso (art. 149). Quatre textes.
6. **Régime spécial pour les explosifs, distinct du code** : Ghana (L.I. 2177), RDC (annexe XV), Guinée (art. 148), Côte d'Ivoire (décret art. 145-147), Sénégal et Burkina Faso (renvoi réglementaire), Zambie (art. 96(1)(d)).
7. **Le détail technique renvoyé à des règlements** : RDC (art. 207), Burkina Faso (art. 149), Sénégal (art. 108), Côte d'Ivoire (art. 137), Zambie (art. 96), Guinée (art. 149).
8. **Préférence nationale pour l'emploi, la formation et les achats, souvent chiffrée** : RDC (quotas), Guinée (quotas, part des PME), Ghana (plafonds d'expatriés), Mali (plafonds d'étrangers, 51 %, 35 %), Côte d'Ivoire et Sénégal (priorité, mais art. 109 sénégalais abrogé en 2022). Les chiffres diffèrent d'un pays à l'autre : ne jamais généraliser un pourcentage.
9. **Un responsable désigné, avec une qualification contrôlée par l'administration** : seulement Ghana (manager certifié, r. 33 à 36) et Côte d'Ivoire (responsable technique, art. 19 et 29) parmi les textes lus. Zambie : seulement dans la loi abrogée de 2015. **Ce n'est pas un principe commun démontré.**
10. **Non démontré** : droit de retrait et représentants SST des travailleurs. Ils ne figurent dans aucun des codes miniers lus ; ils relèvent probablement des codes du travail (non lus) et, pour l'Afrique du Sud, du MHSA (non lu).

---

## 4) Lacunes restantes

1. **Afrique du Sud, MHSA et règlements** : tout reste à vérifier (art. 2, 3, 7, 11, 22, 23, 25 et suivants ; chapitre 23 ; certificats de compétence). Il faut autoriser l'accès réseau (voir § 0).
2. **Zambie** : SI 42/2025 (date d'entrée en vigueur), SI 68/2025 (contenu local), règlements SST pris en application de l'Act 14/2024 (existence inconnue). Les anciens règlements SST zambiens n'ont pas été recherchés.
3. **RDC** : décret d'application de la loi 17/001 (18/018 ou 18/019) pour le seuil de 51 % ; éventuelle loi modificative de 2026 (signalée par la presse, non vérifiée) ; textes d'application de l'art. 207 (réglementation particulière d'hygiène et sécurité).
4. **Guinée** : JO de la loi L/2013/053/CNT (PDF scanné non lu) ; décret de promulgation.
5. **Mali** : décret 2024-0396/PT-RM. **Burkina Faso** : loi 017-2024/ALT et textes réglementaires SST. **Sénégal** : décret 2017-459 et décrets sur le contenu local. **Côte d'Ivoire** : décret 96-206 (CHSCT). **Sénégal** : décret 94-244.
6. **Maroc** : loi 22-16 (explosifs) ; textes de police des mines éventuellement encore applicables.
7. **UEMOA** : règlement 02/2023/CM/UEMOA (aucune disposition lue).
8. **Codes du travail** (droit de retrait, comités, délégués) : aucun n'a été lu.
9. **Ghana** : 6e édition de la liste d'achats locaux (2025) ; L.I. 2177 (explosifs) ; règl. 515 (code of safe working practice) à lire en détail.

---

## 5) Sources [TEXTE LU] (toutes lues le 9 décembre 2026)

1. Ghana — Minerals and Mining (Health, Safety and Technical) Regulations, 2012 (L.I. 2182), faites le 19 juin 2012 — FAOLEX https://faolex.fao.org/docs/pdf/gha168930.pdf (sans les formulaires des annexes)
2. Ghana — Minerals and Mining (Local Content and Local Participation) Regulations, 2020 (L.I. 2431), en vigueur le 22 décembre 2020 — Minerals Commission https://www.mincom.gov.gh/wp-content/uploads/2021/06/Minerals-and-Mining-Local-Content-and-Local-Participation-Regulations-2020-LI-2431.pdf (OCR)
3. Ghana — Minerals Commission, page « Regulations » (liste des L.I., dont L.I. 2177 Explosives) — https://www.mincom.gov.gh/regulations/ ; page « Local Content » — https://www.mincom.gov.gh/local-content/
4. Zambie — Minerals Regulation Commission Act, 2024 (No. 14 of 2024), 26 décembre 2024 — FAOLEX https://faolex.fao.org/docs/pdf/zam233737.pdf
5. Zambie — Mines and Minerals Development Act, 2015 (No. 11 of 2015) — FAOLEX https://faolex.fao.org/docs/pdf/zam191114.pdf
6. Zambie — Minerals Regulation Commission (Amendment) Act, 2026 (No. 40 of 2026), sanctionné le 4 juin 2026 — FAOLEX https://faolex.fao.org/docs/pdf/zam245543.pdf (OCR)
7. RDC — Loi n° 007/2002 du 11 juillet 2002 portant Code minier — FAOLEX https://faolex.fao.org/docs/pdf/cng46321.pdf
8. RDC — Loi n° 18/001 du 9 mars 2018 modifiant et complétant la loi 007/2002, JO n° spécial du 28 mars 2018 — FAOLEX https://faolex.fao.org/docs/pdf/cng197058.pdf
9. RDC — Décret n° 038/2003 du 26 mars 2003 portant Règlement minier, tel que modifié par le décret n° 18/024 du 8 juin 2018 (textes coordonnés), JO n° spécial du 12 juin 2018 — FAOLEX https://faolex.fao.org/docs/pdf/cng212783.pdf
10. RDC — Loi n° 17/001 du 8 février 2017 fixant les règles applicables à la sous-traitance dans le secteur privé, JO n° 4 du 15 février 2017 — FAOLEX https://faolex.fao.org/docs/pdf/Cng174367.pdf
11. Guinée — Loi n°2011-06 du 9 septembre 2011 portant Code minier, modifiée par la loi n°2013-53 du 8 avril 2013 (version consolidée Droit-Afrique) — FAOLEX https://faolex.fao.org/docs/pdf/gui202782.pdf
12. Mali — Loi n°2023-040 du 29 août 2023 portant Code minier — FAOLEX https://faolex.fao.org/docs/pdf/mli219801.pdf
13. Mali — Loi n°2023-041 du 29 août 2023 relative au contenu local dans le secteur minier — FAOLEX https://faolex.fao.org/docs/pdf/mli219811.pdf
14. Burkina Faso — Loi n°016-2024/ALT portant Code minier (18 juillet 2024) — FAOLEX https://faolex.fao.org/docs/pdf/Bkf232251.pdf
15. Côte d'Ivoire — Loi n° 2014-138 du 24 mars 2014 portant Code minier — FAOLEX https://faolex.fao.org/docs/pdf/ivc146577.pdf
16. Côte d'Ivoire — Décret n° 2014-397 du 25 juin 2014 (JO du 14 août 2014) — FAOLEX https://faolex.fao.org/docs/pdf/ivc146578.pdf
17. Sénégal — Loi n° 2016-32 du 8 novembre 2016 portant Code minier — FAOLEX https://faolex.fao.org/docs/pdf/Sen182180.pdf
18. Sénégal — Loi n° 2022-17 du 23 mai 2022 relative au contenu local dans le secteur minier, JO n° 7536 du 4 juin 2022 — FAOLEX https://faolex.fao.org/docs/pdf/sen216265.pdf
19. Maroc — Dahir n° 1-15-76 du 1er juillet 2015 portant promulgation de la loi n°33-13 relative aux mines — FAOLEX https://faolex.fao.org/docs/pdf/mor196094.pdf

Fiches UNEP LEAP utilisées pour retrouver les PDF : https://leap.unep.org/en/countries/{cd,gn,ci,sn,zm}/national-legislation/… (la page propre à chaque texte est citée dans la commande de vérification).

Sources secondaires citées seulement comme pistes, NON lues : Deloitte Avocats et AllAfrica (seuil de 51 % en RDC), Bowmans et AIE (Zambie), extraits de recherche sur le décret malien 2024-0396.
