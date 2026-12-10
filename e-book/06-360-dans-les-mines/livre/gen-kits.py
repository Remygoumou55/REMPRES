#!/usr/bin/env python3
"""Génère les 4 kits bonus du livre 6 (src/bonus/kit-*.html), construits par build-kits.mjs.

Usage : python3 gen-kits.py
Les kits ne contiennent que ce que le livre explique déjà (chapitres cités entre parenthèses).
Le kit 2 reprend les 30 situations de gen-ch30.py (mêmes textes que le chapitre 30).
"""
import html
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.join(HERE, 'src', 'bonus')
os.makedirs(OUTDIR, exist_ok=True)


def e(s):
    return html.escape(s, quote=False)


def ul(items, cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<ul{c}>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'


def check(title, items):
    return f'<div class="check"><span class="bt">{title}</span>\n    {ul(items)}\n  </div>'


def cover(n, titre, pour, contenu):
    return f'''<section class="cover kit-cover">
  <div class="stripes"></div>
  <div class="inner">
    <div class="collection">360° dans les mines · Kit bonus {n}</div>
    <h1 class="kit-h1">{titre}</h1>
    <div class="sub">{pour}</div>
    <div class="kit-sommaire"><b>Dans ce kit</b>{ul(contenu)}</div>
    <div class="foot">Kit à imprimer ou à garder sur ton téléphone. Il résume ce que le livre explique ; il ne remplace ni la formation, ni les procédures, ni les consignes de ton site. Version de travail — décembre 2026.</div>
  </div>
  <div class="stripes bottom"></div>
</section>
'''


def page(kick, titre, body, cls=''):
    return f'''<section class="front kit-page{(' ' + cls) if cls else ''}">
  <div class="kick">{kick}</div>
  <h1 class="front-title">{titre}</h1>
{body}
</section>
'''


def lignes(n):
    return '<div class="lignes">' + '<div></div>' * n + '</div>'


def fill_table(headers, rows, widths=None, blank=0):
    w = widths or [None] * len(headers)
    th = ''.join(f'<th{f" style=\"width:{x}\"" if x else ""}>{h}</th>' for h, x in zip(headers, w))
    out = f'<table class="data compact fill"><tr>{th}</tr>'
    for r in rows:
        out += '<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>'
    for _ in range(blank):
        out += '<tr>' + '<td>&nbsp;</td>' * len(headers) + '</tr>'
    return out + '</table>'


MUST = '<p class="must">À vérifier dans les procédures et consignes de votre site.</p>'

# ====================================================================== KIT 1
LEXIQUE = ['angle mort', 'badge', 'causerie', 'chef de poste', 'chute de terrain', 'coactivité', 'consignation',
           'contremaître', 'droit de retrait', 'énergie stockée', 'epi', 'espace confiné', 'évaluation des risques',
           'fin d\'alerte', 'fiche de données de sécurité', 'front', 'habilitation', 'hse', 'induction',
           'parc à résidus', 'permis de feu', 'permis de travail', 'plan d\'urgence', 'point de rassemblement',
           'poste', 'poste d\'entrée', 'presque-accident', 'procédure', 'puits', 'raté de tir', 'règles d\'or',
           'relève', 'rotation', 'sous tension', 'sous-traitant', 'soutènement', 'tombereau', 'travail à chaud',
           'tuteur', 'verse', 'voie de fuite', 'zone balisée', 'zone d\'exclusion', 'élingue']


def kit1():
    gloss = load_gloss()
    out = ['<!-- title: Kit 1 — Le carnet du nouveau -->\n',
           cover(1, 'Le carnet du nouveau', "Pour celles et ceux qui arrivent sur une mine : nouveaux embauchés, stagiaires, salariés d'un sous-traitant.",
                 ['La checklist du premier jour', "Les questions à poser à l'induction", 'Le contrôle de mes EPI',
                  'Les 10 réflexes', "Mes contacts d'urgence (à remplir)", 'Mini-lexique français-anglais'])]
    out.append(page('Kit 1 · Page 1', 'La checklist du premier jour', f'''
  <div class="box simple"><span class="bt">En simple</span>
    <p>Ton premier jour ressemble souvent à ceci : badge, visite médicale, induction, remise des EPI, puis présentation à ton chef et à ton équipe (chapitre 18). L'ordre et la durée varient selon les sites. <span class="cle">Le nouveau qui dit « je ne sais pas » est plus en sécurité que celui qui fait semblant de savoir.</span></p>
  </div>
  {check('Le premier jour', [
        "J'ai reçu mon badge et je connais les consignes de circulation dans le site.",
        "J'ai passé la visite médicale (ou je sais quand elle aura lieu).",
        "J'ai suivi l'induction du site, et celle de ma zone si elle existe.",
        "Je connais le signal d'alarme et mon point de rassemblement.",
        "J'ai reçu mes EPI et on m'a montré comment les porter et les vérifier.",
        "Je connais le nom de mon chef direct et de mon tuteur.",
        "Je sais qui est mon employeur (compagnie minière ou sous-traitant) et pour quelle durée.",
    ])}
  {check('La première semaine', [
        "Je connais les règles d'or de mon site.",
        "Je connais les EPI obligatoires dans chaque zone où je vais.",
        "Je sais quels travaux demandent un permis sur mon site.",
        "J'ai mon propre cadenas et je sais l'utiliser.",
        "Je sais comment arrêter un travail dangereux et faire un rapport d'incident.",
        "Je sais ce que je suis autorisé à faire seul, et ce que je ne dois pas faire.",
        "Je sais à qui signaler un danger, quel que soit mon employeur.",
    ])}
  <p class="small">D'après les checklists des chapitres 10, 12 et 18.</p>
'''))
    out.append(page('Kit 1 · Page 2', "Les questions à poser à l'induction", f'''
  <p>L'induction est faite pour toi : pose tes questions. Note les réponses dans la colonne de droite.</p>
  {fill_table(['Ma question', 'La réponse sur mon site'], [
        ["Quel est le signal d'alarme ? Où est mon point de rassemblement ?", ''],
        ["Quel numéro ou quel canal radio j'utilise en cas d'urgence ?", ''],
        ["Quelles sont les règles d'or du site ?", ''],
        ['Quels EPI dois-je porter dans chaque zone ?', ''],
        ['Quels travaux demandent un permis ? Qui le délivre ?', ''],
        ['Comment se fait la consignation ? Où trouver mon cadenas ?', ''],
        ["Comment arrêter un travail dangereux ? Le site donne-t-il ce droit à chacun ?", ''],
        ["Comment déclarer une blessure, un incident ou un presque-accident ?", ''],
        ['Quelles zones me sont interdites ?', ''],
        ['Qui est responsable de la zone où je vais travailler ?', ''],
        ["Quelle est la durée de mon poste et de ma rotation ?", ''],
        ["Où sont les procédures de mon travail (papier ou informatique) ?", ''],
    ], ['55%', None])}
  <p class="small">Questions tirées des chapitres 8, 9, 10, 12, 15 et 18.</p>
'''))
    epi = [('Casque', 'Pas de fissure, pas de choc, harnais complet et bien réglé.'),
           ('Chaussures de sécurité', 'Semelle et coque en bon état, lacets attachés.'),
           ('Gilet haute visibilité', 'Propre, bandes visibles, pas déchiré.'),
           ('Lunettes', 'Verres non rayés, bien ajustées.'),
           ('Protections auditives', 'Propres, bien mises (bouchons ou casque).'),
           ('Gants', 'Adaptés à la tâche, sans trou.'),
           ('Masque', 'Le bon modèle pour le danger, bien ajusté au visage.'),
           ('Autre EPI de ma zone : …………', '')]
    out.append(page('Kit 1 · Page 3', 'Le contrôle de mes EPI', f'''
  <div class="box simple"><span class="bt">En simple</span>
    <p>Les EPI sont la <b>dernière barrière</b> : d'abord, on élimine ou on contrôle le risque à la source (chapitre 12). <span class="cle">Un EPI abîmé ou mal ajusté ne protège pas : signale-le et fais-le changer.</span> Chaque zone a sa liste d'EPI.</p>
  </div>
  <p class="small">Exemples de points à regarder ; la vérification exacte est celle de ton site.</p>
  {fill_table(['EPI', 'Ce que je regarde avant de commencer', 'OK ?'], [[f'<b>{a}</b>', b, '☐ oui ☐ non'] for a, b in epi], ['26%', None, '14%'])}
  <div class="box verif"><span class="bt">À vérifier</span>
    <p>La liste des EPI de chaque zone, la façon de les vérifier et la date de remplacement sont fixées par ton site et montrées à l'induction.</p>
    {MUST}
  </div>
'''))
    reflexes = [
        ("S'arrêter une minute avant chaque tâche", "Qu'est-ce qui peut mal tourner ? Qu'est-ce que je fais pour l'éviter ? (chapitre 12)"),
        ("Ne faire que ce pour quoi je suis formé et autorisé", "Si on me demande autre chose, je le dis calmement et je demande qui peut me montrer (chapitre 18)."),
        ('Porter mes EPI', 'Et les faire changer s\'ils sont abîmés (chapitre 12).'),
        ('Mon cadenas, ma vie', "Avant d'intervenir : énergie isolée selon la procédure, par une personne autorisée ; je pose mon propre cadenas ; on vérifie l'absence d'énergie. Le cadenas d'un autre ne me protège pas (chapitres 12 et 13)."),
        ("Rester loin des engins en mouvement", "Ne jamais entrer dans leur zone de manœuvre ; établir le contact avec le conducteur avant de bouger (chapitre 13 ; situation 1 du chapitre 30)."),
        ('Jamais sous une charge, jamais sous un toit non soutenu', '(chapitre 13)'),
        ('Respecter la zone de tir', "Personne n'entre avant la fin d'alerte officielle (chapitre 4)."),
        ("Devant un danger grave : stop", "Arrêter l'action dangereuse, se mettre en sécurité, prévenir, ne pas improviser (chapitres 13 et 30)."),
        ('Ne pas devenir une deuxième victime', "Donner l'alerte et laisser agir les secouristes et sauveteurs formés (chapitre 15)."),
        ('Tout signaler', 'Danger, incident, presque-accident, blessure même légère : c\'est ta protection (chapitres 9 et 11).'),
    ]
    rows = ''.join(f'<div class="reflexe"><div class="rn">{i}</div><div><b>{a}</b><br><span>{b}</span></div></div>' for i, (a, b) in enumerate(reflexes, 1))
    out.append(page('Kit 1 · Page 4', 'Les 10 réflexes', f'''
  <p class="lead">Dix réflexes tirés du livre, valables sur presque tous les sites. Ton site peut en avoir d'autres, plus précis : ce sont eux qui comptent.</p>
  <div class="reflexes">{rows}</div>
  {MUST}
'''))
    contacts = ["Numéro ou canal radio d'urgence du site", "Signal d'alarme (son, lumière)", 'Mon point de rassemblement',
                'Mon chef direct', 'Mon tuteur', 'Service médical / infirmerie', 'Service HSE',
                'Responsable de ma zone', 'Ressources humaines de mon employeur', 'Mon employeur (nom, compagnie ou sous-traitant)',
                'Représentant des travailleurs en santé-sécurité (s\'il existe)', 'Personne à prévenir dans ma famille']
    out.append(page('Kit 1 · Page 5', "Mes contacts d'urgence sur le site", f'''
  <p>À remplir le premier jour, puis à garder sur toi (photo sur ton téléphone, ou page pliée dans ta poche).</p>
  {fill_table(['Qui ou quoi', 'Nom', 'Numéro, canal ou lieu'], [[f'<b>{c}</b>', '', ''] for c in contacts], ['40%', '28%', None])}
  <p class="small">En cas d'urgence, suis toujours le plan d'urgence et les consignes de ton site (chapitre 15).</p>
'''))
    lex = []
    miss = []
    for k in LEXIQUE:
        if k in gloss:
            c = list(gloss[k][0])
            if k == 'droit de retrait':
                c[1] += ' Il dépend du pays et du site (chapitre 9).'
            lex.append((sortkey(c[0]), f'<tr><td><b>{c[0]}</b></td><td><i>{c[3]}</i></td><td>{c[1]}</td></tr>'))
        else:
            miss.append(k)
    if miss:
        print('lexique : mots absents du glossaire :', miss)
    out.append(page('Kit 1 · Page 6', 'Mini-lexique français-anglais', f'''
  <p>Les mots que tu entendras dès les premiers jours, souvent en anglais. La liste complète est dans l'annexe A du livre.</p>
  <table class="data compact longue lexique"><tr><th style="width:24%">Français</th><th style="width:26%">Anglais</th><th>En simple</th></tr>
  {''.join(r for _, r in sorted(lex))}
  </table>
'''))
    return ''.join(out)


def sortkey(s):
    s = unicodedata.normalize('NFD', s.lower())
    return ''.join(ch for ch in s if unicodedata.category(ch) != 'Mn')


def load_gloss():
    """Relit les tableaux « Les mots de la page » (même méthode que gen-annexes.py)."""
    import glob
    seen = {}
    files = sorted(glob.glob(os.path.join(HERE, 'src', '*.html')))
    files = [f for f in files if re.match(r'[0-9a-d]', os.path.basename(f))]
    for f in files:
        t = open(f, encoding='utf-8').read()
        for tb in re.findall(r'<div class="mots">(.*?)</table>', t, re.S):
            for row in re.findall(r'<tr>(.*?)</tr>', tb, re.S):
                cells = re.findall(r'<td[^>]*>(.*?)</td>', row, re.S)
                if len(cells) == 4:
                    k = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', cells[0]))).strip().lower()
                    seen.setdefault(k, ([c.strip() for c in cells], f))
    return seen


# ====================================================================== KIT 2
def situations():
    ns = {}
    argv = sys.argv
    sys.argv = ['gen-ch30.py', os.devnull]
    try:
        exec(open(os.path.join(HERE, 'gen-ch30.py'), encoding='utf-8').read(), ns)
    finally:
        sys.argv = argv
    return ns['S'], ns.get('SITES', {})


QUIZ = [
    ('Partie 1 — Comprendre la mine', [
        ("Vrai ou faux : selon l'USGS (estimation 2025), la Guinée est le 1er producteur mondial de bauxite.", 'Vrai (chapitre 1).'),
        ('Combien de phases compte la vie d\'une mine ? a) 3 · b) 5 · c) 7', 'b) 5 : exploration, études et permis, construction, exploitation, fermeture (chapitre 2).'),
        ("Vrai ou faux : au fond, les grands dangers sont les chutes de terrain, les gaz, la chaleur, l'eau, le feu et les engins en espace étroit.", 'Vrai (chapitre 3).'),
        ("Vrai ou faux : on peut entrer dans une zone de tir dès qu'on n'entend plus d'explosion.", "Faux : personne n'entre avant la fin d'alerte officielle (chapitre 4)."),
        ('Le Code international de gestion du cyanure est : a) une loi africaine · b) obligatoire partout · c) volontaire, avec un audit au moins tous les 3 ans pour les mines qui l\'adoptent', 'c) (chapitre 5).'),
    ]),
    ('Partie 2 — Organisation, autorité et règles', [
        ('Vrai ou faux : « surintendant » est un titre administratif français officiel.', "Faux : le mot est calqué sur l'anglais superintendent ; il est très répandu dans les offres d'emploi minières (chapitre 6)."),
        ("Vrai ou faux : un chef d'un grade élevé peut ordonner à une personne non certifiée de faire un tir.", 'Faux : un grade ne permet pas de faire ou d\'ordonner un travail réservé à une personne habilitée (chapitre 7).'),
        ("Quels sont les quatre « étages » des règles ?", 'International, pays, entreprise et site, variante (chapitre 8).'),
        ('Dans quels pays le droit de quitter un danger grave est-il explicite dans les textes lus ? a) Afrique du Sud, Côte d\'Ivoire, Ghana · b) Guinée, Mali, RDC · c) Burkina Faso, Sénégal', 'a). Il est implicite au Burkina Faso et au Sénégal, non trouvé dans les codes lus de Guinée, du Mali et de la RDC (chapitre 9).'),
        ('Vrai ou faux : les règles de sécurité du site ne s\'appliquent pas au personnel des sous-traitants.', 'Faux : elles s\'appliquent à tous, quel que soit l\'employeur (chapitre 10).'),
    ]),
    ('Partie 3 — Sécurité, santé et environnement', [
        ("Vrai ou faux : un presque-accident n'a pas besoin d'être signalé, puisque personne n'est blessé.", "Faux : c'est un avertissement gratuit, il faut toujours le signaler (chapitre 11)."),
        ('Quelles sont les trois étapes de la consignation ?', "Isoler, verrouiller avec son propre cadenas, vérifier (chapitre 12)."),
        ('Vrai ou faux : on peut entrer dans un espace confiné pour sauver un collègue si l\'on fait vite.', "Faux : on donne l'alerte ; seules des personnes formées, équipées et désignées entrent (chapitre 13)."),
        ("En Afrique du Sud, à partir de quel niveau de bruit les mesures d'hygiène sont-elles obligatoires ? a) 70 dB(A) · b) 82 dB(A) · c) 100 dB(A)", 'b) 82 dB(A) sur 8 heures (règl. 9.2, chapitre 14).'),
        ("Quels sont les trois réflexes en cas d'urgence ?", 'Alerter, se protéger, se rassembler (chapitre 15).'),
        ('Vrai ou faux : un suintement sur une digue de résidus se répare soi-même, avec de la terre.', 'Faux : un signe anormal sur une digue se signale tout de suite ; on ne le répare jamais soi-même (chapitre 16).'),
    ]),
    ('Partie 4 — Entrer et vivre dans la mine', [
        ('Vrai ou faux : en Guinée, le Code minier interdit le dynamitage aux personnes de moins de 18 ans.', 'Vrai (art. 147, chapitre 17).'),
        ('Vrai ou faux : un certificat obtenu dans un pays est automatiquement valable dans un autre.', 'Faux (chapitre 17).'),
        ('Que se passe-t-il, en général, le premier jour ?', 'Badge, visite médicale, induction, EPI, présentation à l\'équipe (chapitre 18).'),
        ('Vrai ou faux : les codes du travail lus autorisent expressément les postes de 12 heures.', 'Faux : les rotations reposent sur des dérogations ou des accords, à vérifier pays par pays (chapitres 9 et 19).'),
        ('Vrai ou faux : en Afrique du Sud, le shift boss a un « certificat de shift boss ».', "Faux : il est nommé et doit avoir un certificat permanent de boutefeu (chapitres 7 et 20)."),
    ]),
    ('Partie 5 — Les métiers', [
        ('Vrai ou faux : un code de classification (CNP, ESCO…) donne le droit d\'exercer un métier.', 'Faux : il décrit un métier, il ne donne aucun droit (chapitre 21, annexe B).'),
        ('Vrai ou faux : au Ghana, le manager de la mine reste personnellement responsable, même pour le personnel d\'un sous-traitant.', 'Vrai (L.I. 2182, règl. 55, chapitres 10 et 22).'),
        ('Au Ghana, combien de secondes au moins entre l\'alarme de démarrage d\'une bande transporteuse et son départ ? a) 3 · b) 10 · c) 60', 'b) 10 secondes (L.I. 2182, règl. 101, chapitre 26).'),
        ("Vrai ou faux : le cadenas de l'électricien suffit à protéger le mécanicien qui travaille sur la même machine.", 'Faux : chacun pose son propre cadenas (chapitres 12 et 27).'),
        ('Au Ghana, combien de personnes au moins dans une brigade de sauvetage ? a) 2 · b) 5 · c) 20', 'b) 5, dont un capitaine (L.I. 2182, règl. 548, chapitre 28).'),
    ]),
    ('Partie 6 — Et si c\'était toi ?', [
        ("Devant un danger grave, quelle est presque toujours la bonne réponse ?", "Arrêter l'action dangereuse, se mettre en sécurité, prévenir la personne compétente, ne pas improviser (chapitre 30)."),
        ('Vrai ou faux : une situation « principes seulement » donne la procédure technique à appliquer.', 'Faux : elle donne des principes de prudence ; la procédure exacte est celle du site (chapitre 30).'),
        ('Vrai ou faux : un signe de la main au conducteur d\'un engin suffit pour passer derrière lui.', 'Faux : on reste hors de la zone de manœuvre et on établit le contact convenu sur le site avant de bouger (situation 1).'),
        ('Vrai ou faux : si la production attend, on peut commencer et signer le permis de travail après.', 'Faux : le permis et l\'analyse de risque se font avant le travail, jamais après (situation 2, chapitre 12).'),
    ]),
]


def kit2():
    S, _ = situations()
    out = ['<!-- title: Kit 2 — Le kit du formateur HSE -->\n',
           cover(2, 'Le kit du formateur HSE', "Pour les formateurs en santé-sécurité, les chefs d'équipe et les chefs de poste qui animent des causeries.",
                 ["La trame d'une causerie sécurité de 10 minutes", "La grille d'observation d'une tâche",
                  'Un quiz par partie du livre, avec corrigé', "Les 30 situations en fiches d'animation"])]
    out.append(page('Kit 2 · Avant de commencer', 'Comment utiliser ce kit', f'''
  <div class="box simple"><span class="bt">En simple</span>
    <p>Une bonne causerie est <b>courte, concrète, liée au travail du jour</b>, et chacun peut y prendre la parole (chapitre 12). <span class="cle">Le but n'est pas de trouver un coupable, mais de comprendre et de corriger.</span></p>
  </div>
  <ul>
    <li>Les situations sont <b>fictives</b> (sites Alpha, Bêta et Gamma). Remplace-les, si tu veux, par une situation vécue sur ton site, sans nommer personne.</li>
    <li>Les situations marquées <b>Principes seulement</b> touchent à un danger mortel : elles ne donnent aucune manœuvre technique. Pour la manière de faire, renvoie toujours à la procédure de ton site et aux personnes formées.</li>
    <li>Les « éléments de réponse » reprennent le chapitre 30 : ce sont des principes de prudence, pas une procédure officielle.</li>
    <li>Termine toujours par la question : « Chez nous, qu'est-ce qui est écrit, et qui faut-il prévenir ? »</li>
  </ul>
  {MUST}
'''))
    trame = [('1 min', 'Accueil', "Tout le monde est là ? Chacun est-il apte à travailler (fatigue, malaise) ? Être apte au travail est un devoir (chapitre 14)."),
             ('2 min', 'Le danger du jour', 'Un seul sujet, lié au travail prévu aujourd\'hui : la tâche, la zone, les engins, la météo.'),
             ('3 min', 'Une situation', "Raconte une situation de ce kit ou un incident récent, sans nommer de coupable. Pose une ou deux questions."),
             ('2 min', 'La parole à l\'équipe', '« Qu\'est-ce qui pourrait mal tourner aujourd\'hui ? » Chacun peut parler ; remercie celui qui signale un danger.'),
             ('1 min', 'Les contrôles', 'Rappel des contrôles du jour : permis, consignation, EPI, zones interdites, contact avec les engins.'),
             ('1 min', 'Conclusion', 'Qui prévenir en cas de problème, et rappel : chacun peut arrêter un travail dangereux selon la règle du site.')]
    rows = ''.join(f'<tr><td><b>{a}</b></td><td><b>{b}</b></td><td>{c}</td></tr>' for a, b, c in trame)
    out.append(page('Kit 2 · Outil 1', 'La causerie sécurité de 10 minutes', f'''
  <p class="lead">Une trame possible, à adapter au format et aux horaires de ton site.</p>
  <table class="data compact"><tr><th style="width:11%">Durée</th><th style="width:20%">Étape</th><th>Ce que tu fais</th></tr>{rows}</table>
  {fill_table(['Date et poste', 'Sujet du jour', 'Présents', 'Points soulevés par l\'équipe et suite donnée'], [], ['15%', '22%', '13%', None], blank=4)}
  <p class="small">D'après les chapitres 11, 12 et 14 (causerie, culture sécurité, aptitude).</p>
'''))
    obs = ["L'analyse de risque a été faite avant de commencer.", 'Le permis de travail (si la tâche en demande un) est présent et signé.',
           'La consignation est faite : chaque intervenant a posé son propre cadenas.', 'Les EPI sont adaptés à la tâche et en bon état.',
           'La zone est balisée ; piétons et engins sont séparés.', 'Personne ne se trouve sous une charge suspendue ou sous un toit non soutenu.',
           'Les outils et les équipements sont en bon état.', 'Les communications (radio, signaux) sont claires.',
           'Les personnes sont formées et autorisées pour cette tâche.', 'Les équipes qui travaillent à côté sont connues (coactivité).']
    out.append(page('Kit 2 · Outil 2', "La grille d'observation d'une tâche", f'''
  <div class="box simple"><span class="bt">En simple</span>
    <p>On observe pour <b>apprendre ensemble</b>, pas pour punir. Préviens l'équipe, regarde, puis parle avec elle : d'abord ce qui est bien fait, ensuite ce qui peut être amélioré. <span class="cle">Si tu vois un danger grave, tu arrêtes la tâche tout de suite, selon la règle du site.</span></p>
  </div>
  {fill_table(['Tâche observée', 'Lieu', 'Équipe', 'Date'], [], ['40%', '22%', '22%', None], blank=1)}
  {fill_table(['Point observé', 'Oui', 'Non', 'Sans objet'], [[o, '☐', '☐', '☐'] for o in obs], ['70%', '10%', '10%', None])}
  {fill_table(['Ce qui est bien fait', 'Ce qui peut être amélioré', 'Ce que l\'équipe propose'], [], None, blank=2)}
  <p class="small">D'après les chapitres 10, 12 et 13 (outils de la sécurité, grands dangers, coactivité). La liste des tâches à observer et le format de la grille sont fixés par ton site.</p>
'''))
    q = ''
    for part, items in QUIZ:
        q += f'<h2>{part}</h2><ol class="quiz">' + ''.join(f'<li>{a}</li>' for a, _ in items) + '</ol>'
    c = ''
    for part, items in QUIZ:
        c += f'<h3>{part}</h3><ol class="quiz" start="1">' + ''.join(f'<li>{b}</li>' for _, b in items) + '</ol>'
    out.append(page('Kit 2 · Outil 3', 'Le quiz du livre', f'''
  <p class="lead">Un quiz par partie. Lis la question à voix haute, laisse l'équipe répondre, puis donne le corrigé et le chapitre où chercher.</p>
  {q}
'''))
    out.append(page('Kit 2 · Outil 3', 'Le corrigé du quiz', c))
    n_head = len(out)
    for s in S:
        n = s['n']
        hr = s.get('hr')
        chips = '<span class="fict">Cas fictif</span>' + ('<span class="hr">Principes seulement</span>' if hr else '') + ''.join(f'<span>{e(m)}</span>' for m in s['m'][:3])
        body = f'''<div class="anim">
  <div class="anim-h"><div class="n">{n:02d}</div><div><div class="k">{e(s['k'])}</div><h2>{e(s['t'])}</h2><div class="chips">{chips}</div></div></div>
  <div class="anim-g">
    <div><h3>Raconte</h3><p>{e(s['ctx'])}</p><h3>Demande</h3><ol>{''.join(f'<li>{e(x)}</li>' for x in s['q'])}</ol></div>
    <div><h3>Éléments de réponse</h3><p><b>{e(s['comp'])}</b></p><p class="lbl">Conduite prudente</p><ul>{''.join(f'<li>{e(x)}</li>' for x in s['go'])}</ul><p class="lbl">À ne pas faire</p><ul>{''.join(f'<li>{e(x)}</li>' for x in s['no'])}</ul><p class="lbl">À vérifier sur ton site</p><p>{e(s['ver'])}</p></div>
  </div>
</div>'''
        out.append(body + '\n')
    # Regrouper les fiches d'animation dans une section
    head = ''.join(out[:n_head])
    anims = ''.join(out[n_head:])
    return head + f'''<section class="front kit-page anims">
  <div class="kick">Kit 2 · Outil 4</div>
  <h1 class="front-title">Les 30 situations en fiches d'animation</h1>
  <p class="lead">Chaque fiche reprend une situation du chapitre 30 : le texte à raconter, les questions à poser, et les éléments de réponse. Compte 10 à 15 minutes par situation.</p>
  {anims}
  {MUST}
</section>
'''


# ====================================================================== KIT 3
def kit3():
    out = ['<!-- title: Kit 3 — Le kit du responsable -->\n',
           cover(3, 'Le kit du responsable', 'Pour les directeurs, surintendants, chefs de département et gestionnaires de contrats.',
                 ['Le tableau « qui est désigné pour quoi » (à remplir)', "La checklist d'intégration d'un sous-traitant",
                  'La matrice simple des responsabilités', 'La grille « D\'où vient cette règle ? »'])]
    fonctions = [
        ('Manager ou directeur désigné selon la loi', 'Afrique du Sud : MHSA art. 3(1)(a) ; Ghana : L.I. 2182, règl. 33-34 (ch. 7, 22)'),
        ('Responsable technique des travaux', "Côte d'Ivoire : Code minier 2014, art. 29 (ch. 7, 20)"),
        ('Chefs de poste et contremaîtres', 'Ghana : certificats (règl. 45) ; Afrique du Sud : nomination (règl. 2.15) (ch. 7, 20)'),
        ('Boutefeux et responsable des tirs', 'Afrique du Sud : règl. 4.4, 22.4 ; Ghana : L.I. 2177, règl. 21 ; RDC : annexe VIII, art. 92 (ch. 4, 24)'),
        ("Magasinier du dépôt d'explosifs", 'Ghana : L.I. 2177, règl. 143 (ch. 24)'),
        ("Machiniste d'extraction, encageur, signaleurs du puits", 'Afrique du Sud : règl. 16.83, 16.88 ; Ghana : règl. 447, 450-451 (ch. 3, 25)'),
        ('Ingénieur électricien désigné ; personnes autorisées à isoler', 'Ghana : règl. 352, 368 ; Afrique du Sud : règl. 22.16 (ch. 13, 27)'),
        ('Personnes qui délivrent les permis de travail', 'Procédure du site (ch. 12)'),
        ('Personnes qui autorisent la conduite des engins', 'Afrique du Sud : règl. 8.10.23 (ch. 17, 24, 25)'),
        ('Responsable du parc à résidus ; ingénieur de la digue', 'Ghana : règl. 269, 272 ; GISTM (volontaire) (ch. 16, 29)'),
        ('Responsable de la radioprotection (si concerné)', 'Namibie : GN 221/2011, règl. 17 (pouvoir d\'arrêt donné au responsable) ; RDC : obligation de radioprotection de l\'opérateur minier, art. 404 bis (ch. 5, 14, 28)'),
        ('Secouristes, brigade de sauvetage, équipe d\'intervention', 'Ghana : règl. 534, 548 ; Afrique du Sud : règl. 16.5, 24.7 (ch. 15, 28)'),
        ('Représentants des travailleurs et comité de sécurité', 'Seuils selon le pays (ch. 9)'),
        ('Responsable de contrat pour chaque sous-traitant', 'Organisation du site (ch. 10, 22)'),
    ]
    out.append(page('Kit 3 · Outil 1', 'Qui est désigné pour quoi, dans mon pays et sur mon site ?', f'''
  <p class="lead">Les exemples de la 2e colonne viennent des textes lus pour le livre. Ils ne valent que pour le pays cité : remplis les colonnes de droite avec la loi de ton pays et les noms de ton site.</p>
  {fill_table(['Fonction', 'Exemples lus dans le livre', 'Ce que dit la loi de mon pays (texte, article)', 'Nom sur mon site · date · validité'],
              [[f'<b>{a}</b>', f'<span class="small">{b}</span>', '', ''] for a, b in fonctions], ['22%', '30%', '24%', None])}
  <p class="small">Repères par pays : annexe C du livre. En cas de doute, demande à l'administration des mines de ton pays.</p>
'''))
    sous = ["Le contrat contient les exigences de sécurité, de formation et d'environnement du site, validées par le service HSE.",
            "Le contrat prévoit le droit d'inspecter les travaux et de les interrompre en cas de risque d'accident grave (recueil OIT 2018, § 44 d).",
            "Le sous-traitant a nommé un responsable de site ; l'exploitant a nommé un responsable de contrat.",
            "Chaque salarié du sous-traitant a suivi l'induction du site, en plus de celle de son employeur.",
            'Les formations, certificats et autorisations exigés pour chaque poste sont vérifiés (selon la loi du pays et la règle du site).',
            'Les EPI sont fournis et adaptés : on sait qui les fournit.',
            'Le sous-traitant connaît le système de permis de travail et de consignation du site.',
            "Les zones de travail, leurs responsables et les équipes voisines sont connus (coactivité).",
            'Le circuit de déclaration des incidents et presque-accidents est connu de tous.',
            'Les réunions de coordination sont planifiées.',
            'Les obligations de contenu local qui s\'appliquent (emploi, achats) sont connues.']
    out.append(page('Kit 3 · Outil 2', "La checklist d'intégration d'un sous-traitant", f'''
  <div class="box simple"><span class="bt">En simple</span>
    <p>Selon la Convention 176 de l'OIT (pour les pays qui l'ont ratifiée), l'employeur responsable de la mine coordonne la sécurité et en est le « premier responsable » (art. 12). <span class="cle">Les règles de sécurité du site s'appliquent à tous, quel que soit l'employeur</span> (chapitre 10).</p>
  </div>
  {check('Avant le démarrage des travaux', sous)}
  <div class="box verif"><span class="bt">Dans certains pays</span>
    <p>Au Ghana, le manager reste personnellement responsable, même pour le personnel d'un sous-traitant (L.I. 2182, règl. 55). En Guinée, au Mali et au Burkina Faso, les codes miniers lus soumettent les sous-traitants aux règles d'hygiène et de sécurité (Guinée art. 145 ; Mali art. 167 ; Burkina Faso art. 149).</p>
    {MUST}
  </div>
'''))
    acts = ["Induction du site", "Formation et autorisation au poste", 'Fourniture des EPI', 'Analyse de risque de la tâche',
            'Délivrance du permis de travail', 'Consignation des énergies', 'Causerie sécurité', 'Rapport d\'incident',
            'Enquête après un accident', "Déclaration à l'administration", 'Coordination de la coactivité', 'Arrêt d\'un travail dangereux']
    roles = ['Direction', 'HSE', 'Resp. de zone', 'Resp. du sous-traitant', "Chef d'équipe", 'Travailleur']
    out.append(page('Kit 3 · Outil 3', 'La matrice simple des responsabilités', f'''
  <p class="lead">Pour chaque activité, écris qui <b>R</b>éalise, qui <b>A</b>pprouve (un seul), qui est <b>C</b>onsulté et qui est <b>I</b>nformé. La matrice est vide : elle se remplit avec les procédures de ton site, pas avec ce livre.</p>
  {fill_table(['Activité'] + roles, [[f'<b>{a}</b>'] + [''] * len(roles) for a in acts], ['25%'] + [None] * len(roles))}
  <p class="small">Une case vide ou deux « A » sur une même ligne montrent un trou ou un doublon dans l'organisation : c'est là qu'il faut agir. L'arrêt d'un travail dangereux peut être un droit de chacun selon la loi du pays et la politique du site (chapitres 9 et 12).</p>
'''))
    ex = [('Traiter le risque à la source, les EPI en dernier', 'I', 'OIT, C176, art. 6', '', ''),
          ('Pas de dynamitage par une personne de moins de 18 ans en Guinée', 'P', 'Code minier, art. 147', '', ''),
          ('Vitesse maximale des véhicules légers dans la fosse', 'S', 'Procédure du site', '', ''),
          ('Contrôle du gaz avant le tir en mine de charbon souterraine', 'V', 'Selon le type de mine', '', '')]
    out.append(page('Kit 3 · Outil 4', '« D\'où vient cette règle ? »', f'''
  <div class="box simple"><span class="bt">En simple</span>
    <p>Les règles viennent de quatre étages : <b>I</b> international, <b>P</b> pays, <b>S</b> entreprise et site, <b>V</b> variante (chapitre 8). <span class="cle">Une règle du site s'applique à tous, même si elle va plus loin que la loi ; une règle du site n'est pas une loi.</span></p>
  </div>
  {fill_table(['La règle', 'I / P / S / V', 'Texte (nom, article, date)', 'Où est-elle écrite sur le site ?', 'Qui peut la changer ?'],
              [[f'<i>{a}</i>', b, c, d, f] for a, b, c, d, f in ex], ['30%', '10%', '20%', '20%', None], blank=6)}
  <p class="small">Les quatre premières lignes sont les exemples du chapitre 8.</p>
'''))
    return ''.join(out)


# ====================================================================== KIT 4
def kit4():
    out = ['<!-- title: Kit 4 — Le kit carrière -->\n',
           cover(4, 'Le kit carrière', 'Pour ceux qui cherchent un emploi dans la mine ou qui veulent évoluer.',
                 ['Lire une offre d\'emploi minière', 'La carte des parcours', 'Les certificats connus par pays', 'Un modèle de CV pour le secteur'])]
    offre = [("« Opérateur chargeuse, sous-traitant minier, Site Bêta »", "Ton employeur sera le sous-traitant, pas la compagnie minière. Demande la durée du contrat."),
             ("« Rotation selon planning du site »", "Le rythme de travail n'est pas précisé : demande-le avant de signer."),
             ("« Permis de conduire exigé ; habilitation interne à obtenir »", "Ton permis ne suffit pas : l'entreprise te formera et t'évaluera avant de te laisser conduire seul."),
             ("« Rend compte au superviseur de poste »", "C'est ton chef direct sur le terrain."),
             ("« Aptitude médicale requise »", 'Une visite médicale décidera si tu peux tenir le poste.'),
             ("« Expérience : un atout »", "Un débutant peut postuler ; l'expérience n'est pas obligatoire.")]
    rows = ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in offre)
    out.append(page('Kit 4 · Outil 1', "Lire une offre d'emploi minière", f'''
  <div class="box simple"><span class="bt">En simple</span>
    <p>Un même métier peut porter dix titres différents, souvent en anglais. <span class="cle">Regarde d'abord les tâches et les exigences, pas seulement le titre</span> (chapitre 6).</p>
  </div>
  <h2>Exemple décortiqué (offre fictive, chapitre 17)</h2>
  <table class="data compact"><tr><th style="width:42%">Ce que dit l'offre</th><th>Ce que ça veut dire pour toi</th></tr>{rows}</table>
  <h2>Pour comparer deux offres</h2>
  {fill_table(['Point à comparer', 'Offre 1', 'Offre 2'], [[f'<b>{x}</b>', '', ''] for x in [
        'Employeur (compagnie ou sous-traitant)', 'Tâches principales', 'Diplôme et années d\'expérience demandés',
        'Habilitations ou certificats exigés', 'À qui le poste rend compte', 'Nombre de personnes à encadrer', 'Rotation et durée du contrat']], ['38%', '31%', None])}
  {check('Avant de signer', ['Qui est mon employeur ?', 'Quelle est la durée de mon contrat, et que se passe-t-il quand le contrat entre mon employeur et la mine se termine ?',
                               'Quelle formation vais-je recevoir, et qui la paie ?', 'Qui fournit mes équipements de protection ?',
                               'À qui je signale un danger ?', 'Quelle est ma rotation ?'])}
  <p class="small">D'après les chapitres 6, 10 et 17.</p>
'''))
    entree = [('Produire', 'Manœuvre, aide-mineur, aide-foreur, aide-boutefeu'),
              ('Connaître le gisement', 'Échantillonneur, préparateur d\'échantillons, aide-topographe, descripteur de carottes'),
              ('Traiter', 'Manœuvre de traitement'), ('Fond', 'Lampiste, signaleur'),
              ('Expédier et stocker', 'Peseur, magasinier, cariste'), ('Maintenir', 'Graisseur, apprenti'),
              ('Servir et protéger', 'Agent de sûreté, agent de camp, cuisinier, agent de blanchisserie'), ('Environnement', 'Agent de pépinière')]
    rows = ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td></tr>' for a, b in entree)
    out.append(page('Kit 4 · Outil 2', 'La carte des parcours', f'''
  <h2>Monter : une progression fréquente en production</h2>
  <div class="parcours"><div><b>Aide</b><span>manœuvre, aide-mineur, aide-foreur</span></div><div><b>Opérateur</b><span>mineur, conducteur d'engins, foreur</span></div><div><b>Chef d'équipe</b><span>contremaître, foreman</span></div><div><b>Chef de poste</b><span>shift boss, superviseur de quart</span></div><div><b>Surintendant</b><span>chef de département</span></div></div>
  <p class="small">Les noms et le nombre de marches changent selon l'entreprise, le pays et la taille du site (chapitre 20).</p>
  <h2>Changer de côté : quelques évolutions possibles</h2>
  <ul><li>Conducteur d'engins → formateur.</li><li>Mécanicien → planificateur de la maintenance.</li><li>Échantillonneur → technicien de laboratoire.</li><li>Opérateur → service HSE.</li></ul>
  <p>Ces passages demandent souvent une formation complémentaire (chapitre 20).</p>
  <h2>Entrer : les postes d'entrée repérés</h2>
  <table class="data compact"><tr><th style="width:28%">Domaine</th><th>Postes d'entrée</th></tr>{rows}</table>
  <p class="small">Liste indicative (chapitre 17), ni complète ni garantie pour un site donné. Certains postes ont un âge minimum fixé par la loi.</p>
  {fill_table(['Mon poste aujourd\'hui', 'Le poste que je vise', 'Formation ou certificat à obtenir', 'Qui peut m\'aider'], [], None, blank=2)}
'''))
    cert = [('Afrique du Sud', "Boutefeu : certificat reconnu par l'État, selon la classe de mine. Machiniste d'extraction et encageur : certificats d'État. Conducteur d'engins : licence interne délivrée par l'employeur, avec date d'expiration (règl. 8.10.23). Premiers secours renouvelés au plus tous les 3 ans. Encadrement : le shift boss est nommé et doit avoir un certificat permanent de boutefeu ; certificats d'État de directeur de mine et de surveillant (MMCC, MOCC)."),
            ('Ghana', "Boutefeu : certificat de compétence de 5 ans au plus (L.I. 2177, règl. 21). Machiniste d'extraction : certificat et visite médicale au moins tous les 6 mois (L.I. 2182, règl. 450-451). Conducteurs : « competent drivers » (règl. 97). Chef de poste et contremaître : certificat (règl. 45), avec premiers secours, boutefeu, examen et certificat médical ; brigade de sauvetage et 45 ans au plus pour le chef de poste."),
            ('RDC', 'Tir réservé à des boutefeux « compétents et certifiés » (Règlement minier, annexe VIII, art. 92).'),
            ("Côte d'Ivoire", "Responsable technique des travaux : au moins 7 ans d'expérience (Code minier 2014, art. 29)."),
            ('Guinée, Mali, Burkina Faso, Sénégal', "Les codes miniers lus fixent surtout des âges, des autorisations ou renvoient à des textes d'application. Renseigne-toi auprès de l'administration des mines.")]
    rows = ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td></tr>' for a, b in cert)
    out.append(page('Kit 4 · Outil 3', 'Les certificats connus par pays', f'''
  <div class="box simple"><span class="bt">En simple</span>
    <p><span class="cle">Un certificat d'un pays n'est pas automatiquement valable dans un autre pays.</span> Et dans les deux pays dont les textes détaillés ont été lus (Afrique du Sud, Ghana), pour conduire un engin ou une grue, c'est l'employeur qui atteste ta compétence, pas l'État (chapitre 17).</p>
  </div>
  <table class="data compact"><tr><th style="width:22%">Pays</th><th>Ce que disent les textes lus</th></tr>{rows}</table>
  <p class="small">D'après les chapitres 17 et 20 et l'annexe C. Les textes peuvent avoir changé : vérifie auprès de l'administration des mines de ton pays.</p>
  {MUST}
  {fill_table(['Mes certificats et attestations', 'Délivré par', 'Date', 'Valable jusqu\'au'], [], ['40%', '25%', '15%', None], blank=5)}
'''))
    out.append(page('Kit 4 · Outil 4', 'Un modèle de CV pour le secteur minier', f'''
  <div class="danger"><div class="dh">À lire avant de remplir</div>
    <p>Ce modèle t'aide à présenter ton parcours ; il <b>ne garantit aucune embauche</b>. Écris seulement ce qui est vrai : un faux certificat met des vies en danger. <b>Ne mets jamais d'informations confidentielles</b> sur un ancien employeur (chiffres internes, incidents, documents) : décris tes tâches et tes compétences, pas les secrets de l'entreprise.</p>
  </div>
  <div class="cv">
    <div class="cv-b"><h3>1. Identité</h3><p>Nom, prénom · téléphone · adresse électronique · ville et pays · langues parlées (français, anglais, langues locales).</p>{lignes(2)}</div>
    <div class="cv-b"><h3>2. Le poste que je vise</h3><p>Un titre clair, avec les autres noms possibles (par exemple « conducteur de tombereau / haul truck operator »).</p>{lignes(1)}</div>
    <div class="cv-b"><h3>3. Certificats, habilitations et formations sécurité</h3><p>Pour chacun : le nom exact, qui l'a délivré, le pays, la date et la fin de validité. Ajoute les inductions, le secourisme et les formations au poste.</p>{lignes(3)}</div>
    <div class="cv-b"><h3>4. Expérience</h3><p>Pour chaque poste : dates, employeur (compagnie ou sous-traitant), type de site (ciel ouvert, fond, usine, port…), minerai, tâches principales, engins ou équipements utilisés.</p>{lignes(4)}</div>
    <div class="cv-b"><h3>5. Formation scolaire et professionnelle</h3><p>Diplômes, écoles, stages, apprentissage.</p>{lignes(2)}</div>
    <div class="cv-b"><h3>6. Références</h3><p>Un ancien chef ou formateur qui accepte d'être contacté (demande-lui d'abord son accord).</p>{lignes(1)}</div>
  </div>
  {check('Avant d\'envoyer', ['Les tâches et les exigences de l\'offre se retrouvent dans mon CV.', 'Chaque certificat a sa date et sa validité.',
                              "J'ai joint une copie de mes certificats et attestations, et je garde les originaux.", "Mon CV ne contient aucune information confidentielle d'un ancien employeur."])}
  <p class="small">D'après les chapitres 6, 17 et 20 (lire une offre, garder un dossier de carrière).</p>
'''))
    return ''.join(out)


if __name__ == '__main__':
    kits = {'kit-1-carnet-du-nouveau.html': kit1(), 'kit-2-formateur-hse.html': kit2(),
            'kit-3-responsable.html': kit3(), 'kit-4-carriere.html': kit4()}
    for name, content in kits.items():
        with open(os.path.join(OUTDIR, name), 'w', encoding='utf-8') as fh:
            fh.write(content)
        print('écrit', name, len(content))
