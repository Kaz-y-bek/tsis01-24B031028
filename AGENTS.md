# Agent instructions

## Scope
Static multilingual academic portfolio, eight sections. Keep the supplied repository layout and grading markers. No backend, authentication, paid service, tracking, new dependency or personal data collection without student approval.

## Commands
- Local preview: `python3 -m http.server 8000 --directory src`
- Syntax: `node --check src/app.js` and `node --check src/translations.js`
- Optional regression: `python3 docs/evidence/v4-browser-check.py` (Playwright and Chromium required; local inlined test only).

## Conventions
Use UTF-8, semantic HTML, separate CSS and JavaScript, central translation dictionary, safe textContent, meaningful names and visible focus. Keep CSS and JavaScript navigation breakpoints synchronized. Preserve truthful student-approved content and the privacy statement.

## Acceptance criteria
Follow AC-01–AC-14 in `docs/requirements.csv`: three languages and metadata, eight content sections, approved HTTPS contact, privacy, responsive 375 px and desktop navigation, keyboard support, secure hosting, no exposed secrets, maintainability, performance and grading markers. Run relevant tests and record actual results in `docs/tests.csv`; distinguish unexecuted checks.

## Safety and review
Never commit credentials, private keys, sensitive records or private screenshots. Do not deploy, change dependencies, create a release, rewrite Git history or make destructive changes without explicit approval. Report changed files, real checks, limitations and review decisions. Student reviews changes before submission.
