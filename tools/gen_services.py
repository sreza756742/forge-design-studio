"""Generates the four service pages with the reference site's own copy, tiers and
figures. Run after gen_pages.py (it reuses that module's chrome helpers)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_pages as G          # noqa: E402  (import runs the main page build once)

ROOT = G.ROOT

# ---------------------------------------------------------------- components
def tier(name, price, per, feats, choose, badge=None, hi=False):
    cls = "tier hi" if hi else "tier"
    b = f'<span class="pkg-badge">{badge}</span>' if badge else ""
    per_html = f'<span class="per">{per}</span>' if per else ""
    li = "".join(f"<li>{f}</li>" for f in feats)
    return f'''      <article class="{cls}">
        {b}
        <h3>{name}</h3>
        <p class="tier-price">{price}{per_html}</p>
        <ul class="tier-feats">{li}</ul>
        <a class="btn {'btn-dark' if hi else 'btn-line'} tier-btn" href="../build.html" data-builder="{choose}">{choose_label(choose)}</a>
      </article>'''

def choose_label(_):
    return "Choose"   # replaced per-call by the caller via tier_choose below

def tier2(name, price, per, feats, label, base, badge=None, hi=False):
    cls = "tier hi" if hi else "tier"
    b = f'<span class="pkg-badge">{badge}</span>' if badge else ""
    per_html = f'<span class="per">{per}</span>' if per else ""
    li = "".join(f"<li>{f}</li>" for f in feats)
    return f'''      <article class="{cls}">
        {b}
        <h3>{name}</h3>
        <p class="tier-price">{price}{per_html}</p>
        <ul class="tier-feats">{li}</ul>
        <a class="btn {'btn-dark' if hi else 'btn-line'} tier-btn" href="../build.html" data-builder="{base}">{label}</a>
      </article>'''

def addons(rows):
    out = []
    for name, desc, price in rows:
        out.append(f'''        <div class="addon">
          <div><b>{name}</b><span>{desc}</span></div>
          <p>{price}</p>
        </div>''')
    return "\n".join(out)

def checklist(items):
    return "".join(f"<li><span>{i}</span></li>" for i in items)

def process(steps):
    return "".join(f'<div class="step"><b>STEP {i+1}</b><h4>{t}</h4><p>{d}</p></div>'
                   for i, (t, d) in enumerate(steps))

def faq(items):
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)

def values(items):
    return "".join(f'<div class="value"><span class="num">{i+1:02d}</span><h3>{t}</h3>'
                   f'<p>{p}</p></div>' for i, (t, p) in enumerate(items))

def closing(heading, sub, buttons):
    """Closing band in the site's existing cta-band markup, with page-specific buttons."""
    btns = "".join(f'<a class="btn {cls}" href="{href}"{attrs}>{label}</a>'
                   for label, cls, href, attrs in buttons)
    return f'''<section class="cta-band">
  <div class="wrap inner">
    <div>
      <h2>{heading}</h2>
      <p class="sub">{sub}</p>
    </div>
    <div class="ctas">{btns}</div>
  </div>
</section>'''

def gallery(prefixes, alt):
    """Pick a real file per project: the -hero shot if one exists, else the first."""
    base = os.path.join(ROOT, "assets", "img")
    files = os.listdir(base)
    out = []
    for pre in prefixes:
        cands = sorted(f for f in files if f.startswith(pre + "-") and f.endswith(".jpg"))
        hero = f"{pre}-hero.jpg"
        pick = hero if hero in files else (cands[0] if cands else None)
        if pick:
            out.append(f'<img src="../assets/img/{pick}" alt="{alt}" loading="lazy">')
    return "\n".join(out)

