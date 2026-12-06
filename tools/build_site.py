#!/usr/bin/env python3
"""Builds the Lord of the Coffees landing page in Turkish (/) and English (/en/).

Usage: python3 build_site.py <site-root>
Writes <site-root>/index.html and <site-root>/en/index.html. Assets live in <site-root>/assets/.
"""
import json
import sys
from pathlib import Path

ORIGIN = "https://sezen-pixel.github.io/lord-of-the-coffees-legal"
TESTFLIGHT = "https://testflight.apple.com/join/huPJYGYz"
JAM = "https://lordofthegames.net"

T = {
    "tr": {
        "htmlLang": "tr",
        "title": "Lord of the Coffees · Kendi kahve dükkânını işlet",
        "desc": "Kendi kahve dükkânını aç: kahveyi sen demle, tatlıyı sen pişir, çalışan tut ve dükkânını büyüt. iPhone için ücretsiz kafe oyunu, şu an herkese açık betada.",
        "skip": "İçeriğe geç",
        "other": "English",
        "otherHref": "en/",
        "root": "",
        "kicker": "iPhone için kafe oyunu",
        "h1": "Kahve dükkânı<br>senin.",
        "lede": "Kahveyi sen demle, tatlıyı sen pişir, müşteriyi masasında karşıla. Para biriktir, çalışan tut, dükkânını büyüt.",
        "cta": "Betaya katıl",
        "ctaNote": "iPhone · TestFlight ile, ücretsiz",
        "android": "Android sürümü hazırlanıyor.",
        "shotsLabel": "Oyundan kareler",
        "shots": [("firin", "Fırın: tatlıyı yeşil bantta çıkar."), ("cay", "Çay: taşırmadan doldur."), ("malzeme", "Tezgâh: fincan, su, çay, limon.")],
        "howH": "Nasıl oynanır",
        "how": [
            ("Elinle demle", "Espresso iki aşamalı: önce öğüt, sonra çek. Az çekersen sulu, fazla beklersen taşar. Çay, tatlı ve yemek de aynı özeni ister."),
            ("Masaya servis et", "Müşteri tezgâhta sipariş verir, boş bir masaya oturur ve bekler. Doğru siparişi zamanında götür, bahşişi kap."),
            ("Dükkânı büyüt", "Kahve yapan işçi ve masaya taşıyan garson tut. Yeni istasyonlar, yeni tarifler ve yeni mekânlar aç."),
        ],
        "factsH": "Kısaca",
        "facts": ["Ücretsiz", "İnternetsiz oynanır", "Hesap gerekmez", "Türkçe ve İngilizce"],
        "jamKicker": "Lord of the Games",
        "jamH": "Daha fazla oyun mu istersin?",
        "jamP": "Lord of the Coffees, Cem'in Lord of the Games çatısı altında yaptığı oyunlardan biri. Tarayıcıda hemen oynanan strateji, yarış ve simülasyon oyunlarının hepsi orada.",
        "jamCta": "lordofthegames.net",
        "betaH": "Beta nasıl işler?",
        "beta": [
            "iPhone'unda bağlantıyı aç; App Store'dan ücretsiz TestFlight uygulamasını yüklemeni ister.",
            "TestFlight'ta Lord of the Coffees'i yükle ve oyna.",
            "Takıldığın yerde ekran görüntüsü al, “Beta Geri Bildirimi Gönder”e dokun. Her mesajı okuyoruz.",
        ],
        "support": "Destek",
        "privacy": "Gizlilik",
        "terms": "Koşullar",
        "publisher": "Yayıncı: Sezen Soykut",
        "imgAlt": "Lord of the Coffees uygulama simgesi: taç işaretli bir kahve fincanı",
        "ogLocale": "tr_TR",
    },
    "en": {
        "htmlLang": "en",
        "title": "Lord of the Coffees · Run your own coffee shop",
        "desc": "Open your own coffee shop: brew the coffee, bake the desserts, hire staff and grow the place. A free café game for iPhone, now in public beta.",
        "skip": "Skip to content",
        "other": "Türkçe",
        "otherHref": "../",
        "root": "../",
        "kicker": "A café game for iPhone",
        "h1": "The coffee shop<br>is yours.",
        "lede": "Brew the coffee, bake the desserts, greet guests at their table. Save up, hire staff and grow your shop.",
        "cta": "Join the beta",
        "ctaNote": "iPhone · via TestFlight, free",
        "android": "An Android version is on the way.",
        "shotsLabel": "Scenes from the game",
        "shots": [("firin", "Oven: take it out in the green band."), ("cay", "Tea: pour without spilling."), ("malzeme", "The counter: cups, water, tea, lemon.")],
        "howH": "How it plays",
        "how": [
            ("Brew it by hand", "Espresso takes two steps: grind, then pull. Pull too little and it is weak, wait too long and it spills over. Tea, desserts and food need the same care."),
            ("Serve at the table", "Guests order at the counter, take a free table and wait. Bring the right order in time and collect the tip."),
            ("Grow the shop", "Hire a worker who brews and a waiter who serves. Unlock new stations, new recipes and new venues."),
        ],
        "factsH": "In short",
        "facts": ["Free", "Plays offline", "No account needed", "Turkish and English"],
        "jamKicker": "Lord of the Games",
        "jamH": "Want more games?",
        "jamP": "Lord of the Coffees is one of the games Cem makes under Lord of the Games. The strategy, racing and simulation games you can play right in your browser are all there.",
        "jamCta": "lordofthegames.net",
        "betaH": "How the beta works",
        "beta": [
            "Open the link on your iPhone. It asks you to install Apple's free TestFlight app from the App Store.",
            "Install Lord of the Coffees in TestFlight and play.",
            "Wherever you get stuck, take a screenshot and tap “Send Beta Feedback”. We read every message.",
        ],
        "support": "Support",
        "privacy": "Privacy",
        "terms": "Terms",
        "publisher": "Published by Sezen Soykut",
        "imgAlt": "Lord of the Coffees app icon: a coffee cup marked with a crown",
        "ogLocale": "en_US",
    },
}

