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
        "title": "Lord of the Coffees · Kafe oyunu, kahveler senden",
        "desc": "Kahveleri hazırla, siparişleri yetiştir, dükkânını büyüt. Ücretsiz ve internetsiz oynanan kafe oyunu Lord of the Coffees, iPhone’da açık betada.",
        "skip": "İçeriğe geç",
        "other": "English",
        "otherHref": "en/",
        "root": "",
        "h1": "Mekân senin,<br>kahveler senden.",
        "lede": "Tezgâhın başına geç: kahveyi demle, tatlıyı pişir, siparişe yetiş.",
        "cta": "Betaya hemen katıl",
        "ctaNote": "iPhone’da TestFlight ile ücretsiz.",
        "android": "Android sürümü de yolda.",
        "shotsLabel": "Dükkâna bir göz at",
        "shots": [("firin", "Yeşili yakala, tatlıyı fırından çıkar."), ("cay", "Çayı doldur, aman taşırma."), ("malzeme", "Fincan, su, çay, limon: tezgâh hazır.")],
        "howH": "Nasıl oynuyoruz?",
        "how": [("Barista sensin", "Espresso için önce kahveyi öğüt, sonra çek. Az çekersen sulu olur, fazla beklersen taşar. Çay, tatlı ve yemek de aynı özeni ister."), ("Siparişi yetiştir", "Müşteriler tezgâhta sipariş verip boş bir masaya oturur. Doğru siparişi zamanında götür, bahşişi kap!"), ("Ekibini kur", "Kahveyi hazırlayacak bir çalışan, servise bakacak bir garson tut. Yeni istasyonlar, yeni tarifler, yepyeni mekânlar aç.")],
        "howShots": [("buhar", "Espresso makinesi ve süt köpürtücü: latte hazır."), ("kasa", "Kasada sipariş veren bir müşteri, arkada masalar."), ("ocak", "Ocak: basılı tut, yeşil bantta bırak.")],
        "factsH": "Aklında olsun",
        "facts": ["Tamamen ücretsiz", "İnternetsiz oynanır", "Üyelik istemez", "Türkçe ve İngilizce"],
        "jamH": "Bir oyun daha?",
        "jamP": "Lord of the Coffees’i Cem yaptı; Lord of the Games ailesinden bir oyun. Strateji, yarış, simülasyon: hepsi lordofthegames.net’te, indirmeden tarayıcıda oynanıyor.",
        "jamCta": "lordofthegames.net",
        "betaH": "Betaya nasıl katılırsın?",
        "beta": ["Beta herkese açık! Bağlantıyı iPhone’unda aç, App Store’dan ücretsiz TestFlight uygulamasını yükle.", "TestFlight’tan Lord of the Coffees’i yükle. Artık tezgâh senin!", "Takıldığın yerde ekran görüntüsü al, “Beta Geri Bildirimi Gönder”e dokun. Her mesajı tek tek okuyoruz."],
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
        "h1": "The coffee shop is yours.",
        "lede": "Brew the coffee, bake the desserts, greet guests at their table. Save up, hire staff and grow your shop.",
        "cta": "Join the beta",
        "ctaNote": "A free café game for iPhone, through TestFlight.",
        "android": "An Android version is on the way.",
        "shotsLabel": "Scenes from the game",
        "shots": [("firin", "Oven: take it out in the green band."), ("cay", "Tea: pour without spilling."), ("malzeme", "The counter: cups, water, tea, lemon.")],
        "howH": "How it plays",
        "how": [
            ("Brew it by hand", "Espresso takes two steps: grind, then pull. Pull too little and it is weak, wait too long and it spills over. Tea, desserts and food need the same care."),
            ("Serve at the table", "Guests order at the counter, take a free table and wait. Bring the right order in time and collect the tip."),
            ("Grow the shop", "Hire a worker who brews and a waiter who serves. Open new stations, new recipes and new venues."),
        ],
        "howShots": [("buhar", "The espresso machine and milk frother: a latte is ready."), ("kasa", "A guest ordering at the register, tables behind."), ("ocak", "The stove: hold, then release in the green band.")],
        "factsH": "In short",
        "facts": ["Free", "Plays offline", "No account needed", "Turkish and English"],
        "jamH": "Want more games?",
        "jamP": "Lord of the Coffees is one of the games Cem makes under Lord of the Games. The strategy, racing and simulation games you can play right in your browser are all there.",
        "jamCta": "lordofthegames.net",
        "betaH": "How the beta works",
        "beta": [
            "Open the link on your iPhone. It asks you to install Apple’s free TestFlight app from the App Store.",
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
/* Hallmark · v2.0.0 · redesign: full · genre: playful · theme: hum (dealt 2/3, seed free-casual-iphone-caf-ef4d·33c9b1aa·2026-12-06·r0; its cut-paper material in the game icon's palette: espresso, cream, crown gold) · shape: Settled hero, zigzag how-it-plays, a gold fact band, a torn espresso beta sheet · signature: the game's own tutorial frames pinned like order tickets · built: the project · copy: TR rewritten (Gemini + Codex, chosen line by line), EN kept */
/* Hallmark · waive 12 · spring on the primary card-stock button only · the theme declares a spring posture for its pressed card stock */
/* Hallmark · reworded "Unlock new stations" to "Open new stations" · 19 names the buzzword opener */
/* Hallmark · pre-emit critique: P4 H5 E4 S4 R4 V4 · weakest: P, a beta page has little to argue; it leads with the game itself, real frames, not a description of it */
@font-face{font-family:"Bricolage Grotesque";font-weight:800;font-style:normal;font-display:swap;src:url(ROOT/assets/fonts/bricolage-800.woff2) format("woff2")}
@font-face{font-family:"Atkinson Hyperlegible";font-weight:400;font-style:normal;font-display:swap;src:url(ROOT/assets/fonts/atkinson-400.woff2) format("woff2")}
@font-face{font-family:"Atkinson Hyperlegible";font-weight:700;font-style:normal;font-display:swap;src:url(ROOT/assets/fonts/atkinson-700.woff2) format("woff2")}
:root{
  color-scheme:light dark;
  --color-paper:oklch(95.5% 0.022 80);--color-paper-2:oklch(92% 0.03 78);--color-card:oklch(98.5% 0.012 85);
  --color-ink:oklch(24% 0.035 50);--color-muted:oklch(44% 0.035 55);--color-rule:oklch(86% 0.03 75);
  --color-edge:oklch(80% 0.04 72);--color-fringe:oklch(98.5% 0.012 85);
  --color-roast:oklch(27% 0.045 45);--color-roast-ink:oklch(95% 0.02 80);--color-roast-muted:oklch(82% 0.035 70);--color-roast-edge:oklch(18% 0.03 45);
  --color-accent:oklch(82% 0.135 82);--color-accent-deep:oklch(64% 0.13 70);--color-accent-ink:oklch(24% 0.035 50);
  --color-link:oklch(46% 0.1 45);--color-numeral:oklch(52% 0.11 65);--color-focus:oklch(52% 0.14 250);--color-shade:oklch(20% 0.03 45);
  --font-display:"Bricolage Grotesque",ui-rounded,system-ui,sans-serif;
  --font-body:"Atkinson Hyperlegible",ui-sans-serif,system-ui,sans-serif;
  --space-1:4px;--space-2:8px;--space-3:12px;--space-4:16px;--space-5:24px;--space-6:32px;--space-7:48px;--space-8:64px;--space-9:96px;--space-10:128px;
  --text-body:clamp(17px,1.1vw + 12px,19px);--text-small:15px;--text-title:clamp(22px,1.4vw + 14px,28px);
  --text-section:clamp(34px,3.6vw + 16px,56px);--text-display:clamp(48px,6.4vw + 12px,96px);
  --radius-card:24px;--radius-stock:16px;--radius-pill:999px;--page:1240px;
  --shadow-card:0 1px 2px color-mix(in oklab,var(--color-shade) 10%,transparent),0 14px 30px -16px color-mix(in oklab,var(--color-shade) 40%,transparent);
  --shadow-paper:drop-shadow(0 0 .6px color-mix(in oklab,var(--color-shade) 35%,transparent)) drop-shadow(2px 3px 2px color-mix(in oklab,var(--color-shade) 12%,transparent)) drop-shadow(6px 14px 16px color-mix(in oklab,var(--color-shade) 16%,transparent));
  --ease-spring:cubic-bezier(.34,1.56,.64,1);--ease-snap:cubic-bezier(.22,1,.36,1);--dur-micro:160ms;--dur-enter:620ms;
  --grain:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='g'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .07 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23g)'/%3E%3C/svg%3E");
}
@media (prefers-color-scheme:dark){:root{
  --color-paper:oklch(20% 0.025 50);--color-paper-2:oklch(24% 0.03 50);--color-card:oklch(27% 0.032 50);
  --color-ink:oklch(94% 0.02 80);--color-muted:oklch(80% 0.03 72);--color-rule:oklch(35% 0.035 50);
  --color-edge:oklch(15% 0.025 45);--color-fringe:oklch(33% 0.035 50);
  --color-roast:oklch(31% 0.05 45);--color-roast-edge:oklch(22% 0.04 45);--color-numeral:var(--color-accent);
  --color-accent-deep:oklch(58% 0.12 68);
  --color-link:oklch(80% 0.09 60);--color-focus:oklch(78% 0.12 250);--color-shade:oklch(5% 0.01 45);
}}
*{box-sizing:border-box}
html,body{overflow-x:clip}
html{-webkit-text-size-adjust:100%;scrollbar-color:var(--color-accent-deep) var(--color-paper)}
::selection{background:var(--color-accent);color:var(--color-accent-ink)}
body{margin:0;background:var(--grain),var(--color-paper);color:var(--color-ink);font:400 var(--text-body)/1.55 var(--font-body)}
a{color:var(--color-link);text-underline-offset:.18em}
img{display:block;max-width:100%;height:auto}
h1,h2,h3{font-family:var(--font-display);font-weight:800;color:inherit;margin:0;text-wrap:balance;overflow-wrap:break-word;min-width:0}
p{margin:0}
:focus-visible{outline:3px solid var(--color-focus);outline-offset:3px;border-radius:var(--space-2);transition:none}
.skip{position:absolute;left:-999px;top:var(--space-2);background:var(--color-accent);color:var(--color-accent-ink);padding:var(--space-2) var(--space-3);border-radius:var(--space-3);z-index:3}
.skip:focus{left:var(--space-2)}
.wrap{max-width:var(--page);margin:0 auto;padding:0 var(--space-5)}

