"""Generate the separate review desk. No links to this page appear in preview/."""
from pathlib import Path
root=Path(__file__).resolve().parents[1]
parts=[]
for key,letter,title,hypothesis in [
 ('concrete','A','Work first','Can a reader see how I work from the word sort, the math pathways and the unit draft?'),
 ('framework','B','Thinking first','Do the four questions help someone imagine what we could work on together?'),
 ('connected','C','Ideas and projects','Can a reader start with an idea or an example and follow the connection in either direction?')]:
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
<p class="intro">The introduction is the same in all three versions. The screenshots show the first section after it. Open any version to start at the top.</p>
<section>{''.join(parts)}</section>
<aside><strong>For a first impression</strong><p>Give each reader one homepage link before showing them this comparison. Ask what they think Evan does and what question they might bring him. Let them find an example and a way to get in touch. The note forms are previews and cannot send.</p></aside>
</main></body></html>''')