# ---------------------------------------------------------------- logo design
LOGO = f'''<section class="page-hero">
  <div class="wrap">
    {G.crumbs("../", ("Home", "index.html"), ("Services", "services.html"), ("Logo design", None))}
    <h1 class="h1">Custom logo design for NZ businesses</h1>
    <p class="sub">A logo might first be seen on a Google listing, a product label or a van driving past. It needs to be easy to recognise in any of those places. We design logos for trades, shops, service businesses and entrepreneurs across New Zealand, starting with where and how you'll use yours.</p>
    <div class="price-line"><span>From</span> NZ$450</div>
    <div class="ctas">
      <a class="btn btn-blue" href="../build.html" data-open-builder>Compare logo packages <span aria-hidden="true">↗</span></a>
      <a class="btn btn-line" href="../contact.html">Ask about logo design</a>
    </div>
  </div>
</section>

<section class="sec wrap">
  <div class="section-head reveal">
    <p class="eyebrow dark"><i></i>Logo packages</p>
    <h2 class="h2">Compare logo design packages</h2>
    <p class="sub">Every package is drawn from scratch. No templates, no off-the-shelf thinking, and you own the finished design outright.</p>
  </div>
  <div class="tier-grid">
{tier2("Logo Essentials", "NZ$450", "", ["One custom logo concept", "One feedback round", "Final artwork for print and digital use"], "Choose Logo Essentials", "one-shot")}
{tier2("Logo Concepts", "NZ$900", "", ["Three initial logo concepts", "Three feedback rounds", "Final artwork for print and digital use"], "Choose Logo Concepts", "logo-pack", hi=True)}
{tier2("Business Branding Bundle", "NZ$1,800", "", ["Everything in Logo Concepts", "Business card design", "500 printed cards", "Letterhead", "Email signature"], "Choose Business Branding Bundle", "business-bundle")}
  </div>
  <p class="after-note">Need cards, signage or apparel too? Add them in the <a href="../build.html" data-open-builder>package builder</a>. See our <a href="../contact.html">terms and pricing</a>.</p>
</section>

<section class="sec dark-sec">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow"><i></i>Add-ons</p>
      <h2 class="h2">Add the pieces you'll use from day one</h2>
      <p class="sub">If you need printed cards, ute signage or branded workwear, plan those alongside the logo. Seeing the design in context early helps you choose a version that works in all the right places.</p>
    </div>
    <div class="addons">
{addons([("Business cards", "Design, printing and delivery of 500 cards.", "NZ$400"),
         ("Vehicle signage artwork", "Artwork for decals, wraps or signwriting.", "NZ$800"),
         ("Workwear artwork", "Design for uniforms, hi-vis, shirts or caps.", "NZ$400"),
         ("Website hosting", "Annual website hosting.", "NZ$300 per year"),
         ("Domain name", "Annual domain registration.", "NZ$50 per year"),
         ("Business email", "Email on your own domain.", "NZ$150 per year")])}
    </div>
    <p class="after-note"><a href="../build.html" data-open-builder>Estimate your logo and add-ons →</a></p>
  </div>
</section>

<section class="sec wrap">
  <div class="split">
    <div>
      <p class="eyebrow dark"><i></i>Logo files</p>
      <h2 class="h2">Logo files ready for print and digital use</h2>
      <p class="sub">Your final artwork includes versions for colour, single-colour and light or dark backgrounds. Use the print artwork for jobs such as signage and stationery, and the digital files for your website, social profiles and smaller on-screen placements.</p>
      <ul class="checklist">{checklist(["Colour versions", "Single-colour versions", "Versions for light and dark backgrounds", "Print artwork for signage and stationery", "Digital files for your website and social profiles"])}</ul>
    </div>
    <div>
      <p class="eyebrow dark"><i></i>How we design your logo</p>
      <div class="process process-2">
{process([("Understand the business", "We discuss your name, what you offer, who you want to reach and where the logo will appear."),
          ("Present the concepts", "We show the design directions included in your package and explain the thinking behind each one."),
          ("Refine the direction", "Use your feedback rounds to refine the agreed concept."),
          ("Prepare the artwork", "Receive the final files for the print and digital uses agreed in your brief.")])}
      </div>
    </div>
  </div>
</section>

<section class="sec wrap" style="padding-top:0">
  <div class="head row">
    <div><p class="eyebrow dark"><i></i>Recent logos</p><h2 class="h2">Logo design examples</h2></div>
    <a class="all-link" href="../work.html">All work →</a>
  </div>
  <p class="sub" style="margin-bottom:20px">Browse the gallery to see how different logo styles work at small sizes, in a single colour and across business materials. Select an example to view it in more detail.</p>
  <div class="gal">{gallery(["stones","tt","lp","fwm","cb","gs"], "Logo and brand work by Forge Design Studio")}</div>
</section>

<section class="sec dark-sec">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow"><i></i>Why Forge Design Studio?</p><h2 class="h2">Monster by name, <em>not by nature.</em></h2></div>
    <div class="values">
{values([("Logo specialists", "There are lots of so called 'logo design' services out there, even DIY options that claim to be cheap, but you wouldn't try to service your own car. We are logo professionals, we know what works and deliver superior logos that are an investment for future success."),
         ("Value packages", "We understand that starting out is a pretty daunting process, there is lots of risk and certainly lots of costs. At Forge Design Studio we try to take a bit of that stress away, offering tailored branding packages for all types of businesses and budgets."),
         ("Files & ownership", "You may be wondering, what exactly comes with a logo package? We make sure you have everything you need to make your shiny new logo work hard for you, including all of the high-resolution artwork files."),
         ("Big picture", "With every logo we design, and we've designed thousands, Forge Design Studio ensures your awesome logo will work across all types of marketing. Our files are always the highest possible resolution, designed to sit perfectly on white, dark or transparent backgrounds.")])}
    </div>
  </div>
</section>

<section class="sec wrap">
  <div class="section-head"><p class="eyebrow dark"><i></i>Good questions</p><h2 class="h2">Logo design FAQs</h2></div>
  <div class="faq">
{faq([("Can you refresh my existing logo?", "Yes. Share your current artwork and tell us what still feels right and where it's causing problems. We'll discuss whether a refresh or a new design makes more sense."),
      ("How many revisions are included?", "Logo Essentials includes one feedback round. Logo Concepts and the Business Branding Bundle include three. If you need further work, we'll discuss the scope and cost with you first."),
      ("What if the first concepts don't feel right?", "Tell us what's missing or where the direction feels off. We'll revisit the brief with you and agree on how to use the feedback rounds in your package."),
      ("What files will I receive?", "You'll receive a print-ready artwork set and digital logo versions. Let us know if your printer, signwriter or embroidery supplier has specific file requirements."),
      ("Who can use the final artwork?", "The project agreement sets out what transfers at handover. If your design uses licensed elements, we'll explain any conditions that apply.")])}
  </div>
</section>

{closing("Let's design your business logo", "Tell us where customers will see it first and what it needs to communicate.",
         [("Discuss your logo", "btn-lime", "../contact.html", ""),
          ("Compare logo packages", "btn-line", "../build.html", " data-open-builder")])}'''

