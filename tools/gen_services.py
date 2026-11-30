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
        <p class="tier-price">${price}{per_html}</p>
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
        <p class="tier-price">${price}{per_html}</p>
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
    <h1 class="h1">Logo design</h1>
    <p class="sub">Logos are our bread and butter. You deal with a real local designer who tailors every concept to your business. No templates, no off-the-shelf thinking.</p>
    <div class="price-line"><span>From only</span> $450</div>
    <p class="sub">You wouldn't service your own car or build your own house. Your logo is the face of your business. Trust it to a professional.</p>
    <div class="ctas"><a class="btn btn-blue" href="../build.html" data-open-builder>Get started <span aria-hidden="true">↗</span></a></div>
  </div>
</section>

<section class="sec wrap">
  <div class="section-head reveal">
    <p class="eyebrow dark"><i></i>Logo packages</p>
    <h2 class="h2">Pick your <em>package.</em></h2>
    <p class="sub">Every package is drawn from scratch by Steve. No templates, no AI shortcuts, and you own it outright.</p>
  </div>
  <div class="tier-grid">
{tier2("One Shot", "450", "", ["One professional concept", "1 round of changes", "Complete artwork file suite", "Full ownership"], "Choose One Shot", "one-shot")}
{tier2("Logo Pack", "900", "", ["3 professional, varied concepts", "3 rounds of changes", "Complete artwork file suite", "Full ownership"], "Choose Logo Pack", "logo-pack", badge="Most popular", hi=True)}
{tier2("Business Bundle", "1,800", "", ["Everything in Logo Pack", "Business card and letterhead", "Print and deliver 500 cards", "Email signature"], "Choose Business Bundle", "business-bundle")}
  </div>
  <p class="after-note">Need cards, signage or apparel too? Add them in the <a href="../build.html" data-open-builder>package builder</a>. See our <a href="../contact.html">terms and pricing</a>.</p>
</section>

<section class="sec dark-sec">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow"><i></i>Add-ons</p><h2 class="h2">Add the <em>extras.</em></h2></div>
    <div class="addons">
{addons([("Business cards", "Design, print 500 and deliver", "$400"),
         ("Vehicle signage design", "Wraps, decals and signwriting artwork", "$800"),
         ("Apparel design", "Shirts, hi-vis, caps and uniforms", "$400"),
         ("cPanel web hosting", "Per year", "$300 /yr"),
         ("Domain name", "Per year", "$50 /yr"),
         ("Email accounts", "Per year", "$150 /yr")])}
    </div>
  </div>
</section>

<section class="sec wrap">
  <div class="split">
    <div>
      <p class="eyebrow dark"><i></i>What you get</p>
      <h2 class="h2">Everything you <em>need.</em></h2>
      <ul class="checklist">{checklist(["Custom concepts designed from scratch", "Rounds of revisions to get it right", "Colour, mono and reversed versions", "Print and web ready file pack", "Full ownership once paid", "Matching stationery if you want it"])}</ul>
    </div>
    <div>
      <p class="eyebrow dark"><i></i>The process</p>
      <div class="process process-2">
{process([("Brief", "We talk through your business, your customers and what you want your brand to say."),
          ("Concepts", "Custom concepts designed from scratch. No templates, no off-the-shelf thinking."),
          ("Refine", "We refine it together until it is right. Most projects are nailed within three rounds."),
          ("Launch", "You get every file you need, and it is 100% yours once paid for.")])}
      </div>
    </div>
  </div>
</section>

<section class="sec wrap" style="padding-top:0">
  <div class="head row">
    <div><p class="eyebrow dark"><i></i>Recent logos</p><h2 class="h2">Marks we've <em>drawn.</em></h2></div>
    <a class="all-link" href="../work.html">All work →</a>
  </div>
  <p class="sub" style="margin-bottom:20px">A few of the marks we've drawn for New Zealand businesses. Tap any logo to view it larger.</p>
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
  <div class="section-head"><p class="eyebrow dark"><i></i>Good questions</p><h2 class="h2">Asked <em>often.</em></h2></div>
  <div class="faq">
{faq([("What if I don't like any of the concepts?", "It rarely happens, but if nothing jumps out we go straight back to the drawing board, free of charge."),
      ("How many revisions do I get?", "Most packages include rounds of revisions. We usually nail it within three rounds, and we will always tell you about any costs before they happen."),
      ("Who owns the logo?", "It is 100% yours once paid for. We supply every file you need and keep a copy on hand in case you ever lose them.")])}
  </div>
