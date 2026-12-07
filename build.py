#!/usr/bin/env python3
"""Bouwt de site uit content.py: /nl/, /en/, /de/ (home en support), de taalkeuze op /, 404, sitemap.

Gebruik: python3 build.py   (daarna bekijken met: python3 -m http.server 8765)
"""
import hashlib
import html
import json
import subprocess
from pathlib import Path
from urllib.parse import quote

from content import APPS, EMAIL, GROUPS, LANG_NAMES, LANGS, SITE, SUPPORT_ROWS, T

ROOT = Path(__file__).parent
SHOTS = ROOT / "assets" / "shots"
esc = html.escape
# Versie van het stijlbestand in de link, zodat browsers na een wijziging niet de oude versie blijven gebruiken.
CSS = "/style.css?v=" + hashlib.md5((ROOT / "style.css").read_bytes()).hexdigest()[:8]

APPLE = '<svg aria-hidden="true"><use href="#apple"/></svg>'
PLAY = '<svg aria-hidden="true"><use href="#play"/></svg>'
SPRITE = """<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="apple" viewBox="0 0 24 24"><path d="M16.4 12.6c0-2.6 2.1-3.8 2.2-3.9-1.2-1.8-3.1-2-3.7-2-1.6-.2-3.1.9-3.9.9-.8 0-2-.9-3.4-.9-1.7 0-3.3 1-4.2 2.6-1.8 3.1-.5 7.8 1.3 10.3.9 1.2 1.9 2.6 3.2 2.6 1.3-.1 1.8-.8 3.3-.8 1.6 0 2 .8 3.4.8 1.4 0 2.3-1.3 3.1-2.5 1-1.4 1.4-2.8 1.4-2.9 0 0-2.7-1-2.7-4.2zM13.9 5c.7-.9 1.2-2 1-3.2-1 0-2.3.7-3 1.6-.7.8-1.2 2-1.1 3.1 1.2.1 2.3-.6 3.1-1.5z"/></symbol>
  <symbol id="play" viewBox="0 0 24 24"><path d="M4 2.6v18.8c0 .4.4.7.8.5l10.6-10.1L4.8 2.1c-.4-.2-.8.1-.8.5zm12.6 7.6L6.6 1.9l11.6 6.7-1.6 1.6zm0 3.6 1.6 1.6-11.6 6.7 10-8.3zm2.9-4.4 2.6 1.5c.6.4.6 1.2 0 1.6l-2.6 1.5-1.9-2.3 1.9-2.3z"/></symbol>
</svg>"""

# Telefoon waarin een app uit een schets wordt opgebouwd (idee-blok). {{title}} = naam van het voorbeeld.
IDEA_SVG = """<svg viewBox="0 0 320 440" aria-hidden="true">
  <g class="bulb"><circle cx="26" cy="132" r="22" class="glow"/><path d="M26 116a11 11 0 0 1 6.5 19.9c-1.4 1-2 2.3-2 3.6v2h-9v-2c0-1.3-.6-2.6-2-3.6A11 11 0 0 1 26 116z"/><path d="M22 146h8M23 150h6"/></g>
  <rect class="phone" x="60" y="20" width="200" height="400" rx="36"/>
  <rect class="speaker" x="136" y="34" width="48" height="8" rx="4"/>
  <text class="app-title" x="84" y="80">{{title}}</text>
  <rect class="blk" style="--d:0s;--c:#F2C14E" x="84" y="96" width="152" height="84" rx="14" pathLength="100"/>
  <rect class="blk" style="--d:.25s;--c:#F29E85" x="84" y="192" width="72" height="72" rx="14" pathLength="100"/>
  <rect class="blk" style="--d:.4s;--c:#9FD8C2" x="164" y="192" width="72" height="72" rx="14" pathLength="100"/>
  <rect class="blk" style="--d:.55s;--c:#F4F1E8" x="84" y="280" width="152" height="12" rx="6" pathLength="100"/>
  <rect class="blk" style="--d:.65s;--c:#C9D6CF" x="84" y="302" width="104" height="12" rx="6" pathLength="100"/>
  <rect class="blk" style="--d:.8s;--c:#F2C14E" x="84" y="352" width="152" height="40" rx="20" pathLength="100"/>
  <g class="badge"><circle cx="262" cy="58" r="24"/><path d="M251 58l7 7 14-15"/></g>
  <g class="spark"><path d="M292 28l3 7 7 3-7 3-3 7-3-7-7-3 7-3z"/><path d="M296 92l2 4 4 2-4 2-2 4-2-4-4-2 4-2z"/><path d="M236 16l2 4 4 2-4 2-2 4-2-4-4-2 4-2z"/></g>
</svg>"""

