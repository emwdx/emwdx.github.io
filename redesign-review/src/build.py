"""Generate three local, progressively enhanced sites from one editorial source."""
from pathlib import Path
from html import escape
import json, re
from content import *
import figures

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT/'preview'
def data(name):
    return json.loads((ROOT/'src'/(name+'.json')).read_text())
stories={s['id']:s for s in data('stories')}
resources=data('links')
illustrations=figures.draw()
figures.save(SITE/'assets')
TITLE='Evan Weinberg | Educator, maker and technology learning coach'
VERSIONS={'concrete':'Work first','framework':'Thinking first','connected':'Ideas and projects'}
def url(k):
    return k+'.html'
def link(path,label,cls=''):
    return f'<a class="{cls}" href="{escape(path)}">{label}</a>'
def story(k,label=None,cls=''):
    return link(url(k),label or stories[k]['title'],cls)
def idea(k,label=None):
    return link('idea-'+url(k),label or IDEAS[k][0])
def artifact(k):
    name,alt,_=illustrations[k]
    return f'<img class="artifact" src="../assets/{name}.svg" alt="{alt}" width="512" height="256">'
def nav(home):
    pairs=[('#learning' if home else 'learning.html','Professional learning'),
           ('#ideas' if home else 'ideas.html','Ideas'),('projects.html','Projects'),
           (BLOG,'Blog archive'),('about.html','About'),('index.html#contact','Contact')]
    return '<header><div class="wrap mast">'+link('index.html','Evan Weinberg','brand')+'<nav aria-label="Main">'+''.join(link(p,t) for p,t in pairs)+'</nav></div></header>'
def page(name,title,content):
    home=name=='index'
    title=TITLE if home else title+' | '+TITLE
    markup=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="robots" content="noindex,nofollow">
<meta name="description" content="{INTRO}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{INTRO}">
<link rel="stylesheet" href="../assets/style.css">
<script defer src="../assets/site.js"></script></head>
<body><a class="skip" href="#main">Skip to content</a>
{nav(home)}
<main class="wrap" id="main">{content}</main>
<footer class="wrap">{link('index.html','Evan Weinberg')}<div>{link(GALLERY,'Generative art')}{link(BLOG,'Blog archive')}{link('index.html#contact','Contact')}</div></footer>
</body></html>'''
    (folder/url(name)).write_text(markup+'\n')

def rings():
    return '''<svg viewBox="0 0 1000 900" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="9">
    <circle cx="500" cy="320" r="308"/><circle cx="330" cy="578" r="308"/><circle cx="670" cy="578" r="308"/></svg>'''

def hero():
    return f'''<section class="hero">
<div><p class="hello">Hi, I’m Evan.</p>
<h1>{INTRO}</h1><p class="bio">{BIO}</p>
<div class="actions">{link('#learning','Workshops &amp; professional learning','primary')}{link('projects.html','Explore my projects','go')}</div></div>
<figure><div class="venn" role="img" aria-label="The overlap of education, creativity, design and making, and AI and technology.">{rings()}
<b>AI &amp; technology</b><b>Education</b><b>Creativity,<br>design,<br>making</b></div>
<figcaption>I tinker with things, sometimes productively.</figcaption></figure>
</section>'''

def case(k,compact=False):
    p=stories[k]
    caption={UDD:'The EAL workshop',MATH:'Math Pathways',UNIT:'The curriculum work'}[k]
    return f'''<article class="case{' compact' if compact else ''}">
{artifact(k)}<div><h3>{story(k)}</h3><p>{p['short']}</p>{story(k,caption,'go')}</div></article>'''

def invitation(long=False):
    more=f'<p>{MORE}</p>' if long else ''
    return f'''<section class="block" id="learning">