</section>

{G.cta_band("../")}'''

# ---------------------------------------------------------------- branding
BRANDING = f'''<section class="page-hero">
  <div class="wrap">
    {G.crumbs("../", ("Home", "index.html"), ("Services", "services.html"), ("Branding", None))}
    <h1 class="h1">Branding</h1>
    <p class="sub">A logo is the start. A brand is everything that follows: colours, type, stationery, uniforms, signage and the rules that keep it all consistent.</p>
    <div class="price-line"><span>From</span> $1,800</div>
    <p class="sub">Bold, dynamic design sets the tone for a brand that kicks goals. We build the full kit so every touchpoint looks like it belongs.</p>
    <div class="ctas"><a class="btn btn-blue" href="../build.html" data-builder="business-bundle">Start with the bundle <span aria-hidden="true">↗</span></a></div>
  </div>
</section>

<section class="sec wrap">
  <div class="section-head reveal">
    <p class="eyebrow dark"><i></i>Brand it properly</p>
    <h2 class="h2">Brand it <em>properly.</em></h2>
    <p class="sub">The Business Bundle gets you a logo plus everything you need to look the part from day one. Then add the extras your business needs.</p>
  </div>
  <div class="split wide-left">
    <div class="tier-grid one">
{tier2("Business Bundle", "1,800", "", ["Everything in Logo Pack", "Business card and letterhead", "Print and deliver 500 cards", "Email signature"], "Choose Business Bundle", "business-bundle", badge="Most popular", hi=True)}
    </div>
    <div>
      <p class="eyebrow dark"><i></i>Add-ons</p>
      <p class="sub" style="margin-bottom:14px">Add any of these to your bundle when you price it up.</p>
      <div class="addons compact">
{addons([("Business cards", "Design, print 500 and deliver", "$400"),
         ("Vehicle signage design", "Wraps, decals and signwriting artwork", "$800"),
         ("Apparel design", "Shirts, hi-vis, caps and uniforms", "$400"),
         ("Email accounts", "Addresses on your own domain", "$150 /yr")])}
      </div>
      <a class="btn btn-blue" style="margin-top:18px" href="../build.html" data-open-builder>Build my bundle <span aria-hidden="true">↗</span></a>
      <p class="after-note">See our <a href="../contact.html">terms and pricing</a>.</p>
    </div>
  </div>
</section>

<section class="sec dark-sec">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow"><i></i>Beyond the logo</p><h2 class="h2">Your brand, <em>everywhere it lives.</em></h2></div>
    <div class="values">
{values([("Marketing &amp; Design", "Good-looking stuff that actually gets noticed. Whether you're launching something new, running a promotion or just need your everyday marketing to stop looking a little ordinary, we can help. Social graphics, digital advertising, flyers, brochures, posters and campaign material, all designed around your brand."),
         ("Print Design", "Because print isn't dead. Bad print is. We design print collateral that feels considered, tactile and completely connected to the rest of your brand, then make sure everything is print-ready and correct."),
         ("Signage &amp; Vehicle Wraps", "Take your brand out into the world. Your shopfront, building, work vehicles and fleet are some of the biggest branding opportunities you've got. From clean shopfront signage to fully branded vans, utes, trucks and trailers."),
         ("Apparel &amp; Workwear", "Make the crew look the part. Shirts, hi-vis, caps, jumpers and uniforms carrying your mark, designed to survive a real workday and still look sharp."),
         ("Stationery &amp; Business Essentials", "The everyday pieces that make a business feel established: business cards, letterhead, with compliments slips, folders, email signatures and templates anyone on the team can use."),
         ("Digital &amp; Hosting", "Domain names, email on your own domain, hosting and the small technical things that hold a brand together online, set up properly and explained in plain English.")])}
    </div>
  </div>
