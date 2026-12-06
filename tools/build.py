#!/usr/bin/env python3
"""Generates the static MOVANA pages (shared header/footer/head in one place).
Run from the repo root:  python3 tools/build.py
Output: index.html, programmes.html, societies.html, about.html, join.html, 404.html,
        sitemap.xml, robots.txt, site.webmanifest.  All asset paths are relative so the site works
        under /movana-site/ (GitHub Pages project path) and at a custom domain root later."""
import html, datetime
SITE = "https://vikassingh7503.github.io/movana-site/"   # change here if a custom domain is added
TODAY = "2026-12-06"
OG = SITE + "images/og-image.jpg"

NAV = [("index.html", "Home"), ("programmes.html", "Programmes"), ("societies.html", "For Societies"), ("about.html", "About")]

IMG = {  # name: (large, small, aspect-w, aspect-h)
    "group-fitness": (960, 560, 4, 3), "mobility": (960, 560, 4, 3), "active-ageing": (960, 560, 4, 3),
    "community": (960, 560, 4, 3), "societies": (960, 560, 4, 3), "about": (900, 540, 3, 4), "hero": (1600, 900, 16, 9)}

def img(name, alt, sizes, cls="", eager=False):
    big, small, aw, ah = IMG[name]
    bh, sh = round(big * ah / aw), round(small * ah / aw)
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="images/{name}-{big}.webp" srcset="images/{name}-{small}.webp {small}w, images/{name}-{big}.webp {big}w" '
            f'sizes="{sizes}" width="{big}" height="{bh}" alt="{html.escape(alt)}" {load}>')

def head(title, desc, page, extra="", noindex=False):
    url = SITE + ("" if page == "index.html" else page)
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    canon = "" if noindex else f'<link rel="canonical" href="{url}">'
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
<meta name="twitter:image" content="{OG}">'''
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#19372E">
{robots}{canon}
{og}
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<script>document.documentElement.className+=' js';</script>
<link rel="stylesheet" href="style.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>'''

def header(active):
    links = "".join(
        f'<a class="nav-link" href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a>' for h, t in NAV)
    cur = ' aria-current="page"' if active == "join.html" else ""
    return f'''
<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="index.html" aria-label="MOVANA home"><span class="brand-mark" aria-hidden="true">M</span><span class="brand-name">MOVANA</span></a>
    <div class="nav-panel" id="nav-panel">
      <nav aria-label="Main"><div class="nav-links">{links}</div></nav>
      <div class="nav-cta"><a class="btn btn-primary" href="join.html"{cur}>Join the Movement</a></div>
    </div>
    <a class="btn btn-primary btn-sm header-cta" href="join.html"{cur}>Join the Movement</a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav-panel" aria-label="Open menu"><span class="bars" aria-hidden="true"></span></button>
  </div>
</header>
<main id="main">'''

FOOTER = '''
</main>
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <a class="brand" href="index.html" aria-label="MOVANA home"><span class="brand-mark" aria-hidden="true">M</span><span class="brand-name">MOVANA</span></a>
        <p class="footer-tag">Move Together. Live Better.<br>Professionally guided community fitness, right where you live.</p>
      </div>
      <div>
        <h4>Explore</h4>
        <ul>
          <li><a href="index.html">Home</a></li>
          <li><a href="programmes.html">Programmes</a></li>
          <li><a href="about.html">About MOVANA</a></li>
          <li><a href="join.html">Join &amp; Contact</a></li>
        </ul>
      </div>
      <div>
        <h4>For societies</h4>
        <ul>
          <li><a href="societies.html">Pilot information</a></li>
          <li><a href="societies.html#request">Request a Presentation</a></li>
          <li><a href="societies.html#pilot">Corona Optus pilot</a></li>
        </ul>
      </div>
      <div class="foot-contact">
        <h4>Get in touch</h4>
        <div><a href="join.html#join-form" data-contact="whatsapp" aria-disabled="true" data-text="Hello MOVANA, I would like to know more.">WhatsApp<em class="soon-tag soon">Coming soon</em></a></div>
        <div><a href="join.html#join-form" data-contact="email" aria-disabled="true">Email<em class="soon-tag soon">Coming soon</em></a></div>
        <div><a href="join.html#join-form">Leave your details</a></div>
        <div><span class="soon-line">Corona Optus, Sector 37C, Gurugram</span></div>
      </div>
    </div>
    <div class="footer-legal">
      <p>Launch-stage proposal. Program details subject to finalisation and written society approval. Not medical advice.</p>
      <p>&copy; 2026 MOVANA. All rights reserved.</p>
    </div>
  </div>
</footer>
<script src="config.js"></script>
<script src="site.js" defer></script>
</body>
</html>
'''

