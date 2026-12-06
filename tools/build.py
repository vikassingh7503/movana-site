#!/usr/bin/env python3
"""Generates the static MOVANA pages (shared head/header/footer in one place).
Run from the repo root:  python3 tools/build.py
Output: index, programmes, societies, about, join, health-screening, 404 (.html), sitemap.xml, robots.txt,
        site.webmanifest.  All asset paths are relative so the site works under /movana-site/ (GitHub Pages
        project path) and at a custom-domain root later.  Copy comes from MOVANA V2 (wording, FAQ, health form)."""
import html
from urllib.parse import urlparse
SITE = "https://vikassingh7503.github.io/movana-site/"   # change here if a custom domain is added
TODAY = "2026-12-06"
OG = SITE + "images/og-image.jpg"
ANNOUNCE = 'Now introducing MOVANA to residential communities <span class="sep">·</span> Gurugram'

NAV = [("index.html", "Home"), ("programmes.html", "Programmes"), ("societies.html", "For Societies"),
       ("about.html", "About"), ("health-screening.html", "Health screening")]

IMG = {"community-fitness": ("group-fitness", 960, 560), "mobility": ("mobility", 960, 560),
       "active-ageing": ("active-ageing", 960, 560), "strength": ("strength", 960, 560),
       "community": ("community", 960, 560), "societies": ("societies", 960, 560)}
def img(name, alt, sizes, cls="", eager=False):
    f, big, small = IMG[name] if name in IMG else (name, 960, 560)
    if name == "about": f, big, small = "about", 900, 540
    h = lambda w: round(w * (4 / 3 if name != "about" else 4 / 3 * 1))
    bh = 1200 if name == "about" else 720
    c = f' class="{cls}"' if cls else ""
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img{c} src="images/{f}-{big}.webp" srcset="images/{f}-{small}.webp {small}w, images/{f}-{big}.webp {big}w" '
            f'sizes="{sizes}" width="{big}" height="{bh}" alt="{html.escape(alt)}" {load}>')

def head(title, desc, page, extra="", noindex=False):
    url = SITE + ("" if page == "index.html" else page)
    robots = '<meta name="robots" content="noindex">\n' if noindex else ""
    canon = "" if noindex else f'<link rel="canonical" href="{url}">\n'
    og = "" if noindex else f'''<meta property="og:type" content="website">
<meta property="og:site_name" content="MOVANA">
<meta property="og:locale" content="en_IN">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{OG}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="MOVANA — neighbours doing a guided morning fitness session on a lawn in a residential society">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{OG}">
'''
    base = ""
    if noindex and page == "404.html":
        base = '<base href="%s">\n' % (urlparse(SITE).path or "/")
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#19372E">
{base}{robots}{canon}{og}<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preload" href="fonts/manrope.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/dm-sans.woff2" as="font" type="font/woff2" crossorigin>
<script>document.documentElement.className+=' js';</script>
<link rel="stylesheet" href="style.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="announcement"><span class="dot" aria-hidden="true"></span>{{ANNOUNCE}}</div>'''

BRAND = '<a class="brand" href="index.html" aria-label="MOVANA home"><img class="brand-mark" src="images/logo-96.png" srcset="images/logo-96.png 1x, images/logo-192.png 2x" width="44" height="44" alt=""><span class="brand-name">MOVANA</span></a>'

def header(active):
    links = "".join(
        f'<a class="nav-link" href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a>' for h, t in NAV)
    cur = ' aria-current="page"' if active == "join.html" else ""
    return f'''
<header class="site-header">
  <div class="container header-inner">
    {BRAND}
    <div class="nav-panel" id="nav-panel">
      <nav aria-label="Main"><div class="nav-links">{links}</div></nav>
      <div class="nav-cta"><a class="btn btn-primary" href="join.html"{cur}>Join MOVANA <span aria-hidden="true">↗</span></a></div>
    </div>
    <a class="btn btn-primary btn-sm header-cta" href="join.html"{cur}>Join MOVANA <span aria-hidden="true">↗</span></a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav-panel" aria-label="Open menu"><span class="bars" aria-hidden="true"></span></button>
  </div>
</header>
<main id="main">'''

WA_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11.5a8 8 0 0 1-11.7 7.1L4 20l1.5-4.1A8 8 0 1 1 20 11.5z"/><path d="M9 9.5c.3 2.2 2.3 4.2 4.5 4.5l1.2-1.2-1.8-.9-.7.6c-.8-.3-1.6-1.1-1.9-1.9l.6-.7-.9-1.8z" fill="currentColor" stroke="none"/></svg>'

