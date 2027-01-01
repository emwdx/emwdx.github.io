"""Generate the separate review desk. No links to this page appear in preview/."""
from pathlib import Path
root=Path(__file__).resolve().parents[1]
parts=[]
for key,letter,title,hypothesis in [
 ('concrete','A','Concrete first','What can a reader infer about Evan’s approach from a word sort, a course map, and a unit draft?'),
 ('framework','B','Abstract first','Do the values and four questions help a reader imagine working with Evan?'),
 ('connected','C','Integrated','Can a reader see what Evan does with educators and how technology helps them try their ideas?')]:
    parts.append(f'''<article><h2><small>{letter}</small>{title}</h2>
<p>{hypothesis}</p><a class="primary" href="preview/{key}/index.html">Open version {letter} →</a>
<a href="review/{key}.jpg"><img src="review/{key}.jpg" width="1440" height="950" alt="{title} on desktop, after the shared introduction"></a>
<div><a href="review/{key}.jpg">Desktop view</a> · <a href="review/{key}-phone.jpg">Phone view</a></div></article>''')
(root/'index.html').write_text(f'''<!doctype html><html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Portfolio review · Evan Weinberg</title>
<link rel="stylesheet" href="preview/assets/style.css">
<style>
main{{padding:5vw 0}}.mast{{position:static}}h1{{margin:36px 0 16px}}.intro{{max-width:66ch}}
section{{display:grid;grid-template-columns:repeat(3,1fr);gap:3vw;margin-top:45px}}
article{{border-top:3px solid;padding:23px 0;display:grid;grid-template-rows:auto 1fr auto auto auto;justify-items:start;gap:18px}}
article h2{{font-size:clamp(26px,2.2vw,38px)}}small{{color:var(--red);margin-right:14px}}
img{{display:block;width:100%;height:auto;border:1px solid var(--line);margin-top:12px}}
article div{{font-size:15px}}aside{{margin-top:36px;border-top:1px solid;padding-top:20px;max-width:70ch}}
@media(max-width:820px){{section{{grid-template-columns:1fr}}}}
</style></head>
<body><main class="wrap"><div class="mast"><b class="brand">Evan Weinberg</b><span class="eyebrow">Portfolio review · January 2027</span></div>
<h1>Three ways into the work</h1>
<p class="intro">All three versions share the same opening. See it on <a href="review/opening.jpg">desktop</a> or <a href="review/opening-phone.jpg">mobile</a>. The screenshots below show what comes next.</p>
<section>{''.join(parts)}</section>
<aside><strong>Shared resources</strong><p><a href="preview/connected/about.html">What I bring</a> · <a href="preview/connected/index.html#ideas">What I value in C</a> · <a href="preview/framework/approach.html">Designing for Capability</a> · <a href="preview/framework/toolkit.html">Framework toolkit</a></p></aside>
<aside><strong>For a first impression</strong><p>Give each reader one homepage link before showing them this comparison. Ask what they think Evan does and what question they might bring him. Let them find an example and a way to get in touch. The note forms are previews and cannot send.</p></aside>
</main></body></html>''')

