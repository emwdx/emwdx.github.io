"""Generate three local, progressively enhanced sites from one editorial source."""
from pathlib import Path
from shutil import copyfile
from html import escape
from hashlib import sha256
import json, re
from content import *
import figures
import toolkit as kit

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT/'preview'
STYLESHEET_VERSION = sha256((SITE/'assets/style.css').read_bytes()).hexdigest()[:12]
def data(name):
    return json.loads((ROOT/'src'/(name+'.json')).read_text())
stories={s['id']:s for s in data('stories')}
resources=data('links')
illustrations=figures.draw()
figures.save(SITE/'assets')
portrait = 'evan-weinberg-headshot.jpg'
copyfile(ROOT.parent/'images'/portrait, SITE/'assets'/portrait)
TITLE='Evan Weinberg | Educator, maker and technology learning coach'
VERSIONS={'concrete':'Concrete first','framework':'Abstract first','connected':'Integrated'}
def url(k):
    return k+'.html'
def link(path,label,cls=''):
    return f'<a class="{cls}" href="{escape(path)}">{label}</a>'
def story(k,label=None,cls=''):
    return link(url(k),label or stories[k]['title'],cls)
def value_title(k):
    return VALUES[k][0].replace('and value.', '<em>and value</em>.')
def idea(k,label=None):
    return link('idea-'+url(k),label or value_title(k))
def artifact(k):
    name,alt,_=illustrations[k]
    return f'<img class="artifact" src="../assets/{name}.svg" alt="{alt}" width="512" height="256">'
def nav(home, portfolio):
    pairs=[('#learning' if home else 'learning.html','Professional learning'),
           ('#ideas' if home else 'ideas.html','Values'),('toolkit.html','Toolkit'),('projects.html','Projects'),
           (BLOG,'Blog archive'),('about.html','About'),('index.html#contact','Contact')]
    if portfolio:
        pairs=[('projects.html','Projects'),('learning.html','Professional learning'),
               ('index.html#values','Values'),('index.html#podcasts','Podcasts'),(BLOG,'Blog archive'),('about.html','About'),('index.html#contact','Contact')]
    return '<header><div class="wrap mast">'+link('index.html','Evan Weinberg','brand')+'<nav aria-label="Main">'+''.join(link(p,t) for p,t in pairs)+'</nav></div></header>'
def page(name,title,content):
    home=name=='index'
    stylesheet = '../assets/style.css'
    if name=='changemaker-studio' and folder.name=='connected':
        stylesheet += '?v='+STYLESHEET_VERSION
    title=TITLE if home else title+' | '+TITLE
    markup=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="robots" content="noindex,nofollow">
<meta name="description" content="{INTRO}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{INTRO}">
<link rel="stylesheet" href="{stylesheet}">
<script defer src="../assets/site.js"></script></head>
<body><a class="skip" href="#main">Skip to content</a>
{nav(home, folder.name=='connected')}
<main class="wrap" id="main">{content}</main>
<footer class="wrap">{link('index.html','Evan Weinberg')}<div>{link(GALLERY,'Generative art')}{link(BLOG,'Blog archive')}{link('index.html#contact','Contact')}</div></footer>
</body></html>'''
    (folder/url(name)).write_text(markup+'\n')

def rings(opening=False):
    # Leave the project map geometry intact. The opening needs more room in the center.
    radius,top,x,y = (318,327,337,570) if opening else (308,320,330,578)
    return f'''<svg viewBox="0 0 1000 900" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="9">
    <circle cx="500" cy="{top}" r="{radius}"/><circle cx="{x}" cy="{y}" r="{radius}"/><circle cx="{1000-x}" cy="{y}" r="{radius}"/></svg>'''

def hero(portfolio=False):
    mission = '<p class="intro mission">I want to help people become more capable of pursuing their own ideas.</p>' if portfolio else ''
    if portfolio:
        actions=link('projects.html','Explore my projects','primary')+link('learning.html','Professional learning','go')
    else:
        actions=link('#learning','Workshops &amp; professional learning','primary')+link('projects.html','Explore my projects','go')
    return f'''<section class="hero">
