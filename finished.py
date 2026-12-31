"""Finished Work: three services William does for people, with software he built. A first page that says what they are,
one page per service, and one on how he works. Text is [[English||French]]; the language buttons of the site swap it.
Kept light on purpose: two self-hosted fonts, no animation, small photographs."""
import html, os, re, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))

def _v(rel):
    return rel + "?v=" + hashlib.sha1(open(os.path.join(HERE, rel.lstrip("/")), "rb").read()).hexdigest()[:8]

def render(src, typo):
    """[[en||fr]] becomes swappable text, {{en||fr}} an alt text, @name.webp a versioned image."""
    src = re.sub(r"\[\[(.+?)\|\|(.+?)\]\]", lambda m: f'<span data-fr="{html.escape(typo(m[2]), quote=True)}">{m[1]}</span>', src, flags=re.S)
    src = re.sub(r"\{\{(.+?)\|\|(.+?)\}\}", lambda m: f'alt="{html.escape(m[1], quote=True)}" data-alt-fr="{html.escape(typo(m[2]), quote=True)}"', src, flags=re.S)
    return re.sub(r'src="@([\w.-]+)"', lambda m: f'src="{_v("/assets/finished/" + m[1])}"', src)

def facts(rows):
    return '<dl class="fx">' + "".join(f"<div><dt>[[{a}]]</dt><dd>[[{b}]]</dd></div>" for a, b in rows) + "</dl>"

def bullets(items): return '<ul class="list">' + "".join(f"<li>[[{x}]]</li>" for x in items) + "</ul>"

def steps(items): return '<ol class="stp">' + "".join(f"<li><h3>[[{a}]]</h3><p>[[{b}]]</p></li>" for a, b in items) + "</ol>"