def eyebrow(t, cls=""):
    return f'<p class="eyebrow {cls}">{t}</p>'

def cta_band(h="Ready to move together?", p="Tell us you're interested and we will contact you once the program is approved.",
             primary=("join.html", "Join the Movement"), secondary=("societies.html", "For Societies")):
    return f'''
<section class="section"><div class="container reveal">
  <div class="cta-band">
    <div><h2 class="h2">{h}</h2><p class="lead">{p}</p></div>
    <div class="btn-row"><a class="btn btn-accent" href="{primary[0]}">{primary[1]}</a><a class="btn btn-ghost" href="{secondary[0]}">{secondary[1]}</a></div>
  </div>
</div></section>'''

PROGRAMMES = [
    ("group-fitness", "Group Fitness", "group-fitness",
     "Energising, coach-led sessions where neighbours train side by side. Every movement comes with an easier and a stronger option, so first-timers and regulars share the same lawn.",
     ["Guided by a professional trainer", "Options for every ability and goal", "Social, motivating, and easy to stick with"],
     "Group fitness session with resistance bands on a lawn in a residential society"),
    ("mobility", "Mobility & Flexibility", "mobility",
     "Slower, mindful sessions that ease stiffness and build comfortable range of movement. A calm counterweight to long desk days and busy schedules.",
     ["Gentle stretching and joint-friendly flows", "Suitable for beginners and returning movers", "Bring your mat — we bring the guidance"],
     "A woman in a mobility stretch on a mat beside a residential building"),
    ("active-ageing", "Active Ageing", "active-ageing",
     "Supportive strength, balance and mobility work designed so older residents can keep moving with confidence, with seated and standing options throughout.",
     ["Chair-supported and standing options", "Unhurried pace with a trainer close by", "Designed around independence and confidence"],
     "Senior residents doing gentle seated and standing exercises in a landscaped garden"),
    ("community", "Community Sessions", "community",
     "Open, friendly sessions for the whole society, and a good reason to step outside, meet your neighbours and build a shared routine together.",
     ["Open to residents of all ages and abilities", "A relaxed way to meet neighbours", "Bring your mat and water — that is all"],
     "Neighbours of all ages laughing together on a lawn after a community fitness session"),
]

def form_resident():
    return '''
<form class="form-card" id="join-form" data-form="resident" novalidate aria-label="Join MOVANA">
  <div class="field"><label for="r-name">Full name</label><input id="r-name" name="name" type="text" autocomplete="name" required aria-required="true"><p class="error">Please enter your name.</p></div>
  <div class="row-2">
    <div class="field"><label for="r-phone">Mobile / WhatsApp</label><input id="r-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required aria-required="true"><p class="error">Please enter a valid mobile number.</p></div>
    <div class="field"><label for="r-email">Email <span class="opt">(optional)</span></label><input id="r-email" name="email" type="email" autocomplete="email"><p class="error">Please enter a valid email address.</p></div>
  </div>
  <div class="field"><label for="r-society">Your society <span class="opt">(optional)</span></label><input id="r-society" name="society" type="text" autocomplete="off"><p class="hint">For example: Corona Optus, Sector 37C.</p></div>
  <div class="field"><label for="r-interest">I am most interested in <span class="opt">(optional)</span></label>
    <select id="r-interest" name="interest"><option value="">Not sure yet</option><option>Group Fitness</option><option>Mobility &amp; Flexibility</option><option>Active Ageing</option><option>Community Sessions</option></select></div>
  <div class="hp" aria-hidden="true"><label>Website <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
  <button class="btn btn-primary" type="submit" style="width:100%">Submit Interest</button>
  <p class="form-foot">We will contact you once the program is approved. We use your details only to get in touch about MOVANA.</p>
  <div class="form-status" role="status" aria-live="polite"></div>
</form>'''