</section>

{G.cta_band("../")}'''

# ---------------------------------------------------------------- websites
WEBSITES = f'''<section class="page-hero">
  <div class="wrap">
    {G.crumbs("../", ("Home", "index.html"), ("Services", "services.html"), ("Websites", None))}
    <h1 class="h1">Websites</h1>
    <p class="sub">Your most important business asset. Custom-designed, mobile-first websites built to be found on Google and turn visitors into enquiries.</p>
    <div class="price-line"><span>From</span> $2,500</div>
    <p class="sub">Buy it outright, or put it on a subscription and let us host it, secure it and keep it growing with fresh SEO content every month.</p>
    <div class="ctas">
      <a class="btn btn-blue" href="../build.html" data-open-builder>Get started <span aria-hidden="true">↗</span></a>
      <a class="btn btn-line" href="../work.html">View sites</a>
    </div>
  </div>
</section>

<section class="sec wrap">
  <div class="split wide-left">
    <div>
      <p class="eyebrow dark"><i></i>Not a template</p>
      <h2 class="h2">Professionally designed <em>perfection.</em></h2>
      <p class="sub">A Forge Design Studio website isn't just any old off-the-shelf template. Each one is professionally designed to help you grow.</p>
      <p class="sub">We don't offer the cheapest pop-up jobs around town. We design for exactly what you need, and what your target audience is looking for.</p>
    </div>
    <figure><img src="../assets/img/gs-coast.jpg" alt="Website design by Forge Design Studio"></figure>
  </div>
</section>

<section class="sec wrap" style="padding-top:0">
  <div class="section-head">
    <p class="eyebrow dark"><i></i>Buy it outright</p>
    <h2 class="h2">Own it <em>from day one.</em></h2>
    <p class="sub">A custom website you own outright. We design it, build it and hand you the keys.</p>
  </div>
  <div class="tier-grid">
{tier2("Super Single", "2,500", "", ["Full custom design and build", "Great for business start-ups", "One flowing page design", "Professional images and content", "WordPress dashboard", "Mobile responsive"], "Choose Super Single", "super-single")}
{tier2("Mega Multi", "4,500", "", ["Full custom design and build", "Up to 10 professional pages", "Professional images and content", "WordPress dashboard", "SEO and Google Analytics", "Mobile responsive"], "Choose Mega Multi", "mega-multi", badge="Most popular", hi=True)}
{tier2("eComm Monsta", "6,000", "", ["Full custom design and build", "Up to 15 professional pages", "eCommerce framework and checkout", "WordPress dashboard", "SEO and Google Analytics", "Mobile responsive"], "Choose eComm Monsta", "ecomm-monsta")}
  </div>
  <p class="after-note">Hosting from $300 a year, or put it on a plan below and hosting is included. See our <a href="../contact.html">terms and pricing</a>.</p>
</section>

