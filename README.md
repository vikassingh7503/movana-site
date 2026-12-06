# MOVANA — community fitness landing site

Static multi-page site served by GitHub Pages (project path `/movana-site/`). No build step is needed to deploy.

Pages: `index.html` (Home), `programmes.html`, `societies.html` (For Societies / RWA — pilot + request a presentation),
`about.html`, `join.html` (resident enquiry, health, FAQ), `health-screening.html`, `404.html`. Copy is from MOVANA V2.

## Switching on contact channels (one place)
Edit **`config.js`** (V2 keys): `whatsappNumber` (international digits, e.g. `919XXXXXXXXX`), `contactEmail` (optional),
`societyName`, `societyLocation`, `brandName`.

* While `whatsappNumber` is empty (or still a `91XXXXXXXXXX` placeholder) the enquiry forms validate and then show a friendly
  "our enquiry line is opening very soon — nothing has been sent" message, WhatsApp/Email buttons show "Coming soon", and the
  floating WhatsApp button stays hidden.
* With a number set, the resident-interest and society-presentation forms open WhatsApp with a prefilled message that the visitor
  reviews and sends. If only an email is set they open a prefilled email. Forms never post to a server.
* Do not put medical details in those messages. The forms say so.

## Health screening (`health-screening.html`)
Interactive, but deliberately does not submit, transmit, store or retain answers: no `action`, no submit button, no network calls,
no storage. Members use **Print / Save as PDF** and hand the result to an authorised MOVANA representative confidentially.
Blank/editable forms: `assets/movana-member-health-screening.pdf` and `...-editable.docx`.
If online collection is ever wanted, use a secure form provider with access controls, privacy notice, retention policy and consent
(GitHub Pages alone is not a secure database).

## Editing pages
Shared head/header/footer live in **`tools/build.py`**; run `python3 tools/build.py` after changing it to regenerate the HTML,
`sitemap.xml`, `robots.txt` and `site.webmanifest`. Styles are in `style.css` (brand tokens at the top: deep green `#19372E`,
cream `#F7F3EE`, sand `#F0E6DD`, sage `#819477`, orange `#E58232`). `SITE` in `build.py` must match the public URL
(update it, rebuild, if a custom domain is added; the 404 page's `<base>` follows it too).

## Images
`images/*.webp` are self-hosted, generated in the brand palette. Logo/favicons are cut from the real brand mark `assets/movana-icon.jpg`.
`tools/make_og.py` rebuilds the 1200×630 `og-image.jpg`. Fonts (DM Sans, Manrope) are self-hosted in `fonts/`.