def form_society():
    return '''
<form class="form-card" id="enquiry-form" data-form="society" novalidate aria-label="Request a presentation">
  <div class="field"><label for="s-name">Your name</label><input id="s-name" name="name" type="text" autocomplete="name" required aria-required="true"><p class="error">Please enter your name.</p></div>
  <div class="field"><label for="s-role">Your role</label>
    <select id="s-role" name="role" required aria-required="true"><option value="">Select…</option><option>RWA / committee member</option><option>Society management</option><option>Resident</option><option>Other</option></select><p class="error">Please choose your role.</p></div>
  <div class="field"><label for="s-society">Society name</label><input id="s-society" name="society" type="text" autocomplete="organization" required aria-required="true"><p class="error">Please enter your society name.</p></div>
  <div class="row-2">
    <div class="field"><label for="s-phone">Mobile / WhatsApp</label><input id="s-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required aria-required="true"><p class="error">Please enter a valid mobile number.</p></div>
    <div class="field"><label for="s-email">Email <span class="opt">(optional)</span></label><input id="s-email" name="email" type="email" autocomplete="email"><p class="error">Please enter a valid email address.</p></div>
  </div>
  <div class="field"><label for="s-msg">Anything we should know <span class="opt">(optional)</span></label><textarea id="s-msg" name="message"></textarea></div>
  <div class="hp" aria-hidden="true"><label>Website <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
  <button class="btn btn-primary" type="submit" style="width:100%">Request a Presentation</button>
  <p class="form-foot">Complimentary demonstration. No payment from the society — memberships are resident-funded.</p>
  <div class="form-status" role="status" aria-live="polite"></div>
</form>'''

SOON_NOTICE = '<div class="notice" data-soon-only style="margin-bottom:1.25rem"><span aria-hidden="true">ℹ️</span><p><strong>Enquiries open very soon.</strong> You can preview the form now, but nothing is sent until our enquiry line is switched on.</p></div>'

