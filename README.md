# MOVANA — community fitness landing site

Static multi-page site served by GitHub Pages (project path `/movana-site/`). No build step is needed to deploy.

Pages: `index.html` (Home), `programmes.html`, `societies.html` (For Societies / RWA — pilot + Request a Presentation),
`about.html`, `join.html` (Join & Contact), `404.html`.

## Switching on contact channels (one place)
Edit **`config.js`**:

| Key | What to put | If empty |
|---|---|---|
| `WHATSAPP_NUMBER` | digits with country code, e.g. `91XXXXXXXXXX` | WhatsApp buttons show "Coming soon" |
| `CONTACT_EMAIL` | the inbox for enquiries | Email buttons show "Coming soon" |
| `FORM_ENDPOINT` | an `https://` form-service URL (e.g. Formspree) | forms fall back to WhatsApp, then email, then a friendly "enquiries open very soon" message |

Form priority: endpoint → WhatsApp (pre-filled message) → email (pre-filled) → "coming soon".

## Editing pages
Shared head/header/footer live in **`tools/build.py`**; run `python3 tools/build.py` after changing it to regenerate the HTML,
`sitemap.xml`, `robots.txt` and `site.webmanifest`. Styles are in `style.css` (brand tokens at the top: deep green `#19372E`,
cream `#F7F3EE`, sand `#F0E6DD`, sage `#819477`, orange `#E58232`). `SITE` in `build.py` must match the public URL
(update it, rebuild, if a custom domain is added; the 404 page's `<base>` follows it too).

## Images
`images/*.webp` are self-hosted, generated in the brand palette. `tools/make_og.py` rebuilds the 1200×630 `og-image.jpg` and icons.
