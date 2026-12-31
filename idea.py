"""The opening of Finished Work: SaaS and service as software, who it helps, the advantages and the inconveniences.
Every string is "English||French". Only William's own work is named or linked here."""

F, S = "/finished-work/", "/services#"

TITLE = (("SaaS sells you the tool.", "Service as software sells you the finished work."), ("Le SaaS vous vend l'outil.", "Le service as software vous vend le travail fini."))
LEAD = ["You finish a bathroom, and the customer wants a report. With SaaS, you pay for an app every month, and you still sort the photos and write the report yourself after dinner.||Vous finissez une salle de bain, et le client veut un rapport. Avec le SaaS, vous payez une application chaque mois, et vous triez encore les photos et rédigez le rapport vous-même après le dîner.",
        "With service as software, you send me the photos. I run the software, I check every page, and you receive the report, ready to give to your customer.||Avec le service as software, vous m'envoyez les photos. Je fais tourner le logiciel, je vérifie chaque page, et vous recevez le rapport, prêt à remettre à votre client."]

DIFF = [("What you buy||Ce que vous achetez", "Access to an app||L'accès à une application", "The finished work||Le travail fini"),
        ("Who does the work||Qui fait le travail", "You or your staff||Vous ou votre équipe", "I do, with software I built||Moi, avec un logiciel que j'ai construit"),
        ("How you pay||Comment vous payez", "Every month, often for each person, even when nobody opens it||Chaque mois, souvent par personne, même quand personne ne l'ouvre", "For the work: one price per job, or per month when it repeats||Pour le travail : un prix par mission, ou par mois quand il se répète"),
        ("What you learn first||Ce qu'il faut apprendre", "The app, then each new version||L'application, puis chaque nouvelle version", "Nothing. You send what you have||Rien. Vous envoyez ce que vous avez"),
        ("If it is wrong||S'il y a une erreur", "You find it and fix it||Vous la trouvez et vous la corrigez", "You tell me, and I fix it||Vous me le dites, et je la corrige"),
        ("How fast it is||La rapidité", "The app answers in seconds. The work waits until you do it||L'application répond en quelques secondes. Le travail attend que vous le fassiez", "It arrives on the day we agreed||Il arrive le jour convenu")]

HELPS = [("Building and repair||Bâtiment et réparation", [
    ("Contractors and remodelers||Artisans et rénovateurs", F + "contractors", "A complete job report, the extra work with its price, and the completion form to sign||Un rapport de chantier complet, le travail en plus avec son prix, et la réception à signer", "a photo app your crew has to keep in order||une application de photos que votre équipe doit tenir en ordre"),
    ("Roofers and painters||Couvreurs et peintres", F + "contractors", "Before and after photos, sorted by stage, for the customer who questions the invoice||Des photos avant et après, classées par étape, pour le client qui conteste la facture", "four phones full of pictures||quatre téléphones pleins d'images"),
    ("Plumbers, electricians and HVAC||Plombiers, électriciens et chauffagistes", S + "receptionist", "Calls answered while you work, visits booked and quotes drafted for your approval||Des appels pris pendant que vous travaillez, des visites réservées et des devis préparés pour votre accord", "a call app that rings while your hands are wet||une application d'appels qui sonne quand vous avez les mains mouillées"),
    ("Cleaning and lawn care||Ménage et entretien de jardins", S + "receptionist", "New customers answered and visits booked, in English and French||Des réponses aux nouveaux clients et des visites réservées, en français et en anglais", "a booking app to check all day||une application de réservation à surveiller toute la journée")]),
  ("Food and events||Restauration et fêtes", [
    ("Restaurants and food trucks||Restaurants et camions-restaurants", S + "platforms", "A website with your menu and your photos, built and put online||Un site avec votre menu et vos photos, construit et mis en ligne", "a website builder you open once and never finish||un outil de création de site ouvert une fois et jamais fini"),
    ("Caterers||Traiteurs", F + "hosts", "The final count, with the menus and the allergies, before you buy the food||Le compte final, avec les menus et les allergies, avant d'acheter la nourriture", "a form half of the guests never fill in||un formulaire que la moitié des invités ne remplit jamais"),
    ("Event planners and venues||Organisateurs et salles de fête", F + "hosts", "The invitations sent out, every reply followed and every household seated||Les invitations prêtes, chaque réponse suivie et chaque foyer placé", "an invitation app, plus your own list of who called||une application d'invitations, plus votre propre liste de ceux qui ont appelé")]),
  ("Shops and beauty||Boutiques et beauté", [
    ("Shops and boutiques||Boutiques", S + "content-systems", "A month of posts written, for you to approve on your phone||Un mois de publications rédigées, à approuver sur votre téléphone", "a scheduling app with an empty calendar||une application de planification au calendrier vide"),
    ("Salons and barbers||Salons de coiffure et barbiers", S + "receptionist", "The phone answered and the chair booked while you cut||Le téléphone pris et le fauteuil réservé pendant que vous coupez", "a booking app your older customers don't use||une application de réservation que vos clients âgés n'utilisent pas"),
    ("Gyms and studios||Salles de sport et studios", S + "motion", "One-minute videos, edited and captioned||Des vidéos d'une minute, montées et sous-titrées", "a video editor and a free evening||un logiciel de montage et une soirée libre")]),
  ("Offices and property||Bureaux et immobilier", [
    ("Law, tax and insurance offices||Cabinets d'avocats, de fiscalité et d'assurance", S + "network-design", "The WiFi, the cabling and the rack designed, installed and documented||Le WiFi, le câblage et la baie conçus, installés et documentés", "a network app nobody in the office can read||une application réseau que personne au bureau ne sait lire"),
    ("Medical and dental offices||Cabinets médicaux et dentaires", S + "network-design", "WiFi, cameras and door access that work together, with one project book||Le WiFi, les caméras et l'accès aux portes qui fonctionnent ensemble, avec un seul dossier de projet", "one app for the doors, one for the cameras, one for the WiFi||une application pour les portes, une pour les caméras, une pour le WiFi"),
    ("Landlords and property managers||Propriétaires bailleurs et gestionnaires", F + "homeowners", "Every system, paper and repair of a house in one record||Chaque équipement, papier et réparation d'une maison dans un seul dossier", "an app you have to fill in room by room||une application à remplir pièce par pièce"),
    ("Real estate agents||Agents immobiliers", F + "homeowners", "A record of the house to hand to the buyer with the keys||Un dossier de la maison à remettre à l'acheteur avec les clés", "a folder of scans with no order||un dossier de documents numérisés sans ordre")]),
  ("Teaching and advice||Enseignement et conseil", [
    ("Training centers and tutors||Centres de formation et professeurs", S + "training-content", "Lessons, practice questions and labs, written and graded automatically||Des leçons, des questions et des exercices rédigés, avec correction automatique", "a course builder waiting for your course||un outil de cours qui attend votre cours"),
    ("Consultants and coaches||Consultants et coachs", S + "books", "Your notes turned into a finished book, ready to print||Vos notes transformées en un livre fini, prêt à imprimer", "a writing app and a blank page||une application d'écriture et une page blanche"),
    ("Daycares and family services||Garderies et services aux familles", S + "localization", "Your letters, forms and website translated by a native speaker||Vos lettres, vos formulaires et votre site traduits par une personne dont c'est la langue maternelle", "a translation app and a doubt about every sentence||une application de traduction et un doute à chaque phrase")])]