def footer(float_btn=True):
    fl = f'\n<a class="whatsapp-float" id="whatsappFloat" href="join.html#join-form" hidden aria-label="Contact MOVANA on WhatsApp" title="Contact MOVANA on WhatsApp">{WA_ICON}</a>' if float_btn else ""
    return f'''
</main>
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        {BRAND}
        <p class="footer-tag">Thoughtful movement for healthier, more connected communities.</p>
      </div>
      <div>
        <h4>Explore</h4>
        <ul>
          <li><a href="index.html#philosophy">Our philosophy</a></li>
          <li><a href="programmes.html">Programmes</a></li>
          <li><a href="about.html">About MOVANA</a></li>
          <li><a href="join.html">Join MOVANA</a></li>
        </ul>
      </div>
      <div>
        <h4>For societies</h4>
        <ul>
          <li><a href="societies.html">Pilot information</a></li>
          <li><a href="societies.html#request">Request a presentation</a></li>
          <li><a href="societies.html#pilot">Our first community</a></li>
        </ul>
      </div>
      <div>
        <h4>Members</h4>
        <ul>
          <li><a href="health-screening.html">Health screening</a></li>
          <li><a href="assets/movana-member-health-screening.pdf" target="_blank" rel="noopener">Printable form (PDF)</a></li>
          <li><a href="assets/movana-member-health-screening-editable.docx" download>Editable form (DOCX)</a></li>
        </ul>
      </div>
      <div class="foot-contact">
        <h4>Get in touch</h4>
        <div><a href="join.html#join-form" data-contact="whatsapp" aria-disabled="true">WhatsApp<em class="soon-tag soon">Coming soon</em></a></div>
        <div><a href="join.html#join-form" data-contact="email" aria-disabled="true">Email<em class="soon-tag soon">Coming soon</em></a></div>
        <div><a href="join.html#join-form">Leave your details</a></div>
        <div><span class="soon-line"><span data-cfg="societyName">Corona Optus</span>, <span data-cfg="societyLocation">Sector 37C, Gurugram</span></span></div>
      </div>
    </div>
    <div class="footer-legal">
      <p>Launch-stage concept. Program details, pricing, schedules and availability are subject to finalisation and written society approval. Website content is general information, not medical advice.</p>
      <p>&copy; <span id="year">2026</span> MOVANA. All rights reserved. &nbsp;·&nbsp; Move Together. Live Better.</p>
    </div>
  </div>
</footer>{fl}
<script src="config.js"></script>
<script src="site.js" defer></script>
</body>
</html>
'''

def eyebrow(t, cls=""):
    return f'<p class="eyebrow {cls}">{t}</p>'

def closing():
    return '''
<section class="closing-cta"><div class="container reveal">
  <p class="eyebrow">The MOVANA way</p>
  <h2>Move Together.<br><em>Live Better.</em></h2>
  <a class="btn btn-light" href="join.html">Start your journey <span aria-hidden="true">↗</span></a>
</div></section>'''

def page_hero(eb, h1, lead="", extra=""):
    l = f'<p class="lead">{lead}</p>' if lead else ""
    return f'''
<section class="page-hero on-dark"><div class="container">
  {eyebrow(eb, "on-dark")}
  <h1>{h1}</h1>
  {l}{extra}
</div></section>'''

PROGRAMMES = [  # id, title, img, V2 description, alt
    ("community-fitness", "Community Fitness", "community-fitness",
     "Full-body, bodyweight-based sessions to develop strength, coordination and general fitness.",
     "Group fitness session with resistance bands on a lawn in a residential society"),
    ("mobility", "Mobility & Flexibility", "mobility",
     "Guided mobility and flexibility practices with comfortable options and controlled progressions.",
     "A woman in a mobility stretch on a mat beside a residential building"),
    ("active-ageing", "Active Ageing", "active-ageing",
     "Approachable movement focused on balance, mobility and everyday functional confidence.",
     "Senior residents doing gentle seated and standing exercises in a landscaped garden"),
    ("strength", "Strength & Conditioning", "strength",
     "Scalable bodyweight exercises to build strength and stamina progressively.",
     "Residents doing bodyweight squats, lunges and push-ups on a lawn with a trainer"),
]
SOCIETY_POINTS = ["Introductory demonstration can be arranged, subject to approval",
                  "Trainer profiles and credentials shared for review",
                  "Resident-funded membership model",
                  "Session timings coordinated with community requirements",
                  'Member registration and <a class="inline-link" href="health-screening.html">health-screening process</a>']
def ticks(items, style=""):
    return f'<ul class="ticks"{style}>' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

FAQ_ALL = [
    ("Who can join MOVANA sessions?", "MOVANA is designed to welcome adults across different ages and fitness backgrounds. Participation and exercise options depend on individual ability, relevant health considerations and the session format."),
    ("Do I need equipment?", "For the planned community sessions, members generally bring their own yoga mat and water bottle. Any additional equipment will be communicated in advance."),
    ("Are sessions suitable if I have joint or back pain?", "Not every exercise is suitable for every person. Please disclose relevant symptoms and restrictions before participating. A trainer may modify or defer participation, and medical or physiotherapy advice may be appropriate. MOVANA does not provide pain treatment."),
    ("How does membership work?", "The proposed model is resident-funded membership. Pricing, schedule, group size and session availability will be shared after the society's approval and finalisation of operating details."),
    ("Is MOVANA already active in my society?", "Availability depends on society approval and launch arrangements. Submit an enquiry and we can update you when your community is included."),
]
def faq(items, heading=True):
    d = "".join(f"<details><summary>{q}<span aria-hidden=\"true\"></span></summary><p>{a}</p></details>" for q, a in items)
    return f'''<section class="section section-white"><div class="container narrow">
  <div class="section-head center reveal">{eyebrow("Good to know")}<h2 class="h2">Questions, <em>answered.</em></h2></div>
  <div class="faq reveal">{d}</div>
</div></section>'''

