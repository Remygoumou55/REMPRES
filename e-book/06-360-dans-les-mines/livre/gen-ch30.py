# Génère src/d0-ch30.html (Partie 6, chapitre 30). Usage : python3 gen-ch30.py src/d0-ch30.html
import html, sys
OUT = sys.argv[1]
SITES = {'A': "Site Alpha · or · ciel ouvert", 'Au': "Site Alpha · usine d'or", 'B': "Site Bêta · bauxite · rail et port",
         'Bp': "Site Bêta · port", 'G': "Site Gamma · souterrain"}
S = []
def s(**k): S.append(k)

s(n=1, k="Circulation engins-piétons", t="Le camion qui ne te voit pas", site='A', hr=False,
  m=["Conducteur de tombereau", "Manœuvre", "Signaleur"],
  ctx="Poste de jour, dans la fosse. Mariam, nouvelle aide-échantillonneuse, doit apporter des sacs à un collègue de l'autre côté de la zone de chargement. Un tombereau recule vers la pelle. Le chemin le plus court passe derrière lui.",
  dan="Le conducteur ne voit pas ce qui se passe juste derrière et sur les côtés de son engin. Un piéton peut être écrasé sans que le conducteur s'en rende compte.",
  comp="« Je le vois, donc il me voit » est faux. Un très gros engin a de grands angles morts. Le piéton est toujours le plus faible.",
  go=["Ne pas entrer dans la zone de manœuvre d'un engin.", "S'arrêter à distance et attendre.", "Établir le contact avec le conducteur (radio ou signe convenu sur le site) avant de bouger.", "Passer par le chemin prévu, même s'il est plus long."],
  prev="Le chef d'équipe, le signaleur ou le dispatch si un piéton doit traverser ; l'agent HSE pour déclarer un presque-accident.",
  no=["Passer derrière ou entre des engins en mouvement.", "Faire un signe de la main et supposer qu'il a été vu.", "Courir pour « gagner du temps »."],
  cons="Blessure grave ou mort. Arrêt du chantier, enquête, choc pour le conducteur et pour l'équipe.",
  prevn="Plan de circulation qui sépare piétons et engins ; formation aux angles morts dès l'induction ; règles de contact claires ; déclaration des presque-accidents.",
  var="Certains sites interdisent tout piéton dans la fosse sans véhicule ou sans accompagnement. D'autres équipent les engins de caméras ou de détecteurs.",
  ver="Les distances minimales autour des engins, les mots et signes de contact, les zones interdites aux piétons.",
  q=["Sur ton site, comment un piéton établit-il le contact avec un conducteur ?", "Où sont les angles morts du plus gros engin de ton site ?", "Pourquoi le chemin le plus court est-il souvent le plus dangereux ?"])

s(n=2, k="Pression de production · pannes et maintenance", t="« On n'a pas le temps de faire le permis »", site='A', hr=False,
  m=["Mécanicien d'engins", "Superviseur de maintenance"],
  ctx="Un tombereau est en panne au bord de la fosse et la production attend. Seydou, mécanicien chez le sous-traitant, arrive. Son superviseur lui dit : « Commence, le permis arrive, on le signera après. »",
  dan="Sans permis ni consignation, personne n'a vérifié que l'engin ne peut pas bouger, démarrer ou relâcher une pression. Un autre collègue peut aussi le remettre en marche sans savoir que Seydou est dessous.",
  comp="Le permis et la consignation ne sont pas des papiers : ce sont les étapes qui garantissent que l'énergie est coupée et que tout le monde est au courant.",
  go=["Attendre le permis avant de commencer.", "Consigner l'engin et poser son propre cadenas.", "Vérifier que rien ne peut bouger ou démarrer.", "Expliquer calmement pourquoi on attend."],
  prev="Le superviseur ; s'il insiste, son propre chef ou l'agent HSE, selon les règles du site.",
  no=["Commencer « juste le démontage » en attendant le papier.", "Signer un permis après coup.", "Se cacher derrière « c'est le chef qui a dit »."],
  cons="Écrasement, brûlure, mort. Pour le sous-traitant : enquête, perte du contrat possible.",
  prevn="Planning qui compte le temps du permis ; superviseurs formés à ne jamais demander de raccourci ; retour d'expérience partagé avec les sous-traitants (chapitre 10).",
  var="Sur certains sites, le permis se fait sur tablette ; sur d'autres, la consignation de l'engin suffit pour une petite intervention. La règle exacte est celle du site.",
  ver="Quels travaux demandent un permis, qui le signe, et comment consigner chaque type d'engin.",
  q=["Qu'est-ce qui peut bouger ou démarrer sur un engin « en panne » ?", "Comment dire non à un chef sans conflit ?", "Combien de minutes prend vraiment un permis sur ton site ?"])

s(n=3, k="Incidents et presque-accidents", t="Le presque-accident que personne ne veut déclarer", site='A', hr=False,
  m=["Conducteur d'engins", "Conducteur de véhicule léger", "Chef d'équipe"],
  ctx="Un pick-up s'arrête sans appel radio dans l'angle mort d'une pelle. Le godet passe à un mètre de la cabine. Personne n'est blessé. Le conducteur du pick-up dit : « Rien ne s'est passé, on n'en parle pas. »",
  dan="La même erreur se répétera. La prochaine fois, le godet ne passera peut-être pas à côté.",
  comp="Un presque-accident est un avertissement gratuit. Le déclarer ne veut pas dire accuser quelqu'un : cela sert à corriger la règle ou l'organisation.",
  go=["Arrêter les engins et mettre la zone en sécurité.", "Déclarer le presque-accident le jour même, selon la règle du site.", "Raconter les faits, sans accuser.", "Proposer une idée pour éviter qu'il recommence."],
  prev="Le chef d'équipe et le dispatch tout de suite ; l'agent HSE pour la déclaration.",
  no=["Se mettre d'accord pour se taire.", "Déclarer en cachant le rôle de chacun.", "Se moquer de celui qui déclare."],
  cons="Si rien n'est dit : un accident grave plus tard. Si l'on découvre le silence : perte de confiance, sanctions possibles selon le site.",
  prevn="Une culture où l'on remercie ceux qui déclarent ; des règles radio simples ; un retour aux équipes sur ce qui a été changé (chapitres 11 et 12).",
  var="Certains sites ont une carte ou une application pour déclarer, parfois sans donner son nom.",
  ver="Comment et à qui déclarer un presque-accident, et dans quel délai.",
  q=["Pourquoi les gens hésitent-ils à déclarer un presque-accident ?", "Que fait ton site d'une déclaration ?", "Comment remercier celui qui déclare ?"])

s(n=4, k="Engins et équipements", t="Le pneu qui chauffe", site='A', hr=True,
  m=["Pneumaticien", "Conducteur de tombereau"],
  ctx="En fin de cycle, le conducteur d'un tombereau sent une odeur de caoutchouc brûlé. Un frein semble bloqué. Le pneumaticien entend l'appel radio et veut aller voir de près.",
  dan="Un pneu géant en surchauffe peut prendre feu ou exploser. Le recueil de l'OIT (2018, § 414) avertit que des débris peuvent être projetés à des centaines de mètres.",
  comp="Un pneu chaud ne se « regarde » pas de près. Le danger dure après l'arrêt de l'engin.",
  go=["Le conducteur s'arrête dans un endroit sûr, à l'écart, et prévient le dispatch.", "Tout le monde s'éloigne et la zone est balisée.", "On attend la décision des personnes compétentes, selon la consigne du site."],
  prev="Le dispatch, le chef de poste, l'équipe d'intervention et l'atelier pneus.",
  no=["S'approcher pour toucher ou regarder le pneu.", "Garer l'engin près d'un atelier, d'un bureau ou d'autres engins.", "Repartir « pour finir le cycle »."],
  cons="Explosion, incendie, fumées toxiques, blessures graves ou mort, même à grande distance.",
  prevn="Contrôle des freins et des pneus ; règles d'éloignement connues de tous ; exercices avec l'équipe d'intervention.",
  var="La distance de sécurité et le temps d'attente sont fixés par la procédure du site.",
  ver="La distance d'exclusion autour d'un pneu chaud, l'endroit où garer l'engin, qui décide de la fin de l'alerte.",
  q=["Pourquoi le danger continue-t-il après l'arrêt de l'engin ?", "Où ton site veut-il qu'on gare un engin dont le pneu chauffe ?", "Qui décide que la zone est de nouveau sûre ?"])

