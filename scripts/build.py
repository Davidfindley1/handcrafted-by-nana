#!/usr/bin/env python3
"""Static site builder for Hand-Crafted by Nana. Run from repo root: python3 scripts/build.py
Writes index.html, gallery.html, custom-orders.html, about.html, contact.html, 404.html,
sitemap.xml, robots.txt, site.webmanifest.

SITE_URL: the public URL (no custom domain yet). When a domain is added, change SITE_URL and
BASE_PATH (use "/" for a custom domain), add a CNAME file, rebuild.
"""
import json, html, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE_URL = "https://davidfindley1.github.io/handcrafted-by-nana/"
BASE_PATH = "/handcrafted-by-nana/"          # used only by 404.html (it is served from any URL depth)
NAME = "Hand-Crafted by Nana"
PHONE_DISPLAY = "574.551.5560"
TEL = "tel:+15745515560"
SMS = "sms:+15745515560"
ANA_URL = "https://www.ana-white.com/community-projects/lighted-floating-table-runner-372de3a8"
ANA_QUOTE = "I used 1x pine. Finished with butcher block oil so we could use it as a charcuterie board too! Such an easy build!"
LASTMOD = datetime.date.today().isoformat()
OG = SITE_URL + "assets/og-image.jpg"

man = json.loads((ROOT / "assets/img/manifest.json").read_text())
CATS = man["cats"]
PH = {p["slug"]: p for p in man["photos"]}
e = html.escape

def img(slug, cls="", sizes="(min-width:900px) 33vw, 50vw", full=False, eager=False, alt=None, prefix=""):
    p = PH[slug]
    src = f'{prefix}assets/img/{slug}-{1600 if full else 640}.webp'
    w, h = (p["w"], p["h"]) if full else (p["tw"], p["th"])
    srcset = "" if full else f' srcset="{prefix}assets/img/{slug}-640.webp {p["tw"]}w, {prefix}assets/img/{slug}-1600.webp {p["w"]}w" sizes="{sizes}"'
    load = ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{src}"{srcset} width="{w}" height="{h}" alt="{e(alt or p["caption"])}"{load}>'

def call_buttons(cls="", big=False):
    b = " btn-lg" if big else ""
    return (f'<div class="actions {cls}">'
            f'<a class="btn btn-call{b}" href="{TEL}"><svg aria-hidden="true" viewBox="0 0 24 24"><path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.6a1 1 0 0 1-.25 1z"/></svg>Call Nana Laura <span class="num">{PHONE_DISPLAY}</span></a>'
            f'<a class="btn btn-text{b}" href="{SMS}"><svg aria-hidden="true" viewBox="0 0 24 24"><path d="M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H8l-5 4V6a2 2 0 0 1 1-2z"/></svg>Text Nana Laura</a></div>')

NAV = [("index.html", "Home"), ("gallery.html", "Gallery"), ("custom-orders.html", "Custom Orders"), ("about.html", "About"), ("contact.html", "Contact")]

def schema_business():
    return {
        "@context": "https://schema.org",
        "@type": ["LocalBusiness", "HomeGoodsStore"],
        "@id": SITE_URL + "#business",
        "name": NAME,
        "url": SITE_URL,
        "telephone": "+1-574-551-5560",
        "image": OG,
        "logo": SITE_URL + "assets/logo/nana-icon-512.png",
        "description": "Handmade wood home decor and furniture by Nana Laura: live-edge tables, serving trays, floating shelves, butcher block boards and holiday pieces, plus custom orders and furniture refinishing.",
        "slogan": "Hand Crafted by Nana Laura",
        "sameAs": [ANA_URL],
        "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in
                       ["Custom handmade wood home decor", "Live-edge tables and trays", "Floating shelves", "Furniture refinishing"]],
        "contactPoint": {"@type": "ContactPoint", "contactType": "customer service", "name": "Nana Laura",
                         "telephone": "+1-574-551-5560", "availableLanguage": "English"},
    }

def crumbs(name, url):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE_URL},
        {"@type": "ListItem", "position": 2, "name": name, "item": SITE_URL + url}]}

def ld(obj):
    return '<script type="application/ld+json">\n' + json.dumps(obj, indent=2, ensure_ascii=False) + "\n</script>"