<section class="sec dark-sec" id="plans">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow"><i></i>Website plans</p><h2 class="h2">Your web empire, <em>one monthly fee.</em></h2>
      <p class="sub">A custom-designed site for a small upfront cost. Then one monthly fee covers hosting, security, fresh SEO articles and a real person to call.</p></div>
    <div class="plans three">
      <article class="plan"><h3>Essentials</h3><p class="plan-price">$149<span>/mo</span></p>
        <ul><li>Single page design and build</li><li>Tailored written content</li><li>Custom stock photography</li><li>3 blog articles at launch, then 1 a month</li><li>Website stats dashboard</li><li>Domain name, hosting and SSL</li><li>Security and backups</li><li>1 update a month</li><li>Email support</li></ul>
        <a class="btn btn-line plan-btn" href="../build.html" data-builder="essentials">Choose Essentials</a></article>
      <article class="plan plan-hi"><span class="pkg-badge">Most popular</span><h3>Growth</h3><p class="plan-price">$249<span>/mo</span></p>
        <ul><li>Custom 5 page design and build</li><li>Tailored written content</li><li>Custom stock photography</li><li>5 blog articles at launch, then 2 a month</li><li>Website stats dashboard</li><li>Domain name, hosting and SSL</li><li>Security and backups</li><li>3 updates a month</li><li>Email support</li><li>5% off all Forge Design Studio design</li></ul>
        <a class="btn btn-dark plan-btn" href="../build.html" data-builder="growth">Choose Growth</a></article>
      <article class="plan"><h3>Pro</h3><p class="plan-price">$599<span>/mo</span></p>
        <ul><li>Custom 10 page design and build</li><li>Tailored written content</li><li>Custom stock photography</li><li>Website stats dashboard</li><li>A new page every quarter</li><li>Domain name, hosting and SSL</li><li>Security and backups</li><li>5 updates a month</li><li>Priority phone support</li><li>10% off all Forge Design Studio design</li></ul>
        <a class="btn btn-line plan-btn" href="../build.html" data-builder="pro">Choose Pro</a></article>
    </div>
    <p class="after-note">All plans are a 12-month minimum term. After that, cancel any time from your client dashboard. <a href="../contact.html">See the terms.</a></p>
    <p class="after-note">At sign-up you pay the $900 setup fee plus your first month.</p>
  </div>
</section>

<section class="sec wrap">
  <div class="split">
    <div>
      <p class="eyebrow dark"><i></i>What you get</p>
      <h2 class="h2">Built to be <em>found.</em></h2>
      <ul class="checklist">{checklist(["Custom design, no templates", "Mobile-first build", "SEO foundations", "Contact forms and Google Maps", "Hosting, domains and email", "Online stores available"])}</ul>
    </div>
    <div>
      <p class="eyebrow dark"><i></i>The process</p>
      <div class="process process-2">
{process([("Brief", "We talk through your business, your customers and what you want your brand to say."),
          ("Concepts", "Custom concepts designed from scratch. No templates, no off-the-shelf thinking."),
          ("Refine", "We refine it together until it is right. Most projects are nailed within three rounds."),
          ("Launch", "You get every file you need, and it is 100% yours once paid for.")])}
      </div>
    </div>
  </div>
</section>

<section class="sec wrap" style="padding-top:0">
  <div class="head row">
    <div><p class="eyebrow dark"><i></i>Recent websites</p><h2 class="h2">Sites we've <em>built.</em></h2></div>
    <a class="all-link" href="../work.html">All work →</a>
  </div>
  <p class="sub" style="margin-bottom:20px">Custom sites we've designed and built for New Zealand businesses. Tap any site to view it larger.</p>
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
  <div class="section-head"><p class="eyebrow dark"><i></i>Good questions</p><h2 class="h2">Asked <em>often.</em></h2></div>
  <div class="faq">
{faq([("Should I buy outright or subscribe?", "Buy outright if you want to own and manage it yourself. Subscribe for a lower upfront cost with hosting, updates and SEO handled for you."),
      ("Do you handle domains, hosting and email?", "Yes. We take care of domain names, hosting, security and custom email accounts."),
      ("Can you build an online store?", "Yes. Our eComm Monsta package includes an eCommerce framework and checkout, from small catalogues to thousands of products.")])}
  </div>
</section>

{G.cta_band("../")}'''

# ---------------------------------------------------------------- website plans
PLANS = f'''<section class="page-hero">
  <div class="wrap">
    {G.crumbs("../", ("Home", "index.html"), ("Services", "services.html"), ("Website plans", None))}
    <h1 class="h1">Website plans</h1>
    <p class="sub">A custom-designed site for a small upfront cost, then one monthly fee that covers hosting, security, fresh SEO articles and a real person to call.</p>
    <div class="price-line"><span>From</span> $149<span class="per">/mo</span></div>
    <p class="sub">All plans are a 12-month minimum term. At sign-up you pay the $900 setup fee plus your first month.</p>
    <div class="ctas"><a class="btn btn-blue" href="../build.html" data-builder="essentials">Start my website <span aria-hidden="true">↗</span></a></div>
  </div>
