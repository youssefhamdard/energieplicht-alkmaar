"""Fills src/*.html with config.json and writes the finished site to docs/.
Empty config values show up as yellow [placeholders] so they are easy to spot."""
import json, os, shutil, html, re, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
c = json.load(open(os.path.join(HERE, "config.json"), encoding="utf-8"))
e = lambda s: html.escape(s or "")
ph = lambda label: f'<span class="ph">[{label}]</span>'

def tel(n):  # 06 12345678 -> +31612345678
    d = re.sub(r"\D", "", n or "")
    if d.startswith("0"): d = "31" + d[1:]
    return d

email, phone, wa = c.get("email"), c.get("phone"), c.get("whatsapp") or c.get("phone")
months = "januari februari maart april mei juni juli augustus september oktober november december".split()
t = datetime.date.today()
mail_href = f"mailto:{email}?subject=Gratis%20check%20informatieplicht" if email else "#contact"
addr = ", ".join(x for x in [c.get("street"), c.get("postcode_city")] if x)
V = {
  "NAME": e(c["name"]) if c.get("name") else ph("voornaam"),
  "EMAIL_TXT": f'<a href="mailto:{e(email)}">{e(email)}</a>' if email else ph("e-mailadres"),
  "PHONE_TXT": f'<a href="tel:+{tel(phone)}">{e(phone)}</a>' if phone else ph("telefoonnummer"),
  "MAIL_BTN": f'<a class="btn" href="{e(mail_href)}">Mail uw jaarafrekening</a>',
  "MAIL_BIG": (f'<a class="mail-big rv" href="{e(mail_href)}">{e(email.split("@")[0])}@<br>{e(email.split("@")[1])}</a>' if email and "@" in email else ph("e-mailadres")),
  "WA_BTN": f'<a class="btn btn-2" href="https://wa.me/{tel(wa)}?text=Hallo%2C%20ik%20wil%20graag%20een%20gratis%20check%20informatieplicht." target="_blank" rel="noopener">WhatsApp</a>' if wa else "",
  "DATE": f"{t.day} {months[t.month-1]} {t.year}",
}
V["LOGO"] = '<a class="wordmark" href="index.html" aria-label="Energieplicht Alkmaar, naar de homepage">Energieplicht Alkmaar</a>'
CREDITS = [
  ("De Waag met de kaasmarkt, Alkmaar", "Cornelis Johannes Steenbergh", "https://commons.wikimedia.org/wiki/File:Overzicht_Waag_met_Kaasmarkt_-_Alkmaar_-_20005723_-_RCE.jpg"),
  ("Langestraat, Alkmaar, 1981", "Gerard Dukker", "https://commons.wikimedia.org/wiki/File:Overzicht_Langestraat_vanaf_Houttil_naar_het_westen_-_Alkmaar_-_20005610_-_RCE.jpg"),
  ("Molen van de polder Geestmerambacht, Noord-Scharwoude", "maker onbekend", "https://commons.wikimedia.org/wiki/File:Molen_van_de_polder_Geestmerambacht_-_Noord-Scharwoude_-_20169321_-_RCE.jpg"),
  ("Telwerk van een kWh-meter", "Asurnipal", "https://commons.wikimedia.org/wiki/File:Vorarlberger_Kraftwerke-Energy_meter_(electro)-09ASD_crop.jpg"),
]
credits = "; ".join(f'<a href="{u}" rel="noopener">{t}</a>, {a}' for t, a, u in CREDITS)
V["FOOTER"] = f'''<footer class="inv"><div class="wrap">
  <div class="f-name" aria-hidden="true">Energieplicht<br>Alkmaar</div>
  <p class="f-places">Werkgebied: Alkmaar, Heiloo, Castricum, Bergen, Dijk en Waard en omgeving</p>
  <nav class="f-links" aria-label="Voettekst"><a href="index.html#contact">Contact</a><a href="privacy.html">Privacy</a><a href="voorwaarden.html">Voorwaarden</a></nav>
  <div class="f-legal">
    <p>Energieplicht Alkmaar is een handelsnaam van Hamu Distribution · {e(addr) if addr else ph("adres")} · KvK 42237506 · Btw-id {e(c["btw_id"]) if c.get("btw_id") else ph("btw-id")} · {V["EMAIL_TXT"]}</p>
    <p>Energieplicht Alkmaar is een onafhankelijk adviesbedrijf en niet verbonden aan RVO, de gemeente of de omgevingsdienst. De melding kunt u ook zelf doen via rvo.nl.</p>
    <p>Foto's: {credits}. De eerste drie uit de collectie van de Rijksdienst voor het Cultureel Erfgoed, alle vier via Wikimedia Commons onder <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.nl" rel="noopener license">CC BY-SA 4.0</a>. Uitgesneden en in groen ingekleurd; de bewerkte foto's vallen onder dezelfde licentie.</p>
  </div>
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
V["JSONLD"] = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>"

out = os.path.join(HERE, "docs"); os.makedirs(out, exist_ok=True)
for f in os.listdir(os.path.join(HERE, "src")):
    s = open(os.path.join(HERE, "src", f), encoding="utf-8").read()
    for k, v in V.items(): s = s.replace("{{" + k + "}}", v)
    left = re.findall(r"\{\{\w+\}\}", s)
    assert not left, (f, left)
    open(os.path.join(out, f), "w", encoding="utf-8").write(s)
for f in ["style.css", "favicon.svg", "unbounded.woff2", "onest.woff2", "CNAME", "robots.txt", "sitemap.xml"]:
    shutil.copy(os.path.join(HERE, f), out)
shutil.copytree(os.path.join(HERE, "img"), os.path.join(out, "img"), dirs_exist_ok=True)
if os.path.exists(os.path.join(out, "manrope.woff2")): os.remove(os.path.join(out, "manrope.woff2"))
print("built", sorted(os.listdir(out)))