s(n=5, k="Fatigue et conditions de travail", t="Onzième nuit de rotation", site='B', hr=False,
  m=["Conducteur de train minier", "Dispatcheur / régulateur"],
  ctx="Le conducteur du train de minerai fait sa onzième nuit de suite. Deux collègues sont malades. Vers 3 heures, il sent ses yeux se fermer aux commandes. Le régulateur lui demande de faire un aller-retour de plus.",
  dan="Un conducteur qui s'endort ne voit pas un signal, un passage à niveau ou une personne sur la voie.",
  comp="La fatigue n'est pas une faiblesse : c'est un danger comme un autre. Le dire est un acte de sécurité (chapitre 14).",
  go=["Arrêter le train dans un endroit sûr, selon la consigne.", "Dire clairement au régulateur et au chef qu'on n'est pas en état.", "Demander une relève ou une pause."],
  prev="Le régulateur et le chef de poste ; plus tard, le service RH ou santé si la fatigue revient souvent.",
  no=["Prendre des produits « pour tenir ».", "Repartir en espérant que ça passe.", "Cacher la fatigue pour ne pas déranger."],
  cons="Déraillement, collision, personne heurtée sur la voie, mort.",
  prevn="Plannings qui respectent le repos prévu par la loi et le site ; remplaçants prévus ; repos de qualité au camp (chapitre 19).",
  var="Certains sites suivent la fatigue avec des appareils ou des questionnaires. Les durées de rotation dépendent de la loi du pays et des accords.",
  ver="La durée maximale de travail et de conduite, qui prévenir en cas de fatigue, où s'arrêter en sécurité.",
  q=["Quels signes montrent qu'on commence à s'endormir ?", "Comment ton site remplace-t-il un conducteur fatigué ?", "Pourquoi est-il difficile de dire « je ne suis pas en état » ?"])

s(n=6, k="Conflits et relations hiérarchiques", t="Le chef dit « continue », l'électricien dit « stop »", site='G', hr=True,
  m=["Chef de poste", "Électricien de mine", "Mineur"],
  ctx="Au fond, l'électricien trouve un câble d'alimentation abîmé près d'un chantier. Il veut faire couper le courant. Le chef de poste répond : « On finit la volée d'abord, tu répareras après. »",
  dan="Un câble abîmé peut électrocuter quelqu'un ou mettre le feu, au fond où l'on évacue difficilement.",
  comp="Le chef de poste dirige le travail, mais l'électricien est le spécialiste du danger électrique. Sur un danger grave, on s'arrête d'abord, et on règle le désaccord ensuite.",
  go=["Arrêter le travail près du câble.", "Faire isoler le câble par une personne autorisée et baliser la zone.", "Prévenir le supérieur des deux.", "Noter les faits."],
  prev="L'ingénieur électricien ou le superviseur électrique, le supérieur du chef de poste, l'agent HSE.",
  no=["Laisser les mineurs travailler près du câble.", "Réparer en vitesse, sous tension.", "Transformer le désaccord en dispute devant l'équipe."],
  cons="Électrocution, incendie au fond, évacuation, mort.",
  prevn="Règle écrite : qui peut arrêter un travail pour un danger électrique ; formation commune des chefs et des électriciens.",
  var="Le droit de se retirer d'un danger grave dépend de la loi du pays (chapitre 9) ; les règles d'autorité dépendent du site.",
  ver="Qui peut demander l'arrêt pour un danger électrique, et à qui faire appel en cas de désaccord.",
  q=["Qui a le dernier mot sur un danger électrique sur ton site ?", "Comment dire stop à un chef sans l'humilier ?", "Pourquoi le fond rend-il un câble abîmé encore plus dangereux ?"])

s(n=7, k="Sécurité · explosifs", t="Un raté signalé après le tir", site='A', hr=True,
  m=["Boutefeu", "Conducteur de pelle", "Chef de poste"],
  ctx="Après un tir, le conducteur de pelle commence à charger. Dans le tas, il voit un bout de fil et un cylindre qui ressemble à une charge non explosée. Le chef de poste veut qu'il continue « en faisant attention ».",
  dan="Un explosif qui n'a pas sauté peut exploser si on le frappe, l'écrase ou le soulève.",
  comp="Seules les personnes autorisées s'occupent d'un raté, avec la procédure du site. Les autres s'arrêtent et s'éloignent.",
  go=["Arrêter la pelle tout de suite et ne rien toucher.", "S'éloigner et empêcher l'accès à la zone.", "Prévenir le boutefeu et le chef de poste.", "Attendre la fin de l'alerte donnée par la personne compétente."],
  prev="Le boutefeu, le chef de poste, le dispatch.",
  no=["Continuer à charger « doucement ».", "Ramasser ou déplacer la charge.", "Cacher le raté pour ne pas arrêter la production."],
  cons="Explosion, blessures graves ou mort, destruction de l'engin.",
  prevn="Contrôle après tir ; signalement immédiat ; formation de tous à reconnaître un raté (chapitre 24).",
  var="Les distances et la façon de traiter un raté sont fixées par la loi du pays et le site, et réservées au personnel certifié.",
  ver="Les signes d'un raté, qui prévenir, et la zone à laisser libre.",
  q=["À quoi peut ressembler un raté dans un tas ?", "Qui a le droit de s'en occuper sur ton site ?", "Pourquoi la pression du chiffre est-elle dangereuse ici ?"])

s(n=8, k="Chute de terrain", t="Le toit qui « parle »", site='G', hr=True,
  m=["Mineur", "Boulonneur", "Chef d'équipe"],
  ctx="Au fond, en fin de poste, l'équipe entend des craquements au-dessus du chantier. De petits morceaux tombent. Il reste une heure de travail pour finir la volée.",
  dan="Des bruits et de petites chutes peuvent annoncer la chute d'un bloc ou d'une partie du toit.",
  comp="Un toit qui parle avertit. On ne reste jamais sous un toit non soutenu ou douteux.",
  go=["Sortir de la zone tout de suite, vers une zone sûre.", "Empêcher l'accès et prévenir le chef.", "Ne revenir que quand une personne compétente déclare la zone sûre."],
  prev="Le chef d'équipe, le chef de poste, la géotechnique.",
  no=["Finir « vite » la tâche.", "Purger seul, sans y être formé et autorisé.", "Passer sous un bloc qui sonne creux."],
  cons="Écrasement, mort, équipe bloquée derrière un éboulement.",
  prevn="Contrôle du toit à chaque prise de poste ; soutènement selon le plan ; déclaration des signes inquiétants (chapitre 13).",
  var="La façon d'examiner et de purger le toit dépend du site et de la roche.",
  ver="Les signes à signaler, qui examine le toit, et qui autorise le retour.",
  q=["Quels bruits ou signes t'inquiéteraient au fond ?", "Qui décide du retour dans la zone ?", "Pourquoi la fin du poste est-elle un moment à risque ?"])

s(n=9, k="Gaz et ventilation", t="Maux de tête après le tir au fond", site='G', hr=True,
  m=["Mineur", "Agent de ventilation"],
  ctx="Après un tir, deux mineurs reviennent au chantier plus tôt que prévu. Ils ont mal à la tête et se sentent faibles.",
  dan="Les fumées de tir contiennent des gaz toxiques. Mal de tête et faiblesse peuvent en être les premiers signes.",
  comp="On ne retourne au front qu'après le temps d'aérage et les contrôles prévus. On n'entre pas dans un air dangereux, même pour aider un collègue : seules les équipes de sauvetage formées et équipées y vont.",
  go=["Sortir vers l'air frais, dans le sens prévu.", "Prévenir le chef de poste.", "Faire mesurer l'air depuis une zone sûre et interdire la zone.", "Faire voir les personnes par le service médical."],
  prev="Le chef de poste, l'agent d'aérage, l'infirmerie.",
  no=["Rester « pour finir ».", "Entrer dans la zone pour chercher un collègue : on donne l'alerte, et seule l'équipe de sauvetage y va.", "Croire que l'odeur suffit à juger le danger."],
  cons="Intoxication, perte de connaissance, mort.",
  prevn="Respect des temps de retour après tir ; contrôle de l'air ; formation aux signes d'intoxication (chapitre 25).",
  var="Le temps d'attente et les appareils de mesure dépendent du site et de la loi.",
  ver="Le temps d'attente après tir, qui mesure l'air, et la consigne si quelqu'un se sent mal.",
  q=["Pourquoi ne faut-il pas aller chercher un collègue dans un air dangereux ?", "Combien de temps attend-on après un tir sur ton site ?", "Quels signes doivent t'alerter ?"])

