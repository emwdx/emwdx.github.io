# Evan Weinberg · January 2027 portfolio review

Open [the comparison page](index.html) directly in a browser. For first impressions give each reader one starting page without showing the review page.

| Version | Starting page | What comes after the introduction |
| --- | --- | --- |
| A | [Concrete first](preview/concrete/index.html) | The EAL word sort, math course paths, and a unit draft. The values and framework follow the work. |
| B | [Abstract first](preview/framework/index.html) | Four core values and Designing for Capability, with links to concrete examples. |
| C | [Integrated](preview/connected/index.html) | A short account of how Evan works, followed by three projects, four values, and examples of his current work with educators. |

These are ordinary HTML files with relative links. To preview over HTTP locally from this directory, run `python3 -m http.server 8000 --bind 127.0.0.1`, then open [the local review](http://127.0.0.1:8000/). No package installation is required. Internet access is only needed to follow external resources. Nothing has been deployed or selected. No change of hosting, domain or mail configuration is part of this comparison.

## What changed

- The Venn centers “I tinker with things, sometimes productively.” [Evan’s portrait](../images/evan-weinberg-headshot.jpg) and greeting introduce the text alongside it. “Teaching & Learning” labels the opening diagram. The project catalogue retains “Education.” The three project illustrations contain no school materials. The full diagram is separate, with a text list for each overlap. Phones use the labeled overlaps and the complete text list.
- A shared source generates all three navigation trees, including a professional-learning page, the four core values, Designing for Capability, a framework toolkit, writing notes, About, 24 complete stories, 29 other resources, and a diagram with 36 links. The three copies of each detail page keep the visitor in the version they started with. A and B use optional value and practice associations in the story catalogue. C’s links live in src/content.py alongside its featured picks. Edit PORTFOLIO_FEATURES to change the stories, and edit VALUE_EXAMPLES or PORTFOLIO_VALUES to change which links appear with values or projects. The full framework pages remain available for review.
- The searchable index progressively enhances a complete HTML list. The only other script resolves old project fragments on the new homepages. Without scripting, a targeted link opens the story. The original site, article and gallery paths and historical prototype remain where they were. No new redirects or root-level changes.
- The opening cards and professional-learning copy use the January brief. The web toolkit adapts the January Framework Toolkit with responsive tables, diagrams, and planning prompts. The writing framework has a separate page under What I explore. The catalogue adapts the existing portfolio accounts. See [editorial review](review/editorial.md) for drafts and the media held for clearance.

## Editing and checking

Edit [the shared writing](src/content.py), [stories](src/stories.json), [resources](src/links.json), [templates](src/build.py), [framework resources](src/toolkit.py), [illustrations](src/figures.py), [styles](preview/assets/style.css) or [progressive enhancements](preview/assets/site.js). Story bodies are trusted, curated HTML. Preserve stable IDs. The source files are independent of the historical prototype. The font and images in preview/assets are local inputs. Three SVG illustrations are generated. DIN Condensed is preferred, with Barlow Condensed Bold available locally under its [license](preview/assets/barlow-license.txt).

From this directory with Python 3.10 or later, run

```sh
python3 -B src/build.py
python3 -B src/compare.py
python3 -B src/verify.py
```

The build copies the original headshot from the repository into the shared assets folder. The comparison page links to [desktop](review/opening.jpg) and [phone](review/opening-phone.jpg) views of the shared opening and uses six saved browser screenshots in review/. Refresh them after visual changes at 1440 × 950 and 390 × 844, scrolled to the section after the introduction. The verifier checks built routes and fragments and refreshes [page references](review/links.csv) and [asset sizes](review/media.csv). [Legacy inventory](review/legacy.csv) lists pre-existing paths, article permalinks, story fragments, references and captions. [Test notes](review/tests.md) describe the browser checks and limitations.

## Review boundaries

Keep this local for comparison. The index, sources and review materials are separate from the three site trees. Only preview/ contains visitor-facing files. The project has no accounts, tracking, private mail destination or sending code. The three-field note form explicitly cannot deliver. LinkedIn is available independently.

Before any release, confirm the selection, review images and external references, choose an approved host and check applicable hosting terms. A real contact route requires a separately approved provider, server-only secrets, verified sender, validated reply address and fields, size and rate limits, accessible spam protection, useful failure feedback, and no unnecessary logging or message storage. Test delivery, failures and privacy before enabling Send. Check every legacy route before any cutover. Keep the prior deployment and Git revision available to roll back. There is no cutover to undo here.

## Reader tryout

Start three or four readers in different orders, for example A–B–C, B–C–A and C–A–B. Include a colleague, someone unfamiliar with Evan’s work in schools and someone curious about creative work. Let them look around without a tour. Ask what Evan does, what they might bring him next semester and which example made that credible. Ask them to move from a project to an idea and back, find how to get in touch, find a creative image and open an old post. Repeat the key tasks on a phone. Record their words, their first click, the example they chose and where they hesitated. No reader feedback has been collected.