_sizes = {}


def size(path):
    """Breedte en hoogte van een afbeelding (via sips, alleen op de Mac nodig)."""
    if path not in _sizes:
        out = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(path)],
                             capture_output=True, text=True, check=True).stdout.split()
        _sizes[path] = (int(out[out.index("pixelWidth:") + 1]), int(out[out.index("pixelHeight:") + 1]))
    return _sizes[path]


def head(lang, title, description, path):
    """path: pagina zonder taal, bijv. '' (home) of 'support.html'."""
    alts = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}/{l}/{path}">' for l in LANGS)
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{SITE}/{lang}/{path}">
{alts}
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{SITE}/{lang}/{path}">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/fonts/schibsted-grotesk-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{CSS}">
<!-- Bewust zonder cookies, analyse of externe scripts of lettertypen. -->
</head>"""


def header(lang, path):
    t = T[lang]
    current = ' aria-current="true"'
    switch = "".join(
        f'<a href="/{l}/{path}" hreflang="{l}" lang="{l}" data-lang="{l}"'
        f'{current if l == lang else ""} title="{LANG_NAMES[l]}">{l.upper()}</a>'
        for l in LANGS)
    return f"""<div class="wrap">
  <header class="top">
    <a class="mark" href="/{lang}/">Ed's <span>appFactory</span></a>
    <nav>
      <a class="nav-link" href="/{lang}/#apps">{t['nav_apps']}</a>
      <a class="nav-link" href="/{lang}/#idea">{t['nav_idea']}</a>
      <a class="nav-link" href="/{lang}/support.html">{t['nav_support']}</a>
      <div class="lang" role="group" aria-label="Taal / Language / Sprache">{switch}</div>
    </nav>
  </header>"""


def footer(lang):
    t = T[lang]
    return f"""<footer><div class="wrap">
  <a class="foot-mark" href="/{lang}/">Ed's appFactory</a>
  <a href="/{lang}/#apps">{t['nav_apps']}</a>
  <a href="/{lang}/#idea">{t['nav_idea']}</a>
  <a href="/{lang}/support.html">{t['footer_support']}</a>
  <a href="mailto:{EMAIL}">{EMAIL}</a>
  <span class="copy">© 2026 Ed Lauwerens</span>