/* card-stock controls */
.btn{--edge:5px;display:inline-flex;align-items:center;gap:var(--space-3);min-height:56px;padding:0 var(--space-6);border-radius:var(--radius-stock);font:800 19px/1 var(--font-display);text-decoration:none;
  background:var(--grain),var(--color-accent);color:var(--color-accent-ink);
  box-shadow:0 var(--edge) 0 0 var(--color-accent-deep),2px calc(var(--edge) + 4px) 10px -3px color-mix(in oklab,var(--color-shade) 35%,transparent);
  transition:translate var(--dur-micro) var(--ease-spring),box-shadow var(--dur-micro) var(--ease-spring)}
.btn svg{width:20px;height:20px;flex:none}
.btn:hover{--edge:7px;translate:0 -2px}
.btn:active{--edge:1px;translate:0 4px}
.btn--card{--edge:4px;min-height:48px;padding:0 var(--space-4);font:700 var(--text-small)/1 var(--font-body);background:var(--grain),var(--color-card);color:var(--color-ink);
  box-shadow:inset 0 0 0 1px var(--color-rule),0 var(--edge) 0 0 var(--color-edge);transition-timing-function:var(--ease-snap)}

/* header */
.bar{display:flex;align-items:center;justify-content:space-between;gap:var(--space-4);padding-top:var(--space-4);padding-bottom:var(--space-4)}
.brand{display:flex;align-items:center;gap:var(--space-3);font:800 19px/1 var(--font-display);color:var(--color-ink);text-decoration:none}
.brand img{width:40px;height:40px;border-radius:var(--space-3)}
.brand:hover{color:var(--color-link)}