# ---------------------------------------------------------------- branding
BRANDING = f'''<section class="page-hero">
  <div class="wrap">
    {G.crumbs("../", ("Home", "index.html"), ("Services", "services.html"), ("Branding", None))}
    <h1 class="h1">Brand identity design for New Zealand businesses</h1>
    <p class="sub">Customers might see your name on a vehicle, visit your website later and then receive an email from you. A clear visual identity helps them recognise the same business each time. We bring those pieces together with design choices you can use consistently as your business grows.</p>
    <div class="price-line"><span>From</span> NZ$1,800</div>
    <div class="ctas">
      <a class="btn btn-blue" href="../contact.html">Discuss your brand</a>
      <a class="btn btn-line" href="../build.html" data-builder="business-bundle">View the branding bundle</a>
    </div>
  </div>
</section>

<section class="sec wrap">
  <div class="section-head reveal">
    <p class="eyebrow dark"><i></i>Start here</p>
    <h2 class="h2">Start with the materials you need to trade</h2>
    <p class="sub">The Business Branding Bundle brings together a custom logo and the essentials for quoting jobs, meeting customers and following up. It's a practical starting point for a new business or an established team ready to update its look.</p>
  </div>
  <div class="split wide-left">
    <div class="tier-grid one">
{tier2("Business Branding Bundle", "NZ$1,800", "", ["Three initial logo concepts", "Three feedback rounds", "Final logo artwork", "Business card design", "500 printed cards", "Letterhead", "Email signature"], "Estimate my branding package", "business-bundle", hi=True)}
    </div>
    <div>
      <p class="eyebrow dark"><i></i>Featured add-ons</p>
      <p class="sub" style="margin-bottom:14px">Add any of these to your bundle when you price it up.</p>
      <div class="addons compact">
{addons([("Business cards", "Design, printing and delivery of 500 cards.", "NZ$400"),
         ("Vehicle signage artwork", "Artwork for decals, wraps or signwriting.", "NZ$800"),
         ("Workwear artwork", "Design for uniforms, hi-vis, shirts or caps.", "NZ$400"),
         ("Business email", "Email on your own domain.", "NZ$150 per year")])}
      </div>
      <a class="btn btn-blue" style="margin-top:18px" href="../build.html" data-open-builder>Build my bundle <span aria-hidden="true">↗</span></a>
      <p class="after-note">See our <a href="../contact.html">terms and pricing</a>.</p>
    </div>
  </div>
</section>

<section class="sec dark-sec">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow"><i></i>Beyond the logo</p><h2 class="h2">Extend the identity where customers see it</h2></div>
    <div class="values">
{values([("Marketing design", "Create social graphics, ads, flyers or brochures that look like they belong to the same business."),
         ("Print design", "Prepare artwork for items such as brochures, folders, product inserts and promotional materials."),
         ("Shopfront and vehicle signage", "Plan designs that read clearly on a window, ute, van or trailer."),
         ("Workwear and apparel", "Adapt your logo for the size and placement needed on uniforms, hi-vis, caps and shirts."),
         ("Business stationery", "Carry the same visual identity through business cards, letterhead and email signatures."),
         ("Website and business email", "Take your new look online with a website and an email address on your own domain.")])}
    </div>
  </div>
</section>

{closing("Ready to update how your business looks?", "Show us what you're using now and tell us where it needs to work better. We'll help you identify which brand materials to tackle first.",
         [("Talk about your brand", "btn-lime", "../contact.html", ""),
          ("Estimate your project cost", "btn-line", "../build.html", " data-open-builder")])}'''