s(n=10, k="Espace confiné", t="Nettoyer l'intérieur d'une cuve", site='Au', hr=True,
  m=["Opérateur d'usine", "Mécanicien de maintenance industrielle", "Agent HSE"],
  ctx="Pendant un arrêt de l'usine, le chef demande à un opérateur d'entrer dans une cuve vide pour la nettoyer, « vite, avant le redémarrage ». La cuve a contenu une solution de procédé.",
  dan="Dans une cuve, l'air peut manquer d'oxygène ou contenir un gaz toxique, même si elle paraît vide et propre.",
  comp="Dans un espace confiné, celui qui entre pour sauver une victime peut devenir lui-même une victime (chapitre 13).",
  go=["Ne pas entrer sans permis d'espace confiné.", "Exiger la consignation, la vidange, la mesure de l'air et un surveillant à l'extérieur.", "Connaître le plan de secours avant d'entrer."],
  prev="Le chef de quart, l'agent HSE, l'émetteur des permis.",
  no=["Entrer « juste une minute ».", "Entrer pour secourir quelqu'un qui s'est effondré : on donne l'alerte.", "Souder sur la cuve sans savoir ce qu'elle a contenu."],
  cons="Asphyxie, intoxication, mort d'une ou plusieurs personnes.",
  prevn="Liste des espaces confinés ; permis obligatoire ; formation des entrants et des surveillants (chapitre 13).",
  var="Les règles d'espace confiné et les appareils de mesure dépendent du site.",
  ver="La liste des espaces confinés, le permis, et qui peut secourir.",
  q=["Quels espaces confinés existent sur ton site ?", "Pourquoi une cuve « vide » peut-elle tuer ?", "Que fait le surveillant si l'entrant s'effondre ?"])

s(n=11, k="Pannes et maintenance · consignation", t="Le cadenas qui manque", site='B', hr=True,
  m=["Mécanicien de maintenance industrielle", "Opérateur de convoyeur"],
  ctx="Un mécanicien doit changer un rouleau sur un convoyeur. Au tableau de consignation, il voit son cadenas et celui de l'électricien, mais pas celui de l'opérateur du convoyeur, qui est parti en pause.",
  dan="Si quelqu'un ne sait pas qu'on travaille sur la bande, il peut la remettre en marche. Le mécanicien serait happé.",
  comp="Chaque intervenant pose son propre cadenas, et tous les cadenas prévus par la procédure doivent être en place avant de commencer. S'il en manque un, quelqu'un peut ignorer qu'on travaille sur la bande (chapitre 12).",
  go=["Ne pas commencer.", "Faire poser tous les cadenas prévus par la procédure.", "Vérifier que la bande ne peut pas démarrer, selon la procédure.", "Commencer seulement après."],
  prev="L'opérateur, le chef de quart, le superviseur de maintenance.",
  no=["Commencer « parce que l'électricien a coupé et que mon cadenas est posé ».", "Retirer ou poser le cadenas d'un autre.", "Travailler sur une bande juste « arrêtée »."],
  cons="Happement, amputation, mort.",
  prevn="Procédure claire de consignation de groupe ; tableau visible ; vérification de l'absence d'énergie ; formation de tous.",
  var="Certains sites utilisent une boîte de consignation de groupe ; les règles exactes sont celles du site.",
  ver="La procédure de consignation de groupe et qui doit poser son cadenas.",
  q=["Pourquoi un seul cadenas manquant suffit-il pour ne pas commencer ?", "Comment ton site gère-t-il la consignation à plusieurs ?", "Que faire si un cadenas reste oublié en fin de poste ?"])

s(n=12, k="Produits dangereux", t="L'alarme gaz de la zone cyanure", site='Au', hr=True,
  m=["Préparateur de réactifs", "Opérateur de salle de contrôle"],
  ctx="Dans l'usine, l'alarme gaz de la zone de préparation du cyanure se déclenche. Un collègue dit : « C'est sûrement une fausse alarme, je vais voir. »",
  dan="Le cyanure peut dégager un gaz mortel. On ne peut pas savoir à l'œil si l'alarme est vraie.",
  comp="Une alarme gaz se traite comme vraie. Personne ne va « voir » : seule l'équipe formée et équipée intervient.",
  go=["Appliquer la procédure d'urgence et évacuer dans le sens prévu.", "Prévenir la salle de contrôle et l'équipe d'intervention.", "Se rassembler au point prévu et se faire compter."],
  prev="La salle de contrôle, le chef de quart, l'équipe d'intervention, l'infirmerie.",
  no=["Aller vérifier sans équipement.", "Couper l'alarme parce qu'elle « sonne souvent ».", "Rester dans la zone pour finir une tâche."],
  cons="Intoxication grave, mort, pollution.",
  prevn="Entretien des détecteurs ; exercices réguliers ; secouristes formés au cyanure (au Ghana, le certificat de secourisme cyanure est valable 12 mois, renouvelable après de nouveaux tests : règl. 222).",
  var="Les procédures dépendent de l'usine ; le Code international du cyanure est volontaire.",
  ver="Le sens d'évacuation, le point de rassemblement, et les secouristes formés au cyanure.",
  q=["Pourquoi traite-t-on toute alarme comme vraie ?", "Où est ton point de rassemblement ?", "Qui est formé au secourisme cyanure sur ton site ?"])

s(n=13, k="Environnement · résidus", t="La fissure sur la digue", site='A', hr=True,
  m=["Opérateur de parc à résidus", "Technicien de surveillance environnementale"],
  ctx="Pendant sa ronde, l'opérateur du parc à résidus voit une fissure nouvelle sur la digue et de l'eau trouble qui suinte au pied. Hier, il n'y avait rien.",
  dan="Une fissure et un suintement peuvent être les signes d'un problème de stabilité. Une rupture de digue peut tuer bien au-delà du site.",
  comp="Ce n'est pas à toi de juger si c'est grave : c'est aux ingénieurs. Ton travail est de signaler vite et précisément.",
  go=["S'éloigner de la zone.", "Prévenir tout de suite le superviseur par radio.", "Donner l'endroit exact, l'heure, et prendre une photo si c'est sans danger et si le site l'autorise.", "Suivre le plan d'alerte du site."],
  prev="Le superviseur du parc, l'ingénieur responsable du parc, l'environnement.",
  no=["Attendre la fin de la ronde pour en parler.", "Reboucher la fissure soi-même.", "Penser « ce n'est rien » et ne rien dire."],
  cons="Rupture, coulée de résidus, morts, pollution des rivières et des villages.",
  prevn="Rondes régulières ; liste des signes à signaler ; protection de ceux qui signalent (GISTM, exigence 11.5) ; plan d'alerte connu des villages (chapitre 16).",
  var="Les signes à surveiller et le plan d'alerte dépendent de la digue et de la loi du pays.",
  ver="Les signes à signaler, à qui, et le plan d'alerte.",
  q=["Quels signes d'une digue faut-il signaler ?", "Pourquoi faut-il signaler même un petit changement ?", "Comment les villages en aval sont-ils prévenus ?"])

s(n=14, k="Environnement et pollution", t="L'eau trouble qui part vers la rivière", site='B', hr=False,
  m=["Technicien de surveillance environnementale", "Technicien d'exhaure"],
  ctx="Après une forte pluie, un pompiste d'exhaure voit de l'eau boueuse déborder d'un bassin et couler vers la rivière. Plus bas, des pêcheurs se plaignent déjà au technicien environnement.",
  dan="Une eau chargée de boue ou de produits peut polluer la rivière que les villages utilisent.",
  comp="Une pollution se signale tout de suite : plus vite on agit, moins le mal est grand. Les voisins sont souvent nos familles.",
  go=["Prévenir tout de suite le chef et l'environnement.", "Arrêter la pompe si la consigne le prévoit.", "Noter l'heure, l'endroit, et faire des prélèvements selon le plan.", "Écouter les pêcheurs sans rien promettre."],
  prev="Le chef, le service environnement, les relations communautaires.",
  no=["Laisser couler en attendant la fin de la pluie.", "Promettre une indemnisation.", "Changer ou cacher un résultat de mesure."],
  cons="Pollution, conflits avec les villages, sanctions de l'État, perte de confiance.",
  prevn="Bassins bien dimensionnés et entretenus ; surveillance de l'eau ; plan pour la saison des pluies (chapitre 16).",
  var="Les limites de rejet dépendent de la loi du pays et du permis environnemental du site.",
  ver="Où va chaque eau, qui prévenir, et les limites du permis.",
  q=["Où va l'eau de pluie de ton site ?", "Que dire aux habitants qui se plaignent ?", "Pourquoi ne faut-il jamais modifier un résultat ?"])

