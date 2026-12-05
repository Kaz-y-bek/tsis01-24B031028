# Requirements baseline

Status: initial student planning baseline; implementation and verification pending. Teacher approval has not been evidenced.

## Target audience

- Academic reviewers assessing the learning portfolio and engineering process.
- Peers and other visitors interested in the author's skills and study interests.
- Visitors who prefer Kazakh, Russian or English, including mobile and keyboard users.

## User goals

Understand the author's education, selected subjects, interests, skills and future plans; read in a preferred language; navigate easily on desktop and mobile; access an approved public professional link without unnecessary disclosure.

## Scope

A single-page, static, multilingual personal portfolio with eight content sections: `intro`, `education`, `subjects`, `activities`, `projects`, `plans`, `contact`, `privacy`. Design direction: modern minimalism with a restrained dark palette. Use truthful, student-approved text, with selected programming skills and academic evidence if supplied. No unverified achievements. A previous-school reference is generalized to protect privacy; the exact school name is omitted. Use a professional GitHub link only after review. The site will be developed with AI assistance and published to an InfinityFree free subdomain over HTTPS. All functionality is planned, not yet implemented.

## Constraints

- Three complete languages: Kazakh (kk), Russian (ru), English (en).
- Required grading markers, UTF-8, viewport, meaningful title, updated HTML lang and image alt attributes.
- No horizontal overflow at 375 px; responsive desktop and mobile layout.
- Public GitHub repository following the supplied template; meaningful commits and final v1.0 tag.
- Free hosting; no paid domain, APIs or unnecessary dependencies. Proposed stack: plain HTML, CSS and JavaScript.
- No personal secrets or sensitive documents, no private contact details, no private identifiers in website content.
- Actual tests, AI exchanges, and teacher checkpoints only; no invented evidence.

## Risks

| Risk | Mitigation |
|---|---|
| Incomplete translations | Central translation dictionary; test each language and all eight sections. |
| Public disclosure of personal details | Generalize previous education; review every item, asset and screenshot before publication. |
| Invented achievements or AI inaccuracies | Use only confirmed facts; omit unsupported claims. |
| Mobile overflow or inaccessible controls | Test 375 px layout, keyboard navigation, focus and contrast. |
| Limited AI quota or hosting delays | Keep static architecture; use small prompts and local checks; test deployment early. |
| Missing evidence or broken links | Record real evidence by stage, retain traceable IDs and verify final HTTPS links. |

## Exclusions

Authentication, database, backend, private photo gallery, contact form, analytics/tracking, paid hosting, paid APIs, unverified certificates or achievements, and collection of visitor data by application code. Hosting-provider logging is outside application control and will be disclosed as a limitation.

## Functional requirements

| ID | Requirement | Priority | Iteration |
|---|---|---|---|
| FR-01 | Visitors can switch among Kazakh, Russian and English; all visible interface and content text, page title and HTML lang update. | high | 1 |
| FR-02 | The intro and education sections present a truthful introduction, university, major, year and privacy-safe previous secondary education. | high | 1 |
| FR-03 | The subjects section presents selected completed subjects with accurate short descriptions. | high | 1 |
| FR-04 | The activities section presents the stated hobby and only verified extracurricular activities or achievements. | high | 1 |
| FR-05 | The projects section presents verified skills and, if approved, genuine academic projects or other evidence of skills. | high | 1 |
| FR-06 | The plans section describes future Chinese language study and the goal of pursuing a master’s degree in China. | high | 1 |
| FR-07 | The contact section provides an approved professional GitHub link without publishing private contact details. | high | 1 |
| FR-08 | The privacy section explains the public information policy and absence of application-level personal data collection. | high | 1 |
| FR-09 | Visitors can reach all eight required sections through accessible navigation; any mobile menu is usable. | high | 1 |
| FR-10 | The page exposes the prescribed language-button and content-section test markers and correct document metadata. | high | 1 |

## Non-functional requirements

| ID | Requirement | Priority | Iteration |
|---|---|---|---|
| NFR-01 | Responsiveness: at 375 CSS pixels and at desktop width the layout is readable, with no horizontal page scrolling or clipped controls. | high | 2 |
| NFR-02 | Usability: navigation and language controls are consistently labeled; each destination is reachable in no more than two interactions from the navigation. | high | 2 |
| NFR-03 | Accessibility: all interactive controls are keyboard-operable with visible focus, meaningful names, and readable contrast; all images have alt attributes. | high | 2 |
| NFR-04 | Privacy: no public phone number, home address, private identifiers, grades, documents, private photos, or unnecessary personal details; no application-level tracking or contact form. | high | 2 |
| NFR-05 | Security: production site, public links and loaded assets use HTTPS; no embedded credentials, secrets, unsafe HTML injection or unauthorized data collection. | high | 2 |
| NFR-06 | Performance: no external runtime dependencies; total first-load website assets target <= 500 KB, excluding browser cache; verify from deployed assets or network log. | medium | 2 |
| NFR-07 | Maintainability: separate HTML, CSS and JS; centralized translation dictionary; consistent IDs; README and AGENTS document run instructions and conventions. | high | 2 |
| NFR-08 | Reliability: all required sections, language controls and internal navigation operate without uncaught browser errors; no missing assets or broken links in the release. | high | 2 |

