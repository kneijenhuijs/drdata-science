# Merksysteem van drdata.science

Dit is een eisendocument; er is nog niets van gebouwd. Het bouwen start pas na Koens akkoord.

## Merksysteem v1: de basis (geldt voor elk merk in Koens systemen)

Bron: de TikTok-carrousel "You don't need a logo, you need a brand system" van ReputaPro (@reputaproo), geplaatst op 22 dec 2026. Op 22 dec had hij 15.053 views, 342 likes en 222 keer opgeslagen. Zie `~/.hermes/briefs/onderzoek/2026-12-22-tiktok-merken.md`.
Koen besloot op 22 dec 2026: "voeg de lessen ervan toe als requirements voor merken in mijn systemen".

De les: een merk is niet één logo of één kleur, maar een **systeem van onderdelen met een rol**. Elk systeem dat een merk opslaat, gebruikt of toont, kent de onderdelen hieronder. Een onderdeel heeft altijd een rol en nooit alleen een volgorde ("de eerste kleur").

| # | Onderdeel | Eis | Verplicht |
|---|---|---|---|
| M1 | **Logo-varianten** | De varianten zijn **primair** (het volledige logo), **secundair** (een andere opbouw, bijvoorbeeld liggend of gestapeld), **vereenvoudigd** (minder details, voor kleine formaten) en **beeldmerk** (los teken, vierkant: voor avatar, favicon en uithangbord). | Primair en beeldmerk. De rest is optioneel, met als terugval: vereenvoudigd → primair en secundair → primair. |
| M2 | **Logobestanden** | **SVG** als bron. **PNG** met transparante achtergrond (minstens 1000 px breed). **Favicon:** SVG plus PNG van 32 px, apple-touch-icon van 180 px en app-icoon van 512 px. **Monochroom** in zwart en in wit, voor op foto's en gekleurde vlakken. | SVG of PNG van primair. Favicon zodra het merk een website of app heeft. Monochroom wit zodra het logo op beeld komt. |
| M3 | **Kleurrollen** | Vier vaste rollen, elk met een hexcode: **primair**, **neutraal** (achtergrond), **accent** en **donker** (tekst). Extra kleuren mogen, maar alleen met een eigen rolnaam. Het contrast van tekst op neutraal en van knoptekst op primair is ≥ 4,5:1 (WCAG AA). | Alle vier, plus de contrastcheck. |
| M4 | **Lettertyperollen** | **Koppen**, **lopende tekst**, **interface** (knoppen, formulieren, getallen) en **fallback** (een systeemlettertype dat altijd werkt). Bij elk lettertype staan de bron en de licentie. Interface mag gelijk zijn aan lopende tekst. | Koppen, lopende tekst en fallback. |
| M5 | **Fotostijl** | Referentiebeelden gelabeld per soort: **hero** (sfeer), **product**, **mensen** en **textuur/detail**. Een generator krijgt alleen de referenties van het soort dat hij maakt. | Minstens één soort, als het systeem beelden maakt. |
| M6 | **Formaten** | Elk visueel stuk komt in de formaten van zijn kanaal: **9:16** (Stories, Reels, TikTok), **4:5** (feed), **1:1**, **16:9** (video, YouTube) en **1,91:1** (linkvoorbeeld/OG). Alleen de formaten van de gebruikte kanalen zijn verplicht. Het logo houdt per formaat de veilige zones aan. | Per kanaal. |
| M7 | **Compleetheid** | Het systeem toont wat een merk nog mist, in gewone woorden ("Je merk mist nog: een beeldmerk en een witte logoversie"). Ontbreekt een verplicht onderdeel, dan kan het merk niet goedgekeurd worden; een optioneel onderdeel geeft alleen een waarschuwing. | Ja |

**Wat niet uit de bron komt, maar wel geldt:** geen merk van een ander (logo's, kleuren of lettertypen van bestaande merken) als voorbeeld in onze output. De carrousel gebruikt Disney, LEGO, Coca-Cola, Nike en Google alleen ter illustratie.

## Wat dit betekent voor drdata.science

| # | Nu | Eis |
|---|---|---|
| M1 | `assets/icons/dds.svg` als favicon, plus een icoon per aanbod (advertentietest, bureaus, klantenzoeker, msp). | Leg de varianten van Dr. Data vast: primair (woordmerk met teken) en beeldmerk (`dds.svg`). De iconen per aanbod zijn **sub-merken**: ze volgen de kleurrollen van het hoofdmerk en krijgen alleen een eigen accent. |
| M2 | Alleen een SVG-favicon. | Voeg een PNG van 32 px, een apple-touch-icon van 180 px, een app-icoon van 512 px en monochroom wit en zwart toe. iOS en sommige mailprogramma's tonen geen SVG-favicon. |
| M3 | `--accent` per pagina in `assets/site.css`, met een hover-, tint- en lijnvariant. | Rollen vastleggen: primair, neutraal, accent (per aanbod) en tekst, met de contrastcheck (≥ 4,5:1), ook voor de accentkleur per aanbod. |
| M4 | Eén familie: Schibsted Grotesk. | Rollen vastleggen: koppen en tekst zijn Schibsted Grotesk, interface ook, met een expliciete systeemfallback. Bron en licentie staan in de docs. |
| M5 | - | Alleen als de advertentietest eigen beeld nodig heeft. Dan geldt het Merkdossier in Advertarium. |
| M6 | Er zijn OG-afbeeldingen per pagina (`assets/og/*.png`). | **Al gedekt** voor linkvoorbeelden. De advertentieformaten komen uit Advertarium. |
| M7 | - | Het merkdossier van drdata.science in Advertarium moet compleet zijn (M7 daar) voordat er een advertentie live gaat. |