s(n=15, k="Communautés", t="La route bloquée par les habitants", site='B', hr=False,
  m=["Agent de liaison communautaire", "Agent de sûreté", "Directeur de site"],
  ctx="Un matin, des habitants bloquent la route du site avec des pierres. Ils se plaignent de la poussière des camions. Les bus du personnel sont arrêtés. Des agents de sûreté sont sur place.",
  dan="La tension peut monter : blessés, violences, et une crise durable avec le village.",
  comp="Les habitants ont souvent une vraie raison de se plaindre. Le dialogue est confié aux personnes prévues ; la sûreté protège sans violence.",
  go=["Rester calme et ne pas forcer le passage.", "Prévenir son chef et les relations communautaires.", "Laisser la direction et la liaison communautaire dialoguer.", "Noter les faits."],
  prev="Le chef de la sûreté, la liaison communautaire, Mme Keïta, directrice du site.",
  no=["Insulter, menacer ou pousser.", "Promettre quelque chose au nom de l'entreprise.", "Filmer les gens pour se moquer."],
  cons="Blessures, conflit long, arrêt du site, atteinte aux droits des habitants.",
  prevn="Arrosage des pistes ; mécanisme de plaintes qui répond vite ; dialogue régulier avec les villages (chapitre 16) ; sûreté formée au respect des droits humains.",
  var="Les règles sur la sûreté et les forces publiques dépendent du pays et de l'entreprise.",
  ver="Qui parle aux habitants, comment se fait une plainte, et les consignes de la sûreté.",
  q=["Pourquoi les habitants bloquent-ils la route ?", "Qui a le droit de parler au nom du site ?", "Comment la sûreté peut-elle protéger sans violence ?"])

s(n=16, k="Sous-traitance et coordination des travaux", t="Le sous-traitant qui n'a pas eu l'induction", site='A', hr=False,
  m=["Gestionnaire de contrats", "Agent HSE"],
  ctx="Une petite entreprise arrive pour réparer une clôture près de la fosse. Ses ouvriers commencent tout de suite : ils n'ont pas suivi l'induction du site, et l'un d'eux n'a pas de casque.",
  dan="Des personnes qui ne connaissent ni les règles ni les dangers du site sont près des engins et du bord de la fosse.",
  comp="Les règles du site, dont l'induction, s'appliquent à tous, quel que soit l'employeur (chapitre 10). Le gestionnaire du contrat fait inscrire ces exigences dans le contrat ; qui contrôle l'induction sur le terrain dépend du site.",
  go=["Arrêter poliment le travail.", "Faire sortir l'équipe de la zone dangereuse.", "Organiser l'induction et fournir les EPI.", "Reprendre après."],
  prev="Le gestionnaire du contrat, l'agent HSE, le chef de l'entreprise sous-traitante.",
  no=["Laisser faire « parce que ce n'est que pour une heure ».", "Crier sur les ouvriers au lieu de parler à leur chef.", "Oublier de prévenir le gestionnaire du contrat."],
  cons="Accident grave ; responsabilité de l'exploitant et du sous-traitant ; arrêt du chantier.",
  prevn="Accueil des sous-traitants vérifié au portail ; contrats qui exigent l'induction ; contrôle à l'arrivée.",
  var="Certains sites bloquent le badge tant que l'induction n'est pas faite.",
  ver="Qui contrôle l'induction des sous-traitants et comment.",
  q=["Qui est responsable de l'induction d'un sous-traitant ?", "Comment arrêter un travail sans humilier ?", "Que contrôle ton portail ?"])

s(n=17, k="Sous-traitance et coordination des travaux", t="Deux équipes au même endroit, sans se parler", site='G', hr=False,
  m=["Mineur", "Électricien de mine", "Équipe d'un sous-traitant"],
  ctx="Au fond, une équipe de mineurs prépare un chantier. Dans la même galerie, une équipe sous-traitante installe des tuyaux, et un électricien déplace un câble. Personne n'a parlé aux autres.",
  dan="Le travail d'une équipe crée un danger pour l'autre : engin qui recule, câble remis sous tension, charge qui tombe.",
  comp="Quand deux équipes travaillent au même endroit, leur travail doit être coordonné, par exemple par le chef de poste ou par le permis de travail, selon le site (chapitre 10).",
  go=["S'arrêter et aller parler aux autres équipes.", "Prévenir le chef de poste.", "Attendre qu'il organise qui fait quoi, et dans quel ordre."],
  prev="Le chef de poste, le superviseur du sous-traitant, l'électricien.",
  no=["Continuer chacun de son côté.", "Supposer que « quelqu'un a organisé ».", "Déplacer le matériel des autres sans leur dire."],
  cons="Électrocution, écrasement, chute d'objet, accident entre équipes.",
  prevn="Planning commun ; permis qui signale les autres travaux ; causerie commune au début du poste.",
  var="Les règles de coactivité et les permis dépendent du site.",
  ver="Qui coordonne les équipes dans une même zone.",
  q=["Comment sais-tu qui travaille près de toi ?", "Qui coordonne les équipes sur ton site ?", "Que faire si une autre équipe crée un danger pour toi ?"])

s(n=18, k="Communications et consignes", t="Le message radio mal compris", site='A', hr=False,
  m=["Dispatcheur", "Conducteur de tombereau"],
  ctx="La radio grésille. Le dispatch envoie Mariam, maintenant conductrice de tombereau, vers « la verse 3 ». Elle ne connaît que la verse 2 et la piste a changé hier.",
  dan="Un conducteur qui part sans avoir compris peut se tromper de piste, croiser un engin ou s'approcher d'un bord dangereux.",
  comp="Une consigne mal comprise est une consigne dangereuse. Faire répéter n'est pas une honte.",
  go=["Faire répéter la consigne.", "La reformuler à voix haute.", "Ne pas partir tant que ce n'est pas clair.", "Demander un guidage si besoin."],
  prev="Le dispatch, le chef de poste si la piste a changé.",
  no=["Partir en devinant.", "Encombrer la radio avec des discussions.", "Dire « reçu » sans avoir compris."],
  cons="Collision, chute d'un engin, blessure ou mort.",
  prevn="Règles radio simples (répéter et confirmer) ; plan des pistes à jour ; information des conducteurs sur chaque changement.",
  var="Les mots de radio et les canaux dépendent du site.",
  ver="Les règles radio et la façon de confirmer une consigne.",
  q=["Comment confirmes-tu une consigne radio ?", "Que faire si la radio ne marche plus ?", "Comment les changements de pistes sont-ils annoncés ?"])

s(n=19, k="Erreur de déclaration ou de rapport", t="Le rapport de fin de poste « arrangé »", site='Au', hr=False,
  m=["Opérateur d'usine", "Chef de quart"],
  ctx="En fin de poste, l'opérateur n'a pas pu faire le contrôle prévu d'une pompe. Le chef de quart lui dit : « Coche quand même, on le fera demain, sinon on aura des problèmes. »",
  dan="Le poste suivant croit que la pompe est contrôlée. Une panne ou une fuite peut passer inaperçue.",
  comp="Un rapport faux est dangereux : il cache le vrai état des choses. Les chiffres et les contrôles se notent tels qu'ils sont, même mauvais.",
  go=["Écrire ce qui a vraiment été fait.", "Noter que le contrôle reste à faire, et pourquoi.", "Le dire au poste suivant à la relève."],
  prev="Le chef de quart ; s'il insiste, son supérieur ou l'agent HSE.",
  no=["Cocher un contrôle non fait.", "Changer l'heure ou les chiffres.", "Se taire à la relève."],
  cons="Panne, accident, pollution ; enquête ; sanctions possibles pour faux.",
  prevn="Charge de travail réaliste ; culture où l'on peut dire « pas fait » ; contrôles des rapports.",
  var="Certains sites utilisent des rapports électroniques avec l'heure enregistrée.",
  ver="Comment signaler un contrôle non fait.",
  q=["Pourquoi un faux rapport est-il dangereux ?", "Comment dire non à un chef qui demande de tricher ?", "Que doit contenir une bonne relève ?"])

