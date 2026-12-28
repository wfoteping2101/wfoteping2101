# Portfolio cards: one short tag, one plain sentence (the main point of the site) and four technology logos.
# Every card shows the same amount of text, so the grid stays even. Keys of "logos" are in logos.py.
CARDS = {
    "party-party-party": {
        "tag": ("Platform for occasions", "Plateforme pour les occasions"),
        "line": ("Thirty-nine small tools for invitations, photos, letters, gifts and family stories, with one private link per guest.",
                 "Trente-neuf petits outils pour les invitations, les photos, les lettres, les cadeaux et les histoires de famille, avec un lien privé par invité."),
        "logos": ["nextdotjs", "postgresql", "stripe", "vercel"]},
    "network-atlas": {
        "tag": ("Network engineering academy", "Académie d’ingénierie réseau"),
        "line": ("Networking learned on one simulated network: lessons, live figures, labs and outages to fix.",
                 "Le réseau appris sur un seul réseau simulé : leçons, figures animées, laboratoires et pannes."),
        "logos": ["nextdotjs", "typescript", "supabase", "stripe"]},
    "la-cour": {
        "tag": ("Browser games", "Jeux dans le navigateur"),
        "line": ("Twenty-four original 3D games on one shared engine, playable on a phone, a computer or with a controller.",
                 "Vingt-quatre jeux 3D originaux sur un seul moteur commun, jouables sur téléphone, sur ordinateur ou à la manette."),
        "logos": ["threedotjs", "javascript", "nodedotjs", "vercel"]},
    "netatlas": {
        "tag": ("Network documentation", "Documentation réseau"),
        "line": ("Every site, rack, port and cable in one model, with each connection traced from the switch port to the desk.",
                 "Chaque site, baie, port et câble dans un seul modèle, chaque connexion suivie du port de commutateur jusqu’au poste."),
        "logos": ["nextdotjs", "postgresql", "typescript", "vercel"]},
    "mainstreet": {
        "tag": ("Small business platform", "Plateforme pour petites entreprises"),
        "line": ("One account for a small business: answers to business questions, an AI receptionist for the phone line, invoicing and IT services.",
                 "Un seul compte pour une petite entreprise : des réponses aux questions de gestion, un assistant téléphonique intelligent, la facturation et l’informatique."),
        "logos": ["nextdotjs", "supabase", "claude", "stripe"]},
    "careersignal": {
        "tag": ("Career intelligence", "Pilotage de carrière"),
        "line": ("A private job search workspace where every score and resume line traces back to evidence I approved.",
                 "Un espace privé de recherche d’emploi où chaque score et chaque ligne de CV renvoient à une preuve que j’ai approuvée."),
        "logos": ["nextdotjs", "postgresql", "claude", "vercel"]},
    "road-to-congress": {
        "tag": ("Civic education", "Éducation civique"),
        "line": ("A nonpartisan academy on Congress and citizenship, with explorers, labs, a simulator and a book in French.",
                 "Une académie non partisane sur le Congrès et la citoyenneté, avec explorateurs, laboratoires, simulateur et livre en français."),
        "logos": ["nextdotjs", "react", "supabase", "vercel"]},
    "tachi-law-firm": {
        "tag": ("Law firm platform", "Plateforme pour cabinet d’avocats"),
        "line": ("A law firm’s website, legal information chat, client portal and office workspace in one system.",
                 "Le site, le chat d’information juridique, le portail client et l’espace de travail d’un cabinet d’avocats, en un seul système."),
        "logos": ["nextdotjs", "postgresql", "claude", "stripe"]},
    "thales": {
        "tag": ("Trading school", "École de trading"),
        "line": ("A French course that teaches options trading, with practice on simulated money.",
                 "Un cours en français pour apprendre à trader les options, avec de l’argent fictif."),
        "logos": ["astro", "supabase", "stripe", "claude"]},
    "siteproof": {
        "tag": ("Contractor app", "App pour artisans"),
        "line": ("Contractors keep the photos, logs and reports of every job in one place.",
                 "Les artisans gardent les photos, journaux et rapports de chaque chantier au même endroit."),
        "logos": ["nextdotjs", "postgresql", "supabase", "tailwindcss"]},
    "graal": {
        "tag": ("Explainer and novel", "Exposé et roman"),
        "line": ("Shows what happens to the economy if AI replaces most jobs, then tells it as a novel.",
                 "Montre ce que devient l’économie si l’IA remplace la plupart des emplois, puis le raconte en roman."),
        "logos": ["html5", "javascript", "nodedotjs", "vercel"]},
    "cyvaren": {
        "tag": ("App security", "Sécurité des apps"),
        "line": ("Reads the code of an app built with AI and shows where it is exposed, with the fix.",
                 "Lit le code d’une app faite avec l’IA et montre où elle est exposée, avec la correction."),
        "logos": ["typescript", "nextdotjs", "fastify", "drizzle"]},
    "keystone": {
        "tag": ("Home management", "Gestion de maison"),
        "line": ("Helps homeowners understand their house, keep its records and plan every repair.",
                 "Aide les propriétaires à comprendre leur maison, garder ses dossiers et prévoir chaque réparation."),
        "logos": ["react", "typescript", "supabase", "vite"]},
    "uplink": {
        "tag": ("IT training", "Formation IT"),
        "line": ("Takes you from help desk to network engineer with real tickets, labs and practice exams.",
                 "Mène du support informatique à l’ingénierie réseau avec de vrais tickets, des labos et des examens blancs."),
        "logos": ["react", "typescript", "postgresql", "stripe"]},
    "theora-care": {
        "tag": ("Care home platform", "Plateforme pour résidences d’accueil"),
        "line": ("Lets caregivers record care at the bedside, managers review and families see only what is shared.",
                 "Permet aux aides-soignantes de tout noter au chevet, aux responsables de vérifier et aux familles de ne voir que ce qui est partagé."),
        "logos": ["nextdotjs", "react", "supabase", "vitest"]},
    "etali": {
        "tag": ("Small business tool", "Outil pour entrepreneurs"),
        "line": ("Helps people in Africa turn what they know how to do into a working business.",
                 "Aide les gens en Afrique à transformer leur savoir-faire en une vraie activité."),
        "logos": ["nextdotjs", "react", "tailwindcss", "prisma"]},
    "paradoxe-studio": {
        "tag": ("AI video studio", "Studio vidéo IA"),
        "line": ("Turns a one-sentence idea into a finished video episode, and you approve each step.",
                 "Transforme une idée d’une phrase en épisode vidéo fini, et vous validez chaque étape."),
        "logos": ["javascript", "html5", "css3", "claude"]},
    "ocd-live": {
        "tag": ("Live-selling bookings", "Réservation de lives"),
        "line": ("Lets entrepreneurs book a live-selling session on TikTok, in the studio or remotely.",
                 "Permet aux entrepreneurs de réserver une vente en direct sur TikTok, au studio ou à distance."),
        "logos": ["html5", "javascript", "claude", "googlechrome"]},
    "saga-1884": {
        "tag": ("Novel in French", "Roman en français"),
        "line": ("A free novel in French about an invented dictatorship in the real Cameroon.",
                 "Un roman gratuit en français sur une dictature inventée dans le vrai Cameroun."),
        "logos": ["javascript", "threedotjs", "python", "vercel"]},
    "cameroun-citoyen": {
        "tag": ("Civic guide", "Guide civique"),
        "line": ("Explains Cameroon’s political parties and elections so voters can compare them.",
                 "Explique les partis politiques et les élections du Cameroun pour que chacun puisse comparer."),
        "logos": ["react", "threedotjs", "javascript", "vercel"]},
    "bobine": {
        "tag": ("AI video editor", "Montage vidéo IA"),
        "line": ("You film on your phone and Bobine edits the video for you, in French or English.",
                 "Vous filmez avec votre téléphone et Bobine fait le montage, en français ou en anglais."),
        "logos": ["react", "vite", "supabase", "stripe"]},
    "rushes": {
        "tag": ("Film discovery", "Découverte de films"),
        "line": ("Watch movie trailers one by one to find what to watch, and where to stream it.",
                 "Regardez les bandes-annonces une à une pour choisir un film, et où le voir."),
        "logos": ["javascript", "themoviedatabase", "youtube", "vercel"]},
    "mosaic": {
        "tag": ("Study app", "App d’étude"),
        "line": ("Turns your lessons into clear notes, then has you explain them in your own words.",
                 "Transforme vos cours en notes claires, puis vous les fait expliquer avec vos mots."),
        "logos": ["nextdotjs", "supabase", "webassembly", "claude"]},
    "african-playhouse": {
        "tag": ("African games", "Jeux africains"),
        "line": ("Play traditional African board games, like Oware and Songo, in your browser.",
                 "Jouez aux jeux de société africains, comme l’awalé et le songo, dans votre navigateur."),
        "logos": ["react", "supabase", "netlify", "javascript"]},
    "ndamba": {
        "tag": ("Football coaching", "Coaching de football"),
        "line": ("A football app that helps coaches train and follow players at every level.",
                 "Une app de football qui aide les entraîneurs à former et suivre les joueurs à tous les niveaux."),
        "logos": ["react", "vite", "unity", "claude"]},
    "express-union-next": {
        "tag": ("Money transfer concept", "Concept de transfert"),
        "line": ("A concept app to send and manage money with Express Union from one account.",
                 "Un concept d’app pour envoyer et gérer son argent chez Express Union depuis un seul compte."),
        "logos": ["react", "typescript", "vite", "tailwindcss"]},
    "terraguard-cm": {
        "tag": ("Land evidence", "Preuves foncières"),
        "line": ("Helps people in Cameroon protect proof of their land and check a plot before buying.",
                 "Aide à protéger les preuves de son terrain au Cameroun et à vérifier une parcelle avant l’achat."),
        "logos": ["nextdotjs", "postgresql", "fastify", "solidity"]},
    "sebene": {
        "tag": ("Party DJ", "DJ de soirée"),
        "line": ("A party DJ app that plays only the best part of every song.",
                 "Une app de DJ qui ne joue que le meilleur passage de chaque chanson."),
        "logos": ["spotify", "javascript", "nodedotjs", "vercel"]},
    "lemon-connect-cameroon": {
        "tag": ("Internet explainer", "L’Internet expliqué"),
        "line": ("Shows, step by step, why the Internet in Cameroon is slow and expensive.",
                 "Montre, étape par étape, pourquoi Internet est lent et cher au Cameroun."),
        "logos": ["react", "typescript", "d3dotjs", "vitest"]},
    "cameroun-terre-republique": {
        "tag": ("Land and citizenship", "Terre et citoyenneté"),
        "line": ("Explains land history, land law and citizenship in Cameroon in plain words.",
                 "Explique l’histoire, le droit foncier et la citoyenneté au Cameroun, simplement."),
        "logos": ["preact", "supabase", "d3dotjs", "typescript"]},
    "lemon": {
        "tag": ("Business networks", "Réseaux d’entreprise"),
        "line": ("Designs and installs WiFi, cameras and phone systems for businesses.",
                 "Conçoit et installe le Wi-Fi, les caméras et la téléphonie des entreprises."),
        "logos": ["nextdotjs", "react", "stripe", "vercel"]},
    "pocketwell": {
        "tag": ("Grocery savings", "Économies de courses"),
        "line": ("Shows your coupons, list and budget on one screen, so you know the total before checkout.",
                 "Affiche coupons, liste et budget sur un seul écran, pour connaître le total avant la caisse."),
        "logos": ["nextdotjs", "turso", "drizzle", "claude"]},
    "racines-reseaux": {
        "tag": ("Farming game", "Jeu de ferme"),
        "line": ("A pixel-art game set in Cameroon where you farm, trade and repair village networks.",
                 "Un jeu en pixel art au Cameroun : on cultive, on commerce et on répare les réseaux du village."),
        "logos": ["godotengine", "python", "json", "vercel"]},
}

