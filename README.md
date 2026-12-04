# GROW — bilingual website design preview

This repository is a static, no-dependency website preview for review, **not the production Next.js application**. It includes 33 routes per language, plus root and 404 pages. The supplied GROW banner informs the black, white and golden-yellow palette, bold sans-serif typography and process-to-growth visual motif. Exact color codes and font families are inferred; the original vector logo was not supplied, so the text wordmark remains provisional. See BRAND-GUIDE.md. All industry and editorial copy is draft; unverified client results are omitted. No personal data is stored or sent. No live CRM, email, calendar, newsletter, WhatsApp, tracking, CMS or authentication is implemented. Do not use for real lead collection.

## Preview privately on your computer

Extract the ZIP. Open `docs/en/index.html` in a browser. All internal paths use relative links, so the website can be browsed without installing packages. Or from the repository folder run:

```sh
python -m http.server 8000 --directory docs
```

Open `http://localhost:8000/` in your browser. Python is optional for the direct file preview. Use fictional details in the demo forms. To view Arabic use the language switcher.

## GitHub Pages (only if you authorize publication)

1. Create a repository named `grow-website-preview` and keep it private if you are only reviewing code.
2. Upload the extracted repository contents, including the `docs` folder, `scripts` folder, `README.md`, `BRAND-GUIDE.md`, and `TEST-RESULTS.txt` (not the ZIP itself). Keep `docs/.nojekyll` in the repository.
3. For an explicitly approved web preview, go to Settings → Pages → Build and deployment → Deploy from a branch. Choose `main` and `/docs`, then Save. GitHub's available visibility options depend on plan; a private repository does not necessarily make a Pages website private. Verify visibility before enabling Pages. Do not enable it for confidential review unless private site access is confirmed.
4. GitHub will display the site URL after successful deployment. No actual repository or deployment has been created by this delivery.

Official instructions: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site

## Source structure

- `docs/en/`, `docs/ar/`: ready-to-view generated pages
- `docs/assets/site.css`: styling and responsive design tokens
- `docs/assets/site.js`: mobile navigation and simulated forms
- `scripts/build.py`: source for content, page generation and shared templates
- `scripts/check.py`: dependency-free HTML/link/label checks
- `scripts/render_test.py`: in-memory Chromium responsive and interaction checks
- `scripts/browser_test.py`: optional full HTTP browser checks, to run locally; this environment blocked browser navigation, so this script was not passed here.
- `TEST-RESULTS.txt`: actual validation results

To edit content, change `scripts/build.py` then run `python scripts/build.py` and `python scripts/check.py`. No package manager is required to build this preview. The optional browser tests need Python Playwright and Chromium. Set `CHROMIUM_PATH` to your browser executable if needed. Test live HTTP navigation independently in your own environment.

## Before production

Migrate the approved design and content into the agreed Next.js/Tailwind application. Implement secure CMS, PostgreSQL, authentication and server authorization, lead persistence and CRM retries, approved email/booking/WhatsApp/newsletter integrations, privacy/consent controls, and analytics. Set final brand assets and domain, validate EN/AR keyword mappings, approve case studies and business claims, implement canonical/hreflang/sitemap/structured data, then remove preview noindex only after launch approval. The preview is deliberately noindex/nofollow; this is not access control. Review legal documents, accessibility and field performance separately. GitHub Pages serves static assets, not the planned production backend.
