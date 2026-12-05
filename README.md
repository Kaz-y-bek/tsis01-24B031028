# TSIS #01 — Academic portfolio

A multilingual, static personal website developed through a documented vibe-coding workflow. Version 4 adds a privacy-conscious GitHub contact link and translated navigation accessibility labels.

## Links
- Published site: https://kz-portfolio.infinityfreeapp.com/
- Repository: this public TSIS repository.
- Vibe-coding platform: Bolt.new; project https://bolt.new/~/sb1-77qodecm

## Scope
Eight sections: intro, education, subjects, activities, projects, plans, contact and privacy. Kazakh, Russian and English; responsive and keyboard-operable navigation. Plain HTML, CSS and JavaScript. No backend, authentication, database or application-level tracking.

## How to run
Open `src/index.html` in a browser or run `python3 -m http.server 8000 --directory src` from the repository root, then open the local development address on port 8000. Only public hosting and public links must use HTTPS. For the syntax checks: `node --check src/app.js` and `node --check src/translations.js`. Optional local browser regression: `python3 docs/evidence/v4-browser-check.py` (Python Playwright and Chromium installed; set CHROMIUM_PATH if needed). The browser script inlines assets and does not test live hosting.

## Repository map
- `src/`: four HTML/CSS/JS files and the original KZ favicon.
- `docs/`: requirements, privacy, design, testing, review, deployment, reflection and checkpoint records; editable diagrams and evidence.
- `ai/`: AI exchange records, with incomplete transcripts explicitly identified.
- `submission/`: submission deliverables.

## Conventions and acceptance criteria
Use semantic HTML, UTF-8, separate CSS/JS, centralized translations, safe textContent updates, eight section markers and three language test IDs. See `docs/requirements.csv` for AC-01–AC-14. Preserve menu behavior and 375 px layout. Review public content and evidence before committing. Do not commit passwords, tokens, private data, or hosting credentials.

## Release status
V4 desktop Contact and the GitHub destination are evidenced. V4.1 versions asset URLs to address a suspected stale-resource mobile regression and replaces the unverified logo with a generic external-link symbol. Isolated Chromium testing and hosted evidence are recorded separately. V4.1 was deployed and the targeted mobile Contact retest passed (student report and Kazakh screenshot). Hosted Network, Lighthouse and Safari retests and a limited Git patch-history secret scan are documented in docs/evidence/final-audits.txt. The subsequent live Chrome Console screenshot showed no messages or issues in the observed load. Release identifier: v1.0 (updated to the final submission commit by the student). No individual teacher checkpoint took place.
