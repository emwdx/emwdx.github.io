"""Shared copy. Story references are stable IDs in stories.json."""
UDD = 'building-with-teachers'
MATH = 'math-pathways'
UNIT = 'from-working-documents-to-curriculum'
LEADS = (UDD,MATH,UNIT)
CIRCUIT = 'connect-it-change-it-rebuild-it'
BALL = 'a-tennis-ball-and-a-basketball'
BEETS = 'nessotimer-and-remember-you-ate-beets'
IDEAS = {
 'build': (
  'Build things to figure out what you think.',
  'A first version gives other people something to question, try and change with you.',
  'Build what teachers need.',
  'How often do we know exactly what we want before we start? “I can’t use this with my class because…” is one of the most useful things a teacher can tell me about a first version. There’s often a lot of expertise in what comes after “because.”',
  'design',[UDD,MATH,UNIT]),
 'friction': (
  'Not all friction is worth removing.',
  'Some difficulty is essential to understanding. Other difficulty prevents us from getting to the interesting part.',
  'Don’t use AI for what you already do well.',
  'I say this to start a conversation. What part of the work would I miss doing? What do I notice when I do it myself that I might miss if I handed it off?</p><h2>Teach people when they need to know something.</h2><p>There are things you need to know before you connect a board. There are others that make a lot more sense once you’ve tried to get an LED to blink and nothing happens.',
  'friction',[CIRCUIT,'live-translation','aideated']),
 'decisions': (
  'Which decisions am I making that students could learn to make?',
  'A student who can follow directions may still need to learn to decide how to move forward.',
  'Ask students what’s next.',
  'What would you try next? How would you know if it worked? I’d like students to have opportunities to answer those questions while there’s still time to do something about it. We still have to follow through on questions of academic integrity.',
  'capability',['whats-next',BALL,CIRCUIT]),
 'curiosity': (
  'Take your silly ideas seriously.',
  'Making something out of curiosity can reveal new interests even when the thing itself has no wider purpose.',
  'My favorite things to build are tools for creating things.',
  'Building them tends to give me ideas for things I hadn’t considered making before. Not every idea needs to become a project, but there’s value in following some of them far enough to see where they go.',
  'purpose',[BEETS,'a-qr-code-with-two-messages','from-code-to-pen'])
}
QUESTIONS = {
 'Purpose':('What is someone trying to do, understand or explore?', 'Sometimes the thing someone asks me to build is one possible answer. What were they hoping to do with it?'),
 'Friction':('What’s getting in the way? Which difficulties are worth preserving?', 'If I remove this difficulty, what will the person get to work on? What will they miss the chance to figure out?'),
 'Design':('What could we introduce, change or build?', 'It might be a question, a constraint, a different way of representing something or a piece of code. Sometimes I need to do less.'),
 'Capability':('What can this person now do, understand or decide for themselves?', 'A finished project tells me very little on its own. What would this person try now that they might not have tried before?')
}
INTRO = 'I work with educators to explore ideas about learning and build things we can try together.'
BIO = 'I’ve taught math, physics, engineering, robotics, computer science and interdisciplinary courses since 2003. In my work as a learning coach for technology, I bring that experience together with design thinking, making and AI.'
PURPOSE = 'I want to help people become more capable of pursuing their own ideas. I’m interested in what happens when they discover they can do something they previously thought was beyond their capabilities.'
INVITE = 'There are questions about learning, curriculum and the way we work as educators that we rarely have enough time to explore together. I like designing experiences that give teams some of that time.'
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
 'Creativity, design, making':[('Generative art','Generative art'),('Storyboarding','Storyboard Studio'),('Line drawing','Black Line Converter')],
 'AI & technology':[('Topic-based grouping','Privacy-First Student Grouper'),('Message encryption','Sealed Note'),('AI-assisted coding','Building with educators')],
 'Education + technology':[('Student work','Understory')]
}

ANGLES = {
    "Experience": "What happened, what did I do, and what did I notice?",
    "Observation": "What pattern or contradiction am I beginning to see?",
    "Problem": "What is getting in the way, and for whom?",
    "Importance": "Why does this matter beyond this particular situation?",
    "How-to": "What could someone try, and what would they need to know?",
    "List": "What related examples, distinctions or questions help make the idea clearer?",
    "Challenge": "Which assumption or conventional practice deserves scrutiny?"
}

CAPTURE = {
    "What I noticed": "What actually happened? What specifically caught my attention?",
    "Purpose": "What was the person or team trying to do?",
    "Friction": "What was making that difficult? Was the difficulty useful?",
    "Design": "What did I try, or what could be introduced, removed or changed?",
    "Capability": "What became possible? What can I actually say about the result, and what remains uncertain?",
    "Connection": "Which of the big ideas does this illustrate or challenge?",
    "Possible writing angle": "Is this an experience, observation, problem, argument, practical suggestion or something else?"
}