s(n=20, k="Aptitude et santé", t="Le collègue qui sent l'alcool à la prise de poste", site='A', hr=False,
  m=["Conducteur d'engins", "Chef d'équipe", "Infirmier(ère) de site"],
  ctx="À la prise de poste, un conducteur d'engins sent l'alcool et parle fort. C'est un ami. Il dit : « Ne dis rien, ça va aller. »",
  dan="Un conducteur sous l'effet de l'alcool réagit mal et peut tuer quelqu'un, ou se tuer.",
  comp="Le protéger, c'est le signaler à son chef, pas le couvrir (chapitre 14).",
  go=["Ne pas le laisser prendre l'engin.", "Prévenir le chef d'équipe, discrètement.", "Le chef l'accompagne vers l'infirmerie ou la procédure prévue.", "Le traiter avec respect."],
  prev="Le chef d'équipe, l'infirmerie, selon la politique du site.",
  no=["Le couvrir « pour cette fois ».", "Se moquer de lui devant tout le monde.", "Le laisser rentrer seul en voiture."],
  cons="Accident grave ; pour lui : sanctions selon la politique du site et la loi.",
  prevn="Politique alcool et drogues claire ; aide pour ceux qui ont un problème ; contrôles là où la loi les permet.",
  var="Les tests et les sanctions dépendent de la loi du pays et de la politique de l'entreprise.",
  ver="La politique alcool et drogues du site, et qui prévenir.",
  q=["Pourquoi le signaler, c'est le protéger ?", "Que dit la politique de ton site ?", "Comment parler à un ami qui a un problème d'alcool ?"])

s(n=21, k="Urgences et premiers secours", t="Un blessé au bord de la fosse", site='A', hr=False,
  m=["Tout travailleur", "Secouriste", "Ambulancier"],
  ctx="Un travailleur est tombé près du bord de la fosse, sur une piste où passent des tombereaux. Il saigne de la jambe. Des collègues courent vers lui.",
  dan="Les secouristes peuvent être heurtés par un engin ou tomber du bord. Un sauveteur improvisé peut devenir une deuxième victime.",
  comp="Avant de secourir : se protéger soi-même et protéger les autres. Ensuite, alerter, puis aider.",
  go=["Faire arrêter la circulation par le dispatch.", "Donner l'alerte avec l'endroit exact.", "Attendre que la zone soit déclarée sûre, puis aider sans s'approcher de l'arête.", "Faire les gestes pour lesquels on est formé."],
  prev="Le dispatch, le chef de poste, l'ambulance et l'infirmerie.",
  no=["Courir sur la piste sans faire arrêter les engins.", "Déplacer le blessé sans raison.", "Bloquer la radio avec des cris."],
  cons="Deuxième victime, aggravation des blessures, mort.",
  prevn="Formation au secourisme ; numéro d'urgence connu de tous ; exercices (chapitre 15).",
  var="Le nombre de secouristes et les moyens d'évacuation dépendent de la loi et du site.",
  ver="Le numéro ou le canal d'urgence et les secouristes de ta zone.",
  q=["Quelle est la première chose à faire devant un blessé ?", "Comment donner une alerte claire ?", "Qui est secouriste dans ton équipe ?"])

s(n=22, k="Urgences et évacuations", t="L'alarme d'évacuation au fond", site='G', hr=True,
  m=["Mineur", "Chef de poste", "Sauveteur minier"],
  ctx="Au fond, l'alarme d'évacuation sonne et de la fumée arrive. Kwame, chef de poste, rassemble son équipe. Un mineur veut retourner chercher un ami resté dans un autre chantier.",
  dan="Retourner dans la fumée sans être sauveteur formé et équipé, c'est risquer de mourir et de faire une victime de plus.",
  comp="L'évacuation suit un plan. Ce sont les sauveteurs, formés et équipés, qui vont chercher les personnes manquantes (chapitre 15).",
  go=["Évacuer selon le plan, vers la sortie ou le refuge prévu.", "Utiliser l'auto-sauveteur si la consigne le demande.", "Se faire compter et signaler qui manque, et où il était.", "Suivre les ordres du chef de poste."],
  prev="Le chef de poste, la salle de contrôle ou le centre de crise.",
  no=["Retourner chercher quelqu'un dans la fumée.", "Prendre un autre chemin que celui du plan.", "Quitter le groupe sans le dire."],
  cons="Morts par fumée ou par manque d'air, sauveteurs mis en danger.",
  prevn="Exercices d'évacuation ; auto-sauveteurs vérifiés ; système qui sait qui est au fond ; brigade de sauvetage entraînée.",
  var="Les refuges, les auto-sauveteurs et la brigade de sauvetage dépendent du site et de la loi du pays (au Ghana, la brigade de sauvetage est prévue par la règl. 548).",
  ver="Ton chemin d'évacuation, ton refuge, ton auto-sauveteur, et la façon dont on te compte.",
  q=["Où est le refuge le plus proche de ton chantier ?", "Pourquoi ne faut-il pas retourner chercher un ami ?", "Comment le site sait-il qui est au fond ?"])

s(n=23, k="Incendie", t="De la fumée sous le capot", site='A', hr=True,
  m=["Conducteur d'engins", "Équipier d'intervention (ERT)"],
  ctx="En montant la rampe, un conducteur de tombereau voit de la fumée sortir du compartiment moteur. Il a un extincteur dans la cabine.",
  dan="Un feu d'engin peut grandir très vite, avec des fumées toxiques et un risque d'explosion des pneus.",
  comp="La vie passe avant l'engin. On n'utilise un extincteur que si on y est formé et si la consigne du site le permet ; sinon, on s'éloigne et on alerte.",
  go=["Garer l'engin en sécurité, à l'écart, et donner l'alerte.", "Couper le moteur et activer le système d'extinction de l'engin seulement si la consigne du site le prévoit, puis descendre.", "S'éloigner, loin des pneus.", "Laisser l'équipe d'intervention agir, à la distance fixée."],
  prev="Le dispatch, l'équipe d'intervention, le chef de poste.",
  no=["Rester dans la cabine pour « sauver » l'engin.", "Ouvrir le capot sur un feu.", "S'approcher des pneus d'un engin en feu."],
  cons="Brûlures, intoxication, explosion de pneus, mort.",
  prevn="Nettoyage des compartiments moteur ; contrôle des systèmes d'extinction ; formation aux extincteurs et exercices.",
  var="Les engins et les règles d'intervention dépendent du site.",
  ver="La consigne en cas de feu d'engin et la distance de sécurité.",
  q=["Quand peut-on utiliser l'extincteur, et quand faut-il fuir ?", "Pourquoi les pneus rendent-ils un feu d'engin plus dangereux ?", "Qui forme l'équipe d'intervention sur ton site ?"])

s(n=24, k="Levage", t="La charge au-dessus des têtes", site='Bp', hr=True,
  m=["Gréeur-élingueur", "Grutier"],
  ctx="Au port, une grue déplace une grosse pièce. Pour aller plus vite, le grutier la fait passer au-dessus d'une équipe qui répare un tapis.",
  dan="Si une élingue casse ou si la charge glisse, elle tombe sur les personnes.",
  comp="Personne ne doit se trouver sous une charge levée. Le trajet se choisit avant le levage.",
  go=["Donner le signal d'arrêt immédiat au grutier.", "Faire sortir l'équipe de la zone.", "Reprendre en changeant le trajet ou en dégageant la zone.", "Prévenir le chef de quart."],
  prev="Le grutier, le chef de quart, l'agent HSE.",
  no=["Laisser faire « parce que ça va vite ».", "Passer sous la charge pour la guider.", "Donner des signaux à plusieurs."],
  cons="Écrasement, mort.",
  prevn="Plan de levage ; zone balisée ; un seul chef de manœuvre ; contrôle des élingues.",
  var="Les règles de levage et les habilitations dépendent du pays et du site.",
  ver="Les signaux de levage et qui peut arrêter une manœuvre.",
  q=["Qui donne les signaux au grutier sur ton site ?", "Comment balise-t-on une zone de levage ?", "Pourquoi un seul chef de manœuvre ?"])

