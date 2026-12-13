"""Inhoud van de site: talen, groepen, apps en teksten.

Een app toevoegen: zet hem in APPS (naam, icoon, teksten, prijs, knoppen, schermafbeeldingen) en zet zijn sleutel bij
een groep in GROUPS. Daarna `python3 build.py`.
"""

SITE = "https://edsappfactory.nl"
EMAIL = "edsoftinfo@icloud.com"
LANGS = ["nl", "en", "de"]
LANG_NAMES = {"nl": "Nederlands", "en": "English", "de": "Deutsch"}

PRIVACY = "https://edlauwerens.github.io"  # bestaande privacy- en supportpagina's (later verhuizen)

# Teksten van de pagina's (alles behalve de apps zelf).
T = {
    "nl": {
        "title": "Ed's appFactory: van idee tot app",
        "description": "Apps voor iPhone, iPad, Mac en Android, gemaakt door Ed Lauwerens in Heemstede. Ook op maat voor jouw bedrijf of club.",
        "nav_apps": "Apps", "nav_idea": "App laten maken", "nav_support": "Support",
        "hero_title": "Van idee<br>tot app.",
        "hero_lede": "Apps die precies doen wat jij nodig hebt. Voor iPhone, iPad, Mac en Android: in de App Store en Google Play, of op maat voor jouw bedrijf of club.",
        "price": "Prijs", "for": "Voor", "needs": "Nodig", "language": "Taal", "market": "Markt",
        "privacy": "Privacy", "support": "Support", "website": "Website", "soon": "Binnenkort",
        "shots_label": "Schermafbeeldingen van",
        "idea_title": "Heb jij een idee voor een app?",
        "idea_p1": "Daar is een appFactory voor. Een app voor iedereen, of alleen voor je eigen bedrijf, praktijk of vereniging: vertel me wat je wilt oplossen.",
        "idea_p2": "Je hoeft niets van techniek te weten. Een idee en een paar zinnen uitleg zijn genoeg om te beginnen.",
        "idea_cta": "Mail me je idee", "idea_subject": "Idee voor een app",
        "idea_examples": [("Een app voor je sportclub", "Sportclub"), ("Een app voor je praktijk", "Praktijk"),
                          ("Een app voor je moestuin", "Moestuin"), ("Een app voor je klanten", "Klanten"),
                          ("Een app voor je buurt", "Buurt")],
        "steps": [("Je vertelt je idee", "Wat moet de app doen, en voor wie?"),
                  ("We maken een plan", "Welke apparaten, wat het kost en wanneer het klaar is."),
                  ("Ik bouw de app", "En zet hem in de App Store en Google Play, of alleen bij jouw mensen.")],
        "about_title": "Hoi, ik ben Ed.",
        "about_p1": "Vanuit Heemstede maak ik apps die een gewone vraag beantwoorden: wat doe ik met deze fles wijn, hoe oud word ik, wat kost stroom op dit moment? Ik bouw ze omdat ik ze zelf wil gebruiken.",
        "about_p2": "Elke app is klein en doet één ding goed. Geen abonnementen, geen advertenties, en ik verzamel zo min mogelijk gegevens.",
        "about_mail": "Vragen of ideeën? Mail me op",
        "promises": [("Geen abonnementen", "Je koopt een app één keer. Extra's, zoals scans, alleen als je ze wilt."),
                     ("Privacy eerst", "Geen tracking, geen advertenties, geen account nodig."),
                     ("Gemaakt in Nederland", "Door één maker, met support van diezelfde maker.")],
        "ask_title": "Vraag?", "ask_text": "Mail me gerust. Ik lees alles zelf.", "ask_cta": "Mail me", "ask_subject": "Vraag over een app",
        "lede_short": "Kies je app voor hulp, veelgestelde vragen en de privacyverklaring.",
        "menubar_note": "Altijd in je menubalk", "menubar_alt": "Menubalk met", "clock": "di 9:41",
        "support_title": "Support en privacy",
        "support_lede": "Kies je app voor hulp, veelgestelde vragen en de privacyverklaring. Staat je vraag er niet bij? Mail me op",
        "footer_support": "Support en privacy",
        "nf_title": "Deze pagina bestaat niet.", "nf_text": "Misschien is hij verhuisd.", "nf_home": "Naar de homepage",
    },
    "en": {
        "title": "Ed's appFactory: from idea to app",
        "description": "Apps for iPhone, iPad, Mac and Android, made by Ed Lauwerens in the Netherlands. Also custom-built for your business or club.",
        "nav_apps": "Apps", "nav_idea": "Have an app made", "nav_support": "Support",
        "hero_title": "From idea<br>to app.",
        "hero_lede": "Apps that do exactly what you need. For iPhone, iPad, Mac and Android: on the App Store and Google Play, or custom-built for your business or club.",
        "price": "Price", "for": "For", "needs": "Requires", "language": "Language", "market": "Market",
        "privacy": "Privacy", "support": "Support", "website": "Website", "soon": "Coming soon",
        "shots_label": "Screenshots of",
        "idea_title": "Got an idea for an app?",
        "idea_p1": "That's what an app factory is for. An app for everyone, or just for your own business, practice or club: tell me what you want to solve.",
        "idea_p2": "You don't need to know anything about technology. An idea and a few sentences are enough to get started.",
        "idea_cta": "Email me your idea", "idea_subject": "An idea for an app",
        "idea_examples": [("An app for your sports club", "Sports club"), ("An app for your practice", "Practice"),
                          ("An app for your vegetable garden", "Garden"), ("An app for your customers", "Customers"),
                          ("An app for your neighbourhood", "Neighbours")],
        "steps": [("You tell me your idea", "What should the app do, and for whom?"),
                  ("We make a plan", "Which devices, what it costs and when it's ready."),
                  ("I build the app", "And publish it on the App Store and Google Play, or only for your people.")],
        "about_title": "Hi, I'm Ed.",
        "about_p1": "From Heemstede in the Netherlands, I make apps that answer ordinary questions: what should I do with this bottle of wine, how old will I get, what does electricity cost right now? I build them because I want to use them myself.",
        "about_p2": "Every app is small and does one thing well. No subscriptions, no ads, and I collect as little data as possible.",
        "about_mail": "Questions or ideas? Email me at",
        "promises": [("No subscriptions", "You buy an app once. Extras, such as scans, only if you want them."),
                     ("Privacy first", "No tracking, no ads, no account needed."),
                     ("Made in the Netherlands", "By one maker, with support from that same maker.")],
        "ask_title": "A question?", "ask_text": "Just email me. I read everything myself.", "ask_cta": "Email me", "ask_subject": "A question about an app",
        "lede_short": "Choose your app for help, frequently asked questions and the privacy policy.",
        "menubar_note": "Always in your menu bar", "menubar_alt": "Menu bar with", "clock": "Tue 9:41",
        "support_title": "Support and privacy",
        "support_lede": "Choose your app for help, frequently asked questions and the privacy policy. Can't find your question? Email me at",
        "footer_support": "Support and privacy",
        "nf_title": "This page doesn't exist.", "nf_text": "It may have moved.", "nf_home": "Go to the homepage",
    },
    "de": {
        "title": "Ed's appFactory: von der Idee zur App",
        "description": "Apps für iPhone, iPad, Mac und Android, entwickelt von Ed Lauwerens in den Niederlanden. Auch maßgeschneidert für dein Unternehmen oder deinen Verein.",
        "nav_apps": "Apps", "nav_idea": "App entwickeln lassen", "nav_support": "Support",
        "hero_title": "Von der Idee<br>zur App.",
        "hero_lede": "Apps, die genau das tun, was du brauchst. Für iPhone, iPad, Mac und Android: im App Store und bei Google Play, oder maßgeschneidert für dein Unternehmen oder deinen Verein.",
        "price": "Preis", "for": "Für", "needs": "Benötigt", "language": "Sprache", "market": "Markt",
        "privacy": "Datenschutz", "support": "Support", "website": "Website", "soon": "Demnächst",
        "shots_label": "Bildschirmfotos von",
        "idea_title": "Du hast eine Idee für eine App?",
        "idea_p1": "Genau dafür gibt es eine App-Fabrik. Eine App für alle, oder nur für dein Unternehmen, deine Praxis oder deinen Verein: Erzähl mir, was du lösen möchtest.",
        "idea_p2": "Du musst nichts von Technik verstehen. Eine Idee und ein paar Sätze reichen für den Anfang.",
        "idea_cta": "Schick mir deine Idee", "idea_subject": "Idee für eine App",
        "idea_examples": [("Eine App für deinen Sportverein", "Sportverein"), ("Eine App für deine Praxis", "Praxis"),
                          ("Eine App für deinen Gemüsegarten", "Garten"), ("Eine App für deine Kunden", "Kunden"),
                          ("Eine App für deine Nachbarschaft", "Nachbarn")],
        "steps": [("Du erzählst mir deine Idee", "Was soll die App können, und für wen?"),
                  ("Wir machen einen Plan", "Welche Geräte, was es kostet und wann es fertig ist."),
                  ("Ich baue die App", "Und bringe sie in den App Store und zu Google Play, oder nur zu deinen Leuten.")],
        "about_title": "Hallo, ich bin der Ed.",
        "about_p1": "In Heemstede in den Niederlanden entwickle ich Apps, die ganz alltägliche Fragen beantworten: Was mache ich mit dieser Flasche Wein, wie alt werde ich, was kostet Strom gerade? Ich baue sie, weil ich sie selbst nutzen möchte.",
        "about_p2": "Jede App ist klein und macht eine Sache gut. Keine Abos, keine Werbung, und ich sammle so wenige Daten wie möglich.",
        "about_mail": "Fragen oder Ideen? Schreib mir an",
        "promises": [("Keine Abos", "Du kaufst eine App einmal. Extras wie Scans nur, wenn du sie willst."),
                     ("Datenschutz zuerst", "Kein Tracking, keine Werbung, kein Konto nötig."),
                     ("Gemacht in den Niederlanden", "Von einem Entwickler, mit Support vom selben Entwickler.")],
        "ask_title": "Eine Frage?", "ask_text": "Schreib mir einfach. Ich lese alles selbst.", "ask_cta": "Schreib mir", "ask_subject": "Frage zu einer App",
        "lede_short": "Wähle deine App für Hilfe, häufige Fragen und die Datenschutzerklärung.",
        "menubar_note": "Immer in deiner Menüleiste", "menubar_alt": "Menüleiste mit", "clock": "Di. 9:41",
        "support_title": "Support und Datenschutz",
        "support_lede": "Wähle deine App für Hilfe, häufige Fragen und die Datenschutzerklärung. Deine Frage ist nicht dabei? Schreib mir an",
        "footer_support": "Support und Datenschutz",
        "nf_title": "Diese Seite gibt es nicht.", "nf_text": "Vielleicht ist sie umgezogen.", "nf_home": "Zur Startseite",
    },
}