def head(title, desc, url, schemas=(), og_alt="Hand-Crafted by Nana round maker's mark beside a walnut serving tray styled with flowers", noindex=False, prefix=""):
    canon = SITE_URL + url
    t, d = e(title), e(desc)
    robots = '<meta name="robots" content="noindex">' if noindex else '<meta name="robots" content="index, follow, max-image-preview:large">'
    canon_tags = "" if noindex else f'''
  <link rel="canonical" href="{canon}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{NAME}">
  <meta property="og:locale" content="en_US">
  <meta property="og:title" content="{t}">
  <meta property="og:description" content="{d}">
  <meta property="og:url" content="{canon}">
  <meta property="og:image" content="{OG}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{e(og_alt)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{t}">
  <meta name="twitter:description" content="{d}">
  <meta name="twitter:image" content="{OG}">
  <meta name="twitter:image:alt" content="{e(og_alt)}">'''
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="theme-color" content="#3B2416">
  <title>{t}</title>
  <meta name="description" content="{d}">
  {robots}{canon_tags}
  <link rel="icon" href="{prefix}favicon.ico" sizes="any">
  <link rel="icon" href="{prefix}favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="{prefix}apple-touch-icon.png">
  <link rel="manifest" href="{prefix}site.webmanifest">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,500;0,600;0,700;1,500&family=Nunito+Sans:wght@400;600;700&family=Yellowtail&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{prefix}styles.css">
  {chr(10).join(ld(s) for s in schemas)}
</head>
'''

def header(active):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{n}</a>' for h, n in NAV)
    return f'''<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-row">
    <a class="brand" href="index.html" aria-label="Hand-Crafted by Nana, home"><img src="assets/logo/nana-lockup-light.svg" width="156" height="60" alt="Hand-Crafted by Nana"></a>
    <nav id="site-nav" class="site-nav" aria-label="Main">{links}
      <a class="nav-call" href="{TEL}">Call {PHONE_DISPLAY}</a></nav>
    <a class="header-call" href="{TEL}" aria-label="Call Nana Laura {PHONE_DISPLAY}">Call</a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu"><span></span><span></span><span></span></button>
  </div>
</header>
'''

def footer():
    fl = "".join(f'<a href="{h}">{n}</a>' for h, n in NAV)
    return f'''<footer class="site-footer">
  <div class="wrap footer-grid">
    <div class="footer-brand">
      <img src="assets/logo/nana-emblem-light.svg" width="150" height="150" alt="Hand-Crafted by Nana maker's mark" loading="lazy">
      <p class="script-note">Hand Crafted by Nana Laura</p>
    </div>
    <div>
      <h2 class="footer-h">Call or text Nana Laura</h2>
      <p class="footer-phone"><a href="{TEL}">{PHONE_DISPLAY}</a></p>
      {call_buttons("on-dark")}
      <p class="small">Custom orders welcome. Call or text with your idea and size.</p>
    </div>
    <nav aria-label="Footer"><h2 class="footer-h">Explore</h2>{fl}</nav>
  </div>
  <div class="wrap footer-bottom"><p>&copy; 2026 {NAME}. Handmade wood home decor.</p></div>
</footer>
<div class="call-bar" role="navigation" aria-label="Call or text">
  <a class="cb-call" href="{TEL}"><svg aria-hidden="true" viewBox="0 0 24 24"><path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.6a1 1 0 0 1-.25 1z"/></svg>Call Nana Laura</a>
  <a class="cb-text" href="{SMS}"><svg aria-hidden="true" viewBox="0 0 24 24"><path d="M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H8l-5 4V6a2 2 0 0 1 1-2z"/></svg>Text Nana Laura</a>
</div>
<script src="script.js" defer></script>
</body>
</html>
'''

def cta_band(title="Custom orders welcome", text="Have a piece in mind? Call or text Nana Laura with your idea and the size you need. She will confirm the design, the wood and the price before she builds."):
    return f'''<section class="cta-band">
  <div class="wrap narrow center">
    <p class="eyebrow light">Made to order</p>
    <h2>{title}</h2>
    <p>{text}</p>
    {call_buttons("center", big=True)}
  </div>