s(n=25, k="Intégration et formation", t="La nouvelle qui n'ose pas poser de question", site='A', hr=False,
  m=["Aide-échantillonneuse (débutante)", "Formateur", "Chef d'équipe"],
  ctx="Deuxième semaine de Mariam. Sa tutrice est absente pour la journée. Un collègue pressé lui explique en dix minutes une tâche nouvelle : comment ranger les échantillons et où marcher dans la zone. Elle n'a pas tout compris, mais elle dit « oui » à tout, de peur de paraître bête.",
  dan="Une débutante qui fait semblant de savoir peut se mettre en danger ou faire une erreur grave.",
  comp="Le nouveau qui dit « je ne sais pas » est plus en sécurité que celui qui fait semblant de savoir (chapitre 18).",
  go=["Mariam : demander qu'on lui montre encore.", "Le chef : la mettre avec un ancien en attendant le retour de sa tutrice.", "Le formateur : vérifier en lui faisant faire, pas en demandant « c'est compris ? »."],
  prev="Le chef d'équipe, le formateur.",
  no=["Faire semblant d'avoir compris.", "Se moquer d'une question.", "Laisser une débutante seule dès le premier jour."],
  cons="Accident, erreurs, perte de confiance, départ de la nouvelle.",
  prevn="Parrainage des nouveaux ; vérification pratique des acquis ; équipe qui accepte les questions.",
  var="La durée d'accompagnement des nouveaux dépend du site.",
  ver="Qui accompagne les nouveaux et pendant combien de temps.",
  q=["Comment vérifier qu'un nouveau a vraiment compris ?", "Pourquoi les nouveaux n'osent-ils pas demander ?", "Qui était ton parrain à ton arrivée ?"])

s(n=26, k="Vie sur le site et santé publique", t="Fièvre au retour de congé", site='B', hr=False,
  m=["Agent de camp", "Infirmier(ère) de site"],
  ctx="Une agente de camp revient de congé avec de la fièvre et des frissons. Elle a peur de perdre sa journée et de déranger. Elle commence son travail au camp.",
  dan="La fièvre peut être le signe d'une maladie comme le paludisme. Au camp, certaines maladies peuvent passer aux autres.",
  comp="Aller voir l'infirmerie protège sa santé et celle des collègues. Le secret médical doit être respecté ; ses règles dépendent du pays.",
  go=["Aller à l'infirmerie avant de commencer.", "Prévenir son superviseur qu'on va à l'infirmerie.", "Suivre l'avis de l'infirmier."],
  prev="Le superviseur du camp, l'infirmerie.",
  no=["Travailler malade « pour ne pas perdre la journée ».", "Prendre des médicaments au hasard.", "Raconter la maladie d'un collègue à tout le monde."],
  cons="Maladie grave, contagion, absence plus longue.",
  prevn="Programmes de santé (paludisme, hygiène) ; règles claires sur les absences pour maladie ; infirmerie accessible.",
  var="Les règles d'absence et de paie dépendent de la loi du pays et du contrat.",
  ver="Les horaires de l'infirmerie et la règle en cas de maladie.",
  q=["Pourquoi les gens hésitent-ils à aller à l'infirmerie ?", "Que dit ton contrat sur les jours de maladie ?", "Comment le camp lutte-t-il contre le paludisme ?"])

s(n=27, k="Relations de travail", t="Les moqueries dans l'équipe", site='G', hr=False,
  m=["Mineur", "Chef d'équipe", "Ressources humaines"],
  ctx="Dans l'équipe de Kwame, un jeune mineur venu d'une autre région subit des moqueries sur son accent. On lui donne toujours les tâches les plus dures. Il s'isole et parle de moins en moins.",
  dan="Un travailleur humilié n'ose plus parler, même quand il voit un danger. Le respect est une condition de la sécurité.",
  comp="Les moqueries répétées ne sont pas « des blagues » : elles peuvent être du harcèlement, et elles se signalent selon la procédure du site (chapitre 19).",
  go=["Ne pas participer, et le dire calmement.", "Soutenir la personne visée.", "Prévenir le chef d'équipe ; s'il ne fait rien, les RH."],
  prev="Le chef d'équipe, les RH, un représentant des travailleurs.",
  no=["Rire pour faire comme les autres.", "Dire à la victime de « s'endurcir ».", "Se venger soi-même."],
  cons="Mal-être, départ, accident, conflit dans l'équipe ; sanctions possibles pour les auteurs.",
  prevn="Règles claires sur le respect ; chefs formés ; moyen sûr de signaler (chapitre 19).",
  var="Les règles contre le harcèlement dépendent de la loi du pays et de l'entreprise.",
  ver="Comment signaler un harcèlement en sécurité sur ton site.",
  q=["Où s'arrête la blague, où commence le harcèlement ?", "Comment soutenir un collègue moqué ?", "Pourquoi le respect est-il une question de sécurité ?"])

s(n=28, k="Santé · poussières", t="La poussière du concasseur", site='B', hr=False,
  m=["Opérateur de concassage", "Technicien d'hygiène industrielle"],
  ctx="L'arrosage du concasseur est en panne depuis une semaine. La poussière envahit la cabine. L'opérateur tousse ; on lui dit que la réparation « attend une pièce ».",
  dan="Respirer beaucoup de poussière peut abîmer les poumons, parfois pour toujours (silice selon la roche).",
  comp="Ce que tu respires aujourd'hui peut te rendre malade dans dix ans (chapitre 14). La panne d'arrosage est un problème de santé, pas seulement de confort.",
  go=["Signaler la panne et la poussière par écrit.", "Porter la protection respiratoire prévue, bien ajustée.", "Demander une mesure par l'hygiène industrielle.", "Fermer la cabine si elle est conçue pour cela."],
  prev="Le chef de quart, la maintenance, l'hygiène industrielle, l'infirmerie si la toux dure.",
  no=["Travailler sans protection « parce qu'on a l'habitude ».", "Enlever le masque pour parler.", "Penser que la toux passera toute seule."],
  cons="Maladie des poumons, arrêt de travail ; pollution pour les voisins.",
  prevn="Entretien rapide de l'arrosage ; mesures régulières ; suivi médical des travailleurs exposés.",
  var="Les limites d'exposition et le suivi médical dépendent de la loi du pays.",
  ver="Le masque à porter, qui mesure la poussière, et le suivi médical.",
  q=["Pourquoi la poussière est-elle un danger lent ?", "Quel masque ton site prévoit-il ?", "Qui reçoit les résultats des mesures ?"])

s(n=29, k="Pression de production", t="La fin de mois et le chiffre à tenir", site='A', hr=False,
  m=["Surintendant", "Chef de poste"],
  ctx="Il reste deux jours dans le mois. Il manque des tonnes. Le surintendant demande au chef de poste de « tout faire » pour tenir le chiffre : sauter des contrôles d'engins, rallonger les postes.",
  dan="Les raccourcis s'additionnent : engins mal contrôlés, équipes fatiguées, règles contournées.",
  comp="On peut chercher des gains, mais jamais en contournant une règle de sécurité. Un accident peut coûter bien plus qu'un chiffre manqué, en vies comme en argent.",
  go=["Chercher les gains possibles : temps d'attente, organisation.", "Refuser tout contournement des règles.", "Expliquer les risques au surintendant, chiffres à l'appui.", "Noter la demande si elle met en danger."],
  prev="Le surintendant ; si la pression continue, la direction ou le HSE.",
  no=["Supprimer les contrôles avant le poste.", "Garder une équipe au-delà de la durée permise.", "Cacher un incident pour ne pas ralentir."],
  cons="Accident grave, arrêt du site, perte bien plus grande que le chiffre.",
  prevn="Objectifs réalistes ; primes qui ne poussent pas à prendre des risques ; direction exemplaire.",
  var="Les durées de travail maximales dépendent de la loi et des accords (chapitre 19).",
  ver="Les règles qui ne se négocient jamais sur ton site (règles d'or).",
  q=["Quels raccourcis voit-on en fin de mois ?", "Comment proposer des gains sans risque ?", "Pourquoi un chiffre ne vaut jamais une vie ?"])

