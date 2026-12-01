# Svala Sherzad — Portfolio + Dashboard

Social Media Specialist · Designer · Videographer — Erbil, Kurdistan.

- `/` — the site (Director's Cut). Everything on it is rendered from content.
- `/admin/` — dashboard to edit every text (KU/EN/AR), image, video, project, colour and section.
- `/versions/` — the four original design directions (`/v1/`–`/v4/`).
- `content.json` — default content, used until something is published from the dashboard.
- `api/worker.js` — Cloudflare Worker `svala-api` (KV binding `CMS`, secret `ADMIN_PASSWORD`). Stores published content, 30 revisions, and uploaded media (max 25 MB per file).
- `assets/config.js` — address of the API.

Static site, no build step. Cloudflare Pages project `svala-sherzad` (direct upload).

Powered by [BAZHO GROUP](https://bazho.pages.dev)