CSS = """
@font-face{font-family:"Bricolage Grotesque";font-weight:800;font-style:normal;font-display:swap;src:url(ROOT/assets/fonts/bricolage-800.woff2) format("woff2")}
:root{
  --bg:#F6EFE4;--paper:#FFFBF4;--ink:#2E1C13;--muted:#6B5546;--line:#E3D6C4;
  --brand:#3B2116;--brand-ink:#F7F1E7;--crown:#F0BF4E;--crown-ink:#2E1C13;--accent:#8A4B2A;
  --r-s:10px;--r-m:18px;--r-l:28px;--page:1120px;
  --display:"Bricolage Grotesque",ui-rounded,system-ui,sans-serif;
  --body:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,system-ui,sans-serif;
}
@media (prefers-color-scheme:dark){:root{
  --bg:#1B120D;--paper:#24180F;--ink:#F3EADF;--muted:#BCA899;--line:#3D2C21;
  --brand:#120B07;--brand-ink:#F3EADF;--accent:#E7A87F;
}}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 var(--body)}
a{color:inherit}
img{display:block;max-width:100%;height:auto}
.skip{position:absolute;left:-999px;top:8px;background:var(--crown);color:var(--crown-ink);padding:8px 12px;border-radius:var(--r-s)}
.skip:focus{left:8px}
.wrap{max-width:var(--page);margin:0 auto;padding:0 20px}
:focus-visible{outline:3px solid var(--crown);outline-offset:3px;border-radius:6px}

/* header */
.top{background:var(--brand);color:var(--brand-ink)}
.bar{display:flex;align-items:center;justify-content:space-between;padding:14px 20px;max-width:var(--page);margin:0 auto}
.brand{display:flex;align-items:center;gap:10px;font:800 17px/1 var(--display);text-decoration:none;letter-spacing:-.01em}
.brand img{width:32px;height:32px;border-radius:8px}
.lang{font-size:15px;text-decoration:none;padding:8px 12px;border:1.5px solid rgba(247,241,231,.35);border-radius:999px;min-height:44px;display:inline-flex;align-items:center}
.lang:hover{border-color:var(--crown)}

/* hero */
.hero{background:var(--brand);color:var(--brand-ink);padding:24px 0 0;overflow:hidden}
.hero .wrap{display:grid;grid-template-columns:1fr;gap:28px;align-items:end}
.kicker{display:inline-block;font:700 14px/1 var(--body);letter-spacing:.06em;text-transform:uppercase;color:var(--crown);margin:0 0 14px}
h1{font:800 clamp(44px,10vw,92px)/.95 var(--display);letter-spacing:-.035em;margin:0 0 18px}
.lede{font-size:clamp(18px,2.2vw,21px);max-width:30ch;margin:0 0 26px;color:#E6D9C9}
.cta{display:inline-flex;align-items:center;gap:10px;background:var(--crown);color:var(--crown-ink);font:800 19px/1 var(--display);padding:18px 26px;border-radius:999px;text-decoration:none;min-height:56px;transition:transform .15s ease}
.cta:hover{transform:translateY(-2px)}
.cta:active{transform:scale(.97)}
.cta svg{width:20px;height:20px}
.note{font-size:15px;color:#CDBBA8;margin:12px 0 0}
.note + .note{margin-top:4px}
.phones{display:flex;gap:14px;justify-content:center;padding-top:8px;margin-bottom:-56px}
.phone{margin:0;flex:0 1 200px;min-width:0;border-radius:26px;border:6px solid #0E0806;background:#0E0806;overflow:hidden;box-shadow:0 22px 40px rgba(0,0,0,.35)}
.phone img{aspect-ratio:3/4;object-fit:cover;width:100%}
.phone:nth-child(1){transform:rotate(-4deg) translateY(18px)}
.phone:nth-child(3){transform:rotate(4deg) translateY(18px)}
.phone:nth-child(2){z-index:1}
@media (max-width:640px){.phone:nth-child(1),.phone:nth-child(3){display:none}.phone:nth-child(2){flex-basis:260px;transform:rotate(-2deg)}}
@media (min-width:900px){
  .hero{padding:64px 0 72px}
  .hero .wrap{grid-template-columns:1fr 1fr;gap:40px;align-items:center}
  .phones{margin-bottom:0;padding-top:0}
  main{padding-top:40px!important}
}
.captions{display:none}

/* sections */
main{padding-top:96px}
section{padding:40px 0}
h2{font:800 clamp(30px,5vw,44px)/1.05 var(--display);letter-spacing:-.025em;margin:0 0 22px}
.how{display:grid;gap:16px;grid-template-columns:1fr;counter-reset:n}
@media (min-width:760px){.how{grid-template-columns:repeat(3,1fr)}}
.card{background:var(--paper);border:1.5px solid var(--line);border-radius:var(--r-l);padding:24px}
.card h3{font:800 22px/1.15 var(--display);margin:0 0 8px;letter-spacing:-.01em}
.card h3::before{counter-increment:n;content:counter(n);display:inline-grid;place-items:center;width:34px;height:34px;margin-right:10px;border-radius:50%;background:var(--crown);color:var(--crown-ink);font-size:17px;vertical-align:2px}
.card p{margin:0;color:var(--muted)}
.facts{display:flex;flex-wrap:wrap;gap:10px;list-style:none;padding:0;margin:0}
.facts li{border:1.5px solid var(--line);background:var(--paper);border-radius:999px;padding:10px 16px;font-weight:600}
.jam{background:var(--crown);color:var(--crown-ink);border-radius:var(--r-l);padding:32px 26px;display:grid;gap:8px}
.jam .kicker{color:var(--crown-ink);opacity:.8;margin:0}
.jam h2{margin:0 0 6px}
.jam p{margin:0 0 16px;max-width:52ch}
.jam a{justify-self:start;display:inline-flex;align-items:center;gap:8px;background:var(--brand);color:var(--brand-ink);font:800 18px/1 var(--display);padding:16px 22px;border-radius:999px;text-decoration:none;min-height:52px}
.jam a:hover{text-decoration:underline}
ol.steps{margin:0;padding:0;list-style:none;display:grid;gap:12px;counter-reset:s}
ol.steps li{position:relative;padding:0 0 0 46px;min-height:34px}
ol.steps li::before{counter-increment:s;content:counter(s);position:absolute;left:0;top:-2px;width:34px;height:34px;display:grid;place-items:center;border-radius:50%;border:1.5px solid var(--line);background:var(--paper);font-weight:800}
.again{margin-top:22px}
.again .cta{background:var(--brand);color:var(--brand-ink)}
footer{border-top:1.5px solid var(--line);margin-top:40px;padding:28px 0 48px;color:var(--muted);font-size:15px}
footer nav{display:flex;flex-wrap:wrap;gap:6px 18px;margin-bottom:10px}
footer a{min-height:44px;display:inline-flex;align-items:center}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
"""