</section>'''


def ana_link(text="As featured on Ana White"):
    return f'<a class="ana-link" href="{ANA_URL}" target="_blank" rel="noopener noreferrer">{text} <span aria-hidden="true">↗</span></a>'

def featured_badge():
    return (
        '<aside class="feature-bar">'
        f'<div class="wrap">{ana_link()}</div>'
        '</aside>\n'
    )

def runner_feature():
    def lb(slug, extra=""):
        cap = e(PH[slug]["caption"])
        return (
            f'<button type="button" class="js-lightbox {extra}" data-full="assets/img/{slug}-1600.webp" '
            f'data-alt="{cap}" data-caption="{cap}" aria-label="Enlarge photo: {cap}">'
            f'{img(slug, sizes="(min-width:900px) 40vw, 90vw")}</button>'
        )
    quote = e(ANA_QUOTE)
    return f"""<section class="section section-paper" id="table-runner">
  <div class="wrap feature-runner">
    <div class="feature-runner-photos">
      {lb("runner-styled", "feature-main")}
      <div class="feature-thumbs">
        {lb("lighted-centerpiece")}
        {lb("treat-tray")}
      </div>
    </div>
    <div class="feature-runner-copy">
      <p class="eyebrow">As featured on Ana White</p>
      <h2>Lighted floating table runner</h2>
      <p>Nana Laura built this lighted table runner from 1x pine and finished it with butcher block oil, so it can also be used as a charcuterie board.</p>
      <blockquote>
        <p>{quote}</p>
        <footer>&mdash; Nana Laura</footer>
      </blockquote>
      <p>{ana_link("See her project on Ana White")}</p>
      <p class="small">Built from Ana White&rsquo;s free Lighted Floating Table Runner Riser plan.</p>
    </div>
  </div>
</section>"""

def write(name, content):
    (ROOT / name).write_text(content)

# ------------------------------------------------------------------ HOME
FEATURED = ["walnut-tray-ottoman", "end-table-candles", "console-table", "tree-candy-tray", "butcher-block-board", "dining-set-dark"]
TILES = [("trays-boards", "walnut-tray-flowers", "Trays and Boards", "Live-edge walnut trays, butcher block boards"),
         ("tables", "coffee-table", "Tables", "End tables, console, coffee and C-tables"),
         ("shelves-wall", "floating-shelves", "Shelves and Wall", "Floating shelves with black brackets"),
         ("holiday", "runner-styled", "Holiday", "Lighted table runner, candy trays and centerpieces"),
         ("refinishing", "dining-set-dark", "Refinishing", "Oak dining sets brought back in a dark stain"),
         ("garden", "raised-garden-beds", "Garden", "Raised garden beds")]

def home():
    t = "Hand-Crafted by Nana | Handmade Wood Home Decor & Custom Orders"
    d = "Handmade wood home decor and furniture by Nana Laura: live-edge walnut trays and tables, floating shelves, butcher blocks and holiday pieces. Custom orders welcome. Call or text 574.551.5560."
    site = {"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": SITE_URL}
    h = head(t, d, "", [schema_business(), site])
    h += header("index.html")
    h += featured_badge()
    feats = "".join(f'''<a class="card" href="gallery.html#{PH[s]["cat"]}">{img(s)}<span class="card-cap">{e(PH[s]["caption"])}</span></a>''' for s in FEATURED)
    tiles = "".join(f'''<a class="tile" href="gallery.html#{c}">{img(s, sizes="(min-width:900px) 33vw, 50vw")}<span class="tile-label"><strong>{n}</strong><small>{sub}</small></span></a>''' for c, s, n, sub in TILES)
    shop = "".join(f'<figure>{img(s, sizes="(min-width:900px) 30vw, 50vw")}<figcaption>{e(PH[s]["caption"])}</figcaption></figure>' for s in ["shop-walnut-tray", "shop-butcher-block", "shop-glue-up"])
    h += f'''<main id="main">
