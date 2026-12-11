# Contrôle qualité final — étape 11

Livre : « 360° dans les mines ». Contrôle fait le 11 décembre 2026, après l'intégration des 126 images.

## Résultat

| Élément | Résultat |
|---|---|
| PDF A4 | 244 pages, 234 renvois de page résolus |
| PDF téléphone | 707 pages, 234 renvois de page résolus |
| Images | 126 sur 126 en place ; aucun emplacement « à générer » restant |
| Phrase « À vérifier dans les procédures et consignes de votre site. » | 92 occurrences |
| Mentions « Cas fictif » | 111 occurrences |
| Kits bonus (4 kits, A4 et téléphone) | Reconstruits |
| Contrôle des sources HTML (`check-src.py`) | Tous les fichiers « ok » |

## Les 10 points en suspens de l'audit

| Point | Vérification | Décision |
|---|---|---|
| Ch. 8 : ratifications africaines de la C176 | Le Maroc n'apparaît dans aucune source trouvée comme pays ayant ratifié la C176. La base NORMLEX de l'OIT a refusé l'accès automatique. La ratification de la Guinée en 2017 et celles de l'Afrique du Sud, du Botswana, du Mozambique, de la Zambie et du Zimbabwe sont confirmées par IndustriALL. | **Maroc retiré** (ch. 8 et annexe C). La liste est donnée « parmi les pays », avec un renvoi à NORMLEX. Sources mises à jour, annexe D comprise. |
| Ch. 8 : art. 18 de la C176 dans les sources | L'article n'est pas utilisé dans le texte. | Retiré de la liste des sources. |
| Ch. 9 : loi zambienne | L'*Occupational Health and Safety Act* n° 16 de 2025 abroge la loi n° 36 de 2010 ; il est en vigueur depuis le 30 décembre 2025 et a été modifié en 2026 (ZambiaLII, Parlement zambien). | Le conditionnel « aurait été remplacée » est remplacé par le fait vérifié. Source ajoutée (ch. 9 et annexe D). |
| Ch. 9 : Mali et RDC (obligation générale de sécurité) | Le texte ne mentionne ces pays que là où les codes lus le permettent. | Aucune modification : formulation prudente déjà en place. |
| Ch. 13 : 1 % de méthane | Confirmé dans le recueil OIT de 2006 (*Safety and health in underground coalmines*), § 11.4.2 : courant coupé dès 1 % de méthane, sauf loi nationale contraire. | Conservé ; paragraphe précis ajouté à la source. |
| Ch. 17 : règlements sud-africains non utilisés | Les règl. 16.83, 16.88 et 22.4 étaient cités dans les sources sans être utilisés dans le texte. | Retirés des sources du ch. 17. |
| Fiches 30 et 32 : « certificat d'État » | Lu dans les règlements de la MHSA : règl. 16.83.1 (*certificated winding engine driver*, apprenti sous surveillance directe et sans transport de personnes) et règl. 16.88 (*onsetter's certificate*, nomination écrite par le directeur). | Le numéro de règlement et la règle exacte sont ajoutés dans les deux fiches ; sources de la fiche complétées. |
| Ch. 27 : OIT § 413 à 415 | Le texte n'utilise que les § 414 et 415. | Source corrigée en « § 414 et 415 ». |
| Fiches 50 et 56 : sécurité ou sûreté | La fiche 56 (agent de sûreté) donnait « agent de sécurité » comme autre nom, sans précision. | Précision ajoutée : c'est le nom courant, à ne pas confondre avec la fiche 50 (sécurité au travail). |
| Fiche 38 : CNP 14400 | Le texte dit déjà que ce code est un repère proche de l'agent d'expédition, et non du conducteur de chargeur. | Aucune modification. |
| Ch. 1 : années mélangées | Chaque chiffre porte son année (2024, ou 2025 pour les estimations), et la source est indiquée. | Aucune modification : le lecteur voit l'année de chaque chiffre. |
| Ch. 19 : 7,7 % de femmes | Ce chiffre a été publié par l'entreprise, qui n'est pas nommée. Le texte le présente comme « chiffre de l'entreprise, consulté en extrait ». | Conservé avec cet avertissement ; l'entreprise n'est pas identifiable. |

## Relecture visuelle

- Les 244 pages A4 ont été relues en planches.
- Aucune image n'est coupée, aucun emplacement n'est vide, et aucun titre n'est isolé en bas de page.
- Les fiches et les situations restent chacune d'un seul tenant.

## Contenu de la livraison

- `livre/dist/360-dans-les-mines-blocs-1-10-A4.pdf` : à imprimer ou à lire sur ordinateur.
- `livre/dist/360-dans-les-mines-blocs-1-10-telephone.pdf` : à lire sur téléphone.
- `livre/dist/kits/` : les 4 kits bonus, chacun en A4 et en version téléphone.
- ZIP final regroupant tout cela, remis au client.