<h2>Workshops &amp; professional learning</h2>
<div class="split"><div class="intro"><p>{INVITE}</p>{more}</div>
<div class="focus">{''.join(f'<p><strong>{h}</strong> {t}</p>' for h,t in FOCUS.items())}</div></div>
<div class="formats"><strong>Ways we might work together</strong><span>Hands-on workshops · Collaborative planning and design sessions · Talks and live builds · Longer-term professional learning</span></div>
{link('learning.html','Professional learning formats and examples','go')}</section>'''

def idea_list(teasers=False):
    samples=[(MATH,'Seeing the paths through a math program'),(CIRCUIT,'Starting with a drawer full of sensors'),(BALL,'Was it a collision or an explosion?'),(BEETS,'An app to remind me I ate beets')]
    result=''
    for k,(slug,caption) in zip(IDEAS,samples):
        sample=story(slug,caption,'example') if teasers else ''
        result+=f'<li>{idea(k)}{sample}</li>'
    return '<ul class="ideas">'+result+'</ul>'

def concrete():
    return f'''<section class="block"><h2>What this looks like in practice</h2>
<div class="cases">{''.join(case(k) for k in LEADS)}</div></section>
{invitation(True)}
<section class="block split" id="ideas"><div><h2>Ideas I keep coming back to</h2>
<p>These projects have given me a few ways of thinking about the things I design.</p>
<p>Four questions help me work out where to start and what to pay attention to.</p>
{link('approach.html','How I approach a question','go')}</div>{idea_list()}</section>'''

def questions(full=False):
    result=''
    for title,(q,note) in QUESTIONS.items():
        body=f'<p>{note}</p>' if full else ''
        result+=f'<div id="{title.lower()}"><p class="eyebrow">{title}</p><p class="question">{q}</p>{body}</div>'
    return f'<div class="questions">{result}</div>'

def framework():
    rows=''
    for k,examples in [('build',''),('friction',story(CIRCUIT,'Physical computing workshop')),
        ('decisions',story('whats-next','Ask students what’s next')+' · '+story(BALL,'IB Physics with Maxwell Phillips')),
        ('curiosity',story(BEETS,'Remember You Ate Beets')+' · '+link(GALLERY,'Generative art'))]:
        cases=f'<div class="twins">{case(MATH)}{case(UNIT)}</div>' if k=='build' else ''
        rows+=f'<div class="conviction"><h3>{idea(k)}</h3><div><p>{IDEAS[k][1]}</p>{examples}</div></div>{cases}'
    return f'''<section class="block" id="ideas"><h2>How I approach a question</h2>
<p>I come back to these questions at different points in the work.</p>
{questions()}
<div class="application">{case(UDD,True)}</div>
{link('approach.html','More about these questions','go')}</section>
<section class="block"><h2>Ideas I keep coming back to</h2>{rows}</section>
{invitation()}'''

def connected():
    return f'''<section class="block"><h2>Explore an idea or a project</h2>
<a class="mobile go" href="#ideas">Jump to the four ideas</a>
<div class="paths"><div id="ideas"><h3 class="eyebrow">Ideas I keep coming back to</h3>
{idea_list(True)}{link('approach.html','How I approach a question','go')}</div>
<div id="featured"><h3 class="eyebrow">Featured projects</h3>
{''.join(case(k,True) for k in LEADS)}</div></div></section>
{invitation()}'''

def explore(version):
    pairs=[('projects.html','Search the project index'),('diagram.html','View the full Venn diagram'),(GALLERY,'Generative art gallery'),(BLOG,'Blog archive'),('explore.html','What I explore'),('approach.html','How I approach a question')]
    if version != 'framework':
        pairs.pop()
    return '<section class="block split"><h2>Explore the projects</h2><div class="routes">'+''.join(link(p,t,'go') for p,t in pairs)+'</div></section>'

def contact():
    return f'''<section id="contact" class="block split"><div>
<h2>What are you working on?</h2>
<p class="intro">If you’re working on a question about learning with your team, planning professional learning for educators, or exploring an idea you haven’t quite figured out how to pursue, I’d enjoy hearing about it.</p>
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

def prompts(items):
    return '<dl>'+''.join(f'<dt><strong>{label}</strong></dt><dd>{question}</dd>' for label,question in items.items())+'</dl>'