</div></footer>
<script>
document.querySelectorAll("[data-lang]").forEach(function (a) {{
  a.addEventListener("click", function () {{ try {{ localStorage.setItem("lang", a.dataset.lang); }} catch (e) {{}} }});
}});
</script>
</body>
</html>
"""


def shot_file(name, lang):
    return name.replace("{lang}", "nl" if lang == "nl" else "en")


WIFI = ('<svg class="mb-sys" viewBox="0 0 20 14" aria-hidden="true"><path d="M10 13.2l2.2-2.6a3.4 3.4 0 0 0-4.4 0z"/>'
        '<path d="M4.6 7.9l1.5 1.8a6 6 0 0 1 7.8 0l1.5-1.8a8.4 8.4 0 0 0-10.8 0z"/>'
        '<path d="M1.4 4.6l1.5 1.8a10.9 10.9 0 0 1 14.2 0l1.5-1.8a13.3 13.3 0 0 0-17.2 0z"/></svg>')
BATTERY = ('<svg class="mb-sys" viewBox="0 0 26 13" aria-hidden="true"><rect x=".7" y=".7" width="21.6" height="11.6" rx="3.2" '
           'fill="none" stroke="currentColor" stroke-opacity=".45" stroke-width="1.2"/><rect x="2.4" y="2.4" width="18.2" height="8.2" rx="1.8"/>'
           '<path d="M23.6 4.4v4.2a2.1 2.1 0 0 0 0-4.2z" fill-opacity=".45"/></svg>')


BOLT = '<svg class="mb-ico purple" viewBox="0 0 12 18" aria-hidden="true"><path d="M7.4 0 0 10.4h5L3.8 18 12 6.9H6.9z"/></svg>'
BATT = ('<svg class="mb-ico" viewBox="0 0 30 15" aria-hidden="true"><rect x="1" y="1" width="24.5" height="13" rx="4" fill="none" '
        'stroke="currentColor" stroke-width="1.6"/><rect x="3.4" y="3.4" width="8.6" height="8.2" rx="2"/><path d="M27.2 5.2v4.6a2.4 2.4 0 0 0 0-4.6z"/></svg>')
DOWN = ('<svg class="mb-ico green" viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="8.6" fill="none" stroke="currentColor" '
        'stroke-width="1.8"/><path d="M10 5.2v8.4M6.4 10.2 10 13.8l3.6-3.6" fill="none" stroke="currentColor" stroke-width="1.9" '
        'stroke-linecap="round" stroke-linejoin="round"/></svg>')

# Waarden in het menubalk-label; de eerste staat er bij het laden, daarna verspringen ze af en toe (zoals echt).
MB_VALUES = {
    "nl": {"kw": ["0,8 kW", "0,9 kW", "1,2 kW", "0,7 kW"], "pct": ["35%", "36%", "37%", "38%"],
           "eur": ["€ 0,42", "€ 0,41", "€ 0,43", "€ 0,42"], "now": ["€ 0,59", "€ 0,57", "€ 0,61", "€ 0,55"], "h": "2u"},
    "en": {"kw": ["0.8 kW", "0.9 kW", "1.2 kW", "0.7 kW"], "pct": ["35%", "36%", "37%", "38%"],
           "eur": ["€0.42", "€0.41", "€0.43", "€0.42"], "now": ["€0.59", "€0.57", "€0.61", "€0.55"], "h": "2h"},
}


def live(cls, values):
    return f'<b class="v {cls}" data-seq="{esc("|".join(values))}">{esc(values[0])}</b>'


def pill(a, lang):
    """Het label van een Mac-app in de menubalk (HTML, zodat de cijfers kunnen verspringen)."""
    kind, t, v = a["menubar"], T[lang], MB_VALUES["nl" if lang == "nl" else "en"]
    icon = f'<img class="mb-appicon" src="/assets/icons/{a["icon"]}" width="256" height="256" alt="">'
    if kind == "meter":
        body = f'{BOLT}{live("purple", v["kw"])}{BATT}{live("white", v["pct"])}{live("gold", v["eur"])}'
    else:
        body = (f'{live("red", v["now"])}{DOWN}<b class="v green">03:00</b>'
                f'{DOWN}<small class="green">{v["h"]}</small><b class="v green">03–05</b>')
    return (f'<span class="mb-pill" role="img" aria-label="{esc(t["menubar_alt"])} {esc(a["name"])}">'
            f'{icon}{body}</span>')


def menubar(a, lang):
    """Een Mac-menubalk bovenin het vlak, met het label van de app en de klok."""
    if not a.get("menubar"):
        return ""
    t = T[lang]
    return (f'<div class="menubar"><span class="mb-app">{esc(a.get("short", a["name"]))}</span>'
            f'<span class="mb-right"><span class="mb-labelwrap">{pill(a, lang)}'
            f'<span class="mb-note">{esc(t["menubar_note"])}</span></span>'
            f'{WIFI}{BATTERY}<span class="mb-clock">{esc(t["clock"])}</span></span></div>')


# Menubalk-cijfers die af en toe verspringen, en een duwtje bij een rij schermen die breder is dan het scherm.
LIVE_JS = """  <script>
  (function () {
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    // Menubalk: af en toe verspringt een waarde, zoals in het echt.
    var vals = [].slice.call(document.querySelectorAll(".mb-pill .v[data-seq]"));
    vals.forEach(function (el) { el._seq = el.dataset.seq.split("|"); el._i = 0; });
    var visible = new Set();
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { e.isIntersecting ? visible.add(e.target) : visible.delete(e.target); });
    });
    vals.forEach(function (el) { io.observe(el); });
    setInterval(function () {
      var list = vals.filter(function (el) { return visible.has(el); });
      if (!list.length) return;
      var el = list[Math.floor(Math.random() * list.length)];
      el._i = (el._i + 1) % el._seq.length;
      el.classList.remove("tick"); void el.offsetWidth; el.classList.add("tick");
      setTimeout(function () { el.textContent = el._seq[el._i]; }, 180);
    }, 2600);
    // Telefoon: een rij schermen die breder is dan het scherm geeft één keer een klein duwtje.
    var reels = [].slice.call(document.querySelectorAll(".reel"));
    var nudge = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        var r = e.target;
        if (!e.isIntersecting || r.scrollWidth - r.clientWidth < 24 || r.scrollLeft > 0) return;
        nudge.unobserve(r);
        setTimeout(function () { r.classList.add("nudge"); }, 300);
      });
    }, { threshold: .6 });
    reels.forEach(function (r) { nudge.observe(r); });
  })();
  </script>"""

def product(key, lang):
    a, t = APPS[key], T[lang]
    shots = []
    for i, s in enumerate(a["shots"], 1):
        f = shot_file(s, lang)
        w, h = size(SHOTS / f)
        shots.append(f'<img src="/assets/shots/{f}" width="{w}" height="{h}" loading="lazy" '
                     f'alt="{esc(t["shots_label"])} {esc(a["name"])} ({i})">')
    facts = "".join(f"<dt>{t[label]}</dt><dd>{esc(value[lang])}</dd>" for label, value in a["facts"])
    btns = []
    for kind, url in a["buttons"]:
        if kind == "play":
            if url:
                btns.append(f'<a class="btn alt" href="{url}">{PLAY}Google Play</a>')
            else:
                btns.append(f'<span class="btn soon">{PLAY}Google Play: {t["soon"].lower()}</span>')
        else:
            label = "App Store" if kind == "appstore" else "Mac App Store"
            if url:
                btns.append(f'<a class="btn" href="{url}">{APPLE}{label}</a>')
            else:
                btns.append(f'<span class="btn soon">{APPLE}{label}: {t["soon"].lower()}</span>')
    links = []
    if a.get("website"):
        links.append(f'<a href="{a["website"]}">{t["website"]}</a>')
    links.append(f'<a href="{a["support"]}">{t["support"]}</a>')
    links.append(f'<a href="{a["privacy"]}">{t["privacy"]}</a>')
    return f"""
      <article class="product {a['kind']}" id="{key}" style="--tint:{a['tint']}">
        <header class="p-head"><img src="/assets/icons/{a['icon']}" width="256" height="256" alt="">
          <div><h3>{esc(a['name'])}</h3><p class="tag">{esc(a['tag'][lang])}</p></div></header>
        <div class="plinth">{menubar(a, lang)}<div class="reel" tabindex="0" role="group" aria-label="{esc(t['shots_label'])} {esc(a['name'])}">{''.join(shots)}</div></div>
        <div class="p-body">
          <p class="desc">{esc(a['desc'][lang])}</p>
          <div class="p-side">
            <dl class="facts">{facts}</dl>
            <div class="btns">{''.join(btns)}</div>
            <p class="aside">{''.join(links)}</p>
          </div>
        </div>
      </article>"""


def showcase(lang):
    """Rechts naast de kop: de echte apps door elkaar, als op een werkbank. Twee telefoons en een Mac-menubalk die leeft."""
    t = T[lang]
    def phone(key, n):
        a = APPS[key]
        f = shot_file(a["shots"][0], lang)
        w, h = size(SHOTS / f)
        return (f'<a class="sc-phone sc-{n}" href="#{key}" style="--tint:{a["tint"]}" tabindex="-1">'
                f'<img src="/assets/shots/{f}" width="{w}" height="{h}" loading="lazy" alt=""></a>')
    return (f'<div class="showcase" aria-hidden="true">{phone("leeflang", 1)}{phone("siporsave", 2)}'
            f'<div class="sc-bar">{pill(APPS["maxi"], lang)}{WIFI}{BATTERY}'
            f'<span class="mb-clock">{esc(t["clock"])}</span></div></div>')


def home(lang):
    t = T[lang]
    shelf, groups = [], []
    i = 0
    for g in GROUPS:
        icons = []
        for key in g["apps"]:
            a = APPS[key]
            icons.append(f'<a href="#{key}" title="{esc(a["name"])}"><img style="--i:{i}" src="/assets/icons/{a["icon"]}" width="256" height="256" alt="">'
                         f'<span class="name">{esc(a.get("short", a["name"]))}</span></a>')
            i += 1
        shelf.append(f'<div class="stand"><div class="label">{g["name"][lang]}</div><div class="icons">{"".join(icons)}</div></div>')
        groups.append(f"""
  <section class="group" id="{g['id']}">
    <div class="group-head"><h2>{g['name'][lang]}</h2><p>{esc(g['intro'][lang])}</p></div>
    <div class="products">{''.join(product(k, lang) for k in g['apps'])}
    </div>
  </section>""")
    steps = "".join(f"<li><b>{esc(a)}</b><span>{esc(b)}</span></li>" for a, b in t["steps"])  # nummers via CSS
    promises = "".join(f"<div><h3>{esc(a)}</h3><p>{esc(b)}</p></div>" for a, b in t["promises"])
    mail = f"mailto:{EMAIL}?subject={quote(t['idea_subject'])}"
    return f"""{head(lang, t['title'], t['description'], '')}
