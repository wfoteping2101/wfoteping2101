"""Finished Work: three apps sold as done-for-you services. A short first page, then one page per service.
The page keeps its own look (assets/finished.css) inside the site's header and footer.
Text is [[English||French]]; the language buttons of the site swap it."""
import html, os, re, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;700;800&family=Newsreader:ital,opsz,wght@0,6..72,300;0,6..72,400;1,6..72,300&family=Spline+Sans+Mono:wght@300;400&display=swap">'

def _v(rel):
    return rel + "?v=" + hashlib.sha1(open(os.path.join(HERE, rel.lstrip("/")), "rb").read()).hexdigest()[:8]

def render(src, typo):
    """[[en||fr]] becomes swappable text, {{en||fr}} an alt text, @name.webp a versioned image."""
    src = re.sub(r"\[\[(.+?)\|\|(.+?)\]\]", lambda m: f'<span data-fr="{html.escape(typo(m[2]), quote=True)}">{m[1]}</span>', src, flags=re.S)
    src = re.sub(r"\{\{(.+?)\|\|(.+?)\}\}", lambda m: f'alt="{html.escape(m[1], quote=True)}" data-alt-fr="{html.escape(typo(m[2]), quote=True)}"', src, flags=re.S)
    return re.sub(r'src="@([\w.-]+)"', lambda m: f'src="{_v("/assets/finished/" + m[1])}"', src)

HUB = """<section class="f-hero">
 <h1>
  <span class="l">[[I||J'ai]] <span class="mk">[[built||construit]]<svg class="u" viewBox="0 0 200 24" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" stroke-width="7" d="M4 14C48 6 96 5 196 9C140 10 84 13 30 20"/></svg></span> [[the software.||le logiciel.]]</span>
  <span class="l">[[I also||Je fais aussi]] <span class="mk c1">[[do the work.||le travail.]]<svg class="o" viewBox="0 0 400 130" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" stroke-width="5" d="M92 22C170 4 330 2 378 44C418 84 300 122 176 122C70 122 4 98 12 62C20 26 130 10 262 14"/></svg></span></span>
 </h1>
 <p>[[Three services for contractors, hosts and homeowners. You hand me the job, the guest list or the house. You get back the finished file, and you never have to learn the app that made it.||Trois services pour les artisans, les hôtes et les propriétaires. Vous me confiez le chantier, la liste d'invités ou la maison. Je vous rends le dossier terminé, et vous n'avez jamais à apprendre l'application qui l'a produit.]]</p>
</section>

<section class="f-grid hub" aria-label="Services">
 <div class="cell"><a class="sq ph" href="/finished-work/contractors"><img src="@crew.webp" {{A contractor in a yellow hard hat checking his phone on site||Un artisan en casque jaune consulte son téléphone sur le chantier}}><span class="f-tag f-mono">[[SiteProof, for contractors||SiteProof, pour les artisans]]</span><span><h2>[[Your crew takes the photos.<br>I finish the paperwork.||Votre équipe prend les photos.<br>Je termine les papiers.]]</h2><p class="by">[[Reports, change orders and sign-offs, job by job||Rapports, avenants et réceptions signées, chantier par chantier]]<span class="go">[[See the service||Voir le service]] &rarr;</span></p></span></a></div>
 <div class="cell"><a class="sq ph" href="/finished-work/hosts"><img src="@seal.webp" {{Hands pressing a wax seal onto an envelope||Des mains pressent un sceau de cire sur une enveloppe}}><span class="f-tag f-mono">[[Party Party Party, for hosts||Party Party Party, pour les hôtes]]</span><span><h2>[[You give me the names.<br>I give you the final count.||Vous me donnez les noms.<br>Je vous donne le compte final.]]</h2><p class="by">[[Invitations, replies and the film, in English or French||Invitations, réponses et film, en français ou en anglais]]<span class="go">[[See the service||Voir le service]] &rarr;</span></p></span></a></div>
 <div class="cell"><a class="sq ph lo" href="/finished-work/homeowners"><img src="@house.webp" {{A white two-story house with a covered porch in autumn||Une maison blanche à étage, avec une galerie couverte, en automne}}><span class="f-tag f-mono">[[Keystone, for homes||Keystone, pour les maisons]]</span><span><h2>[[I walk the house once.<br>You see ten years ahead.||Je visite la maison une fois.<br>Vous voyez dix ans devant.]]</h2><p class="by">[[Every system, every paper, every likely replacement||Chaque équipement, chaque papier, chaque remplacement probable]]<span class="go">[[See the service||Voir le service]] &rarr;</span></p></span></a></div>
 <div class="cell"><a class="sq dark" href="/finished-work/how-it-works" style="background:var(--amber)"><span class="f-tag f-mono">[[Service as software||Le service comme logiciel]]</span><div class="say" id="say"><p>[[A subscription sells you a tool.||Un abonnement vous vend un outil.]]</p><p>[[I sell the work, finished.||Moi, je vends le travail terminé.]]</p></div><p class="by">[[Four steps, three rules and who does the work||Quatre étapes, trois règles et qui fait le travail]]<span class="go">[[See how it works||Voir comment ça marche]] &rarr;</span></p></a></div>
</section>

<section class="f-end" id="contact">
 <h2>[[Send me the first one.||Envoyez-moi le premier.]]</h2>
 <p class="ask">[[Say whether it is a job, an event or a house. I read and answer every message myself, in English or French.||Dites-moi s'il s'agit d'un chantier, d'une fête ou d'une maison. Je lis chaque message et j'y réponds moi-même, en français ou en anglais.]]</p>
 <a class="f-mail" data-mail="hello" href="/contact">[[Write to me||Écrivez-moi]]</a>
 <div class="f-btns">
  <a class="f-pill" data-mail="job" href="/contact">[[A job||Un chantier]]</a>
  <a class="f-pill" data-mail="event" href="/contact">[[An event||Une fête]]</a>
  <a class="f-pill" data-mail="house" href="/contact">[[A house||Une maison]]</a>
 </div>
 <div class="legal"><p>[[Photographs from Unsplash. App screens show demo data.||Photographies : Unsplash. Les écrans montrent des données de démonstration.]]</p>
 <button class="mo f-mono" id="motion" type="button" aria-pressed="true">[[Motion||Animation]]<i></i></button></div>
</section>"""