s(n=30, k="Exemplarité de la direction", t="Le directeur sans EPI", site='B', hr=False,
  m=["Directeur", "Agent HSE"],
  ctx="Un directeur du siège visite les installations avec Mme Keïta, directrice du site. Il n'a pas mis ses lunettes de protection. Le jeune agent HSE hésite : « C'est le grand chef… »",
  dan="Un visiteur sans EPI est exposé. Et si le chef ne respecte pas la règle, les équipes ne la respecteront plus.",
  comp="La règle est la même pour tous, du manœuvre au directeur. Faire respecter une règle à un chef, poliment, c'est faire son travail.",
  go=["Aller vers le directeur, poliment.", "Lui rappeler la règle et lui donner des lunettes.", "Attendre qu'il les mette avant de continuer."],
  prev="La directrice du site, qui accompagne la visite ; le responsable HSE.",
  no=["Se taire à cause du grade.", "Faire la remarque en l'humiliant devant tout le monde.", "Laisser passer « pour cette fois »."],
  cons="Blessure du visiteur ; perte de crédibilité des règles pour tous.",
  prevn="EPI prêts à l'accueil des visiteurs ; direction qui montre l'exemple ; agents HSE soutenus par la direction.",
  var="Les EPI exigés dépendent de la zone et du site.",
  ver="Les EPI demandés aux visiteurs et qui les fournit.",
  q=["Pourquoi l'exemple des chefs compte-t-il autant ?", "Comment faire une remarque à un chef ?", "Qui fournit les EPI des visiteurs sur ton site ?"])

assert [x['n'] for x in S] == list(range(1, 31))
e = html.escape
IMG = {1: "Mariam, en EPI, s'est arrêtée loin derrière la zone de manœuvre d'un tombereau qui recule vers une pelle ; elle tient une radio et attend ; le chemin piéton balisé est visible sur le côté.", 2: "Seydou, à côté d'un tombereau en panne au bord de la fosse, parle calmement à son superviseur en montrant son cadenas de consignation ; aucun outil en action, l'engin est à l'arrêt.", 3: "Dans un bureau de chantier, le conducteur d'un pick-up remplit un rapport avec une agente HSE qui l'écoute ; par la fenêtre, une pelle et le pick-up à l'arrêt.", 4: "Un tombereau arrêté seul sur une aire dégagée, loin des autres engins, entouré d'une zone balisée ; le conducteur et le pneumaticien se tiennent très loin, derrière un véhicule léger, l'un parle à la radio. Personne ne s'approche du pneu.", 5: "La nuit, un train de minerai est à l'arrêt sur une voie de croisement ; dans la cabine éclairée, le conducteur parle à la radio au régulateur pour signaler sa fatigue.", 6: "Au fond, l'électricien montre du doigt, sans le toucher, un câble abîmé au chef de poste, qui écoute ; une barrière de balisage est posée devant le câble.", 7: "Une pelle arrêtée, godet posé au sol ; son conducteur est descendu et s'est éloigné ; une zone balisée entoure le tas de roche ; un chef de poste arrive en véhicule léger. On ne voit aucun explosif.", 8: "Au fond, une équipe de mineurs recule vers une galerie bien soutenue sur un signe du chef d'équipe ; de la fine poussière tombe du toit au-dessus du chantier laissé vide.", 9: "Deux mineurs assis dans une galerie bien ventilée près d'un poste de secours, un secouriste les examine ; au loin, l'entrée du chantier est barrée.", 10: "Devant une cuve fermée, trou d'homme fermé, un opérateur parle à son chef en montrant un panneau à pictogramme d'espace confiné (sans texte) ; il n'entre pas.", 11: "Devant un tableau de consignation, un mécanicien regarde la pince où il manque un cadenas et appelle à la radio ; le convoyeur est à l'arrêt derrière lui.", 12: "Dans une usine, des travailleurs s'éloignent calmement vers le point de rassemblement ; un gyrophare d'alarme est allumé au loin ; personne ne va vers la zone de l'alarme.", 13: "Sur la crête d'une digue de résidus, l'opérateur s'est arrêté à distance d'une fissure et parle à la radio ; en contrebas, de l'eau trouble suinte au pied du talus.", 14: "Au bord d'un bassin qui déborde après la pluie, le pompiste d'exhaure prévient le technicien environnement par radio ; de l'eau boueuse coule vers une rivière au loin.", 15: "Une route bloquée par des pierres ; les bus du personnel sont arrêtés à distance ; un agent de liaison communautaire écoute calmement un groupe d'habitants ; des agents de sûreté restent en retrait, calmes, sans arme.", 16: "Près d'une clôture au bord de la fosse, une responsable arrête poliment des ouvriers d'une petite entreprise et leur montre la direction de la salle d'induction ; ils portent leurs EPI mais n'ont pas encore de badge du site.", 17: "Au fond, trois équipes — mineurs, tuyauteurs d'un sous-traitant et un électricien — se sont réunies autour d'un plan pour se coordonner avant de reprendre le travail.", 18: "Mariam, conductrice de tombereau, est arrêtée en sécurité au bord d'un carrefour de pistes et parle à la radio pour faire répéter la consigne.", 19: "Dans la salle de contrôle d'une usine, un opérateur écrit dans le journal de quart et explique la situation au chef de quart.", 20: "À la prise de poste, un conducteur d'engins accompagne son ami vers le chef de poste pour parler en privé ; les engins sont à l'arrêt au fond.", 21: "Au bord d'une piste de fosse, des collègues sont restés à l'écart du bord ; l'un donne l'alerte à la radio et fait arrêter la circulation ; au loin, les tombereaux sont arrêtés et un véhicule de secours arrive.", 22: "Au fond, Kwame, chef de poste, au point de rassemblement éclairé, retient doucement un mineur par l'épaule et compte son équipe ; une fumée légère au loin dans la galerie.", 23: "Un tombereau arrêté sur la rampe, loin des autres engins ; le conducteur est descendu, s'est éloigné et parle à la radio ; une légère fumée sort du compartiment moteur.", 24: "Au port, la charge de la grue est arrêtée au-dessus d'une zone vide ; l'équipe de maintenance s'est écartée derrière une barrière ; un élingueur fait le signe d'arrêt.", 25: "Mariam pose une question à son chef d'équipe en montrant des sacs d'échantillons ; il lui répond avec patience ; zone de travail balisée autour d'eux.", 26: "À l'infirmerie du camp, une agente de camp est assise ; une infirmière prend sa température.", 27: "Au fond, dans une galerie éclairée, Kwame parle en privé avec un jeune mineur, à l'écart de l'équipe ; ambiance bienveillante.", 28: "L'opérateur du concasseur, sorti de sa cabine poussiéreuse, parle à son chef d'équipe et à une agente HSE ; on voit les rampes d'arrosage à l'arrêt.", 29: 'Dans un bureau de site, un chef de poste parle franchement au surintendant ; par la fenêtre, des engins alignés pour leurs contrôles.', 30: "Un jeune agent HSE tend poliment une paire de lunettes de protection à un directeur en visite ; Mme Keïta, directrice du site, approuve d'un signe de tête ; installations de bauxite en arrière-plan."}
for _x in S:
    _x['img'] = IMG[_x['n']]


