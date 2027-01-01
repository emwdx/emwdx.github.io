"""Shared copy. Story references are stable IDs in stories.json."""
UDD = 'building-with-teachers'
MATH = 'math-pathways'
UNIT = 'from-working-documents-to-curriculum'
LEADS = (UDD,MATH,UNIT)
CIRCUIT = 'connect-it-change-it-rebuild-it'
BALL = 'a-tennis-ball-and-a-basketball'
BEETS = 'nessotimer-and-remember-you-ate-beets'
# Each value has a public title, an invitation to reflect, and a link to a workshop resource.
VALUES = {
    'build': ('Build things to figure out what you think and value.',
              'Making a first version helps you see what matters to you and gives others something concrete to question.',
              'What could we make to advance this conversation?', 'design', 'word-sort'),
    'friction': ('Not all friction is worth removing.',
                 'Which difficulties develop understanding? Which ones keep someone from getting started?',
                 'Which difficulty is part of the work?', 'friction', 'difficulty'),
    'decisions': ('Which decisions am I making that students could learn to make?',
                  'A student who can follow directions may still need to learn to decide how to move forward.',
                  'Who is making the decision right now?', 'capability', 'deciding'),
    'curiosity': ('Take your own silly ideas seriously.',
                  'Give yourself time to think through your playful, creative, or seemingly pointless ideas and see what comes from exploring them.',
                  'What am I curious enough to try for myself?', 'purpose', 'beets')
}
PRACTICES = {
    'teachers': ('build', 'Build what teachers need.',
        'How often do we know exactly what we want before we start? “I can’t use this with my class because…” is one of the most useful things a teacher can tell me about a first version. There’s often a lot of expertise in what comes after “because.”'),
    'ai': ('friction', "Don't use AI for what you already do well.",
        'I say this to start a conversation. What could I do with AI that was previously out of reach? What do I notice when I do the work myself that I might miss if I handed it off?'),
    'timing': ('friction', 'Teach people when they need to know something.',
        'There are things you need to know before you connect a board. There are others that make a lot more sense once you’ve tried to get an LED to blink and nothing happens.'),
    'next': ('decisions', "Ask students what's next.",
        'What would you try next? How would you know if it worked? I’d like students to have opportunities to answer those questions while there’s still time to do something about it. We still have to follow through on questions of academic integrity.')
}
QUESTIONS = {
    'Purpose': ('What is someone trying to do, understand, or explore?',
        'Look for the person’s own need or curiosity. It may differ from the task they’ve been assigned.'),
    'Friction': ("What's getting in the way? Which difficulties are worth preserving?",
        'If I remove this difficulty, what will the person get to work on? What will they miss the chance to figure out?'),
    'Design': ('What could we introduce, change, or build?',
        'A question, a model, a constraint, some code, a prototype, or a chance to try. Sometimes I need to do less.'),
    'Capability': ('What can this person now do, understand, or decide for themselves?',
        'Look for evidence of learning or independence. What would this person try now that they might not have tried before?')
}
INTRO = 'I work with educators to explore ideas about learning and build things we can try together.'
BIO = 'I’ve taught math, physics, engineering, robotics, computer science, and interdisciplinary courses since 2003. In my work as a learning coach for technology, I bring that experience together with design thinking, making, and AI.'
PURPOSE = 'I want to help people become more capable of pursuing their own ideas. I’m interested in what happens when they discover they can do something they previously thought was beyond their capabilities.'
INVITE = 'There are questions about learning, curriculum, and the way we work as educators that we rarely have enough time to explore together. I like designing experiences that give teams some of that time.'
MORE = 'Sometimes it helps to make a first version of what we’re talking about: an activity on paper, a visualization, or a tool we can use. We may be able to have a conversation we couldn’t have had before. If we can get to that conversation sooner, we have more time to explore what really matters.'
FOCUS = {
 'Build what teachers need.':'Bring an actual classroom need and develop and try a resource or tool, with help along the way.',
 'Design learning experiences.':'Think through what students need to learn and design opportunities for them to make more of their own decisions.',
 'Explore technology and AI.':'Work through what these tools make possible, the trade-offs involved, and when we might choose to do something without them.'
}
GALLERY = 'https://evanweinberg.com/generative_art.html'
BLOG = 'https://evanweinberg.com/blog_archive/'
LINKEDIN = 'https://www.linkedin.com/in/evan-weinberg-b89a858/'
AMISA = 'https://www.nido.cl/community/nido-news/post/~board/schoolwide/post/nidos-faculty-to-present-at-amisa-educators-conference-in-panama-city'