APPLE = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M16.4 12.6c0-2.4 2-3.6 2.1-3.7-1.1-1.7-2.9-1.9-3.5-1.9-1.5-.2-2.9.9-3.7.9-.8 0-1.9-.9-3.2-.8-1.6 0-3.1 1-4 2.4-1.7 3-.4 7.4 1.2 9.8.8 1.2 1.8 2.5 3 2.4 1.2 0 1.7-.8 3.1-.8s1.9.8 3.2.8c1.3 0 2.1-1.2 2.9-2.4.9-1.4 1.3-2.7 1.3-2.8 0 0-2.4-1-2.4-3.9zM14 5.5c.7-.8 1.1-1.9 1-3-1 0-2.1.7-2.8 1.5-.6.7-1.2 1.8-1 2.9 1.1.1 2.1-.6 2.8-1.4z"/></svg>'
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7M8 7h9v9"/></svg>'


def page(lang: str) -> str:
    t = T[lang]
    r = t["root"]
    url = ORIGIN + ("/" if lang == "tr" else "/en/")
    ld = {
        "@context": "https://schema.org",
        "@type": "VideoGame",
        "name": "Lord of the Coffees",
        "url": url,
        "description": t["desc"],
        "image": ORIGIN + "/assets/icon-512.png",
        "genre": ["Simulation", "Casual"],
        "gamePlatform": "iOS",
        "operatingSystem": "iOS",
        "applicationCategory": "Game",
        "inLanguage": ["tr", "en"],
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Person", "name": "Sezen Soykut"},
        "isPartOf": {"@type": "WebSite", "name": "Lord of the Games", "url": JAM},
    }
    shots = "\n".join(
        f'      <figure class="phone"><img src="{r}assets/shot-{k}.{lang}.webp" width="600" height="800" alt="{cap}" {"" if i == 1 else "loading=\"lazy\" "}decoding="async"></figure>'
        for i, (k, cap) in enumerate(t["shots"])
    )
    how = "\n".join(f'      <div class="card"><h3>{h}</h3><p>{p}</p></div>' for h, p in t["how"])
    facts = "".join(f"<li>{f}</li>" for f in t["facts"])
    steps = "".join(f"<li>{s}</li>" for s in t["beta"])
    return f"""<!DOCTYPE html>
<html lang="{t['htmlLang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="tr" href="{ORIGIN}/">
<link rel="alternate" hreflang="en" href="{ORIGIN}/en/">
<link rel="alternate" hreflang="x-default" href="{ORIGIN}/en/">
<meta name="theme-color" content="#3B2116">
<link rel="icon" type="image/png" sizes="32x32" href="{r}assets/favicon-32.png">
<link rel="apple-touch-icon" href="{r}assets/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Lord of the Coffees">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{ORIGIN}/assets/og-{lang}.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{t['ogLocale']}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS.replace('ROOT/', r)}</style>
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
<header class="top">
  <div class="bar">
    <a class="brand" href="{r or './'}"><img src="{r}assets/favicon-32.png" width="32" height="32" alt="">Lord of the Coffees</a>
    <a class="lang" href="{t['otherHref']}" hreflang="{'en' if lang == 'tr' else 'tr'}" lang="{'en' if lang == 'tr' else 'tr'}">{t['other']}</a>
  </div>
</header>
<div class="hero">
  <div class="wrap">
    <div>
      <p class="kicker">{t['kicker']}</p>
      <h1>{t['h1']}</h1>
      <p class="lede">{t['lede']}</p>
      <a class="cta" href="{TESTFLIGHT}">{APPLE}{t['cta']}</a>
      <p class="note">{t['ctaNote']}</p>
      <p class="note">{t['android']}</p>
    </div>
    <div class="phones" role="group" aria-label="{t['shotsLabel']}">
{shots}
    </div>
  </div>
</div>
<main id="main" class="wrap">
  <section aria-labelledby="how">
    <h2 id="how">{t['howH']}</h2>
    <div class="how">
{how}
    </div>
  </section>
  <section aria-labelledby="facts">
    <h2 id="facts">{t['factsH']}</h2>
    <ul class="facts">{facts}</ul>
  </section>
  <section>
    <div class="jam">
      <p class="kicker">{t['jamKicker']}</p>
      <h2>{t['jamH']}</h2>
      <p>{t['jamP']}</p>
      <a href="{JAM}">{t['jamCta']} {ARROW}</a>
    </div>
  </section>
  <section aria-labelledby="beta">
    <h2 id="beta">{t['betaH']}</h2>
    <ol class="steps">{steps}</ol>
    <div class="again"><a class="cta" href="{TESTFLIGHT}">{APPLE}{t['cta']}</a></div>
  </section>
</main>
<footer>
  <div class="wrap">
    <nav>
      <a href="{r}support.html{'#en' if lang == 'en' else ''}">{t['support']}</a>
      <a href="{r}privacy.html{'#en' if lang == 'en' else ''}">{t['privacy']}</a>
      <a href="{r}terms.html{'#en' if lang == 'en' else ''}">{t['terms']}</a>
      <a href="{JAM}">Lord of the Games</a>
    </nav>
    <p>© 2026 · {t['publisher']}</p>
  </div>
</footer>
</body>
</html>
"""


def main() -> None:
    root = Path(sys.argv[1])
    (root / "en").mkdir(parents=True, exist_ok=True)
    (root / "index.html").write_text(page("tr"), encoding="utf-8")
    (root / "en" / "index.html").write_text(page("en"), encoding="utf-8")


if __name__ == "__main__":
    main()
