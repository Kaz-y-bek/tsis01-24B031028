# Reflection (400–600 words)

## From first prompt to launch

I built a personal academic portfolio and documented its development as a software engineering process. I began by preparing the repository from the course template and defining the audience, scope, requirements, risks and acceptance criteria. The site presents my education, skills, interests and plans in three languages. I chose a minimalist dark design and a static architecture because the project did not need a database, account system or contact form. This also made deployment and maintenance more straightforward.

Before implementation, I prepared a sitemap, desktop and mobile wireframes, and editable UML diagrams. The initial Bolt implementation separated HTML, CSS, JavaScript and the translation dictionary. This avoids duplicating pages for each language. Working with AI helped create an initial version quickly, but the first result was not automatically ready for submission. The preview initially needed a manually started development server. The first version also lacked a prominent display name, and the mobile navigation remained visible when it should have closed.

## What I verified

The next iterations addressed these problems. Version 2 added the localized name and improved mobile menu behavior. Further inspection revealed that long Russian navigation labels could overlap the logo at certain desktop widths. Version 3 synchronized the navigation breakpoint between CSS and JavaScript. I then used screenshots and browser checks to assess language switching, navigation, screen widths and keyboard interaction. A review found that the Contact section lacked an approved link and the navigation landmark label was not translated. Version 4 added the GitHub contact link and localized the label while preserving the existing design and privacy statement. A subsequent isolated Chromium regression check recorded forty successful observations, including the three language dictionaries, layout bounds, menu interactions and link attributes. These checks did not replace testing of the published website.

I uploaded the static files to InfinityFree. The initial DNS error demonstrated that a successful file upload does not necessarily mean the website is accessible to visitors. After investigating DNS responses and using a different resolver, the site opened in Chrome. Screenshots showed the three desktop language versions and a secure HTTPS connection. A peer also reported that the site opened and worked on both Wi-Fi and mobile data, and pointed out the missing contact method in the earlier version.

## Remaining limitations

The portfolio intentionally does not provide user authentication, database features, analytics or a personal contact form. Hosting controls availability, HTTPS and technical logging. The hosted desktop Contact views and GitHub destination were documented. Phone screenshots revealed a likely stale-resource problem: the contact prefix did not switch languages and the button styling was absent. The versioned asset-URL correction was deployed. The Kazakh mobile screenshot and my confirmation of all three languages and the link support the targeted retest. The final Chrome Network audit found a missing favicon, which I corrected before repeating the test. All five visible requests returned 200 and 21.4 KB transferred. Lighthouse scored 100 for performance, accessibility and best practices, and 90 for SEO. Safari required a DNS adjustment before the three languages and navigation worked. A limited Git history scan found no matching secret patterns. The final live Console screenshot showed no visible errors or issues. Some transcript details remain unavailable. No individual teacher checkpoint took place. Tests cover only executed scenarios.

## Next improvement

Future improvements include verified projects, deeper quality checks and additional languages. I would keep the static architecture unless a demonstrated requirement justifies introducing more complexity. The main engineering lesson is that AI-generated output requires verification, targeted corrections, version history and clear evidence of what actually works.
