# Designronde: drie richtingen voor /advertentietest/ (hero + productvisual)

Alleen de bovenste helft van de pagina. Tekst is ongewijzigd (goedgekeurde copy); nieuw zijn alleen
microcopy in het appvenster (menu: Rapport, Toetsen, Voorstellen, Logboek, Instellingen; vensterbalk).
Fonts zijn zelf gehost (OFL, via Google Fonts gedownload, geen runtime-requests).

Koen koos richting B (Meetnet); die is doorgevoerd op de hele site. De werkpagina's van de drie
richtingen zijn niet bewaard, alleen de screenshots in deze map:
`<richting>-{desktop,mobiel}.png` (eerste scherm) en `<richting>-{desktop,mobiel}-volledig.png` (hele visual).

Gemeenschappelijk in alle drie:
- Productmerk "Advertentietest" met eigen teken (cirkel half gevuld: met en zonder advertenties),
  "door Dr. Data Science" klein ernaast. Geen link naar de hub.
- Groot appvenster: vensterbalk, zijbalk met menu, productlogo, gebruiker "Voorbeeldshop B.V.";
  inhoud van het rapport "antwoord eerst" ongewijzigd, als dashboard-tegels.
- Eén onderschrift "Voorbeeld met verzonnen gegevens", geen badges, geen gestippelde kaders.
- Prijs, "start voorjaar 2027" en "Founder-prijs voor de eerste 10" direct bij de knop.

## A · Helder (behoudend)
Wit, één diepe teal (doorgetrokken uit de huidige site), Hanken Grotesk. Klassieke SaaS-opbouw:
kop links, uitleg en knop rechts, het appvenster eronder op een lichtgrijs vlak.
Risico: vertrouwd en veilig, maar ook het minst onderscheidend.

## B · Meetnet (best passend)
Donkere band (inktblauw) met de echte kaart van de 40 regio's als signatuur; de toetsregio's lichten
op in signaalgroen en dimmen langzaam (het mechanisme: advertenties uit, meten). Schibsted Grotesk.
Het appvenster (donkere zijbalk) overlapt de band en loopt door op de lichte pagina. Draagt ook
naar Klantenzoeker (signalen oppikken). Beweging staat uit bij `prefers-reduced-motion`.

## C · Kobalt (gedurfd)
Hele hero in verzadigd kobalt, enorme kop in Archivo 800, witte knop. Het appvenster komt in
perspectief uit de band en kantelt plat terwijl je scrollt (CSS scroll-timeline, zonder steun of bij
reduced motion gewoon plat). Meest "high-tech", grootste afstand tot het huidige proefversie-gevoel.
Risico: kobalt is een sterke merkkeuze die alle vier producten moet dragen.