<div class="introduction">
<p class="hello"><img src="../assets/{portrait}" alt="Evan Weinberg" width="794" height="800">Hi, I’m Evan.</p>
<div class="statement"><h1>{INTRO}</h1>{mission}<p class="bio">{BIO}</p>
<div class="actions">{actions}</div></div>
</div>
<figure class="venn">
<div role="img" aria-label="The overlap of AI and technology, teaching and learning, and creativity, design, and making.">
{rings(opening=True)}
<b>AI &amp; technology</b><b>Teaching<br>&amp;<br>Learning</b><b>Creativity,<br>design, and<br>making</b>
</div>
<figcaption>I tinker with things, sometimes productively.</figcaption>
</figure>
</section>'''

def case(k):
    p=stories[k]
    caption={UDD:'The EAL workshop',MATH:'Math Pathways',UNIT:'The curriculum work'}[k]
    return f'''<article class="case">
{artifact(k)}<div><h3>{story(k)}</h3><p>{p['short']}</p>{story(k,caption,'go')}</div></article>'''

def invitation(long=False):
    more=f'<p>{MORE}</p>' if long else ''
    return f'''<section class="block" id="learning">
<h2>Workshops &amp; professional learning</h2>
<div class="split"><div class="intro"><p>{INVITE}</p>{more}</div>
<div class="focus">{''.join(f'<p><strong>{h}</strong> {t}</p>' for h,t in FOCUS.items())}</div></div>
<div class="formats"><strong>Ways we might work together</strong><span>Hands-on workshops · Collaborative planning and design sessions · Talks and live builds · Longer-term professional learning</span></div>
{link('learning.html','Professional learning formats and examples','go')}</section>'''

def concrete():
    links=''.join(f'<li>{idea(k)}</li>' for k in VALUES)
    return f'''<section class="block"><h2>What this looks like in practice</h2>
<div class="cases">{''.join(case(k) for k in LEADS)}</div></section>
{invitation(True)}
<section class="block split" id="ideas"><div><h2>What I value</h2>
<p>These projects have given me a few ways of thinking about the things I design.</p>
<p>{EXPERTISE}</p>
{link('ideas.html','Four core values and eight big ideas','go')}</div>
<ul class="ideas">{links}</ul></section>
<section class="block split"><div><h2>How I work</h2>
<p>{PURPOSE}</p></div><div>
<p>I use four questions to help me decide what to try with someone and what to look for afterwards.</p>
{link('approach.html','Designing for Capability','go')}</div></section>'''

def framework():
    examples={'build':(MATH,'Seeing the paths through a math program'),
              'friction':(CIRCUIT,'Starting with the sensors in our drawers'),
              'decisions':(BALL,'A collision or an explosion?'),
              'curiosity':(BEETS,'Remember You Ate Beets')}
    cards=''
    for key,(_,summary,question,*_) in VALUES.items():
        slug,label=examples[key]
        cards+=f'''<article><h3>{idea(key)}</h3>
<p>{summary}</p><div><strong>{question}</strong>{story(slug,label,'example')}</div></article>'''
    return f'''<section class="block" id="ideas"><h2>Four core values</h2>