# slug: (accent color, top, example, what you get, what you send, who does what, when it is done)
SERVICES = {
 "contractors": ("--c:var(--blue)",
""" <div class="f-top">
  <div><p class="f-mono">[[SiteProof, the job file||SiteProof, le dossier de chantier]]</p><h1>[[Every job closed with proof.||Chaque chantier clos, preuves à l'appui.]]</h1></div>
  <div><p class="lead">[[The photos are in four phones. The change order was agreed in the driveway. Now the customer questions the last invoice, and you spend Sunday night looking for the picture of the pipe before the wall was closed.||Les photos sont dans quatre téléphones. Le supplément a été accepté sur le pas de la porte. Maintenant le client conteste la dernière facture, et vous passez votre dimanche soir à chercher la photo du tuyau avant que le mur soit refermé.]]</p>
  <p class="who">[[For remodelers, roofers, painters and general contractors with crews of 1 to 15, and for property managers turning units between tenants.||Pour les rénovateurs, couvreurs, peintres et entreprises générales de 1 à 15 personnes, et pour les gestionnaires qui remettent des logements en état entre deux locataires.]]</p>
  <div class="f-btns"><a class="f-pill" data-mail="job" href="/contact">[[Send me one finished job||Envoyez-moi un chantier terminé]]</a><a class="f-pill o" href="https://getsiteproof.vercel.app/demo" target="_blank" rel="noopener">[[Try the SiteProof demo||Essayer la démo SiteProof]]</a></div></div>
 </div>""",
""" <div class="f-grid show">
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
 </div>""",
"""<div><h3>[[You get, for each job||Vous recevez, pour chaque chantier]]</h3><ul class="list">
   <li>[[A Before and After report in PDF, under your logo, with every photo dated and captioned||Un rapport avant et après en PDF, à votre logo, avec chaque photo datée et légendée]]</li>
   <li>[[A private page where your customer follows the job day by day||Une page privée où votre client suit le chantier jour après jour]]</li>
   <li>[[Each change order written up and sent for signature before the extra work starts||Chaque avenant rédigé et envoyé à la signature avant le début des travaux supplémentaires]]</li>
   <li>[[A completion sign-off that keeps the name, the signature, the time and the exact wording together||Une réception de travaux qui garde ensemble le nom, la signature, l'heure et le texte exact]]</li>
   <li>[[The final invoice, matched to the work that was signed||La facture finale, conforme aux travaux signés]]</li></ul></div>""",
"""<div><h3>[[You send||Vous envoyez]]</h3><ul class="list">
   <li>[[Photos. Your crew opens one link on any phone, without an account||Les photos. Votre équipe ouvre un lien sur n'importe quel téléphone, sans compte]]</li>
   <li>[[A voice note when something changes on site||Un message vocal quand quelque chose change sur place]]</li>
   <li>[[Your logo, once||Votre logo, une seule fois]]</li></ul></div>""",
"""<div class="soft"><h3>[[The software does this||Le logiciel fait ceci]]</h3><ul class="list">
    <li>[[Sorts every photo by job, date and stage||Il classe chaque photo par chantier, date et étape]]</li>
    <li>[[Keeps the original under every arrow and circle drawn on it||Il garde l'original sous chaque flèche et chaque cercle dessinés dessus]]</li>
    <li>[[Collects the signature and builds the PDF||Il recueille la signature et compose le PDF]]</li></ul></div>
   <div class="me"><h3>[[I do this myself||Je fais ceci moi-même]]</h3><ul class="list">
    <li>[[I look at every photo and write its caption||Je regarde chaque photo et j'écris sa légende]]</li>
    <li>[[I ask your crew for the missing shot while the wall is still open||Je demande à votre équipe la photo manquante tant que le mur est encore ouvert]]</li>
    <li>[[I turn your voice note into a change order your customer can read||Je transforme votre message vocal en un avenant que votre client peut lire]]</li>
    <li>[[I check the report before it goes out under your name||Je vérifie le rapport avant qu'il parte à votre nom]]</li></ul></div>""",
"""<p>[[<strong>It is done when</strong> the report is in your inbox, the sign-off carries your customer’s signature, and no stage of the job is missing a photo.||<strong>C'est terminé quand</strong> le rapport est dans votre messagerie, que la réception porte la signature de votre client et qu'aucune étape du chantier ne manque de photo.]]</p><p>[[I don’t price your work, pull permits or give legal advice.||Je ne chiffre pas vos travaux, je ne demande pas de permis et je ne donne pas de conseil juridique.]]</p>"""),
 "hosts": ("--c:var(--ochre)",
""" <div class="f-top">
  <div><p class="f-mono">[[Party Party Party, the guest desk||Party Party Party, le bureau des invités]]</p><h1>[[The invitation, the count and the film.||L'invitation, le compte et le film.]]</h1></div>
  <div><p class="lead">[[Half the family answers in the group chat, an aunt calls, two cousins never say. The caterer wants a number on Friday. And after the party, the best videos stay on other people’s phones.||La moitié de la famille répond dans le groupe, une tante appelle, deux cousins ne disent rien. Le traiteur veut un chiffre vendredi. Et après la fête, les plus belles vidéos restent dans les téléphones des autres.]]</p>
  <p class="who">[[For weddings, birthdays, christenings, graduations and small galas of up to 100 guests, and for families who write in English and in French.||Pour les mariages, anniversaires, baptêmes, remises de diplôme et petits galas jusqu'à 100 invités, et pour les familles qui écrivent en français et en anglais.]]</p>
  <div class="f-btns"><a class="f-pill" data-mail="event" href="/contact">[[Send me your guest list||Envoyez-moi votre liste d'invités]]</a><a class="f-pill o" href="https://party-party-party.vercel.app/apps/under-seal/demo/magnolia-hall" target="_blank" rel="noopener">[[Break the seal yourself||Brisez le sceau vous-même]]</a></div></div>
 </div>""",
""" <div class="f-grid show">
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
 </div>""",
"""<div><h3>[[You get, for each event||Vous recevez, pour chaque fête]]</h3><ul class="list">
   <li>[[An invitation designed with you, in English, in French or in both||Une invitation conçue avec vous, en français, en anglais ou dans les deux langues]]</li>
   <li>[[One private link per household, with their name on a sealed envelope||Un lien privé par foyer, avec leur nom sur une enveloppe scellée]]</li>
   <li>[[The final count for the caterer, with menus and allergies||Le compte final pour le traiteur, avec les menus et les allergies]]</li>
   <li>[[A gift list inside the invitation, where friends claim a gift in secret so nobody buys it twice||Une liste de cadeaux dans l'invitation, où chacun réserve son cadeau en secret pour que personne ne l'achète deux fois]]</li>
   <li>[[A sign for each table, then one film of everyone’s clips with their names in the credits||Un panneau par table, puis un film avec les vidéos de tous et leurs noms au générique]]</li></ul></div>""",
"""<div><h3>[[You send||Vous envoyez]]</h3><ul class="list">
   <li>[[The date, the place and the names. A photo of a notebook page is enough||La date, le lieu et les noms. La photo d'une page de cahier suffit]]</li>
   <li>[[The invitations. You text each link yourself, because people answer people they know||Les invitations. Vous envoyez chaque lien vous-même, car on répond aux gens que l'on connaît]]</li></ul></div>""",
"""<div class="soft"><h3>[[The software does this||Le logiciel fait ceci]]</h3><ul class="list">
    <li>[[Addresses each envelope and counts each reply||Il adresse chaque enveloppe et compte chaque réponse]]</li>
    <li>[[Gathers photos and clips from every phone, with no app to install||Il rassemble les photos et les vidéos de tous les téléphones, sans application à installer]]</li>
    <li>[[Puts the film together and rolls the credits||Il monte le film et déroule le générique]]</li></ul></div>
   <div class="me"><h3>[[I do this myself||Je fais ceci moi-même]]</h3><ul class="list">
    <li>[[I set your card and check every name, accent and spelling, in both languages||Je compose votre carte et je vérifie chaque nom, chaque accent, chaque orthographe, dans les deux langues]]</li>
    <li>[[I give each household its seats||J'attribue ses places à chaque foyer]]</li>
    <li>[[I tell you who hasn’t opened theirs, so you know who to call||Je vous dis qui n'a pas ouvert la sienne, pour que vous sachiez qui appeler]]</li>
    <li>[[I watch the whole film before anyone else does||Je regarde le film en entier avant tout le monde]]</li></ul></div>""",
"""<p>[[<strong>It is done when</strong> each household is marked coming, declined or waiting, your caterer has the sheet, and the film is on your phone.||<strong>C'est terminé quand</strong> chaque foyer est noté présent, absent ou en attente, que votre traiteur a la feuille et que le film est dans votre téléphone.]]</p><p>[[I don’t book venues, caterers or musicians.||Je ne réserve ni salle, ni traiteur, ni musiciens.]]</p>"""),
 "homeowners": ("--c:#D8C9A9",
""" <div class="f-top">
  <div><p class="f-mono">[[Keystone, the house file||Keystone, le dossier de la maison]]</p><h1>[[Your whole house, written down.||Toute votre maison, par écrit.]]</h1></div>
  <div><p class="lead">[[You learn the age of the water heater on the day it leaks. The warranty is in a drawer, the permit is in an old email, and nobody remembers what year the roof was done.||Vous apprenez l'âge du chauffe-eau le jour où il fuit. La garantie est dans un tiroir, le permis dans un vieux courriel, et personne ne se souvient de l'année de la toiture.]]</p>
  <p class="who">[[For new homeowners, families about to sell, landlords with a few units and small HOA boards. House visits in Maryland, Washington, D.C. and Virginia.||Pour les nouveaux propriétaires, les familles qui vont vendre, les bailleurs de quelques logements et les petites copropriétés. Visites dans le Maryland, à Washington et en Virginie.]]</p>
  <div class="f-btns"><a class="f-pill" data-mail="house" href="/contact">[[Book the house visit||Réserver la visite]]</a><a class="f-pill o" href="https://keystone-home-five.vercel.app/" target="_blank" rel="noopener">[[Explore the demo house||Explorer la maison de démonstration]]</a></div></div>
 </div>""",
""" <div class="f-grid show">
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
 </div>""",
"""<div><h3>[[You get, for each house||Vous recevez, pour chaque maison]]</h3><ul class="list">
   <li>[[Every system listed with its brand, model, year and stage of life||Chaque équipement avec sa marque, son modèle, son année et son stade de vie]]</li>
   <li>[[Your warranties, manuals, permits and inspections filed with the system they belong to||Vos garanties, notices, permis et inspections, classés avec l'équipement concerné]]</li>
   <li>[[A ten-year plan of what may need replacing, in which year, and what to set aside each month||Un plan sur dix ans : ce qu'il faudra peut-être remplacer, en quelle année, et combien mettre de côté chaque mois]]</li>
   <li>[[A Home History Report to hand to a buyer, an insurer or a lender||Un historique de la maison à remettre à un acheteur, un assureur ou un prêteur]]</li>
   <li>[[A maintenance calendar that starts with what is overdue||Un calendrier d'entretien qui commence par ce qui est en retard]]</li></ul></div>""",
"""<div><h3>[[You send||Vous donnez]]</h3><ul class="list">
   <li>[[One visit, from the attic to the basement||Une visite, du grenier au sous-sol]]</li>
   <li>[[The drawer of papers, unsorted||Le tiroir de papiers, en vrac]]</li>
   <li>[[What you remember. “The roof was before the baby” is a date I can work with||Vos souvenirs. « La toiture, c'était avant le bébé » est une date qui me suffit]]</li></ul></div>""",
"""<div class="soft"><h3>[[The software does this||Le logiciel fait ceci]]</h3><ul class="list">
    <li>[[Estimates the life left in each system and what replacing it may cost||Il estime la vie restante de chaque équipement et le coût probable de son remplacement]]</li>
    <li>[[Spreads those costs over ten years, with inflation||Il répartit ces coûts sur dix ans, avec l'inflation]]</li>
    <li>[[Reminds you what is due and prints the report||Il vous rappelle les échéances et imprime le rapport]]</li></ul></div>
   <div class="me"><h3>[[I do this myself||Je fais ceci moi-même]]</h3><ul class="list">
    <li>[[I walk the house with you and photograph every label||Je parcours la maison avec vous et je photographie chaque étiquette]]</li>
    <li>[[I read the model and serial numbers and enter them||Je relève les numéros de modèle et de série, et je les saisis]]</li>
    <li>[[I sort the drawer of papers||Je trie le tiroir de papiers]]</li>
    <li>[[I go through the plan with you, line by line||Je relis le plan avec vous, ligne par ligne]]</li></ul></div>""",
"""<p>[[<strong>It is done when</strong> you can ask how old anything in the house is and find the answer, with its label and its papers, in one place.||<strong>C'est terminé quand</strong> vous pouvez demander l'âge de n'importe quoi dans la maison et trouver la réponse, avec son étiquette et ses papiers, au même endroit.]]</p><p>[[This is not a home inspection, and an estimate is not a quote.||Ce n'est pas une inspection immobilière, et une estimation n'est pas un devis.]]</p>"""),
}

