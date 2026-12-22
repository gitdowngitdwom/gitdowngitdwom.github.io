"""Erzeugt die Delululand-Seiten mit gemeinsamer Szene, Navigation und Footer."""
import re, sys
from pathlib import Path

SITE = Path(sys.argv[1])
WUP_PRIVACY = Path(sys.argv[2])
WUP_TERMS = WUP_PRIVACY.with_name("nutzungsbedingungen.html")  # liegt neben der Datenschutzerklärung

FONTS = None

CLOUD = ('<svg viewBox="0 0 200 100" aria-hidden="true"><g fill="#fff">'
         '<circle cx="55" cy="62" r="30"/><circle cx="90" cy="45" r="38"/><circle cx="132" cy="55" r="32"/>'
         '<circle cx="160" cy="70" r="22"/><rect x="40" y="62" width="135" height="30" rx="15"/></g></svg>')

HILLS = '''<svg viewBox="0 0 1440 320" preserveAspectRatio="none" aria-hidden="true">
<defs>
 <linearGradient id="h1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A6DD5E"/><stop offset="1" stop-color="#6CBF3F"/></linearGradient>
 <linearGradient id="h2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8ED24E"/><stop offset="1" stop-color="#4FA532"/></linearGradient>
 <linearGradient id="h3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#74C440"/><stop offset="1" stop-color="#3A8A26"/></linearGradient>
</defs>
<path fill="url(#h1)" d="M0 150 C 180 70, 360 70, 520 120 S 860 40, 1040 100 S 1320 80, 1440 120 V320 H0Z"/>
<path fill="url(#h2)" d="M0 210 C 200 140, 420 150, 620 190 S 900 120, 1120 170 S 1360 150, 1440 180 V320 H0Z"/>
<path fill="url(#h3)" d="M0 270 C 260 220, 520 230, 720 255 S 1120 215, 1440 250 V320 H0Z"/>
</svg>'''

NAV = [("index.html", "Start"), ("projekte.html", "Projekte"), ("impressum.html", "Impressum"), ("datenschutz.html", "Datenschutz")]


def page(path, title, body, description="", current=None, noindex=False):
    pre = "../" * path.count("/")
    nav = "".join(
        f'<a href="{pre}{href}"' + (' aria-current="page"' if href == current else "") + f'>{label}</a>'
        for href, label in NAV)
    meta = f'<meta name="description" content="{description}">' if description else ""
    if noindex:
        meta += '<meta name="robots" content="noindex">'
    html = f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
{meta}
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>☀️</text></svg>">
<link rel="stylesheet" href="{pre}fonts.css">
<link rel="stylesheet" href="{pre}style.css">
</head>
<body>
<div class="scene" aria-hidden="true">
  <div class="sun"></div>
  <div class="cloud c1">{CLOUD}</div><div class="cloud c2">{CLOUD}</div>
  <div class="cloud c3">{CLOUD}</div><div class="cloud c4">{CLOUD}</div>
  <div class="hills">{HILLS}</div>
</div>
<nav>{nav}</nav>
{body}
<footer>
  <span>© 2026 Delululand UG (haftungsbeschränkt)</span>
  <a href="{pre}impressum.html">Impressum</a>
  <a href="{pre}datenschutz.html">Datenschutz</a>
</footer>
</body>
</html>
'''
    out = SITE / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)


def main_inner(src: Path) -> str:
    inner = re.search(r"<main[^>]*>(.*)</main>", src.read_text(), re.S).group(1).strip()
    # idempotent: eine bereits erzeugte Karte wieder auspacken
    inner = re.sub(r'^<div class="card">\s*', "", inner)
    inner = re.sub(r"\s*</div>$", "", inner) if src.read_text().count('<main class="legal">') else inner
    return inner


def wordmark(text):
    colors = "rybgrbyg"
    return "".join(f'<span class="{colors[i % len(colors)]}" style="--i:{i}">{ch}</span>' for i, ch in enumerate(text))


page("index.html", "Delululand", f'''<main>
  <h1 class="wordmark" aria-label="Delululand">{wordmark("DELULULAND")}</h1>
  <p class="handle">@delululand.de</p>
  <p class="lead">Wir bauen kleine, fröhliche Apps und Projekte aus Berlin – ohne Werbung, ohne Tracking, mit viel Herz.</p>
  <div class="cta"><a class="button" href="projekte.html">Unsere Projekte</a></div>