def ideas_and_notes():
    page('ideas','Ideas',article('Ideas I keep coming back to',f'<p>{PURPOSE}</p>{idea_list(True)}<p>{link("approach.html","How I approach a question","go")}</p>'))
    for k,(title,summary,extension,note,lens,examples) in IDEAS.items():
        cases=''.join(f'<li>{story(slug)}<p>{stories[slug]["ideas"][k]}</p></li>' for slug in examples)
        page('idea-'+k,title,article(title,f'''<p class="intro">{summary}</p>
<h2>{extension}</h2><p>{note}</p><h2>Where this shows up</h2>
<ul class="connections">{cases}</ul>
<p>{link('approach.html#'+lens,'How I approach a question · '+lens.capitalize(),'go')}</p>
<p>{link('ideas.html','All four ideas')} · {link('projects.html','All projects')}</p>''',link('ideas.html','All ideas','eyebrow')))
    page('approach','How I approach a question',article('How I approach a question',f'''
<p class="intro">{PURPOSE}</p><p>I can start with any of these questions. Once I discover I can do something, what I want to do often changes.</p>
{questions(True)}
<h2>What changed for the person?</h2>
<p>A working app, a smoother lesson, or a finished artifact may be useful, but it does not by itself establish learning or increased agency. The final question asks what changed for the person and what evidence I have for that change.</p>
<p>One form of capability is being able to complete an activity. Another is recognizing that a new kind of activity is within reach.</p>
<h2>What I’m working toward</h2>
<p>To help people become more capable of pursuing their own ideas, and to challenge the conditions that prevent them from doing so.</p>
<p>{story(UDD,'How a word sort changed at a workshop','go')}</p>
<h2>Ideas I keep coming back to</h2>{idea_list()}
{link('explore.html','What I explore','go')}'''))
    page('explore','What I explore',article('What I explore',f'''
<p class="intro">Education is my primary source of experience, not the boundary of what I can write about. I can use an example from a classroom, a workshop or a personal project to explore ideas that also matter outside school.</p>
<h2>Learning</h2><p>Understanding, practice, judgment, assessment, independence and how adults learn. {story('whats-next')}</p>
<h2>Making</h2><p>Curiosity, prototypes, creative practice and tools for making other things, with or without code. {story('from-code-to-pen')}</p>
<h2>Technology</h2><p>What we can do for ourselves, who owns our tools, digital literacy, privacy and how teams work together. {story('build-it-or-buy-it')}</p>
<h2>Seven angles for one idea</h2>
<p>A story can sit across all three broad topics and need not become writing at all.</p>
{prompts(ANGLES)}
<h2>What I noticed</h2>
<p>When something catches my attention, these questions give me a place to put it. Not every question needs a complete answer, and an entry doesn’t need to become a post.</p>
{prompts(CAPTURE)}
<p>{link(BLOG+'2019/01/29/the-two-clocks/','The Two Clocks')} · {link(BLOG,'Blog archive')} · {link('ideas.html','All ideas')}</p>'''))
    page('about','About',article('Hi, I’m Evan.', f'''<p class="intro">I’m a teacher, maker and learning coach for technology at The International School Nido de Aguilas in Santiago, Chile.</p>
<p>{BIO}</p><p>One of the most enjoyable routines in my role as a learning coach for technology is to talk to people about their ambitions for learning.</p>
<p>{PURPOSE}</p>
<p>{link('approach.html','How I approach a question')} · {link('learning.html','Professional learning')} · {link('index.html#contact','Send me a note')}</p>'''))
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
<h2>Examples</h2>
<p>{story(UDD)} at Universidad del Desarrollo started with a word sort. By the third version teachers could choose the words and categories.</p>
<p>For a {story(CIRCUIT,'physical computing workshop')}, we worked with the boards and sensors we already had in our drawers.</p>
<p>Lisa Rial and I co-presented {link(AMISA,'Bridging Minds and Machines')} at AMISA in Panama City. We looked at ways teachers could use AI to make resources and accommodations for their students.</p>
<p>More on {link('https://evanweinberg.com/coding_with_ai.html','building with educators')} and {link('https://evanweinberg.com/alongside.html','Alongside')}.</p>
<p>{link('index.html#contact','What are you working on?','go')}</p>'''))

def detail(p):
    k=p['id']
    media=[]
    for pic in p['media']:
        path='../assets/'+pic['file']
        alt=escape(pic['alt'])
        item=link(path,'View the repair (animated GIF)') if path.endswith('.gif') else f'<a href="{path}"><img loading="lazy" src="{path}" alt="{alt}"></a>'
        media.append(f'<figure>{item}<figcaption>{alt}</figcaption></figure>')
    body=p['body'].format(**{'media'+str(i):m for i,m in enumerate(media)})
    if k in LEADS:
        body=artifact(k)+body
    items=''.join(f'<li>{idea(key)}<p>{note}</p></li>' for key,note in p['ideas'].items())
    meta=' · '.join(x for x in (p['date'],p['status']) if x)
    trail=link('projects.html','All projects','eyebrow')+f'<p class="meta">{meta}</p>'
    body+=f'<h2>Ideas this connects to</h2><ul class="connections">{items}</ul><p>{link("ideas.html","All ideas")} · {link("projects.html","All projects")}</p>'
    page(k,p['title'],article(p['title'],body,trail))

def catalogue():
    groups={}
    for k,p in stories.items():
        match=' '.join([p['original'],p['label'],p['short'],p['credits'] or '',re.sub(r'<[^>]+>|\{media\d+\}', ' ', p['body'])])
        groups.setdefault(p['category'],[]).append(f'<li data-match="{escape(match)}" id="{k}">{story(k)}</li>')
    for cat,rows in resources.items():
        groups[cat]=[f'<li>{link(path,t)}</li>' for t,path in rows.items()]
    lists=''.join(f'<section class="collection"><h2>{escape(group)}</h2><ul>{"".join(items)}</ul></section>' for group,items in groups.items())
    page('projects','Project index',f'''<div class="listing"><h1>Project index</h1>
