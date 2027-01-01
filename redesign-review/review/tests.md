# Verification · January 2027

## Local Chrome review

- Opened A, B and C directly on disk. Used normal scrolling, keyboard skip and links with JavaScript disabled and reduced motion enabled on a 390 × 844 viewport. Each version reached the professional-learning page, four ideas, UDD and back, projects, text diagram and contact. Verified the disabled Send control. No contact was attempted.
- Verified direct #building-with-teachers on each new homepage with scripting enabled, including phone width. Index search for Curriculoctopus found the curriculum story. Early checks caught missing body-text search and a fragment timing issue. Both passed on rerun.
- Checked the comparison, intro, first content section, full diagram, article and mobile renders. Tested for horizontal overflow on each version’s home, approach, writing note, diagram, learning page, index, friction idea and all three lead stories at widths of 320, 390, 768, 1024 and 1440 CSS pixels. No overflow detected.
- Offline audit passed on 108 generated HTML files and 2,636 link and asset references. Every local target and fragment resolved. Each page had a single h1 and distinct IDs. Image alternatives present. 61 external URLs inventoried. Spot checks returned HTTP 200 for the old portfolio, generative art, The Two Clocks, the public habit gallery and the UDD account. Indexed 312 article paths across 32 archive listing pages. No blanket claim about every historical external destination or media file.

## Throttled cold navigation

Local HTTP in headless Chrome, empty cache per page, 390 × 844 emulated mobile device at 2×, 150 ms configured latency, 1.6 Mbps down, 752 kbps up, 4× CPU slowdown. One run per homepage. Sizes in bytes. Times in milliseconds, rounded. LCP is the last observed largest contentful paint during the measurement window.

| Version | HTML | Total body bytes | Transfer reported by Chrome | Load | LCP |
|---|---:|---:|---:|---:|---:|
| A | 11,633 | 28,826 | 30,626 | 518 | 528 |
| B | 12,868 | 30,061 | 31,861 | 516 | 528 |
| C | 11,685 | 28,878 | 30,678 | 512 | 528 |

Each opening loaded HTML, CSS, a small script and three SVGs. This Mac provides DIN Condensed. Devices without it can load an additional 109,912-byte local font. The four retained project images are linked or lazy-loaded on detail pages only. These are local measurements, not field data or a basis for choosing a winner.

## Still open

Reader testing, real-device Safari/Android checks, screen reader review, any additional image clearances, mail delivery, provider error and rate-limit tests, and release hosting checks. The draft has no mail endpoint. The historical project remains independent of this build.