def page_index():
    h = head("MOVANA — Move Together. Live Better.",
             "MOVANA brings professionally guided community fitness and wellness into residential societies. Launching at Corona Optus, Sector 37C, Gurugram.",
             "index.html",
             extra='<link rel="preload" as="image" type="image/webp" imagesrcset="images/hero-900.webp 900w, images/hero-1600.webp 1600w" imagesizes="100vw">\n'
                   '<script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","name":"MOVANA","url":"' + SITE + '","logo":"' + SITE + 'images/icon-512.png","description":"Professionally guided community fitness and wellness in residential societies."}</script>\n')
    b = h + header("index.html")
    b += f'''
<section class="hero">
  <div class="hero-media"><img src="images/hero-1600.webp" srcset="images/hero-900.webp 900w, images/hero-1600.webp 1600w" sizes="100vw" width="1600" height="900" alt="Neighbours of different ages doing a guided morning fitness session on a lawn in a residential society" fetchpriority="high" decoding="async"></div>
  <div class="container hero-inner">
    <div style="max-width:40rem">
      {eyebrow("Community Fitness &amp; Wellness")}
      <h1 class="display">Move Together.<span>Live Better.</span></h1>
      <p class="lead">Professionally guided sessions designed for real life — inclusive, elevated, and right where you live.</p>
      <div class="btn-row"><a class="btn btn-light" href="join.html">Start Your Journey</a><a class="btn btn-ghost" href="societies.html">For Societies</a></div>
      <p class="hero-note">Launching at Corona Optus, Sector 37C, Gurugram</p>
    </div>
  </div>
</section>

<section class="section"><div class="container">
  <div class="split">
    <div class="split-body reveal">
      {eyebrow("The MOVANA Story")}
      <h2 class="h2">Fitness should feel effortless and for everyone.</h2>
      <div class="prose" style="margin-top:1.5rem">
        <p>MOVANA was born from a simple belief: movement brings people closer to better health, greater happiness, and a stronger community.</p>
        <p>We bring refined, professionally guided fitness experiences directly into approved residential spaces — so consistency becomes natural.</p>
      </div>
      <p style="margin-top:1.75rem"><a class="link-arrow" href="about.html">Read our story <span aria-hidden="true">→</span></a></p>
    </div>
    <div class="split-media tall reveal" data-d="1">{img("about", "Residents walking together on a tree-lined path inside a residential society", "(min-width:56rem) 45vw, 100vw")}</div>
  </div>
</div></section>

<section class="section section-white"><div class="container">
  <div class="section-head center reveal">{eyebrow("The Experience")}<h2 class="h2">Beautiful outdoor sessions, guided and supportive.</h2>
    <p class="lead">Thoughtfully designed sessions in beautiful outdoor settings — guided, supportive, and elevated.</p></div>
  <div class="gallery reveal">
    <figure>{img("group-fitness", "Group fitness session on the lawn", "(min-width:48rem) 40vw, 100vw")}<figcaption>Group Fitness</figcaption></figure>
    <figure>{img("mobility", "Mobility and flexibility on a mat", "(min-width:48rem) 30vw, 100vw")}<figcaption>Mobility &amp; Flexibility</figcaption></figure>
    <figure>{img("community", "Neighbours together after a session", "(min-width:48rem) 30vw, 100vw")}<figcaption>Community Sessions</figcaption></figure>
  </div>
</div></section>

<section class="section"><div class="container">
  <div class="section-head reveal">{eyebrow("What We Offer")}<h2 class="h2">Four ways to move together.</h2></div>
  <div class="grid grid-4">'''
    for i, (key, title, im, blurb, _t, alt) in enumerate(PROGRAMMES):
        b += f'''
    <article class="card reveal" data-d="{i % 4}"><div class="card-media">{img(im, alt, "(min-width:62rem) 22vw, (min-width:36rem) 45vw, 100vw")}</div>
      <div class="card-body"><h3 class="h3">{title}</h3><p>{blurb.split(". ")[0].rstrip(".")}.</p><a class="link-arrow" href="programmes.html#{key}">Learn more <span aria-hidden="true">→</span></a></div></article>'''
    b += f'''
  </div>
</div></section>

<section class="section section-green on-dark"><div class="container">
  <div class="split">
    <div class="reveal">
      {eyebrow("For RWA &amp; Management", "on-dark")}
      <h2 class="h2">Bring elevated fitness to your society.</h2>
      <ul class="ticks" style="margin:1.5rem 0 2rem">
        <li>Complimentary demonstration + time-limited pilot</li>
        <li>Named trainers &amp; credentials submitted in advance</li>
        <li>Resident-funded — no payment from the society</li>
        <li>Timings coordinated with existing programs</li>
      </ul>
      <div class="btn-row"><a class="btn btn-light" href="societies.html#request">Request a Presentation</a><a class="btn btn-ghost" href="societies.html">Pilot information</a></div>
    </div>
    <div class="society-card reveal" data-d="1">{img("societies", "A landscaped residential society lawn with yoga mats laid out at dawn", "(min-width:56rem) 40vw, 100vw")}
      <div class="body"><p class="label">First Society</p><p class="name">Corona Optus</p><p>Sector 37C, Gurugram</p><p class="note">Proposed pilot subject to management approval.</p></div></div>
  </div>
</div></section>
{cta_band()}'''
    return b + FOOTER