/* hero */
.hero{display:grid;grid-template-columns:minmax(0,1fr);gap:var(--space-7);align-items:center;padding-top:var(--space-6);padding-bottom:var(--space-9)}
.hero h1{font-size:var(--text-display);line-height:1;letter-spacing:-.035em;margin-bottom:var(--space-5)}
.lede{font-size:clamp(19px,1.2vw + 13px,23px);max-width:30ch;margin-bottom:var(--space-6)}
.note{font-size:var(--text-small);color:var(--color-muted);margin-top:var(--space-5);max-width:42ch;text-wrap:pretty}
.tray{position:relative;min-height:440px}
.tray::before{content:"";position:absolute;inset:var(--space-6) 0 var(--space-4);background:var(--grain),var(--color-roast);filter:var(--shadow-paper);clip-path:var(--torn-all)}
.ticket{position:absolute;margin:0;width:min(46%,250px);background:var(--color-card);padding:var(--space-2);border-radius:20px;box-shadow:var(--shadow-card);rotate:var(--tilt)}
.ticket img{border-radius:14px;aspect-ratio:3/4;object-fit:cover;width:100%}
.ticket:nth-child(1){--tilt:-6deg;left:4%;top:18%}
.ticket:nth-child(2){--tilt:2deg;left:50%;translate:-50% 0;top:2%;z-index:1;width:min(54%,300px)}
.ticket:nth-child(3){--tilt:7deg;right:4%;top:22%}
@media (max-width:620px){.tray{min-height:380px}.ticket{width:44%}.ticket:nth-child(2){width:56%}}
@media (min-width:960px){
  .hero{grid-template-columns:minmax(0,6fr) minmax(0,5fr);min-height:calc(100svh - 80px);max-height:880px;padding-bottom:var(--space-8)}
  .tray{min-height:540px}
}