def form_resident():
    return '''
<form class="form-card" id="join-form" data-form="resident" novalidate aria-label="Resident enquiry">
  <div class="form-heading"><span>01 / Resident enquiry</span><small>About 1 minute</small></div>
  <div class="field"><label for="r-name">Full name</label><input id="r-name" name="name" type="text" autocomplete="name" placeholder="Your name" required aria-required="true"><p class="error">Please enter your name.</p></div>
  <div class="row-2">
    <div class="field"><label for="r-phone">Mobile / WhatsApp</label><input id="r-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="+91" required aria-required="true"><p class="error">Please enter a valid mobile number.</p></div>
    <div class="field"><label for="r-email">Email <span class="optional">(optional)</span></label><input id="r-email" name="email" type="email" autocomplete="email" placeholder="you@example.com"><p class="error">Please enter a valid email address.</p></div>
  </div>
  <div class="field"><label for="r-society">Society / residential community</label><input id="r-society" name="society" type="text" data-cfg-society value="Corona Optus, Sector 37C, Gurugram" required aria-required="true"><p class="error">Please enter your society.</p></div>
  <div class="field"><label for="r-interest">What are you interested in?</label>
    <select id="r-interest" name="interest"><option>General fitness</option><option>Mobility &amp; flexibility</option><option>Strength &amp; conditioning</option><option>Active ageing</option><option>Community wellness</option><option>Not sure yet</option></select></div>
  <div class="field consent"><label for="r-consent"><input id="r-consent" type="checkbox" required aria-required="true"><span>I agree that MOVANA may contact me about its sessions and membership information. I understand this enquiry does not confirm a membership.</span></label><p class="error">Please provide contact permission to continue.</p></div>
  <div class="hp" aria-hidden="true"><label>Website <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
  <button class="btn btn-primary" type="submit" style="width:100%">Send my interest <span aria-hidden="true">↗</span></button>
  <p class="form-privacy">Please do not enter medical details here. Health screening is handled separately and confidentially.</p>
  <div class="form-status" role="status" aria-live="polite"></div>
</form>'''

def form_society():
    return '''
<form class="form-card" id="enquiry-form" data-form="society" novalidate aria-label="Society presentation enquiry">
  <div class="field"><label for="s-name">Your name</label><input id="s-name" name="name" type="text" autocomplete="name" placeholder="Name" required aria-required="true"><p class="error">Please enter your name.</p></div>
  <div class="field"><label for="s-role">Role / association <span class="optional">(optional)</span></label><input id="s-role" name="role" type="text" placeholder="RWA member, facility manager, resident..."></div>
  <div class="field"><label for="s-society">Society name</label><input id="s-society" name="society" type="text" autocomplete="organization" placeholder="Residential community" required aria-required="true"><p class="error">Please enter your society name.</p></div>
  <div class="field"><label for="s-location">Location</label><input id="s-location" name="location" type="text" autocomplete="address-level2" placeholder="Area, city" required aria-required="true"><p class="error">Please enter the location.</p></div>
  <div class="field"><label for="s-phone">Mobile number</label><input id="s-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="Contact number" required aria-required="true"><p class="error">Please enter a valid mobile number.</p></div>
  <div class="field"><label for="s-msg">Anything we should know? <span class="optional">(optional)</span></label><textarea id="s-msg" name="message" rows="3" placeholder="Preferred time to connect, presentation request, etc."></textarea><p class="hint">Please do not include medical or personal health details.</p></div>
  <div class="hp" aria-hidden="true"><label>Website <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
  <button class="btn btn-primary" type="submit" style="width:100%">Request a conversation <span aria-hidden="true">↗</span></button>
  <div class="form-status" role="status" aria-live="polite"></div>
</form>'''

SOON_NOTICE = '<div class="notice" data-soon-only style="margin-bottom:1.25rem"><span aria-hidden="true">ℹ️</span><p><strong>Our enquiry line opens very soon.</strong> You can preview the form now, but nothing is sent until WhatsApp is connected.</p></div>'

HEALTH_SECTION = '''
<section class="section"><div class="container"><div class="health-band">
  <div class="reveal">{eb}<h2 class="h2">Your wellbeing<br>comes <em>first.</em></h2></div>
  <div class="reveal" data-d="1">
    <p class="prose" style="color:var(--muted)">Before participating, members should share relevant health considerations, current pain or movement limitations, and any exercise restrictions with MOVANA. This helps the team consider appropriate next steps.</p>
    <div class="actions"><a class="btn btn-outline" href="health-screening.html">Complete health screening <span aria-hidden="true">↗</span></a><a class="link-arrow" href="assets/movana-member-health-screening.pdf" target="_blank" rel="noopener">View printable form <span aria-hidden="true">↓</span></a></div>
    <p class="fine" style="margin-top:0">The form contains sensitive personal information. Do not send completed forms through public groups. Share directly with an authorised MOVANA representative using an agreed confidential method. Trainers do not diagnose or treat medical conditions. Medical guidance may be required before participation.</p>
  </div>
</div></div></section>'''.replace("{eb}", eyebrow("A thoughtful start"))