# Groepen, in deze volgorde op de site.
GROUPS = [
    {"id": "wine", "apps": ["siporsave"],
     "name": {"nl": "Wijn", "en": "Wine", "de": "Wein"},
     "intro": {"nl": "Weten wat er in je kelder ligt, en wanneer je het moet opdrinken.",
               "en": "Know what's in your cellar, and when to drink it.",
               "de": "Wissen, was in deinem Keller liegt, und wann du es trinken solltest."}},
    {"id": "health", "apps": ["leeflang", "laengerleben"],
     "name": {"nl": "Gezond leven", "en": "Healthy living", "de": "Gesund leben"},
     "intro": {"nl": "Inzicht in je gezondheid en levensduur, op basis van echte cijfers. LeefLang voor Nederland, LängerLeben voor Duitsland en Oostenrijk.",
               "en": "Insight into your health and lifespan, based on real figures. LeefLang for the Netherlands, LängerLeben for Germany and Austria.",
               "de": "Einblick in deine Gesundheit und Lebenserwartung, auf Basis amtlicher Zahlen. LeefLang für die Niederlande, LängerLeben für Deutschland und Österreich."}},
    {"id": "energy", "apps": ["maxi", "mini", "stroomprijs"],
     "name": {"nl": "Energie", "en": "Energy", "de": "Energie"},
     "intro": {"nl": "Zien wat je verbruikt en wat stroom kost, voor iedereen met een dynamisch contract of een HomeWizard P1-meter. Allemaal voor de Mac.",
               "en": "See what you use and what electricity costs, for anyone with a dynamic tariff or a HomeWizard P1 meter. All for the Mac.",
               "de": "Sieh, was du verbrauchst und was Strom kostet, für alle mit dynamischem Stromtarif oder einem HomeWizard-P1-Zähler. Alles für den Mac."}},
]

