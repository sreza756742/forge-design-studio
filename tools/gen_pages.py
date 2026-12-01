"""Generates the inner pages (studio, work, services, service details, contact,
build, login) from shared chrome so the header/footer/nav can never drift.

Run from the rebuild folder:  python tools/gen_pages.py
"""
import os, re, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX = os.path.join(ROOT, "index.html")

# ---------- shared chrome ----------
ICONS = ['<svg class="ic" viewBox="0 0 72 72" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><g class="ci"><path d="M10 58C18 30 30 18 58 12"/><path d="M10 58L26 46M58 12L48 28"/><circle cx="26" cy="46" r="3" fill="currentColor"/><circle cx="48" cy="28" r="3" fill="currentColor"/></g><rect class="sq" x="4" y="52" width="12" height="12" rx="1" fill="var(--card,#F5F5F2)"/><rect class="sq" x="52" y="6" width="12" height="12" rx="1" fill="var(--card,#F5F5F2)"/></svg>', '<svg class="ic" viewBox="0 0 72 72" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><g class="ci"><rect x="6" y="14" width="30" height="50" rx="3"/><path d="M6 46h30M14 54h14"/></g><g class="sq fan"><rect x="30" y="8" width="30" height="50" rx="3" fill="var(--card,#F5F5F2)"/><path d="M30 40h30M38 48h14"/><circle cx="45" cy="24" r="7"/></g></svg>', '<svg class="ic" viewBox="0 0 72 72" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><g class="ci"><rect x="4" y="10" width="64" height="50" rx="4"/><path d="M4 22h64"/><circle cx="12" cy="16" r="1.4" fill="currentColor"/><circle cx="18" cy="16" r="1.4" fill="currentColor"/><path d="M14 32h22M14 40h16M14 50h10"/></g><path class="sq" d="M52 30l3 8 8 3-8 3-3 8-3-8-8-3 8-3z" fill="currentColor"/></svg>', '<svg class="ic" viewBox="0 0 72 72" fill="none" stroke="#586476" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><g class="sq"><path d="M60 30A25 25 0 0 0 14 22"/><path d="M14 10v12h12"/><path d="M12 42a25 25 0 0 0 46 8"/><path d="M58 62V50H46"/></g><g class="ci" stroke="#F5F5F2"><rect x="24" y="26" width="24" height="20" rx="2"/><path d="M24 32h24"/></g></svg>']

ARROW = '<svg class="dd-go" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

def submenu(P, active=""):
    """Services dropdown copied from the reference site: icon, title,
    one-line description and its own price note per entry, plus a footer row."""
    items = [
        ("services/logo-design.html", "Logo design", "Custom logos from a real local designer.", "From $450"),
        ("services/branding.html", "Branding", "Colours, type, stationery and the rules that hold it together.", "Full identity packs"),
        ("services/websites.html", "Websites", "Custom, mobile-first sites built to be found.", "From $2,500"),
        ("services/website-plans.html", "Website plans", "Designed, hosted and kept growing for you.", "From $149/mo"),
    ]
    rows = []
    for n, (href, title, small, em) in enumerate(items):
        rows.append(
            '        <a class="dd-i" href="' + P + href + '" style="--i:' + str(n) + '">' +
            '\n          <span class="dd-ic">' + ICONS[n] + '</span>' +
            '\n          <span class="dd-t"><b>' + title + '</b><small>' + small + '</small><em>' + em + '</em></span>' +
            '\n          ' + ARROW +
            '\n        </a>'
        )
    body = "\n".join(rows)
    arrow = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
    tpl = (
        '      <div class="nav-item has-sub dd">\n'
        '        <a href="{P}services.html">Services</a>\n'
        '        <button class="sub-toggle dd-tg" type="button" aria-expanded="false" aria-controls="services-sub" aria-label="Show services">'
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M6 9l6 6 6-6"/></svg></button>\n'
        '        <div class="nav-sub dd-p" id="services-sub">\n'
        '          <div class="dd-in">\n{ROWS}\n          </div>\n'
        '          <div class="dd-f">\n'
        '            <a href="{P}services.html">All services {ARROW}</a>\n'
        '            <a href="{P}build.html" data-open-builder>Price my package {ARROW}</a>\n'
        '          </div>\n'
        '        </div>\n'
        '      </div>'
    )
    return tpl.replace("{P}", P).replace("{ROWS}", body).replace("{ARROW}", arrow)