def page_index():
    h = head("MOVANA — Move Together. Live Better.",
             "MOVANA brings professionally guided community fitness and wellness sessions to residential societies. Move Together. Live Better.",
             "index.html",
             extra='<link rel="preload" as="image" type="image/webp" imagesrcset="images/hero-900.webp 900w, images/hero-1600.webp 1600w" imagesizes="100vw">\n'
                   '<script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","name":"MOVANA","url":"' + SITE + '","logo":"' + SITE + 'images/icon-512.png","description":"Professionally guided community fitness and wellness sessions for residential societies."}</script>\n')
    b = h + header("index.html")
    b += f'''
<section class="hero">
  <div class="hero-media"><img src="images/hero-1600.webp" srcset="images/hero-900.webp 900w, images/hero-1600.webp 1600w" sizes="100vw" width="1600" height="900" alt="Community wellness group exercising outdoors in a residential society" fetchpriority="high" decoding="async"></div>
  <div class="container hero-inner">
    <div style="max-width:40rem">
      {eyebrow("Community Fitness &amp; Wellness")}
      <h1 class="display">Move better.<br><em>Live fuller.</em></h1>
      <p class="lead">Thoughtful movement. Expert guidance. A healthier rhythm — right where you live.</p>
      <div class="btn-row"><a class="btn btn-light" href="#experience">Discover MOVANA <span aria-hidden="true">↗</span></a><a class="text-link-light" href="societies.html">For residential communities <span aria-hidden="true">→</span></a></div>
      <p class="hero-note">Wellness, brought closer to home</p>
    </div>
  </div>
  <div class="hero-side-label" aria-hidden="true">MOVE WITH INTENTION · 01 / 05</div>
</section>

<section class="section" id="philosophy"><div class="container">
  <div class="split wide-text" style="align-items:start">
    <div class="reveal">{eyebrow("The MOVANA philosophy")}<h2 class="h2">Wellness should fit<br>into <em>real life.</em></h2></div>
    <div class="reveal prose" data-d="1">
      <p class="lead" style="color:var(--ink)">We believe feeling stronger, moving with confidence and finding your people should be part of everyday life — not another thing to travel across town for.</p>
      <p>MOVANA brings thoughtfully designed, trainer-guided movement sessions into residential communities. With adaptable bodyweight exercises, mobility work and a welcoming group environment, we make it easier to build a consistent practice at your own pace.</p>
      <p style="margin-top:1.5rem"><a class="link-arrow" href="about.html">Discover our approach <span aria-hidden="true">↗</span></a></p>
    </div>
  </div>
  <div class="value-strip reveal">
    <div><span class="num">01</span><strong>Movement for every stage</strong><small>Options shaped around ability and experience.</small></div>
    <div><span class="num">02</span><strong>Guidance that feels personal</strong><small>Supportive trainers and considered progressions.</small></div>
    <div><span class="num">03</span><strong>Community, naturally</strong><small>Wellness becomes part of where you live.</small></div>
  </div>
</div></section>

<section class="section section-white" id="experience"><div class="container">
  <div class="section-head center reveal">{eyebrow("The MOVANA experience")}<h2 class="h2">Make space for<br><em>feeling good.</em></h2>
    <p class="lead">One welcoming session. A thoughtful approach. A routine that can grow with you.</p></div>
  <div class="exp-grid reveal">
    <article class="exp-card">{img("community-fitness", "Group movement and stretching session on the lawn", "(min-width:48rem) 40vw, 100vw")}<div class="overlay"><span>01 / MOVE</span><h3>Movement<br>that meets you there.</h3><p>Bodyweight-based group sessions with options for different abilities and experience levels.</p></div></article>
    <article class="exp-card">{img("mobility", "Mobility and flexibility practice", "(min-width:48rem) 30vw, 100vw")}<div class="overlay"><span>02 / RESTORE</span><h3>Mobility with<br>more intention.</h3><p>Gentle, guided movement to build comfort, control and confidence.</p></div></article>
    <article class="exp-card">{img("strength", "Strength training with bodyweight exercises", "(min-width:48rem) 30vw, 100vw")}<div class="overlay"><span>03 / STRENGTHEN</span><h3>Strength for<br>everyday life.</h3><p>Progressive movement patterns that support everyday strength and stamina.</p></div></article>
  </div>
  <p class="fine center-note">Activities are adapted within trainer qualifications and are not medical treatment, physiotherapy or a substitute for clinical advice.</p>
</div></section>

<section class="section" id="programs"><div class="container">
  <div class="split wide-text reveal" style="align-items:end;margin-bottom:2.5rem">
    <div>{eyebrow("Thoughtfully designed")}<h2 class="h2">Different goals.<br><em>One community.</em></h2></div>
    <p class="lead">Our sessions are built around accessible movement, supportive coaching and a pace that respects individual starting points.</p>
  </div>
  <div class="program-list reveal">'''
    for i, (pid, title, im, desc, alt) in enumerate(PROGRAMMES, 1):
        b += f'''
    <a class="program-row" href="programmes.html#{pid}"><span class="idx">{i:02d}</span><div><h3>{title.replace("&", "&amp;")}</h3><p>{desc}</p></div><span class="arrow" aria-hidden="true">↗</span></a>'''
    b += f'''
  </div>
  <div class="good-to-know reveal"><b>Good to know</b><span>Members bring their own mat and water bottle. Session format, intensity and availability are confirmed by each community.</span></div>
</div></section>

<section class="section section-white" id="societies"><div class="container"><div class="split">
  <div class="split-media reveal">{img("societies", "Contemporary residential community landscape at dawn with mats laid out on the lawn", "(min-width:56rem) 45vw, 100vw")}</div>
  <div class="split-body reveal" data-d="1">
    {eyebrow("For RWAs &amp; residential management")}
    <h2 class="h2">Bring wellness<br><em>closer to home.</em></h2>
    <p class="lead" style="margin:1.25rem 0 1rem">A resident-funded community fitness experience, thoughtfully coordinated with your society.</p>
    {ticks(SOCIETY_POINTS)}
    <p class="fine">All activities are subject to written society approval, final operating arrangements and availability.</p>
    <div class="btn-row" style="margin-top:1.5rem"><a class="btn btn-primary" href="societies.html#request">Request a society presentation <span aria-hidden="true">↗</span></a><a class="link-arrow" href="societies.html">Pilot information <span aria-hidden="true">→</span></a></div>
  </div>
</div></div></section>

<section class="section section-green on-dark" id="first-community"><div class="container"><div class="split">
  <div class="reveal">{eyebrow("Our first community", "on-dark")}<h2 class="h2">Starting close<br>to <em>home.</em></h2>
    <p class="lead" style="margin-top:1.25rem">We are introducing the MOVANA concept at <span data-cfg="societyName">Corona Optus</span>, <span data-cfg="societyLocation">Sector 37C, Gurugram</span>. The proposed pilot is subject to society management approval.</p></div>
  <div class="location-card reveal" data-d="1"><span class="pin" aria-hidden="true"></span><strong data-cfg="societyName">Corona Optus</strong><span data-cfg="societyLocation">Sector 37C, Gurugram</span><small>Proposed community introduction</small></div>
</div></div></section>
{closing()}'''
    return b + footer()