# Where to learn each technology: its official tutorial or getting-started page.
LEARN = {
    "astro": "https://docs.astro.build/en/getting-started/",
    "supabase": "https://supabase.com/docs",
    "stripe": "https://docs.stripe.com",
    "claude": "https://platform.claude.com/docs/en/intro",
    "nextdotjs": "https://nextjs.org/learn",
    "postgresql": "https://www.postgresql.org/docs/current/tutorial.html",
    "tailwindcss": "https://tailwindcss.com/docs",
    "html5": "https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content",
    "css3": "https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics",
    "javascript": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide",
    "nodedotjs": "https://nodejs.org/en/learn",
    "typescript": "https://www.typescriptlang.org/docs/handbook/intro.html",
    "fastify": "https://fastify.dev/docs/latest/",
    "drizzle": "https://orm.drizzle.team/docs/overview",
    "react": "https://react.dev/learn",
    "vite": "https://vite.dev/guide/",
    "prisma": "https://www.prisma.io/docs/getting-started",
    "threedotjs": "https://threejs.org/manual/",
    "python": "https://docs.python.org/3/tutorial/",
    "vercel": "https://vercel.com/docs",
    "themoviedatabase": "https://developer.themoviedb.org/docs/getting-started",
    "youtube": "https://developers.google.com/youtube/iframe_api_reference",
    "netlify": "https://docs.netlify.com",
    "unity": "https://learn.unity.com",
    "solidity": "https://docs.soliditylang.org",
    "spotify": "https://developer.spotify.com/documentation/embeds/references/iframe-api",
    "d3dotjs": "https://d3js.org/getting-started",
    "vitest": "https://vitest.dev/guide/",
    "preact": "https://preactjs.com/tutorial/",
    "turso": "https://docs.turso.tech/introduction",
    "godotengine": "https://docs.godotengine.org/en/stable/getting_started/introduction/index.html",
    "googlechrome": "https://developer.chrome.com/docs/chromium/headless",
    "webassembly": "https://developer.mozilla.org/en-US/docs/WebAssembly",
    "json": "https://www.json.org/json-en.html",
}