<div class="values-grid">{cards}</div>
{link('ideas.html','How these values shape my practice','go')}</section>
<section class="block"><h2>Designing for Capability</h2>
{kit.cycle()}
{link('approach.html','Try the questions with a lesson or a workshop','go')}</section>
<section class="block"><h2>What this looks like in practice</h2>
<div class="cases">{''.join(case(k) for k in LEADS)}</div></section>
{invitation()}'''

def portfolio_value(key, home=False, label=None):
    href=('#' if home else 'index.html#')+VALUE_ANCHORS[key]
    return link(href,label or (value_title(key) if key in VALUES else 'Articulating what we know'))

def connected():
    features=[]
    for slug, heading, value, visual in PORTFOLIO_FEATURES:
        project=stories[slug]
        if visual=='ate-beets':
            image='<img class="artifact" src="../assets/ate-beets.jpeg" alt="Remember You Ate Beets app listing" loading="lazy">'
        else:
            image=artifact(visual)
        features.append(f"""<article class="case">{image}
<div><h3>{story(slug,heading)}</h3><p>{project['short']}</p>
<div class="feature-links">{story(slug,'Read the project','go')}
{portfolio_value(value,home=True)}</div></div></article>""")
    cards=[]
    for key in VALUES:
        links=' · '.join(story(slug) for slug in VALUE_EXAMPLES[key])
        cards.append(f'<article id="{VALUE_ANCHORS[key]}"><h3>{value_title(key)}</h3><p>{IDEA_INTROS[key]}</p><p class="practice">See it in practice · {links}</p></article>')
    lens=''.join(f'<div><dt>{name}</dt><dd>{question}</dd></div>' for name,question in HOME_LENS.items())
    return f"""<section class="block integrated" id="featured">
<div class="method"><h2>How I work</h2><div>
<p class="intro">When I sit down with a teacher or a team, I ask what they wish their students could do. Sometimes the tools we have make it hard to imagine anything beyond what’s already possible. If we can make a first version with AI, code, or materials we already have, we can try the idea and see what we want to change.</p>
</div></div>
<dl class="home-lens">{lens}</dl><p class="lens-return">New capability can change the purpose.</p>
<h2>Questions I’ve explored</h2><div class="cases portfolio-cases">{''.join(features)}</div></section>
<section class="block split" id="podcasts">
<h2>Podcasts</h2>
<div class="focus">
<p><strong>{link('https://open.spotify.com/show/48sITNH33SN2NfLS8gXcfI','Opposite of Neutral')}</strong><br>I’ve hosted this podcast with my friend Chris Wolf since 2023.</p>
<p><strong>{story('changemaker-ai-on-the-synergy-podcast','Changemaker AI on Synergy In Education')}</strong><br>Dom Verwey, Kathryn Berkman, and I talk about how our values shape the way we use AI in education.</p>
</div></section>
<section class="block" id="values"><span id="ideas"></span><h2>What I value</h2>
<div class="big-ideas">{''.join(cards)}</div>
<div class="idea-note" id="expertise"><p>{EXPERTISE}</p>
<p>{story(AI_ESSAY)} · {story('systems')}</p></div></section>
<section class="block split" id="learning"><div><h2>Professional learning</h2>
<p class="intro">I work with individual teachers and teams at Nido de Aguilas. That can mean thinking through a lesson with a teacher, working with a department to make sense of a question about its program, or running a workshop where colleagues try something they’ve been curious about.</p>
{link('learning.html','See examples of this work','go')}</div>
<div class="focus">{''.join(f'<p>{story(slug)}<br>{copy}</p>' for slug,copy in PORTFOLIO_LEARNING.items())}</div></section>"""

def explore(portfolio=False):
    pairs=[('projects.html','Search the project index'),('diagram.html','View the full Venn diagram'),(GALLERY,'Generative art gallery'),(BLOG,'Blog archive'),('explore.html','What I explore'),('toolkit.html','Framework toolkit')]
    if portfolio:
        pairs=pairs[:4]
    return '<section class="block split"><h2>Explore the projects</h2><div class="routes">'+''.join(link(p,t,'go') for p,t in pairs)+'</div></section>'


def contact(portfolio=False):
    if portfolio:
        return f'''<section id="contact" class="block">
<h2>What are you working on?</h2>
<p class="intro">If something here connects with a question you’re working on, I’d enjoy hearing from you.</p>
<p>If you have a twenty-minutes-a-day problem, tell me what it is.</p>
<p>{link(LINKEDIN,'Message me on LinkedIn','go')}</p></section>'''
    intro = 'If something here connects with a question you’re working on, I’d enjoy hearing from you.' if portfolio else 'If you’re working on a question about learning with your team, planning professional learning for educators, or exploring an idea you haven’t quite figured out how to pursue, I’d enjoy hearing about it.'
    return f'''<section id="contact" class="block split"><div>
