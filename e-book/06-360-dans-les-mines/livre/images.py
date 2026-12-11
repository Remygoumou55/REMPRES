#!/usr/bin/env python3
"""Images du livre 6 : emplacements dans le livre et prompts à donner au générateur d'images.

Usage :
  python3 images.py place    -> pose les emplacements (cadres « Image XNN ») dans src/ (une seule fois, sans doublon)
  python3 images.py prompts  -> écrit PROMPTS-IMAGES.md (à copier dans ChatGPT, une image à la fois)
Les situations (S01-S30) sont posées par gen-ch30.py. Quand une image est reçue, la mettre dans
livre/images/ sous son identifiant (ex. images/P26.jpg) : build.mjs la met à la place du cadre.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'src')

STYLE = (
    "Illustration éditoriale semi-réaliste pour un guide de terrain sur les mines en Afrique. "
    "Style cohérent d'une image à l'autre : dessin propre et lumineux, couleurs naturelles (terre rouge ou ocre, ciel clair), "
    "touches de jaune sécurité et de gris anthracite, lumière de jour sauf indication contraire. "
    "Personnages africains, hommes et femmes, dessinés (pas une photo, pas le visage d'une personne réelle ni d'une célébrité). "
    "Équipements de protection CORRECTS et bien portés : casque de chantier, gilet ou vêtement haute visibilité, chaussures de sécurité, "
    "lunettes de protection ; protections auditives près des machines bruyantes ; au fond, casque avec lampe frontale. "
    "AUCUN texte, aucune lettre, aucun chiffre, aucun logo, aucune marque d'engin lisible, aucun panneau lisible. "
    "Aucun site réel reconnaissable. Aucune pratique dangereuse montrée comme normale. Pas de bordure, pas de cadre."
)

PERSOS = [
    ("Mariam", "femme de 22 ans, cheveux tressés courts sous le casque, sourire discret ; d'abord aide-échantillonneuse, plus tard conductrice de tombereau (Site Alpha, mine d'or à ciel ouvert)."),
    ("Seydou", "homme de 31 ans, mince, barbe courte ; mécanicien d'engins chez le sous-traitant, combinaison de travail grise sans logo."),
    ("Kwame", "homme de 44 ans, carrure solide, moustache grisonnante ; chef de poste au fond (Site Gamma, mine souterraine)."),
    ("Mme Nadia Keïta", "femme de 52 ans, lunettes de vue sous les lunettes de protection, allure calme et assurée ; directrice du Site Bêta (bauxite, rail et port)."),
]

FORMATS = {
    'C': "format portrait 3:4",
    'I': "format paysage 3:2",
    'F': "format paysage 16:9 (large et peu haut)",
    'P': "format paysage 3:2, le personnage au premier plan, en action",
    'S': "format paysage 4:3",
}

CONTROLE = {
    'C': ["aucun logo ni texte", "EPI complets sur chaque personne", "fosse générique, non reconnaissable"],
    'I': ["EPI corrects pour le lieu", "aucun texte ni logo", "aucun geste dangereux"],
    'F': ["EPI corrects pour le lieu", "aucun texte ni logo", "aucun geste dangereux"],
    'P': ["le métier est reconnaissable", "EPI corrects pour ce métier", "aucun texte ni logo", "aucun geste dangereux"],
    'S': ["on voit le BON réflexe, pas l'accident", "EPI corrects", "aucun texte ni logo", "personnages du livre reconnaissables s'ils sont présents"],
}

# ---------------------------------------------------------------- Couverture
COVER = [('C01', 'Couverture', "Une équipe de six travailleurs africains (trois femmes, trois hommes) de métiers différents — conductrice d'engin, mécanicien, géologue avec tablette, opératrice d'usine, mineur avec lampe frontale, agent HSE — debout côte à côte, confiants, au bord d'une grande mine à ciel ouvert en gradins, au lever du soleil ; au loin, un tombereau et une pelle (sans marque). Laisser le tiers supérieur de l'image calme (ciel) pour le titre.")]

# ---------------------------------------------------------------- Illustrations d'ouverture de chapitre (à côté de « En simple »)
INTRO = [
    ('I01', '10-ch01.html', "Chapitre 1 — La mine en Afrique aujourd'hui", "Vue large d'une mine à ciel ouvert africaine en activité : gradins de terre ocre, pistes, quelques engins de taille réaliste ; au premier plan, deux travailleurs en EPI regardent la fosse depuis une plateforme sûre, derrière un merlon de terre."),
    ('I02', '20-ch02.html', "Chapitre 2 — La vie d'une mine", "Camp d'exploration en brousse : une foreuse de sondage sur une plateforme dégagée, un géologue et une technicienne rangent des carottes de roche dans des caisses en bois ; tentes et véhicule tout-terrain en arrière-plan."),
    ('I03', '30-ch03.html', "Chapitre 3 — Les types de mines", "Vue en plongée d'une mine à ciel ouvert : gradins réguliers, piste en spirale, un tombereau qui monte, une pelle au fond de la fosse ; lumière de matin."),
    ('I04', '40-ch04.html', "Chapitre 4 — Du rocher au produit vendu", "Une chaîne de production vue de loin : concasseur, convoyeur qui monte vers un stock de minerai en tas, usine en arrière-plan ; deux opérateurs en EPI sur une passerelle avec garde-corps."),
    ('I05', '50-ch05.html', "Chapitre 5 — Les minerais d'Afrique", "Sur une table de laboratoire, plusieurs échantillons de minerais bien séparés : bauxite rougeâtre, quartz aurifère, minerai de cuivre vert, manganèse noir, minerai de fer gris-rouge, phosphate clair ; une main gantée en pose un ; aucune étiquette lisible."),
    ('I06', '60-ch06.html', "Chapitre 6 — La carte des métiers", "Groupe de huit travailleurs de la mine, de métiers très différents, debout en arc de cercle : mécanicien, laborantine en blouse et lunettes, cuisinier du camp en tenue d'hygiène, ingénieure avec plan roulé, conducteur d'engin, agent de sûreté, électricien, magasinier ; tous avec les protections de leur poste."),
    ('I07', '70-ch07.html', "Chapitre 7 — Hiérarchie et autorité", "Réunion de début de poste devant un atelier : un chef de poste parle, un ingénieur et un agent HSE à ses côtés, l'équipe écoute ; on comprend qui dirige par la posture, sans grades ni inscriptions."),
    ('I08', '80-ch08.html', "Chapitre 8 — D'où viennent les règles ?", "Entrée d'un site minier : un grand panneau de consignes illustré de pictogrammes (sans aucun mot lisible), une travailleuse et un visiteur le regardent avant de passer le portail ; guérite et barrière en arrière-plan."),
    ('I09', '90-ch09.html', "Chapitre 9 — Tes droits et tes devoirs", "Une petite réunion de comité de sécurité dans une salle simple : une ouvrière lève la main pour parler, un responsable écoute et prend des notes ; casques posés sur la table."),
    ('I10', '95-ch10.html', "Chapitre 10 — Exploitant et sous-traitants", "Deux équipes en tenues de couleurs différentes (sans logo) se réunissent devant un engin pour une coordination : un responsable de chaque entreprise montre le même plan ; ambiance de coopération."),
    ('I11', 'a1-ch11.html', "Chapitre 11 — Pourquoi on meurt encore dans les mines", "Sur un chantier, une jeune travailleuse lève la main ouverte pour dire « stop » ; ses collègues s'arrêtent et l'écoutent avec sérieux ; un chef d'équipe s'approche pour comprendre. Aucun accident montré."),
    ('I12', 'a2-ch12.html', "Chapitre 12 — Les outils de la sécurité", "Salle d'induction : un formateur montre un écran avec des pictogrammes (aucun mot lisible) à un groupe de nouveaux venus assis, casques et gilets neufs posés devant eux."),
    ('I13', 'a3-ch13.html', "Chapitre 13 — Les grands dangers", "Une piste de mine bien organisée : un tombereau sur sa voie, un pick-up avec fanion haut et gyrophare arrêté au bord, des merlons de terre le long de la piste ; un piéton attend derrière une barrière, à bonne distance."),
    ('I14', 'a4-ch14.html', "Chapitre 14 — La santé au travail", "Infirmerie de site : une infirmière fait un contrôle de l'audition à un mineur assis avec un casque audiométrique ; matériel médical simple et propre."),
    ('I15', 'a5-ch15.html', "Chapitre 15 — Urgences et secours", "Équipe d'intervention en tenue d'urgence à côté d'une ambulance tout-terrain sans inscription, préparant une civière dans une zone sûre ; un exercice, pas un vrai blessé."),
    ('I16', 'a6-ch16.html', "Chapitre 16 — Environnement et communautés", "Un technicien environnement en EPI prélève de l'eau dans un flacon au bord d'une rivière ; en aval, des pêcheurs en pirogue ; collines et végétation, la mine visible au loin."),
    ('I17', 'b1-ch17.html', "Chapitre 17 — Entrer dans le secteur", "Centre de formation professionnelle : des jeunes femmes et hommes en EPI apprennent sur un simulateur de conduite d'engin et sur un établi de mécanique ; un formateur explique."),
    ('I18', 'b2-ch18.html', "Chapitre 18 — Ton premier jour", "Mariam reçoit ses EPI au magasin : un magasinier lui tend un casque, sa tutrice (femme d'une quarantaine d'années) lui montre comment ajuster le harnais ; badge accroché au gilet, sans texte lisible."),
    ('I19', 'b3-ch19.html', "Chapitre 19 — La vie sur le site", "Camp de mineurs en fin de journée : bâtiments de chambres simples, réfectoire éclairé, un bus du personnel arrive ; des travailleurs en tenue de repos marchent vers la cantine."),
    ('I20', 'b4-ch20.html', "Chapitre 20 — Évoluer dans la mine", "Au fond d'une galerie bien soutenue, Kwame, chef de poste expérimenté, montre à un jeune mineur comment lire un plan ; tous deux avec casque à lampe frontale ; ambiance de transmission."),
]

# ---------------------------------------------------------------- Illustrations dans le texte (figure pleine largeur, avant l'ancre)
FIGS = [
    ('F21', '30-ch03.html', '<h2>La mine souterraine', "Mine souterraine : une galerie soutenue par des boulons et un grillage, éclairée, une chargeuse souterraine au loin ; deux mineurs avec lampe frontale et auto-sauveteur à la ceinture marchent sur le côté prévu pour les piétons."),
    ('F22', '30-ch03.html', "<h2>Autour de la mine : l'usine, le rail et le port", "Un train de minerai de bauxite (wagons rouges de poussière) arrive vers un port minéralier ; un convoyeur charge un vraquier sans nom ni marque ; mer et ciel clairs."),
    ('F23', '40-ch04.html', '<h2>5 et 6 — Charger et transporter', "Une pelle hydraulique charge un tombereau au front de taille ; le conducteur du tombereau reste dans sa cabine ; aucun piéton près des engins."),
    ('F24', '40-ch04.html', '<h2>7 et 8 — Concasser et traiter', "Intérieur d'une usine de traitement : cuves, broyeur, tuyauteries peintes ; un opérateur en EPI complet, protections auditives, contrôle un manomètre depuis une passerelle avec garde-corps."),
    ('F25', '50-ch05.html', '<h2>Les huit autres minerais, en bref', "Mine de bauxite sur plateau : sol rouge, gradins bas, une pelle charge un camion ; au loin, la voie ferrée qui part vers la côte."),
    ('F26', 'a2-ch12.html', '<h2>2. Les équipements de protection individuelle (EPI)', "Un travailleur vérifie ses EPI avant de prendre son poste, devant son casier : il regarde l'intérieur de son casque, ses lunettes et ses gants sont posés sur le banc."),
    ('F27', 'a2-ch12.html', '<h2>5. La consignation des énergies', "Gros plan sur un tableau de consignation : plusieurs cadenas personnels de couleurs différentes accrochés sur une pince multiple, chacun avec une étiquette vierge ; une main gantée accroche le sien."),
    ('F28', 'a2-ch12.html', '<h2>6. La causerie sécurité', "Causerie sécurité au début du poste, en cercle près des engins à l'arrêt : un chef d'équipe parle, une travailleuse pose une question, les autres écoutent ; lumière du matin."),
    ('F29', 'a3-ch13.html', '<p><b>Ce qui peut arriver :</b> un piéton ou un véhicule léger', "Un piéton s'est arrêté loin derrière la limite de manœuvre d'un tombereau qui recule ; il tient une radio et attend le signe du conducteur ; on voit les grands angles morts du camion (zone au sol légèrement ombrée). IMPORTANT : aucun mot, aucune étiquette, aucune flèche avec texte, rien d'écrit sur les vêtements ni sur un panneau."),
    ('F30', 'a4-ch14.html', '<h2>Bruit et vibrations', "Au concasseur, des rampes d'arrosage abattent la poussière ; un opérateur porte un demi-masque filtrant et des protections auditives, il se tient sur une passerelle protégée."),
    ('F31', 'a4-ch14.html', '<h2>Chaleur', "Pause à l'ombre d'un abri de chantier : des travailleurs boivent de l'eau fraîche à une fontaine, casques à la main ; chaleur visible sur la piste en arrière-plan."),
    ('F32', 'a5-ch15.html', "<h2>Secouristes et équipes d'intervention", "Point de rassemblement pendant un exercice d'évacuation : les travailleurs sont regroupés près d'un panneau à pictogramme (sans mot), un responsable compte les personnes sur une tablette."),
    ('F33', 'a6-ch16.html', '<h2>Fermer et réhabiliter', "Inspection d'une digue de parc à résidus depuis la crête, sur le chemin prévu : un opérateur et un technicien observent le talus et un piézomètre ; bassin de résidus gris à droite, talus enherbé à gauche."),
    ('F34', 'a6-ch16.html', '<h2>Vivre avec les communautés', "Réunion sous un grand arbre dans un village : un agent de liaison communautaire écoute des habitants (hommes, femmes, un chef de village), une interprète prend des notes ; ambiance de dialogue respectueux."),
    ('F35', 'b3-ch19.html', '<h2>La fatigue', "Un travailleur de nuit, à la fin de son poste, monte dans le bus du personnel pour rentrer au camp ; ciel d'aube ; il a l'air fatigué mais rentre en sécurité, sans conduire lui-même."),
]

# ---------------------------------------------------------------- Portraits des fiches (à côté de « En simple » de chaque fiche)
P = {
    1: "Directeur de mine en EPI complet, sur une plateforme d'observation au bord de la fosse, discutant avec un chef de poste et une responsable HSE ; tablette à la main.",
    2: "Chargée des ressources humaines en tenue de bureau avec gilet haute visibilité, accueillant un candidat dans un bureau de site ; dossiers sur la table, casques posés sur une étagère.",
    3: "Formateur d'induction devant un groupe de nouveaux travailleurs, montrant un casque et un harnais de sécurité ; salle de formation simple.",
    4: "Gestionnaire de contrats en réunion de chantier avec un responsable de sous-traitant, devant un engin ; chacun regarde le même dossier ; EPI complets.",
    5: "Agent de liaison communautaire en gilet haute visibilité, assis avec des habitants sur des bancs dans un village, carnet à la main, à l'écoute.",
    6: "Géologue de mine au front de taille (à distance sûre du front, pas sous la paroi), marquant les limites du minerai sur un plan avec une tablette ; marqueur de peinture à la main.",
    7: "Technicien géologue décrivant des carottes de roche dans des caisses en bois sous un abri (carothèque), loupe à la main.",
    8: "Foreur de sondage et son aide près d'une foreuse de sondage en brousse, manipulant une tige ; gants, protections auditives, lunettes.",
    9: "Échantillonneuse en EPI remplissant un sac d'échantillon au bord d'un tas de forage (en zone sûre), étiquette vierge à la main.",
    10: "Technicienne de laboratoire en blouse, lunettes et gants, préparant des échantillons devant une hotte ; flacons sans étiquette lisible.",
    11: "Topographe de mine avec une station totale sur trépied au bord d'un gradin (à distance sûre du bord), collègue tenant le prisme.",
    12: "Ingénieur des mines et planificatrice devant un écran montrant un modèle 3D coloré de la fosse (sans texte lisible), dans un bureau de site.",
    13: "Ingénieure géotechnicienne observant une paroi de fosse depuis une piste sûre, avec un collègue technicien et un radar de surveillance de pente en arrière-plan.",
    14: "Foreur de production dans la cabine d'une foreuse de trous de mine sur un gradin ; la foreuse au travail, poussière abattue par arrosage.",
    15: "Boutefeu en EPI vérifiant le plan de tir sur une tablette au bord d'une zone de tir balisée, AVANT le chargement ; aucun explosif manipulé dans l'image ; une sentinelle en gilet au loin.",
    16: "Magasinier de dépôt d'explosifs devant la porte fermée d'un dépôt en béton entouré d'une clôture, registre à la main ; aucun produit visible.",
    17: "Manœuvre de mine nettoyant une piste piétonne avec une pelle, près d'un engin à l'arrêt ; EPI complets.",
    18: "Conducteur d'engins faisant le tour de son bulldozer à l'arrêt pour le contrôle avant utilisation, lampe à la main ; godet posé au sol.",
    19: "Mineur souterrain dans une galerie soutenue, avec lampe frontale et auto-sauveteur à la ceinture, vérifiant le soutènement du regard.",
    20: "Conducteur de chargeuse souterraine (LHD) dans sa cabine, en galerie éclairée ; godet chargé de roche ; aucun piéton à proximité.",
    21: "Conducteur de jumbo dans la cabine de son engin de forage en galerie, bras de forage dirigés vers le front ; cabine protégée.",
    22: "Boulonneur sous toit soutenu, utilisant une boulonneuse mécanisée depuis la cabine protégée ; grillage et boulons visibles au plafond.",
    23: "Chef d'équipe (porion) donnant des consignes à trois mineurs au fond, près d'un panneau de chantier à pictogrammes (sans mot).",
    24: "Chef de poste en début de poste, notant dans le journal de quart près de l'entrée de la mine, avec radio à l'épaule.",
    25: "Surintendant des opérations en tournée sur une plateforme au-dessus de la fosse, avec un chef de poste ; jumelles et radio.",
    26: "Conductrice de tombereau dans la cabine d'un grand tombereau en fosse, ceinture bouclée, radio à portée de main ; vue de trois quarts.",
    27: "Dispatcheur dans une salle de contrôle, devant des écrans montrant une carte de la mine avec des points colorés (sans texte lisible), micro-casque sur la tête.",
    28: "Signaleuse en gilet haute visibilité avec drapeau et radio, guidant un engin à distance sûre, sur une piste balisée.",
    29: "Agent de ravitaillement en carburant près d'un camion-citerne à l'arrêt, engin moteur coupé, pistolet de ravitaillement en main, extincteur visible.",
    30: "Machiniste d'extraction dans la salle de la machine d'extraction, devant le pupitre de commande, regardant les indicateurs ; tambour du câble visible derrière la vitre.",
    31: "Agent de ventilation au fond, mesurant l'air avec un détecteur portatif près d'une porte d'aérage ; lampe frontale.",
    32: "Encageur au fond, à la recette du puits, contrôlant la montée des mineurs dans la cage, barrière ouverte, signal lumineux au mur.",
    33: "Opérateur de concassage en cabine vitrée surveillant le concasseur primaire ; un tombereau vide au loin ; protections auditives.",
    34: "Opérateur d'usine de traitement faisant une ronde entre des cuves, lampe et radio ; EPI complets, lunettes et gants.",
    35: "Opératrice de salle de contrôle de l'usine, devant plusieurs écrans de supervision (schémas colorés sans texte lisible).",
    36: "Préparateur de réactifs en tenue de protection chimique, lunettes-masque, gants longs, près de cuves de préparation dans une zone ventilée.",
    37: "Métallurgiste examinant une courbe sur une tablette au bord d'un circuit de flottation ou de lixiviation, avec un opérateur.",
    38: "Opérateur de chargement surveillant le remplissage de wagons sous une trémie, depuis une cabine ; poussière abattue.",
    39: "Conducteur de train minier dans la cabine d'une locomotive, regardant la voie devant lui ; paysage de savane.",
    40: "Mécanicien d'engins dans un atelier, travaillant sur un moteur d'engin consigné : cadenas visible sur le coffret d'isolement, roues calées.",
    41: "Mécanicien de maintenance industrielle alignant une pompe dans l'usine, protecteur posé à côté, machine consignée.",
    42: "Électricien de mine en EPI devant un coffret électrique fermé et consigné (cadenas et étiquette posés), consultant un schéma avec un collègue.",
    43: "Soudeur-chaudronnier avec masque de soudage, tablier et gants en cuir, soudant une pièce dans un atelier ; écran de protection autour ; extincteur à proximité.",
    44: "Gréeur-élingueur vérifiant une élingue avant un levage, la charge encore au sol, la grue en arrière-plan.",
    45: "Pneumaticien inspectant un très grand pneu d'engin dans un atelier dédié, pneu dégonflé et calé.",
    46: "Planificateur de maintenance dans un bureau d'atelier, devant un planning coloré sur grand écran (sans texte lisible), discutant avec un mécanicien.",
    47: "Électricien haute tension devant un poste électrique clôturé dont la porte est fermée, relisant avec un collègue le document de consignation avant toute intervention ; EPI complets.",
    48: "Technicien d'exhaure près d'une station de pompage au fond d'une fosse inondée en partie, contrôlant le débit ; gilet de sauvetage car proche de l'eau.",
    49: "Responsable HSE en tournée de terrain avec un chef de poste, discutant devant un engin ; tablette et radio.",
    50: "Agent de sécurité minière (officier HSE) observant une équipe au travail et prenant des notes sur une grille, sans gêner le travail.",
    51: "Technicien d'hygiène industrielle posant un appareil de mesure du bruit sur l'épaule d'un opérateur volontaire, dans l'usine.",
    52: "Infirmière de site dans l'infirmerie, prenant la tension d'un travailleur assis ; trousse et matériel propres.",
    53: "Ambulancier-secouriste à l'arrière d'une ambulance tout-terrain (sans inscription), vérifiant le matériel de secours.",
    54: "Équipe d'intervention d'urgence en exercice, déroulant une lance incendie près d'un engin d'entraînement, tenue de pompier complète.",
    55: "Sauveteurs miniers en exercice, avec appareils respiratoires isolants, prêts à descendre, chef d'équipe vérifiant l'équipement.",
    56: "Agent de sûreté au poste d'accès du site, vérifiant un badge avec courtoisie ; barrière et guérite ; aucune arme visible.",
    57: "Opérateur de parc à résidus faisant sa ronde sur la crête d'une digue, sur le chemin prévu, observant le talus ; tuyau de déversement au loin.",
    58: "Technicienne de surveillance environnementale prélevant de l'eau dans un piézomètre avec un préleveur, glacière d'échantillons à côté.",
    59: "Magasinier dans un grand magasin de pièces, scannant une pièce sur une étagère ; chariot élévateur à l'arrêt au fond, allée dégagée.",
    60: "Agente de camp préparant une chambre propre et simple dans le camp de base ; chariot de ménage, gants.",
}

PH_TXT = 'à générer — prompt dans PROMPTS-IMAGES.md'


def ph(id_, label, cls='ph'):
    return f'<div class="{cls}" data-img="{id_}"><b>Image {id_}</b><br>{label}<br><small>{PH_TXT}</small></div>'


def fiche_titles():
    out = {}
    for f in sorted(os.listdir(SRC)):
        if f.startswith('c') and f.endswith('.html'):
            t = open(os.path.join(SRC, f), encoding='utf-8').read()
            for m in re.finditer(r'<div class="part">Fiche (\d+)</div>.*?<h1>(.*?)</h1>', t, re.S):
                out[int(m.group(1))] = (f, re.sub(r'<[^>]+>', '', m.group(2)))
    return out


def place():
    n = 0
    # Ouvertures de chapitre : l'encadré « En simple » passe à droite de l'image.
    for id_, f, cap, _ in INTRO:
        p = os.path.join(SRC, f)
        t = open(p, encoding='utf-8').read()
        if f'data-img="{id_}"' in t:
            continue
        m = re.search(r'\n(  <div class="box simple">.*?\n  </div>\n)', t, re.S)
        assert m, f
        new = f'\n  <div class="intro-row">\n    {ph(id_, cap.split(" — ")[1])}\n{m.group(1)}  </div>\n'
        t = t[:m.start()] + new + t[m.end():]
        open(p, 'w', encoding='utf-8').write(t)
        n += 1
    for id_, f, anchor, prompt in FIGS:
        p = os.path.join(SRC, f)
        t = open(p, encoding='utf-8').read()
        if f'data-img="{id_}"' in t:
            continue
        assert t.count(anchor) == 1, (f, anchor)
        i = t.index(anchor)
        ls = t.rfind('\n', 0, i) + 1
        indent = t[ls:i]
        fig = f'<figure class="illu-fig">{ph(id_, prompt.split(" : ")[0].split(";")[0][:90], "ph ph-wide")}</figure>\n{indent}'
        t = t[:i] + fig + t[i:]
        open(p, 'w', encoding='utf-8').write(t)
        n += 1
    # Fiches complètes : portrait à gauche de « En simple ».
    for f in sorted(os.listdir(SRC)):
        if not (f.startswith('c') and f.endswith('.html')):
            continue
        p = os.path.join(SRC, f)
        t = open(p, encoding='utf-8').read()

        def rep(m):
            nonlocal n
            num = int(m.group(2))
            id_ = f'P{num:02d}'
            if f'data-img="{id_}"' in m.group(0):
                return m.group(0)
            n += 1
            title = re.sub(r'<[^>]+>', '', re.search(r'<h1>(.*?)</h1>', m.group(1), re.S).group(1))
            return (m.group(1) + f'  <div class="intro-row">\n    {ph(id_, title)}\n' + m.group(3) + '  </div>\n')
        t2 = re.sub(r'(<div class="part">Fiche (\d+)</div>.*?<div class="fiche-top">.*?\n  </div>\n\n)(  <div class="box simple">.*?\n  </div>\n)',
                    rep, t, flags=re.S)
        if t2 != t:
            open(p, 'w', encoding='utf-8').write(t2)
    print('emplacements posés :', n)


def prompts():
    ft = fiche_titles()
    L = ['# Livre 6 « 360° dans les mines » — Prompts des images',
         '',
         "État : prompts écrits à l'étape 10 (décembre 2026). Les images sont **à générer par le client** (ChatGPT ou autre outil), une par une. "
         "Je n'ai créé aucune image : ce fichier ne contient que des descriptions. Les **schémas** (cycle de vie, coupes de mines, chaîne de production, "
         "carte des métiers, organigramme, étages des règles, etc.) sont dessinés en code dans le livre : ils ne sont pas dans cette liste.",
         '',
         '## Comment faire',
         '',
         "1. Ouvre une nouvelle conversation avec le générateur d'images.",
         "2. Colle d'abord le **bloc « Style commun »**, puis le prompt de l'image, puis son format.",
         "3. Pour les images où apparaissent Mariam, Seydou, Kwame ou Mme Keïta, colle aussi leur **fiche personnage**.",
         "4. Enregistre l'image sous son identifiant, par exemple `P26.jpg` ou `S01.png`, et envoie-la-moi.",
         "5. Je contrôle chaque image avant de la mettre dans le livre : EPI, texte ou logo, gestes dangereux, personne réelle reconnaissable. "
         "Une image refusée sera refaite avec un prompt corrigé.",
         '',
         'Quand une image est dans `livre/images/`, la construction du livre la met automatiquement à la place du cadre « Image XNN ».',
         '',
         '## Style commun (à coller avant chaque prompt)',
         '',
         '> ' + STYLE,
         '',
         '## Fiches personnages (personnages fictifs du livre)',
         '',
    ]
    for n, d in PERSOS:
        L.append(f'- **{n}** : {d}')
    L += ['', '## Contrôle de chaque image reçue', '',
          '| Type | Ce que je vérifie |', '|---|---|']
    names = {'C': 'Couverture', 'I': "Ouverture de chapitre", 'F': 'Illustration dans le texte', 'P': 'Portrait de métier', 'S': 'Situation'}
    for k, v in CONTROLE.items():
        L.append(f'| {names[k]} ({FORMATS[k]}) | ' + ' ; '.join(v) + ' |')
    L += ['', f'## Les {1 + len(INTRO) + len(FIGS) + 60 + 30} images', '']

    def table(title, rows, kind):
        L.extend([f'### {title} — {len(rows)} image(s), {FORMATS[kind]}', '', '| N° | Où dans le livre | Prompt (après le style commun) |', '|---|---|---|'])
        for r in rows:
            L.append(f'| **{r[0]}** | {r[1]} | {r[2]} Format : {FORMATS[kind]}. |')
        L.append('')
    table('Couverture', [(c[0], c[1], c[2]) for c in COVER], 'C')
    table("Ouvertures de chapitre (parties 1 à 4)", [(i[0], i[2], i[3]) for i in INTRO], 'I')
    table('Illustrations dans le texte (parties 1 à 4)', [(i[0], f'{chap_of(i[1])} — avant « {re.sub("<[^>]+>", "", i[2])[:60]} »', i[3]) for i in FIGS], 'F')
    table('Portraits des 60 fiches métiers (partie 5)', [(f'P{k:02d}', f'Fiche {k} — {ft[k][1]}', P[k]) for k in sorted(P)], 'P')
    sys.argv, argv = ['gen-ch30.py', os.devnull], sys.argv
    ns = {}
    exec(open(os.path.join(HERE, 'gen-ch30.py'), encoding='utf-8').read(), ns)
    sys.argv = argv
    table('Situations (partie 6)', [(f'S{s["n"]:02d}', f'Situation {s["n"]} — {s["t"]}', s['img']) for s in ns['S']], 'S')
    open(os.path.join(HERE, 'PROMPTS-IMAGES.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('PROMPTS-IMAGES.md écrit')


def chap_of(f):
    return 'Chapitre ' + str(int(re.search(r'ch(\d+)', f).group(1)))


if __name__ == '__main__':
    {'place': place, 'prompts': prompts}[sys.argv[1]]()