def nav(P, active):
    def link(href, label):
        on = ' class="on"' if href == active else ""
        return f'      <a href="{P}{href}"{on}>{label}</a>'
    return f'''<header class="nav">
  <a class="brand" href="{P}index.html" aria-label="Forge Design Studio home">
    <img class="brand-logo" src="{P}assets/img/forge-logo-option-2-white.svg" alt="Forge Design Studio" height="32">
  </a>
  <nav class="nav-links" id="nav-links" aria-label="Main">
{link("studio.html", "Our studio")}
{submenu(P, active)}
{link("work.html", "Our work")}
{link("contact.html", "Contact")}
      <a href="{P}login.html" class="nav-login">Client login</a>
  </nav>
  <button class="nav-toggle" type="button" aria-label="Menu" aria-expanded="false" aria-controls="nav-links"><span></span><span></span><span></span></button>
  <a class="btn btn-blue nav-cta" href="{P}build.html" data-open-builder>Build your package <span aria-hidden="true">↗</span></a>
</header>'''

def footer(P):
    return f'''<footer class="foot">
  <div class="wrap foot-inner">
    <div>
      <img class="foot-logo" src="{P}assets/img/forge-emblem-ivory.svg" alt="Forge Design Studio" height="44">
      <p>172 McLeod Road,<br>Te Atatu South, Auckland 0610<br>
      <a href="mailto:Hello@forgedesign.studio">Hello@forgedesign.studio</a></p>
    </div>
    <nav aria-label="Footer">
      <a href="{P}studio.html">Studio</a>
      <a href="{P}services.html">Services</a>
      <a href="{P}work.html">Work</a>
      <a href="{P}contact.html">Contact</a>
      <a href="{P}build.html">Build a package</a>
    </nav>
    <p class="foot-note">Forge Design Studio · <span data-year></span> · design and build in-house</p>
  </div>
</footer>'''

def builder_block(P):
    src = open(INDEX, encoding="utf-8").read()
    marker = "<!-- ============ PACKAGE BUILDER ============ -->"
    start = src.index(marker) if marker in src else src.index('<div class="builder" id="builder" hidden>')
    end = src.index('<div class="toast"', start)
    block = src[start:end].rstrip()
    # rewrite root-relative asset paths for pages in services/
    if P:
        block = block.replace('src="assets/', f'src="{P}assets/')
    return block + f'''
<div class="toast" id="toast" role="status" aria-live="polite" hidden></div>'''

def head(P, title, desc, extra_css=""):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — Forge Design Studio</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="{P}css/style.css">
<link rel="stylesheet" href="{P}css/pages.css">
{extra_css}<script type="importmap">
{{ "imports": {{ "three": "{P or "./"}vendor/three.module.js" }} }}
</script>
</head>
<body>

<div class="grain" aria-hidden="true"></div>
'''

def page(P, slug, title, desc, active, body, extra_js=""):
    html = head(P, title, desc) + nav(P, active) + f'''
<main>
{body}
</main>

{footer(P)}

{builder_block(P)}

<script type="module" src="{P}js/site.js"></script>
{extra_js}</body>
</html>
'''
    out = os.path.join(ROOT, slug)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(html)
    print("wrote", slug, len(html), "bytes")

def cta_band(P, heading="Got big dreams?", sub="Price your project now, or book a chat with Steve."):
    return f'''<section class="cta-band">
  <div class="wrap inner">
    <div>
      <h2>{heading}</h2>
      <p class="sub">{sub}</p>
    </div>
    <div class="ctas">
      <a class="btn btn-lime" href="{P}build.html" data-open-builder>Build your package <span aria-hidden="true">↗</span></a>
      <a class="btn btn-line" href="{P}contact.html">Talk to Steve</a>
    </div>
  </div>
