"""Printable HTML resources shared by all three review versions."""
from content import VALUES, PRACTICES, QUESTIONS, CAPTURE, ANGLES, UDD, BEETS, BLOG, GALLERY

def table(caption, heads, rows):
    columns=''.join(f'<th role="columnheader" scope="col">{label}</th>' for label in heads)
    body=''
    for row in rows:
        assert len(row)==len(heads)
        cells=''.join(f'<td role="cell"><span aria-hidden="true">{label}</span>{text}</td>'
                      for label,text in zip(heads[1:],row[1:]))
        body+=f'<tr role="row"><th role="rowheader" scope="row">{row[0]}</th>{cells}</tr>'
    return f'<table class="worktable" role="table"><caption>{caption}</caption><thead role="rowgroup"><tr role="row">{columns}</tr></thead><tbody role="rowgroup">{body}</tbody></table>'

def cycle(full=False):
    cards=''
    for name,(question,note) in QUESTIONS.items():
        expl=f'<p>{note}</p>' if full else ''
        cards+=f'<li id="{name.lower()}"><h3 class="eyebrow">{name}</h3><p class="question">{question}</p>{expl}</li>'
    return f'''<div class="cycle">
<ul>{cards}</ul>
<p class="return"><span>New capability can change the purpose.</span></p></div>'''

# The examples are planning questions. The last column names evidence to look for.
SITUATIONS=[
 ('<a href="building-with-teachers.html">EAL workshop</a>',
  'Teachers want to build a resource for their English learners.',
  'A fixed word sort limits how students interact and which words teachers can use.',
  'Start with drag and drop. Add tapping, then let teachers choose words and categories.',
  'Does a teacher adapt the activity for another purpose?'),
 ('<a href="idea-friction.html">Extended Essay</a>',
  'Students want to explore possible topics before committing to a direction.',
  'An early AI response may narrow a student’s thinking.',
  'Start with closed laptops and paper topic maps. Invite AI into the conversation later.',
  'Which leads on the map can students explain? Why are they worth pursuing?'),
 ('<a href="idea-decisions.html">Universal Design for Learning (UDL)</a>',
  'Students are working toward a specific learning goal.',
  'Students repeatedly stop at the same point and wait for a teacher.',
  'Make a model, another representation, a self-check, or a hint available before intervening.',
  'Can students identify where they’re stuck and choose a useful next step?')
]

def approach():
    examples=table('Three situations to think through',
        ['Situation','Purpose','Friction','Design','What to look for'],SITUATIONS)
    return f'''<article class="resource">
<a class="eyebrow" href="toolkit.html">Framework toolkit</a>
<h1>Designing for Capability</h1>
<p class="intro">I can start with any of these questions. Once I discover I can do something, what I want to do often changes.</p>
<h2 class="sr">Four questions</h2>
{cycle(True)}
{examples}
<section class="resource-section">
<h2>What changed for the person?</h2>
<div class="split">
<div><p>A working app, a smoother lesson, or a finished artifact may be useful. What evidence do I have of what someone now understands or can do independently?</p>
<p>At Universidad del Desarrollo, teachers had time to try their own ideas. I’d be interested in what they chose to build or adapt the next time they needed a resource.</p>
<a class="go" href="toolkit.html#word-sort">Three versions of the word sort</a></div>
<div><p class="eyebrow">What I’m working toward</p>
<p class="intro">To help people become more capable of pursuing their own ideas, and to challenge the conditions that prevent them from doing so.</p>
<a class="go" href="ideas.html">Four core values</a></div></div></section>
{observation()}
</article>'''

def observation():
    prompts=''.join(f'<li><b>{name}</b><p>{q}</p></li>' for name,q in CAPTURE.items() if name!='Possible writing angle')
    return f'''<section class="resource-section" id="observation"><h2>Try it with something you noticed</h2>
<ul class="prompts">{prompts}</ul></section>'''