/* torn edges */
.torn{position:relative;filter:var(--shadow-paper)}
.torn > .sheet{background:var(--grain),var(--sheet);clip-path:var(--torn-all)}

/* how it plays */
.section{padding-top:var(--space-10);padding-bottom:var(--space-10)}
.section > h2,.section-head{font-size:var(--text-section);line-height:1.02;letter-spacing:-.025em;margin-bottom:var(--space-8)}
.steps{display:grid;gap:var(--space-8);list-style:none;margin:0;padding:0;counter-reset:n}
.step{display:grid;grid-template-columns:minmax(0,1fr);gap:var(--space-6);align-items:center}
.step figure{margin:0;justify-self:center;width:min(100%,320px);background:var(--color-card);padding:var(--space-3);border-radius:var(--radius-card);box-shadow:var(--shadow-card);rotate:var(--tilt,-2deg)}
.step figure img{border-radius:16px;width:100%}
.step:nth-child(2) figure{--tilt:2deg}
.step h3{font-size:clamp(26px,1.6vw + 16px,34px);line-height:1.08;margin-bottom:var(--space-3);display:flex;align-items:baseline;gap:var(--space-3)}
.step h3::before{counter-increment:n;content:counter(n);font-size:var(--text-section);line-height:.9;color:var(--color-numeral)}
.step p{color:var(--color-muted);max-width:36ch;font-size:clamp(18px,.6vw + 14px,21px);text-wrap:pretty}
@media (min-width:860px){
  .step{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:var(--space-8)}
  .step:nth-child(2) figure{order:2}
}