# ---------------------------------------------------------------- the three services
SERVICES = {
 "contractors": dict(
  mail="job", photo='<img src="@crew.webp" {{A contractor in a yellow hard hat checking his phone on site||Un artisan en casque jaune consulte son téléphone sur le chantier}} width="900" height="900"',
  name="Job reports for contractors||Rapports de chantier pour les artisans",
  short="Your crew takes the photos. I turn them into a report, written change orders and a signed completion form, so you can show what was done when a customer questions the invoice.||Votre équipe prend les photos. J'en fais un rapport, des avenants écrits et une réception signée, pour que vous puissiez montrer ce qui a été fait quand un client conteste la facture.",
  send_short="Photos from any phone||Des photos, depuis n'importe quel téléphone", get_short="One complete file for each job||Un dossier complet pour chaque chantier",
  lead="Your crew takes photos all day, and nobody has time to turn them into a report. Then a customer questions the last invoice, and the proof is spread over four phones. I collect the photos, write the report and the change orders, and send your customer the completion form to sign. Every job ends with a file you can show.||Votre équipe prend des photos toute la journée, et personne n'a le temps d'en faire un rapport. Puis un client conteste la dernière facture, et les preuves sont dispersées dans quatre téléphones. Je rassemble les photos, je rédige le rapport et les avenants, et j'envoie la réception à signer à votre client. Chaque chantier se termine par un dossier que vous pouvez montrer.",
  facts=[("Who it is for||Pour qui", "Remodelers, roofers, painters and general contractors with crews of 1 to 15, and property managers preparing units between tenants||Rénovateurs, couvreurs, peintres et entreprises générales de 1 à 15 personnes, et gestionnaires qui préparent des logements entre deux locataires"),
         ("What you send||Ce que vous envoyez", "Photos from any phone, a voice note when something changes, and your logo||Des photos depuis n'importe quel téléphone, un message vocal quand quelque chose change, et votre logo"),
         ("What you get||Ce que vous recevez", "A PDF report, signed change orders, a signed completion form and the final invoice||Un rapport en PDF, des avenants signés, une réception signée et la facture finale"),
         ("The price||Le prix", "One price for the job, agreed in writing before I start||Un seul prix pour le chantier, convenu par écrit avant de commencer")],
  ask="Ask about a job||Parler d'un chantier", demo=("https://getsiteproof.vercel.app/demo", "Try the software I use, SiteProof||Essayer le logiciel que j'utilise, SiteProof"),
  get=["A before and after report in PDF, under your logo, with every photo dated and captioned||Un rapport avant et après en PDF, à votre logo, avec chaque photo datée et légendée",
       "A private page where your customer follows the job day by day||Une page privée où votre client suit le chantier jour après jour",
       "Each change order written up and sent for signature before the extra work starts||Chaque avenant rédigé et envoyé à la signature avant le début des travaux supplémentaires",
       "A completion form that keeps the name, the signature, the time and the exact wording together||Une réception de travaux qui garde ensemble le nom, la signature, l'heure et le texte exact",
       "The final invoice, matched to the work that was signed||La facture finale, conforme aux travaux signés"],
  done="The job is finished when the report is in your inbox, the completion form carries your customer’s signature, and no stage is missing a photo.||C'est terminé quand le rapport est dans votre messagerie, que la réception porte la signature de votre client et qu'aucune étape ne manque de photo.",
  steps=[("You write to me||Vous m'écrivez", "Tell me what the job is and when it ends. I answer in writing with the list of documents you will get, the date and the price.||Dites-moi quel est le chantier et quand il se termine. Je réponds par écrit avec la liste des documents que vous recevrez, la date et le prix."),
         ("Your crew sends photos||Votre équipe envoie les photos", "They open one link on any phone, without an account. The software sorts each photo by job, date and stage.||Elle ouvre un lien sur n'importe quel téléphone, sans compte. Le logiciel classe chaque photo par chantier, date et étape."),
         ("I write it up||Je rédige", "I look at every photo, write its caption, and ask for a missing shot while the wall is still open. I turn each voice note into a change order your customer can read.||Je regarde chaque photo, j'écris sa légende et je demande la photo manquante tant que le mur est encore ouvert. Je transforme chaque message vocal en un avenant que votre client peut lire."),
         ("Your customer signs||Votre client signe", "The change orders and the completion form are signed from a phone.||Les avenants et la réception se signent depuis un téléphone."),
         ("You receive the file||Vous recevez le dossier", "I check the report before it goes out under your name. If something on the list is missing, I fix it.||Je vérifie le rapport avant qu'il parte à votre nom. S'il manque quelque chose sur la liste, je corrige.")],
  price=["How many stages and photos the job has||Le nombre d'étapes et de photos du chantier", "How many change orders need writing||Le nombre d'avenants à rédiger", "How soon you need the file||Le délai dans lequel il vous faut le dossier"],
  no="I don’t price your work, pull permits or give legal advice.||Je ne chiffre pas vos travaux, je ne demande pas de permis et je ne donne pas de conseil juridique.",
  example="""<div class="show">
  <div class="cell"><div class="plate"><img src="@timeline.webp" {{The customer's private page in SiteProof: a bathroom remodel shown day by day, with before, during and after photos||La page privée du client dans SiteProof : la rénovation d'une salle de bains, jour après jour, avec les photos avant, pendant et après}} loading="lazy" width="764" height="1436"></div></div>
  <div class="cell"><div class="sheet">
   <h3>[[Alvarez bathroom, progress report||Salle de bains Alvarez, rapport d'avancement]]</h3><p class="sub">[[Your logo goes here, not mine||Votre logo se place ici, pas le mien]]</p>
   <ul class="rows pic">
    <li><img src="@t1.webp" alt="" loading="lazy">[[Room cleared and floor protected before demolition<small>Before, Dec 12</small>||Pièce vidée et sol protégé avant la démolition<small>Avant, 12 déc.</small>]]</li>
    <li><img src="@t2.webp" alt="" loading="lazy">[[New metal-stud framing, shower wall and niche<small>During, Dec 15</small>||Nouvelle ossature métallique, mur de douche et niche<small>Pendant, 15 déc.</small>]]</li>
    <li><img src="@t3.webp" alt="" loading="lazy">[[Framing inspected, board delivered<small>During, Dec 18</small>||Ossature inspectée, panneaux livrés<small>Pendant, 18 déc.</small>]]</li>
    <li><img src="@t4.webp" alt="" loading="lazy">[[Setting the toilet and connecting supplies<small>During, Dec 27</small>||Pose des toilettes et raccordement de l'eau<small>Pendant, 27 déc.</small>]]</li>
    <li><img src="@t5.webp" alt="" loading="lazy">[[Finished shower and vanity<small>After, Dec 29</small>||Douche et meuble-lavabo terminés<small>Après, 29 déc.</small>]]</li>
   </ul>
   <p class="sign">[[“I have walked the finished work with the crew and confirm the work described for this job has been completed.” Your customer signs under this line, from a phone.||« J'ai parcouru les travaux terminés avec l'équipe et je confirme que les travaux décrits pour ce chantier ont été réalisés. » Votre client signe sous cette phrase, depuis un téléphone.]]</p>
   <p class="foot">[[From the SiteProof demo job. The company and the customer are fictional.||Tiré du chantier de démonstration de SiteProof. L'entreprise et le client sont fictifs.]]</p>
  </div></div>
 </div>"""),

 "hosts": dict(
  mail="event", photo='<img src="@seal.webp" {{Hands pressing a wax seal onto an envelope||Des mains pressent un sceau de cire sur une enveloppe}} width="900" height="900"',
  name="Invitations and guest lists for events||Invitations et listes d'invités pour vos fêtes",
  short="You give me the names. I prepare the invitations, follow the replies and give your caterer the final count, with menus and allergies. After the party, you get one film of everyone’s clips.||Vous me donnez les noms. Je prépare les invitations, je suis les réponses et je donne à votre traiteur le compte final, avec les menus et les allergies. Après la fête, vous recevez un film fait des vidéos de tous.",
  send_short="The date, the place and the names||La date, le lieu et les noms", get_short="Invitations, a final count and a film||Les invitations, le compte final et un film",
  lead="Half the family answers in the group chat, an aunt calls, and two cousins never say. Meanwhile the caterer wants a number by Friday. I prepare the invitations, follow every reply, seat each household and give your caterer the final count. After the party, everyone’s clips become one film.||La moitié de la famille répond dans le groupe, une tante appelle, deux cousins ne disent rien. Pendant ce temps, le traiteur veut un chiffre pour vendredi. Je prépare les invitations, je suis chaque réponse, je place chaque foyer et je donne à votre traiteur le compte final. Après la fête, les vidéos de tous deviennent un seul film.",
  facts=[("Who it is for||Pour qui", "Weddings, birthdays, christenings, graduations and small galas of up to 100 guests||Mariages, anniversaires, baptêmes, remises de diplôme et petits galas jusqu'à 100 invités"),
         ("What you send||Ce que vous envoyez", "The date, the place and the names. A photo of a notebook page is enough||La date, le lieu et les noms. La photo d'une page de cahier suffit"),
         ("What you get||Ce que vous recevez", "Invitations in English, French or both, the caterer’s count, a gift list and one film||Des invitations en français, en anglais ou dans les deux langues, le compte du traiteur, une liste de cadeaux et un film"),
         ("The price||Le prix", "One price for the event, agreed in writing before I start||Un seul prix pour la fête, convenu par écrit avant de commencer")],
  ask="Ask about an event||Parler d'une fête", demo=("https://party-party-party.vercel.app/apps/under-seal/demo/magnolia-hall", "Open a sample invitation||Ouvrir un exemple d'invitation"),
  get=["An invitation designed with you, in English, in French or in both||Une invitation conçue avec vous, en français, en anglais ou dans les deux langues",
       "One private link for each household, with their name on a sealed envelope||Un lien privé pour chaque foyer, avec leur nom sur une enveloppe scellée",
       "The final count for the caterer, with menus and allergies||Le compte final pour le traiteur, avec les menus et les allergies",
       "A gift list inside the invitation, where friends claim a gift in secret so nobody buys it twice||Une liste de cadeaux dans l'invitation, où chacun réserve son cadeau en secret pour que personne ne l'achète deux fois",
       "A sign for each table, then one film of everyone’s clips with their names in the credits||Un panneau par table, puis un film avec les vidéos de tous et leurs noms au générique"],
  done="The work is finished when each household is marked coming, declined or waiting, your caterer has the sheet, and the film is on your phone.||C'est terminé quand chaque foyer est noté présent, absent ou en attente, que votre traiteur a la feuille et que le film est dans votre téléphone.",
  steps=[("You write to me||Vous m'écrivez", "Tell me the date, the place and about how many guests. I answer in writing with what you will get, the dates and the price.||Dites-moi la date, le lieu et le nombre approximatif d'invités. Je réponds par écrit avec ce que vous recevrez, les dates et le prix."),
         ("I prepare the invitations||Je prépare les invitations", "I set your card and check every name, accent and spelling, in both languages. Each household gets its own link.||Je compose votre carte et je vérifie chaque nom, chaque accent, chaque orthographe, dans les deux langues. Chaque foyer a son propre lien."),
         ("You send the links||Vous envoyez les liens", "You text them yourself, because people answer people they know.||Vous les envoyez vous-même, car on répond aux gens que l'on connaît."),
         ("I follow the replies||Je suis les réponses", "The software counts them. I give each household its seats and tell you who hasn’t opened theirs, so you know who to call.||Le logiciel les compte. J'attribue ses places à chaque foyer et je vous dis qui n'a pas ouvert la sienne, pour que vous sachiez qui appeler."),
         ("You receive the film||Vous recevez le film", "Guests add their clips from any phone, with no app to install. The software puts the film together, and I watch all of it before you do.||Les invités ajoutent leurs vidéos depuis n'importe quel téléphone, sans application à installer. Le logiciel monte le film, et je le regarde en entier avant vous.")],
  price=["How many households you invite||Le nombre de foyers invités", "Whether the invitation is in one language or two||Une invitation dans une langue ou dans deux", "Whether you want the film||Avec ou sans le film"],
  no="I don’t book venues, caterers or musicians.||Je ne réserve ni salle, ni traiteur, ni musiciens.",
  example="""<div class="show">
  <div class="cell"><div class="sheet">
   <h3>[[The sheet your caterer gets||La feuille que reçoit votre traiteur]]</h3><p class="sub">[[Every reply, menu and allergy in one spreadsheet||Chaque réponse, menu et allergie dans un seul tableau]]</p>
   <div class="big"><p><b>86</b>[[guests||invités]]</p><p><b>41</b>[[households||foyers]]</p><p><b>7</b>[[still waiting||en attente]]</p></div>
   <ul class="rows two">
    <li>[[Marco &amp; Elena<small>Fish, vegetarian</small>||Marco &amp; Elena<small>Poisson, végétarien</small>]][[Coming, 2||Viennent, 2]]</li>
    <li>[[The Mensah family<small>Meat, meat, child</small>||La famille Mensah<small>Viande, viande, enfant</small>]][[Coming, 3||Viennent, 3]]</li>
    <li>[[Aunt Ruth<small>Gluten free</small>||Tante Ruth<small>Sans gluten</small>]][[Coming, 1||Vient, 1]]</li>
    <li><span>Daniel Weber</span>[[Declined||Absent]]</li>
    <li>[[Sofia &amp; Luca<small>I tell you, so you can call them</small>||Sofia &amp; Luca<small>Je vous le dis, pour que vous les appeliez</small>]][[Not opened yet||Pas encore ouverte]]</li>
   </ul>
   <img class="fill" src="@table.webp" {{A place setting with a menu card, brass cutlery and fresh flowers||Un couvert avec un menu, des couverts en laiton et des fleurs fraîches}} loading="lazy" style="object-position:50% 62%">
   <p class="foot">[[Example replies from Under Seal, the invitation app inside Party Party Party. The guests are fictional.||Exemples de réponses dans Under Seal, l'application d'invitations de Party Party Party. Les invités sont fictifs.]]</p>
  </div></div>
  <div class="cell"><div class="plate"><img src="@envelope.webp" {{A sealed digital envelope with embossed magnolias and a pink wax seal, waiting for a guest to tap it open||Une enveloppe numérique scellée, ornée de magnolias en relief et d'un sceau de cire rose, que l'invité ouvre d'un geste}} loading="lazy" width="800" height="1325"></div></div>
 </div>"""),

 "homeowners": dict(
  mail="house", photo='<img src="@house.webp" {{A white two-story house with a covered porch in autumn||Une maison blanche à étage, avec une galerie couverte, en automne}} width="900" height="900"',
  name="House records for homeowners||Le dossier de la maison pour les propriétaires",
  short="I visit your house once. You get a list of every system in it, your papers in order, and a plan of what may need replacing over the next ten years.||Je visite votre maison une fois. Vous recevez la liste de tous ses équipements, vos papiers en ordre et un plan de ce qu'il faudra peut-être remplacer dans les dix prochaines années.",
  send_short="One visit and your drawer of papers||Une visite et votre tiroir de papiers", get_short="The whole house in one file||Toute la maison dans un seul dossier",
  lead="Most people learn the age of their water heater on the day it leaks. The warranty is in a drawer, the permit is in an old email, and nobody remembers what year the roof was done. I visit once, record every system, file every paper, and give you a plan of what may need replacing and what to set aside for it.||On apprend souvent l'âge de son chauffe-eau le jour où il fuit. La garantie est dans un tiroir, le permis dans un vieux courriel, et personne ne se souvient de l'année de la toiture. Je viens une fois, je note chaque équipement, je classe chaque papier, et je vous remets un plan de ce qu'il faudra peut-être remplacer et de ce qu'il faut mettre de côté.",
  facts=[("Who it is for||Pour qui", "New homeowners, families about to sell, landlords with a few units and small HOA boards in Maryland, Washington, D.C. and Virginia||Nouveaux propriétaires, familles qui vont vendre, bailleurs de quelques logements et petites copropriétés, dans le Maryland, à Washington et en Virginie"),
         ("What you give me||Ce que vous me donnez", "One visit from attic to basement, and the drawer of papers, unsorted||Une visite du grenier au sous-sol, et le tiroir de papiers, en vrac"),
         ("What you get||Ce que vous recevez", "A list of every system, your papers in order, a ten-year plan and a report for a buyer, an insurer or a lender||La liste des équipements, vos papiers en ordre, un plan sur dix ans et un rapport pour un acheteur, un assureur ou un prêteur"),
         ("The price||Le prix", "One price for the house, agreed in writing before I visit||Un seul prix pour la maison, convenu par écrit avant la visite")],
  ask="Ask about a house||Parler d'une maison", demo=("https://keystone-home-five.vercel.app/", "Explore a sample house||Explorer un exemple de maison"),
  get=["Every system listed with its brand, model, year and stage of life||Chaque équipement avec sa marque, son modèle, son année et son stade de vie",
       "Your warranties, manuals, permits and inspections, filed with the system they belong to||Vos garanties, notices, permis et inspections, classés avec l'équipement concerné",
       "A ten-year plan of what may need replacing, in which year, and what to set aside each month||Un plan sur dix ans : ce qu'il faudra peut-être remplacer, en quelle année, et combien mettre de côté chaque mois",
       "A Home History Report to hand to a buyer, an insurer or a lender||Un historique de la maison à remettre à un acheteur, un assureur ou un prêteur",
       "A maintenance calendar that starts with what is overdue||Un calendrier d'entretien qui commence par ce qui est en retard"],
  done="The work is finished when you can ask how old anything in the house is and find the answer, with its label and its papers, in one place.||C'est terminé quand vous pouvez demander l'âge de n'importe quoi dans la maison et trouver la réponse, avec son étiquette et ses papiers, au même endroit.",
  steps=[("You write to me||Vous m'écrivez", "Tell me where the house is and roughly how big. I answer in writing with what you will get, the day of the visit and the price.||Dites-moi où se trouve la maison et sa taille approximative. Je réponds par écrit avec ce que vous recevrez, le jour de la visite et le prix."),
         ("I visit the house||Je visite la maison", "I walk through it with you and photograph every label. What you remember helps: “the roof was before the baby” is a date I can work with.||Je la parcours avec vous et je photographie chaque étiquette. Vos souvenirs m'aident : « la toiture, c'était avant le bébé » est une date qui me suffit."),
         ("I record and file||Je note et je classe", "I read the model and serial numbers, enter them, and sort the drawer of papers.||Je relève les numéros de modèle et de série, je les saisis, et je trie le tiroir de papiers."),
         ("The software makes the plan||Le logiciel établit le plan", "It estimates the life left in each system and spreads the likely costs over ten years.||Il estime la vie restante de chaque équipement et répartit les coûts probables sur dix ans."),
         ("We go through it||Nous le relisons ensemble", "I go through the plan with you, line by line, and you keep the whole file.||Je relis le plan avec vous, ligne par ligne, et vous gardez tout le dossier.")],
  price=["The size of the house||La taille de la maison", "How many systems it has||Le nombre d'équipements", "How many papers there are to sort||La quantité de papiers à trier"],
  no="This is not a home inspection, and an estimate is not a quote.||Ce n'est pas une inspection immobilière, et une estimation n'est pas un devis.",
  example="""<div class="show">
  <div class="cell"><div class="plate"><img src="@plan.webp" {{A ten-year capital plan in Keystone: totals, monthly saving and a bar chart of likely replacements by year||Un plan sur dix ans dans Keystone : totaux, épargne mensuelle et graphique des remplacements probables par année}} loading="lazy" width="832" height="1252"></div></div>
  <div class="cell"><div class="sheet">
   <h3>[[From one house file||Extrait d'un dossier de maison]]</h3><p class="sub">[[29 systems, 8 documents, one report||29 équipements, 8 documents, un rapport]]</p>
   <ul class="rows two">
    <li>[[Water heater, 50 gal gas<small>Bradford White, 2016</small>||Chauffe-eau à gaz, 190 litres<small>Bradford White, 2016</small>]][[10 years<small>past typical life</small>||10 ans<small>durée habituelle dépassée</small>]]</li>
    <li>[[Roof, architectural shingles<small>2008</small>||Toiture en bardeaux<small>2008</small>]][[18 years<small>late in life</small>||18 ans<small>en fin de vie</small>]]</li>
    <li>[[Central air conditioner<small>Carrier, 2011</small>||Climatisation centrale<small>Carrier, 2011</small>]][[15 years<small>past typical life</small>||15 ans<small>durée habituelle dépassée</small>]]</li>
    <li>[[Sump pump<small>Zoeller, 2018</small>||Pompe de puisard<small>Zoeller, 2018</small>]][[8 years<small>near the end</small>||8 ans<small>proche de la fin</small>]]</li>
    <li>[[Electrical panel, 200 A<small>Square D, 1998</small>||Tableau électrique, 200 A<small>Square D, 1998</small>]][[28 years<small>late in life</small>||28 ans<small>en fin de vie</small>]]</li>
    <li>[[Windows, 22 of them<small>1998</small>||Fenêtres, 22 au total<small>1998</small>]][[28 years<small>past typical life</small>||28 ans<small>durée habituelle dépassée</small>]]</li>
    <li>[[Smart thermostat<small>ecobee, 2022</small>||Thermostat connecté<small>ecobee, 2022</small>]][[4 years<small>early in life</small>||4 ans<small>en début de vie</small>]]</li>
   </ul>
   <p class="foot">[[From the Keystone demo house. The house is fictional, and the costs are national planning estimates.||Tiré de la maison de démonstration de Keystone. La maison est fictive, et les coûts sont des estimations nationales.]]</p>
  </div></div>
 </div>"""),
}