<section class="hero">
  <div class="hero-media">{img("walnut-tray-flowers", eager=True, full=True, alt="Live-edge walnut serving tray with black handles styled with fresh flowers on a butcher block table")}</div>
  <div class="hero-inner-wrap"><div class="hero-inner">
    <p class="eyebrow light">Handmade wood home decor</p>
    <h1>Hand Crafted by <span class="script">Nana Laura</span></h1>
    <p class="lead">Live-edge tables and trays, floating shelves, butcher blocks and holiday pieces, made by hand and made to order for your home.</p>
    {call_buttons("hero-actions", big=True)}
    <p class="hero-link"><a href="gallery.html">See the gallery &rarr;</a></p>
  </div></div>
</section>

<section class="strip" aria-label="What to expect">
  <ul class="wrap strip-list">
    <li>Built by hand</li><li>Custom sizes and designs</li><li>Every piece carries the maker&rsquo;s burn mark</li>
  </ul>
</section>

<section class="section story">
  <div class="wrap two-col">
    <div>
      <p class="eyebrow">Our story</p>
      <h2>Made one piece at a time</h2>
      <p>Nana Laura builds home decor and furniture by hand: live-edge walnut serving trays, end tables with black steel bases, hairpin-leg console and coffee tables, floating shelves, butcher block boards and wooden Christmas tree candy trays.</p>
      <p>She also brings tired dining sets back to life, and each finished piece is branded with her &ldquo;Hand Crafted by Nana Laura&rdquo; burn mark.</p>
      <p><a class="text-link" href="about.html">Meet Nana Laura &rarr;</a></p>
    </div>
    <div class="story-photo">{img("end-table-chairs", sizes="(min-width:900px) 40vw, 90vw")}</div>
  </div>
</section>
{runner_feature()}
<section class="section">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Featured pieces</p><h2>A few favorites</h2></div>
    <div class="cards">{feats}</div>
    <p class="center more"><a class="btn btn-ghost" href="gallery.html">View the full gallery</a></p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">What Nana makes</p><h2>Browse by piece</h2></div>
    <div class="tiles">{tiles}</div>
  </div>
</section>

<section class="section section-paper">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Made by hand</p><h2>From a board to your home</h2>
    <p class="sub">A few moments from the shop, where each piece takes shape.</p></div>
    <div class="shop-row">{shop}</div>
  </div>
</section>
{cta_band()}
</main>
'''
    h += footer()
    write("index.html", h)

# ------------------------------------------------------------------ GALLERY
def gallery():
    t = "Gallery | Handmade Wood Trays, Tables, Shelves & Refinishing | Hand-Crafted by Nana"
    d = "Browse handmade live-edge walnut trays, end tables, console and coffee tables, floating shelves, butcher blocks, holiday pieces, refinished dining sets and garden beds by Nana Laura."
    sch = [schema_business(), crumbs("Gallery", "gallery.html"),
           {"@context": "https://schema.org", "@type": "ImageGallery", "name": "Hand-Crafted by Nana gallery", "url": SITE_URL + "gallery.html",
            "image": [{"@type": "ImageObject", "contentUrl": SITE_URL + f"assets/img/{p['slug']}-1600.webp", "caption": p["caption"]} for p in man["photos"] if p["cat"] != "shop"]}]
    h = head(t, d, "gallery.html", sch) + header("gallery.html")
    order = ["trays-boards", "tables", "shelves-wall", "holiday", "refinishing", "garden", "shop"]
    chips = "".join(f'<a href="#{c}">{CATS[c]}</a>' for c in order)
    secs = ""
    for c in order:
        items = [p for p in man["photos"] if p["cat"] == c]
        btns = "".join(f'''<button type="button" class="g-item js-lightbox" data-full="assets/img/{p["slug"]}-1600.webp" data-alt="{e(p["caption"])}" data-caption="{e(p["caption"])}" aria-label="Enlarge photo: {e(p["caption"])}"><img src="assets/img/{p["slug"]}-640.webp" width="{p["tw"]}" height="{p["th"]}" alt="{e(p["caption"])}" loading="lazy" decoding="async"></button>''' for p in items)
        intro = {
            "shop": "<p class=\"sub\">Work in progress from the shop. Every piece starts here.</p>",
            "shelves-wall": "<p class=\"sub\">Call or text to ask about more shelf and wall pieces.</p>",
            "holiday": f'<p class="sub">Including Nana Laura&rsquo;s lighted floating table runner, built from 1x pine and finished with butcher block oil so it can also be used as a charcuterie board. {ana_link()}.</p>',
        }.get(c, "")
        secs += f'''<section class="section g-section" id="{c}"><div class="wrap"><h2>{CATS[c]}</h2>{intro}<div class="g-grid">{btns}</div></div></section>\n'''
    h += f'''<main id="main">