def page_programmes():
    b = head("Programmes — MOVANA community fitness",
             "Community Fitness, Mobility & Flexibility, Active Ageing and Strength & Conditioning — trainer-guided, accessible sessions for residential communities.",
             "programmes.html") + header("programmes.html")
    b += page_hero("Thoughtfully designed", "Different goals.<br><em>One community.</em>",
                   "Our sessions are built around accessible movement, supportive coaching and a pace that respects individual starting points.")
    for i, (pid, title, im, desc, alt) in enumerate(PROGRAMMES):
        bg = "section-white" if i % 2 == 0 else ""
        flip = " flip" if i % 2 else ""
        b += f'''
<section class="section {bg}" id="{pid}"><div class="container"><div class="split{flip}">
  <div class="split-body reveal"><p class="idx-big">{i+1:02d}</p><h2 class="h2">{title.replace("&", "&amp;")}</h2>
    <p class="lead" style="margin-top:1.25rem">{desc}</p>
    <p style="margin-top:1.75rem"><a class="link-arrow" href="join.html">Register your interest <span aria-hidden="true">↗</span></a></p></div>
  <div class="split-media reveal" data-d="1">{img(im, alt, "(min-width:56rem) 45vw, 100vw")}</div>
</div></div></section>'''
    b += f'''
<section class="section"><div class="container">
  <div class="good-to-know reveal" style="margin-top:0"><b>Good to know</b><span>Members bring their own mat and water bottle. Session format, intensity and availability are confirmed by each community.</span></div>
</div></section>

<section class="section section-white"><div class="container">
  <div class="section-head center reveal">{eyebrow("Simple by design")}<h2 class="h2">Wellness,<br><em>within reach.</em></h2>
    <p class="lead">A considered experience from your first enquiry to your first session.</p></div>
  <ol class="steps reveal" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,15rem),1fr))">
    <li><h3>Find your community</h3><p>Check whether MOVANA is available in your residential society.</p></li>
    <li><h3>Share your goals</h3><p>Tell us what you are looking for and any relevant participation considerations.</p></li>
    <li><h3>Meet your trainer</h3><p>Get introduced to the trainer and the planned session format.</p></li>
    <li><h3>Move at your pace</h3><p>Join the community session and work within your comfort and ability.</p></li>
  </ol>
  <p class="fine center-note">Activities are adapted within trainer qualifications and are not medical treatment, physiotherapy or a substitute for clinical advice.</p>
</div></section>
{closing()}'''
    return b + footer()

def page_societies():
    b = head("For Societies & RWAs — MOVANA",
             "Bring wellness closer to home. A resident-funded community fitness experience, thoughtfully coordinated with your society. Request a MOVANA presentation.",
             "societies.html") + header("societies.html")
    b += page_hero("For RWAs &amp; residential management", "Bring wellness<br><em>closer to home.</em>",
                   "A resident-funded community fitness experience, thoughtfully coordinated with your society.",
                   '<div class="btn-row" style="margin-top:2rem"><a class="btn btn-accent" href="#request">Request a society presentation <span aria-hidden="true">↗</span></a><a class="btn btn-ghost" href="#pilot">Our first community</a></div>')
    b += f'''
<section class="section"><div class="container"><div class="split">
  <div class="split-body reveal">{eyebrow("What a society can expect")}<h2 class="h2">Thoughtfully coordinated<br>with <em>your community.</em></h2>
    {ticks(SOCIETY_POINTS, ' style="margin-top:1.5rem"')}
    <p class="fine">All activities are subject to written society approval, final operating arrangements and availability.</p></div>
  <div class="split-media reveal" data-d="1">{img("societies", "Contemporary residential community landscape at dawn with mats laid out on the lawn", "(min-width:56rem) 45vw, 100vw")}</div>
</div></div></section>

<section class="section section-green on-dark" id="pilot"><div class="container"><div class="split">
  <div class="reveal">{eyebrow("Our first community", "on-dark")}<h2 class="h2">Starting close<br>to <em>home.</em></h2>
    <p class="lead" style="margin-top:1.25rem">We are introducing the MOVANA concept at <span data-cfg="societyName">Corona Optus</span>, <span data-cfg="societyLocation">Sector 37C, Gurugram</span>. The proposed pilot is subject to society management approval.</p></div>
  <div class="location-card reveal" data-d="1"><span class="pin" aria-hidden="true"></span><strong data-cfg="societyName">Corona Optus</strong><span data-cfg="societyLocation">Sector 37C, Gurugram</span><small>Proposed community introduction</small></div>
</div></div></section>

<section class="section"><div class="container">
  <div class="section-head center reveal">{eyebrow("How it works")}<h2 class="h2">From first conversation<br>to <em>first session.</em></h2></div>
  <ol class="steps reveal" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,15rem),1fr))">
    <li><h3>Request a conversation</h3><p>Tell us about your society and we will connect with the RWA or management.</p></li>
    <li><h3>Introductory demonstration</h3><p>Can be arranged, subject to approval, so management and residents can experience a session.</p></li>
    <li><h3>Review trainer profiles</h3><p>Trainer profiles and credentials are shared for review before sessions begin.</p></li>
    <li><h3>Approval &amp; launch</h3><p>Sessions go ahead only with written society approval, with timings coordinated with community requirements.</p></li>
  </ol>
</div></section>

{faq(FAQ_ALL[3:])}

<section class="section" id="request"><div class="container"><div class="split wide-text" style="align-items:start">
  <div class="reveal">{eyebrow("Partner with MOVANA")}<h2 class="h2">Let&rsquo;s bring wellness<br><em>to your community.</em></h2>
    <p class="lead" style="margin-top:1.25rem;color:var(--muted)">Share a few details and we will get in touch to arrange a conversation and presentation.</p>
    {ticks(["Resident-funded membership model", "Written society approval before anything begins"], ' style="margin-top:1.5rem"')}</div>
  <div class="reveal" data-d="1">{SOON_NOTICE}{form_society()}</div>
</div></div></section>'''
    return b + footer()