/* facts on the gold band */
.band{--sheet:var(--color-accent);color:var(--color-accent-ink)}
.band .sheet{padding:var(--space-9) 0}
.band h2{font-size:var(--text-section);line-height:1.02;margin-bottom:var(--space-6)}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:var(--space-4);list-style:none;margin:0;padding:0}
.facts li{background:var(--grain),var(--color-card);color:var(--color-ink);border-radius:var(--radius-stock);padding:var(--space-5);font:800 var(--text-title)/1.1 var(--font-display);box-shadow:inset 0 0 0 1px var(--color-rule);rotate:-1deg}
.facts li:nth-child(even){rotate:1deg}

/* beta on the espresso sheet */
.beta{--sheet:var(--color-roast);color:var(--color-roast-ink)}
.beta .sheet{padding:var(--space-10) 0}
.beta .wrap{display:grid;grid-template-columns:minmax(0,1fr);gap:var(--space-7)}
.beta h2{font-size:var(--text-section);line-height:1.02;margin-bottom:var(--space-6)}
.beta ol{margin:0;padding:0;list-style:none;display:grid;gap:var(--space-5);counter-reset:s}
.beta li{position:relative;padding-left:var(--space-8);max-width:52ch;color:var(--color-roast-muted)}
.beta li::before{counter-increment:s;content:counter(s);position:absolute;left:0;top:-4px;width:40px;height:40px;display:grid;place-items:center;border-radius:var(--radius-pill);background:var(--color-accent);color:var(--color-accent-ink);font:800 19px/1 var(--font-display)}
.beta .go{align-self:end;justify-self:start}
@media (min-width:960px){.beta .wrap{grid-template-columns:minmax(0,7fr) minmax(0,4fr);align-items:end}}

/* Lord of the Games */
.jam{display:grid;grid-template-columns:minmax(0,1fr);gap:var(--space-5);align-items:center;background:var(--grain),var(--color-paper-2);border-radius:var(--radius-card);padding:var(--space-8) var(--space-6)}
.jam h2{font-size:var(--text-section);line-height:1.02;margin-bottom:var(--space-4)}
.jam p{max-width:52ch;color:var(--color-muted)}
.jam .btn{justify-self:start}
@media (min-width:960px){.jam{padding:var(--space-9) var(--space-8)}}

footer{padding:var(--space-8) 0 var(--space-9);color:var(--color-muted);font-size:var(--text-small)}
footer nav{display:flex;flex-wrap:wrap;gap:var(--space-1) var(--space-6);font-size:var(--text-body);margin-bottom:var(--space-3)}
footer a{min-height:44px;display:inline-flex;align-items:center;color:var(--color-ink)}