MOBILE = {"nl": "iPhone, iPad en Android", "en": "iPhone, iPad and Android", "de": "iPhone, iPad und Android"}
P1 = {"nl": "HomeWizard P1-meter", "en": "HomeWizard P1 meter", "de": "HomeWizard-P1-Zähler"}
MAC = {"nl": "Mac", "en": "Mac", "de": "Mac"}

# Knoppen: ("appstore" | "play" | "mac", url). url None = nog niet in de winkel ("Binnenkort").
# shots: lijst bestandsnamen in assets/shots; "{lang}" wordt "nl" (Nederlandse site) of "en" (Engels en Duits).
APPS = {
    "siporsave": {
        "card": "#6E1F2E",  # kleur van de kaart op de supportpagina
        "short": "Sip or Save",  # onder het icoon bovenaan de homepage
        "name": "Sip or Save", "icon": "siporsave.png", "tint": "#6E1F2E", "kind": "phone",
        "tag": {"nl": "Bewaren, drinken of weggooien?", "en": "Keep, drink or ditch?", "de": "Lagern, trinken oder weg damit?"},
        "desc": {"nl": "Fotografeer het etiket en je weet of een wijn nog beter wordt, nu op zijn best is of over datum. Met je eigen kelder, herinneringen en een suggestie voor wat je vanavond opentrekt bij je maaltijd.",
                 "en": "Photograph the label and see whether a wine will still improve, is at its best now, or is past it. With your own cellar, reminders and a suggestion for what to open with tonight's meal.",
                 "de": "Fotografiere das Etikett und sieh, ob ein Wein noch besser wird, jetzt am besten ist oder seine Zeit hinter sich hat. Mit deinem eigenen Weinkeller, Erinnerungen und einem Vorschlag, was du heute Abend zum Essen öffnest."},
        "facts": [("price", {"nl": "€ 1,99, inclusief 25 scans; extra scans los te koop", "en": "€ 1.99, 25 scans included; extra scans available", "de": "1,99 €, inklusive 25 Scans; weitere Scans erhältlich"}),
                  ("for", MOBILE)],
        "buttons": [("appstore", "https://apps.apple.com/nl/app/sip-or-save/id6825921162"),
                    ("play", "https://play.google.com/store/apps/details?id=nl.appfactory.wineapp")],
        "shots": ["siporsave-0.jpg", "siporsave-1.jpg", "siporsave-2.jpg", "siporsave-3.jpg"],
        "support": PRIVACY + "/siporsave-privacy/support.html", "privacy": PRIVACY + "/siporsave-privacy/",
    },
    "leeflang": {
        "card": "#456A5A",  # kleur van de kaart op de supportpagina
        "short": "LeefLang",  # onder het icoon bovenaan de homepage
        "name": "LeefLang", "icon": "leeflang.png", "tint": "#456A5A", "kind": "phone",
        "tag": {"nl": "Hoe oud word jij? Voor Nederland", "en": "How old will you get? For the Netherlands", "de": "Wie alt wirst du? Für die Niederlande"},
        "desc": {"nl": "Veertien korte vragen, en je ziet hoe oud je naar verwachting wordt en wat stoppen met roken, meer bewegen of gezonder eten je oplevert. Op basis van cijfers van het CBS.",
                 "en": "Fourteen short questions show your expected lifespan and what quitting smoking, moving more or eating better could add. Based on Statistics Netherlands (CBS) data.",
                 "de": "Vierzehn kurze Fragen zeigen, wie alt du voraussichtlich wirst und was dir Rauchstopp, mehr Bewegung oder gesünderes Essen bringen. Auf Basis niederländischer Statistiken (CBS)."},
        "facts": [("price", {"nl": "€ 0,99", "en": "€ 0.99", "de": "0,99 €"}), ("for", MOBILE),
                  ("language", {"nl": "Nederlands", "en": "Dutch", "de": "Niederländisch"})],
        "buttons": [("appstore", "https://apps.apple.com/nl/app/leeflang/id6817483549"),
                    ("play", "https://play.google.com/store/apps/details?id=nl.appfactory.leeflang")],
        "shots": ["leeflang-0.jpg", "leeflang-1.jpg", "leeflang-2.jpg", "leeflang-3.jpg"],
        "website": PRIVACY + "/leeflang/",
        "extra_links": [({"nl": "Waarop is dit gebaseerd?", "en": "What is it based on? (in Dutch)", "de": "Worauf basiert das? (auf Niederländisch)"},
                         PRIVACY + "/leeflang/berekening.html")],
        "support": PRIVACY + "/levensduur-privacy/support.html", "privacy": PRIVACY + "/levensduur-privacy/",
    },
    "laengerleben": {
        # Duitse/Oostenrijkse versie van LeefLang. Teksten zonder belofte: steeds "schatting"/"laut Schätzung".
        "card": "#3A5874",  # kleur van de kaart op de supportpagina
        "short": "LängerLeben",  # onder het icoon bovenaan de homepage
        "name": "LängerLeben", "icon": "laengerleben.png", "tint": "#3A5874", "kind": "phone",
        "tag": {"nl": "Hoe oud word jij? Voor Duitsland en Oostenrijk", "en": "How old will you get? For Germany and Austria", "de": "Wie alt wirst du? Für Deutschland und Österreich"},
        "desc": {"nl": "Vijftien korte vragen, en je ziet een schatting van hoe oud je wordt en wat stoppen met roken, meer bewegen of gezonder eten kan uitmaken. In het Duits, op basis van de sterftetafels van Destatis en Statistik Austria.",
                 "en": "Fifteen short questions give an estimate of your lifespan and of what quitting smoking, moving more or eating better could change. In German, based on life tables from Destatis and Statistik Austria.",
                 "de": "Fünfzehn kurze Fragen, und du siehst laut Schätzung, wie alt du wirst und was Rauchstopp, mehr Bewegung oder gesünderes Essen ausmachen können. Auf Basis der Sterbetafeln von Destatis und Statistik Austria."},
        "facts": [("price", {"nl": "€ 0,99", "en": "€ 0.99", "de": "0,99 €"}), ("for", MOBILE),
                  ("language", {"nl": "Duits", "en": "German", "de": "Deutsch"})],
        "buttons": [("appstore", "https://apps.apple.com/de/app/l%C3%A4ngerleben/id6843982443"),
                    ("play", "https://play.google.com/store/apps/details?id=nl.appfactory.leeflang.dach")],
        "shots": ["laengerleben-0.jpg", "laengerleben-1.jpg", "laengerleben-2.jpg", "laengerleben-3.jpg"],
        "website": PRIVACY + "/leeflang/de/",
        "extra_links": [({"nl": "Waarop is dit gebaseerd? (in het Duits)", "en": "What is it based on? (in German)", "de": "Worauf basiert das?"},
                         PRIVACY + "/leeflang/de/berechnung.html")],
        "support": PRIVACY + "/levensduur-privacy/de/support.html", "privacy": PRIVACY + "/levensduur-privacy/de/",
    },
    "maxi": {
        "menubar": "meter",  # label in de Mac-menubalk: stroom, batterij, prijs
        "card": "#3D3461",  # kleur van de kaart op de supportpagina
        "short": "Meterkast Maxi",  # onder het icoon bovenaan de homepage
        "name": "Meterkast Monitor Maxi", "icon": "maxi.png", "tint": "#E3DFEC", "kind": "mac",
        "tag": {"nl": "Je energie en kosten op je Mac", "en": "Your energy and costs on your Mac", "de": "Deine Energie und Kosten auf dem Mac"},
        "desc": {"nl": "Stroom, gas, water, zonnepanelen en thuisbatterijen, live en per dag, week, maand en jaar, met de kosten volgens jouw tarief.",
                 "en": "Electricity, gas, water, solar and home batteries, live and by day, week, month and year, with costs on your own tariff.",
                 "de": "Strom, Gas, Wasser, Solaranlage und Heimspeicher, live und pro Tag, Woche, Monat und Jahr, mit den Kosten nach deinem Tarif."},
        "facts": [("price", {"nl": "€ 3,99", "en": "€ 3.99", "de": "3,99 €"}), ("for", MAC), ("needs", P1)],
        "buttons": [("mac", None)],  # Mac App Store-link invullen zodra de app in de winkel staat
        "shots": ["maxi-1-{lang}.jpg", "maxi-2-{lang}.jpg", "maxi-3-{lang}.jpg"],
        "support": PRIVACY + "/meterkastmonitor-privacy/support.html", "privacy": PRIVACY + "/meterkastmonitor-privacy/",
    },
    "mini": {
        "menubar": "meter",  # label in de Mac-menubalk: stroom, batterij, prijs
        "card": "#3D3461",  # kleur van de kaart op de supportpagina
        "short": "Meterkast Mini",  # onder het icoon bovenaan de homepage
        "name": "Meterkast Monitor Mini", "icon": "mini.png", "tint": "#E3DFEC", "kind": "mac",
        "tag": {"nl": "Je meterkast in de menubalk", "en": "Your energy in the menu bar", "de": "Dein Zählerkasten in der Menüleiste"},
        "desc": {"nl": "Je verbruik, je thuisbatterijen en de stroomprijs van nu. Eén klik en je ziet wat je vandaag hebt verbruikt en wat het kost.",
                 "en": "Your usage, your home batteries and the current electricity price. One click shows what you used today and what it cost.",
                 "de": "Dein Verbrauch, dein Heimspeicher und der aktuelle Strompreis. Ein Klick zeigt, was du heute verbraucht hast und was es kostet."},
        "facts": [("price", {"nl": "€ 1,99", "en": "€ 1.99", "de": "1,99 €"}), ("for", MAC), ("needs", P1)],
        "buttons": [("mac", None)],
        "shots": ["mini-1-{lang}.jpg", "mini-2-{lang}.jpg"],
        "support": PRIVACY + "/meterkastmonitor-privacy/support.html", "privacy": PRIVACY + "/meterkastmonitor-privacy/",
    },
    "stroomprijs": {
        "menubar": "price",  # label in de Mac-menubalk: prijs nu, goedkoopste uur en blok
        "card": "#263139",  # kleur van de kaart op de supportpagina
        "short": "Stroomprijs",  # onder het icoon bovenaan de homepage
        "name": "Stroomprijs Menubalk", "icon": "stroomprijs.png", "tint": "#DCE7DA", "kind": "mac",
        "tag": {"nl": "Wat kost stroom nu?", "en": "What does electricity cost right now?", "de": "Was kostet Strom gerade?"},
        "desc": {"nl": "De dynamische stroomprijs van dit uur in je menubalk, met de goedkoopste uren van vandaag en morgen en een seintje als ze beginnen.",
                 "en": "This hour's dynamic electricity price in your menu bar, with the cheapest hours of today and tomorrow and a nudge when they begin.",
                 "de": "Der dynamische Strompreis dieser Stunde in deiner Menüleiste, mit den günstigsten Stunden von heute und morgen und einem Hinweis, sobald sie beginnen."},
        "facts": [("price", {"nl": "€ 0,99", "en": "€ 0.99", "de": "0,99 €"}), ("for", MAC),
                  ("market", {"nl": "Nederlandse stroommarkt", "en": "Dutch electricity market", "de": "Niederländischer Strommarkt"})],
        "buttons": [("mac", None)],
        "shots": ["stroomprijs-1-{lang}.jpg", "stroomprijs-2-{lang}.jpg", "stroomprijs-3-{lang}.jpg"],
        "support": PRIVACY + "/meterkastmonitor-privacy/stroomprijs-support.html", "privacy": PRIVACY + "/meterkastmonitor-privacy/stroomprijs.html",
    },
}

# Supportpagina: Maxi en Mini delen één support- en privacypagina.
SUPPORT_ROWS = {"energy": [("maxi", "Meterkast Monitor Maxi & Mini"), ("stroomprijs", None)]}
