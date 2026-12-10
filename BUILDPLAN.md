# drdata.science: landingspagina's voor de fake-door-test (Venturarium stap 1d)

Doel: per aanbod meten hoeveel bezoekers zich op de wachtlijst zetten. Dit is de laatste stap van de venture "Side hustle kiezen: automatisering verkopen (naar €5k MRR)". Er wordt nog niets verkocht en er bestaat nog geen product. De pagina's bieden een plek op de wachtlijst aan, met een zichtbare prijs.

## Pagina's
| Pad | Aanbod | Doelgroep | Prijs |
|---|---|---|---|
| `/advertentietest/` | Advertentietest (beslistoets-motor): 2–4 geo-toetsen per jaar, maandrapport, model en budgetvoorstel, als abonnement op een systeem | Webshops met €30k+ advertentiebudget per maand | €790 / €1.190 / €1.590 per mnd (staffel naar budget) |
| `/bureaus/` | Advertentietest voor performance-bureaus: dezelfde motor per webshopklant, rapport in de huisstijl van het bureau | Performance-bureaus met webshopklanten (€30k+ per maand) | Per webshop per mnd: normaal €790 / €1.190 / €1.590; bureau (vanaf 5 webshops) €550 / €830 / €1.110; founder (vanaf 5 webshops, eerste 5 bureaus, eerste jaar vast) €440 / €660 / €890; eerste maand half van normaal |
| `/klantenzoeker/` | Klantenzoeker: outbound op basis van koopsignalen; het systeem schrijft, de klant keurt elk bericht goed en verstuurt zelf; alleen via LinkedIn | NL B2B-bedrijven waarvoor één nieuwe klant minstens €5.000 waard is | €450/mnd |
| `/msp/` | Klantenzoeker voor IT-bedrijven: dezelfde motor als outbound, voor IT-dienstverleners, inclusief voorbereide antwoorden en afspraakplanning via de agendalink van de klant | Nederlandse MSP's | €1.000/mnd |
| `/` | Korte hub met de vier aanbiedingen | — | — |
| `/privacy/` | Privacyverklaring (AVG) | — | — |
| `/bedankt/` | Bevestiging na aanmelding (redirect vanuit Kit) | — | — |

## Techniek
- Statisch: HTML/CSS, geen build-stap, gehost op GitHub Pages met eigen domein (`CNAME` = drdata.science). DNS bij Porkbun; die regelt Hermes.
- Wachtlijst: een Kit-formulier (account dr-datascience) met dubbele opt-in. Verborgen velden: bron (pagina) en UTM-parameters.
- Geen cookies, geen pixel, geen analytics. De noemer van de test is het aantal linkklikken dat Meta rapporteert; de teller is het aantal aanmeldingen in Kit per bron.
- Advertenties: apart traject via de Meta Ads MCP, gepauzeerd aangemaakt; Koen zet ze aan. Plafond €300.

## Regels
- Nooit "bestaat nog niet"; wel "reserveer je plek, founder-prijs voor de eerste groep".
- Het aanbod is een systeem/abonnement, geen advies per uur (contractregel).
- Outbound belooft geen koude e-mail (Telecommunicatiewet art. 11.7); kanaal is alleen LinkedIn; de klant verstuurt zelf.