def word_sort():
    versions=[
        ('A word sort','I started with a parts-of-speech activity. A student could drag a word into a group.',
         '<div class="tiles"><b>river</b><b>jump</b><b>kite</b></div><div class="drop">↙</div><div class="bins"><span>Noun</span><span>Verb</span></div>',
         'word_sort_initial.html'),
        ('Tap as well as drag','Could a student select a word and tap where it belonged?',
         '<div class="tiles"><b class="chosen">jump</b></div><div class="drop">↘</div><div class="bins"><span>Noun</span><span class="chosen">Verb</span></div>',
         'word_sort_fix.html'),
        ('Choose the content','Teachers could decide which words to use and how they wanted students to group them.',
         '<div class="custom-sort">Words<b>triangle, square, rhombus</b>Categories<b>Three sides, four sides</b></div>',
         'word_sort_part3.html')]
    return '<div class="sequence">'+''.join(f'''<article>
<div class="sort" aria-hidden="true">{art}</div>
<h3><a href="https://evanweinberg.com/udd-eal/{path}">{title}</a></h3><p>{copy}</p>
</article>''' for title,copy,art,path in versions)+'</div>'

def choice():
    return table('Decisions that might transfer',['Decision','Teacher directs','Support for choice','Learner decides'],[
        ('Getting unstuck','Give the next instruction.','Offer a model, a diagnostic question, or another strategy.','Identify the difficulty and choose a next step.'),
        ('Selecting an approach','Specify a method.','Clarify the goal and provide meaningful options.','Choose a method and explain why it fits.'),
        ('Checking understanding','Tell a student whether they’re ready.','Provide criteria, feedback, or a self-check.','Use evidence to decide what to try or revise next.')])

def friction():
    contrast=table('One situation, two learning goals',['If the goal is…','What would we do about the code?'],[
        ('Understanding how a program works','Writing, testing, and explaining the code may be part of what I want students to learn.'),
        ('Exploring an idea for a classroom tool','AI-assisted coding may help a teacher get to the design and testing questions sooner.')])
    return f'''<div class="split contrast">
<div><h3>Difficulty to preserve or support</h3><p>Does wrestling with this difficulty develop the capability we’re trying to develop?</p><p>Explaining a relationship, evaluating evidence, generating a question, or revising an argument.</p></div>
<div><h3>Barriers to investigate</h3><p>Does this difficulty prevent someone from getting to the work that matters?</p><p>An inaccessible representation, a software constraint, or a technical barrier unrelated to the goal.</p></div>
</div>{contrast}'''

def ways_ai():
    modes=[('Answers','A response to a particular request, such as a formula, an explanation, or a translation.'),
           ('Workflows','A sequence I can repeat when the next set of documents arrives.'),
           ('Tools','A reusable application for a particular need, such as <a href="https://evanweinberg.com/coding_with_ai/privacy_grouper/">grouping students</a>.'),
           ('Agents','A system that draws on the context, decisions, and priorities a team has put into words.')]
    return '<div class="modes">'+''.join(f'<div><h3>{h}</h3><p>{s}</p></div>' for h,s in modes)+'</div>'

def beets():
    stages=[('Notice','I kept forgetting I had eaten beets. Could a reminder prevent the unnecessary worry?'),
            ('Try','I built an iOS app with a one-tap reminder and a way to adjust when it would notify me.'),
            ('Discover','Years after teaching iOS development, I’d published my first iOS app.')]
    return '<div class="sequence steps">'+''.join(f'<div><h3>{t}</h3><p>{s}</p></div>' for t,s in stages)+'</div>'

