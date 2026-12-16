"""Fills src/*.html with config.json and writes the finished site to docs/.
Empty config values show up as yellow [placeholders] so they are easy to spot."""
import json, os, shutil, html, re, datetime, hashlib
from urllib.parse import quote
HERE = os.path.dirname(os.path.abspath(__file__))
c = json.load(open(os.path.join(HERE, "config.json"), encoding="utf-8"))
e = lambda s: html.escape(s or "")
ph = lambda label: f'<span class="ph">[{label}]</span>'

def tel(n):  # 06 12345678 -> +31612345678
    d = re.sub(r"\D", "", n or "")
    if d.startswith("0"): d = "31" + d[1:]
    return d

def ob(x):  # every character as an HTML entity: browsers show it normally, simple address harvesters miss it
    return "".join(f"&#{ord(ch)};" for ch in x or "")

email, phone, wa = c.get("email"), c.get("phone"), c.get("whatsapp") or c.get("phone")
gc = (c.get("goatcounter") or "").strip()  # GoatCounter code, e.g. "energieplichtalkmaar"; empty = no analytics
months = "januari februari maart april mei juni juli augustus september oktober november december".split()
t = datetime.date.today()
mail_body = "Hallo,\r\n\r\nIk wil graag een gratis check voor de informatieplicht.\r\nMijn jaarafrekening zit als bijlage bij deze mail.\r\n\r\nNaam:\r\nBedrijf:\r\nTelefoon:\r\n"
mail_href = f"{ob('mailto:' + email)}?subject=Gratis%20check%20informatieplicht&amp;body={quote(mail_body)}" if email else "#contact"
addr = ", ".join(x for x in [c.get("street"), c.get("postcode_city")] if x)
V = {
  "EMAIL_TXT": f'<a href="{ob("mailto:" + email)}">{ob(email.split("@")[0])}<wbr>{ob("@" + email.split("@")[1])}</a>' if email else ph("e-mailadres"),
  "PHONE_TXT": f'<a href="tel:+{tel(phone)}">{e(phone)}</a>' if phone else ph("telefoonnummer"),
  "MAIL_BTN": f'<a class="btn" href="{mail_href}"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="5.5" width="17" height="13" rx="2.5"/><path d="M4.5 7.5l7.5 5.5 7.5-5.5"/></svg>Mail uw jaarafrekening</a>',
  "MAIL_BTN_T": f'<a class="btn btn-3" href="{ob("mailto:" + email)}?subject=Vraag%20over%20de%20informatieplicht"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="5.5" width="17" height="13" rx="2.5"/><path d="M4.5 7.5l7.5 5.5 7.5-5.5"/></svg>Mail ons</a>',
  "MAIL_BIG": (f'<a class="mail-big rv" href="{mail_href}">{ob(email.split("@")[0])}&#64;<br>{ob(email.split("@")[1])}</a>' if email and "@" in email else ph("e-mailadres")),
  "WA_BTN": f'<a class="btn btn-2" href="https://wa.me/{tel(wa)}?text=Hallo%2C%20ik%20wil%20graag%20een%20gratis%20check%20voor%20de%20informatieplicht." target="_blank" rel="noopener"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5.5 18.5l1-3.2A7.5 7.5 0 1 1 9.4 18z"/></svg>WhatsApp</a>' if wa else "",
  "WA_BTN_G": f'<a class="btn btn-g" href="https://wa.me/{tel(wa)}?text=Hallo%2C%20ik%20heb%20een%20vraag%20over%20de%20informatieplicht." target="_blank" rel="noopener"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5.5 18.5l1-3.2A7.5 7.5 0 1 1 9.4 18z"/></svg>WhatsApp</a>' if wa else "",
  "DATE": f"{t.day} {months[t.month-1]} {t.year}",
  "WA_INLINE": f'<a href="https://wa.me/{tel(wa)}?text=Hallo%2C%20ik%20wil%20graag%20een%20gratis%20check%20voor%20de%20informatieplicht." target="_blank" rel="noopener">{e(wa)}</a>' if wa else "",
  "ANALYTICS": (f'<script data-goatcounter="https://{e(gc)}.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>' if gc else ""),
  "SITE_PRIVACY": ("Deze website gebruikt geen cookies. Wij tellen bezoeken met GoatCounter. Dat werkt zonder cookies, en wij kunnen niet zien wie u bent. "
                   if gc else "Deze website gebruikt geen cookies en geen trackers. ")
                  + "De snelle check op de homepage rekent alleen in uw eigen browser. Wat u daar invult, krijgen wij alleen als u het zelf in uw mail of WhatsApp-bericht naar ons stuurt.",
}
V["LOGO"] = '<a class="wordmark" href="index.html" aria-label="Energieplicht Alkmaar, naar de homepage"><span>Energieplicht</span> <span>Alkmaar</span></a>'
CREDITS = ('Foto\'s: <a href="https://commons.wikimedia.org/wiki/File:Alkmaar,_Oude_Gracht_92tm124_met_RM7355%2B6_IMG_3522_2024-06-24_16.23.jpg" rel="noopener">gracht</a> en '
           '<a href="https://commons.wikimedia.org/wiki/File:Alkmaar,_de_Accijnstoren_RM7177_IMG_3546_2024-06-24_16.49.jpg" rel="noopener">Accijnstoren</a> in Alkmaar door Michielverbeek, '
           '<a href="https://commons.wikimedia.org/wiki/File:Kastino_Marco_Mourits_DSCF4958.jpg" rel="noopener">kaaswinkel</a> door G.Lanting, '
           'via Wikimedia Commons onder <a href="https://creativecommons.org/licenses/by/4.0/deed.nl" rel="license noopener">CC BY 4.0</a>, bijgesneden. '
           '<a href="https://www.pexels.com/photo/row-of-electricity-meters-11924298/" rel="noopener">Meters</a> via Pexels.')