</section>

<section class="sec wrap">
  <div class="plans three">
    <article class="plan"><h3>Essentials</h3><p class="plan-price">$149<span>/mo</span></p>
      <ul><li>Single page design and build</li><li>Tailored written content</li><li>Custom stock photography</li><li>3 blog articles at launch, then 1 a month</li><li>Website stats dashboard</li><li>Domain name, hosting and SSL</li><li>Security and backups</li><li>1 update a month</li><li>Email support</li></ul>
      <a class="btn btn-line plan-btn" href="../build.html" data-builder="essentials">Choose Essentials</a></article>
    <article class="plan plan-hi"><span class="pkg-badge">Most popular</span><h3>Growth</h3><p class="plan-price">$249<span>/mo</span></p>
      <ul><li>Custom 5 page design and build</li><li>Tailored written content</li><li>Custom stock photography</li><li>5 blog articles at launch, then 2 a month</li><li>Website stats dashboard</li><li>Domain name, hosting and SSL</li><li>Security and backups</li><li>3 updates a month</li><li>Email support</li><li>5% off all Forge Design Studio design</li></ul>
      <a class="btn btn-dark plan-btn" href="../build.html" data-builder="growth">Choose Growth</a></article>
    <article class="plan"><h3>Pro</h3><p class="plan-price">$599<span>/mo</span></p>
      <ul><li>Custom 10 page design and build</li><li>Tailored written content</li><li>Custom stock photography</li><li>Website stats dashboard</li><li>A new page every quarter</li><li>Domain name, hosting and SSL</li><li>Security and backups</li><li>5 updates a month</li><li>Priority phone support</li><li>10% off all Forge Design Studio design</li></ul>
      <a class="btn btn-line plan-btn" href="../build.html" data-builder="pro">Choose Pro</a></article>
  </div>
</section>

<section class="sec dark-sec">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow"><i></i>How it works</p><h2 class="h2">Claim your <em>site.</em></h2></div>
    <div class="process">
      <div class="step"><b>STEP 1</b><h4>We design it</h4><p>We design your site before you commit to anything.</p></div>
      <div class="step"><b>STEP 2</b><h4>You claim it</h4><p>$900 setup plus your first month, then your plan begins.</p></div>
      <div class="step"><b>STEP 3</b><h4>We grow it</h4><p>We keep it fast, safe and growing with fresh content every month.</p></div>
      <div class="step"><b>STEP 4</b><h4>You own the design</h4><p>Cancel any time after the 12-month term from your client dashboard.</p></div>
    </div>
  </div>
</section>

<section class="sec wrap">
  <div class="section-head"><p class="eyebrow dark"><i></i>Good questions</p><h2 class="h2">Asked <em>often.</em></h2></div>
  <div class="faq">
{faq([("What does the monthly fee cover?", "Hosting, domain, SSL, security, backups, updates and the articles listed on your plan. There is no separate hosting bill."),
      ("Is there a lock-in?", "Plans run on a 12-month minimum term. After that you can cancel any time from your client dashboard."),
      ("What happens if I cancel?", "You keep the site design you have paid for. Hosting and updates stop at the end of the term.")])}
  </div>
</section>

{G.cta_band("../")}'''

for slug, title, desc, body in [
    ("services/logo-design.html", "Logo design", "Custom logo design from $450. One Shot $450, Logo Pack $900, Business Bundle $1,800.", LOGO),
    ("services/branding.html", "Branding", "Branding from $1,800. Business Bundle plus print, signage, apparel and stationery.", BRANDING),
    ("services/websites.html", "Websites", "Custom websites from $2,500, or website plans from $149 a month.", WEBSITES),
    ("services/website-plans.html", "Website plans", "Website plans from $149/mo: Essentials, Growth and Pro.", PLANS),
]:
    G.page("../", slug, title, desc, "services.html", body)

print("service pages done")