def ul(l): return '<ul>' + ''.join(f'<li>{e(x)}</li>' for x in l) + '</ul>'
parts = []
parts.append('''<!-- ===================== PARTIE 6 — CHAPITRE 30 ===================== -->
<section class="chapter">
  <div class="chap-band"><div class="part">Partie 6</div><div class="part-name">Et si c'était toi ? · 30 situations de terrain</div></div>
  <div class="chap-head"><div class="num">30</div><div><div class="kicker">Chapitre 30</div><h1>30 situations de terrain</h1></div></div>
  <p class="lead">Les 30 situations qui suivent sont inventées, mais réalistes. Elles se passent sur les trois sites fictifs du livre : Alpha, Bêta et Gamma. Chacune tient sur une page.</p>

  <div class="box simple"><span class="bt">En simple</span>
    <p>Chaque situation te met à la place d'un travailleur et te demande : « Et si c'était toi ? » <span class="cle">Devant un danger grave, la réponse est presque toujours la même : arrêter l'action dangereuse, se mettre en sécurité, prévenir la personne compétente, et ne pas improviser.</span></p>
  </div>

  <h2>Comment lire une situation</h2>
  <table class="data compact">
    <tr><th>Partie</th><th>Ce que tu y trouves</th></tr>
    <tr><td>Titre et étiquettes</td><td>Le thème, le titre, le site fictif et les métiers concernés.</td></tr>
    <tr><td>1 Contexte · 2 Le danger · 3 Ce qu'il faut comprendre</td><td>Ce qui se passe, ce qui peut blesser, et l'idée à retenir.</td></tr>
    <tr><td>4 Conduite prudente · 5 Qui prévenir · 6 Ce qu'il ne faut pas faire</td><td>Les bons réflexes en principe, les personnes à prévenir selon le site, et les erreurs.</td></tr>
    <tr><td>7 Conséquences · 8 Prévention · 9 Variante · 10 À vérifier</td><td>Ce qui peut arriver, comment éviter que cela recommence, ce qui change d'un site à l'autre, et ce qu'il faut demander sur ton site.</td></tr>
    <tr><td>Pour en discuter</td><td>Trois questions pour une causerie ou une formation (kit du formateur HSE).</td></tr>
  </table>

  <div class="danger"><div class="dh">Situations « principes seulement »</div>
    <p>Les situations marquées <b>Principes seulement</b> touchent à un danger mortel. Elles ne donnent <b>aucune manœuvre technique</b> : la conduite décrite est un principe de prudence, pas une procédure officielle. La procédure exacte est toujours celle de ton site, appliquée par des personnes formées.</p>
  </div>
  <p class="small">Le tableau à la fin du chapitre indique, pour chaque métier, les situations à lire en priorité.</p>
</section>
''')
for x in S:
    chips = '<span class="fict">Cas fictif</span>' + (' <span class="fict">Principes seulement</span>' if x['hr'] else '') + f'<span>{e(SITES[x["site"]])}</span>' + ''.join(f'<span>{e(m)}</span>' for m in x['m'])
    parts.append(f'''
<!-- ============ SITUATION {x['n']} ============ -->
<section class="fiche situation">
  <div class="chap-band"><div class="part">Partie 6</div><div class="part-name">Et si c'était toi ? · Situation {x['n']}</div></div>
  <div class="sit-head">
    <div class="n"><small>SITUATION</small>{x['n']:02d}</div>
    <div class="t"><div class="k">{e(x['k'])}</div><h1>{e(x['t'])}</h1>
      <div class="chips">{chips}</div></div>
    <div class="ph sit-ph" data-img="S{x['n']:02d}"><b>Image S{x['n']:02d}</b><br><small>à générer — prompt dans PROMPTS-IMAGES.md</small></div>
  </div>
  <div class="sit-grid">
    <div class="sb full"><h3><i>1</i>Contexte</h3><p>{e(x['ctx'])}</p></div>
    <div class="sb"><h3><i>2</i>Le danger</h3><p>{e(x['dan'])}</p></div>
    <div class="sb key"><h3><i>3</i>Ce qu'il faut comprendre</h3><p>{e(x['comp'])}</p></div>
    <div class="sb go"><h3><i>4</i>Conduite prudente</h3>{ul(x['go'])}</div>
    <div class="sb"><h3><i>5</i>Qui prévenir (selon le site)</h3><p>{e(x['prev'])}</p></div>
    <div class="sb no"><h3><i>6</i>Ce qu'il ne faut pas faire</h3>{ul(x['no'])}</div>
    <div class="sb"><h3><i>7</i>Conséquences possibles</h3><p>{e(x['cons'])}</p></div>
    <div class="sb"><h3><i>8</i>Prévention</h3><p>{e(x['prevn'])}</p></div>
    <div class="sb"><h3><i>9</i>Variante selon le site</h3><p>{e(x['var'])}</p></div>
    <div class="sb full"><h3><i>10</i>À vérifier dans les procédures locales</h3><p>{e(x['ver'])} <b>À vérifier dans les procédures et consignes de votre site.</b></p></div>
  </div>
  <div class="questions"><h3>Pour en discuter (formateurs HSE)</h3><ol>{''.join(f'<li>{e(q)}</li>' for q in x['q'])}</ol></div>
</section>''')

# Tableau situation × métier
ROWS = [
 ("Tout travailleur", "—", "1, 3, 13, 21, 22, 25, 27"),
 ("Conducteur d'engins, conducteur de tombereau", "18, 26", "1, 3, 4, 7, 18, 20, 23"),
 ("Dispatcheur", "27", "5, 18"),
 ("Signaleur", "28", "1"),
 ("Conducteur de train minier", "39", "5"),
 ("Boutefeu", "15", "7"),
 ("Manœuvre, échantillonneur (débutants)", "9, 17", "1, 25"),
 ("Mineur du fond, boulonneur", "19, 22", "6, 8, 9, 17, 22, 27"),
 ("Chef d'équipe, chef de poste", "23, 24", "3, 6, 7, 8, 17, 20, 22, 25, 27, 29"),
 ("Agent de ventilation", "31", "9"),
 ("Opérateur d'usine", "34", "10, 19"),
 ("Opérateur de salle de contrôle", "35", "12"),
 ("Préparateur de réactifs", "36", "12"),
 ("Opérateur de concassage", "33", "28"),
 ("Opérateur de convoyeur", "ch. 25 (fiche courte)", "11"),
 ("Mécanicien d'engins", "40", "2"),
 ("Mécanicien de maintenance industrielle", "41", "10, 11"),
 ("Électricien de mine", "42", "6, 17"),
 ("Gréeur-élingueur, grutier", "44 ; grutier : ch. 27 (fiche courte)", "24"),
 ("Foreur de production", "14", "7"),
 ("Opérateur de chargement : wagons, culbuteur, navires", "38", "24"),
 ("Soudeur-chaudronnier", "43", "10"),
 ("Ingénieur géotechnicien", "13", "8, 13"),
 ("Pneumaticien", "45", "4"),
 ("Technicien d'exhaure", "48", "14"),
 ("Responsable HSE, agent HSE", "49, 50", "3, 10, 16, 19, 29, 30"),
 ("Technicien d'hygiène industrielle", "51", "28"),
 ("Infirmier(ère) de site", "52", "20, 26"),
 ("Ambulancier, secouriste", "53", "21"),
 ("Équipier d'intervention (ERT)", "54", "4, 12, 23"),
 ("Sauveteur minier", "55", "22"),
 ("Agent de sûreté", "56", "15"),
 ("Opérateur de parc à résidus", "57", "13"),
 ("Technicien de surveillance environnementale", "58", "13, 14"),
 ("Agent de camp", "60", "26"),
 ("Agent de liaison communautaire", "5", "14, 15"),
 ("Gestionnaire de contrats", "4", "16"),
 ("Ressources humaines, formateur", "2, 3", "25, 27"),
 ("Directeur, surintendant", "1, 25", "2, 15, 16, 29, 30"),
]
rows = ''.join(f'<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in ROWS)
parts.append(f'''

<!-- ============ TABLEAU SITUATION × MÉTIER ============ -->
<section class="fiche">
  <div class="chap-band"><div class="part">Partie 6</div><div class="part-name">Et si c'était toi ? · Ton métier, tes situations</div></div>
  <h2>Ton métier, tes situations</h2>
  <p>Trouve ton métier, puis lis d'abord les situations indiquées. Les autres restent utiles : les dangers d'un voisin de travail deviennent vite les tiens.</p>
  <table class="data compact longue">
    <tr><th>Métier</th><th>Fiche</th><th>Situations à lire en priorité</th></tr>
    {rows}
  </table>
  <p class="small">Tableau 30.1 — Situations par métier. Les fiches sont en partie 5 ; les noms de postes varient d'un site à l'autre.</p>

  <div class="essentiel"><div class="eh">L'essentiel à retenir</div>
    <ol>
      <li>Devant un danger grave : arrêter, se mettre en sécurité, prévenir, ne pas improviser.</li>
      <li>On n'entre jamais dans une zone dangereuse pour secourir : on donne l'alerte, et seule l'équipe formée et équipée y va.</li>
      <li>Un presque-accident, une fissure, une eau anormale ou une alarme se signalent tout de suite.</li>
      <li>Les règles de sécurité sont les mêmes pour tous, du sous-traitant au directeur, et ne se négocient pas contre un chiffre.</li>
      <li>Dire « je ne sais pas », « je ne suis pas en état » ou « stop » est un acte de sécurité.</li>
    </ol>
  </div>

  <div class="sources"><b>Sources du chapitre 30</b>
    <ol>
      <li>Toutes les situations sont fictives. Les principes viennent des chapitres 9 à 16 et des fiches de la partie 5, où leurs sources sont citées.</li>
      <li>OIT, Recueil de directives pratiques sur la sécurité et la santé dans les mines à ciel ouvert (2018), § 414.</li>
      <li>Ghana, L.I. 2182 (2012), règl. 222 et 548.</li>
      <li>GISTM (2020), exigence 11.5 (norme volontaire).</li>
    </ol>
  </div>
</section>
''')
open(OUT, 'w').write(''.join(parts))
print('ok', len(S))
