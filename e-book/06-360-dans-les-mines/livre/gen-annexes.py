#!/usr/bin/env python3
"""Génère les annexes A à E du livre 6 (src/e0..e4-*.html).

Usage : python3 gen-annexes.py
- A : glossaire, construit à partir des tableaux « Les mots de la page » de tous les chapitres
  (premier sens rencontré), plus les faux amis du chapitre 6.
- B : codes officiels des 60 métiers en fiche complète (codes relevés à l'étape 4 et cités dans les fiches).
- C : repères par pays (uniquement ce que le livre dit déjà, chapitres 7 à 22).
- D : sources de tous les chapitres, regroupées, avec niveau de preuve et chapitres qui les citent.
- E : index des métiers (fiches complètes et fiches courtes), pages remplies par build.mjs.
"""
import glob
import html
import os
import re
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'src')
CHAP_FILES = sorted(f for f in glob.glob(os.path.join(SRC, '*.html'))
                    if re.match(r'[0-9a-d]', os.path.basename(f)))


def txt(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()


def key(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9 ]', '', s.replace('œ', 'oe').replace('*', ''))


def chap_no(path):
    t = open(path, encoding='utf-8').read()
    m = re.search(r'<div class="kicker">Chapitre (\d+)</div>', t)
    return int(m.group(1)) if m else None


def head(letter, title, band, lead):
    return f'''<section class="chapter annexe">
  <div class="chap-band"><div class="part">Annexes</div><div class="part-name">{band}</div></div>
  <div class="chap-head"><div class="num">{letter}</div><div><div class="kicker">Annexe {letter}</div><h1>{title}</h1></div></div>
  <p class="lead">{lead}</p>
'''


# ------------------------------------------------------------------ A. Glossaire
# Doublons : on garde la forme la plus complète (« Verse (à stériles) », « Raté de tir », « Purge »,
# « Fiche de données de sécurité », « Cage / skip », « Travail à chaud »).
SKIP = {'verse', 'rate', 'purger', 'fds', 'cage', 'skip', 'point chaud'}
# Précisions ajoutées à la colonne indiquée (1 = En simple, 2 = En pro).
AJOUT = {'droit de retrait': (2, ' Prévu par la loi de certains pays seulement (chapitre 9).'),
         'roulement': (1, ' Sur un site, « roulement » veut aussi dire rotation des équipes.')}
def annexe_a():
    seen = {}
    for f in CHAP_FILES + [os.path.join(SRC, '00-ouverture.html')]:
        t = open(f, encoding='utf-8').read()
        for tb in re.findall(r'<div class="mots">(.*?)</table>', t, re.S):
            for row in re.findall(r'<tr>(.*?)</tr>', tb, re.S):
                cells = re.findall(r'<td[^>]*>(.*?)</td>', row, re.S)
                if len(cells) != 4:
                    continue
                k = key(txt(cells[0]))
                if k and k not in seen and k not in SKIP:
                    seen[k] = [c.strip() for c in cells]
    for k, (col, add) in AJOUT.items():
        seen[k][col] = seen[k][col] + add
    rows = sorted(seen.items(), key=lambda kv: kv[0])
    out = [head('A', 'Glossaire', 'Glossaire · les mots de la mine',
                f'Les {len(rows)} mots expliqués en bas de page dans le livre, rangés par ordre alphabétique. '
                'Pour chaque mot : le sens simple, le sens professionnel et le mot anglais que tu entendras sur beaucoup de sites.')]
    out.append('''  <div class="box simple"><span class="bt">En simple</span>
    <p>Un mot de chantier peut changer de sens d'un site à l'autre. <span class="cle">Si un mot n'est pas clair, demande ce qu'il veut dire sur ton site, surtout quand il s'agit d'une consigne de sécurité.</span></p>
  </div>
  <table class="data compact longue gloss">
    <tr><th style="width:19%">Mot</th><th style="width:27%">En simple</th><th>En pro</th><th style="width:17%">Anglais</th></tr>
''')
    letter = ''
    for k, c in rows:
        l = k[0].upper()
        if l != letter:
            letter = l
            out.append(f'    <tr class="lettre"><td colspan="4">{l}</td></tr>\n')
        out.append(f'    <tr><td><b>{c[0]}</b></td><td>{c[1]}</td><td>{c[2]}</td><td><i>{c[3]}</i></td></tr>\n')
    out.append('  </table>\n')
    # Faux amis repris du chapitre 6
    ch6 = open(os.path.join(SRC, '60-ch06.html'), encoding='utf-8').read()
    fa = re.search(r'<h2>Les faux amis</h2>.*?(<table class="data">.*?</table>)', ch6, re.S).group(1)
    fa = fa.replace('<table class="data">', '<table class="data compact">')
    out.append(f'''
  <h2>Les faux amis</h2>
  <p>Ces mots trompent, parce qu'ils ne veulent pas dire la même chose d'un site à l'autre ou d'une langue à l'autre (tableau repris du chapitre 6).</p>
  {fa}
  <p class="small">Sources : les tableaux « Les mots de la page » des chapitres 1 à 30 ; quand un mot y figure plusieurs fois, c'est le premier sens donné dans le livre qui est repris ici. Les sens professionnels sont des définitions de travail : le sens exact d'un mot dans une procédure est celui que donne ton site. À vérifier dans les procédures et consignes de votre site.</p>
</section>
''')
    return ''.join(out), len(rows)


# ------------------------------------------------------------------ B. Codes
# (n°, métier, CITP-08, CNP 2021, O*NET, autres repères)
CODES = [
    (1, 'Directeur de mine', '1322', '80010', '—', 'ESCO 1322.1 ; OFO 2017-132201'),
    (2, 'Chargé(e) des ressources humaines et du recrutement', '1212 ; 2423', '11200 ; 12101', '—', '—'),
    (3, "Animateur d'induction et formateur métier", '2424', '41210', '—', '—'),
    (4, 'Gestionnaire de contrats', '—', '—', '—', '—'),
    (5, 'Agent de liaison communautaire', '—', '42201', '—', '—'),
    (6, 'Géologue de mine', '—', '21102', '19-2042', 'ESCO 2114.1.6'),
    (7, 'Technicien géologue', '—', '22101', '19-4043', '—'),
    (8, 'Foreur de sondage et aide-foreur', '—', '—', '47-5023 ; aide : 47-5081', 'ESCO 8111.2 ; ROME F1401 ; OFO 2019-711301'),
    (9, 'Échantillonneur et préparateur', '—', '94104', '—', '—'),
    (10, 'Technicien de laboratoire', '3111', '22101', '—', 'Essayeur : ESCO 2146.1'),
    (11, 'Topographe et technicien topographe', '2165', '22213 (technicien)', '17-1022 ; aide : 17-3031',
     'ESCO 2165.4.2 et 3117.5 ; ROME F1107'),
    (12, 'Ingénieur des mines et planificateur', '2146', '21330', '17-2151', 'ESCO 2146.8 (planification) ; OFO 2017-214601'),
    (13, 'Ingénieur géotechnicien', '—', '—', '—', 'ESCO 2142.1.6'),
    (14, 'Foreur de production', '—', '73402', '47-5023', 'ESCO 8111.2'),
    (15, 'Boutefeu, aide-boutefeu et chef de tir', '7542', '73402 (surface) ; 83100 (fond)', '47-5032',
     'ESCO 7542.1 ; ROME F1402 ; chef de tir : ROME F1203'),
    (16, "Magasinier du dépôt d'explosifs", '—', '—', '—', '—'),
    (17, 'Manœuvre de mine et aide-mineur', '9311', '85110', '—', 'ESCO 9311.1 ; ROME F1401'),
    (18, "Conducteur d'engins de surface", '8342', '73400', '47-5022', 'ESCO 8342.10 ; ROME F1302'),
    (19, 'Mineur souterrain', '8111', '83100', '—', 'ESCO 8111.5'),
    (20, 'Conducteur de chargeuse souterraine (LHD)', '—', '83100', '47-5044', 'ESCO 8111.4'),
    (21, 'Conducteur de jumbo', '—', '83100', '—', 'ROME F1302'),
    (22, 'Boulonneur et purgeur', '—', '83100', '47-5043 (boulonneur)', '—'),
    (23, "Chef d'équipe (porion)", '—', '82020', '47-1011', 'ROME F1203'),
    (24, 'Chef de poste', '3121', '82020', '—', 'ESCO 3121.1.1 ; OFO 2019-312101'),
    (25, 'Surintendant des opérations minières', '—', '80010', '—', '—'),
    (26, 'Conducteur de tombereau', '—', '73400', '—', 'ROME F1302'),
    (27, 'Dispatcheur', '—', '14404', '43-5032', 'ESCO 8131.11'),
    (28, 'Signaleur', '—', '—', '—', '—'),
    (29, 'Agent de ravitaillement en carburant', '—', '—', '—', '—'),
    (30, "Machiniste d'extraction", '—', '—', '—', '—'),
    (31, 'Agent de ventilation', '—', '84100', '—', '—'),
    (32, 'Encageur', '—', '—', '—', '—'),
    (33, 'Opérateur de concassage et de criblage', '—', '94100', '51-9021', 'ESCO 8112.1'),
    (34, "Opérateur d'usine de traitement", '8112', '94100', '—', 'ESCO 8112.2'),
    (35, 'Opérateur de salle de contrôle', '—', '93100', '—', '—'),
    (36, 'Préparateur de réactifs', '—', '—', '—', '—'),
    (37, 'Métallurgiste', '2146', '—', '—', 'ESCO 2146.5'),
    (38, 'Opérateur de chargement', '—', '14400 (repère proche : expéditeur)', '—', '—'),
    (39, 'Conducteur de train minier', '—', '—', '—', '—'),
    (40, "Mécanicien d'engins", '—', '72401', '—', 'ESCO 7233.11 ; ROME I1616 ; OFO 2019-653306'),
    (41, 'Mécanicien de maintenance industrielle', '7233', '72400', '—', 'OFO 2019-671202'),
    (42, 'Électricien de mine', '—', '—', '—', 'ESCO 7412.9'),
    (43, 'Soudeur-chaudronnier', '—', '—', '—', 'OFO 2017-651302'),
    (44, 'Gréeur-élingueur', '—', '—', '—', 'OFO 2017-651501'),
    (45, 'Pneumaticien', '—', '—', '—', '—'),
    (46, 'Planificateur de maintenance', '—', '—', '—', '—'),
    (47, 'Électricien haute tension', '—', '—', '—', '—'),
    (48, "Technicien d'exhaure", '—', '—', '—', 'ESCO 8111.1'),
    (49, 'Responsable / surintendant HSE', '2263', '22232', '—', 'ESCO 2263.4'),
    (50, 'Agent de sécurité minière (officier HSE)', '3257', '—', '—', 'ESCO 3117.4 ; OFO 2019-226302'),
    (51, "Technicien d'hygiène industrielle", '—', '—', '19-5012', '—'),
    (52, 'Infirmier(ère) de site', '2221 ; 3221', '31301', '—', 'ROME J1512'),
    (53, 'Ambulancier / secouriste de site', '—', '—', '—', '—'),
    (54, "Équipier d'intervention d'urgence (ERT)", '—', '—', '—', '—'),
    (55, 'Sauveteur minier', '—', '—', '—', 'ESCO 5411.1.3'),
    (56, 'Agent de sûreté', '5414', '64410', '—', 'ROME K2503'),
    (57, "Opérateur de parc à résidus et d'épaississeur", '—', '94100', '—', '—'),
    (58, 'Technicien de surveillance environnementale', '—', '—', '—', 'Repères du niveau cadre (spécialiste ou responsable environnement) : CITP 2133 ; ESCO 2143.1.1 ; ROME A1312'),
    (59, 'Magasinier', '4321', '14401', '—', 'ROME N1110'),
    (60, 'Agent de camp et des services hôteliers', '9112', '—', '—', '—'),
]

AUTRES_CODES = [
    ('Instructeur de sauvetage minier', 'ch. 22', 'CNP 41210 (appellation)'),
    ('Lampiste, opérateur de convoyeur (fond)', 'ch. 25', 'CNP 84100'),
    ('Peseur (opérateur de pont-bascule)', 'ch. 26', 'CITP 4321 ; CNP 85110 ; O*NET 43-5111'),
    ("Agent d'expédition et de documents", 'ch. 26', 'CNP 14400 ; ROME N1308'),
    ("Manœuvre d'usine", 'ch. 26', 'CNP 95100'),
    ("Électricien d'engins", 'ch. 27', 'CITP 7412 ; OFO 2019-671208'),
    ('Tourneur-usineur', 'ch. 27', 'CITP 7223'),
    ('Grutier', 'ch. 27', 'CITP 8343'),
    ('Opérateur de centrale électrique', 'ch. 27', 'CITP 3131 ; CNP 92100 ; O*NET 51-8013'),
    ('Opérateur de station de traitement des eaux', 'ch. 27', 'CITP 3132 ; CNP 92101 ; ROME K2322'),
    ('Hygiéniste industriel', 'ch. 28', 'CITP 2263 ; O*NET 19-5011'),
    ('Médecin du travail / médecin de site', 'ch. 28', 'CITP 2211-2212 ; CNP 31100 ; ROME J1101'),
    ('Manœuvre aux résidus', 'ch. 29', 'CNP 95100 (appellation)'),
    ('Acheteur', 'ch. 29', 'CITP 3323 ; CNP 12102'),
    ('Cuisinier / aide-cuisinier', 'ch. 29', 'CITP 5120'),
    ('Conducteur de bus ou de véhicule de personnel', 'ch. 25', 'CITP 8331'),
    ('Mineur de fonçage et de creusement', 'ch. 29', 'CNP 83100 ; ROME F1401 (appellation « fonceur de puits »)'),
]


def annexe_b():
    out = [head('B', 'Les codes officiels des métiers', 'Codes officiels des métiers',
                'Les classifications officielles donnent à chaque métier un code et une description. '
                'Elles aident à lire une offre, à comparer deux pays ou à décrire ton expérience dans un CV.')]
    out.append('''  <div class="box simple"><span class="bt">En simple</span>
    <p>Un code ne donne aucun droit : il ne remplace ni un diplôme, ni un certificat, ni une autorisation. <span class="cle">Ces classifications décrivent des métiers ; elles ne fixent pas de règles africaines.</span> Un tiret (—) veut dire que nous n'avons pas relevé de code sûr pour ce métier.</p>
  </div>
  <table class="data compact">
    <tr><th>Sigle</th><th>Classification</th><th>Qui la publie</th></tr>
    <tr><td><b>CITP-08</b></td><td>Classification internationale type des professions</td><td>Organisation internationale du Travail (OIT)</td></tr>
    <tr><td><b>CNP 2021</b></td><td>Classification nationale des professions</td><td>Canada (Emploi et Développement social Canada)</td></tr>
    <tr><td><b>O*NET</b></td><td>Base des métiers des États-Unis (codes SOC)</td><td>Département du Travail des États-Unis</td></tr>
    <tr><td><b>ESCO</b></td><td>Classification européenne des aptitudes, compétences et professions</td><td>Commission européenne</td></tr>
    <tr><td><b>ROME</b></td><td>Répertoire opérationnel des métiers et des emplois</td><td>France Travail (France)</td></tr>
    <tr><td><b>OFO</b></td><td>Organising Framework for Occupations</td><td>Afrique du Sud (liste utilisée par la MQA, organisme des qualifications minières)</td></tr>
  </table>

  <h2>Les 60 métiers en fiche complète</h2>
  <table class="data compact longue codes">
    <tr><th style="width:5%">Fiche</th><th style="width:27%">Métier</th><th style="width:11%">CITP-08</th><th style="width:15%">CNP 2021</th><th style="width:14%">O*NET</th><th>Autres repères</th></tr>
''')
    for n, m, citp, cnp, onet, autres in CODES:
        out.append(f'    <tr><td><b>{n}</b></td><td>{m}</td><td>{citp}</td><td>{cnp}</td><td>{onet}</td><td>{autres}</td></tr>\n')
    out.append('''  </table>
  <p class="small">Tableau B.1 — Un même code peut couvrir plusieurs métiers : la CNP 83100 regroupe par exemple les mineurs, les conducteurs de LHD et de jumbo et les boulonneurs.</p>

  <h2>Quelques métiers en fiche courte</h2>
  <table class="data compact longue">
    <tr><th style="width:42%">Métier</th><th style="width:10%">Où</th><th>Codes</th></tr>
''')
    for m, ch, c in AUTRES_CODES:
        out.append(f'    <tr><td>{m}</td><td>{ch}</td><td>{c}</td></tr>\n')
    out.append('''  </table>
  <div class="box verif"><span class="bt">À vérifier</span>
    <p>Les classifications sont mises à jour régulièrement : un code peut changer de numéro ou d'intitulé. Avant de citer un code dans un dossier officiel, vérifie-le sur le site de l'organisme qui la publie. Dans ton pays, une classification nationale des métiers peut aussi exister : demande-la au service public de l'emploi.</p>
  </div>
  <p class="small">Sources : OIT, CITP-08 (intitulés français officiels) ; Emploi et Développement social Canada, CNP 2021 ; O*NET OnLine ; ESCO ; France Travail, ROME ; Afrique du Sud, OFO (listes 2017 et 2019). Codes relevés en 2026 dans les classifications officielles ; une partie d'entre eux est citée dans les fiches des chapitres 22 à 29.</p>
</section>
''')
    return ''.join(out)


# ------------------------------------------------------------------ C. Pays
PAYS = [
    ('Afrique du Sud', [
        ('Textes cités', 'Mine Health and Safety Act 29 of 1996 (MHSA), modifiée par l\'Act 74 of 2008 ; règlements de la MHSA (livret du Mine Health and Safety Council, 2018).'),
        ('Personnes désignées', "Le manager est nommé par l'employeur (MHSA, art. 3(1)(a)). Au-delà de 50 personnes au fond en même temps : une personne titulaire d'un certificat de directeur de mine, nommée par écrit. Le shift boss est nommé (pas de « certificat de shift boss ») et doit avoir un certificat permanent de boutefeu (règl. 2.15)."),
        ('Certificats et autorisations', "Boutefeu : nomination écrite et certificat de tir pour la classe de mine (règl. 4.4, 22.4). Machiniste d'extraction et encageur : certificats d'État (règl. 16.83, 16.88). Engins mobiles : formation, évaluation, autorisation écrite et licence interne de l'employeur (règl. 8.10.23). Personne compétente pour les travaux électriques : qualification d'électricien ou de millwright, ou compétence reconnue par la MQA, et 2 ans d'expérience (règl. 22.16.3-22.16.4). Géomètre : certificat d'État pour les mines souterraines ou utilisant les explosifs (règl. 17.1). Premiers secours : au plus tous les 3 ans (règl. 24.7). Sauveteur : licence, moins de 46 ans, tests réguliers (règl. 16.5)."),
        ('Droit de quitter un danger', 'Explicite (MHSA, art. 23).'),
        ('Représentation', 'Représentants en santé-sécurité dès 20 salariés ; comité dès 100 (MHSA, art. 25 et suivants).'),
        ('Accidents', "Enquête commencée dans les 10 jours, avec le représentant en santé-sécurité ; rapport à l'inspecteur principal et au comité sous 30 jours (MHSA, art. 11(5))."),
        ('Autres repères', 'Mesures d\'hygiène obligatoires à partir de 82 dB(A) sur 8 heures et au-delà de 25 °C humide ou 32 °C sec (règl. 9.2). Convention 176 de l\'OIT ratifiée.'),
        ('Chapitres', '3, 4, 5, 7, 9, 13, 14, 15, 17, 20, 22 à 28'),
    ]),
    ('Ghana', [
        ('Textes cités', 'Labour Act, 2003 (Act 651) ; Minerals and Mining (Health, Safety and Technical) Regulations, 2012 (L.I. 2182) ; Minerals and Mining (Explosives) Regulations, 2012 (L.I. 2177) ; L.I. 2431 (2020).'),
        ('Autorité', "Chief Inspector of Mines (inspection des mines) ; conditions d'accès aux certificats de l'encadrement publiées par la Minerals Commission (chapitre 20). Un inspecteur peut ordonner par écrit l'arrêt et le retrait des personnes (L.I. 2182, règl. 2(5))."),
        ('Personnes désignées', "Manager certifié, approuvé par le Chief Inspector avant le début des travaux et présent en permanence (règl. 33-34). Underground manager, mine superintendent, mine captain, shift boss et foreman : certificats de compétence (règl. 36-37, 45). Le manager reste personnellement responsable, même pour le personnel des sous-traitants (règl. 55). Ingénieur électricien compétent nommé par écrit (règl. 352)."),
        ('Certificats et autorisations', "Boutefeu : certificat de 5 ans au plus (L.I. 2177, règl. 21). Magasinier d'explosifs : certificat (L.I. 2177, règl. 143). Machiniste d'extraction : certificat et visite médicale au moins tous les 6 mois (L.I. 2182, règl. 450-451). Signaleurs du puits nommés par écrit après examen (règl. 447). Plans souterrains : géomètre certifié (règl. 57). Parc à résidus : ingénieur qualifié approuvé et audit annuel indépendant (règl. 269, 272). Secouriste cyanure : certificat de 12 mois (règl. 222). Brigades de sauvetage : au moins 5 personnes, 12 exercices par an dont 6 au fond (règl. 548)."),
        ('Âges', "Pas de « young person » (18 à moins de 21 ans) dans une mine souterraine (Labour Act, s. 58 et 175) ; aucune personne de moins de 21 ans là où des explosifs sont stockés ou utilisés (L.I. 2177, règl. 51)."),
        ('Droit de quitter un danger', 'Explicite et sans sanction : prévenir tout de suite son chef direct et se retirer (Labour Act, s. 119).'),
        ('Représentation', 'Aucun comité prévu par le Labour Act.'),
        ('Santé', "Labour Act : visite médicale prévue pour les jeunes travailleurs (s. 59) ; EPI fournis « at no cost to the worker » (s. 118). Mines : aptitude évaluée avant le travail, examen payé par le manager (L.I. 2182, règl. 512)."),
        ('Durée du travail', "8 h par jour et 40 h par semaine ; pour les postes, moyenne sur 4 semaines au plus ; au fond, le temps compte dès l'entrée dans la cage (Labour Act, s. 33, 36, 39)."),
        ('Accidents', "Délai de 7 jours selon le Labour Act ; délais miniers plus courts dans le L.I. 2182 ; ne pas modifier les lieux d'un accident grave, sauf pour sauver ou écarter un danger (règl. 26(4))."),
        ('Chapitres', '3, 4, 6, 7, 8, 9, 10, 13, 15, 17 à 20, 22 à 30'),
    ]),
    ('Guinée', [
        ('Textes cités', 'Code minier (loi n° 2011-06 du 9 septembre 2011, modifiée par la loi n° 2013-53 du 8 avril 2013, version consolidée) ; Code du travail (loi L/2014/072/CNT du 10 janvier 2014).'),
        ('Règles de sécurité', "Normes d'hygiène et de sécurité « les plus avancées » ; règlement d'hygiène et de sécurité de l'exploitant approuvé par l'administration des mines, affiché, et opposable aux sous-traitants (Code minier, art. 145)."),
        ('Âges', "Aucune personne de moins de 18 ans sous terre, au front de taille à ciel ouvert, aux machines de levage, aux treuils qui transportent des personnes, ni au dynamitage (Code minier, art. 147)."),
        ('Droit de quitter un danger', "Non trouvé dans le Code du travail lu ; l'inspecteur peut faire arrêter le travail. La Guinée a ratifié la Convention 176 de l'OIT (droit « de s'écarter » d'un danger sérieux)."),
        ('Représentation', 'Comité dès 25 salariés (Code du travail, art. 231.2).'),
        ('Santé', "Visite médicale avant la fin de l'essai, puis annuelle (art. 232.1)."),
        ('Durée du travail', '40 h ; au plus 10 h par jour et 48 h par semaine, sauf équivalence ou modulation (art. 221.1-221.7). Travail de nuit des femmes en principe interdit dans les mines et carrières, avec des exceptions (art. 136.1).'),
        ('Accidents', "Déclaration sous 48 heures (Code du travail) ; lieux d'un accident grave préservés (Code minier, art. 199)."),
        ('Emploi et formation', "Emplois non qualifiés : 100 % de Guinéens, sous-traitants compris (art. 108) ; part minimale de PME guinéennes (art. 107) ; plan de formation soumis à l'ONFPP, stages de 6 mois (art. 109)."),
        ('Fermeture', 'Annonce 12 mois avant, plan de fermeture 6 mois avant, compte de réhabilitation (art. 131 et 144).'),
        ('Chapitres', '2, 4, 8, 9, 10, 15, 16, 17, 18, 19, 22'),
    ]),
    ('RDC', [
        ('Textes cités', "Code du travail (loi 015/2002 du 16 octobre 2002, modifiée par la loi 16/010 du 15 juillet 2016) ; Règlement minier (décret 038/2003, modifié par le décret 18/024 du 8 juin 2018) ; loi 17/001 du 8 février 2017 (sous-traitance)."),
        ('Certificats et autorisations', 'Tir réservé à des boutefeux « compétents et certifiés » (Règlement minier, annexe VIII, art. 92). Radioprotection obligatoire pour tout opérateur minier (art. 404 bis).'),
        ('Droit de quitter un danger', "Non trouvé dans le Code du travail lu ; l'inspecteur peut faire arrêter le travail."),
        ('Représentation', 'Comité dans toute entreprise (Code du travail, art. 167).'),
        ('Santé', 'Aptitude constatée avant le contrat (art. 38).'),
        ('Durée du travail', "45 h par semaine, 8 h par jour (art. 119, 2016). Interdiction du travail de nuit des femmes levée en 2016."),
        ('Emploi et environnement', "Quotas minimaux de Congolais par catégorie (Règlement minier, art. 405 quinquies). Eaux acides : fossés de dérivation et de captage (annexe, art. 7)."),
        ('Chapitres', '2, 3, 4, 5, 9, 14, 16, 17, 18, 19'),
    ]),
    ("Côte d'Ivoire", [
        ('Textes cités', "Code minier (loi n° 2014-138 du 24 mars 2014) ; Code du travail (loi 2015-532 du 20 juillet 2015, modifié en 2021 : modification non lue)."),
        ('Personnes désignées', "Responsable technique des travaux ayant au moins 7 ans d'expérience ; tout changement est soumis à l'administration des mines (Code minier, art. 19 et 29). La sous-traitance reste sous la responsabilité du titulaire (art. 131)."),
        ('Droit de quitter un danger', 'Explicite, sans sanction, avec registre (Code du travail, art. 41.4-41.5).'),
        ('Représentation', 'Comité au-delà de 50 salariés (art. 42.1).'),
        ('Santé', "Visite d'embauche et périodique (art. 43.2)."),
        ('Durée du travail', '40 h (art. 21.2).'),
        ('Chapitres', '7, 9, 18, 19, 20, 22'),
    ]),
    ('Mali', [
        ('Textes cités', 'Code du travail (loi 92-020 du 23 septembre 1992) ; Code minier (art. 167 et 185) ; loi 2023-041 du 29 août 2023 relative au contenu local dans le secteur minier.'),
        ('Règles de sécurité', "Les sous-traitants sont soumis aux règles d'hygiène et de sécurité (Code minier, art. 167)."),
        ('Droit de quitter un danger', "Non trouvé dans le Code du travail lu ; l'inspecteur peut faire arrêter le travail."),
        ('Représentation', "Comité dès 50 salariés dans l'industrie (L.280)."),
        ('Santé', 'Service médical obligatoire (L.177).'),
        ('Durée du travail', "40 h. Le code de 1992 interdit le travail de nuit des femmes dans l'industrie (L.186)."),
        ('Accidents', "Déclaration sous 48 heures ; lieux d'un accident grave préservés (Code minier, art. 185)."),
        ('Emploi et formation', 'Programme de recrutement et de formation des Maliens soumis à la structure chargée du contenu local (loi 2023-041, art. 6).'),
        ('Chapitres', '9, 10, 15, 17, 19, 22'),
    ]),
    ('Burkina Faso', [
        ('Textes cités', 'Code du travail (loi 028-2008/AN) ; Code minier (art. 149).'),
        ('Règles de sécurité', "Les sous-traitants sont soumis aux règles d'hygiène et de sécurité (Code minier, art. 149). L'employeur fournit les équipements de protection (Code du travail, art. 238)."),
        ('Droit de quitter un danger', "Implicite : le travailleur signale le danger, et l'employeur ne peut pas le maintenir à son poste tant que le péril persiste (art. 247)."),
        ('Représentation', 'Comité dès 30 salariés (art. 249).'),
        ('Santé', "Visites d'embauche, périodiques, de reprise et de fin de contrat ; dépistage du VIH interdit (art. 261)."),
        ('Durée du travail', '40 h (art. 137).'),
        ('Accidents', 'Déclaration sous 2 jours ouvrables.'),
        ('Chapitres', '9, 10, 14, 15, 18, 19'),
    ]),
    ('Sénégal', [
        ('Textes cités', 'Code du travail (loi 97-17 du 1er décembre 1997) ; décret 2006-1257 sur les risques chimiques.'),
        ('Personnes désignées', "L'employeur désigne une personne compétente pour évaluer les risques chimiques et mettre en œuvre la prévention (décret 2006-1257, art. 5)."),
        ('Droit de quitter un danger', 'Implicite (Code du travail, L.183).'),
        ('Représentation', 'Comité obligatoire, modalités fixées par décret (L.185).'),
        ('Santé', "Visites d'embauche et périodiques, gratuites (L.176) ; équipements de protection fournis par l'employeur (L.172)."),
        ('Durée du travail', '40 h.'),
        ('Chapitres', '9, 18, 19, 23'),
    ]),
    ('Namibie', [
        ('Textes cités', 'Radiation Protection and Waste Disposal Regulations, GN 221 de 2011.'),
        ('Personnes désignées', 'Le titulaire de la licence doit donner au responsable de la radioprotection le pouvoir d\'arrêter immédiatement un travail dangereux du point de vue des rayonnements (règl. 17).'),
        ('Chapitres', '5, 7, 14, 28'),
    ]),
    ('Zambie', [
        ('Textes cités', 'Employment Code Act 2019.'),
        ('Durée du travail', "8 h par jour ; jusqu'à 48 h par semaine par accord (s. 74-75)."),
        ('Santé', "Les informations médicales de l'examen d'embauche sont confidentielles ; les divulguer sans le consentement du travailleur est une infraction (s. 17(3)-(5))."),
        ('Chapitres', '1, 10, 18, 19, 22'),
    ]),
]


def annexe_c():
    out = [head('C', 'Repères par pays', 'Repères par pays',
                "Ce que le livre dit, pays par pays, des textes de loi que nous avons lus. "
                "Rien de plus : cette annexe rassemble des informations déjà données dans les chapitres, avec leurs références.")]
    out.append('''  <div class="danger"><div class="dh">Avant de lire</div>
    <p>Ces repères viennent des textes lus pendant la rédaction (2026). <b>« Non trouvé » veut dire absent du texte lu, pas forcément absent du droit du pays</b> : un décret, un arrêté, la loi minière ou une convention collective peuvent le prévoir. Les lois changent : vérifie toujours le texte en vigueur auprès de l'administration des mines ou de l'inspection du travail de ton pays.</p>
  </div>

  <h2>Ce qui est commun aux textes lus</h2>
  <ul>
    <li>L'employeur a une obligation générale de sécurité et fournit les équipements de protection ; le travailleur respecte les consignes et porte ses protections (chapitre 9).</li>
    <li>Le repos hebdomadaire est d'au moins 24 heures dans tous les codes du travail lus.</li>
    <li>Plusieurs codes miniers demandent de déclarer immédiatement les accidents graves à l'administration des mines et des règles de sécurité propres au site, portées à la connaissance du personnel (chapitre 8).</li>
    <li>La Convention 176 de l'OIT était ratifiée en 2018 par sept pays africains : Afrique du Sud, Botswana, Guinée, Maroc, Mozambique, Zambie et Zimbabwe (liste à jour : base NORMLEX de l'OIT).</li>
  </ul>
  <p class="small">Les codes miniers et règlements du Maroc et d'autres pays ont été consultés, mais ce livre n'en tire pas de règle précise : ils ne figurent donc pas dans les fiches ci-dessous.</p>
''')
    for nom, rows in PAYS:
        out.append(f'  <div class="pays-fiche"><h2>{nom}</h2>\n  <table class="data compact">\n')
        for k, v in rows:
            out.append(f'    <tr><td style="width:24%"><b>{k}</b></td><td>{v}</td></tr>\n')
        out.append('  </table></div>\n')
    out.append('''  <div class="box verif"><span class="bt">À vérifier dans ton pays</span>
    <p class="must">À vérifier dans les procédures et consignes de votre site.</p>
    <p>Et pour la loi : le nom et la date du code minier, du code du travail et de leurs décrets ; qui doit être certifié ou nommé ; le droit de retrait ; le comité de sécurité ; le délai de déclaration des accidents. Le kit 3 propose un tableau à remplir.</p>
  </div>
  <p class="small">Sources : les textes cités dans chaque fiche pays et dans les chapitres indiqués ; liste complète en annexe D.</p>
</section>
''')
    return ''.join(out)


# ------------------------------------------------------------------ D. Sources
# (groupe, libellé, portée, niveau, motif de recherche dans les listes de sources des chapitres)
NIV = {'T': 'Texte officiel lu', 'N': 'Norme ou guide volontaire lu', 'D': 'Donnée publique officielle',
       'E': "Chiffre publié par l'entreprise", 'A': "Chiffre publié par l'association professionnelle", 'R': 'Référence (classification, dictionnaire)',
       'P': 'Presse ou source promotionnelle', 'X': 'Échantillon de documents publics'}
SOURCES = [
    ('Textes internationaux', [
        ("OIT, Convention n° 176 sur la sécurité et la santé dans les mines, 1995", 'Pays qui l\'ont ratifiée', 'T', r'Convention n° 176|C176'),
        ("OIT, note technique de 2018 sur la Convention n° 176 (ratifications africaines) ; communiqué OIT de juin 2026", 'International', 'D', r'note technique'),
        ("OIT, Convention n° 155 sur la sécurité et la santé des travailleurs, 1981", 'Pays qui l\'ont ratifiée', 'T', r'Convention n° 155'),
        ("OIT, Recommandation n° 183, 1995", 'International', 'N', r'Recommandation n° 183'),
        ("OIT, recueil de directives pratiques « Sécurité et santé dans les mines à ciel ouvert », 2018", 'International (non obligatoire)', 'N', r'ciel ouvert|recueil 2018'),
        ("OIT, recueil de directives pratiques « Safety and health in underground coalmines », adopté en 2006", 'International (non obligatoire)', 'N', r'charbon souterraines|underground coalmines'),
        ("SFI (Groupe Banque mondiale), Directives environnementales, sanitaires et sécuritaires pour l'exploitation minière, 10 décembre 2007 ; Directives EHS générales, 2007", 'Volontaire (financement)', 'N', r'SFI'),
        ("ICMM, Health and Safety Critical Control Management, 2015 ; Critical Control Management: Good Practice Guide, 2026", 'Volontaire (membres ICMM)', 'N', r'Critical Control'),
        ("ICMM, pages sur la performance sécurité des membres (2024, 2025) ; rapport Benchmarking 2025", 'Membres ICMM', 'A', r'Benchmarking|performance sécurité'),
        ("ICMM, PNUE, PRI, Global Industry Standard on Tailings Management (GISTM), août 2020", 'Volontaire', 'N', r'GISTM|Tailings Management'),
        ("International Cyanide Management Institute, Code international de gestion du cyanure", 'Volontaire (mines d\'or et d\'argent signataires)', 'N', r'cyanure|Cyanide'),
        ("Principes volontaires sur la sécurité et les droits de l'homme, 2000", 'Volontaire', 'N', r'Principes volontaires'),
    ]),
    ('Lois et règlements nationaux', [
        ("Afrique du Sud, Mine Health and Safety Act 29 of 1996 (modifiée par l'Act 74 of 2008)", 'Afrique du Sud', 'T', r'Mine Health and Safety Act|MHSA 29'),
        ("Afrique du Sud, règlements de la MHSA (livret du Mine Health and Safety Council, 2018 ; GN 86 de 2008)", 'Afrique du Sud', 'T', r'livret|règlements, règl\. 16\.5'),
        ("Afrique du Sud, liste des certificats de compétence du ministère des Ressources minérales", 'Afrique du Sud', 'D', r'certificats de compétence du ministère'),
        ("Ghana, Minerals and Mining (Health, Safety and Technical) Regulations, 2012 (L.I. 2182)", 'Ghana', 'T', r'L\.I\. 2182'),
        ("Ghana, Minerals and Mining (Explosives) Regulations, 2012 (L.I. 2177)", 'Ghana', 'T', r'L\.I\. 2177'),
        ("Ghana, L.I. 2431 (2020)", 'Ghana', 'T', r'L\.I\. 2431'),
        ("Ghana, Labour Act, 2003 (Act 651)", 'Ghana', 'T', r'Labour Act'),
        ("Ghana, Minerals Commission, page « Mining Competency Exams » (modifiée le 29 juillet 2021)", 'Ghana', 'D', r'Mining Competency Exams'),
        ("Guinée, Code minier (loi n° 2011-06, modifiée par la loi n° 2013-53, version consolidée)", 'Guinée', 'T', r'Guinée, Code minier|Guinée, loi n° 2011-06|Guinée art\. 145|Guinée art\. 199|Code minier \(loi n° 2011-06'),
        ("Guinée, Code du travail (loi L/2014/072/CNT du 10 janvier 2014)", 'Guinée', 'T', r'L/2014/072|Codes du travail : Guinée'),
        ("RDC, Règlement minier (décret 038/2003, modifié par le décret 18/024 du 8 juin 2018)", 'RDC', 'T', r'Règlement minier'),
        ("RDC, loi 17/001 du 8 février 2017 (sous-traitance)", 'RDC', 'T', r'17/001'),
        ("RDC, Code du travail (loi 015/2002, modifiée par la loi 16/010 de 2016)", 'RDC', 'T', r'015/2002|RDC, Code du travail|RDC \(2002'),
        ("Côte d'Ivoire, Code minier (loi n° 2014-138 du 24 mars 2014)", "Côte d'Ivoire", 'T', r"Côte d'Ivoire, Code minier"),
        ("Côte d'Ivoire, Code du travail (loi 2015-532 du 20 juillet 2015)", "Côte d'Ivoire", 'T', r"2015-532|Côte d'Ivoire, Code du travail"),
        ("Mali, Code minier (art. 167 et 185)", 'Mali', 'T', r'Mali, Code minier|codes miniers du Mali'),
        ("Mali, loi 2023-041 du 29 août 2023 relative au contenu local dans le secteur minier", 'Mali', 'T', r'2023-041'),
        ("Mali, Code du travail (loi 92-020 du 23 septembre 1992)", 'Mali', 'T', r'92-020|Codes du travail : Guinée \(2014\), Mali'),
        ("Burkina Faso, Code minier (art. 149)", 'Burkina Faso', 'T', r'Burkina Faso \(art\. 149\)'),
        ("Burkina Faso, Code du travail (loi 028-2008/AN)", 'Burkina Faso', 'T', r'028-2008|Burkina Faso, Code du travail|Burkina Faso \(2008\)'),
        ("Sénégal, Code du travail (loi 97-17 du 1er décembre 1997)", 'Sénégal', 'T', r'97-17|Sénégal, Code du travail'),
        ("Sénégal, décret 2006-1257 (risques chimiques)", 'Sénégal', 'T', r'2006-1257'),
        ("Namibie, Radiation Protection and Waste Disposal Regulations, GN 221 de 2011", 'Namibie', 'T', r'GN 221'),
        ("Zambie, Employment Code Act 2019", 'Zambie', 'T', r'Employment Code'),
        ("Codes et règlements miniers consultés : Ghana, RDC, Guinée, Mali, Burkina Faso, Côte d'Ivoire, Sénégal, Maroc", 'Plusieurs pays', 'T', r'Codes et règlements miniers lus'),
    ]),
    ('Statistiques et rapports publics', [
        ("USGS, Mineral Commodity Summaries 2026 (version 1.3, mai 2026)", 'Monde', 'D', r'Mineral Commodity Summaries'),
        ("USGS, Minerals Yearbook 2024, vol. III (et éditions antérieures citées : Mauritanie 2016, Gabon 2020-21)", 'Pays africains', 'D', r'Minerals Yearbook'),
        ("ITIE Guinée (rapport 2023) ; ITIE RDC (rapport 2022) ; ZEITI Zambie (rapports 2023 et 2024)", 'Guinée, RDC, Zambie', 'D', r'ITIE|ZEITI'),
        ("Mine Health and Safety Council (Afrique du Sud), rapport annuel 2024/25", 'Afrique du Sud', 'D', r'MHSC, rapport|Mine Health and Safety Council, rapport|Mine Health and Safety Council \(Afrique du Sud\)'),
        ("Banque mondiale, page de la Southern Africa TB in the Mining Sector Initiative", 'Afrique australe', 'D', r'TB in the Mining'),
        ("Rapports publics d'entreprises minières (sans les nommer) : rapport annuel et rapport de durabilité 2024 d'une mine d'or d'Afrique de l'Ouest ; rapports techniques NI 43-101 de 2019 (Burkina Faso) et de 2021 (Côte d'Ivoire)", 'Sites précis', 'E', r'Rapports publics d.entreprises|Rapport de durabilité 2024'),
    ]),
    ('Classifications des métiers', [
        ("OIT, Classification internationale type des professions (CITP-08)", 'International', 'R', r'CITP'),
        ("Emploi et Développement social Canada, Classification nationale des professions (CNP) 2021", 'Canada', 'R', r'CNP'),
        ("O*NET OnLine (Département du Travail des États-Unis)", 'États-Unis', 'R', r'O\*NET'),
        ("France Travail, Répertoire opérationnel des métiers et des emplois (ROME)", 'France', 'R', r'ROME'),
        ("Commission européenne, ESCO", 'Union européenne', 'R', r'ESCO'),
        ("Afrique du Sud, Organising Framework for Occupations (OFO), liste de la MQA", 'Afrique du Sud', 'R', r'OFO'),
    ]),
    ('Terminologie et prévention', [
        ("Office québécois de la langue française, Grand dictionnaire terminologique", 'Langue française', 'R', r'Grand dictionnaire'),
        ("INRS (France), « Espaces confinés » (2025) ; « Silice cristalline : ce qu'il faut retenir » (2022)", 'France (repère technique)', 'R', r'INRS'),
    ]),
    ('Presse, offres d\'emploi et autres documents publics', [
        ("Offres d'emploi minières publiées en Afrique (2023-2026), citées sans nommer les entreprises", 'Afrique de l\'Ouest surtout', 'X', r"[Oo]ffres d.emploi"),
        ("Guineenews, entretien avec un conducteur guinéen du Transguinéen ; AllAfrica, communiqué sur une académie de formation, 13 octobre 2026", 'Guinée', 'P', r'Guineenews'),
        ("AllAfrica, contenu de partenariat, 21 novembre 2023 (source promotionnelle, citée comme telle)", 'Guinée', 'P', r'contenu de partenariat'),
    ]),
]


def annexe_d():
    lists = {}
    for f in CHAP_FILES:
        n = chap_no(f)
        if n is None:
            continue
        t = open(f, encoding='utf-8').read()
        m = re.search(r'<div class="sources">(.*?)</div>', t, re.S)
        if m:
            lists[n] = [txt(li) for li in re.findall(r'<li>(.*?)</li>', m.group(1), re.S)]
    out = [head('D', 'Sources', 'Sources du livre',
                "Toutes les sources citées à la fin des chapitres, regroupées et numérotées. "
                "Pour chacune : ce qu'elle couvre, son niveau de preuve et les chapitres qui s'en servent.")]
    out.append('''  <div class="box simple"><span class="bt">En simple</span>
    <p>Une loi lue dans son texte officiel pèse plus lourd qu'un chiffre publié par une entreprise, et beaucoup plus qu'un article de presse. <span class="cle">Devant une information, demande toujours : qui l'a écrite, quand, et pour quel pays ?</span></p>
  </div>
  <table class="data compact">
    <tr><th style="width:32%">Niveau de preuve</th><th>Ce que cela veut dire</th></tr>
    <tr><td><b>Texte officiel lu</b></td><td>Loi, règlement ou convention lus dans leur texte ; s'applique dans le pays indiqué (ou aux pays qui ont ratifié).</td></tr>
    <tr><td><b>Norme ou guide volontaire lu</b></td><td>S'applique seulement si un pays ou une entreprise l'adopte.</td></tr>
    <tr><td><b>Donnée publique officielle</b></td><td>Statistique d'un organisme public (USGS, ITIE, MHSC…) ; vaut pour l'année indiquée.</td></tr>
    <tr><td><b>Chiffre publié par l'entreprise</b></td><td>L'entreprise parle d'elle-même : chiffre cité comme le sien, sans vérification indépendante.</td></tr>
    <tr><td><b>Référence</b></td><td>Classification des métiers ou dictionnaire : décrit, mais n'oblige pas.</td></tr>
    <tr><td><b>Presse, promotion, échantillon</b></td><td>Utilisés seulement pour illustrer, jamais pour fixer une règle.</td></tr>
  </table>
''')
    n = 0
    total_used = set()
    for grp, items in SOURCES:
        out.append(f'  <h2>{grp}</h2>\n  <table class="data compact longue sources-ann">\n'
                   '    <tr><th style="width:5%">N°</th><th>Source</th><th style="width:17%">Portée</th><th style="width:15%">Niveau</th><th style="width:15%">Chapitres</th></tr>\n')
        for lib, portee, niv, pat in items:
            n += 1
            chs = sorted(c for c, ls in lists.items() if any(re.search(pat, s) for s in ls))
            for c, ls in lists.items():
                for i, s in enumerate(ls):
                    if re.search(pat, s):
                        total_used.add((c, i))
            chs_s = ', '.join(str(c) for c in chs) if chs else '—'
            out.append(f'    <tr><td><b>{n}</b></td><td>{html.escape(lib, quote=False)}</td><td>{portee}</td><td>{NIV[niv]}</td><td>{chs_s}</td></tr>\n')
        out.append('  </table>\n')
    missing = [(c, s) for c, ls in lists.items() for i, s in enumerate(ls) if (c, i) not in total_used]
    out.append('''  <p class="small">Les sources de la partie 6 (situations fictives) renvoient aux chapitres 9 à 16 et aux fiches de la partie 5. Les références précises (articles, règlements, paragraphes) sont données dans chaque chapitre. Aucune information confidentielle n'a été utilisée : toutes ces sources sont publiques.</p>
</section>
''')
    return ''.join(out), n, missing


# ------------------------------------------------------------------ E. Index
ALIAS = [
    ('Aide-foreur', 8), ('Préparateur d\'échantillons', 9), ('Descripteur de carottes', 7),
    ('Technicien topographe', 11), ('Planificateur (mine)', 12), ('Technicien en géotechnique', 13),
    ('Aide-boutefeu', 15), ('Chef de tir', 15), ('Aide-mineur', 17), ('Purgeur', 22), ('Porion', 23),
    ('Shift boss', 24), ('Contrôleur de mine', 27), ('Guide de circulation', 28), ('Pompiste d\'exhaure', 48),
    ('Officier HSE', 50), ('Surintendant HSE', 49), ('Secouriste de site', 53), ("Opérateur d'épaississeur", 57),
    ('Agent des services hôteliers', 60), ('Formateur métier', 3), ('Chargé(e) du recrutement', 2),
    ('Manager désigné par la loi', 1), ('Opérateur de culbuteur', 38),
]


def annexe_e():
    entries = []
    for f in CHAP_FILES:
        n = chap_no(f)
        t = open(f, encoding='utf-8').read()
        for m in re.finditer(r'<div class="part">Fiche (\d+)</div>.*?<h1>(.*?)</h1>', t, re.S):
            entries.append((txt(m.group(2)), int(m.group(1)), n, None))
        for tb in re.findall(r'<table class="data compact longue">(.*?)</table>', t, re.S):
            if 'En une phrase' not in tb:
                continue
            for r in re.findall(r'<tr><td>(.*?)</td>', tb, re.S):
                entries.append((txt(r), None, n, txt(r)))
    fiche_ch = {e[1]: e[2] for e in entries if e[1]}
    seen = set()
    for a, fi in ALIAS:
        if a not in seen:
            seen.add(a)
            entries.append((a, fi, fiche_ch[fi], 'alias'))
    entries.sort(key=lambda e: key(e[0]))
    nf = sum(1 for e in entries if e[1] and e[3] is None)
    nc = sum(1 for e in entries if e[3] not in (None, 'alias'))
    out = [head('E', 'Index des métiers', 'Index des métiers',
                f"Les {nf} métiers en fiche complète et les {nc} métiers en fiche courte, par ordre alphabétique, "
                "avec quelques autres noms courants. Cherche ton métier, puis va à la page indiquée.")]
    out.append('''  <p class="small">« Fiche 24 » : fiche complète n° 24. « Fiche courte, ch. 27 » : ligne du tableau des autres métiers à la fin du chapitre 27. En italique : un autre nom, qui renvoie à la fiche complète. Les noms des postes changent d'une entreprise à l'autre (chapitre 6).</p>
  <div class="index-cols">
''')
    letter = ''
    for name, fi, ch, kind in entries:
        l = key(name)[0].upper()
        if l != letter:
            letter = l
            out.append(f'    <div class="ix-l">{l}</div>\n')
        if kind == 'alias':
            out.append(f'    <div class="ix"><span class="n"><i>{html.escape(name, quote=False)}</i> → fiche {fi}</span><span class="p" data-fi="{fi}"></span></div>\n')
        elif fi:
            out.append(f'    <div class="ix"><span class="n"><b>{html.escape(name, quote=False)}</b> · fiche {fi}</span><span class="p" data-fi="{fi}"></span></div>\n')
        else:
            q = html.escape(name, quote=True)
            out.append(f'    <div class="ix"><span class="n">{html.escape(name, quote=False)} · fiche courte, ch. {ch}</span><span class="p" data-q="{q}" data-from="{ch:02d}"></span></div>\n')
    out.append('''  </div>
  <p class="small">Codes officiels des métiers : annexe B. Situations à lire pour chaque métier : tableau 30.1 du chapitre 30.</p>
</section>
''')
    return ''.join(out), nf, nc, len(entries)


if __name__ == '__main__':
    a, ng = annexe_a()
    d, ns, missing = annexe_d()
    e, nf, nc, ne = annexe_e()
    files = {
        'e0-annexe-a.html': '<!-- ===================== ANNEXE A — GLOSSAIRE (généré par gen-annexes.py) ===================== -->\n' + a,
        'e1-annexe-b.html': '<!-- ===================== ANNEXE B — CODES OFFICIELS (généré par gen-annexes.py) ===================== -->\n' + annexe_b(),
        'e2-annexe-c.html': '<!-- ===================== ANNEXE C — REPÈRES PAR PAYS (généré par gen-annexes.py) ===================== -->\n' + annexe_c(),
        'e3-annexe-d.html': '<!-- ===================== ANNEXE D — SOURCES (généré par gen-annexes.py) ===================== -->\n' + d,
        'e4-annexe-e.html': '<!-- ===================== ANNEXE E — INDEX DES MÉTIERS (généré par gen-annexes.py) ===================== -->\n' + e,
    }
    for name, content in files.items():
        with open(os.path.join(SRC, name), 'w', encoding='utf-8') as fh:
            fh.write(content)
    print(f'glossaire {ng} mots ; sources {ns} ; index {ne} entrées ({nf} fiches, {nc} fiches courtes)')
    for c, s in missing:
        print('SOURCE NON CLASSÉE ch.', c, ':', s[:120])
