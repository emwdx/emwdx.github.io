# Verification · January 2027

## Version C portfolio iteration

- Followed all internal links reachable from C’s homepage. The 29 reachable pages include projects, professional learning, About, and the project diagram. The framework and individual value pages are outside this navigation.
- Tested six pages at widths of 320, 390, 768, 1024, and 1440 pixels in Chrome with JavaScript off. Checked the project action, EAL story, professional learning page, values anchor, and separate framework review route.
- Rebuilt the previews and verified 2,850 link and asset references across 111 pages.

## Framework Toolkit iteration

- Rebuilt and audited 111 pages, 2,962 link and asset references, and 61 inventoried external URLs. All local links and fragments resolved.
- In Chrome, opened each version with JavaScript off and confirmed its first section, the exact wording of its four core values, and all project-to-value links in both directions. Checked the toolkit route, feedback loop, and planning table.
- Checked ten routes per version at 320, 390, 768, 920, 1024, and 1440 pixels for horizontal overflow. Inspected desktop and phone screenshots of the framework, resources, homepage sections, and supporting diagrams.
- With JavaScript enabled, checked the workshop deep link and searched the project index for Curriculoctopus. Refreshed the screenshots on the comparison page.

## Earlier local Chrome review

- Opened A, B and C directly on disk. Used normal scrolling, keyboard skip and links with JavaScript disabled and reduced motion enabled on a 390 × 844 viewport. Each version reached the professional-learning page, four ideas, UDD and back, projects, text diagram and contact. Verified the disabled Send control. No contact was attempted.
- Verified direct #building-with-teachers on each new homepage with scripting enabled, including phone width. Index search for Curriculoctopus found the curriculum story. Early checks caught missing body-text search and a fragment timing issue. Both passed on rerun.
- Checked the comparison, intro, first content section, full diagram, article and mobile renders. Tested for horizontal overflow on each version’s home, approach, writing note, diagram, learning page, index, friction idea and all three lead stories at widths of 320, 390, 768, 1024 and 1440 CSS pixels. No overflow detected.
- Offline audit passed on 108 generated HTML files and 2,630 link and asset references. Every local target and fragment resolved. Each page had a single h1 and distinct IDs. Image alternatives present. 61 external URLs inventoried. Spot checks returned HTTP 200 for the old portfolio, generative art, The Two Clocks, the public habit gallery and the UDD account. Indexed 312 article paths across 32 archive listing pages. No blanket claim about every historical external destination or media file.

- Checked the portrait and greeting outside the Venn, centered tagline, Teaching & Learning label, column order and viewport width across all three versions at 320, 390, 720, 768, 920, 1024, 1081, 1190, 1280 and 1440 pixels. Both opening links worked without scripting.

- Retested C after separating the four ideas from the three team questions. Confirmed four distinct idea links and three featured stories. With JavaScript off, followed each idea heading to its explanation, opened the first example, returned to the idea and verified all four summaries on the ideas page. Checked the layout at widths of 320, 390, 720, 768, 1024 and 1440 pixels. The A and B homepage files were unchanged. Only C was remeasured after this revision.

## Earlier throttled cold navigation

Local HTTP in headless Chrome, empty cache per page, 390 × 844 emulated mobile device at 2×, 150 ms configured latency, 1.6 Mbps down, 752 kbps up, 4× CPU slowdown. One run per homepage. Sizes in bytes. Times in milliseconds, rounded. LCP is the last observed largest contentful paint during the measurement window.

| Version | HTML | Total body bytes | Transfer reported by Chrome | Load | LCP |
|---|---:|---:|---:|---:|---:|
| A | 11,814 | 161,704 | 163,804 | 1,112 | 572 |
| B | 13,049 | 162,939 | 165,039 | 1,106 | 560 |
| C | 12,650 | 162,854 | 164,954 | 1,114 | 612 |

Each opening loaded HTML, CSS, a small script, the 132,053-byte portrait and three SVGs. This Mac provides DIN Condensed. Devices without it can load an additional 109,912-byte local font. The four retained project images are linked or lazy-loaded on detail pages only. These are local measurements, not field data or a basis for choosing a winner.

## Still open

Reader testing, real-device Safari/Android checks, screen reader review, any additional image clearances, mail delivery, provider error and rate-limit tests, and release hosting checks. The draft has no mail endpoint. The historical project remains independent of this build.

