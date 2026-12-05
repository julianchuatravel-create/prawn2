# EDVert website - one folder, 4 files

- `_worker.js`      the finished website (36 pages, 4 languages). Cloudflare runs this.
- `wrangler.jsonc`  tells Cloudflare what to run. Nothing to set.
- `build.py`        all text, translations and styling (only needed to make changes).
- `README.md`       this note.

## Put it online
Upload all 4 files to your GitHub repository (replace the old ones). Cloudflare rebuilds and deploys automatically. Nothing else to set up.
The website address, page links, sitemap and language tags fill in automatically with whatever address the site is on.

## Enquiries
The contact form works with no setup. Each enquiry is recorded in Cloudflare: your project > Observability > Logs (search "ENQUIRY").
Optional later: email, phone, address and social links appear on the site only when filled in near the top of build.py.