<p>{link('diagram.html','Full Venn diagram')} · {link(GALLERY,'Generative art gallery')} · {link(BLOG,'Blog archive')} · {link('explore.html','What I explore')}</p>
<label hidden id="filter">Find a project<input id="search" type="search" placeholder="Search by project, topic or collaborator"></label>
<p id="feedback" role="status"></p>{lists}</div>''')
    destinations={t:u for g in resources.values() for t,u in g.items()}
    destinations.update({'Generative art':GALLERY,'Building with educators':'https://evanweinberg.com/coding_with_ai.html'})
    def extra(cat):
        return [link(destinations[key],name) for name,key in MAP_LINKS.get(cat,[])]
    def zone(cat,left,top,heading=''):
        labels={MATH:'Math Pathways','do-you-know-blue':'Do You Know Blue?', 'a-qr-code-with-two-messages':'QR code design','what-i-havent-put-down-in-words':'AI automation'}
        chips=''.join(story(k,escape(labels.get(k,p['label']))) for k,p in stories.items() if p['category']==cat)
        chips+=''.join(extra(cat))
        return f'<div style="left:{left}%;top:{top}%"><strong>{heading}</strong>{chips}</div>'
    regions=[('AI & technology',50,17,'AI &amp; technology'),('Education',17,70,'Education'),
             ('Creativity, design, making',82,72,'Creativity,<br>design, making'),
             ('Where all three meet',50,58),('Education + making',50,76),
             ('Technology + making',68.2,40),('Education + technology',31.7,40.1)]
    plain=''.join(f'<h2>{escape(t)}</h2><ul>'+''.join(f'<li>{story(k)}</li>' for k,p in stories.items() if p['category']==t)+''.join('<li>'+a+'</li>' for a in extra(t))+'</ul>' for t,*_ in regions)
    page('diagram','Project diagram',f'''<section class="listing"><h1>Project diagram</h1>
<p>{link('#text','Browse by overlap in text')} · {link('projects.html','Search all projects')}</p>
<div class="map">{rings()}{''.join(zone(*args) for args in regions)}</div>
<div id="text">{plain}</div></section>''')

for key,render in zip(VERSIONS,[concrete,framework,connected]):
    folder=SITE/key
    folder.mkdir(exist_ok=True)
    aliases=''.join(f'<p class="alias" id="{k}">{story(k,cls="go")}</p>' for k in stories)
    page('index',TITLE,aliases+hero()+render()+explore(key)+contact())
    ideas_and_notes()
    catalogue()
    for p in stories.values():
        detail(p)