</section>'''

def crumbs(P, *parts):
    out = []
    for i, (label, href) in enumerate(parts):
        if i:
            out.append("<span>/</span>")
        out.append(f'<a href="{P}{href}">{label}</a>' if href else f'<span>{label}</span>')
    return f'<nav class="crumbs" aria-label="Breadcrumb">{"".join(out)}</nav>'

# ---------- page: studio ----------
studio_gallery = ["studio-cards", "studio-couch", "studio-desk", "studio-dog",
                  "studio-frames", "studio-lounge", "studio-sign", "steve-studio"]
gallery_html = "\n".join(
    f'      <img src="assets/img/{g}.jpg" alt="Inside Forge Design Studio" loading="lazy">' for g in studio_gallery)

STUDIO = f'''<section class="page-hero">
  <div class="wrap">
    {crumbs("", ("Home", "index.html"), ("Studio", None))}
    <h1 class="h1">Real people.<br><em>Serious design.</em></h1>
    <p class="sub">Where every Forge Design Studio logo, brand and website is drawn, built and obsessed over — 172 McLeod Road, Te Atatu South, Auckland.</p>
    <div class="ctas">
      <a class="btn btn-blue" href="build.html" data-open-builder>Build your package <span aria-hidden="true">↗</span></a>
      <a class="btn btn-line" href="contact.html">Book a chat</a>
    </div>
  </div>
</section>

<section class="sec wrap">
  <div class="split">
    <figure class="reveal"><img src="assets/img/steve-laptop.jpg" alt="Steve at work in the studio"></figure>
    <div>
      <p class="eyebrow dark"><i></i>One studio. The whole job.</p>
      <h2 class="h2">No account managers. <em>No handoffs.</em></h2>
      <p class="sub">You deal directly with Steve, the designer doing the work. That means fewer meetings, faster answers, and a brand that looks like the business you actually run.</p>
      <ul class="checklist">
        <li><span><strong>Innovative</strong> — graphic and web design skills for projects big and small.</span></li>
        <li><span><strong>Responsive</strong> — concept to completion, design to print, one pair of hands.</span></li>
        <li><span><strong>Thorough</strong> — files you own outright, in every format you will need.</span></li>
        <li><span><strong>Local</strong> — a real studio in Te Atatu you can walk into.</span></li>
      </ul>
    </div>
  </div>
</section>

<section class="sec wrap" style="padding-top:0">
  <div class="section-head reveal">
    <p class="eyebrow dark"><i></i>Inside the studio</p>
    <h2 class="h2">Life at <em>Forge Design Studio.</em></h2>
  </div>
  <div class="video-wrap reveal">
    <video src="assets/studio.mp4" poster="assets/studio-poster.jpg" controls muted loop playsinline preload="metadata"></video>
    <p class="video-caption">A morning in Te Atatu — 43 seconds, sound off by design.</p>
  </div>
  <div class="photo-grid" style="margin-top:18px">
{gallery_html}
  </div>
</section>