<section class="page-hero"><div class="wrap narrow"><p class="eyebrow">Gallery</p><h1>Handmade pieces</h1>
<p class="lead">Tap any photo to see it larger. Like something? Call or text and Nana Laura can make one for you, sized to fit.</p>
{call_buttons()}</div></section>
<nav class="chips" aria-label="Gallery sections"><div class="wrap chips-row">{chips}</div></nav>
{secs}
{cta_band("Want something like this?", "Call or text with your idea and size. Nana Laura confirms the design, wood and price, then builds it.")}
</main>
'''
    write("gallery.html", h + footer())

# ------------------------------------------------------------------ CUSTOM ORDERS
FAQ = [
 ("How do I place a custom order?", "Call or text Nana Laura at 574.551.5560 with your idea and the size you need. A photo of the space or of a piece you like helps. She confirms the design, the wood and the price, then builds it."),
 ("What can Nana Laura make?", "Live-edge walnut serving trays, end tables with black steel bases, hairpin-leg console and coffee tables, C-tables, floating shelves with black brackets, butcher block boards, wooden Christmas tree candy trays, a lighted floating table runner that can also be used as a charcuterie board, raised garden beds and painted cabinets. She also refinishes dining tables and chairs, such as oak to a dark stain."),
 ("Can you build to my size?", "Yes. Custom sizes and designs are welcome. Tell her the size you need when you call or text."),
 ("How much does a piece cost?", "Price depends on the design, size and wood, so there is no set price list. Nana Laura confirms the price with you before she builds anything."),
 ("Is there an online order form?", "Not yet. For now, calling or texting is the way to order. An online request form is planned."),
]

def custom():
    t = "Custom Orders | Made-to-Order Wood Home Decor | Hand-Crafted by Nana"
    d = "How custom orders work: call or text Nana Laura at 574.551.5560 with your idea and size. She confirms the design, wood and price, then builds your piece by hand."
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    h = head(t, d, "custom-orders.html", [schema_business(), crumbs("Custom Orders", "custom-orders.html"), faq]) + header("custom-orders.html")
    faqh = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)
    h += f'''<main id="main">
<section class="page-hero"><div class="wrap narrow"><p class="eyebrow">Custom orders</p><h1>Made for your home</h1>
<p class="lead">Custom orders are welcome. Tell Nana Laura what you have in mind and she will make it by hand.</p>
{call_buttons()}</div></section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">How it works</p><h2>Three simple steps</h2></div>
    <ol class="steps">
      <li><span class="step-n">1</span><h3>Call or text</h3><p>Tell Nana Laura your idea and the size you need. A photo of the space, or of a piece you like, is a great start.</p></li>
      <li><span class="step-n">2</span><h3>She confirms the details</h3><p>Nana Laura confirms the design, the wood and the price with you before anything is built.</p></li>
      <li><span class="step-n">3</span><h3>She builds it by hand</h3><p>Your piece is made in her shop and finished with her &ldquo;Hand Crafted by Nana Laura&rdquo; burn mark.</p></li>
    </ol>
  </div>
</section>

<section class="section section-paper">
  <div class="wrap two-col">
    <div>
      <p class="eyebrow">Ideas to start from</p>
      <h2>What you can ask for</h2>
      <ul class="checks">
        <li>Live-edge walnut serving trays with black handles</li>
        <li>End tables with black steel cube bases</li>
        <li>Console, coffee and C-tables on black steel or hairpin legs</li>
        <li>Floating shelves with black brackets</li>
        <li>Butcher block boards</li>
        <li>Christmas tree candy trays</li>
        <li>A lighted floating table runner, finished so it can also be used as a charcuterie board</li>
        <li>Raised garden beds and painted cabinets</li>
        <li>Dining table and chair refinishing, such as oak to a dark stain</li>
      </ul>
      <p>Don&rsquo;t see it? Ask. Custom sizes and designs are welcome.</p>
    </div>
    <div class="story-photo">{img("coffee-table", sizes="(min-width:900px) 40vw, 90vw")}</div>
  </div>