STEPS = """<ol class="f-steps">
 <li class="cell"><b>1</b><h3>[[Tell me about it||Dites-moi tout]]</h3><p>[[Two lines are enough: what it is, and when you need it.||Deux lignes suffisent : de quoi il s'agit, et pour quand.]]</p></li>
 <li class="cell"><b>2</b><h3>[[I answer in writing||Je réponds par écrit]]</h3><p>[[The exact list of what you will get, the date and the price.||La liste exacte de ce que vous recevrez, la date et le prix.]]</p></li>
 <li class="cell"><b>3</b><h3>[[Send what you have||Envoyez ce que vous avez]]</h3><p>[[Photos, names or papers, in the state they are in today.||Photos, noms ou papiers, dans l'état où ils sont aujourd'hui.]]</p></li>
 <li class="cell"><b>4</b><h3>[[Check it off||Vérifiez]]</h3><p>[[You compare the finished work with the list. If something is missing, I fix it.||Vous comparez le travail terminé avec la liste. S'il manque quelque chose, je corrige.]]</p></li>
</ol>"""

RULES = """<div class="f-grid three">
 <div class="cell"><div class="sq" style="background:var(--green)"><span class="f-tag f-mono">[[The price||Le prix]]</span><div class="say">[[One price for the finished work, agreed in writing before I start. No seats, no hours, no subscription to forget.||Un seul prix pour le travail terminé, convenu par écrit avant de commencer. Ni licences, ni heures, ni abonnement oublié.]]</div><p class="by"></p></div></div>
 <div class="cell"><div class="sq" style="background:#000"><span class="f-tag f-mono">[[The check||La vérification]]</span><div class="say">[[The software prepares. I read every page before it carries your name.||Le logiciel prépare. Je lis chaque page avant qu'elle porte votre nom.]]</div><p class="by"></p></div></div>
 <div class="cell"><div class="sq" style="background:var(--ochre)"><span class="f-tag f-mono">[[The files||Les fichiers]]</span><div class="say">[[They are yours. The PDF, the spreadsheet and the photos stay with you, even if we never work together again.||Ils sont à vous. Le PDF, le tableau et les photos vous restent, même si nous ne travaillons plus jamais ensemble.]]</div><p class="by"></p></div></div>
</div>"""

