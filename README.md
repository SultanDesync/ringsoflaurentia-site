# Rings of Laurentia Website (`ringsoflaurentia.com`)

Official static website for **Rings of Laurentia** (formerly *Null Horizon*) — a free, non-commercial hard-sci-fi 6DoF space combat and rotating mega-habitat simulation by [SultanDesync](https://sultandesync.com/).

Zero build step required: pure HTML5, CSS3, and vanilla JavaScript served from `public/` via Cloudflare Workers Static Assets.

## Structure

- `wrangler.jsonc` — Cloudflare Workers Static Assets configuration (`./public`)
- `public/index.html` — Main landing page
- `public/404.html` — Custom 404 page
- `public/assets/styles.css` — Dark orbital/cockpit telemetry theme (shared with `sultandesync.com`)
- `public/assets/app.js` — Click-to-load YouTube embeds, gallery filters, and accessible lightbox
- `public/assets/favicon.svg` — Concentric orbital ring & delta interceptor mark
- `public/assets/img/` — Web-optimized `.webp` screenshots/concept art + `og-card.jpg`
- `public/_headers` — Security & immutable image cache headers
- `public/robots.txt` / `public/sitemap.xml` — Search engine directives

## Updating Content

- **Swap or add videos:** Update `data-video-id="..."` (and `data-list-id="..."`) on any `.yt-facade` button and its fallback YouTube `href`.
- **Update gallery images:** Drop optimized `.webp` files in `public/assets/img/` and add matching `<button class="gallery-item">` entries in `public/index.html`.
- **Deploy:** Pushes to `main` deploy automatically via Cloudflare Workers Builds (`npx wrangler deploy`).