<h2>What are you working on?</h2>
<p class="intro">{intro}</p>
{link(LINKEDIN,'Message me on LinkedIn','go')}</div>
<form aria-labelledby="note" aria-describedby="privacy" autocomplete="off" onsubmit="return false">
<h3 id="note">Send me a note</h3>
<p id="privacy"><strong>Preview only. This form doesn’t send or save messages.</strong> Please leave out confidential student or school information.</p>
<div class="pair"><label>Name<input autocomplete="off" maxlength="100"></label>
<label>Reply email<input type="email" autocomplete="off" maxlength="254"></label></div>
<label>What are you working on?<textarea rows="5" maxlength="4000"></textarea></label>
<button class="primary" type="button" disabled>Send me a note</button>
</form></section>'''

def article(title,body,trail=''):
    return f'<article class="reading">{trail}<h1>{title}</h1>{body}</article>'

def values_and_notes():
    rows=[]
    for k,(_,summary,question,lens,tool) in VALUES.items():
        uses=[(code,title,description) for code,(parent,title,description) in PRACTICES.items() if parent==k]
        applications=''.join(f'<h2 id="{code}">{title}</h2><p>{description}</p>' for code,title,description in uses)
        links=''.join(f'<p>{link("idea-"+url(k)+"#"+code,title)}</p>' for code,title,_ in uses)
        if k=='curiosity':
            applications='<h2>What do I want to make?</h2><p>My favorite things to build are tools for creating things. Building them tends to give me ideas for things I hadn’t considered making before.</p>'
            links='<p>What am I curious enough to try for myself?</p>'
        rows.append([idea(k),links])
        matches=[p for p in stories.values() if k in p.get('values', {})]
        features={'build':[UDD,MATH,UNIT], 'friction':[CIRCUIT,'live-translation','aideated'],
                  'decisions':['whats-next',BALL,CIRCUIT], 'curiosity':[BEETS,'a-qr-code-with-two-messages','from-code-to-pen']}[k]
        matches.sort(key=lambda p: features.index(p['id']) if p['id'] in features else len(features))
        cases=[f'<li>{story(p["id"])}<p>{p["values"][k]}</p></li>' for p in matches]
        more=''
        if len(cases)>3:
            more='<details><summary>More projects</summary><ul class="connections">'+''.join(cases[3:])+'</ul></details>'
        page('idea-'+k,VALUES[k][0],article(value_title(k),f'''<p class="intro">{IDEA_INTROS[k]}</p>
{applications}
<h2>Where this shows up</h2>
<ul class="connections">{''.join(cases[:3])}</ul>{more}
<h2>Try this with a team</h2><p>{question}</p>
<p>{link('toolkit.html#'+tool,kit.TOOLS[tool][0],'go')}</p>
<p>{link('approach.html#'+lens,'Designing for Capability · '+lens.capitalize())}</p>
<p>{link('ideas.html','All four values')} · {link('projects.html','All projects')}</p>''',link('ideas.html','Core values','eyebrow')))
    blocks=''.join(f'<article><h2>{idea(k)}</h2><p>{IDEA_INTROS[k]}</p></article>' for k in VALUES)
    page('ideas','Core values',f'''<article class="resource"><h1>What I value</h1>
<div class="big-ideas">{blocks}</div>
{kit.table('Eight big ideas',['Core values','In practice'],rows)}
<div class="idea-note"><p>{EXPERTISE}</p>{link('approach.html','Designing for Capability','go')}</div></article>''')
    page('approach','Designing for Capability',kit.approach())
    page('toolkit','Framework toolkit',kit.toolkit())
    page('explore','What I explore',kit.writing())

def about(portfolio=False):
    if portfolio:
        page('about','About',article('Hi, I’m Evan.', f"""
<p class="intro">I’m a teacher, maker, and learning coach for technology at The International School Nido de Aguilas in Santiago, Chile.</p>
<p>{BIO}</p>
<p>{PURPOSE}</p>
<p>{link('projects.html','Explore my projects','go')} · {link('learning.html','Professional learning')}</p>"""))
        return
    areas=[
        ('Teaching and technology','Choose tools in relation to what learners need to understand, including when to leave the tools aside.'),
        ('Making and technology','Prototype tools and explore ideas that were previously difficult to pursue.'),
        ('Teaching and making','Create experiences in which people try something, inspect evidence, and revise their thinking.'),
        ('All three together','Design experiences and tools with people that expand what they can do, understand, or decide.')]
    key=''.join(f'<li><strong>{label}</strong><p>{copy}</p></li>' for label,copy in areas)
    page('about','About',f'''<article class="resource">