def page_about():
    b = head("About MOVANA — a more human way to get moving",
             "MOVANA began with a simple thought: when movement is accessible, welcoming and guided well, more people can make it part of their lives.",
             "about.html") + header("about.html")
    b += page_hero("Why MOVANA exists", "A more human way<br>to <em>get moving.</em>",
                   "When movement is accessible, welcoming and guided well, more people can make it part of their lives.")
    b += f'''
<section class="section"><div class="container"><div class="split">
  <div class="reveal"><div class="split-media tall">{img("about", "Residents walking together on a tree-lined path inside a residential society", "(min-width:56rem) 45vw, 100vw")}</div><span class="photo-caption">A smaller step. A healthier everyday.</span></div>
  <div class="split-body reveal" data-d="1">
    <h2 class="h2">Neighbourhood-first<br>wellness, <em>one community at a time.</em></h2>
    <div class="prose" style="margin-top:1.5rem">
      <p>MOVANA began with a simple thought: when movement is accessible, welcoming and guided well, more people can make it part of their lives.</p>
      <p>We are building a neighbourhood-first wellness experience — one community at a time. No intimidating gym floor. No pressure to keep up. Just considered sessions, clear guidance and room to progress.</p>
    </div>
    <p class="pull" style="margin-top:2rem">This is more than fitness. This is a movement for a healthier, more connected life.</p>
    <div class="signature"><img src="images/logo-96.png" srcset="images/logo-96.png 1x, images/logo-192.png 2x" width="52" height="52" alt=""><span><b>MOVANA</b><small>Move Together. Live Better.</small></span></div>
  </div>
</div></div></section>

<section class="section section-white"><div class="container">
  <div class="split wide-text" style="align-items:start">
    <div class="reveal">{eyebrow("The MOVANA philosophy")}<h2 class="h2">Wellness should fit<br>into <em>real life.</em></h2></div>
    <div class="reveal prose" data-d="1"><p class="lead" style="color:var(--ink)">We believe feeling stronger, moving with confidence and finding your people should be part of everyday life — not another thing to travel across town for.</p>
      <p>MOVANA brings thoughtfully designed, trainer-guided movement sessions into residential communities. With adaptable bodyweight exercises, mobility work and a welcoming group environment, we make it easier to build a consistent practice at your own pace.</p></div>
  </div>
  <div class="value-strip reveal">
    <div><span class="num">01</span><strong>Movement for every stage</strong><small>Options shaped around ability and experience.</small></div>
    <div><span class="num">02</span><strong>Guidance that feels personal</strong><small>Supportive trainers and considered progressions.</small></div>
    <div><span class="num">03</span><strong>Community, naturally</strong><small>Wellness becomes part of where you live.</small></div>
  </div>
</div></section>

<section class="section"><div class="container narrow center reveal">
  {eyebrow("The belief behind it")}<h2 class="h2" style="margin-bottom:1.5rem">Movement brings people<br>closer — <em>to better health.</em></h2>
  <p class="lead">MOVANA was born from a simple belief: movement brings people closer to better health, greater happiness, and a stronger community. We bring refined, professionally guided fitness experiences directly into approved residential spaces — so consistency becomes natural.</p>
</div></section>
{closing()}'''
    return b + footer()

def page_join():
    b = head("Join MOVANA — register your interest",
             "Interested in MOVANA? Tell us a little about yourself and we'll share updates when sessions are available in your community. Includes health screening and FAQs.",
             "join.html") + header("join.html")
    b += page_hero("Your next step", "Make movement<br><em>part of your day.</em>",
                   "Interested in MOVANA? Tell us a little about yourself and we'll share updates when sessions are available in your community.",
                   '<p class="join-note">No pressure. Just a first step towards a more active everyday.</p>')
    b += f'''
<section class="section"><div class="container"><div class="split wide-text" style="align-items:start">
  <div class="reveal">{SOON_NOTICE}{form_resident()}</div>
  <div class="reveal" data-d="1">
    <div class="split-media" style="margin-bottom:1.75rem">{img("community", "Neighbours of all ages laughing together on a lawn after a community fitness session", "(min-width:56rem) 40vw, 100vw")}</div>
    <div class="contact-card" id="contact"><h3>Prefer to talk?</h3><p>Reach us directly. These channels switch on as soon as they are connected.</p>
      <div class="contact-grid">
        <a class="btn btn-primary" href="#join-form" data-contact="whatsapp" aria-disabled="true" data-text="Hello MOVANA, I would like to know more about your community wellness sessions.">Chat on WhatsApp <span class="soon">Coming soon</span></a>
        <a class="btn btn-outline" href="#join-form" data-contact="email" aria-disabled="true">Send an email <span class="soon">Coming soon</span></a>
      </div></div>
    <div class="contact-card" style="margin-top:1.25rem"><h3>Are you with an RWA or society management?</h3><p>Ask for an introductory demonstration and pilot information.</p>
      <a class="link-arrow" href="societies.html#request">Request a society presentation <span aria-hidden="true">↗</span></a></div>
  </div>
</div></div></section>
{HEALTH_SECTION}
{faq(FAQ_ALL)}'''
    return b + footer()