def page_programmes():
    b = head("Programmes — MOVANA community fitness",
             "Group Fitness, Mobility & Flexibility, Active Ageing and Community Sessions — professionally guided and adapted to your ability, in your own residential society.",
             "programmes.html") + header("programmes.html")
    b += f'''
<section class="page-hero on-dark"><div class="container">
  {eyebrow("Programmes", "on-dark")}
  <h1>Sessions for every ability, right where you live.</h1>
  <p class="lead">Four professionally guided formats, each adapted to your ability and goals — held in beautiful outdoor spaces inside your society.</p>
</div></section>'''
    for i, (key, title, im, blurb, ticks, alt) in enumerate(PROGRAMMES):
        bg = "section-white" if i % 2 == 0 else ""
        flip = " flip" if i % 2 else ""
        lis = "".join(f"<li>{t}</li>" for t in ticks)
        b += f'''
<section class="section {bg}" id="{key}"><div class="container"><div class="split{flip}">
  <div class="split-body reveal">{eyebrow(f"Programme {i+1:02d}")}<h2 class="h2">{title}</h2>
    <p class="prose" style="margin-top:1.25rem"><span style="color:var(--muted)">{blurb}</span></p>
    <ul class="ticks" style="margin-top:1.25rem">{lis}</ul>
    <p style="margin-top:1.5rem"><a class="link-arrow" href="join.html">Register your interest <span aria-hidden="true">→</span></a></p></div>
  <div class="split-media reveal" data-d="1">{img(im, alt, "(min-width:56rem) 45vw, 100vw")}</div>
</div></div></section>'''
    b += f'''
<section class="section"><div class="container">
  <div class="section-head center reveal">{eyebrow("Before you come")}<h2 class="h2">Simple to start.</h2></div>
  <ol class="steps cols-3 reveal">
    <li><h3>Bring your mat and water</h3><p>That is everything you need. Sessions are adapted to your ability.</p></li>
    <li><h3>Move at your own level</h3><p>Every session is guided by a professional, with options so you can work at a pace that suits you.</p></li>
    <li><h3>Build a routine</h3><p>Sessions happen where you live, so showing up becomes natural.</p></li>
  </ol>
  <p class="center" style="margin-top:2rem;font-size:.9375rem;color:var(--soft)">Sessions are general fitness and wellness, not medical advice. Please check with your doctor if you have a health concern.</p>
</div></section>
{cta_band("Find your session.")}'''
    return b + FOOTER

def page_societies():
    b = head("For Societies & RWAs — MOVANA pilot",
             "Bring professionally guided fitness to your society with a complimentary demonstration and a time-limited, resident-funded pilot. Request a presentation from MOVANA.",
             "societies.html") + header("societies.html")
    b += f'''
<section class="page-hero on-dark"><div class="container">
  {eyebrow("For RWA &amp; Management", "on-dark")}
  <h1>Bring elevated fitness to your society.</h1>
  <p class="lead">A complimentary demonstration and a time-limited pilot — resident-funded, with named trainers and credentials shared in advance.</p>
  <div class="btn-row" style="margin-top:2rem"><a class="btn btn-accent" href="#request">Request a Presentation</a><a class="btn btn-ghost" href="#pilot">See the pilot</a></div>
</div></section>

<section class="section"><div class="container"><div class="grid grid-4">
  <div class="tile reveal"><h3 class="h3">Complimentary demonstration</h3><p>See MOVANA first-hand, followed by a time-limited pilot.</p></div>
  <div class="tile reveal" data-d="1"><h3 class="h3">Named trainers</h3><p>Trainers and their credentials are submitted to management in advance.</p></div>
  <div class="tile reveal" data-d="2"><h3 class="h3">Resident-funded</h3><p>No payment from the society — memberships are funded by residents.</p></div>
  <div class="tile reveal" data-d="3"><h3 class="h3">Fits your calendar</h3><p>Timings are coordinated with your existing programs.</p></div>
</div></div></section>

<section class="section section-green on-dark" id="pilot"><div class="container"><div class="split">
  <div class="reveal">{eyebrow("First Society", "on-dark")}<h2 class="h2">Launching at Corona Optus.</h2>
    <p class="lead" style="margin-top:1.25rem">Sector 37C, Gurugram is where MOVANA begins. This is a proposed pilot, subject to management approval and finalisation of program details.</p>
    <p style="margin-top:1.25rem;color:#d9e3d4">We bring refined, professionally guided fitness experiences directly into approved residential spaces — so consistency becomes natural.</p></div>
  <div class="society-card reveal" data-d="1">{img("societies", "A landscaped residential society lawn with yoga mats laid out at dawn", "(min-width:56rem) 40vw, 100vw")}
    <div class="body"><p class="label">First Society</p><p class="name">Corona Optus</p><p>Sector 37C, Gurugram</p><p class="note">Proposed pilot subject to management approval.</p></div></div>
</div></div></section>

<section class="section"><div class="container">
  <div class="section-head center reveal">{eyebrow("How a pilot works")}<h2 class="h2">From first conversation to first session.</h2></div>
  <ol class="steps reveal" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,15rem),1fr))">
    <li><h3>Request a presentation</h3><p>Tell us about your society and we will arrange a presentation for the RWA or management.</p></li>
    <li><h3>See a demonstration</h3><p>A complimentary demonstration so management and residents can experience the sessions.</p></li>
    <li><h3>Review trainers &amp; approve</h3><p>Named trainers and their credentials are submitted in advance, and the program goes ahead only with written society approval.</p></li>
    <li><h3>Run a time-limited pilot</h3><p>Resident-funded sessions at times coordinated with your existing programs.</p></li>
  </ol>
</div></section>

<section class="section section-white"><div class="container narrow">
  <div class="section-head center reveal">{eyebrow("Questions")}<h2 class="h2">What management usually asks.</h2></div>
  <div class="faq reveal">
    <details><summary>Does the society pay anything?</summary><p>No. MOVANA is resident-funded, so there is no payment from the society.</p></details>
    <details><summary>Will it clash with existing programs?</summary><p>No — timings are coordinated with the programs already running in your society.</p></details>
    <details><summary>Who will be training residents?</summary><p>Named trainers, with their credentials submitted to management in advance of any session.</p></details>
    <details><summary>Is the Corona Optus pilot confirmed?</summary><p>It is a proposed pilot, subject to management approval and written society approval. Program details are still being finalised.</p></details>
    <details><summary>Is this medical advice?</summary><p>No. Sessions are general fitness and wellness and are adapted to each person’s ability.</p></details>
  </div>
</div></section>

<section class="section" id="request"><div class="container"><div class="split wide-text" style="align-items:start">
  <div class="reveal">{eyebrow("Request a Presentation")}<h2 class="h2">Let us come and present to your society.</h2>
    <p class="lead" style="margin-top:1.25rem">Share a few details and we will get in touch to arrange a presentation and a complimentary demonstration.</p>
    <ul class="ticks" style="margin-top:1.5rem"><li>Complimentary demonstration + time-limited pilot</li><li>Resident-funded — no payment from the society</li><li>Written society approval before anything begins</li></ul></div>
  <div class="reveal" data-d="1">{SOON_NOTICE}{form_society()}</div>
</div></div></section>'''
    return b + FOOTER