</section>

<section class="section">
  <div class="wrap idea-card">
    <div class="idea-photo">{img("runner-styled", sizes="(min-width:800px) 40vw, 90vw")}</div>
    <div>
      <p class="eyebrow">An idea to start from</p>
      <h2>Lighted floating table runner</h2>
      <p>A 1x pine runner with a warm glow underneath, finished with butcher block oil so it can also be used as a charcuterie board. Tell Nana Laura the length that fits your table.</p>
      <p>{ana_link("See Nana Laura&rsquo;s project on Ana White")}</p>
      {call_buttons()}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap narrow">
    <div class="section-head"><p class="eyebrow">Ready when you are</p><h2>Start your order</h2></div>
    <div class="order-card">
      <p>The online request form isn&rsquo;t ready yet. For now, call or text with your idea and size.</p>
      {call_buttons("center", big=True)}
      <!--
        ORDER FORM (add later): we do not have a business email yet, so there is no form.
        When D has an email, paste a FormSubmit form here, e.g.:

        <form action="https://formsubmit.co/YOUR-EMAIL-HERE" method="POST">
          <input type="hidden" name="_subject" value="New custom order request">
          <input type="hidden" name="_captcha" value="true">
          <input type="text" name="_honey" style="display:none">
          <label>Name <input name="name" required></label>
          <label>Phone <input name="phone" type="tel" required></label>
          <label>What would you like made? <textarea name="idea" required></textarea></label>
          <label>Size <input name="size"></label>
          <button type="submit">Send request</button>
        </form>

        Replace YOUR-EMAIL-HERE with the real address, confirm it via FormSubmit's activation email,
        then delete the "form isn't ready" sentence above. Do not publish an invented address.
      -->
    </div>
  </div>
</section>

<section class="section section-paper">
  <div class="wrap narrow">
    <div class="section-head"><p class="eyebrow">Questions</p><h2>Custom order FAQ</h2></div>
    <div class="faq">{faqh}</div>
  </div>
</section>
</main>
'''
    write("custom-orders.html", h + footer())

# ------------------------------------------------------------------ ABOUT
def about():
    t = "About Nana Laura | Handmade Wood Home Decor | Hand-Crafted by Nana"
    d = "Meet Nana Laura, the maker behind Hand-Crafted by Nana: handmade wood home decor and furniture, finished with her Hand Crafted by Nana Laura burn mark."
    h = head(t, d, "about.html", [schema_business(), crumbs("About", "about.html")]) + header("about.html") + featured_badge()
    h += f'''<main id="main">
<section class="page-hero"><div class="wrap narrow"><p class="eyebrow">About</p><h1>Meet <span class="script">Nana Laura</span></h1></div></section>
<section class="section">
  <div class="wrap two-col">
    <div class="prose">
      <p class="lead">Nana Laura makes wood home decor and furniture by hand.</p>
      <p>Her pieces include live-edge walnut serving trays, end tables with black steel bases, hairpin-leg console and coffee tables, floating shelves, butcher block boards and wooden Christmas tree candy trays. She also refinishes dining tables and chairs, and builds painted cabinets and raised garden beds.</p>
      <p>Each piece is finished with a burn mark that reads &ldquo;Hand Crafted by Nana Laura,&rdquo; so you know who made it.</p>
      <p>Her lighted floating table runner, built from 1x pine and finished with butcher block oil so it can also be used as a charcuterie board, was {ana_link("featured on Ana White")}.</p>
      <p>Custom orders are welcome. Call or text, tell her what you have in mind, and she will talk through the design, the wood and the price with you before she starts building.</p>
      {call_buttons()}
    </div>
    <div class="story-photo">{img("shop-walnut-tray", sizes="(min-width:900px) 40vw, 90vw")}</div>
  </div>