<h1>Hi, I’m Evan.</h1><p class="intro">I’m a teacher, maker, and learning coach for technology at The International School Nido de Aguilas in Santiago, Chile.</p><p>{BIO}</p>
<section class="resource-section"><h2>What I bring</h2>
<div class="split overlaps"><div class="venn">
{rings(opening=True)}
<b>AI &amp; technology</b><b>Teaching<br>&amp;<br>Learning</b><b>Creativity,<br>design, and<br>making</b>
<div class="markers" aria-hidden="true"><span>1</span><span>2</span><span>3</span><span>4</span></div>
</div><ol>{key}</ol></div></section>
<div class="split resource-section"><div><h2>What I value</h2><p>{PURPOSE}</p>
{link('ideas.html','My four core values','go')}</div>
<div><h2>How I work</h2><p>I use four questions to help me decide what to try with someone and what to look for afterwards.</p>
{link('approach.html','Designing for Capability','go')}</div></div>
<div class="tool-links">{link('learning.html','Professional learning')}{link('index.html#contact','Send me a note')}</div></article>''')

def learning(portfolio=False):
    if portfolio:
        page('learning','Professional learning',article('Professional learning',f"""
<p class="intro">I work with teachers and teams on questions from their classrooms. We might plan a lesson, try a different way to see what students are doing, or build a tool around an idea a teacher wants to try.</p>
<h2>Working with teachers</h2>
<p>Maxwell Phillips and I planned three IB Physics lessons around a question about energy. We gave students time to compare what they saw with evidence from an earlier lesson. {story(BALL)}</p>
<p>At Universidad del Desarrollo, I asked English language teachers to imagine what they wanted students to be able to do. We used AI to turn ideas into activities the teachers could try and change. {story(UDD)}</p>
<h2>Working with teams</h2>
<p>We ran a two-day AI design workshop with around twenty educators at Nido. {story('aideated')}</p>
<p>I made a unit one-pager so a middle school math team could start discussing what they teach. {story(UNIT)}</p>
<p>School leaders wanted to see how students move through our math program. I brought together information from different systems and built a visualization we could look at together. {story(MATH)}</p>
<p>When colleagues wanted to use the sensors and boards we already had, I put together a resource and sat with them as they tried their ideas. {story(CIRCUIT,'Physical computing with colleagues')}</p>
<p>{link('projects.html','Explore my projects','go')}</p>"""))
        return

    page('learning','Workshops & professional learning',article('Workshops &amp; professional learning',f'''
