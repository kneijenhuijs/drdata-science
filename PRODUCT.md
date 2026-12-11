# Product

<!-- impeccable:product-schema 1 -->

<!-- Afgeleid uit de opdracht van Koen (via Hermes, designronde december 2026), README.md en BUILDPLAN.md. Geen aparte interviewronde: de opdracht beantwoordde de init-vragen. -->

## Platform

web

## Users

Nederlandse B2B-beslissers die via een kleine Meta-advertentie op één productpagina landen, meestal op mobiel, tussen ander werk door:

- **Advertentietest:** eigenaar of marketingverantwoordelijke van een webshop die €30.000+ per maand adverteert en niet weet wat Meta en Google echt opleveren.
- **Advertentietest voor bureaus:** eigenaar van een performance-bureau met webshopklanten.
- **Klantenzoeker:** eigenaar of sales-lead van een NL B2B-bedrijf waar één nieuwe klant minstens €5.000 waard is.
- **Klantenzoeker voor IT:** eigenaar van een Nederlandse MSP.

Hun taak op de pagina: in een paar seconden snappen wat het is, geloven dat het een echt, serieus product is, en hun plek op de wachtlijst reserveren.

## Product Purpose

drdata.science is een fake-door-test (Venturarium stap 1d). Elke productpagina is een wachtlijst ("Reserveer je plek") voor een abonnement op een systeem, met zichtbare prijs (€440–1.590 per maand). Succes = aanmeldingen per pagina, gedeeld door linkklikken uit Meta. De test is alleen te lezen als de pagina's vertrouwen wekken: een lage score moet "geen vraag" betekenen, niet "oogt als proefversie".

## Positioning

- **Advertentietest:** toetst echt in plaats van te schatten. Advertenties gaan tijdelijk uit in een deel van de 40 regio's van Nederland; het verschil is wat ze echt opleveren. Elke maand een rapport "antwoord eerst" met een budgetvoorstel; na jouw ja voeren wij het uit.
- **Klantenzoeker:** zoekt bedrijven met een aanleiding (koopsignaal), schrijft een LinkedIn-bericht dat de klant goedkeurt en zelf verstuurt. Alleen LinkedIn, geen koude e-mail.
- Een systeem/abonnement, geen advies per uur.

## Operating Context

Bezoekers komen uit Meta-advertenties, vaak op een telefoon. Er is geen login, geen app en nog geen product: de pagina's tonen voorbeeldschermen met verzonnen gegevens. Aanmelden gaat via Kit (dubbele opt-in), daarna /bedankt/. Start voor de eerste klanten: voorjaar 2027. Founder-prijs voor de eerste 10 (bureaus: eerste 5).

## Capabilities and Constraints

- Statische site op GitHub Pages: plain HTML/CSS/JS, geen framework, geen build-stap.
- Geen cookies, tracking of externe requests. Lettertypen zelf gehost (OFL, licentie erbij). Geen CDN.
- Formulieren functioneel ongewijzigd: `assets/form.js` (KIT_FORM_IDS), alle `fields[...]`-namen, niet-voorgevinkt toestemmingsvinkje, optionele vinkjes, redirect naar /bedankt/.
- Tekst goedgekeurd door Koen: B1, geen jargon, vaste volgorde (probleem, belofte, voorbeeld, 3 stappen, wat jij doet, voor wie, prijs, formulier, FAQ). Alleen microcopy voor lay-out mag erbij; andere tekstwijzigingen worden voorgesteld, niet doorgevoerd.
- Prestaties: < 300 KB per pagina zonder screenshots, geen zware JS.

## Brand Commitments

- Elk product heeft een eigen productmerk: Advertentietest, Klantenzoeker, Klantenzoeker voor IT, Advertentietest voor bureaus. "Dr. Data Science" staat klein als afzender ("door Dr. Data Science").
- Geen persoonsnaam of foto; alleen het merk.
- Productpagina's linken niet naar de hub. De hub is een rustige merkpagina.
- Toon: Nederlands, B1, direct, eerlijk.

## Evidence on Hand

- Voorbeeldschermen met verzonnen gegevens: rapport "antwoord eerst", inbox, trechter, agenda. Gebruiker in de voorbeelden: "Voorbeeldshop B.V.".
- Kaart van de 40 regio's (CBS/PDOK, CC BY 4.0), gegenereerd met `tools/make_report.py`.
- Er zijn géén klanten, testimonials, logo's, cijfers, keurmerken of beveiligingsclaims. Die worden nooit verzonnen.

## Product Principles

1. Eerlijk tonen, niet claimen: het product laat zien wat het doet, met één klein, leesbaar onderschrift "Voorbeeld met verzonnen gegevens".
2. Antwoord eerst: de uitkomst in gewone taal, de methode eronder.
3. De klant beslist: niets gebeurt zonder ja.
4. Vertrouwen door vakmanschap, niet door bewijs dat er niet is.

## Accessibility & Inclusion

WCAG AA-contrast, zichtbare focus, klikdoelen ≥ 44 px, `prefers-reduced-motion` gerespecteerd, visuals met `role="img"` en een goede `aria-label`. B1-taalniveau.
