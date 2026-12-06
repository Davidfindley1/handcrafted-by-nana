# Hand-Crafted by Nana

Static site (GitHub Pages) for **Hand-Crafted by Nana**, handmade wood home decor by Nana Laura.

- Live: https://davidfindley1.github.io/handcrafted-by-nana/
- Contact: Call or text Nana Laura 574.551.5560 (`tel:+15745515560`, `sms:+15745515560`). No email yet.

## Pages
Home, Gallery (lightbox), Custom Orders (with FAQ schema), About, Contact, and a noindex 404.

Nana Laura's lighted floating table runner is featured on Ana White: https://www.ana-white.com/community-projects/lighted-floating-table-runner-372de3a8

## Rebuilding
```
python3 scripts/photos.py   # process photos from /workspace/nana-site-photos into assets/img (WebP, EXIF stripped)
python3 scripts/build.py    # regenerate the HTML pages, sitemap.xml, robots.txt, site.webmanifest
```
`scripts/make_logo.py` regenerates the logo family (SVG outlines; one-colour burn/stamp-ready). Master logo files also live in `/workspace/nana-logo/` on the box.

## TODO (needs the owner)
- Add a FormSubmit order form once there is a real email: see the commented block in `custom-orders.html` (source: `scripts/build.py`).
- Custom domain: change `SITE_URL` / `BASE_PATH` in `scripts/build.py`, add a `CNAME`, rebuild.
- Social links (none yet).

## Credits
Fonts: Lora, Nunito Sans, Yellowtail, Zilla Slab (SIL Open Font License, Google Fonts). All photos are the maker's own. Excluded on purpose: a screenshot of another maker's product and any photo of children.
