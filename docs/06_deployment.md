# Deployment and launch

## Hosting platforms (all must use HTTPS)
InfinityFree free static hosting and free subdomain; Bolt.new for development; GitHub for source history. No paid domain, backend or authentication.

## Public URL
https://kz-portfolio.infinityfreeapp.com/

## Release tag
Planned: `v1.0`. Not verified or created by this update.

## Launch date
6 December 2026 (Kazakhstan local date, based on student-provided screenshots).

## Deployment steps
1. Created free hosting account and subdomain in InfinityFree.
2. Uploaded `index.html`, `styles.css`, `translations.js`, and `app.js` directly into `htdocs`.
3. Diagnosed a DNS resolution error: Google DNS returned the configured hosting IP while the router returned a different IP. Chrome using Google Secure DNS subsequently displayed the website.
4. Checked hosted Kazakh, Russian and English desktop pages and browser secure connection indicator.
5. A peer reported the website opened and worked on mobile internet and Wi-Fi. Contact was identified as incomplete. Version 4 added a GitHub profile link and localized navigation label; the source was tested locally. Student supplied the hosted Contact URL and a screenshot of the intro; final hosted Contact rendering is not yet evidenced.

## Screenshots
- `evidence/hosted-v3-kk.webp`, `evidence/hosted-v3-ru.webp`, `evidence/hosted-v3-en.webp`: hosted language views before Version 4.
- `evidence/hosted-v3-https.webp`: browser reports secure connection (top tab bar cropped for privacy).
- `evidence/bolt-v4-kk-contact.webp`, `evidence/bolt-v4-ru-contact.webp`, `evidence/bolt-v4-en-contact.webp`: new Contact in Bolt preview, not hosted evidence.
- `evidence/hosted-latest-intro.webp`: latest hosted intro; does not establish Version 4 Contact.

## Checks on hosted site
Desktop availability, visible language switching and HTTPS indicator observed in the supplied screenshots. Mobile access on Wi-Fi and mobile data reported by a peer, but individual mobile steps and browser version not recorded. Final Contact activation on hosted site, full live console/network audit, live transfer measurement and final multi-browser testing remain pending.

## Hosting limitations
DNS propagation/caching initially affected access. Hosting may maintain technical logs or use its own cookies. Static application has no backend, account registration or data collection forms. No guarantee of uptime or universal network availability; no paid plan was used.