<body>
{SPRITE}
{header(lang, '')}

  <section class="hero" id="apps">
    <h1>{' '.join(f'<span class="line"><span style="--l:{n}">{part}</span></span>' for n, part in enumerate(t['hero_title'].split('<br>')))}</h1>
    <p class="lede">{esc(t['hero_lede'])}</p>
    {showcase(lang)}
    <div class="shelf">{''.join(shelf)}</div>
  </section>
{''.join(groups)}

  <section class="idea" id="idea">
    <div class="idea-text">
      <h2>{esc(t['idea_title'])}</h2>
      <p>{esc(t['idea_p1'])}</p>
      <p>{esc(t['idea_p2'])}</p>
      <a class="btn sun" href="{mail}">{esc(t['idea_cta'])}</a>
    </div>
    <figure class="idea-art" data-examples="{esc(json.dumps(t['idea_examples'], ensure_ascii=False))}">
      {IDEA_SVG.replace('{{title}}', esc(t['idea_examples'][0][1]))}
      <figcaption>{esc(t['idea_examples'][0][0])}</figcaption>
    </figure>
    <ol class="steps">{steps}</ol>
  </section>
  <script>
  (function () {{
    var fig = document.querySelector(".idea-art"); if (!fig) return;
    var svg = fig.querySelector("svg"), title = fig.querySelector(".app-title"), cap = fig.querySelector("figcaption");
    var list = JSON.parse(fig.dataset.examples), i = 0;
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    function run() {{ svg.classList.remove("run"); void svg.getBoundingClientRect(); svg.classList.add("run"); }}
    var started = false;
    new IntersectionObserver(function (e) {{
      if (!e[0].isIntersecting || started) return;
      started = true; run();
      setInterval(function () {{
        i = (i + 1) % list.length; title.textContent = list[i][1]; cap.textContent = list[i][0]; run();
      }}, 5200);
    }}, {{ threshold: .35 }}).observe(fig);
  }})();
  </script>
{LIVE_JS}

  <section class="about" id="about">
    <img src="/assets/ed.jpg" width="441" height="441" alt="Ed Lauwerens">
    <div>
      <h2>{esc(t['about_title'])}</h2>
      <p>{esc(t['about_p1'])}</p>
      <p>{esc(t['about_p2'])}</p>
      <p>{esc(t['about_mail'])} <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
    </div>
  </section>
  <section class="promises">{promises}</section>
