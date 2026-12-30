# Evan Weinberg’s 2026 portfolio

One of the most enjoyable routines in my role as a learning coach for technology is to talk to people about their ambitions for learning.

When you get someone to sincerely go down this path, they get that spark that drives educators to do this work in spite of all of the challenges.

We get caught up in “How are we going to assess this?” and “What’s the guaranteed curriculum?” and “What are we going to take away if we’re adding this?”

These questions matter. Sometimes it helps to build a prototype of what we’ve been talking about.

Sometimes that’s a futures protocol. Sometimes it’s using AI to code the actual tool students would be using to make the changes they want. Either way, we leapfrog the “What does this look like?” phase and land in “How might we pull this off?”

**Give space to the more ambitious version of your ideas. Let technology earn its place.**

## Featured

| Where to start | What I’ve been working on |
| --- | --- |
| [Where all three meet](#where-all-three-meet) | [Curriculoctopus and the curriculum engine](#from-working-documents-to-curriculum) · [Changemaker Studio](#changemaker-studio) · [Building with teachers](#building-with-teachers) |
| [Education](#education) | [What’s next?](#whats-next) · [Grade 9 and AI](#grade-9-and-ai) |
| [Education + making](#education--making) | [A tennis ball and a basketball](#a-tennis-ball-and-a-basketball) · [Connect It. Change It. Rebuild It.](#connect-it-change-it-rebuild-it) |
| [Creative making](#creative-making) | [A QR code with two messages](#a-qr-code-with-two-messages) · [From code to pen](#from-code-to-pen) |
| [Technology + making](#technology--making) | [Cinderella Clock](#cinderella-clock) · [Bob’s Shop of Pointless Repairs](#bobs-shop-of-pointless-repairs) · [Moat Editor](#moat-editor) |
| [AI & technology](#ai--technology) | [What I haven’t put down in words](#what-i-havent-put-down-in-words) · [Build it or buy it?](#build-it-or-buy-it) |
| [Education + technology](#education--technology) | [Math Pathways](#math-pathways) · [Learning dispositions](#learning-dispositions) · [Currículum Nacional](#currículum-nacional) |

[More projects](#more-projects) · [Work with me](#work-with-me)

## Where all three meet

### From working documents to curriculum

Teachers leaving a school have all kinds of things to do at the end of the year. One of the items usually involves some variation on “Be sure to update your curriculum map.”

I’m certain that most teachers, me included, hate using centralized websites or Google Docs for documenting curriculum. The process isn’t fun, the resources often aren’t used, and completing them definitely takes more time than teachers have to spare at any time of the year, let alone in the final days.

How do we build useful curriculum documents from the working documents a teacher or a team creates during the year?

Let Cowork or Codex take a curated set of files and build a site that reflects your courses as they actually run. [See what agents built to document our robotics course at The International School Nido de Aguilas.](https://eweinberg-nido.github.io/robotics-course/)

One weekend I decided to see whether something useful could come from a Google Slides deck exported as plain text and fed to a local model (Gemma‑4‑12B) on a Mac mini. I used Gemini to build a script that reads the file in chunks and builds a connected wiki, bit by bit. I wanted to see if it could also piece together a coherent scope and sequence, pacing, and assessments. Could it infer the small pedagogical choices embedded in the slides?

Running locally gave me control, privacy, and visibility into the process. The logs tell you how the sausage is made. In around two hours, it mapped the unit’s knowledge, linked documents, and produced a detailed pacing guide.

**[Curriculoctopus](https://devpost.com/software/curriculoctopus)** and the **curriculum engine** are two parts of this same problem. I built Curriculoctopus for OpenAI Build Week. It looks at a teacher’s materials from nine perspectives and drafts notes the teacher can review and edit.

With the curriculum engine, a team can trace each part of a unit plan back to the materials it came from, see what’s missing, and review it field by field. The prototypes produce unit overviews and Understanding by Design planners.

Tell teachers that agents are documenting curriculum for them and you’ll get the biggest cheer of the year.

### Changemaker Studio

We needed a tool to help students manage independent projects in the final eight weeks of our [Changemakers course](https://eweinberg-nido.github.io/changemakers-course/).

We’d used Trello, Google Slides, Schoology, and an interactive version of Alex Budak’s Changemakers canvas in previous years, but each had limitations. Our team mapped an ideal platform with task cards, a clear pathway through the design thinking process, and simple ways to assess and track progress for students who could be anywhere in it.

All teachers needed to be able to build the pathway and add or edit cards.

![Building a pathway and choosing which tasks unlock the next card](cm-studio-1.jpeg)

We can add cards mid-project and have them appear for every student. We always add supports along the way and don’t know in advance what each group will need, so every group gets an updated pathway in real time.

Students view one task at a time to reduce visual overload. Completing a card unlocks what comes next.

AI feedback on individual cards helped students learn how to improve their responses. Some overused it or used it in ways we didn’t intend, but we managed it, as always, through conversation on an individual basis.

[One group’s progress](cm-studio-2.jpeg) · [A student task card](cm-studio-3.jpeg) · [AI feedback on a card](cm-studio-4.jpeg)

The [class-wide view](cm-studio-5.jpeg) let us review a full class at once. Who was making progress? Who added superficial text and clicked “complete,” and who put in the time to develop strong responses? This was the hardest feature to get right, and we didn’t get it in the end. We needed clear red, yellow, and green guidelines and kept revising them as students progressed in their work.

This is the most complex project I’ve built with AI. Testing with 120 simultaneous users and hearing brutally honest feedback from students is not for the faint of heart.

But building a platform from scratch to meet our needs made it possible to do the work we wanted as a team.

The bigger challenge was having limited time to decide exactly what we wanted to build. But this has always been the hardest part.

### Collabor8

[Collabor8](https://github.com/emwdx/collabor8) started with peer feedback and group management for student projects. Then we needed a ticketing system at Universidad del Desarrollo.

When you need to let 140 students sign up for fourteen workshops across two blocks, with a maximum of twenty students in each one… it’s vibe coding to the rescue.

When our team realized we needed attendance rosters for each room, the ability to double-check student selections, and to move students around, we added that in, too.

The first group of students that tried the site couldn’t sign up for more than one workshop at a time. Other students did not get their top choice because spots filled up. And I learned a lot more about the different ways lots of database requests in a short time can lead to issues. A big thank you to Universidad del Desarrollo for making this happen.

If we schedule time for the conversations on what we could build, we don’t need someone to offer us a product from outside. We can create it together.

### Building with teachers

I always enjoy my time working with the team at Universidad del Desarrollo, and my workshop with English as an Additional Language teachers was no exception.

From a teacher in a bilingual third grade classroom to another supporting pilots in the Chilean Air Force, this was an impressive group.

My favorite part of running workshops like this is how quickly educators can make the jump from just using the various AI services as chatbots to building tools and resources that can make a difference to students in classrooms.

It goes nowhere without a committed and caring teacher thinking first about the opportunities they want to offer their students, and then taking the time to learn to build with AI tools.

One of my workshop demos started as a [parts of speech word sort](https://evanweinberg.com/udd-eal/word_sort_initial.html). [The next version](https://evanweinberg.com/udd-eal/word_sort_fix.html) let students tap as well as drag. By [the third version](https://evanweinberg.com/udd-eal/word_sort_part3.html), teachers could sort whatever words or concepts they wanted into categories of their own.

See what the participants built in the [UDD EAL workshop](https://evanweinberg.com/udd-eal/) and the [EdEm workshop](https://evanweinberg.com/edem-udd/). Here’s the [toolkit](https://evanweinberg.com/go-udd/).

Rob Stauffer and I do this together in *Stop Talking and Build It*. Watch [Planning for Pairs](https://www.youtube.com/watch?v=69evrh49JIQ) or [Tweaking Turn and Talk](https://www.youtube.com/watch?v=1FDxRyWsCEs).

### AIdeatED

The best way to figure out what we’re going to do about AI in education is to get everyone in a room and build the next steps, together.

That’s exactly what we did at the two-day [AIdeatED workshop](https://hackathon.nido.cl/aideated/) at Nido.

Around twenty educators came together to discuss the dilemmas around AI, identify problems they faced in their work, and then use a range of AI platforms and tools to build their solutions. This included support for IB Art students generating project ideas, a task management tool for a student with ADHD, and a curriculum-mapping tool for a K-12 program.

We had students present their own AI-powered hackathon and Changemakers projects. These students then eloquently fielded a range of questions about AI and their schoolwork.

Some great feedback came from an admitted AI skeptic who appreciated how we addressed the dilemmas and challenges at the start. Addressing them up front made it possible to then think about using AI to solve problems.

It was an honor to work with Patricia Podorsek and David Gran in building this from a spark of an idea to the event. I appreciated Dr. Sabba Quidwai pushing our planning and thinking to make the most of our limited time together.

Let’s do it again soon!

## Education

### What’s next?

A student turns something in, and the teacher suspects that AI was involved. The question we usually ask is “Did you do this?”

What if, instead, we asked the student, “What’s next?”

You’ve produced this thing, using whatever tools and whatever thinking went into it. Given the learning outcomes and the expectations of this course, what is your next step?

Maybe it’s closing the laptop, pulling out a notebook, and making a mind map of where these ideas might go. Maybe it’s having a conversation with another student. Maybe it’s applying what’s been produced to a real, meaningful context within the course. What would it take to make these ideas your own?

I’m not suggesting that we automatically accept whatever a student submits as evidence of their learning.

And if these next steps are valuable learning experiences for students we suspect of using AI, why wouldn’t we design them into our assessments for all students?

The activities we design and the evidence we collect say quite a bit about what we actually value in our courses.

### Grade 9 and AI

Together with the high school counseling team at Nido, I spent time with the entire grade nine class talking about digital safety and their relationship with AI.

At the end, we collected their thoughts on two questions.

> What excites you about learning with AI?
>
> What concerns you about learning with AI?

![Two stacks of student responses, excitement on the left and concerns on the right](g9-ai.jpeg)

The concerns on the right slightly outnumbered the excitement on the left. Our students are wrestling with all of the issues we want them to be considering.

If you haven’t already, talk to your students about this early in the year. Partner with them and be honest with them about why this is a challenge. Don’t claim to know everything or know where this is going. This is a space where they need us more than ever.

### Systems

I have a thing for Gordon Ramsay’s *Kitchen Nightmares*, and I’ve never really been able to explain why. Then I figured it out.

Systems.

The reason many of the restaurants he profiles are failing is that they don’t have systems in place to manage the complexity of running a restaurant. There are usually one or two characters who claim to be the reason the restaurant hasn’t gone under, and blame others for the shortcomings of the place.

I think schools have a lot of the same problem.

We rely heavily on individual teachers, counselors, administrators, and staff members figuring things out. Someone builds a spreadsheet. Someone remembers how something was done last year. Someone knows which person to ask. Someone stays late because they know that if they don’t do it, it probably won’t happen.

And sometimes that works remarkably well. Schools are full of capable people who can make things work.

But that can hide the absence of a system.

A good system doesn’t replace the judgment or experience of the people doing the work.

It makes it possible for that judgment and experience to be shared. It means the school doesn’t depend on one person remembering how something works, knowing where the information is, or being willing to do it themselves.

## Education + making

### A tennis ball and a basketball

Being a physics teacher can sometimes feel isolating.

You can find colleagues who are excited FOR you, but finding someone who’s excited WITH you is a different thing.

I had that experience working with my colleague Maxwell Phillips and his first-year IB Physics students at Nido.

Max and I set a goal of creating more hands-on experiences that would stick with students. We ended up spending an entire eighty-minute period working through the physics of dropping a tennis ball on top of a basketball. (If you’ve never tried this, do so! The result is surprising.)

We settled on a three-lesson sequence.

1. Students watched a video of a dropped basketball. Using video analysis software, they noticed that the ball lost a consistent proportion of its energy with each bounce. There was a connection to geometric sequences from math class.
2. Students learned about momentum. At the end of class, we dropped the basketball with the tennis ball on top and asked students what surprised them.
3. Students analyzed the full two-ball system. They had to verify that it was the same basketball from the first lesson, decide whether what they saw was a collision or an explosion, and use diagrams and calculations to support their reasoning.

![Video analysis of the bounce alongside the class’s questions and energy calculations](physics-2.jpeg)

[A closer look at the basketball’s first bounce](physics-1.jpeg)

Students struggled with whether the balls formed an isolated system, where momentum was conserved, and how to account for the energy before and after the bounce.

Just minutes before the bell, we reached a result that connected back to the first lesson. The proportion of energy missing from the two-ball system (about 20%) matched the energy lost when the basketball bounced on its own.

Max wanted to make time for these lessons because a student had recently expressed surprise at seeing him solve a physics problem he’d never encountered before.

As Max told the class, being able to do that IS the course. It’s about using the tools of physics to make sense of something you observe.

### Connect It. Change It. Rebuild It.

Some colleagues were interested in getting some training on how to hook up the random sensors, servos, and other goodies in our drawers to microcontroller boards.

I used ChatGPT voice mode to go back and forth about how I wanted to use my experience teaching electronics and CircuitPython. I know what they have sitting around. I know they want to get building and gain understanding from trial and error.

The result was [a resource](https://eweinberg-nido.github.io/nido-labs/electronics-workshop/) organized around my approach to teaching these concepts, using the parts that we have in our maker space. I was able to sit next to my colleagues while they worked and give hints and explanations, but they were largely self-guided as they flashed LEDs and used sensors in ways they hadn’t seen before.

You have to sit down and understand their experiences, goals, and approaches before you can give them something to do.

## Creative making

### A QR code with two messages

Vacation time is random project time, and I love having the time and space to explore creative ideas.

My QR code generator came from wondering whether you could make a QR code that says one thing to a person looking at it and something entirely different to a device scanning it.

Give the image below a scan to try it out.

![A scannable QR code that reads “BEING CREATIVE MATTERS”](qr-2.png)

My favorite things to build are tools for creating things, in part because building them tends to give me ideas for things I hadn’t considered making before.

Every weird, questionable, impractical, or not-worth-pursuing idea tells you something about what you notice, what interests you, and what questions you have about the world. Not every idea needs to become a project, but there’s value in following some of them far enough to see where they go.

At a time when we have such easy access to tools that can generate ideas for us, developing an interest in our own ideas is especially important. I’ll continue to push for this in conversations about what we do in schools.

### From code to pen

The AxiDraw v3 lets you control a pen, pencil, or marker from a computer to draw on paper. Its software lives inside another program I don’t particularly like.

With help from Claude, I took a concept from one of my [generative art projects](https://evanweinberg.com/generative_art.html), built on jmpinit’s [p5.axidraw library](https://github.com/emwdx/p5.axidraw), and made it possible to go directly from code to pen movement in one go.

Being able to take something that exists on the screen and turn it into tangible art adds a new dimension to the generative art world I’ve been part of since 2021.

We aren’t always forced to use the software that comes in the box. When the provided interface doesn’t meet our expectations, we can build our own.

In a world full of e‑waste, having options to breathe new life into tools that still work is an opportunity we should take.

## Technology + making

### Cinderella Clock

The question we should be asking in any design-adjacent course is “What do we actually want to make?”

I butted into a conversation about projecting an image of a clock onto a moon that was part of the set for our high school musical.

We could project a static image of a clock. That would work.

But what if the clock was animated? What if we could set the time and have the hands move? What if we could adjust the projection to fit the moon perfectly?

With only a couple of prompts, we took an image of a clock and turned it into a [working, interactive web app](https://eweinberg-nido.github.io/nido-labs/moon-clock-projection/) that we could project full screen from the computer in our theater booth. We added keyboard controls to move the clock around, stretch it to fit the moon, and adjust the time to match what we needed for the show.

Our students need to experience this.

I want them to look at something they want to make, imagine how it could work, and realize that they might actually be able to build it.

### Bob’s Shop of Pointless Repairs

A long time ago, my dad, Robert Weinberg, got a shirt from Randy Carver with this embroidered on it.

> “Bob’s Shop of Pointless Repairs: We fix it because we can.”

I don’t want to say it’s genetic, but I get it.

I’d had a tail light out on my e-bike for a while. One day I opened it up.

The obvious checks are to look for something burnt out or disconnected, and I did that. I used a multimeter to see how the parts tied together. I wasn’t finding what I needed.

So I turned to ChatGPT, which helped me find the pinout of a chip on the board. The most useful thing it did was confirm that the things I thought most likely to be broken were not the problem. It also suggested checking specific pins that should be tied to power.

During that test I found a break in the circuit board. I soldered a wire between two points on the board that this exploration led me to understand should be connected, and the light is good as new.

![The repaired e-bike tail light with a red wire bridging the break on the circuit board](bike-taillight.gif)

Every choice we make is a trade-off. Throwing something away and buying a new one has a cost. So does choosing to bike instead of drive.

So does using generative AI.

If we feel capable of repairing something because we have a knowledgeable assistant nearby to help us troubleshoot, it is a way we can reduce our impact.

### Moat Editor

We all face the challenge of writing without interruption. Places that are truly free of distraction are rare, particularly with an online connection.

That’s the concept of the [Moat Editor](https://evanweinberg.com/moat-editor/). When Wi-Fi is turned off and the internet connection is severed, the editor opens up. The moat begins to fill with water as you write. The white dots indicate when you are putting down thoughts. When (or if) you go back online, the water flow stops. When you again disconnect, the water begins again.

I shared this with students, and they resented it.

I shared it with some English teachers, and they really liked it.

There is something to this.

### NessoTimer and Remember You Ate Beets

I was able to build an Arduino version of those [flippable timers](https://github.com/emwdx/nesso-timer) in less than thirty minutes. Stand it on its edge and it starts.

![NessoTimer showing fifteen minutes as I turn it on its edge](nesso.jpeg)

My first iOS app, [Remember You Ate Beets](https://apps.apple.com/us/app/ate-beets/id6829225053), reminds you that you ate beets.

[Did you just eat beets?](ate-beets.jpeg)

## AI & technology

### What I haven’t put down in words

A colleague asked whether AI could create Tier 2 and 3 intervention resources to keep teachers from having to do it themselves.

It got me thinking about the different levels of tasks that I work on with AI, and the range is wide. I ask for a formula on a spreadsheet I need to process. A Gemini gem restructures my emails for clarity. A Claude project turns a five-minute voice memo into a student-facing lesson resource that matches my proficiency scales and writing style. A skill file repo lets Claude Code generate unit materials in my voice because the system knows how I think.

Each of those lives on a different rung of a ladder of abstraction. Each requires me to externalize a different layer of what I do each day. The formula was about my question. The email editor was about a task I kept repeating. The voice memo tool was about my standards for student materials. The skill file repo was about the principles underneath everything I do.

The higher I climb, the less the work is about AI, and the more it becomes stating clearly what I know but haven’t put down in words. Each rung up requires me to define something about my thinking and writing that I would never have thought to define.

Jay Goodman, Ed.D., and I wrote [companion pieces for TRC](https://www.linkedin.com/pulse/ai-can-build-your-pbl-program-cant-tell-you-why-need-thetrc-yw1hc/) on the institutional version of this argument. If you can’t smoothly bring a human into your PBL program, it’s going to be difficult to bring AI into it.

### Build it or buy it?

Schools need to get much better at knowing when not to buy software.

I build a lot of tools, and people often ask why I don’t turn them into products.

Part of the answer is that not every useful piece of software should become a product.

Buying software makes sense when the problem is shared widely enough that scale makes it worth building. I have no interest in recreating the security, databases, permissions, backups, integrations, and reliability behind an SIS like PowerSchool.

That same SIS holds a lot of useful information, but a teacher may have to click through screen after screen to get what they need.

I built a small tool one weekend to document student work on the fly. I can capture something on my phone, connect it to a student and a topic, and later see what recurs across students or over time.

Could that become a product? Probably. But another teacher could now build their own version with AI.

Most teachers won’t do that tomorrow. It still takes skill to recognize the problem, scope it, shape the data, design the interface, and know when the AI is wrong.

Schools still need to decide about privacy, security, maintenance, and which systems stay centrally managed.

Some problems genuinely belong to thousands of schools. Buy good software for those.

Some problems belong to your school. Some belong to six teachers. Some belong to one teacher who has a weirdly specific problem that is costing them twenty minutes every day.

We used to treat that last category as too small to deserve software, but I don’t think it is anymore.

### Changemaker AI on the Synergy podcast

This conversation with Dom Verwey and Kathryn Berkman about the current state of AI in education was a lot of fun.

Among many other things, we talk about strategic and deliberate use of AI in education and how our values inform how we manage the trade-offs of AI use in what we do.

[Listen on Spotify](https://lnkd.in/dC9RSRZD) · [Apple Podcasts](https://lnkd.in/d7hqWEqU)

## Education + technology

### Math Pathways

The image below is probably the most beautiful data visualization I’ve ever been able to pull off. It started with a question from school leaders about the stories of how students move through different courses in our program.

We had guesses about what those pathways looked like, but answering the question required connecting datasets that nobody had previously thought to bring together.

Getting that data together was by far the most difficult part.

I had to figure out how to harvest information from different school systems, understand how the databases were structured, and identify which pieces of information would actually help us answer the question. One table I worked with had over 1,500 columns alone.

This involved no AI at all. It was just difficult work making sense of how our school’s data was organized.

Once I had the data, I used AI tools to help link different identifiers together into one massive dataset. This included running AI locally to fuzzy match names that weren’t consistent across the different sources.

Then I used Claude Code to build a visualization from a pseudonymized dataset. That was the fastest part of the entire process.

Here’s how 93 students made their way through our math program from Grade 8 to IB.

![Aggregate paths of 93 students through Grades 8, 9, and 10 to IB math courses. Wider bands represent more students.](math-pathways-grade8-to-ib.png)

Now we can look at how students actually move through our program, rather than relying on what we think is happening. And that has led to conversations about our program that we weren’t able to have before.

What interests me is that we had a question about our students that we couldn’t answer using any of our existing tools. And somewhat unexpectedly, building the visualization turned out to be the easy part.

### Learning dispositions

An easy way to trigger me into a rant is to say “Can someone make a Google Form?” in a conversation about data.

At Nido, teachers of each high school course were asked to select two of the five learning dispositions as a focus for learning.

This could have been a Google Form. But one of our team members asked if we could do a live visualization of what teachers picked in real time on the screen. The hunch was that there would be a good spread across the five dispositions.

It took five clicks per course. We placed a short description of each disposition next to the selector, so the choice was informed at the decision point. We also added an English/Spanish toggle.

![Course selections grouped under self-direction, empathy, reflection, perseverance, and curiosity](dispositions.png)

The results were fun to see evolve. We were able to collect data on over 120 courses within a short time and see them pop up, sorted, and displayed as bar graphs and bubble charts. It was engaging to see new bubbles appear as data came in.

Keep the data capture unobtrusive. Build the processing and visualization in from the start. Reduce the cognitive load of exploring the data so people can make observations.

### Currículum Nacional

A mis contactos chilenos y chilenas… esto es para ustedes.

The Chilean curriculum is excellent, detailed, and thoughtful…and also contained in PDFs hundreds of pages long.

I asked Claude to extract all of the learning objectives from the PDFs and the national curriculum website. It created a searchable database of the information. Then it created [a website](https://eweinberg-nido.github.io/mineduc-scape/) that you can use to navigate through the different bits of information.

I asked ChatGPT Work to find issues and make a plan to improve the site. I’m not an expert, and I wouldn’t know what to look for. I passed its recommendations back to Claude.

This may not solve every challenge related to our Chilean curriculum, but it is a step towards having the information closer to where it is needed and used to make decisions.

### Live translation

Meeting the needs of multilingual communities with technology is now easier than ever, particularly given that we can build the tools we need. We used this tool for a meeting and it made a big difference in ensuring that more people could access the information in real time.

![A presentation with live English and Spanish text across the top of the screen](multilingual-translation.png)

[Live Translator](https://evanweinberg.com/live_translation/translator.html) requires a Google Cloud key.

## More projects

### Do You Know Blue?

Dan Meyer, Dave Major, and I worked to build a vision for the future of math textbooks through an activity called [Do You Know Blue?](https://evanweinberg.com/do-you-know-blue/).

It started as a math teaching experiment I did with my students as an early introduction to machine learning and how AI actually works.

Dave did the software development, and Dan used his sharp eye for design and UI to build it into something great.

I’ve had requests here and there to revisit or rebuild it, particularly as my own coding skills have grown. I always said it wasn’t the time.

But we are in the future now.

I used Codex to take Dave’s code from an Internet Archive copy of the original page and create a working version for 2026 and beyond.

It doesn’t save new rules as the contest version did, but the rest of the experience is there.

There was something striking about sitting with my daughter, watching her do the activity, enjoy it, and explain her mathematical thinking through something we created over 13 years ago.

### Courses and student work

[Classroom teaching](https://evanweinberg.com/teaching.html) · [First Year Seminar](https://eweinberg-nido.github.io/first-year-seminar/) · [Sustainable Design course navigator](https://evanweinberg.com/sustainable-design/)

Student work includes [FYS Habit Apps Gallery](https://eweinberg-nido.github.io/fys-habit-apps-2026/), [The F.Y.S. Arcade](https://eweinberg-nido.github.io/nido-labs/fys-arcade/), [Nido Docathon 2026](https://eweinberg-nido.github.io/docathon2026/), and [Changemakers Perspectives on Products, 2025](https://eweinberg-nido.github.io/cm-collages-25/).

### Classroom tools and activities

[Can You Make It Work?](https://eweinberg-nido.github.io/nido-labs/PhysicsProvocation/) · [Chaos Sketch](https://evanweinberg.com/rgg2/tool_chaos_sketch/) · [Daily Math Review](https://evanweinberg.com/coding_with_ai/spaced-recall/) · [Assert Yourself](https://evanweinberg.com/live-audio/) · [Privacy-First Student Grouper](https://evanweinberg.com/coding_with_ai/privacy_grouper/) · [Understory](https://github.com/emwdx/evandince)

Rob Stauffer’s [Ready Group Go](https://evanweinberg.com/rgg2/) · [Turn and Talk](https://evanweinberg.com/rgg2/tool-turn_and_talk/turn_and_talk.html) · [Ten as a Unit](https://claude.ai/artifact/RfrzJR7bPxZ2Mma3X3bs5a) · [Changemakers Presentation Rubric](https://evanweinberg.com/cm-final-project/) · [FYS PSA Gradebook](https://evanweinberg.com/coding_with_ai/fys/psa-grading.html)

### Workshops and events

Lemonade Stand Simulator ([English](https://evanweinberg.com/edem-udd/lemonade.html) / [Spanish](https://evanweinberg.com/edem-udd/limonada.html)) · [SWOT Boards](https://evanweinberg.com/edem-udd/swot2.html) · [Minimal Pairs Listening Lab](https://evanweinberg.com/udd-eal/pairlab.html) · [Nido Hackathon 2026](https://hackathon.nido.cl/) · [Kermess Menus](https://eweinberg-nido.github.io/nido-labs/kermess-menu/)

### More experiments

[Black Line Converter](https://evanweinberg.com/coding_with_ai/black-line/) · [Storyboard Studio](https://evanweinberg.com/storyboard-tool/) · [Mothership character terminal](https://evanweinberg.com/mothership_character.html) · [Sealed Note](https://evanweinberg.com/post-quantum/) · [Secure File Shuffler](https://evanweinberg.com/secure-shuffler/)

## Work with me

I often speak with teachers and other people around the school about things that aren’t working quite right. Usually they already know there is a better way, but they don’t know what that way is, or how to get there.

A teacher keeps track of something across different spreadsheets because the system we pay for doesn’t represent it well. Someone spends hours rebuilding the same report every year. The information exists, but there isn’t a good place to put it or a useful way to see it.

[If you have a twenty-minutes-a-day problem, tell me what it is.](https://www.linkedin.com/in/evan-weinberg-b89a858/)

[Building with educators](https://evanweinberg.com/coding_with_ai.html) · [Alongside](https://evanweinberg.com/alongside.html)