{cta_band("", "Come say hi.", "The coffee is good and the kettle is always on.")}'''

def build():
    page("", "studio.html", "Studio", "The Forge Design Studio in Te Atatu: the people, the space and how the work gets made.", "studio.html", STUDIO)

    # ---------- page: services ----------
    SERVICES = f'''<section class="page-hero">
      <div class="wrap">
        {crumbs("", ("Home", "index.html"), ("Services", None))}
        <h1 class="h1">Everything your<br><em>brand needs.</em></h1>
        <p class="sub">Logos, brands and websites — designed, built and launched by one studio in Te Atatu.</p>
      </div>
    </section>

    <section class="sec wrap">
      <div class="svc-cards">
        <a class="svc-card reveal" href="services/logo-design.html">
          <span class="num">01</span>
          <h3>Logo design</h3>
          <p>Custom logos from a real local designer. Our bread and butter.</p>
          <ul><li>Drawn from scratch, no templates</li><li>Concepts, refinement rounds</li><li>Full artwork file suite</li></ul>
          <span class="go">Explore logo design →</span>
        </a>
        <a class="svc-card reveal" href="services/branding.html">
          <span class="num">02</span>
          <h3>Branding</h3>
          <p>The full identity: colours, type, stationery and the rules that hold it together.</p>
          <ul><li>Logo suite and brand rules</li><li>Business cards and letterhead</li><li>Email signature</li></ul>
          <span class="go">Explore branding →</span>
        </a>
        <a class="svc-card reveal" href="services/websites.html">
          <span class="num">03</span>
          <h3>Websites</h3>
          <p>Custom, mobile-first websites built to be found and to convert.</p>
          <ul><li>Designed before you commit</li><li>Hosting, security, backups</li><li>SEO articles each month</li></ul>
          <span class="go">Explore websites →</span>
        </a>
      </div>
    </section>

    <section class="sec dark-sec" id="plans">
      <div class="wrap">
        <div class="empire">
          <div class="reveal">
            <p class="eyebrow"><i></i>Websites on subscription</p>
            <h2 class="h2">Your web empire, <em>one monthly fee.</em></h2>
            <p class="sub">A custom-designed site for a small upfront cost. Then one monthly fee covers hosting, security, fresh SEO articles and a real person to call.</p>
            <div class="ctas" style="margin-top:26px">
              <a class="btn btn-blue" href="build.html" data-open-builder>Price it in a minute <span aria-hidden="true">↗</span></a>
              <a class="btn btn-line" href="contact.html">Ask a question</a>
            </div>
          </div>
          <div class="plans reveal">
            <article class="plan">
              <h3>Essentials</h3>
              <p class="plan-price">$149<span>/mo</span></p>
              <ul><li>Single-page site</li><li>Content + photography</li><li>Three launch articles</li><li>Hosting + SSL</li><li>Backups</li><li>One update a month</li></ul>
              <a class="btn btn-line plan-btn" href="build.html" data-builder="monthly">Choose Essentials</a>
            </article>
            <article class="plan plan-hi">
              <span class="pkg-badge">Most popular</span>
              <h3>Growth</h3>
              <p class="plan-price">$249<span>/mo</span></p>
              <ul><li>Five-page site</li><li>Two articles a month</li><li>Three updates a month</li><li>Hosting + SSL + backups</li><li>Priority support</li><li>5% off design work</li></ul>
              <a class="btn btn-dark plan-btn" href="build.html" data-builder="growth">Choose Growth</a>
            </article>
          </div>
        </div>
      </div>
    </section>

    <section class="sec wrap">
      <div class="section-head"><p class="eyebrow dark"><i></i>How it runs</p><h2 class="h2">Four steps, <em>no surprises.</em></h2></div>
      <div class="process">
        <div class="step"><b>STEP 1</b><h4>Brief</h4><p>One conversation about the business, the customers and what has to change.</p></div>
        <div class="step"><b>STEP 2</b><h4>Design</h4><p>Concepts drawn from scratch. You see the work before you commit.</p></div>
        <div class="step"><b>STEP 3</b><h4>Refine</h4><p>We refine it together until it is right. Most projects are nailed within three rounds.</p></div>
        <div class="step"><b>STEP 4</b><h4>Launch</h4><p>You get every file you need, and it is 100% yours once paid.</p></div>
      </div>
    </section>

    {cta_band("")}'''

    page("", "services.html", "Services", "Logo design, branding and websites from Forge Design Studio in Te Atatu.", "services.html", SERVICES)

    # ---------- service detail pages ----------
    def service_page(slug, p, name, intro, items, process, faqs, price_from):
        P = p
        body = f'''<section class="page-hero">
      <div class="wrap">
        {crumbs(P, ("Home", "index.html"), ("Services", "services.html"), (name, None))}
        <h1 class="h1">{name}</h1>
        <p class="sub">{intro}</p>
        <div class="ctas">
          <a class="btn btn-blue" href="{P}build.html" data-open-builder>Price it in a minute <span aria-hidden="true">↗</span></a>
          <a class="btn btn-line" href="{P}contact.html">Ask a question</a>
        </div>
      </div>
    </section>

    <section class="sec wrap">
      <div class="split wide-left">
        <div>
          <p class="eyebrow dark"><i></i>What you get</p>
          <h2 class="h2">Everything included, <em>nothing extra.</em></h2>
          <ul class="checklist">
            {"".join(f"<li><span>{i}</span></li>" for i in items)}
          </ul>
        </div>
        <div class="contact-card">
          <h3>Pricing</h3>
          <p class="from-price"><span>from</span> {price_from}</p>
          <p class="sub" style="font-size:14px">Pick a base, add extras and the total updates live. Pay on the spot and save 3%, or take it away as a quote.</p>
          <a class="btn btn-blue" href="{P}build.html" data-open-builder>Open the builder</a>
          <p class="form-note">Demo build — nothing is charged.</p>
        </div>
      </div>
    </section>

    <section class="sec dark-sec">
      <div class="wrap">
        <div class="section-head"><p class="eyebrow"><i></i>The process</p><h2 class="h2">Four steps, <em>no surprises.</em></h2></div>
        <div class="process">
          {"".join(f'<div class="step"><b>STEP {i+1}</b><h4>{t}</h4><p>{d}</p></div>' for i, (t, d) in enumerate(process))}
        </div>
      </div>
    </section>

    <section class="sec wrap">
      <div class="section-head"><p class="eyebrow dark"><i></i>Good questions</p><h2 class="h2">Asked <em>often.</em></h2></div>
      <div class="faq">
        {"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)}
      </div>
    </section>

    {cta_band(P)}'''
        page(P, slug, name, intro[:140], "services.html", body)


    # ---------- page: work ----------
    def case_sets():
        base = os.path.join(ROOT, "assets", "img")
        files = [f for f in os.listdir(base) if f.endswith(".jpg")]
        sets = {}
        for f in files:
            m = re.match(r"^([a-z]+)-", f)
            if not m:
                continue
            key = m.group(1)
            sets.setdefault(key, []).append(f)
        return sets

    TITLES = {
        "stones": ("Stones Sharp", "branding print"),
        "tt": ("Tactical Tradie", "branding print"),
        "lp": ("Launchpad", "branding websites"),
        "fwm": ("Finance With Me", "branding print"),
        "cb": ("Custom Build", "branding websites"),
        "ig": ("Inst Glass", "branding print"),
        "gs": ("Great Southern Caravans", "branding websites"),
        "allie": ("Allie", "branding"),
        "fiddes": ("Fiddes", "branding print"),
        "geeup": ("Geeup", "branding websites"),
        "skw": ("SKW", "branding"),
    }

    sets = case_sets()
    cards = []
    for key, (title, tags) in TITLES.items():
        imgs = sorted(sets.get(key, []))
        if not imgs:
            continue
        hero = next((i for i in imgs if "hero" in i), imgs[0])
        ordered = [hero] + [i for i in imgs if i != hero]
        data_imgs = ",".join(f"assets/img/{i}" for i in ordered)
        cards.append(f'''    <button class="case-card reveal" type="button" data-title="{title}" data-tags="{tags}" data-images="{data_imgs}">
          <img src="assets/img/{hero}" alt="{title} case study" loading="lazy">
          <span class="case-meta"><b>{title}</b><span>{tags.replace(' ', ' · ')}</span></span>
        </button>''')

    WORK = f'''<section class="page-hero">
      <div class="wrap">
        {crumbs("", ("Home", "index.html"), ("Work", None))}
        <h1 class="h1">Brands we've <em>built.</em></h1>
        <p class="sub">Real businesses, real files. Tap any project to see the pieces we made.</p>
      </div>
    </section>

    <section class="sec wrap">
      <div class="filters" role="group" aria-label="Filter case studies">
        <button class="filter on" type="button" data-filter="all">All</button>
        <button class="filter" type="button" data-filter="branding">Branding</button>
        <button class="filter" type="button" data-filter="websites">Websites</button>
        <button class="filter" type="button" data-filter="print">Print</button>
      </div>
      <div class="case-grid">
    {chr(10).join(cards)}
      </div>
    </section>

    {cta_band("", "Your brand next?", "We would love to put your business in this gallery.")}

    <div class="lightbox" id="lightbox" hidden>
      <div class="lb-scrim"></div>
      <div class="lb-panel" role="dialog" aria-modal="true" aria-labelledby="lb-title">
        <div class="lb-head">
          <h3 id="lb-title" class="lb-title">Case study</h3>
          <button class="lb-close" type="button" aria-label="Close">✕</button>
        </div>
        <div class="lb-shots"></div>
      </div>
    </div>'''

    page("", "work.html", "Work", "Case studies from Forge Design Studio: branding, print and websites.", "work.html", WORK)

    # ---------- page: contact ----------
    CONTACT = f'''<section class="page-hero">
      <div class="wrap">
        {crumbs("", ("Home", "index.html"), ("Contact", None))}
        <h1 class="h1">Let's <em>talk.</em></h1>
        <p class="sub">Tell us about the business and what needs fixing. We answer every message, usually the same working day.</p>
      </div>
    </section>

    <section class="sec wrap">
      <div class="contact-grid">
        <div>
          <h2 class="h2" style="font-size:clamp(26px,2.6vw,36px);margin-bottom:18px">Send us a message</h2>
          <form class="contact-form" id="contact-form" novalidate>
            <div class="field">
              <label for="c-name">Name</label>
              <input id="c-name" name="name" type="text" autocomplete="name" placeholder="Steve Smith" aria-describedby="e-name">
              <span class="err" id="e-name"></span>
            </div>
            <div class="field">
              <label for="c-email">Email</label>
              <input id="c-email" name="email" type="email" autocomplete="email" placeholder="steve@business.co.nz" aria-describedby="e-email">
              <span class="err" id="e-email"></span>
            </div>
            <div class="field">
              <label for="c-phone">Phone <span style="text-transform:none;letter-spacing:0">(optional)</span></label>
              <input id="c-phone" name="phone" type="tel" autocomplete="tel" placeholder="0400 000 000">
              <span class="err"></span>
            </div>
            <div class="field">
              <label for="c-service">What do you need?</label>
              <select id="c-service" name="service">
                <option>Logo design</option>
                <option>Branding</option>
                <option>Website</option>
                <option>Monthly website</option>
                <option>Not sure yet</option>
              </select>
              <span class="err"></span>
            </div>
            <div class="field wide">
              <label for="c-budget">Budget <span style="text-transform:none;letter-spacing:0">(optional)</span></label>
              <select id="c-budget" name="budget">
                <option>Under $1,000</option>
                <option>$1,000 – $3,000</option>
                <option>$3,000 – $6,000</option>
                <option>$6,000+</option>
                <option>Monthly plan</option>
              </select>
              <span class="err"></span>
            </div>
            <div class="field wide">
              <label for="c-message">What are we doing?</label>
              <textarea id="c-message" name="message" placeholder="A sentence or two about the business and what needs to change." aria-describedby="e-message"></textarea>
              <span class="err" id="e-message"></span>
            </div>
            <div class="form-note">This rebuild has no server: your message is validated and saved in this browser only. Nothing is emailed.</div>
            <div class="field wide">
              <button class="btn btn-blue" type="submit">Send message <span aria-hidden="true">↗</span></button>
            </div>
          </form>
          <div class="form-success" id="form-success" hidden>
            <b class="success-body"></b>
            <span>Saved locally for this demo. In the real studio this would land in Hello@forgedesign.studio.</span>
            <div class="ctas"><button class="btn btn-line" type="button" data-reset>Send another</button></div>
          </div>
        </div>

        <aside class="contact-card">
          <h3>Studio</h3>
          <ul class="contact-list">
            <li><dt>Email</dt><dd><a href="mailto:Hello@forgedesign.studio">Hello@forgedesign.studio</a></dd></li>
            <li><dt>Studio</dt><dd>172 McLeod Road,<br>Te Atatu South, Auckland 0610</dd></li>
          </ul>
          <div class="hours">
            <span><b>Monday – Friday</b><span>9am – 5pm</span></span>
            <span><b>Saturday</b><span>By appointment</span></span>
            <span><b>Sunday</b><span>Closed</span></span>
          </div>
          <a class="btn btn-line" href="build.html" data-open-builder>Price it yourself instead</a>
        </aside>
      </div>
    </section>

    {cta_band("", "Got big dreams?", "Skip the back and forth — build the package and see the total.")}'''

    page("", "contact.html", "Contact", "Email, phone and studio address for Forge Design Studio in Te Atatu South, Auckland.", "contact.html", CONTACT)

    # ---------- page: build ----------
    BUILD = f'''<section class="page-hero">
      <div class="wrap">
        {crumbs("", ("Home", "index.html"), ("Build your package", None))}
        <h1 class="h1">Price it in a <em>minute.</em></h1>
        <p class="sub">Pick a base package, add what you need and watch the total move. Pay on the spot to save 3%, or copy the quote and think about it.</p>
        <div class="ctas">
          <a class="btn btn-blue" href="#builder" data-open-builder>Open the package builder <span aria-hidden="true">↗</span></a>
          <a class="btn btn-line" href="contact.html">Ask a question</a>
        </div>
      </div>
    </section>

    <section class="sec wrap">
      <div class="process">
        <div class="step"><b>STEP 1</b><h4>Start with a package</h4><p>Logo, branding, a website, or a monthly site from $149 a month.</p></div>
        <div class="step"><b>STEP 2</b><h4>Add what you need</h4><p>Stationery, social, copy, photography, signage, extra pages or articles.</p></div>
        <div class="step"><b>STEP 3</b><h4>See the total</h4><p>One-off and monthly kept apart. 3% off if you pay on the spot.</p></div>
        <div class="step"><b>STEP 4</b><h4>Review</h4><p>Line items, your details, then a receipt you can download or copy as a quote.</p></div>
      </div>
      <p class="form-note" style="margin-top:22px">This rebuild has no payment provider — the builder calculates, quotes and issues a demo receipt on your machine. Nothing is charged.</p>
    </section>

    {cta_band("", "Prefer to talk it through?", "Steve answers every email — Hello@forgedesign.studio.")}'''

    page("", "build.html", "Build your package", "Price a logo, brand or website package in a minute.", "", BUILD)

    # ---------- page: login ----------
    LOGIN = f'''<section class="page-hero">
      <div class="wrap">
        {crumbs("", ("Home", "index.html"), ("Client login", None))}
        <h1 class="h1">Client <em>login.</em></h1>
        <p class="sub">Invoices, files and site updates for current clients.</p>
      </div>
    </section>

    <section class="sec wrap">
      <div class="login-wrap">
        <div class="login-card">
          <h2 style="font-size:22px;letter-spacing:-.02em">Sign in</h2>
          <form id="login-form" novalidate>
            <div class="field" style="margin-bottom:12px">
              <label for="l-email">Email</label>
              <input id="l-email" type="email" autocomplete="username" placeholder="you@business.co.nz">
              <span class="err"></span>
            </div>
            <div class="field" style="margin-bottom:16px">
              <label for="l-pass">Password</label>
              <input id="l-pass" type="password" autocomplete="current-password" placeholder="••••••••">
              <span class="err"></span>
            </div>
            <button class="btn btn-blue" type="submit" style="width:100%">Sign in</button>
          </form>
          <div class="login-note" id="login-note" hidden></div>
          <p class="form-note">No account system exists in this rebuild, so the form validates and then tells you where the real portal lives.</p>
        </div>
      </div>
    </section>'''

    page("", "login.html", "Client login", "Client login for Forge Design Studio.", "", LOGIN)

    print("done")


if __name__ == "__main__":
    build()