</div>

{footer(lang)}"""


def support(lang):
    t = T[lang]
    groups = []
    for g in GROUPS:
        cards = []
        for key, label in SUPPORT_ROWS.get(g["id"], [(k, None) for k in g["apps"]]):
            a = APPS[key]
            links = [f'<a href="{a["support"]}">{t["support"]}</a>', f'<a href="{a["privacy"]}">{t["privacy"]}</a>']
            links += [f'<a href="{url}">{esc(text[lang])}</a>' for text, url in a.get("extra_links", [])]
            cards.append(f"""
      <article class="help-card" id="{key}" style="--card:{a['card']}">
        <img src="/assets/icons/{a['icon']}" width="256" height="256" alt="">
        <h3>{esc(label or a['name'])}</h3>
        <p>{esc(a['tag'][lang])}</p>
        <nav class="help-links" aria-label="{esc(label or a['name'])}">{''.join(links)}</nav>
      </article>""")
        groups.append(f"""
    <section class="help-group">
      <h2>{g['name'][lang]}</h2>
      <div class="help-cards">{''.join(cards)}
      </div>
    </section>""")
    mail = f"mailto:{EMAIL}?subject={quote(t['ask_subject'])}"
    return f"""{head(lang, t['support_title'] + " · Ed's appFactory", t['support_lede'] + ' ' + EMAIL, 'support.html')}