def end(mail="hello", ask="Write to me||Écrivez-moi"):
    three = "" if mail != "hello" else "".join(f'<a class="btn-w line" data-mail="{k}" href="/contact">[[{x}]]</a>' for k, x in (("job", "About a job||Pour un chantier"), ("event", "About an event||Pour une fête"), ("house", "About a house||Pour une maison")))
    return f"""<section class="last" id="contact"><h2>[[Tell me what you need done||Dites-moi ce qu'il vous faut]]</h2>
<p>[[Two lines are enough: what it is, and when you need it. I read every message myself and answer in writing, in English or French.||Deux lignes suffisent : de quoi il s'agit, et pour quand. Je lis chaque message moi-même et je réponds par écrit, en français ou en anglais.]]</p>
<div class="go"><a class="btn-w" data-mail="{mail}" href="/contact">[[{ask}]]</a>{three}</div></section>"""

def hub():
    rows = "".join(f"""<article class="row"><a class="pic" href="{url(s)}" tabindex="-1" aria-hidden="true">{d['photo']}{'' if n == 0 else ' loading="lazy"'}></a>
<div><h3><a href="{url(s)}">[[{d['name']}]]</a></h3><p>[[{d['short']}]]</p>
<dl><div><dt>[[You send||Vous envoyez]]</dt><dd>[[{d['send_short']}]]</dd></div><div><dt>[[You get||Vous recevez]]</dt><dd>[[{d['get_short']}]]</dd></div></dl>
<a class="btn-k" href="{url(s)}">[[See this service||Voir ce service]] <span aria-hidden="true">&rarr;</span></a></div></article>""" for n, (s, d) in enumerate(SERVICES.items()))
    return f"""<section class="hro"><div><h1 class="say"><span>[[Send me the job.||Confiez le travail.]]</span> <span>[[Get it back finished.||Recevez-le terminé.]]</span></h1>
<p class="lead">[[I offer three services: job reports for contractors, guest lists for events, and house records for homeowners. You have nothing to install and nothing to learn. I do the work with software I built, I check it myself, and I send you the finished files.||Je propose trois services : des rapports de chantier pour les artisans, des listes d'invités pour les fêtes, et le dossier complet d'une maison pour les propriétaires. Vous n'avez rien à installer ni à apprendre. Je fais le travail avec des logiciels que j'ai construits, je le vérifie moi-même, et je vous envoie les fichiers terminés.]]</p>
<div class="go"><a class="btn-k" data-mail="hello" href="/contact">[[Tell me what you need||Dites-moi ce qu'il vous faut]]</a><a class="btn-o" href="#services">[[See the three services||Voir les trois services]]</a></div></div>
{facts([("Who it is for||Pour qui", "Contractors, families planning an event, and homeowners||Les artisans, les familles qui préparent une fête et les propriétaires"),
        ("What you send||Ce que vous envoyez", "Your photos, names or papers, in the state they are in today||Vos photos, vos noms ou vos papiers, dans l'état où ils sont aujourd'hui"),
        ("What you get||Ce que vous recevez", "The finished files. They are yours to keep||Les fichiers terminés. Ils sont à vous"),
        ("The price||Le prix", "One price for the finished work, agreed in writing before I start. No subscription||Un seul prix pour le travail terminé, convenu par écrit avant de commencer. Sans abonnement")])}</section>
<section class="services" id="services"><h2>[[The three services||Les trois services]]</h2>{rows}</section>
{end()}
<p class="credit">[[Photographs from Unsplash. App screens show demo data.||Photographies : Unsplash. Les écrans montrent des données de démonstration.]]</p>"""