def page_health():
    h = head("Confidential Health Screening — MOVANA",
             "Confidential member health screening. Complete it in your browser and use Print / Save as PDF — your answers are never sent, saved or uploaded.",
             "health-screening.html")
    h = h.replace("{ANNOUNCE}", "")
    h = h.replace('<div class="announcement"><span class="dot" aria-hidden="true"></span>', '<div class="announcement"><span class="dot" aria-hidden="true"></span>MOVANA · Confidential member health screening')
    b = h + header("health-screening.html")
    def fieldx(label, name, typ="text", req=False, ph="", val=""):  # label wraps input: use for/id for a11y consistency
        i = "h-" + name.lower().replace(" / ", "-").replace(" ", "-").replace("/", "-")
        r = " required aria-required=\"true\"" if req else ""
        p = f' placeholder="{ph}"' if ph else ""
        v = f' value="{val}"' if val else ""
        return f'<div class="field"><label for="{i}">{label}</label><input id="{i}" name="{name}" type="{typ}"{r}{p}{v}></div>'
    def area(label, name):
        i = "h-" + name.lower().replace(" / ", "-").replace(" ", "-").replace("/", "-")
        return f'<div class="field"><label for="{i}">{label}</label><textarea id="{i}" name="{name}" rows="3"></textarea></div>'
    def checks(name, items, req=False):
        out = ""
        for it in items:
            val, txt = it if isinstance(it, tuple) else (it, it)
            out += f'<label class="check"><input type="checkbox" name="{name}" value="{html.escape(val)}"><span>{txt}</span></label>'
        return f'<div class="check-grid">{out}</div>'
    goals = [("Build strength", "Build strength / muscle"), ("General fitness", "Improve general fitness"), ("Mobility", "Improve mobility / flexibility"),
             ("Balance", "Improve balance / coordination"), ("Weight management", "Support healthy weight management"), ("Stamina", "Improve stamina / endurance"),
             ("Posture", "Improve posture / movement confidence"), ("Routine", "Build a consistent routine")]
    pain = [("None", "No current issue"), "Neck", "Shoulder", "Upper back", "Lower back", "Hip", "Knee", "Ankle / foot", "Wrist / hand / elbow", "Other"]
    hist = [("Heart disease / heart procedure",) * 2, ("High or low blood pressure",) * 2, ("Stroke / circulation condition",) * 2,
            ("Diabetes", "Diabetes (Type 1 or Type 2)"), ("Asthma / lung condition",) * 2, ("Dizziness / fainting / falls", "Dizziness / fainting / unexplained falls"),
            ("Seizures / epilepsy",) * 2, ("Osteoporosis", "Osteoporosis / low bone density"), ("Arthritis", "Arthritis / inflammatory joint condition"),
            ("Disc / spine / nerve condition",) * 2, ("Recent injury / fracture",) * 2, ("Recent surgery / hospitalisation", "Surgery / hospitalisation in last 12 months"),
            ("Cancer / ongoing treatment",) * 2, ("Kidney condition",) * 2, ("Neurological condition", "Neurological condition affecting movement"),
            ("Pregnant / recently given birth", "Pregnant / recently given birth (if relevant)"), ("Other ongoing condition", "Other ongoing medical condition"), ("None disclosed", "None of these")]
    ack = ["I confirm the information is accurate to the best of my knowledge.", "I will update MOVANA if my health or exercise restrictions change.",
           "I understand trainers do not diagnose or treat medical conditions.", "I understand MOVANA may request medical guidance before participation where appropriate."]
    ackh = "".join(f'<label class="check"><input type="checkbox" required><span>{a}</span></label>' for a in ack)
    b += f'''
<section class="screening-wrap"><div class="container">
  <div class="screening-head">
    {eyebrow("Member wellbeing")}
    <h1>Start with what<br><em>your body needs.</em></h1>
    <p>This confidential screening helps the MOVANA team understand your current goals, movement limitations and health considerations before a session. Please answer honestly. You may leave any non-essential field blank.</p>
    <div class="privacy-alert"><strong>Your privacy matters.</strong> This page does not send, save or upload your answers. When you select “Print / Save as PDF”, your browser opens its print dialogue. Save or print the completed form and share it directly with an authorised MOVANA representative using an agreed confidential method. Do not share it in public resident groups.</div>
    <div class="dl-links no-print"><span>Prefer paper?</span><a href="assets/movana-member-health-screening.pdf" target="_blank" rel="noopener">Printable form (PDF)</a><a href="assets/movana-member-health-screening-editable.docx" download>Editable form (DOCX)</a></div>
  </div>
  <form class="form-card screening-form" id="screeningForm" autocomplete="off" aria-label="Confidential health screening. Not submitted or stored.">
    <h2>01 — Member details</h2>
    <div class="field-grid">
      {fieldx("Full name", "Full name", req=True)}
      {fieldx("Age / date of birth", "Age / date of birth", ph="Age or DD/MM/YYYY")}
      {fieldx("Mobile number", "Mobile number", "tel")}
      {fieldx("Society / tower / flat", "Society / tower / flat", val="Corona Optus, Sector 37C, Gurugram")}
      {fieldx("Emergency contact name", "Emergency contact name")}
      {fieldx("Emergency contact number", "Emergency contact number", "tel")}
    </div>
    <h2>02 — Your goals</h2>
    {checks("Goals", goals)}
    {area("What is your main goal?", "Main goal")}

    <h2>03 — Current pain, discomfort or movement limitations</h2>
    <p class="fine-p">Do you currently experience pain, stiffness, discomfort, weakness, numbness or restricted movement?</p>
    {checks("Pain areas", pain)}
    <div class="field-grid">
      {fieldx("Which side / area and how long?", "Pain location and duration")}
      <div class="field"><label for="h-pain-intensity">Typical intensity</label><select id="h-pain-intensity" name="Pain intensity"><option value="">Choose</option><option>Mild</option><option>Moderate</option><option>Severe</option></select></div>
      {fieldx("When does it occur?", "Pain timing", ph="At rest, during movement, after activity...")}
      {fieldx("What worsens or eases it?", "Pain triggers")}
    </div>
    {area("Any movement or activity you have been advised to avoid?", "Movement restrictions")}

    <h2>04 — Health history</h2>
    <p class="fine-p">Have you ever been diagnosed with, treated for, or advised about any of these conditions? Tick all that apply.</p>
    {checks("Health history", hist)}
    {area("Relevant diagnosis, current status, treatment, medication or clinician advice (please share only what is relevant to exercise):", "Relevant health details")}
    {area("Allergies or emergency-relevant information:", "Allergies / emergency information")}

    <h2>05 — Exercise readiness</h2>
    <p class="fine-p">For each question, select Yes, No or Unsure. If you answer Yes or Unsure, discuss this with MOVANA before participating. Do not exercise through concerning symptoms.</p>
    <div id="readinessQuestions"></div>
    {area("Details for any Yes / Unsure answer:", "Readiness details")}

    <h2>06 — Acknowledgement</h2>
    <div class="check-grid">{ackh}</div>
    <div class="field-grid">
      {fieldx("Member signature (type full name)", "Member signature", req=True)}
      {fieldx("Date", "Date", "date", req=True)}
    </div>
    <div class="screening-actions">
      <button type="button" class="btn btn-primary" id="printForm">Print / Save as PDF <span aria-hidden="true">↓</span></button>
      <a class="btn btn-outline" href="index.html">Return to MOVANA <span aria-hidden="true">↗</span></a>
    </div>
    <p class="screening-note">If you report chest discomfort, fainting, unusual breathlessness, a recent significant injury or another concerning symptom, do not begin a session until appropriately reviewed. This screening is not a diagnosis or medical clearance. In an emergency, contact local emergency services.</p>
  </form>
</div></section>'''
    script = '''
<script>
/* Privacy: this form has no action, is never submitted and nothing is stored or transmitted. Print / Save as PDF only. */
(function(){
  var form=document.getElementById("screeningForm");
  form.addEventListener("submit",function(e){e.preventDefault();});
  var qs=[
    "Have you experienced chest pain, pressure or tightness during activity or at rest recently?",
    "Have you fainted, nearly fainted, or had unexplained dizziness during activity?",
    "Do you experience unusual breathlessness with light activity or at rest?",
    "Has a healthcare professional told you that you have a heart or circulation condition needing exercise restrictions?",
    "Do you have a condition, injury, recent operation or symptom that could worsen with exercise?",
    "Are you currently experiencing fever, acute illness or a new or worsening symptom?"
  ];
  var host=document.getElementById("readinessQuestions");
  qs.forEach(function(q,i){
    var row=document.createElement("div");row.className="readiness-row";
    var title=document.createElement("p");title.textContent=q;row.appendChild(title);
    var opts=document.createElement("div");opts.className="opts";
    ["Yes","No","Unsure"].forEach(function(v){
      var label=document.createElement("label");
      var input=document.createElement("input");input.type="radio";input.name="Readiness "+(i+1);input.value=v;input.required=true;
      label.appendChild(input);label.appendChild(document.createTextNode(v));opts.appendChild(label);
    });
    row.appendChild(opts);host.appendChild(row);
  });
  document.getElementById("printForm").addEventListener("click",function(){
    if(!form.reportValidity())return;
    window.print();
  });
})();
</script>'''
    b += footer(float_btn=False)
    b = b.replace("</body>", script + "\n</body>")
    return b