ABOUT = """<div class="f-grid one">
 <div class="cell"><a class="sq" style="background:#111" href="/portfolio"><span class="f-tag f-mono">[[Who does the work||Qui fait le travail]]</span><img class="medal" src="@medal.webp" {{Medal with an engraved portrait of William Foteping||Médaille gravée au portrait de William Foteping}} loading="lazy"><span><h2>William Foteping</h2><p class="by">[[Senior network administrator, CCNA and AZ-104. I design, build and run all three apps from Maryland, in English and French. See my portfolio.||Administrateur réseau senior, CCNA et AZ-104. Je conçois, construis et fais tourner les trois applications depuis le Maryland, en français et en anglais. Voir mon portfolio.]]</p></span></a></div>
</div>"""

BOOKS = """<div class="f-grid">
 <div class="cell"><a class="sq dark" style="background:#E9DFCF" href="https://getsiteproof.vercel.app/#books" target="_blank" rel="noopener"><span class="f-tag f-mono">[[For contractors, free to read||Pour les artisans, en lecture libre]]</span><div class="f-books"><img src="@b1.webp" {{Cover of Proof Pays||Couverture de Proof Pays}} loading="lazy"><img src="@b2.webp" {{Cover of Every Job. Every Photo., the SiteProof field guide||Couverture de Every Job. Every Photo., le guide de terrain de SiteProof}} loading="lazy"><img src="@b3.webp" {{Cover of Proof on Every Job||Couverture de Proof on Every Job}} loading="lazy"></div><p class="by">[[Proof Pays, Proof on Every Job, and the SiteProof Field Guide||Proof Pays, Proof on Every Job et le guide de terrain de SiteProof, en anglais]]</p></a></div>
 <div class="cell"><a class="sq dark" style="background:#C9D3C4" href="https://keystone-home-five.vercel.app/book/" target="_blank" rel="noopener"><span class="f-tag f-mono">[[For homeowners, first chapter free||Pour les propriétaires, premier chapitre gratuit]]</span><img class="bk" src="@b4.webp" {{Cover of Inside Your House by William Foteping||Couverture de Inside Your House, de William Foteping}} loading="lazy"><p class="by">[[Inside Your House, how every system works and how to keep it running||Inside Your House, comment fonctionne chaque équipement et comment l'entretenir, en anglais]]</p></a></div>
</div>"""