HOW_STEPS = steps([("You tell me about it||Vous m'en parlez", "Two lines are enough: what it is, and when you need it.||Deux lignes suffisent : de quoi il s'agit, et pour quand."),
    ("I answer in writing||Je réponds par écrit", "You get the exact list of what I will deliver, the date and the price. Nothing starts before you agree.||Vous recevez la liste exacte de ce que je vous remettrai, la date et le prix. Rien ne commence avant votre accord."),
    ("You send what you have||Vous envoyez ce que vous avez", "Photos, names or papers, in the state they are in today.||Photos, noms ou papiers, dans l'état où ils sont aujourd'hui."),
    ("I do the work||Je fais le travail", "The software sorts, counts and prepares. I read, write and correct.||Le logiciel trie, compte et prépare. Moi, je lis, je rédige et je corrige."),
    ("You check it||Vous vérifiez", "You compare the finished work with the list. If something is missing, I fix it.||Vous comparez le travail terminé avec la liste. S'il manque quelque chose, je corrige.")])

HOW_PRICE = """<div class="cols"><div><h3>[[One price for the finished work||Un seul prix pour le travail terminé]]</h3><p>[[I give you the price in writing before I start. You don’t pay for hours, for users or for a subscription. The price depends on how much there is to do, and each service page says what changes it.||Je vous donne le prix par écrit avant de commencer. Vous ne payez ni des heures, ni des utilisateurs, ni un abonnement. Le prix dépend de la quantité de travail, et la page de chaque service dit ce qui le fait varier.]]</p></div>
<div><h3>[[The files belong to you||Les fichiers vous appartiennent]]</h3><p>[[The PDF, the spreadsheet and the photos stay with you, even if we never work together again.||Le PDF, le tableau et les photos vous restent, même si nous ne travaillons plus jamais ensemble.]]</p></div>
<div><h3>[[I check every page||Je vérifie chaque page]]</h3><p>[[The software prepares the work, and I read all of it before it carries your name. If there is a mistake, I correct it.||Le logiciel prépare le travail, et je relis tout avant qu'il porte votre nom. S'il y a une erreur, je la corrige.]]</p></div></div>"""

