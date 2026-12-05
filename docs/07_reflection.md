# Reflection (400–600 words)

## From first prompt to launch

The goal of this project was to build a personal academic portfolio and document its development as a software engineering process rather than simply generate a website. I began by preparing the repository from the course template and defining the audience, scope, requirements, risks and acceptance criteria. The website needed to describe my educational background, subjects, programming skills, interests and future plans in Kazakh, Russian and English. I chose a minimalist dark design and a static architecture because the project did not need a database, account system or contact form. This also made deployment and maintenance more straightforward.

Before implementation, I prepared a sitemap, desktop and mobile wireframes, and editable UML diagrams. The initial Bolt implementation separated HTML, CSS, JavaScript and the translation dictionary. This structure made it possible to change the content and presentation without duplicating the entire page for each language. Working with AI helped create an initial version quickly, but the first result was not automatically ready for submission. The preview initially needed a manually started development server. The first version also lacked a prominent display name, and the mobile navigation remained visible when it should have closed.

## What I verified

The next iterations addressed these problems. Version 2 added the localized name and improved mobile menu behavior. Further inspection revealed that long Russian navigation labels could overlap the logo at certain desktop widths. Version 3 synchronized the navigation breakpoint between CSS and JavaScript. I then used screenshots and browser checks to assess language switching, navigation, screen widths and keyboard interaction. A review found that the Contact section lacked an approved link and the navigation landmark label was not translated. Version 4 added the GitHub contact link and localized the label while preserving the existing design and privacy statement. A subsequent isolated Chromium regression check recorded forty successful observations, including the three language dictionaries, layout bounds, menu interactions and link attributes. These checks did not replace testing of the published website.

I uploaded the static files to InfinityFree. The initial DNS error demonstrated that a successful file upload does not necessarily mean the website is accessible to visitors. After investigating DNS responses and using a different resolver, the site opened in Chrome. Screenshots showed the three desktop language versions and a secure HTTPS connection. A peer also reported that the site opened and worked on both Wi-Fi and mobile data, and pointed out the missing contact method in the earlier version.

## Remaining limitations

The portfolio intentionally does not provide user authentication, database features, analytics or a personal contact form. The website depends on the hosting provider for availability, HTTPS and technical logging. The hosted desktop Contact views and GitHub destination were documented. Phone screenshots revealed a likely stale-resource problem: the contact prefix did not switch languages and the button styling was absent. The versioned asset-URL correction was deployed. The Kazakh mobile screenshot and my confirmation of all three languages and the link support the targeted retest. Network measurements and some transcript details remain limitations. No individual teacher checkpoint took place. The existing automated checks provide evidence only for the scenarios that were executed.

## Next improvement

A future iteration could improve the portfolio with verified academic project descriptions, stronger accessibility and performance measurements, and additional language support. I would keep the static architecture unless a demonstrated requirement justifies introducing more complexity. The main engineering lesson is that AI-generated output requires verification, targeted corrections, version history and clear evidence of what actually works.
