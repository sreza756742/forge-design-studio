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
        ("services/logo-design.html", "Logo design", "Custom logos with artwork for print and digital use.", "From NZ$450"),
        ("services/branding.html", "Branding", "A visual identity you can use across print, signage and digital.", "From NZ$1,800"),
        ("services/websites.html", "Website design", "Custom websites for service businesses, shops and growing teams.", "From NZ$2,500"),
        ("services/website-plans.html", "Monthly website plans", "Website design, hosting and updates in one monthly plan.", "From NZ$149/mo"),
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
        '            <a href="{P}services.html">View all services {ARROW}</a>\n'
        '            <a href="{P}build.html" data-open-builder>Estimate your project cost {ARROW}</a>\n'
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
    <img class="brand-logo" src="{P}assets/img/forge-lockup-header.svg" alt="Forge Design Studio" height="32">
  </a>
  <nav class="nav-links" id="nav-links" aria-label="Main">
{link("studio.html", "Our studio")}
{submenu(P, active)}
{link("work.html", "Our work")}
{link("contact.html", "Contact")}
      <a href="{P}login.html" class="nav-login">Client login</a>
  </nav>
  <button class="nav-toggle" type="button" aria-label="Menu" aria-expanded="false" aria-controls="nav-links"><span></span><span></span><span></span></button>
  <a class="btn btn-blue nav-cta" href="{P}build.html" data-open-builder>Estimate your project cost <span aria-hidden="true">↗</span></a>
</header>'''

def footer(P):
    return f'''<footer class="foot">
  <div class="wrap foot-inner">
    <div>
      <img class="foot-logo" src="{P}assets/img/forge-emblem-ivory.svg" alt="Forge Design Studio" height="44">
      <p>Forge Design Studio provides logo design, branding and websites for owner-operated businesses across New Zealand.</p>
      <p>172 McLeod Road,<br>Te Atatu South, Auckland 0610<br>
      <a href="mailto:Hello@forgedesign.studio">Hello@forgedesign.studio</a></p>
    </div>
    <nav aria-label="Footer">
      <a href="{P}studio.html">Studio</a>
      <a href="{P}services.html">Services</a>
      <a href="{P}work.html">Portfolio</a>
      <a href="{P}contact.html">Contact</a>
      <a href="{P}build.html">Project estimate</a>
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
<title>{title}</title>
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

def cta_band(P, heading="Tell us what you're building", sub="If you're setting up a new business, updating an existing brand or planning a new website, tell us what you want to get out of the project.", buttons=None):
    if buttons is None:
        buttons = [("Estimate your project cost", "build.html", True, "btn-lime"),
                   ("Contact the studio", "contact.html", False, "btn-line")]
    links = []
    for label, href, is_builder, cls in buttons:
        attr = " data-open-builder" if is_builder else ""
        arrow = ' <span aria-hidden="true">↗</span>' if cls == "btn-lime" else ""
        links.append(f'      <a class="btn {cls}" href="{P}{href}"{attr}>{label}{arrow}</a>')
    return f'''<section class="cta-band">
  <div class="wrap inner">
    <div>
      <h2>{heading}</h2>
      <p class="sub">{sub}</p>
    </div>
    <div class="ctas">
{chr(10).join(links)}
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
    {crumbs("", ("Home", "index.html"), ("Our studio", None))}
    <h1 class="h1">An independent design studio for <em>owner-operated businesses</em></h1>
    <p class="sub">When you run the business, every design decision comes back to something practical. Can people read the name on the van? Does the website explain which jobs you take on? Can your team send out a quote that looks like it came from the same business as your website? Those are the questions we design around.</p>
    <div class="ctas">
      <a class="btn btn-blue" href="services.html">Explore our services <span aria-hidden="true">↗</span></a>
      <a class="btn btn-line" href="contact.html">Contact the studio</a>
    </div>
  </div>
</section>

<section class="sec wrap">
  <div class="split">
    <figure class="reveal"><img src="assets/img/steve-laptop.jpg" alt="Steve at work in the studio"></figure>
    <div>
      <h2 class="h2">Work with the person designing your project</h2>
      <p class="sub">You'll talk directly with your designer about what's working, what needs to change and what your customers need to see. We'll explain the decisions behind the design so you can give specific feedback and make choices that are right for your business.</p>
      <ul class="checklist">
        <li><span><strong>The brief starts with your business.</strong> We'll ask about your customers, your services and the places your design will appear.</span></li>
        <li><span><strong>You'll know what's included.</strong> We'll discuss the scope, feedback rounds and final deliverables before work begins.</span></li>
        <li><span><strong>The design is made to be used.</strong> We consider how it will look on a phone, in print and on the materials you use every day.</span></li>
        <li><span><strong>You can work with us from anywhere in NZ.</strong> We can discuss the brief and review artwork remotely.</span></li>
      </ul>
    </div>
  </div>
</section>

<section class="sec wrap" style="padding-top:0">
  <div class="section-head reveal">
    <h2 class="h2">Inside the studio</h2>
    <p class="sub">A look at the workspace, materials and details behind the design.</p>
  </div>
  <div class="video-wrap reveal">
    <video src="assets/studio.mp4" poster="assets/studio-poster.jpg" controls muted loop playsinline preload="metadata"></video>
    <p class="video-caption">A short look inside the studio.</p>
  </div>
  <div class="photo-grid" style="margin-top:18px">
{gallery_html}
  </div>
</section>

{cta_band("", "Tell us what you're building", "If you're setting up a new business, updating an existing brand or planning a new website, tell us what you want to get out of the project.",
          [("Talk to the studio", "contact.html", False, "btn-lime"),
           ("Estimate your project cost", "build.html", True, "btn-line")])}'''

