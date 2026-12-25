# Blackfield website

Static site. No server or install needed.

## Editing
- Page text and structure: `build.py`
- Design: `assets/styles.css`
- Movement and interaction: `assets/site.js`
- Photos: `assets/img/`

After changing `build.py`, regenerate the pages (do not edit the `.html` files by hand, they are overwritten):

    python3 build.py

## Preview
    python3 -m http.server 4173

## Publish an update
    git add -A
    git commit -m "Describe the change"
    git push

Cloudflare deploys the `main` branch to theblackfield.com (see `wrangler.jsonc`).