/* one reveal: the tickets settle in, visible by default */
@media (prefers-reduced-motion:no-preference){
  .ticket{animation:settle var(--dur-enter) var(--ease-snap) both}
  .ticket:nth-child(2){animation-delay:80ms}.ticket:nth-child(3){animation-delay:160ms}
  @keyframes settle{from{opacity:0;translate:0 var(--space-6)}}
  .ticket:nth-child(2){animation-name:settle-mid}
  @keyframes settle-mid{from{opacity:0;translate:-50% var(--space-6)}}
}
@media (prefers-reduced-motion:reduce){.btn{transition:none}.btn:hover,.btn:active{translate:0 0}}
"""

APPLE = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M16.4 12.6c0-2.4 2-3.6 2.1-3.7-1.1-1.7-2.9-1.9-3.5-1.9-1.5-.2-2.9.9-3.7.9-.8 0-1.9-.9-3.2-.8-1.6 0-3.1 1-4 2.4-1.7 3-.4 7.4 1.2 9.8.8 1.2 1.8 2.5 3 2.4 1.2 0 1.7-.8 3.1-.8s1.9.8 3.2.8c1.3 0 2.1-1.2 2.9-2.4.9-1.4 1.3-2.7 1.3-2.8 0 0-2.4-1-2.4-3.9zM14 5.5c.7-.8 1.1-1.9 1-3-1 0-2.1.7-2.8 1.5-.6.7-1.2 1.8-1 2.9 1.1.1 2.1-.6 2.8-1.4z"/></svg>'
def torn(seed: int, n: int = 56, amp: int = 9) -> str:
    """A clip-path polygon with ragged top and bottom edges, from a seeded value noise (same every build)."""
    import random
    rnd = random.Random(seed)
    top = [f"{i * 100 / n:.2f}% {rnd.uniform(0, amp):.1f}px" for i in range(n + 1)]
    bottom = [f"{100 - i * 100 / n:.2f}% calc(100% - {rnd.uniform(0, amp):.1f}px)" for i in range(n + 1)]
    return "polygon(" + ",".join(top + bottom) + ")"


TORN = f":root{{--torn-all:{torn(7)}}}\n.band{{--torn-all:{torn(11)}}}\n.beta{{--torn-all:{torn(23)}}}\n"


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
        f'      <figure class="ticket"><img src="{r}assets/shot-{k}.{lang}.webp" width="600" height="800" alt="{cap}" decoding="async"{"" if i == 1 else " fetchpriority=\"low\""}></figure>'
        for i, (k, cap) in enumerate(t["shots"])
    )
    how = "\n".join(
        f'      <li class="step"><figure><img src="{r}assets/shot-{k}.{lang}.webp" width="600" height="800" alt="{alt}" loading="lazy" decoding="async"></figure>'
        f'<div><h3>{h}</h3><p>{p}</p></div></li>'
        for (h, p), (k, alt) in zip(t["how"], t["howShots"])
    )
    facts = "".join(f"<li>{f}</li>" for f in t["facts"])
    steps = "".join(f"<li>{s}</li>" for s in t["beta"])
    other = "en" if lang == "tr" else "tr"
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
<meta name="theme-color" content="#F4EADB" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#21160F" media="(prefers-color-scheme: dark)">
<link rel="icon" type="image/png" sizes="32x32" href="{r}assets/favicon-32.png">
<link rel="apple-touch-icon" href="{r}assets/apple-touch-icon.png">
<link rel="preload" href="{r}assets/fonts/bricolage-800.woff2" as="font" type="font/woff2" crossorigin>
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
<style>{CSS.replace('ROOT/', r)}{TORN}</style>
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
<header class="wrap bar">
  <a class="brand" href="{r or './'}"><img src="{r}assets/icon-512.png" width="40" height="40" alt="">Lord of the Coffees</a>
  <a class="btn btn--card" href="{t['otherHref']}" hreflang="{other}" lang="{other}">{t['other']}</a>
</header>
<div class="wrap hero">
  <div>
    <h1>{t['h1']}</h1>
    <p class="lede">{t['lede']}</p>
    <a class="btn" href="{TESTFLIGHT}">{APPLE}{t['cta']}</a>
    <p class="note">{t['ctaNote']} {t['android']}</p>
  </div>
  <div class="tray" role="group" aria-label="{t['shotsLabel']}">
{shots}
  </div>
</div>
<main id="main">
  <section class="wrap section" aria-labelledby="how">
    <h2 id="how">{t['howH']}</h2>
    <ol class="steps">
{how}
    </ol>
  </section>
  <section class="torn band" aria-labelledby="facts">
    <div class="sheet"><div class="wrap">
      <h2 id="facts">{t['factsH']}</h2>
      <ul class="facts">{facts}</ul>
    </div></div>
  </section>
  <section class="wrap section">
    <div class="jam">
      <div>
        <h2>{t['jamH']}</h2>
        <p>{t['jamP']}</p>
      </div>
      <a class="btn btn--card" href="{JAM}">{t['jamCta']}</a>
    </div>
  </section>
  <section class="torn beta" aria-labelledby="beta">
    <div class="sheet"><div class="wrap">
      <div>
        <h2 id="beta">{t['betaH']}</h2>
        <ol>{steps}</ol>
      </div>
      <a class="btn go" href="{TESTFLIGHT}">{APPLE}{t['cta']}</a>
    </div></div>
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
    <p>© 2026, {t['publisher']}</p>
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
