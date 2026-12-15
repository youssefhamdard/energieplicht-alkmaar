"""Fills src/*.html with config.json and writes the finished site to site/.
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
  "MAIL_BTN": f'<a class="btn btn-deep" href="{e(mail_href)}">Mail uw jaarafrekening</a>',
  "WA_BTN": f'<a class="btn btn-line" href="https://wa.me/{tel(wa)}?text=Hallo%2C%20ik%20wil%20graag%20een%20gratis%20check%20informatieplicht." target="_blank" rel="noopener">WhatsApp</a>' if wa else "",
  "DATE": f"{t.day} {months[t.month-1]} {t.year}",
}
V["LOGO"] = '<a class="logo" href="index.html" aria-label="Energieplicht Alkmaar, naar de homepage"><svg viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="16" fill="#1b5e4e"/><path d="M36 9 18 36h12l-4 19 20-29H34z" fill="#ffd24a"/></svg>Energieplicht<span>Alkmaar</span></a>'
V["FOOTER"] = f'''<footer><div class="wrap">
  <div class="f-top">{V["LOGO"]}<div class="legal"><a href="privacy.html">Privacy</a><a href="voorwaarden.html">Voorwaarden</a><a href="index.html#contact">Contact</a></div></div>
  <div class="legal">
    <span>Energieplicht Alkmaar is een handelsnaam van Hamu Distribution</span>
    <span>{e(addr) if addr else ph("adres")}</span>
    <span>KvK 42237506</span>
    <span>Btw-id {e(c["btw_id"]) if c.get("btw_id") else ph("btw-id")}</span>
    <span>{V["EMAIL_TXT"]}</span>
  </div>
  <div class="disc">Energieplicht Alkmaar is een onafhankelijk adviesbedrijf en niet verbonden aan RVO, de gemeente of de omgevingsdienst. De melding kunt u ook zelf doen via rvo.nl.</div>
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
for f in ["style.css", "favicon.svg", "manrope.woff2", "CNAME", "robots.txt", "sitemap.xml"]:
    shutil.copy(os.path.join(HERE, f), out)
print("built", sorted(os.listdir(out)))