GOOD = [("The work leaves your desk||Le travail quitte votre bureau", "You send photos, names or papers as they are today. They come back finished.||Vous envoyez des photos, des noms ou des papiers comme ils sont aujourd'hui. Ils reviennent terminés."),
        ("There is nothing to learn||Il n'y a rien à apprendre", "You have no app to set up, no passwords to hand out and nobody to train.||Vous n'avez ni application à installer, ni mots de passe à distribuer, ni personne à former."),
        ("You know the price first||Vous connaissez le prix d'abord", "You agree to it in writing before the work starts.||Vous l'acceptez par écrit avant le début du travail."),
        ("A quiet month can cost nothing||Un mois calme peut ne rien coûter", "When you buy a single job, you pay for that job. An app charges you whether you open it or not.||Quand vous achetez une seule mission, vous payez cette mission. Une application vous facture, que vous l'ouvriez ou non."),
        ("You can check it||Vous pouvez vérifier", "You have the list of what you should receive. You compare, and I fix what is missing.||Vous avez la liste de ce que vous devez recevoir. Vous comparez, et je corrige ce qui manque."),
        ("One person answers for it||Une personne en répond", "You write to me by name. You don't open a ticket and wait for a stranger.||Vous m'écrivez à moi. Vous n'ouvrez pas un ticket pour attendre un inconnu."),
        ("You don't have to hire||Vous n'avez pas à embaucher", "A few hours of work a month are too little for a new employee and too much for your Sunday.||Quelques heures de travail par mois, c'est trop peu pour un nouvel employé et trop pour votre dimanche."),
        ("The files are yours||Les fichiers sont à vous", "You keep what you receive, even if we never work together again.||Vous gardez ce que vous recevez, même si nous ne travaillons plus jamais ensemble.")]