<p class="intro">What does your team need time to think about together? That’s where I’d start.</p>
<p>{INVITE}</p><p>{MORE}</p>
<h2>What might we work on?</h2>
{''.join(f'<p><b>{h}</b> {t}</p>' for h,t in FOCUS.items())}
<h2>Ways we might work together</h2>
<p><b>Hands-on workshops.</b> A half day or a full day, in person or online. Bring something you already use in class. What would you like to change about it?</p>
<p><b>Collaborative planning and design sessions.</b> Bring a unit or a question the team has been discussing. We can try a first draft together and decide what to look for when you use it.</p>
<p><b>Talks and live builds.</b> We can make the design decisions visible as we go. Rob Stauffer and I work through one in {link('https://www.youtube.com/watch?v=69evrh49JIQ','Planning for Pairs')}.</p>
<p><b>Longer-term professional learning.</b> A series over a term leaves room to try something between sessions and bring back what happened.</p>
<p>{link('toolkit.html','Framework toolkit for teams','go')}</p>
<h2>Examples</h2>
<p>{story(UDD)} at Universidad del Desarrollo started with a word sort. By the third version, teachers could choose the words and categories.</p>
<p>For a {story(CIRCUIT,'physical computing workshop')}, we worked with the boards and sensors we already had in our drawers.</p>
<p>Lisa Rial and I co-presented {link(AMISA,'Bridging Minds and Machines')} at AMISA in Panama City. We looked at ways teachers could use AI to make resources and accommodations for their students.</p>
<p>More on {link('https://evanweinberg.com/coding_with_ai.html','building with educators')} and {link('https://evanweinberg.com/alongside.html','Alongside')}.</p>
<p>{link('index.html#contact','What are you working on?','go')}</p>'''))

def detail(p, portfolio=False):
    k=p['id']
    media=[]
    for pic in p['media']:
        path='../assets/'+pic['file']
        alt=escape(pic['alt'])
        dimensions = f' width="{pic["width"]}" height="{pic["height"]}"' if 'width' in pic else ''
        item=link(path,'View the repair (animated GIF)') if path.endswith('.gif') else f'<a href="{path}"><img loading="lazy" src="{path}" alt="{alt}"{dimensions}></a>'
        figure_class = ' class="studio-screenshot"' if k == 'changemaker-studio' else ''
        media.append(f'<figure{figure_class}>{item}<figcaption>{alt}</figcaption></figure>')
    body=p['body'].format(**{'media'+str(i):m for i,m in enumerate(media)})
    if k in LEADS:
        body=artifact(k)+body
    meta=' · '.join(x for x in (p['date'],p['status']) if x)
    trail=link('projects.html','All projects','eyebrow')+f'<p class="meta">{meta}</p>'
    if not portfolio:
        items=''.join(f'<li>{idea(key)}<p>{note}</p></li>' for key,note in p.get('values', {}).items())
        practices=''.join(f'<p>{link("idea-"+url(PRACTICES[a][0])+"#"+a,PRACTICES[a][1])}</p>' for a in p.get('practices', []))
        if practices:
            practices='<h2>In practice</h2>'+practices
        if items:
            body+=f'<h2>Core values in this project</h2><ul class="connections">{items}</ul>'
        body+=practices
        body+=f'<p>{link("ideas.html","All values")} · {link("projects.html","All projects")}</p>'
    else:
        key=PORTFOLIO_VALUES.get(k)
        related=PORTFOLIO_RELATED.get(k, ())
        if not related and key in VALUE_EXAMPLES:
            related=tuple(slug for slug in VALUE_EXAMPLES[key] if slug!=k)[:1]
        ideas=f'<p>Related idea · {portfolio_value(key)}</p>' if key else ''
        projects=' · '.join(story(slug) for slug in related)
        if ideas or projects:
            body+=f'<div class="project-related"><h2>Ideas this project explores</h2>{ideas}<p>{projects}</p></div>'
        body+=f'<p>{link("projects.html","All projects","go")}</p>'
    page(k,p['title'],article(p['title'],body,trail))

def catalogue(portfolio=False):
    groups={}
    for k,p in stories.items():
        match=' '.join([p['original'],p['label'],p['short'],p['credits'] or '',re.sub(r'<[^>]+>|\{media\d+\}', ' ', p['body'])])
        summary=f'<p class="project-description">{escape(INDEX_DESCRIPTIONS.get(k,p["short"]))}</p>' if portfolio else ''
        category=area_name(p['category']) if portfolio else p['category']
        groups.setdefault(category,[]).append(f'<li data-match="{escape(' '.join(match.split()))}" id="{k}">{story(k)}{summary}</li>')
    for cat,rows in resources.items():
        groups[cat]=[f'<li>{link(path,t)}'+(f'<p class="project-description">{EXTERNAL_DESCRIPTIONS[t]}</p>' if portfolio and t in EXTERNAL_DESCRIPTIONS else '')+'</li>' for t,path in rows.items()]
    if portfolio:
        start_here=list(dict.fromkeys([slug for slug,*_ in PORTFOLIO_FEATURES]+list(PORTFOLIO_LEARNING)))
        groups={'Start here':[f'<li>{story(k)}<p class="project-description">{escape(INDEX_DESCRIPTIONS.get(k,stories[k]["short"]))}</p></li>' for k in start_here], **groups}
    lists=''.join(f'<section class="collection"><h2>{escape(group)}</h2><ul>{"".join(items)}</ul></section>' for group,items in groups.items())
    page('projects','Project index',f'''<div class="listing"><h1>Project index</h1>