## User stories and acceptance criteria

### US-01 (FR-01)

As a multilingual visitor, I want to select my preferred language so I can understand the entire website.

- **AC-01:** Given the page, when I select KK, RU and EN in turn, then all visible labels and content, title and html lang match the selected language.
- **AC-02:** Given the page at 375 px, when I use the language controls, then the three required test IDs are present and the controls remain usable.

### US-02 (FR-02)

As an academic visitor, I want to read the introduction, education and selected subjects so I can understand the owner’s learning background.

- **AC-03:** Given the page, when I visit intro and education, then the approved introduction, university, program, year and privacy-safe previous education are visible.
- **AC-04:** Given the subjects section, when I read its entries, then all approved subjects have accurate short descriptions in the selected language.

### US-03 (FR-04)

As a visitor, I want to explore interests, skills and future goals so I can learn about the owner beyond coursework.

- **AC-05:** Given the activities, projects and plans sections, when I browse them, then the stated hobby, approved skills or verified work and the stated future study goals appear without invented achievements.

### US-04 (FR-07)

As a visitor, I want a privacy-safe professional link so I can discover the owner’s public work without seeing private information.

- **AC-06:** Given the contact section, when I activate the approved GitHub link, then it opens the intended HTTPS destination.
- **AC-07:** Given the privacy section and public site, when I review the visible content, then a clear privacy statement is present and no disallowed private data or application contact form is exposed.

### US-05 (FR-09)

As a mobile visitor, I want usable navigation and readable sections so I can browse on my phone.

- **AC-08:** Given viewport widths of 375 and 1440 CSS pixels, when I navigate to every required section, then all eight destinations work, controls are readable, and the document does not overflow horizontally.

### US-06 (NFR-03)

As a keyboard user, I want accessible controls so I can navigate without a mouse.

- **AC-09:** Given the page, when I use Tab and Enter or Space where appropriate, then navigation and language controls are reachable, visibly focused and correctly activated; images have alt attributes and main text contrast meets WCAG AA targets.

### US-07 (NFR-05)

As a cautious visitor, I want the site to be safe and stable so I can browse without insecure resources or errors.

- **AC-10:** Given the published HTTPS site, when I inspect its resources, links and browser console, then no insecure assets, missing resources, broken links or uncaught errors are observed.
- **AC-11:** Given the public source and site, when I inspect the tracked files and rendering paths, then no credentials, secrets or unsafe dynamic HTML injection are found.

### US-08 (NFR-07)

As a maintainer, I want a small well-structured codebase so I can update the site and translations reliably.

- **AC-12:** Given the source tree, when I inspect the files and README, then HTML, CSS and JS are separated, translations are centralized and local run instructions and conventions are documented.
- **AC-13:** Given the deployed site, when I measure first-load website assets, then the total is at most 500 KB under the defined measurement scope.
- **AC-14:** Given the page source, when I check document metadata and automated grading hooks, then the UTF-8 and viewport meta tags, meaningful title, all eight data-section values and three language data-testid values are present; a mobile menu, if used for languages, has data-testid=menu.

## Backlog and iterations

| Iteration | Priority | Backlog item | Traceability | Planned outcome |
|---|---|---|---|---|
| 1 | High | Requirements, content/privacy and design baseline | FR-01–FR-10 | Reviewable scope and design before code generation |
| 1 | High | Build the eight sections and navigation | FR-02–FR-09 | First usable portfolio |
| 1 | High | Implement complete translation dictionary and grading hooks | FR-01, FR-10 | Three-language functional prototype |
| 2 | High | Improve responsive and accessible behavior | NFR-01–NFR-03 | Verified mobile and keyboard navigation |
| 2 | High | Review privacy, security, reliability and source structure | NFR-04, NFR-05, NFR-07, NFR-08 | Verified fixes and documented source |
| 2 | Medium | Measure asset size and simplify where necessary | NFR-06 | Performance evidence |
| 2 | High | Execute linked tests, peer review, deployment and final documentation | AC-01–AC-14 | Release candidate with actual evidence |

### Checkpoint and iteration records

- CP1 requirements: baseline prepared; teacher review not yet recorded. Update `08_checkpoints.md` with actual feedback and resulting changes when available.
- CP2 design, CP3 prototype, CP4 quality and CP5 launch: planned, not completed at this stage.
- Iteration 1 and 2 are planned. Record actual changes, test outcomes and commits after each iteration; do not label a planned item completed without evidence.

## Traceability

`requirements.csv` is the machine-readable counterpart. There are 10 FR, 8 NFR, 8 US and 14 AC. Every AC must be mapped to at least one executed test in `tests.csv` before release. No test result is claimed in this baseline.
