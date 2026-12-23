# energieplichtalkmaar.nl

Website van Energieplicht Alkmaar (handelsnaam van Hamu Distribution, KvK 42237506).

- Teksten en opmaak: `src/*.html` (homepage, privacy, voorwaarden, 404) en `style.css`
- Contactgegevens en instellingen: `config.json`
- Bouwen: `python3 build.py` schrijft de site naar `docs/`, met `sitemap.xml` (per pagina de dag waarop de tekst in `src/` voor het laatst is gewijzigd, uit git)
- GitHub Pages serveert de map `docs/` op de branch `main`. `docs/404.html` is de eigen foutpagina.

## Vindbaar in Google en Bing

- `robots.txt` laat alle zoekmachines toe en wijst naar `sitemap.xml`.
- Google Search Console: zet de code uit de "HTML-tag" in `config.json` bij `"google_verification"` en bouw opnieuw. Laat de code daarna staan, anders vervalt de toegang.
- IndexNow (Bing en andere, niet Google): de sleutel staat in `config.json` bij `"indexnow_key"`, de build zet het sleutelbestand in `docs/`. Na een wijziging melden: open `https://api.indexnow.org/indexnow?url=https://energieplichtalkmaar.nl/&key=SLEUTEL`.

## Bezoekers tellen (optioneel)

De site gebruikt geen cookies. Voor bezoekersaantallen is GoatCounter ingebouwd (zonder cookies, gratis voor kleine bedrijven). Maak een account op goatcounter.com, zet de code (het deel voor `.goatcounter.com`) in `config.json` bij `"goatcounter"` en bouw opnieuw. De privacyverklaring past zich dan vanzelf aan. Leeg laten = geen teller.

## Beweging

In `js/`: GSAP 3.15 met ScrollTrigger en SplitText (GreenSock "Standard No Charge"-licentie, gratis voor commerciële sites, de licentieregels bovenin de bestanden moeten blijven staan) en Lenis 1.3 voor vloeiend scrollen (MIT, zie `js/lenis.LICENSE.txt`). `js/motion.js` regelt de animaties. Zonder JavaScript, of als de bezoeker minder beweging heeft ingesteld, staat alles gewoon stil en zichtbaar.

## Foto's

In `img/`, telkens als AVIF, WebP en JPEG in meerdere breedtes (de browser kiest zelf). Gracht en Accijnstoren: Michielverbeek, Wikimedia Commons, CC BY 4.0. Kaaswinkel: G.Lanting, Wikimedia Commons, CC BY 4.0 (bijgesneden, echte foto van een kaaswinkel in Breda). Meters: Pexels (vrij te gebruiken). De fotoregel onderaan elke pagina (`CREDITS` in `build.py`) moet blijven staan zolang de Commons-foto's op de site staan.

`img/og.jpg` is het plaatje dat verschijnt als iemand de link deelt (WhatsApp, LinkedIn). `favicon.svg`, `favicon-32.png` en `apple-touch-icon.png` zijn de icoontjes. `img/logo-512.png` is het logo voor zoekmachines.

## Logo

Het eigen logo van Energieplicht Alkmaar staat als nette vectorbestanden in `brand/`: `logo.svg` (kleur, voor een lichte achtergrond), `logo-wit.svg` (voor een donkere achtergrond) en `logo-icoon.svg` (alleen het icoon). `build.py` leest `brand/logo.svg` en zet het logo in de kop, de voettekst en de grote naam onderaan. Nieuw logo? Vervang `brand/logo.svg` (zelfde opbouw met de vijf path-id's) en bouw opnieuw.

## Lettertypen

Libre Franklin (alle tekst, `libre-franklin.woff2`: variabel 100–900, alleen de Latijnse tekens, versie 5.3.1 van Fontsource), SIL Open Font License 1.1, zelf gehost zodat de site niets bij Google ophaalt. De licentietekst staat ernaast in `libre-franklin-OFL.txt`. De naam in het logo is geen lettertype maar deel van het logo (SVG). Ontwerpregels: zie `DESIGN.md`.
