# Design

Status: proposed design baseline for iteration 1, prepared before implementation. No teacher approval or implementation verification has been recorded yet.

## Sitemap and wireframes

The site is one semantic HTML page containing eight sections. The sitemap below describes anchor destinations rather than separate pages. The wireframes are deliberately low fidelity and specify layout and information hierarchy, not final visual styling.

```mermaid
flowchart TD
    H[Home / single-page portfolio]
    H --> I[Intro]
    H --> E[Education]
    H --> S[Subjects]
    H --> A[Activities]
    H --> P[Projects and skills]
    H --> F[Future plans]
    H --> C[Contact]
    H --> R[Privacy]
    H -. shared language controls .-> L[KK / RU / EN]
```

- [Editable sitemap](diagrams/sitemap.mmd)
- [Desktop wireframe (editable SVG)](diagrams/wireframe-desktop.svg)
- [Mobile wireframe (editable SVG)](diagrams/wireframe-mobile.svg)

![Desktop wireframe](diagrams/wireframe-desktop.svg)

![Mobile wireframe](diagrams/wireframe-mobile.svg)

Desktop: compact navigation, three language buttons, a text-led introduction, and two-column content cards. Mobile: menu toggle, independently visible language controls, stacked content and readable wrapping at 375 CSS px. The desktop and mobile layouts contain the same content. No personal photograph is required; a text monogram is sufficient.

## UML diagrams

### Sequence diagram — language selection and navigation

```mermaid
sequenceDiagram
    actor V as Visitor
    participant UI as Portfolio page
    participant L as Language controller
    participant D as Translation dictionary
    V->>UI: Select KK, RU or EN
    UI->>L: setLanguage(code)
    L->>D: Read approved locale entries
    D-->>L: Translated content and labels
    L->>UI: Update text, title, html lang and selected button
    UI-->>V: Display selected language
    V->>UI: Select a section link
    UI-->>V: Navigate to matching section anchor
```

[Editable Mermaid sequence diagram](diagrams/sequence.mmd)

### Component diagram — static website

[Editable PlantUML component diagram](diagrams/component.puml). The Mermaid diagram below is an equivalent preview of the same planned dependencies.

```mermaid
flowchart TB
    V[Visitor browser] -->|HTTPS GET| H[InfinityFree static hosting]
    H -->|Static files| UI[Semantic HTML / index.html]
    UI --> C[Responsive CSS / styles.css]
    UI --> J[Controller / app.js]
    J --> D[Translations / translations.js]
    J --> N[Navigation and mobile menu]
    J --> L[Language switching and DOM text updates]
    UI --> A[Eight section anchors and grading markers]
    UI -. optional approved HTTPS link .-> G[External GitHub profile]
```

[Editable Mermaid component preview](diagrams/component.mmd)

## Architecture and page structure

A static client-side architecture is planned. InfinityFree serves website assets over HTTPS; the browser renders semantic HTML, CSS and JavaScript. No backend, API, database or authentication is required. Proposed source tree (implementation may refine filenames, with documented changes):

```text
src/
  index.html
  styles.css
  translations.js
  app.js
```

| Element | Responsibility |
|---|---|
| index.html | Semantic landmarks, heading hierarchy, eight content sections, navigation links, language buttons, metadata and fallback content. |
| styles.css | Shared visual tokens, restrained dark palette, responsive layout, readable contrast, focus indicators, reduced-motion preference. |
| translations.js | Centralized approved text for kk, ru and en, including labels and metadata. |
| app.js | Language selection, updating text via textContent, title and document language, mobile menu state and accessible button state. |
| Static hosting | Serve the final src files from htdocs over HTTPS; no application server logic. |

The visual style will use a dark charcoal background, restrained cool accent, generous spacing and system fonts. No external runtime dependency is planned. All content follows the corrected multilingual inventory in Task 02. Use initials or a short display name pending final public-content review. Do not publish the exact previous school, private identifiers, or unconfirmed projects and awards.

## Navigation

Use native anchors to `#intro`, `#education`, `#subjects`, `#activities`, `#projects`, `#plans`, `#contact` and `#privacy`; each section has a matching `id` and `data-section`. Include a skip link to main content. At narrow widths the navigation collapses into a button with `data-testid="menu"`, `aria-expanded` and `aria-controls`; opening the menu and activating a destination takes at most two interactions. Language buttons remain available outside the menu. Menu can close on selection and Escape; keyboard focus is visible. No client-side router is needed.

## Language switching

Default locale: English (`en`). All locale keys are shared across `kk`, `ru`, `en`. On selecting a language, validate the code against the supported set, read the dictionary, update visible text and accessible labels using safe text/attribute assignments, update `document.documentElement.lang` and `document.title`, and update `aria-pressed` on buttons. Static identifiers remain stable. Required button markers: `lang-kk`, `lang-ru`, `lang-en`. The HTML includes UTF-8, viewport, meaningful title and alt attributes for any images. Preserve section navigation across language changes. If an unsupported locale is encountered, fall back to English; no remote translation service is needed.

## Storage

All approved content is stored in local source files. Selected locale and menu state are held in browser memory only; refreshing may restore English. No cookies, localStorage, sessionStorage, forms, accounts, analytics or database are planned. Hosting-provider technical logging and external-link privacy policies remain outside application control. The contact link is conditional on student approval; otherwise use the translated fallback from Task 02. Approval and live link checks remain open.

## Design decisions and trade-offs

| ID | Decision and alternative | Benefits | Trade-offs | Traceability |
|---|---|---|---|---|
| DD-01 | Plain static HTML/CSS/JS instead of a framework or backend | Small deployment, few dependencies, simple shared-hosting compatibility | No server features; updates require editing files and redeploying | NFR-04–07, AC-10–13 |
| DD-02 | Central locale dictionary instead of three separate copies of the page | Consistent layout and IDs, one translation source, simpler checks | All keys must be maintained; JavaScript is needed for interactive switching | FR-01, FR-10, AC-01–02, AC-14 |
| DD-03 | Single-page anchor navigation instead of multiple pages | Fast navigation, simple routing, fewer broken paths | Long page requires clear hierarchy and mobile navigation | FR-09, NFR-01–03, AC-08–09 |
| DD-04 | In-memory language state instead of persistent storage | No client-side tracking or storage; predictable privacy | Language resets after refresh | FR-08, NFR-04, AC-07 |

## Reused components

No third-party UI components, external icons, photos, libraries or downloaded fonts are planned. Native HTML controls, CSS and system fonts will be used. The diagrams and wireframes are newly prepared for this project; the course repository template is retained as provided. Any later reuse must be recorded in `LICENSES.md` with source, owner and license before release. Final asset and source review remains pending.

## Design verification plan

- Compare all eight sections with Task 01 and the corrected Task 02 inventory.
- Inspect the desktop and mobile layouts and language controls against AC-01, AC-02, AC-08, AC-09 and AC-14.
- Check architecture and data handling against AC-07, AC-10–13 after implementation.
- CP2: design baseline prepared; teacher review, feedback and resulting changes must be recorded only if actually obtained. No tests have been executed at this design stage.
