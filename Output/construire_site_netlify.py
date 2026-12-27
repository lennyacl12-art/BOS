"""Fabrique le site prêt à héberger chez Netlify à partir de Output/site/.
Usage : python3 Output/construire_site_netlify.py https://adresse-du-site.netlify.app
Le script écrit ou remplace ses fichiers, il n'efface rien."""
import base64
import datetime
import hashlib
import pathlib
import re
import shutil
import sys

R = pathlib.Path(__file__).parent
SRC, OUT = R / "site", R / "site_netlify"
PUB = OUT / "public"
URL = sys.argv[1].rstrip("/")
assert re.fullmatch(r"https://[a-z0-9.-]+", URL), "adresse attendue : https://nom.netlify.app"
h = (SRC / "index.html").read_text()


def r(a, b):
    global h
    assert h.count(a) == 1, (h.count(a), a[:80])
    h = h.replace(a, b)


def rx(motif, b):
    global h
    h, n = re.subn(motif, lambda m: b, h)
    assert n == 1, (n, motif)


# Balises propres à l'ancien hébergement
rx(r'<meta name="claude:search"[^>]*>\n', "")
r('<link rel="artifact-thumbnail" href="thumb.jpg">\n', "")

# Adresse, aperçu et icônes
r('<meta property="og:image" content="thumb.jpg">',
  f'<link rel="canonical" href="{URL}/">\n<meta property="og:url" content="{URL}/">\n'
  f'<meta property="og:image" content="{URL}/thumb.jpg">\n'
  '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">')
r('<link rel="icon" href="favicon.svg" type="image/svg+xml">',
  '<link rel="icon" href="/favicon.ico" sizes="32x32">\n'
  '<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
  '<link rel="apple-touch-icon" href="/apple-touch-icon.png">')

# Mentions légales et confidentialité : hébergeur et mesure des visites
rx(r"<p><b>Hébergement :</b>.*?</p>",
   "<p><b>Hébergement :</b> Netlify, Inc., 101 2nd Street, San Francisco, CA 94105, États-Unis. "
   "Contact : support@netlify.com.</p>")
rx(r"<p><b>Sur ce site :</b>.*?</p>",
   "<p><b>Sur ce site :</b> aucun cookie n'est déposé, c'est pourquoi aucun bandeau ne s'affiche. "
   "Si vous écrivez à l'adresse de contact, votre email sert uniquement à vous répondre et n'est jamais revendu.</p>\n"
   "   <p><b>Mesure des visites :</b> le site compte seulement le nombre de visites, de lectures de la vidéo et de "
   "clics sur « Réserver une démo », par jour. Ce compteur n'enregistre ni votre nom, ni votre adresse IP, ni aucun "
   "identifiant. L'hébergeur (Netlify) conserve de son côté des journaux techniques, selon sa propre politique.</p>")
r("window.siteOk=1;", """window.siteOk=1;
// Compteur anonyme : aucun cookie, aucun identifiant. Rien n'est compté si le visiteur refuse le suivi, ni avec ?test
if(!navigator.globalPrivacyControl&&navigator.doNotTrack!=='1'&&!location.search.includes('test')){
 const c=t=>{try{navigator.sendBeacon('/stat',t)}catch{}};c('vue');
 for(const a of $$('a[href*="calendly.com"]'))a.addEventListener('click',()=>c('demo'));
 $('video').addEventListener('play',()=>c('video'),{once:true});
}""")
assert not re.search(r"claude|anthropic", h, re.I)

PUB.mkdir(parents=True, exist_ok=True)
(PUB / "index.html").write_text(h)
for f in ("demo.mp4", "poster.jpg", "thumb.jpg", "jakarta.woff2", "favicon.svg", "404.html"):
    shutil.copy(SRC / f, PUB / f)
for f in ("favicon.ico", "apple-touch-icon.png"):
    shutil.copy(R / "site_icones" / f, PUB / f)
(PUB / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {URL}/sitemap.xml\n")
(PUB / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    f"  <url><loc>{URL}/</loc><lastmod>{datetime.date.today()}</lastmod></url>\n</urlset>\n")

# Réglages d'hébergement : sécurité et cache
scripts = re.findall(r"<script>(.*?)</script>", h, re.S)
hs = " ".join("'sha256-" + base64.b64encode(hashlib.sha256(s.encode()).digest()).decode() + "'" for s in scripts)
toml = f'''[build]
  publish = "public"
  functions = "netlify/functions"

[[headers]]
  for = "/*"
  [headers.values]
    Strict-Transport-Security = "max-age=31536000"
    X-Content-Type-Options = "nosniff"
    Referrer-Policy = "strict-origin-when-cross-origin"
    Permissions-Policy = "camera=(), microphone=(), geolocation=()"
    Content-Security-Policy = "default-src 'self'; script-src {hs}; style-src 'self' 'unsafe-inline'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'; object-src 'none'"
'''
for f, age in (("jakarta.woff2", 31536000), ("demo.mp4", 604800), ("poster.jpg", 604800)):
    toml += f'\n[[headers]]\n  for = "/{f}"\n  [headers.values]\n    Cache-Control = "public, max-age={age}"\n'
(OUT / "netlify.toml").write_text(toml)
print("ok", URL, sum(f.stat().st_size for f in PUB.iterdir()) // 1024, "Ko")