<body>
{header(lang, 'support.html')}
  <main class="page help">
    <div class="help-top">
      <div>
        <h1>{esc(t['support_title'])}</h1>
        <p class="lede">{esc(t['lede_short'])}</p>
      </div>
      <aside class="ask">
        <h2>{esc(t['ask_title'])}</h2>
        <p>{esc(t['ask_text'])}</p>
        <a class="btn" href="{mail}">{esc(t['ask_cta'])}</a>
        <a class="ask-mail" href="mailto:{EMAIL}">{EMAIL}</a>
      </aside>
    </div>
    <div class="help-groups">{''.join(groups)}
    </div>
  </main>
</div>

{footer(lang)}"""


def chooser():
    """/ : stuurt door naar de taal van de browser (of de eerder gekozen taal)."""
    links = " · ".join(f'<a href="/{l}/" hreflang="{l}" lang="{l}">{LANG_NAMES[l]}</a>' for l in LANGS)
    alts = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}/{l}/">' for l in LANGS)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ed's appFactory</title>
<meta name="description" content="{esc(T['en']['description'])}">
{alts}
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta property="og:type" content="website">
<meta property="og:title" content="Ed's appFactory">
<meta property="og:description" content="{esc(T['en']['description'])}">
<meta property="og:url" content="{SITE}/">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<script>
(function () {{
  var langs = {LANGS!r}, pick = null;
  try {{ pick = localStorage.getItem("lang"); }} catch (e) {{}}
  if (langs.indexOf(pick) < 0) {{
    var wanted = navigator.languages || [navigator.language || "en"];
    for (var i = 0; i < wanted.length && !pick; i++) {{
      var l = String(wanted[i]).slice(0, 2).toLowerCase();
      if (langs.indexOf(l) >= 0) pick = l;
    }}
  }}
  location.replace("/" + (pick || "en") + "/" + location.hash);
}})();
</script>
<link rel="stylesheet" href="{CSS}">
</head>
<body><main class="wrap page"><p class="mark">Ed's <span>appFactory</span></p><p>{links}</p></main></body>
</html>
"""


def not_found():
    parts = "".join(f'<div lang="{l}"><h2>{T[l]["nf_title"]}</h2><p>{T[l]["nf_text"]} <a href="/{l}/">{T[l]["nf_home"]}</a></p></div>'
                    for l in LANGS)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>404 · Ed's appFactory</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{CSS}">
</head>
<body><div class="wrap"><header class="top"><a class="mark" href="/">Ed's <span>appFactory</span></a></header>
<main class="page notfound"><h1>404</h1>{parts}</main></div></body>
</html>
"""


def main():
    for lang in LANGS:
        d = ROOT / lang
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(home(lang), encoding="utf-8")
        (d / "support.html").write_text(support(lang), encoding="utf-8")
    (ROOT / "index.html").write_text(chooser(), encoding="utf-8")
    (ROOT / "404.html").write_text(not_found(), encoding="utf-8")
    urls = [f"{SITE}/{l}/{p}" for l in LANGS for p in ("", "support.html")]
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    (ROOT / "CNAME").write_text("edsappfactory.nl\n", encoding="utf-8")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")
    print("Gebouwd:", ", ".join(f"/{l}/" for l in LANGS), "+ / , 404, sitemap")


if __name__ == "__main__":
    main()