def build():
    page("", "studio.html", "About Forge Design Studio | Independent NZ Design Studio", "Meet Forge Design Studio, an independent New Zealand studio offering logo design, brand identity and website design for owner-operated businesses nationwide.", "studio.html", STUDIO)

    # ---------- page: services ----------
    SERVICES = f'''<section class="page-hero">
      <div class="wrap">
        {crumbs("", ("Home", "index.html"), ("Services", None))}
        <h1 class="h1">Logo, branding and website design <em>services</em></h1>
        <p class="sub">Get the design your business needs now, with room to build on it later. We work with small and medium-sized businesses across New Zealand, from sole traders launching a new service to established teams updating how they present themselves.</p>
      </div>
    </section>

    <section class="sec wrap">
      <div class="svc-cards">
        <a class="svc-card reveal" href="services/logo-design.html">
          <span class="num">01</span>
          <h3>Logo design</h3>
          <p>Develop a recognisable logo with artwork for print and digital use. Choose a focused design direction or a package with more concepts to explore.</p>
          <span class="go">Compare logo packages →</span>
        </a>
        <a class="svc-card reveal" href="services/branding.html">
          <span class="num">02</span>
          <h3>Branding</h3>
          <p>Create a consistent look across your business. Start with your visual identity, then decide which pieces you need, such as stationery, signage or workwear.</p>
          <span class="go">Explore brand identity design →</span>
        </a>
        <a class="svc-card reveal" href="services/websites.html">
          <span class="num">03</span>
          <h3>Website design</h3>
          <p>Build a mobile-friendly website around the information your visitors need. Choose a one-page site, a full business website or an online store.</p>
          <span class="go">Compare website packages →</span>
        </a>
      </div>
    </section>

    <section class="sec dark-sec" id="plans">
      <div class="wrap">
        <div class="empire">
          <div class="reveal">
            <p class="eyebrow"><i></i>Monthly website plans</p>
            <h2 class="h2">Explore monthly website plans</h2>
            <p class="sub">Monthly plans combine the design and build of your site with ongoing hosting and support. Choose Essentials for a one-page website or Growth if you need separate pages for several services. See the full comparison for the Pro plan, update allowances and pricing.</p>
            <div class="ctas" style="margin-top:26px">
              <a class="btn btn-blue" href="services/website-plans.html">Compare website plans <span aria-hidden="true">↗</span></a>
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
      <div class="section-head"><h2 class="h2">How a design project works</h2></div>
      <div class="process">
        <div class="step"><b>STEP 1</b><h4>Tell us what you need</h4><p>Share what your business does, who it serves and where your current design falls short.</p></div>
        <div class="step"><b>STEP 2</b><h4>Agree on the scope</h4><p>We'll identify what needs to be designed, what you'll receive and which decisions are yours to make.</p></div>
        <div class="step"><b>STEP 3</b><h4>Review the design</h4><p>See the proposed direction in context and use the feedback rounds included in your package to refine it.</p></div>
        <div class="step"><b>STEP 4</b><h4>Get ready to use it</h4><p>We'll prepare the agreed artwork for handover or take your website through the launch steps.</p></div>
      </div>
    </section>

    {cta_band("", "Need help choosing a service?", "Tell us when you're hoping to launch, what you already have and what still needs to be done. We'll help you choose a starting point.",
              [("Discuss your project", "contact.html", False, "btn-lime"),
               ("Compare project costs", "build.html", True, "btn-line")])}'''

    page("", "services.html", "Design Services for NZ Businesses | Forge Design Studio", "Compare logo design, brand identity and custom website services for New Zealand businesses. Explore project packages and monthly website plans.", "services.html", SERVICES)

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
        "stones": ("Stones Sharp", "branding print", "Identity applications across stationery, signage and branded items."),
        "tt": ("Tactical Tradie", "branding print", "Trade branding shown on a vehicle, workwear, business cards and signage."),
        "lp": ("Launchpad", "branding websites", "A visual identity applied to signage, interiors and apparel."),
        "fwm": ("Finance With Me", "branding print", "A finance brand shown across business cards, letterhead, presentation folders and apparel."),
        "cb": ("Custom Build", "branding websites", "A construction identity applied to fleet graphics, site hoarding and business materials."),
        "ig": ("Inst Glass", "branding print", "Brand applications for a glazing business, including vehicle and digital materials."),
        "gs": ("Great Southern Caravans", "branding websites", "Design examples for a caravan business across print, social and online booking materials."),
        "allie": ("Allie", "branding", "Identity applications across apparel, accessories and digital materials."),
        "fiddes": ("Fiddes", "branding print", "Brand identity and print artwork."),
        "geeup": ("Geeup", "branding websites", "Visual identity and digital design examples."),
        "skw": ("SKW", "branding", "Brand identity and artwork applications."),
    }

    sets = case_sets()
    cards = []
    for key, (title, tags, caption) in TITLES.items():
        imgs = sorted(sets.get(key, []))
        if not imgs:
            continue
        hero = next((i for i in imgs if "hero" in i), imgs[0])
        ordered = [hero] + [i for i in imgs if i != hero]
        data_imgs = ",".join(f"assets/img/{i}" for i in ordered)
        cards.append(f'''    <button class="case-card reveal" type="button" data-title="{title}" data-tags="{tags}" data-images="{data_imgs}" aria-label="View project images: {title}">
          <img src="assets/img/{hero}" alt="{title} case study" loading="lazy">
          <span class="case-meta"><b>{title}</b><span>{caption}</span></span>
        </button>''')

    WORK = f'''<section class="page-hero">
      <div class="wrap">
        {crumbs("", ("Home", "index.html"), ("Our work", None))}
        <h1 class="h1">Logo, branding and website design <em>portfolio</em></h1>
        <p class="sub">See how a design carries from one place to another. Browse identity, print and website examples, from business cards and uniforms to vehicle signage and on-screen layouts.</p>
      </div>
    </section>

    <section class="sec wrap">
      <div class="filters" role="group" aria-label="Filter case studies">
        <button class="filter on" type="button" data-filter="all">All projects</button>
        <button class="filter" type="button" data-filter="branding">Branding</button>
        <button class="filter" type="button" data-filter="websites">Websites</button>
        <button class="filter" type="button" data-filter="print">Print</button>
      </div>
      <div class="case-grid">
    {chr(10).join(cards)}
      </div>
    </section>

    {cta_band("", "Have a project like one of these?", "Tell us what caught your eye and where your own design needs to appear. We'll discuss what makes sense for your business.",
              [("Discuss your project", "contact.html", False, "btn-lime"),
               ("Explore design services", "services.html", False, "btn-line")])}

    <div class="lightbox" id="lightbox" hidden>
      <div class="lb-scrim"></div>
      <div class="lb-panel" role="dialog" aria-modal="true" aria-labelledby="lb-title">
        <div class="lb-head">
          <h3 id="lb-title" class="lb-title">Case study</h3>
          <button class="lb-close" type="button" aria-label="Close gallery">✕</button>
        </div>
        <div class="lb-shots"></div>
      </div>
    </div>'''

    page("", "work.html", "Logo, Branding & Website Portfolio | Forge Design Studio", "Browse logo, branding, print and website design examples, from business stationery and vehicle graphics to digital layouts.", "work.html", WORK)

    # ---------- page: contact ----------
    CONTACT = f'''<section class="page-hero">
      <div class="wrap">
        {crumbs("", ("Home", "index.html"), ("Contact", None))}
        <h1 class="h1">Talk to us about your design project</h1>
        <p class="sub">Tell us what your business does, what you need and whether you have a launch date in mind. If you already have a logo or website, include a link so we can see what you're working with.</p>
      </div>
    </section>

    <section class="sec wrap">
      <div class="contact-grid">
        <div>
          <h2 class="h2" style="font-size:clamp(26px,2.6vw,36px);margin-bottom:18px">Send a project enquiry</h2>
          <form class="contact-form" id="contact-form" novalidate>
            <div class="field">
              <label for="c-name">Your name</label>
              <input id="c-name" name="name" type="text" autocomplete="name" aria-describedby="e-name">
              <span class="err" id="e-name"></span>
            </div>
            <div class="field">
              <label for="c-email">Your email address</label>
              <input id="c-email" name="email" type="email" autocomplete="email" aria-describedby="e-email">
              <span class="err" id="e-email"></span>
            </div>
            <div class="field">
              <label for="c-phone">Phone number <span style="text-transform:none;letter-spacing:0">(optional)</span></label>
              <input id="c-phone" name="phone" type="tel" autocomplete="tel" placeholder="e.g. 021 123 4567">
              <span class="err"></span>
            </div>
            <div class="field">
              <label for="c-service">What can we help with?</label>
              <select id="c-service" name="service">
                <option>Logo design</option>
                <option>Branding</option>
                <option>Website design</option>
                <option>Monthly website plan</option>
                <option>I'm still deciding</option>
              </select>
              <span class="err"></span>
            </div>
            <div class="field wide">
              <label for="c-budget">Estimated budget in NZD <span style="text-transform:none;letter-spacing:0">(optional)</span></label>
              <select id="c-budget" name="budget">
                <option>Under $1,000</option>
                <option>$1,000–$3,000</option>
                <option>$3,000–$6,000</option>
                <option>$6,000 or more</option>
                <option>Monthly plan</option>
              </select>
              <span class="err"></span>
            </div>
            <div class="field wide">
              <label for="c-message">Tell us about your project</label>
              <textarea id="c-message" name="message" placeholder="Include what you're planning, when you need it and any links you'd like us to see." aria-describedby="e-message"></textarea>
              <span class="err" id="e-message"></span>
            </div>
            <div class="form-note">Use this preview to check your enquiry. The form saves a copy in this browser. To contact the studio, please email us.</div>
            <div class="field wide">
              <button class="btn btn-blue" type="submit">Check enquiry</button>
            </div>
          </form>
          <div class="form-success" id="form-success" hidden>
            <b class="success-body"></b>
            <div class="ctas"><button class="btn btn-line" type="button" data-reset>Start another enquiry</button></div>
          </div>
        </div>

        <aside class="contact-card">
          <h3>Studio</h3>
          <p>For a project enquiry, email us with your business name, the service you're interested in and a short description of the work.</p>
          <a class="btn btn-blue" href="mailto:Hello@forgedesign.studio">Email Forge Design Studio</a>
          <ul class="contact-list">
            <li><dt>Email</dt><dd><a href="mailto:Hello@forgedesign.studio">Hello@forgedesign.studio</a></dd></li>
            <li><dt>Studio</dt><dd>172 McLeod Road,<br>Te Atatu South, Auckland 0610</dd></li>
          </ul>
          <p>Working with businesses nationwide across New Zealand.</p>
          <div class="hours">
            <span><b>Monday – Friday</b><span>9am – 5pm</span></span>
            <span><b>Saturday</b><span>By appointment</span></span>
            <span><b>Sunday</b><span>Closed</span></span>
          </div>
          <a class="btn btn-line" href="build.html" data-open-builder>Estimate your project cost</a>
        </aside>
      </div>
    </section>

    {cta_band("", "Want a budget estimate first?", "Compare packages and add-ons in the package builder, then bring your estimate to the conversation.",
              [("Estimate your project cost", "build.html", True, "btn-lime")])}'''

    page("", "contact.html", "Contact Forge Design Studio | NZ Design Enquiries", "Contact Forge Design Studio about a logo, brand identity or website project. We work with owner-operated businesses across New Zealand.", "contact.html", CONTACT)

    # ---------- page: build ----------
    BUILD = f'''<section class="page-hero">
      <div class="wrap">
        {crumbs("", ("Home", "index.html"), ("Project estimate", None))}
        <h1 class="h1">Estimate your design project cost</h1>
        <p class="sub">Choose a logo, branding or website package and add the extras you're considering. You'll see an itemised estimate with separate setup, one-off and monthly costs where applicable.</p>
        <div class="ctas">
          <a class="btn btn-blue" href="#builder" data-open-builder>Start my estimate <span aria-hidden="true">↗</span></a>
        </div>
      </div>
    </section>

    <section class="sec wrap">
      <div class="section-head"><h2 class="h2">Build your estimate in four steps</h2></div>
      <div class="process">
        <div class="step"><b>STEP 1</b><h4>Choose a package</h4><p>Start with logo design, branding, a one-off website or a monthly website plan.</p></div>
        <div class="step"><b>STEP 2</b><h4>Add optional extras</h4><p>Select items such as business cards, signage artwork, workwear or hosting.</p></div>
        <div class="step"><b>STEP 3</b><h4>Check the breakdown</h4><p>Review your selections and any recurring charges in NZD.</p></div>
        <div class="step"><b>STEP 4</b><h4>Keep a copy</h4><p>Copy or download your estimate to discuss with the studio.</p></div>
      </div>
      <p class="form-note" style="margin-top:22px">The builder produces a planning estimate. We'll confirm the scope and final quote once we've discussed your project.</p>
    </section>

    {cta_band("", "Prefer to talk through the options?", "Tell us what you need to launch and what can wait. We'll help you prioritise the work so you can budget for it.",
              [("Contact the studio", "contact.html", False, "btn-lime")])}'''

    page("", "build.html", "Logo, Branding & Website Cost Estimator | Forge Design Studio", "Estimate the cost of a logo, branding or website project in NZD. Compare starting packages, optional extras and monthly website costs.", "", BUILD)

    # ---------- page: login ----------
    LOGIN = f'''<section class="page-hero">
      <div class="wrap">
        {crumbs("", ("Home", "index.html"), ("Client login", None))}
        <h1 class="h1">Client login</h1>
        <p class="sub">Need help finding a project file, an invoice or the right contact for a website update? Email the studio with your business name and a brief note about what you need.</p>
        <div class="ctas">
          <a class="btn btn-blue" href="mailto:Hello@forgedesign.studio">Email the studio for client help</a>
        </div>
      </div>
    </section>

    <section class="sec wrap">
      <div class="login-wrap">
        <div class="login-card">
          <h2 style="font-size:22px;letter-spacing:-.02em">Sign in</h2>
          <form id="login-form" novalidate>
            <div class="field" style="margin-bottom:12px">
              <label for="l-email">Email address</label>
              <input id="l-email" type="email" autocomplete="username" placeholder="you@business.co.nz">
              <span class="err"></span>
            </div>
            <div class="field" style="margin-bottom:16px">
              <label for="l-pass">Password</label>
              <input id="l-pass" type="password" autocomplete="current-password" placeholder="••••••••">
              <span class="err"></span>
            </div>
            <button class="btn btn-blue" type="submit" style="width:100%">Check sign-in form</button>
          </form>
          <div class="login-note" id="login-note" hidden></div>
          <p class="form-note">This preview is for checking the form layout. For client access or account help, email the studio.</p>
        </div>
      </div>
    </section>'''

    page("", "login.html", "Client Login & Project Help | Forge Design Studio", "Contact Forge Design Studio for help accessing project files, invoices or website support.", "", LOGIN)

    print("done")


if __name__ == "__main__":
    build()