</main>''', description="Delululand UG (haftungsbeschränkt), Berlin: WUP und weitere Projekte.", current="index.html")

page("projekte.html", "Delululand – Projekte", '''<main>
  <h1 class="page">Projekte</h1>
  <div class="projects">
    <article class="card project" style="--c:var(--red)">
      <span class="tag">Testphase</span>
      <h2>WUP – What's Up</h2>
      <p>Die Live-Karte für Berlin: Was passiert gerade in deinem Kiez? Spots setzen, bestätigen, Freunde auf Bezirksebene sehen. Jeder Spot lebt 24 Stunden.</p>
      <div class="links"><a href="wup/">Mehr &amp; Support</a><a href="wup/datenschutz.html">Datenschutz</a><a href="wup/nutzungsbedingungen.html">Nutzungsbedingungen</a></div>
    </article>
    <article class="card project" style="--c:var(--blue)">
      <span class="tag">Bald</span>
      <h2>Girls Girls</h2>
      <p>Management – mehr dazu, sobald es losgeht.</p>
    </article>
    <article class="card project" style="--c:var(--green)">
      <span class="tag">In Planung</span>
      <h2>Hub</h2>
      <p>Mehr dazu, sobald es losgeht.</p>
    </article>
  </div>
</main>''', description="Projekte der Delululand UG: WUP, Girls Girls, Hub.", current="projekte.html")

page("wup/index.html", "WUP – Delululand", '''<main class="legal">
  <div class="card">
    <h1>WUP – Live-Karte</h1>
    <p>WUP zeigt dir auf einer Karte, was gerade um dich herum passiert. Du setzt Spots, andere bestätigen sie, nach 24 Stunden verschwinden sie wieder. Freunde sehen deine Position nur, wenn du das für sie einschaltest.</p>
    <p>WUP ist gerade in einer Testphase über TestFlight.</p>
    <h2>Hilfe &amp; Kontakt</h2>
    <p>Fragen, Fehler oder Wünsche? Schreib uns: <a href="mailto:info@delululand.de">info@delululand.de</a>. Nenne bitte deinen Anzeigenamen, wenn es um dein Konto geht.</p>
    <ul>
      <li><strong>Live-Position ausschalten:</strong> „Freunde“ → „Standortfreigaben“.</li>
      <li><strong>Konto löschen:</strong> „Ich“ → „Einstellungen“ → „Konto löschen“.</li>
      <li><strong>Kein Spot möglich?</strong> WUP braucht dafür deinen Standort. Du erlaubst ihn in den iPhone-Einstellungen unter „WUP“.</li>
    </ul>
    <h2>Inhalte melden</h2>
    <p>Spots, Kommentare und Aufnahmen meldest du direkt in der App, Personen kannst du blockieren. Wir prüfen Meldungen innerhalb von 24 Stunden. Hinweise auf rechtswidrige Inhalte gehen auch per E-Mail an <a href="mailto:info@delululand.de">info@delululand.de</a>.</p>
    <h2>Rechtliches</h2>
    <p><a href="nutzungsbedingungen.html">Nutzungsbedingungen WUP</a> · <a href="datenschutz.html">Datenschutzerklärung WUP</a> · <a href="../impressum.html">Impressum</a></p>
  </div>
</main>''', description="WUP – die Live-Karte. Support und Datenschutz.")

for name, title in [("impressum.html", "Delululand – Impressum"), ("datenschutz.html", "Delululand – Datenschutz")]:
    inner = main_inner(SITE / name)
    inner = re.sub(r"\n?<p><a href=\"\./\">Startseite</a>.*?</p>", "", inner)
    page(name, title, f'<main class="legal"><div class="card">\n{inner}\n</div></main>', current=name, noindex=True)

for source, path, title in [(WUP_PRIVACY, "wup/datenschutz.html", "WUP – Datenschutzerklärung"),
                            (WUP_TERMS, "wup/nutzungsbedingungen.html", "WUP – Nutzungsbedingungen")]:
    wup_inner = main_inner(source).replace('href="impressum.html"', 'href="../impressum.html"')
    page(path, title, f'<main class="legal"><div class="card">\n{wup_inner}\n</div></main>', noindex=True)
print("ok")