HOW_WHO = """<div class="who"><img src="@medal.webp" {{Medal with an engraved portrait of William Foteping||Médaille gravée au portrait de William Foteping}} loading="lazy" width="512" height="512"><div><h3>William Foteping</h3><p>[[I am a senior network administrator in Maryland, certified CCNA and AZ-104. I designed and built the three apps behind these services, and I do the work myself, in English and French.||Je suis administrateur réseau senior dans le Maryland, certifié CCNA et AZ-104. J'ai conçu et construit les trois applications qui servent à ces services, et je fais le travail moi-même, en français et en anglais.]]</p>
<p class="go"><a class="btn-o" href="/portfolio">[[See my portfolio||Voir mon portfolio]]</a><a class="btn-o" href="/writing/who-answers-for-the-work">[[Read why I work this way||Lire pourquoi je travaille ainsi]]</a></p></div></div>"""

HOW_BOOKS = """<div class="books">
<a href="https://getsiteproof.vercel.app/#books" target="_blank" rel="noopener"><span><img src="@b1.webp" {{Cover of Proof Pays||Couverture de Proof Pays}} loading="lazy" width="400" height="600"><img src="@b2.webp" {{Cover of Every Job. Every Photo., the SiteProof field guide||Couverture de Every Job. Every Photo., le guide de terrain de SiteProof}} loading="lazy" width="400" height="600"><img src="@b3.webp" {{Cover of Proof on Every Job||Couverture de Proof on Every Job}} loading="lazy" width="400" height="600"></span><h3>[[For contractors, free to read||Pour les artisans, en lecture libre]]</h3><p>[[Proof Pays, Every Job. Every Photo. and Proof on Every Job||Proof Pays, Every Job. Every Photo. et Proof on Every Job, en anglais]]</p></a>
<a href="https://keystone-home-five.vercel.app/book/" target="_blank" rel="noopener"><span><img src="@b4.webp" {{Cover of Inside Your House by William Foteping||Couverture de Inside Your House, de William Foteping}} loading="lazy" width="400" height="602"></span><h3>[[For homeowners, first chapter free||Pour les propriétaires, premier chapitre gratuit]]</h3><p>[[Inside Your House, how every system works and how to keep it running||Inside Your House, comment fonctionne chaque équipement et comment l'entretenir, en anglais]]</p></a></div>"""

