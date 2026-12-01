# Ed's appFactory: website

Homepage voor alle apps van Ed Lauwerens, voor edsappfactory.nl (GitHub Pages met eigen domein; `CNAME`).

Stijl: Scandinavische werkplaats (variant B, gekozen door Ed 01-12-2026; gemaakt met de skill frontend-design):
fjordwit, leisteen, dennengroene knoppen, Schibsted Grotesk (zelf gehost in `fonts/`, OFL). Altijd licht (Ed: geen zwarte
achtergrond). Bovenaan de app-iconen per groep, die bij het openen rustig op hun plek zakken (geen plank, Ed). Per app:
icoon, naam en ondertitel boven een vlak met 2–3 schermafbeeldingen naast elkaar (zoals in de App Store), daaronder
uitleg, prijs, knoppen en support/privacy.

## Talen en pagina's
Nederlands, Engels en Duits, elk een eigen adres: `/nl/`, `/en/`, `/de/` (home) en `/<taal>/support.html`.
`/` stuurt door naar de taal van de browser (of de eerder gekozen taal). Verder `404.html`, `sitemap.xml`, `robots.txt`.

## Aanpassen
Alle teksten, groepen en apps staan in `content.py`. Een app toevoegen: zet hem in `APPS` en zijn sleutel bij een groep
in `GROUPS`, zet icoon (256 px) in `assets/icons/` en schermafbeeldingen (880 px hoog) in `assets/shots/`, en draai:

    python3 build.py

De HTML-bestanden in `nl/`, `en/`, `de/`, `index.html` en `404.html` worden gemaakt door `build.py`: niet met de hand
wijzigen. `style.css` wel. Favicon en deelplaatje (`assets/og.png`): `swift design/make_images.swift`.

Lokaal bekijken: `python3 -m http.server 8765` in deze map, dan http://localhost:8765.

## Nog open
- Mac App Store-links van Meterkast Monitor Mini en Stroomprijs Menubalk (staan op "Binnenkort"); de link van de Maxi
  werkt pas als die in de winkel staat (01-12-2026 nog niet gevonden via de iTunes-zoekfunctie).
- Support- en privacypagina's staan nog op de oude GitHub Pages-adressen; later eventueel verhuizen.

## Domeinen
edsappfactory.nl en edsappfactory.eu besteld door Ed bij OVHcloud (01-12-2026), 1 jaar, met DNSSEC en Zimbra Starter
(gratis). Verlenging vanaf december 2027: € 5,84 (.nl) + € 8,59 (.eu) per jaar excl. btw; automatisch verlengen staat
volgens Ed standaard aan. Nog doen: DNS naar GitHub Pages, .eu doorsturen naar .nl.