# ---------------------------------------------------------------- websites
WEBSITES = f'''<section class="page-hero">
  <div class="wrap">
    {G.crumbs("../", ("Home", "index.html"), ("Services", "services.html"), ("Websites", None))}
    <h1 class="h1">Custom website design for NZ small businesses</h1>
    <p class="sub">Make it easy for customers to decide whether you're the right business to call, visit or buy from. We design websites around the questions people bring with them, from the areas you cover and the jobs you take on to what they need to know before placing an order.</p>
    <div class="price-line"><span>From</span> NZ$2,500</div>
    <div class="ctas">
      <a class="btn btn-blue" href="../build.html" data-open-builder>Compare website packages <span aria-hidden="true">↗</span></a>
      <a class="btn btn-line" href="../contact.html">Discuss your website</a>
    </div>
  </div>
</section>

<section class="sec wrap">
  <div class="split wide-left">
    <div>
      <p class="eyebrow dark"><i></i>Plan the pages</p>
      <h2 class="h2">Give each page a job to do</h2>
      <p class="sub">A one-page site can be enough if you offer a focused service. If you handle several types of work, dedicated pages give you room to explain each one and make it easier for visitors to find the right information.</p>
      <p class="sub">We'll plan the site around what people need to know and what you want them to do next.</p>
    </div>
    <figure><img src="../assets/img/gs-coast.jpg" alt="Website design by Forge Design Studio"></figure>
  </div>
</section>

<section class="sec wrap" style="padding-top:0">
  <div class="section-head">
    <p class="eyebrow dark"><i></i>One-off websites</p>
    <h2 class="h2">Compare one-off website packages</h2>
    <p class="sub">A custom website you own outright. We design it, build it and hand you the keys.</p>
  </div>
  <div class="tier-grid">
{tier2("One-Page Website", "NZ$2,500", "", ["Custom single-page WordPress site", "Mobile-friendly layout", "Written content and imagery"], "Choose One-Page Website", "super-single")}
{tier2("Business Website", "NZ$4,500", "", ["Custom WordPress site, up to 10 pages", "Written content and imagery", "SEO foundations", "Google Analytics setup"], "Choose Business Website", "mega-multi", hi=True)}
{tier2("Online Store", "NZ$6,000", "", ["Custom WordPress ecommerce website", "Up to 15 pages", "Product catalogue and checkout", "SEO foundations", "Google Analytics setup"], "Choose Online Store", "ecomm-monsta")}
  </div>
  <p class="after-note">Separate hosting starts at NZ$300 per year. Hosting is included with our monthly website plans. See our <a href="../contact.html">terms and pricing</a>.</p>
</section>

<section class="sec dark-sec" id="plans">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow"><i></i>Website plans</p><h2 class="h2">Prefer a monthly website plan?</h2>
      <p class="sub">Choose Essentials for one page, Growth for five pages or Pro for ten. All plans include hosting and a set number of updates. Compare the plans for pricing, the minimum term and what's included at each level.</p></div>
    <div class="plans three">
      <article class="plan"><h3>Essentials</h3><p class="plan-price">NZ$149<span>/mo</span></p>
        <ul><li>A one-page website with written content and stock imagery</li><li>Three articles at launch, then one article and one website update per month</li><li>Email support</li></ul>
        <a class="btn btn-line plan-btn" href="../build.html" data-builder="essentials">Choose Essentials</a></article>
      <article class="plan plan-hi"><span class="pkg-badge">Most popular</span><h3>Growth</h3><p class="plan-price">NZ$249<span>/mo</span></p>
        <ul><li>A five-page website with written content and stock imagery</li><li>Five articles at launch, then two articles and three website updates per month</li><li>Email support and 5% off design work</li></ul>
        <a class="btn btn-dark plan-btn" href="../build.html" data-builder="growth">Choose Growth</a></article>
      <article class="plan"><h3>Pro</h3><p class="plan-price">NZ$599<span>/mo</span></p>
        <ul><li>A ten-page website with written content and stock imagery</li><li>A new page every quarter and five website updates per month</li><li>Priority phone support and 10% off design work</li></ul>
        <a class="btn btn-line plan-btn" href="../build.html" data-builder="pro">Choose Pro</a></article>
    </div>
    <div class="ctas" style="margin-top:24px"><a class="btn btn-line" href="website-plans.html">Compare monthly website plans</a></div>
    <p class="after-note">All plans are a 12-month minimum term. After that, cancel any time from your client dashboard. <a href="../contact.html">See the terms.</a></p>
    <p class="after-note">At sign-up you pay the NZ$900 setup fee plus your first month.</p>
  </div>
</section>

<section class="sec wrap">
  <div class="split">
    <div>
      <p class="eyebrow dark"><i></i>What goes into it</p>
      <h2 class="h2">What goes into your website</h2>
      <ul class="checklist">{checklist(["Mobile-friendly design — Give customers a clear route to your services and contact details on a phone.", "Clear navigation — Organise pages around the information people are looking for.", "SEO foundations — Give each key page a clear topic, a descriptive title and headings that reflect its content.", "Contact and location details — Help visitors enquire, call or find you with the appropriate links, forms or maps.", "Editing access — Update everyday content such as service descriptions, photos and opening hours where supported by your build.", "Domain and hosting options — Discuss what you already have and what needs to be set up before launch."])}</ul>
    </div>
    <div>
      <p class="eyebrow dark"><i></i>From the brief to launch</p>
      <div class="process process-2">
{process([("Plan the site", "Agree on your audience, page list and primary action, such as requesting a quote or placing an order."),
          ("Design the pages", "Review the layout and see how the site presents your business on desktop and mobile."),
          ("Build and review", "Add the agreed content and check how the pages, forms or checkout work together."),
          ("Prepare for launch", "Confirm your domain, hosting, access and handover details.")])}
      </div>
    </div>
  </div>
</section>

<section class="sec wrap" style="padding-top:0">
  <div class="head row">
    <div><p class="eyebrow dark"><i></i>Recent websites</p><h2 class="h2">Website design examples</h2></div>
    <a class="all-link" href="../work.html">All work →</a>
  </div>
  <p class="sub" style="margin-bottom:20px">Browse examples of service websites, business sites and online shop layouts. Select an example to view it in more detail.</p>
  <div class="gal">{gallery(["gs","lp","cb","fwm","geeup","ig"], "Website built by Forge Design Studio")}</div>
  <div class="tagrow"><span>WordPress</span><span>Google</span><span>PayPal</span><span>Mailchimp</span><span>WooCommerce</span><span>Facebook</span><span>Shopify</span><span>Instagram</span><span>Stripe</span><span>OpenAI</span><span>Claude</span><span>Android</span><span>Apple</span><span>Adobe</span></div>
</section>

<section class="sec dark-sec">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow"><i></i>Why a Forge Design Studio website?</p><h2 class="h2">Make an impact <em>that clicks.</em></h2></div>
    <div class="values">
{values([("Custom design", "Every one of our clients are different. Different audiences, different stories, different goals. So we make sure our websites are different too, specifically designed to fit perfectly."),
         ("Easy to edit", "Not everyone is a master of technology, and with a Forge Design Studio website you don't need to be. All of our sites are built with a high quality content editor so you never have to see a line of code."),
         ("eCommerce", "Don't just kick goals, smash them with an awesome eCommerce website. Whether it's a small from-home venture or a large store with thousands of products, we've got you covered."),
         ("Domain &amp; hosting", "Getting started online requires two key elements: your domain name and your hosting (the server that runs the site). We can set these up for you using quality New Zealand based services.")])}
    </div>
  </div>
</section>

<section class="sec wrap">
  <div class="section-head"><p class="eyebrow dark"><i></i>Good questions</p><h2 class="h2">Website design FAQs</h2></div>
  <div class="faq">
{faq([("Which website package suits a tradie or service business?", "A one-page site can work if you have one main offer and a clear service area. A larger site gives you room for dedicated service pages, project photos and answers to common customer questions."),
      ("Should I choose a one-off build or a monthly plan?", "Choose a one-off build if you prefer a separate build cost and want to arrange ongoing support yourself. A monthly plan combines the site build with ongoing hosting and an update allowance."),
      ("Can I use my existing domain?", "Tell us where your domain is registered and whether you use it for business email. We'll discuss what's needed to connect the new site and keep the services you rely on working."),
      ("Can you build an online store?", "Yes. We'll discuss your catalogue, payments, shipping and how you plan to manage orders before agreeing on the scope.")])}
  </div>
</section>

{closing("What should your new website help customers do?", "Tell us about your services, your current website if you have one, and what you'd like visitors to do next.",
         [("Discuss your website", "btn-lime", "../contact.html", ""),
          ("Estimate your website cost", "btn-line", "../build.html", " data-open-builder")])}'''