MENU = [("", "Overview", "Aperçu"), ("contractors", "Job reports", "Rapports de chantier"), ("hosts", "Guest lists", "Listes d'invités"), ("homeowners", "House records", "Dossier de maison"), ("how-it-works", "How I work", "Ma façon de travailler")]
TITLES = {"contractors": "Job reports for contractors", "hosts": "Invitations and guest lists for events", "homeowners": "House records for homeowners", "how-it-works": "How I work"}
DESCS = {"": "Three services by William Foteping: job reports for contractors, guest lists for events and house records for homeowners. You send what you have and get the finished files.",
         "contractors": "Your crew takes the photos. You get a PDF report, signed change orders, a signed completion form and the final invoice.",
         "hosts": "You give the names. You get the invitations, the final count for the caterer, a gift list and one film, in English and French.",
         "homeowners": "One visit, and you get a list of every system in the house, your papers in order and a ten-year plan.",
         "how-it-works": "How a job goes from the first message to the finished files, how the price is set and who does the work."}

def url(slug): return "/finished-work" + (f"/{slug}" if slug else "")

def menu(cur):
    return '<nav class="f-menu" aria-label="Finished Work"><div>' + "".join(f'<a href="{url(s)}"{" aria-current=\"page\"" if s == cur else ""}>[[{en}||{fr}]]</a>' for s, en, fr in MENU) + "</div></nav>"