V["FOOTER"] = f'''<footer class="foot dark"><div class="wrap">
  <div class="foot-top">
    <div class="foot-brand">
      <a class="wordmark" href="index.html#top">Energieplicht Alkmaar</a>
      <p>Wij regelen de informatieplicht energiebesparing voor ondernemers in Alkmaar en omgeving.</p>
    </div>
    <nav class="foot-nav" aria-label="Voettekst">
      <a href="index.html#check">Snelle check</a><a href="index.html#werkwijze">Werkwijze</a><a href="index.html#prijs">Prijzen</a><a href="index.html#vragen">Vragen</a><a href="index.html#contact">Contact</a>
    </nav>
    <div class="foot-contact">
      <p>{V["PHONE_TXT"]}<br>{V["EMAIL_TXT"]}</p>
      <p>Werkgebied: Alkmaar, Heiloo, Castricum, Bergen, Dijk en Waard en omgeving</p>
      <p class="foot-legal-links"><a href="privacy.html">Privacy</a><a href="voorwaarden.html">Voorwaarden</a></p>
    </div>
  </div>
  <div class="f-legal">
    <p>Energieplicht Alkmaar is een handelsnaam van Hamu Distribution · {e(addr) if addr else ph("adres")} · KvK 42237506 · Btw-id {e(c["btw_id"]) if c.get("btw_id") else ph("btw-id")}</p>
    <p>Energieplicht Alkmaar is een onafhankelijk adviesbedrijf en niet verbonden aan RVO, de gemeente of de omgevingsdienst. De melding kunt u ook zelf doen via rvo.nl.</p>
    <p>{CREDITS}</p>
  </div>
  <div class="f-name" aria-hidden="true"><span data-t="Energieplicht"></span> <span data-t="Alkmaar"></span></div>
</div></footer>'''
ld = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": "Energieplicht Alkmaar",
      "url": "https://energieplichtalkmaar.nl/", "description": "Informatieplicht energiebesparing geregeld voor ondernemers in regio Alkmaar.",
      "areaServed": ["Alkmaar", "Heiloo", "Castricum", "Bergen", "Dijk en Waard", "Langedijk"], "priceRange": "€249-€349"}
