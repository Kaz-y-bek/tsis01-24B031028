# AI workflow and agentic review

## Context given to the agent

The project has eight semantic sections, three locales, static HTML/CSS/JS architecture, a central dictionary, privacy limitations, prescribed grading markers, and responsive/keyboard acceptance criteria. Review was based on the Version 3 archive, earlier version evidence, and the Task 01 baseline. Bolt model not visible; ChatGPT model GPT-6.2. Student review of the following decisions is pending; no teacher approval claimed.

## Review findings

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Centralize translations in one dictionary | accepted | Avoid duplicate markup and improve maintainability; all 38 keys per language verified | src/translations.js; T-01 |
| R-02 | Respect hidden attribute and close menu on interaction | accepted | Fix persistent overlay and preserve usable navigation | src/styles.css; src/app.js; T-17 |
| R-03 | Synchronize 1320px breakpoint with matchMedia | accepted | Fix Russian header collision and resize state | src/styles.css; src/app.js; T-09, T-17 |
| R-04 | Initial 720px navigation threshold / claim that earlier menu fix is sufficient | corrected | It did not account for long translated labels or desktop-to-mobile state. V3 raises nav breakpoint to 1320px without changing the card grid | V2/V3 screenshots; T-09, T-17 |
| R-05 | Add contact form (Bolt suggestion visible after initial generation) | rejected | Outside scope; would introduce unnecessary personal data collection and contradict static architecture. No form present | Initial Bolt preview screenshot; src/index.html; T-07 |

## Remaining findings

- Localize nav landmark aria-label (T-11). Existing visible content switches correctly but the nav accessible name is static English.
- Contact link not yet present (T-06); do not add a private contact or invent a URL.
- Test published HTTPS, assets, browser compatibility, manual peer testing, contrast/focus and review public identifiers before release. Chromium evidence is local/inlined, not a deployment audit.
- Verify final repository README/AGENTS and source commit after copying Version 3. No deployment, merge approval or teacher sign-off assumed.

## AI exchange evidence

Initial exact prompt and initial usable source are in docs/evidence. The exchange records supplied here distinguish exact text, visible excerpts and missing transcript portions. The earlier transcript gaps have been addressed by the seven records in ai/. Four Bolt records (02, 04, 05, 07) contain the student-supplied original typed prompts and visible replies; collapsed tool-action details are not recoverable. Three ChatGPT records (01, 03, 06) transcribe the visible conversation, including the planning prompt and two attachment-only requests. These are genuine interactions; attachment-only requests are explicitly identified rather than converted into invented prompts. Interface elements are rendered as readable text. The instructor determines whether these records meet the complete-response and meaningful-exchange requirement. Student must verify the accepted/corrected/rejected decisions.

## Version 4 follow-up

Student explicitly supplied and approved the public GitHub profile URL for Contact. Bolt added the localized link and navigation accessible label, retaining all eight sections and the privacy statement. Independent V4 local browser regression returned 40/40 successful observations, including all localized nav labels and Contact attributes. R-06: accepted — add approved HTTPS contact link instead of private contact data; evidence `src/index.html`, `src/translations.js`, `evidence/v4-browser-results.json`. R-07: accepted — localize navigation accessible name; evidence `src/index.html`, `evidence/v4-browser-results.json`. The original five review decisions above remain as historical review. Subsequent hosted testing is recorded in the final audit; individual teacher feedback was not received. The transcript scope and limitations are recorded above. No teacher approval is claimed.

## Final source inspection (Version 4)

Independent source inspection of the four exported website files after transcript recovery, with no production changes:

| Area | Observation | Disposition |
| --- | --- | --- |
| Requirements | index.html contains eight named sections and the three language test IDs; app.js updates lang, labels and pressed state. | Confirmed in source and V4 browser log. |
| Security | app.js uses textContent and predefined language controls, and index.html has no form or backend; external GitHub anchor uses HTTPS and noopener noreferrer. | Confirmed for inspected application code; not a complete hosting security audit. |
| Accessibility | Skip link, keyboard Escape behavior and translated navigation landmark exist; no-JavaScript content is incomplete because many text elements are initially empty. | Confirmed source limitation; prioritize progressive enhancement after release. |
| Maintainability | Central dictionary separates content from UI logic; CSS and JavaScript share a 1320px boundary by convention, not a single shared configuration. | Current behavior verified in prior V4 regression; preserve and test the boundary when editing either file. |
| Licensing | Inline GitHub mark is present; its exact provenance/license has not been established by the supplied Bolt response. | Record as unresolved; verify the source or use a text-only contact link if necessary. |

No new runtime pass counts are claimed by this inspection. The student should verify these observations and decision reasons before submission.

## Final deployment review

The hosted desktop screenshots establish correct V4 Contact rendering in all three languages. The phone screenshots expose a Contact styling and localization discrepancy, consistent with stale assets. Versioned resource URLs address the suspected cause; isolated Chromium testing cannot establish that the hosting cache is resolved. The unverified brand-shaped mark was replaced with a project-authored external-link arrow. These changes preserve the static architecture and approved link. The corrected source was deployed. The student confirmed all three languages and the link work on mobile; the Kazakh screenshot shows the corrected appearance. See `evidence/hosted-v41-retest.txt`. This does not establish a complete live audit.

## Final verification follow-up

Lighthouse and Network evidence, Safari manual checks, and the limited Git history scan are documented in `evidence/final-audits.txt`. The missing favicon was corrected with a project-specific KZ icon. The final live Chrome Console observation showed no visible messages or issues; the limited scope of the secret scan remains explicit.