# Additional routes in the original diagram, alongside the complete stories.
MAP_LINKS = {
 'Education': [('Math review','Daily Math Review'),('Partner discussions','Turn and Talk'),('Teaching practice','Classroom teaching')],
 'Education + making':[('Student games','The F.Y.S. Arcade'),('Student films','Nido Docathon 2026')],
 'Creativity, design, and making':[('Generative art','Generative art'),('Storyboarding','Storyboard Studio'),('Line drawing','Black Line Converter')],
 'AI & technology':[('Topic-based grouping','Privacy-First Student Grouper'),('Message encryption','Sealed Note'),('AI-assisted coding','Building with educators')],
 'Education + technology':[('Student work','Understory')]
}

ANGLES = {
    "Experience": "What happened, what did I do, and what did I notice?",
    "Observation": "What pattern or contradiction am I beginning to see?",
    "Problem": "What is getting in the way, and for whom?",
    "Importance": "Why does this matter beyond this particular situation?",
    "How-to": "What could someone try, and what would they need to know?",
    "List": "What related examples, distinctions, or questions help make the idea clearer?",
    "Challenge": "Which assumption or conventional practice deserves scrutiny?"
}

CAPTURE = {
    "What I noticed": "What actually happened? What specifically caught my attention?",
    "Purpose": "What was the person or team trying to do?",
    "Friction": "What was making that difficult? Was the difficulty useful?",
    "Design": "What did I try, or what could be introduced, removed, or changed?",
    "Capability": "What became possible? What evidence do I have? What’s still uncertain?",
    "Connection": "Which value or big idea does this illustrate, complicate, or challenge?",
    "Possible writing angle": "Is this an experience, observation, problem, argument, practical suggestion, or something else?"
}

# C keeps the examples one level deeper, on the individual idea pages.
IDEA_INTROS = {
    'build': (
        'How often do we know exactly what we want before we start? For me, building a prototype is part of discovering the idea and figuring out what matters to me. A first version gives the people who live with the problem something to question, try, and change with me.'),
    'friction': (
        'Some difficulty is essential to understanding. Other difficulty prevents us from getting to the interesting part. If I make something easier, what will someone be able to do that they couldn’t do before? What will they miss the chance to figure out?'),
    'decisions': (
        'A student who can follow directions may still need to learn to decide how to move forward. “What would you try next? How would you know if it worked?” I’d like students to have opportunities to answer those questions while there’s still time to do something about it.'),
    'curiosity': (
        'Some of my favorite projects started with a question that struck me as silly. Ideas need not be useful, profitable, or intended for an audience to be worth exploring. Give yourself time to follow one of your own just to see where it goes.')
}
EXPERTISE = 'Expertise becomes more valuable when we can articulate it. This matters in coaching, collaborative design, and working with AI.'

# Version C features can be reordered or replaced independently of the values.
# Each entry takes a story ID and an optional heading. Stories need no value tags.
PORTFOLIO_FEATURES = [
    (UDD, 'What did teachers want their English learners to be able to do?'),
    (MATH, 'Which paths do students take through our math program?'),
    (UNIT, 'Could we start talking about a unit before we finish documenting it?'),
]