TOOLS={
    'word-sort':('What changed between prototypes?', 'What did each version tell us about the problem, the people using the tool, and what we valued?', UDD,'The EAL workshop at Universidad del Desarrollo'),
    'difficulty':('Which difficulty is worth preserving?', 'Think of a task that’s giving someone trouble. What do you want them to understand?', 'live-translation','A language barrier during a presentation'),
    'deciding':('Who makes the next decision?', 'The teacher remains responsible for the learning goal, necessary instruction, access, safety, and assessment requirements.', 'whats-next','Asking students what’s next'),
    'ai':('Choosing how to use AI', 'What could AI make possible that was previously difficult? What do I need to think through, understand, decide, or verify myself?', 'what-i-havent-put-down-in-words','What I haven’t put down in words'),
    'beets':('Following a silly idea', 'What did I learn about what interests me? What might I try next?', BEETS,'Remember You Ate Beets')
}

def toolkit():
    makers={'word-sort':word_sort,'difficulty':friction,'deciding':choice,'ai':ways_ai,'beets':beets}
    links=''.join(f'<a href="#{key}">{title}</a>' for key,(title,*_) in TOOLS.items())
    sections=''
    for key,(title,q,slug,caption) in TOOLS.items():
        sections+=f'''<section class="resource-section" id="{key}"><h2>{title}</h2>
<p class="intro">{q}</p>{makers[key]()}
<div class="tool-links"><a class="go" href="{slug}.html">{caption}</a><a href="#resources">Back to toolkit ↑</a></div></section>'''
    return f'''<article class="resource" id="resources">
<h1>Framework toolkit</h1>
<div class="tool-start split"><div>
<p class="intro">Bring a question your team is working on, a lesson you’re planning, or something you noticed a learner doing.</p>
<a class="primary" href="approach.html">Designing for Capability →</a>
<p><a href="approach.html#observation">Questions for your next observation</a></p></div>
<div class="routes"><a href="ideas.html">Four core values and eight big ideas</a>{links}</div></div>
{sections}
<div class="tool-links"><a class="go" href="learning.html">Workshops and professional learning</a><a href="explore.html">How I develop an idea for writing</a></div></article>'''


def writing():
    branches=[
        ('Learning','How people develop knowledge, judgment, and independence.',
         ['Practice and useful difficulty','Teaching and independent decisions','Assessment and evidence of learning','Learning as an adult']),
        ('Making','What happens when we act on curiosity and try an idea.',
         ['Curiosity and open-ended projects','Prototypes as a way of thinking','Tools for creating other things','Creative practice, code, and physical making']),
        ('Technology','How tools change what people and teams can do.',
         ['AI and human capability','Making and adapting tools','Digital literacy, privacy, and judgment','Changing how teams work'])]
    tree=''.join(f'<section><h2>{t}</h2><p>{d}</p><ul>'+''.join(f'<li>{b}</li>' for b in bs)+'</ul></section>' for t,d,bs in branches)
    seeds=['Starting Extended Essay topic generation with closed laptops.',
           'A student can manipulate a simulation without understanding the relationship.',
           'Technical barriers may prevent a teacher from even testing a classroom tool.',
           'What changes when teachers can decide which difficulties learners need to face?',
           'Choose a learning goal and sort the difficulties that help or obstruct it.',
           'Compare difficulties to preserve with barriers worth designing away.',
           'Making an activity easier doesn’t necessarily make it more valuable for learning.']
    angles=table('Seven ways to explore one idea',['Angle','Writing question',VALUES['friction'][0]],
                 [(k,q,s) for (k,q),s in zip(ANGLES.items(),seeds)])
    return f'''<article class="resource"><p class="eyebrow">Writing</p><h1>What I explore</h1>
<p class="intro">Education is my primary source of experience. A classroom, a workshop, or a personal project can give me something to write about that also matters outside school.</p>
<div class="tree"><strong>What I notice and learn</strong><div>{tree}</div></div>
{angles}
<details><summary>Questions I use to capture an observation</summary>
<dl>{''.join(f'<dt><b>{n}</b></dt><dd>{q}</dd>' for n,q in CAPTURE.items())}</dl></details>
<div class="tool-links"><a href="{BLOG}2019/01/29/the-two-clocks/">The Two Clocks</a><a href="{BLOG}">Blog archive</a><a href="{GALLERY}">Generative art</a></div></article>'''