<p>{link('diagram.html','Full Venn diagram')} · {link(GALLERY,'Generative art gallery')} · {link(BLOG,'Blog archive')}</p>
<label hidden id="filter">Find a project<input id="search" type="search" placeholder="Search by project, topic or collaborator"></label>
<p id="feedback" role="status"></p>{lists}</div>''')
    destinations={t:u for g in resources.values() for t,u in g.items()}
    destinations.update({'Generative art':GALLERY,'Building with educators':'https://evanweinberg.com/coding_with_ai.html'})
    def extra(cat):
        return [link(destinations[key],key if portfolio else name) for name,key in MAP_LINKS.get(cat,[])]
    def zone(cat,left,top,heading=''):
        labels={MATH:'Math Pathways','do-you-know-blue':'Do You Know Blue?', 'a-qr-code-with-two-messages':'QR code design','what-i-havent-put-down-in-words':'AI automation'}
        chips=''.join(story(k,escape(p["title"] if portfolio else labels.get(k,p["label"]))) for k,p in stories.items() if p['category']==cat)
        chips+=''.join(extra(cat))
        return f'<div style="left:{left}%;top:{top}%"><strong>{heading}</strong>{chips}</div>'
    regions=[('AI & technology',50,17,'AI &amp; technology'),('Education',17,70,'Education'),
             ('Creativity, design, and making',82,72,'Creativity,<br>design, and<br>making'),
             ('Where all three meet',50,58),('Education + making',50,76),
             ('Technology + making',68.2,40),('Education + technology',31.7,40.1)]
    plain=''.join(f'<h2>{escape(area_name(t) if portfolio else t)}</h2>'+ (f'<p>{OVERLAP_NOTES[t]}</p>' if portfolio and t in OVERLAP_NOTES else '')+'<ul>' +''.join(f'<li>{story(k)}</li>' for k,p in stories.items() if p['category']==t)+''.join('<li>'+a+'</li>' for a in extra(t))+'</ul>' for t,*_ in regions)
    diagram=portfolio_diagram() if portfolio else f'<div class="map">{rings()}{''.join(zone(*args) for args in regions)}</div>'
    page('diagram','Project diagram',f'''<section class="listing"><h1>Project diagram</h1>
<p>{link('#text','Browse by overlap in text')} · {link('projects.html','Search all projects')}</p>
{diagram}
<div id="text">{plain}</div></section>''')

def portfolio_diagram():
    labels = [
        (50,19,'AI &amp; technology'),(17.3,74,'Teaching<br>&amp;<br>Learning'),(82.7,74,'Creativity,<br>design, and<br>making')]
    marks=''.join(f'<b style="left:{x}%;top:{y}%">{label}</b>' for x,y,label in labels)
    nums=''.join(f'<span>{i}</span>' for i in range(1,5))
    notes=''.join(f'<li><strong>{escape(area_name(area))}</strong><p>{OVERLAP_NOTES[area]}</p></li>' for area in OVERLAP_NOTES)
    return f'<div class="split overlaps portfolio-diagram"><div class="venn">{rings(opening=True)}{marks}<div class="markers" aria-hidden="true">{nums}</div></div><ol>{notes}</ol></div>'

def area_name(name):
    return name.replace('Education','Teaching & learning')

def redirect(old, new, title):
    page(old,title,article(title,f'<p>{link(url(new),title,"go")}</p>'))
    path=folder/url(old)
    path.write_text(path.read_text().replace('</head>',f'<meta http-equiv="refresh" content="0; url={url(new)}"></head>',1))

for key,render in zip(VERSIONS,[concrete,framework,connected]):
    folder=SITE/key
    folder.mkdir(exist_ok=True)
    portfolio=key=='connected'
    values_and_notes()
    if portfolio:
        for slug, changes in data('portfolio_stories').items():
            stories[slug] = {**stories.get(slug, {}), **changes, 'id': slug}
            if slug == 'changemaker-studio':
                for shot in changes['media']:
                    file = shot['file']
                    copyfile(ROOT.parent/'new_site'/file, SITE/'assets'/file)
        for old in PORTFOLIO_REDIRECTS:
            stories.pop(old)
    aliases=''.join(f'<p class="alias" id="{k}">{story(k,cls="go")}</p>' for k in stories)
    if portfolio:
        aliases+=''.join(f'<p class="alias" id="{old}">{story(new,cls="go")}</p>' for old,new in PORTFOLIO_REDIRECTS.items())
    page('index',TITLE,aliases+hero(portfolio)+render()+explore(portfolio)+contact(portfolio))
    about(portfolio)
    learning(portfolio)
    catalogue(portfolio)
    for p in stories.values():
        detail(p, portfolio)

    if portfolio:
        for old,new in PORTFOLIO_REDIRECTS.items():
            redirect(old,new,stories[new]['title'])
