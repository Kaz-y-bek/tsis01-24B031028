# Deployment and launch

## Hosting platforms (all must use HTTPS)
InfinityFree free static hosting and free subdomain; Bolt.new for development; GitHub for source history. No paid domain, backend or authentication.

## Public URL
https://kz-portfolio.infinityfreeapp.com/

## Release tag
Release identifier: `v1.0`. The previous tag at `f8e5b9a` was created and pushed; the submission tag is updated to include the final audit and favicon. The full SHA is obtained with `git rev-parse v1.0` after the final commit.

## Launch date
6 December 2026 (Kazakhstan local date, based on student-provided screenshots).

## Deployment steps
1. Created free hosting account and subdomain in InfinityFree.
2. Uploaded `index.html`, `styles.css`, `translations.js`, and `app.js` directly into `htdocs`. The final audit subsequently added `favicon.ico` to both `htdocs` and `src/`.
3. Diagnosed a DNS resolution error: Google DNS returned the configured hosting IP while the router returned a different IP. Chrome using Google Secure DNS subsequently displayed the website.
4. Checked hosted Kazakh, Russian and English desktop pages and browser secure connection indicator.
5. A peer reported the website opened and worked on mobile internet and Wi-Fi. Contact was identified as incomplete. Version 4 added a GitHub profile link and localized navigation label; the source was tested locally. The student supplied desktop Contact screenshots in all three languages and a GitHub destination screenshot. Mobile screenshots show a rendering and translation discrepancy.

## Screenshots
- `evidence/hosted-v3-kk.webp`, `evidence/hosted-v3-ru.webp`, `evidence/hosted-v3-en.webp`: hosted language views before Version 4.
- `evidence/hosted-v3-https.webp`: browser reports secure connection (top tab bar cropped for privacy).
- `evidence/bolt-v4-kk-contact.webp`, `evidence/bolt-v4-ru-contact.webp`, `evidence/bolt-v4-en-contact.webp`: new Contact in Bolt preview, not hosted evidence.
- `evidence/hosted-latest-intro.webp`: latest hosted intro; does not establish Version 4 Contact.

## Checks on hosted site
Desktop availability, visible language switching and HTTPS indicator observed in the supplied screenshots. Mobile access on Wi-Fi and mobile data reported by a peer, but individual mobile steps and browser version not recorded. Desktop Contact and the GitHub destination are evidenced. The later network, transfer and live Console checks are recorded below.

## Hosting limitations
DNS propagation/caching initially affected access. Hosting may maintain technical logs or use its own cookies. Static application has no backend, account registration or data collection forms. No guarantee of uptime or universal network availability; no paid plan was used.

## Final hosted observations and cache correction (6 December 2026)

Desktop Chrome in incognito displays the correct Contact text and styled link in EN, RU and KK. The destination screenshot shows the GitHub profile in a separate tab. Phone screenshots over 5G show translated section headings and an open navigation menu; however, the Contact prefix stays English in RU and KK, and the link uses default blue styling. This is consistent with stale CSS and translation resources, but the cache mechanism has not been independently diagnosed.

The V4.1 source correction versions the CSS and both script URLs with `?v=4.1` so that a refreshed HTML document requests the updated assets. The previous brand-shaped SVG is replaced with a simple project-authored external-link arrow to avoid unverified asset provenance. The destination, labels, section markers and layout are unchanged. Isolated Chromium regression and static asset URL checks (8/8) are recorded in `evidence/v41-local-results.json`. The correction was deployed. On 6 December 2026, the student supplied a live mobile Kazakh screenshot showing the corrected Contact text and button, and confirmed that all three languages and the link work. The targeted retest passed. See `evidence/hosted-v41-mobile-kk.webp` and `evidence/hosted-v41-retest.txt`.

Evidence: `evidence/hosted-v4-contact-en.webp`, `evidence/hosted-v4-contact-ru.webp`, `evidence/hosted-v4-contact-kk.webp`, `evidence/hosted-v4-github.webp`, `evidence/hosted-v4-mobile-en.webp`, `evidence/hosted-v4-mobile-ru.webp`, `evidence/hosted-v4-mobile-kk.webp`, `evidence/hosted-v4-mobile-menu.webp`. These capture V4 before the cache correction.

## Final release audit

After the mobile correction, the student supplied Lighthouse (100/100/100/90, redirect warning) and Network screenshots. A missing favicon was corrected and the repeat request list showed five HTTP 200 responses, 21.4 KB transferred and Finish 1.11 s. Safari initially displayed the hosting DNS error; after changing DNS settings, desktop KK, RU and EN views rendered and the student confirmed navigation, mobile menu and GitHub access. The source and deployed favicon are the same project asset. See `evidence/final-audits.txt` and `evidence/audit-*.webp`. A subsequent live Chrome Console screenshot (`evidence/audit-console.webp`) showed no visible messages and “No issues”. Hosting DNS variability and limited browser test coverage remain disclosed.