def page_about():
    b = head("About MOVANA — Fitness for everyone, where you live",
             "MOVANA was born from a simple belief: movement brings people closer to better health, greater happiness, and a stronger community.",
             "about.html") + header("about.html")
    b += f'''
<section class="page-hero on-dark"><div class="container">
  {eyebrow("The MOVANA Story", "on-dark")}
  <h1>Fitness should feel effortless and for everyone.</h1>
  <p class="lead">Move Together. Live Better.</p>
</div></section>

<section class="section"><div class="container"><div class="split">
  <div class="split-media tall reveal">{img("about", "Residents walking together on a tree-lined path inside a residential society", "(min-width:56rem) 45vw, 100vw")}</div>
  <div class="split-body reveal" data-d="1">
    <h2 class="h2">Born from a simple belief.</h2>
    <div class="prose" style="margin-top:1.5rem">
      <p>MOVANA was born from a simple belief: movement brings people closer to better health, greater happiness, and a stronger community.</p>
      <p>We bring refined, professionally guided fitness experiences directly into approved residential spaces — so consistency becomes natural.</p>
    </div>
    <p class="pull" style="margin-top:2rem">This is more than fitness. This is a movement for a healthier, more connected life.</p>
  </div>
</div></div></section>

<section class="section section-white"><div class="container">
  <div class="section-head center reveal">{eyebrow("What we stand for")}<h2 class="h2">Inclusive, elevated, and close to home.</h2></div>
  <div class="grid grid-3">
    <div class="tile reveal"><h3 class="h3">Inclusive</h3><p>Sessions are adapted to your ability and goals, so everyone from first-timers to seniors can join in.</p></div>
    <div class="tile reveal" data-d="1"><h3 class="h3">Professionally guided</h3><p>Named trainers, with credentials submitted to society management in advance.</p></div>
    <div class="tile reveal" data-d="2"><h3 class="h3">Right where you live</h3><p>We come to approved residential spaces, so consistency becomes natural.</p></div>
  </div>
</div></section>

<section class="section"><div class="container">
  <div class="section-head center reveal">{eyebrow("How MOVANA works")}<h2 class="h2">Simple for residents, respectful of societies.</h2></div>
  <ol class="steps cols-3 reveal">
    <li><h3>A society approves</h3><p>MOVANA begins with a complimentary demonstration and a time-limited pilot, only with written society approval.</p></li>
    <li><h3>Residents join</h3><p>Memberships are resident-funded. Bring your mat and water; the sessions are adapted to you.</p></li>
    <li><h3>Movement becomes a habit</h3><p>With guided sessions on your doorstep, staying consistent stops feeling like effort.</p></li>
  </ol>
</div></section>
{cta_band("Be part of the movement.")}'''
    return b + FOOTER