MENU = [("", "Overview", "Aperçu"), ("contractors", "Contractors", "Artisans"), ("hosts", "Hosts", "Hôtes"), ("homeowners", "Homeowners", "Propriétaires"), ("how-it-works", "How it works", "Comment ça marche")]
TITLES = {"contractors": "Finished job files for contractors", "hosts": "The guest desk for hosts", "homeowners": "The house file for homeowners", "how-it-works": "How it works"}
DESCS = {"": "I built the software and I also do the work: finished job files for contractors, guest lists and invitations for hosts, house files for homeowners.",
         "contractors": "Your crew takes the photos and you get the finished job file: reports, change orders and a signed completion.",
         "hosts": "You give the names and you get the final count: invitations, replies, menus and one film, in English and French.",
         "homeowners": "One visit, and you get your whole house written down: every system, every paper and a ten-year plan.",
         "how-it-works": "Four steps, three rules, who does the work and the books behind it."}

def url(slug): return "/finished-work" + (f"/{slug}" if slug else "")

def menu(cur):
    return '<nav class="f-menu" aria-label="Finished Work"><div>' + "".join(f'<a href="{url(s)}"{" aria-current=\"page\"" if s == cur else ""}>[[{en}||{fr}]]</a>' for s, en, fr in MENU) + "</div></nav>"

