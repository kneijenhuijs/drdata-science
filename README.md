# drdata.science

Landingspagina's voor de fake-door-test (Venturarium stap 1d). Plan: zie BUILDPLAN.md.

## Lokaal bekijken
`python3 -m http.server 8765` in de root, dan http://localhost:8765/.

## Voorbeeldrapport opnieuw genereren
Zie de docstring van `tools/make_report.py` (kaart: CBS/PDOK, CC BY 4.0).

## OG-afbeeldingen en screenshots opnieuw maken
Met de server aan: `node tools/render.cjs` (vereist `playwright`; bv. `NODE_PATH=<pad>/node_modules`).
Schrijft `assets/og/*.png` en `docs/screenshots/*.png`.

## Kit
Eén Kit-formulier per aanbodpagina, met dezelfde instellingen (dubbele opt-in, redirect naar
`https://drdata.science/bedankt/?p=<pagina>`). De ID's staan op één plek: `KIT_FORM_IDS` in
`assets/form.js`. Zolang de ID van een pagina een placeholder is, blijft de knop daar uit.
Custom fields in Kit: `ll_source`, `utm_campaign`, `utm_content`, `ad_budget`, `company_website`,
`consent`, `belkaarten`, `meettool`, `meettool_naam`, `aantal_klanten`, `auto_versturen`.