def page_join():
    b = head("Join MOVANA — register your interest",
             "Register your interest in MOVANA community fitness. Resident-funded memberships, sessions adapted to your ability. We will contact you once the program is approved.",
             "join.html") + header("join.html")
    b += f'''
<section class="page-hero on-dark"><div class="container">
  {eyebrow("Join &amp; Contact", "on-dark")}
  <h1>Join MOVANA.</h1>
  <p class="lead">Resident-funded memberships. Sessions adapted to your ability. Bring your mat and water.</p>
</div></section>

<section class="section"><div class="container"><div class="split wide-text" style="align-items:start">
  <div class="reveal">{SOON_NOTICE}{form_resident()}</div>
  <div class="reveal" data-d="1">
    <h2 class="h3" style="margin-bottom:1rem">What happens next</h2>
    <ul class="ticks"><li>We will contact you once the program is approved.</li><li>Sessions are adapted to your ability and goals.</li><li>Bring your mat and water — that is all you need.</li></ul>
    <div class="contact-card" id="contact" style="margin-top:2rem"><h3>Prefer to talk?</h3><p>Reach us directly. These channels switch on as soon as the first program is approved.</p>
      <div class="contact-grid">
        <a class="btn btn-primary" href="#join-form" data-contact="whatsapp" aria-disabled="true" data-text="Hello MOVANA, I would like to join.">Chat on WhatsApp <span class="soon">Coming soon</span></a>
        <a class="btn btn-outline" href="#join-form" data-contact="email" aria-disabled="true">Send an email <span class="soon">Coming soon</span></a>
      </div></div>
    <div class="contact-card" style="margin-top:1.25rem"><h3>Are you with an RWA or society management?</h3><p>Ask for a complimentary demonstration and pilot information.</p>
      <a class="link-arrow" href="societies.html#request">Request a Presentation <span aria-hidden="true">→</span></a></div>
  </div>
</div></div></section>'''
    return b + FOOTER

def page_404():
    extra = ''
    h = head("Page not found — MOVANA", "This page could not be found.", "404.html", noindex=True)
    # <base> makes relative links/assets work from any depth of a missing URL. Derived from SITE (path of the site root).
    from urllib.parse import urlparse
    h = h.replace('<meta name="theme-color"', '<base href="%s">\n<meta name="theme-color"' % (urlparse(SITE).path or '/'), 1)
    b = h + header("") + '''
<section class="nf"><div class="container narrow"><p class="big" aria-hidden="true">404</p>
  <h1 class="h2" style="margin:1rem 0">We couldn’t find that page.</h1>
  <p class="lead">It may have moved. Head back to the start, or explore what MOVANA offers.</p>
  <div class="btn-row" style="justify-content:center;margin-top:2rem"><a class="btn btn-primary" href="index.html">Back to Home</a><a class="btn btn-outline" href="programmes.html">See Programmes</a></div>
</div></section>'''
    return b + FOOTER

pages = {"index.html": page_index(), "programmes.html": page_programmes(), "societies.html": page_societies(),
         "about.html": page_about(), "join.html": page_join(), "404.html": page_404()}
for name, content in pages.items():
    open(name, "w", encoding="utf-8").write(content)

urls = ["", "programmes.html", "societies.html", "about.html", "join.html"]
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