</section>
<section class="section section-paper">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">In the shop</p><h2>Made by hand</h2></div>
    <div class="shop-row">{"".join(f'<figure>{img(s, sizes="(min-width:900px) 30vw, 50vw")}<figcaption>{e(PH[s]["caption"])}</figcaption></figure>' for s in ["shop-butcher-block", "shop-glue-up", "shop-side-table"])}</div>
  </div>
</section>
{cta_band()}
</main>
'''
    write("about.html", h + footer())

# ------------------------------------------------------------------ CONTACT
def contact():
    t = "Contact Nana Laura | Call or Text 574.551.5560 | Hand-Crafted by Nana"
    d = "Call or text Nana Laura at 574.551.5560 to order a custom handmade wood piece or ask a question. Tap to call or tap to text."
    h = head(t, d, "contact.html", [schema_business(), crumbs("Contact", "contact.html")]) + header("contact.html")
    h += f'''<main id="main">
<section class="page-hero"><div class="wrap narrow"><p class="eyebrow">Contact</p><h1>Call or text Nana Laura</h1>
<p class="lead">The fastest way to reach her is by phone. Call or text and tell her what you&rsquo;d like made.</p></div></section>
<section class="section">
  <div class="wrap narrow">
    <div class="contact-card">
      <p class="contact-phone"><a href="{TEL}">{PHONE_DISPLAY}</a></p>
      {call_buttons("center", big=True)}
      <p class="small center">We don&rsquo;t have an email yet, so calling or texting is the way to reach her.</p>
    </div>
    <h2>What to include in your text</h2>
    <ul class="checks">
      <li>What you would like made, or a photo of something you like</li>
      <li>The size or the space it needs to fit</li>
      <li>Any wood or color ideas (she will confirm wood and price with you)</li>
      <li>Your name and when you are free to talk</li>
    </ul>
    <!--
      CONTACT FORM (add later): FormSubmit form goes here once there is a real email address.
      See the commented example in custom-orders.html. Do not invent an email address.
    -->
    <p class="center more"><a class="btn btn-ghost" href="custom-orders.html">How custom orders work</a></p>
  </div>
</section>
</main>
'''
    write("contact.html", h + footer())

# ------------------------------------------------------------------ 404
def notfound():
    t = "Page not found | Hand-Crafted by Nana"
    d = "That page is not on the Hand-Crafted by Nana site. Go back home or call or text Nana Laura at 574.551.5560."
    h = head(t, d, "404.html", noindex=True, prefix=BASE_PATH)
    h += f'''<body class="page-404">
<main class="not-found">
  <img src="{BASE_PATH}assets/logo/nana-emblem-dark.svg" width="180" height="180" alt="Hand-Crafted by Nana maker's mark">
  <h1>Page not found</h1>
  <p>That page isn&rsquo;t on the Hand-Crafted by Nana site.</p>
  <div class="actions center">
    <a class="btn btn-call" href="{TEL}">Call Nana Laura <span class="num">{PHONE_DISPLAY}</span></a>
    <a class="btn btn-text" href="{SMS}">Text Nana Laura</a>
  </div>
  <p class="actions center"><a class="btn btn-ghost" href="{BASE_PATH}">Back to home</a>
  <a class="btn btn-ghost" href="{BASE_PATH}gallery.html">Gallery</a>
  <a class="btn btn-ghost" href="{BASE_PATH}custom-orders.html">Custom orders</a></p>
</main>
</body>
</html>
'''
    write("404.html", h)

def extras():
    urls = [("", "1.0"), ("gallery.html", "0.9"), ("custom-orders.html", "0.9"), ("about.html", "0.7"), ("contact.html", "0.8")]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u, pr in urls:
        sm += f"  <url>\n    <loc>{SITE_URL}{u}</loc>\n    <lastmod>{LASTMOD}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>{pr}</priority>\n  </url>\n"
    write("sitemap.xml", sm + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}sitemap.xml\n")
    write("site.webmanifest", json.dumps({"name": NAME, "short_name": "Nana", "start_url": "./", "display": "browser",
        "background_color": "#F7F0E4", "theme_color": "#3B2416",
        "icons": [{"src": "assets/logo/nana-icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "assets/logo/nana-icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=2) + "\n")

if __name__ == "__main__":
    home(); gallery(); custom(); about(); contact(); notfound(); extras()
    print("built")