# ---------------------------------------------------------------- website plans
PLANS = f'''<section class="page-hero">
  <div class="wrap">
    {G.crumbs("../", ("Home", "index.html"), ("Services", "services.html"), ("Website plans", None))}
    <h1 class="h1">Monthly website plans for NZ businesses</h1>
    <p class="sub">Get a custom website with an agreed level of ongoing support. Choose a plan based on how many pages you need, how often your content changes and who you want handling the updates.</p>
    <div class="price-line"><span>From</span> NZ$149<span class="per">/mo</span></div>
    <p class="sub">Each plan has a NZ$900 setup fee and a 12-month minimum term. At sign-up, you pay the setup fee and the first month.</p>
    <div class="ctas"><a class="btn btn-blue" href="../build.html" data-builder="essentials">Start my website <span aria-hidden="true">↗</span></a></div>
  </div>
</section>

<section class="sec wrap">
  <div class="plans three">
    <article class="plan"><h3>Essentials</h3><p class="plan-price">NZ$149<span>/mo</span></p>
      <ul><li>A one-page website with written content and stock imagery</li><li>Three articles at launch, then one article and one website update per month</li><li>Email support</li></ul>
      <a class="btn btn-line plan-btn" href="../build.html" data-builder="essentials">Choose Essentials</a></article>
    <article class="plan plan-hi"><span class="pkg-badge">Most popular</span><h3>Growth</h3><p class="plan-price">NZ$249<span>/mo</span></p>
      <ul><li>A five-page website with written content and stock imagery</li><li>Five articles at launch, then two articles and three website updates per month</li><li>Email support and 5% off design work</li></ul>
      <a class="btn btn-dark plan-btn" href="../build.html" data-builder="growth">Choose Growth</a></article>
    <article class="plan"><h3>Pro</h3><p class="plan-price">NZ$599<span>/mo</span></p>
      <ul><li>A ten-page website with written content and stock imagery</li><li>A new page every quarter and five website updates per month</li><li>Priority phone support and 10% off design work</li></ul>
      <a class="btn btn-line plan-btn" href="../build.html" data-builder="pro">Choose Pro</a></article>
  </div>
  <p class="after-note"><b>Included in each plan:</b> Domain name, website hosting, SSL, security, backups and access to website statistics.</p>
  <p class="after-note">All plans are a 12-month minimum term. After that, cancel any time from your client dashboard. <a href="../contact.html">See the terms.</a></p>
</section>

<section class="sec dark-sec">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow"><i></i>The process</p><h2 class="h2">How the plan works</h2></div>
    <div class="process">
{process([("Scope the website", "We agree on the pages you need, what content you already have and which plan fits."),
          ("Start the project", "The setup fee and first month are payable when you sign up."),
          ("Use your support allowance", "Request content changes within the update allowance listed in your plan."),
          ("Review the plan after the minimum term", "If your needs change, contact us to discuss your options and any handover requirements.")])}
    </div>
  </div>
</section>

<section class="sec wrap">
  <div class="section-head"><p class="eyebrow dark"><i></i>Good questions</p><h2 class="h2">Monthly website plan FAQs</h2></div>
  <div class="faq">
{faq([("What's covered in the monthly fee?", "The fee covers hosting, SSL, backups and the support and updates listed for your plan. Compare the plan inclusions to see which content and article allowances apply."),
      ("Is there a minimum term?", "Yes. The minimum term is 12 months. Ask for the plan terms if you'd like to review billing, cancellation or handover before starting."),
      ("What happens if I need more updates?", "Send us a list of what you need changed. We'll confirm what fits within your allowance and agree on any additional work with you."),
      ("What happens to my website if I cancel?", "Hosting and ongoing updates stop when the plan ends. The plan agreement sets out which files or assets can be handed over and how the transfer works.")])}
  </div>
</section>

{closing("Find the plan that fits your business", "Tell us how many services you need to explain and how often your site is likely to change.",
         [("Discuss monthly plans", "btn-lime", "../contact.html", ""),
          ("Estimate setup and monthly costs", "btn-line", "../build.html", " data-open-builder")])}'''

for slug, title, desc, body in [
    ("services/logo-design.html", "Custom Logo Design NZ | Forge Design Studio", "Get a custom logo for your New Zealand business. Compare logo design packages with revisions and artwork for websites, print, signage and workwear.", LOGO),
    ("services/branding.html", "Brand Identity Design NZ | Forge Design Studio", "Brand identity design for NZ small businesses, tradies and boutiques. Bring your logo, colours, typography, stationery and signage together.", BRANDING),
    ("services/websites.html", "Custom Website Design NZ | Forge Design Studio", "Custom, mobile-friendly website design for NZ small businesses, tradies and online shops. Compare one-page sites, business websites and ecommerce packages.", WEBSITES),
    ("services/website-plans.html", "Monthly Website Plans NZ | Forge Design Studio", "Compare monthly website plans for New Zealand businesses, with custom website design, hosting, backups and ongoing updates. Plans from NZ$149 per month.", PLANS),
]:
    G.page("../", slug, title, desc, "services.html", body)

print("service pages done")