BAD = [("It can cost more than an app||Cela peut coûter plus cher qu'une application", "Some apps cost a few dollars a month. Here you also pay for a person's time.||Certaines applications coûtent quelques dollars par mois. Ici, vous payez aussi le temps d'une personne."),
       ("You wait for it||Vous attendez", "An app answers in seconds. Finished work has a delivery day, so tell me yours in the first message.||Une application répond en quelques secondes. Le travail fini a un jour de livraison, alors donnez-moi le vôtre dès le premier message."),
       ("You depend on me||Vous dépendez de moi", "I am one person. If I am sick or fully booked, your work waits. Keep a copy of every file I send you.||Je suis une seule personne. Si je suis malade ou complet, votre travail attend. Gardez une copie de chaque fichier que je vous envoie."),
       ("Someone else sees your information||Quelqu'un d'autre voit vos informations", "Photos, names, addresses and invoices leave your business. Send only what the job needs, and ask me how long I keep it.||Des photos, des noms, des adresses et des factures sortent de votre entreprise. N'envoyez que le nécessaire, et demandez-moi combien de temps je le garde."),
       ("The software makes mistakes||Le logiciel fait des erreurs", "It can misread a name or a number. I check every page, and you should still read the result before you sign it or send it.||Il peut mal lire un nom ou un chiffre. Je vérifie chaque page, et vous devez quand même lire le résultat avant de le signer ou de l'envoyer."),
       ("You control fewer details||Vous contrôlez moins de détails", "With an app, you can move a line at midnight. Here you ask for the change, then you wait for it.||Avec une application, vous pouvez déplacer une ligne à minuit. Ici, vous demandez le changement, puis vous l'attendez."),
       ("New requests can cost extra||Les nouvelles demandes peuvent coûter plus", "The price covers the written list. A new idea in the middle of the job changes the price or the day.||Le prix couvre la liste écrite. Une nouvelle idée en cours de route change le prix ou le jour."),
       ("The result depends on what you send||Le résultat dépend de ce que vous envoyez", "Blurry photos and missing names make a weaker report. Nobody can photograph a pipe once the wall is closed.||Des photos floues et des noms manquants donnent un rapport plus faible. Personne ne peut photographier un tuyau une fois le mur fermé."),
       ("Your team doesn't learn to do it||Votre équipe n'apprend pas à le faire", "If you want to do it yourself later, you start from the beginning, with my files as a model.||Si vous voulez le faire vous-même plus tard, vous partez du début, avec mes fichiers comme modèle."),
       ("It doesn't replace a licensed professional||Cela ne remplace pas un professionnel agréé", "I prepare documents. A lawyer, an accountant or an engineer still decides what the law leaves to them.||Je prépare des documents. Un avocat, un comptable ou un ingénieur décide toujours de ce que la loi lui réserve.")]

KEEP = "Keep your app if you do the task every day, if you need the answer in seconds, or if you like to change every detail yourself.||Gardez votre application si vous faites cette tâche tous les jours, s'il vous faut la réponse en quelques secondes, ou si vous aimez changer chaque détail vous-même."

def points(items, cls):
    return f'<ul class="pts {cls}">' + "".join(f"<li><h3>[[{a}]]</h3><p>[[{b}]]</p></li>" for a, b in items) + "</ul>"

def helps():
    card = lambda n, u, get, was: f'<li><h4><a href="{u}">[[{n}]]</a></h4><p>[[{get}]]</p><small>[[Instead of {was.split("||")[0]}||Au lieu {elide(was.split("||")[1])}]]</small></li>'
    return "".join(f'<section class="grp"><h3>[[{g}]]</h3><ul>{"".join(card(*c) for c in cs)}</ul></section>' for g, cs in HELPS) \
        + '<p class="keep">[[Is your business missing? Tell me the work you never have time for. I will answer in writing whether I can do it.||Votre activité manque ? Dites-moi quel travail vous n\'avez jamais le temps de faire. Je vous répondrai par écrit si je peux le faire.]] <a href="/contact" data-mail="hello">[[Write to me||Écrivez-moi]]</a></p>'

def elide(x):
    return ("d'" if x[0].lower() in "aeiouéè" else "de ") + x

def opening(tabs):
    rows = "".join(f'<div class="r"><h3>[[{a}]]</h3><p><b>SaaS</b>[[{b}]]</p><p class="me"><b>Service as software</b>[[{c}]]</p></div>' for a, b, c in DIFF)
    n = sum(len(c) for _, c in HELPS)
    return f"""<section class="hro idea"><h1>{"".join(f"[[{a}||{b}]]" for a, b in zip(*TITLE))}</h1><div>{"".join(f'<p class="lead">[[{x}]]</p>' for x in LEAD)}
<div class="go"><a class="btn-k" href="#services">[[See my three services||Voir mes trois services]]</a><a class="btn-o" href="#helps">[[See who it helps||Voir qui cela aide]]</a></div></div></section>
<section class="diff" id="difference"><h2>[[The difference||La différence]]</h2>
<div class="tb"><div class="hd" aria-hidden="true"><span></span><p><b>SaaS</b>[[Software as a service: you rent an app||Software as a service : vous louez une application]]</p><p class="me"><b>Service as software</b>[[A service done with software: you receive the result||Un service fait avec un logiciel : vous recevez le résultat]]</p></div>{rows}</div></section>
<section class="for"><h2>[[Is it right for your business?||Est-ce fait pour votre entreprise ?]]</h2>
{tabs([("helps", f"{n} small businesses it helps||{n} petites entreprises qu'il aide", helps()),
       ("advantages", "The advantages||Les avantages", points(GOOD, "yes")),
       ("inconveniences", "The inconveniences||Les inconvénients", points(BAD, "no") + f'<p class="keep">[[{KEEP}]]</p>')])}</section>"""
