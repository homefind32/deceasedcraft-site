# DeceasedCraft Guide (deceasedcraft.pages.dev)

Independent fan guide / micro site for DeceasedCraft - Urban Zombie Apocalypse
(Minecraft 1.20.1 Forge zombie modpack). Not affiliated with Mojang, Microsoft,
CurseForge, or the modpack authors. No game files hosted — downloads link to
the authors' CurseForge page.

## Build
```bash
python3 build.py   # generates ./site (14 pages + sitemap.xml + robots.txt)
```
No dependencies. Clean URLs (`folder/index.html`), canonical base
`https://deceasedcraft.pages.dev`, JSON-LD WebSite + FAQPage, no ads,
no external fonts/CDN/images (CSS/SVG only).

## Deploy
GitHub Actions (`.github/workflows/deploy.yml`): on push to `main`,
manual dispatch, and daily schedule — builds then deploys `site/` to
Cloudflare Pages project `deceasedcraft` via wrangler-action.
Required repo secrets: `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`.

## Maintenance
When the pack updates, re-verify version/size/date on CurseForge, update the
facts in `build.py` (hero meta + tables), bump the checked date, rebuild.
Keyword research: `keywords.txt`; page/intent map: `intent-coverage.md`.