def tabs(panes):
    """One point at a time. Without scripts every pane shows, one under the other."""
    bar = "".join(f'<a href="#{i}" id="t-{i}" role="tab" aria-controls="{i}" aria-selected="{"true" if n == 0 else "false"}">[[{x}]]</a>' for n, (i, x, _) in enumerate(panes))
    return f'<div class="f-tabs" role="tablist">{bar}</div>' + "".join(f'<div class="f-pane{" on" if n == 0 else ""}" id="{i}" role="tabpanel" aria-labelledby="t-{i}">{x}</div>' for n, (i, _, x) in enumerate(panes))

def service(slug):
    d = SERVICES[slug]
    price = f"""<div class="cols two"><div><h3>[[One price, in writing||Un seul prix, par écrit]]</h3><p>[[I give you the price before I start. There is no subscription and no charge per hour. It depends on:||Je vous donne le prix avant de commencer. Il n'y a ni abonnement ni tarif horaire. Il dépend de :]]</p>{bullets(d['price'])}</div>
<div><h3>[[What is not included||Ce qui n'est pas compris]]</h3><p>[[{d['no']}]]</p></div></div>"""
    return f"""<section class="hro svc"><div><h1>[[{d['name']}]]</h1><p class="lead">[[{d['lead']}]]</p>
<div class="go"><a class="btn-k" data-mail="{d['mail']}" href="/contact">[[{d['ask']}]]</a><a class="btn-o" href="{d['demo'][0]}" target="_blank" rel="noopener">[[{d['demo'][1]}]]</a></div></div>
<div class="pic">{d['photo']}></div></section>
{facts(d['facts']).replace('class="fx"', 'class="fx four"')}
{tabs([("what-you-get", "What you get||Ce que vous recevez", f'<div class="cols two"><div>{bullets(d["get"])}</div><p class="done">[[{d["done"]}]]</p></div>'),
       ("example", "See an example||Voir un exemple", d["example"]),
       ("how-it-goes", "How it goes||Le déroulement", steps(d["steps"])),
       ("price", "The price||Le prix", price)])}
{end(d['mail'], d['ask'])}"""