if email: ld["email"] = email
if phone: ld["telephone"] = "+" + tel(phone)
if c.get("postcode_city"):
    m = re.match(r"(\d{4}\s?[A-Z]{2})\s+(.+)", c["postcode_city"])
    pc, city = (m.group(1), m.group(2)) if m else ("", c["postcode_city"])
    ld["address"] = {"@type": "PostalAddress", "streetAddress": c.get("street", ""), "postalCode": pc, "addressLocality": city, "addressCountry": "NL"}
# Prices as offers, so search engines and AI answers quote the same figures as the price table.
ld["hasOfferCatalog"] = {"@type": "OfferCatalog", "name": "Informatieplicht energiebesparing", "itemListElement": [
    {"@type": "Offer", "name": n, "description": d, "price": pr, "priceCurrency": "EUR",
     "priceSpecification": {"@type": "UnitPriceSpecification", "price": pr, "priceCurrency": "EUR", "valueAddedTaxIncluded": False}}
    for n, d, pr in [("Gratis check", "Binnen één werkdag weet u of de informatieplicht voor u geldt.", "0"),
                     ("Melding over 2023", "Rondgang op locatie, melding via eLoket namens u en een rapport met actiepunten, per locatie.", "249"),
                     ("Melding 2027", "Melding voor de ronde van 2027, per locatie.", "349"),
                     ("Extra locatie", "Elke extra locatie.", "149")]]}
# The visible questions on the homepage, also as FAQPage markup (describes the page for search engines and AI tools).
src_index = open(os.path.join(HERE, "src", "index.html"), encoding="utf-8").read()
strip = lambda x: html.unescape(re.sub(r"<[^>]+>", "", x)).strip()
faq = [{"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}}
       for q, a in re.findall(r'<details class="qa[^"]*"><summary>([^<]*)<svg.*?</summary><p>(.*?)</p></details>', src_index, re.S)]
graph = [ld] + ([{"@type": "FAQPage", "mainEntity": faq}] if faq else [])
jl = json.dumps({"@context": "https://schema.org", "@graph": [{k: v for k, v in x.items() if k != "@context"} for x in graph]}, ensure_ascii=False)
if email: jl = jl.replace(email, email.replace("@", "\\u0040"))
V["JSONLD"] = '<script type="application/ld+json">' + jl + "</script>"

out = os.path.join(HERE, "docs"); os.makedirs(out, exist_ok=True)
# Every build stamps CSS and JS links with a short fingerprint of the file, so a visitor never
# combines a new page with an old cached style sheet or script.
ver = lambda p: hashlib.md5(open(os.path.join(HERE, p), "rb").read()).hexdigest()[:8]
assets = ["style.css"] + ["js/" + j for j in sorted(os.listdir(os.path.join(HERE, "js"))) if j.endswith(".js")]
for f in os.listdir(os.path.join(HERE, "src")):
    s = open(os.path.join(HERE, "src", f), encoding="utf-8").read()
    for k, v in V.items(): s = s.replace("{{" + k + "}}", v)
    left = re.findall(r"\{\{\w+\}\}", s)
    assert not left, (f, left)
    for a in assets: s = s.replace('"' + a + '"', '"' + a + "?v=" + ver(a) + '"')
    open(os.path.join(out, f), "w", encoding="utf-8").write(s)
for f in ["style.css", "favicon.svg", "favicon-32.png", "apple-touch-icon.png", "unbounded.woff2", "onest.woff2", "CNAME", "robots.txt", "llms.txt"]:
    shutil.copy(os.path.join(HERE, f), out)
for d in ["img", "js"]:
    shutil.rmtree(os.path.join(out, d), ignore_errors=True)
    shutil.copytree(os.path.join(HERE, d), os.path.join(out, d))
pages = ["", "privacy.html", "voorwaarden.html"]
with open(os.path.join(out, "sitemap.xml"), "w", encoding="utf-8") as sm:
    sm.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for pg in pages: sm.write(f"  <url><loc>https://energieplichtalkmaar.nl/{pg}</loc><lastmod>{t.isoformat()}</lastmod></url>\n")
    sm.write("</urlset>\n")
if os.path.exists(os.path.join(out, "manrope.woff2")): os.remove(os.path.join(out, "manrope.woff2"))
print("built", sorted(os.listdir(out)))
