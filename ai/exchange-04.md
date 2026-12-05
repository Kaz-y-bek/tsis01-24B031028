---
id: 4
date: 2026-12-06
tool: Bolt.new
model: Not visible
stage: debugging
---
## Prompt summary
Debugging of static multilingual portfolio.

## Exact prompt
Fix the existing portfolio without rebuilding it.

1. Add a prominent full name in the intro section: EN "Kazybek Zhaisanbay", RU "Жайсанбай Казыбек", KK "Жайсанбай Қазыбек". Keep the KZ logo.
2. Fix the mobile menu: CSS display:flex currently overrides the hidden attribute. On mobile, the menu must be closed by default and close on toggle, navigation selection, outside click, Escape and page scrolling. Keep desktop navigation visible. Synchronize aria-expanded and accessible labels.
3. Prevent horizontal overflow at 375px in all three languages.
4. Improve the hero section, typography, spacing and contrast while preserving the minimalist dark theme.

Preserve all eight data-section values, language test IDs, official degree translations and existing content. Add no dependencies, backend, personal contact details or invented projects. Do not deploy. Report changed files and actual verification results in under 150 words.

## Complete response
**Incomplete transcript — replace with actual full response before submission.**

Visible summary from Bolt: localized prominent hero name, hidden-state menu fix, 375px safeguards and typography polish; reported 38 matching keys and syntax checks; not browser-tested, nothing deployed. This is a summary of the visible response, not the full verbatim transcript.

## Output used
Version 2 files

## Problems found
Further Russian header overlap and resize state defects

## Changes made
Hero name, mobile close behavior, CSS layout

## Verification sources
Version 2 screenshots in original conversation; V3 browser tests