def how():
    return f"""<section class="hro solo"><div><h1>[[How I work||Ma façon de travailler]]</h1><p class="lead">[[When you buy an app, the work is still yours to do. Here you buy the finished work. I use the app, check the result and hand it over.||Quand vous achetez une application, le travail reste à faire, et c'est vous qui le faites. Ici, vous achetez le travail terminé. J'utilise l'application, je vérifie le résultat et je vous le remets.]]</p></div></section>
{tabs([("steps", "The five steps||Les cinq étapes", HOW_STEPS), ("price", "Price and promises||Prix et engagements", HOW_PRICE), ("who", "Who does the work||Qui fait le travail", HOW_WHO), ("books", "The books||Les livres", HOW_BOOKS)])}
{end()}"""

def body(slug): return hub() if not slug else how() if slug == "how-it-works" else service(slug)

def pages(typo, head, header, footer):
    """Yields (file, html). Visitors write through links that never show an address."""
    extra = f'<link rel="stylesheet" href="{_v("/assets/finished.css")}"><script src="{_v("/assets/finished.js")}" defer></script>'
    for slug, _, _ in MENU:
        yield url(slug)[1:] + ".html", (head(TITLES.get(slug, "Finished Work"), DESCS[slug], url(slug), extra) + header("finished")
            + render(f'<div class="fw" id="top">{menu(slug)}\n{body(slug)}\n</div>', typo) + footer())