# C's homepage picks and cross-links are independent of the framework notes.
AI_ESSAY = 'what-i-havent-put-down-in-words'
BEETS_C = 'remember-you-ate-beets'
PORTFOLIO_FEATURES = [
    (UDD, 'What did teachers want their English learners to be able to do?', 'build', UDD),
    (BALL, 'What happens when you drop a tennis ball on top of a basketball?', 'friction', BALL),
    (UNIT, 'Could we start talking about a unit before we finish documenting it?', 'expertise', UNIT),
    (BEETS_C, 'What comes from taking a silly idea all the way to a finished product?', 'curiosity', 'ate-beets'),
]
PORTFOLIO_LEARNING = {
    'aideated': 'A two-day AI design workshop with educators at Nido.',
    MATH: 'Bringing data from separate school systems together to talk about the paths students take.',
    CIRCUIT: 'A self-guided workshop using the sensors and boards already in our maker space.',
}
VALUE_ANCHORS = {'build':'build','friction':'friction','decisions':'decisions','curiosity':'silly-ideas','expertise':'expertise'}
VALUE_EXAMPLES = {
    'build': (UDD,'changemaker-studio'),
    'friction': (BALL,MATH),
    'decisions': ('whats-next','changemaker-studio'),
    'curiosity': (BEETS_C,'a-qr-code-with-two-messages')
}
PORTFOLIO_VALUES = {
    **dict.fromkeys((UDD,'changemaker-studio','collabor8','aideated','build-it-or-buy-it','cinderella-clock','learning-dispositions','do-you-know-blue'),'build'),
    **dict.fromkeys((BALL,MATH,CIRCUIT,'moat-editor','curriculum-nacional','live-translation'),'friction'),
    **dict.fromkeys(('whats-next','grade-9-and-ai'),'decisions'),
    **dict.fromkeys((BEETS_C,'nessotimer','a-qr-code-with-two-messages','from-code-to-pen','bobs-shop-of-pointless-repairs'),'curiosity'),
    UNIT:'expertise'
}
PORTFOLIO_RELATED = {
    'systems':(AI_ESSAY,), AI_ESSAY:('systems',UNIT), UNIT:(AI_ESSAY,'systems'),
    'changemaker-studio':(UDD,'whats-next')
}
PORTFOLIO_REDIRECTS = {BEETS:BEETS_C, 'currículum-nacional':'curriculum-nacional'}
HOME_LENS = {
    'Purpose': QUESTIONS['Purpose'][0],
    'Friction': 'Which difficulties develop understanding, and which just get in the way?',
    'Design': 'What small version could we try with a question, a prototype, a constraint, or a tool?',
    'Capability': 'What can the person now do, understand, or decide for themselves?'
}
OVERLAP_NOTES = {
    'Education + technology': 'Choose tools in relation to what learners need to understand, including when to leave the tools aside.',
    'Technology + making': 'Prototype tools and explore ideas that were previously difficult to pursue.',
    'Education + making': 'Create experiences in which people try something, inspect evidence, and revise their thinking.',
    'Where all three meet': 'Design experiences and tools with people that expand what they can do, understand, or decide.'
}
INDEX_DESCRIPTIONS = {
    UDD:'English language teachers built activities around what they wanted students to be able to do.',
    BALL:'A three-lesson IB Physics sequence on momentum and energy with Maxwell Phillips.',
    UNIT:'A unit one-pager gave middle school math teachers a starting point for talking about what they teach.',
    BEETS_C:'A one-tap reminder about eating beets became my first published iOS app.',
    MATH:'A visualization of how students move through the math program.',
    CIRCUIT:'A workshop built around the sensors and microcontrollers we already had.',
    'aideated':'A two-day workshop where educators explored what they could design with AI.',
    'systems':'What happens when people rely on individual memory and workarounds in place of a shared system?',
}
EXTERNAL_DESCRIPTIONS = {
    'Classroom teaching':'An overview of what I teach and where I’ve taught.',
    'First Year Seminar':'Course materials for First Year Seminar.',
    'Sustainable Design course navigator':'A way to browse the Sustainable Design course.',
    'FYS Habit Apps Gallery':'Apps ninth graders designed after interviewing classmates about habits.',
    'The F.Y.S. Arcade':'Games from First Year Seminar.',
    'Nido Docathon 2026':'Films from the 2026 Nido Docathon.',
    'Changemakers Perspectives on Products, 2025':'Changemakers course work on perspectives on products.',
    'Can You Make It Work?':'A physics provocation.',
    'Chaos Sketch':'Teams draw to prompts on random timers.',
    'Daily Math Review':'A tool for spaced math review.',
    'Assert Yourself':'A live audio tool.',
    'Privacy-First Student Grouper':'A tool for grouping students.',
    'Understory':'A tool for documenting student work.',
    'Rob Stauffer’s Ready Group Go':'A collection of classroom tools.',
    'Turn and Talk':'A tool for setting up partner discussions.',
    'Ten as a Unit':'A Universal Design for Learning planning guide.',
    'Changemakers Presentation Rubric':'A rubric for Changemakers final presentations.',
    'FYS PSA Gradebook':'A grading tool for First Year Seminar public service announcements.',
    'Lemonade Stand Simulator · English':'An English-language lemonade stand simulation.',
    'Lemonade Stand Simulator · Spanish':'A Spanish-language lemonade stand simulation.',
    'SWOT Boards':'Boards for organizing a SWOT analysis.',
    'Minimal Pairs Listening Lab':'Listening practice for distinguishing similar English sounds.',
    'Nido Hackathon 2026':'The event site for the 2026 Nido Hackathon.',
    'Kermess Menus':'Menus for the Kermess school event.',
    'Black Line Converter':'A tool for converting images into line drawings.',
    'Storyboard Studio':'A tool for planning a story in frames.',
    'Mothership character terminal':'A character creation tool for the Mothership role-playing game.',
    'Sealed Note':'A tool for encrypting a message.',
    'Secure File Shuffler':'A tool for shuffling files.'
}
