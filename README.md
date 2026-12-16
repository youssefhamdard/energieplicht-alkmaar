# energieplichtalkmaar.nl

Website van Energieplicht Alkmaar (handelsnaam van Hamu Distribution, KvK 42237506).

- Teksten en opmaak: `src/*.html` (homepage, privacy, voorwaarden, 404) en `style.css`
- Contactgegevens en instellingen: `config.json`
- Bouwen: `python3 build.py` schrijft de site naar `docs/`, met `sitemap.xml` (datum van vandaag)
- GitHub Pages serveert de map `docs/` op de branch `main`. `docs/404.html` is de eigen foutpagina.

## Bezoekers tellen (optioneel)

De site gebruikt geen cookies. Voor bezoekersaantallen is GoatCounter ingebouwd (zonder cookies, gratis voor kleine bedrijven). Maak een account op goatcounter.com, zet de code (het deel voor `.goatcounter.com`) in `config.json` bij `"goatcounter"` en bouw opnieuw. De privacyverklaring past zich dan vanzelf aan. Leeg laten = geen teller.

## Beweging

In `js/`: GSAP 3.15 met ScrollTrigger en SplitText (GreenSock "Standard No Charge"-licentie, gratis voor commerciële sites, de licentieregels bovenin de bestanden moeten blijven staan) en Lenis 1.3 voor vloeiend scrollen (MIT, zie `js/lenis.LICENSE.txt`). `js/motion.js` regelt de animaties. Zonder JavaScript, of als de bezoeker minder beweging heeft ingesteld, staat alles gewoon stil en zichtbaar.

## Foto's

In `img/`, telkens als AVIF, WebP en JPEG in meerdere breedtes (de browser kiest zelf). Gracht en Accijnstoren: Michielverbeek, Wikimedia Commons, CC BY 4.0. Kaaswinkel: G.Lanting, Wikimedia Commons, CC BY 4.0 (bijgesneden, echte foto van een kaaswinkel in Breda). Meters: Pexels (vrij te gebruiken). De fotoregel onderaan elke pagina (`CREDITS` in `build.py`) moet blijven staan zolang de Commons-foto's op de site staan.

`img/og.jpg` is het plaatje dat verschijnt als iemand de link deelt (WhatsApp, LinkedIn). `favicon.svg`, `favicon-32.png` en `apple-touch-icon.png` zijn de icoontjes.

## Lettertypen

Unbounded (koppen) en Onest (tekst), allebei SIL Open Font License, zelf gehost zodat de site niets bij Google ophaalt. Unbounded staat met `font-feature-settings: "locl" 0`, anders ziet de Nederlandse IJ eruit als een U.