def page_404():
    h = head("Page not found — MOVANA", "This page could not be found.", "404.html", noindex=True)
    b = h + header("") + '''
<section class="nf"><div class="container narrow"><p class="big" aria-hidden="true">404</p>
  <h1 class="h2" style="margin:1rem 0">We couldn’t find that page.</h1>
  <p class="lead">It may have moved. Head back to the start, or explore what MOVANA offers.</p>
  <div class="btn-row" style="justify-content:center;margin-top:2rem"><a class="btn btn-primary" href="index.html">Back to Home</a><a class="btn btn-outline" href="programmes.html">See Programmes</a></div>
</div></section>'''
    return b + footer()

pages = {"index.html": page_index(), "programmes.html": page_programmes(), "societies.html": page_societies(),
         "about.html": page_about(), "join.html": page_join(), "health-screening.html": page_health(), "404.html": page_404()}
for name, content in pages.items():
    open(name, "w", encoding="utf-8").write(content.replace("{ANNOUNCE}", ANNOUNCE))

urls = ["", "programmes.html", "societies.html", "about.html", "join.html", "health-screening.html"]
open("sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f'  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n' for u in urls) + '</urlset>\n')
open("robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")
open("site.webmanifest", "w").write('''{
  "name": "MOVANA — Move Together. Live Better.",
  "short_name": "MOVANA",
  "start_url": "./",
  "scope": "./",
  "display": "browser",
  "background_color": "#F7F3EE",
  "theme_color": "#19372E",
  "icons": [
    {"src": "images/icon-192.png", "sizes": "192x192", "type": "image/png"},
    {"src": "images/icon-512.png", "sizes": "512x512", "type": "image/png"}
  ]
}
''')
print("built", list(pages))