def tabs(panes):
    """One point at a time. Without scripts every pane shows, one under the other."""
    bar = "".join(f'<a href="#{i}" id="t-{i}" role="tab" aria-controls="{i}" aria-selected="{"true" if n == 0 else "false"}">[[{en}||{fr}]]</a>' for n, (i, en, fr, _) in enumerate(panes))
    return f'<div class="f-tabs" role="tablist">{bar}</div>' + "".join(f'<div class="f-pane{" on" if n == 0 else ""}" id="{i}" role="tabpanel" aria-labelledby="t-{i}">\n{x}\n</div>' for n, (i, _, _, x) in enumerate(panes))

def next_link(cur):
    order = [m for m in MENU if m[0]]
    s, en, fr = order[([m[0] for m in order].index(cur) + 1) % len(order)]
    return f'<nav class="f-next" aria-label="Next"><a href="/finished-work">&larr; [[Overview||Aperçu]]</a><a href="{url(s)}">[[Next: {en}||Suite : {fr}]] &rarr;</a></nav>'

def body(slug):
    if not slug: return HUB
    if slug == "how-it-works":
        return ('<section class="svc" style="--c:var(--amber)"><div class="f-top solo"><div><p class="f-mono">[[For every job||Pour chaque travail]]</p><h1>[[How it works||Comment ça marche]]</h1></div></div>'
                + tabs([("steps", "The steps", "Les étapes", STEPS), ("rules", "The rules", "Les règles", RULES), ("who", "Who does it", "Qui le fait", ABOUT), ("books", "The books", "Les livres", BOOKS)]) + "</section>" + next_link(slug))
    style, top, show, get, send, split, done = SERVICES[slug]
    return (f'<section class="svc" style="{style}">\n{top}\n'
            + tabs([("what-you-get", "What you get", "Ce que vous recevez", f'<div class="f-body">{get}<div class="done">{done}</div></div>'),
                    ("example", "An example", "Un exemple", show),
                    ("who-does-what", "Your part and mine", "Votre part et la mienne", f'<div class="f-body three">{send}{split}</div>')])
            + "</section>" + next_link(slug))

def pages(typo, head, header, footer):
    """Yields (file, html). Visitors write through links that never show an address."""
    extra = FONTS + f'<link rel="stylesheet" href="{_v("/assets/finished.css")}"><script src="{_v("/assets/finished.js")}" defer></script>'
    for slug, _, _ in MENU:
        html_ = head(TITLES.get(slug, "Finished Work"), DESCS[slug], url(slug), extra) + header("finished") + render(f'<div class="fw" id="top">{menu(slug)}\n{body(slug)}\n</div>', typo) + footer()
        yield url(slug)[1:] + ".html", html_
