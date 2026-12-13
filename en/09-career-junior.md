# 4 Junior Developer

> First, welcome to your new life! Ask questions! Find a work buddy with whom you feel comfortable asking any tech question. Never let anyone make you feel bad asking a question - there are no dumb questions. Ask a lot. Draw diagrams. Read code. Reassert your assumptions. **Breathe.** *— [Scott Hanselman](https://twitter.com/shanselman/status/1256499721029316608)*

Barring toxic workplaces, most employers who knowingly hire junior or entry-level developers know what they’re signing up for - giving you all the training and support you need to succeed in your new job! In fact, a (rare) few employers actually *prefer* hiring juniors, because they come without preconceived notions and are [moldable to their methodology](https://stackoverflow.blog/2019/12/12/why-you-should-be-hiring-more-junior-developers/).

<a id="finding-your-groove"></a>

## 4.1 Finding Your Groove

Your job as a junior developer is to **build competence and ability to execute**. It’s more important that you **ask good questions** than that you always have answers. Over time, you will learn to have an informed opinion that your employers rely on.

**This is your time to not know anything**. Better you ask now than a year from now. Say “I don’t know” or “Can you elaborate what you mean?” frequently. Take “My door is open” literally. Indulge your curiosity. [Ask questions the smart way](http://www.catb.org/esr/faqs/smart-questions.html). They *have* to teach you - in fact, some senior developers are evaluated on their ability to explain things simply, and to mentor juniors. Return the favor by taking lessons to heart.

> See **Lampshading** ([Chapter 34](39-lampshading.md)) for more tips on how to turn Ignorance to Power!

A powerful and subtle way of asking for help is asking to [pair program](https://en.wikipedia.org/wiki/Pair_programming) with your mentors and peers. [It may feel awkward at first](https://twitter.com/jkup/status/1256253109288009735), but there are always subtle tips and tricks to pick up from closely watching how your coworkers solve problems, and they can understand where you make mistakes and give more context than normally available in a code review. Knowledge transfer by osmosis is incredibly powerful and productive. This practice is so beneficial that some companies (like [Pivotal](https://medium.com/@ryanjjones10/what-is-the-pivotal-process-417fab075f4f)) have adopted the policy of *always* pair programming - as part of an [Extreme Programming](https://www.amazon.com/Extreme-Programming-Explained-Embrace-Change/dp/0321278658) practice. The top two engineers at Google - Jeff Dean and Sanjay Ghemawat - [paired all the way](https://www.newyorker.com/magazine/2018/12/10/the-friendship-that-made-google-huge) from their time at DEC to creating MapReduce and TensorFlow. You don’t have to go that far, but in general most junior developers benefit tremendously from “pairing” with colleagues, and you should request pair sessions if your company doesn’t yet make it a norm.

Once you have a good sense of how your coworkers think and work, you can actually just start “emulating” them in your head. When approaching a task, you can ask, “What would $COWORKER do?” At a prior job, we had a great code review feedback grading system, but I found that we could even reduce the latency of code reviews by [pre-emptively reviewing my own code](https://www.netlify.com/blog/2020/03/05/feedback-ladders-how-we-encode-code-reviews-at-netlify/#one-more-tip-the-ground-floor) with concerns that coworkers were likely to raise. If your team wants more ideas for effective code review, [Google’s Code Review guidelines](https://google.github.io/eng-practices/review/) are public. As you gain more experience, **you should also review your old work** and think about how you can comment, document, and design your code better for your own future readability and extensibility.

**Work on your problem solving skills**, and understand that we all have struggled like you are right now. Take some time to learn how to use a debugger. Debuggers are quite beneficial when navigating new, undocumented or poorly documented codebases, or to debug weird issues. Do not give up if Stack Overflow or an issue on GitHub doesn’t have an answer. Sometimes all you need to solve your problem is taking a short break or [trying to explain it to a rubber duck](https://en.wikipedia.org/wiki/Rubber_duck_debugging)!

**Understand how to help them help you**. Saying “I am stuck, but I have tried X, Y, and Z. Do you have any pointers?” to your lead is much better than saying “This is beyond me.” When writing up an issue or bug report, *help them help you* by writing a good title, providing key details upfront, including error messages and environment/package versions without asking, [providing a minimal reproduction of your issue](https://stackoverflow.com/help/minimal-reproducible-example), and explaining what you’ve tried and what you expected. If screenshots speak a thousand words, then recording gifs and quick explainer videos can speak volumes. See [StackOverflow’s guide on “How do I ask a good question?”](https://stackoverflow.com/help/how-to-ask) for more.

A few developers fall prey to the *opposite* problem - instead of lacking confidence, they assume too *much* confidence. The [Dunning-Kruger effect](https://en.wikipedia.org/wiki/Dunning%E2%80%93Kruger_effect) is real - remember that you don’t know what you don’t know. It’s easy to come in and feel like everyone before you were idiots, everything is unacceptable technical debt, and you know how to fix everything in theory. [Chesterton’s Fence](https://fs.blog/2020/03/chestertons-fence/) reminds us that when confronting things we don’t understand, we should understand the reasoning behind them first. Don’t fall in love with your code, don’t fall in love with your solutions. You might read Clean Code and want to apply it to everything, only to find that [it’s not helpful in the real world](https://overreacted.io/goodbye-clean-code/).

You will have to learn a lot from your senior colleagues, while at the same time understanding that *they can be wrong too*. I once had a boss tell me “React is object oriented because it uses classes” and realized how poorly he understood React. You will need to develop the judgement, understanding, and persuasive skill to navigate these confusing early days.

<a id="making-mistakes"></a>

## 4.2 Making Mistakes

You *will* screw up, royally. It’s a matter of when, not if. **It’s okay. You’ll survive.** We have all been there.

It’s not your job to never make mistakes. It’s the job of your seniors and managers to ensure that both you and the company can recover from **any** mistakes you make. One Junior Software Developer accidentally **destroyed their company’s production database on the first day of the job**, and was told by the CTO that there would be legal implications. [Read the story and all the replies](https://www.reddit.com/r/cscareerquestions/comments/6ez8ag/accidentally_destroyed_production_database_on/) from people who have caused similar incidents. They lived to tell the tale.

A non-exhaustive list of mistakes that senior developers have made:

- [Instagram DDOSed itself on the day of its launch](https://twitter.com/kevin/status/1256431142086955009) because they forgot a favicon
- [Someone at Pixar ran `rm -rf` on Toy Story 2 and deleted 90% of the movie](https://twitter.com/swyx/status/1018618475311521793) (2 years and $100m worth of work)
- [Pentest against production at a bank faking $5M overnight](https://twitter.com/alexstamos/status/1255993897697697793) against customer instructions
- [Accidentally taking the iPhone off the Apple Online Store](https://twitter.com/taquitos/status/1256054066754367488)
- [Literally kicked all of Sierra Leone off the Internet during Ebola](https://twitter.com/NYCDubliner/status/1256545814782119936)
- [Accidentally deleting the database while teaching someone how not to accidentally delete the database](https://twitter.com/rdmurphy/status/1256796867632848897)
- [Mistakenly emailing 15k users every minute for 2 hours, then repeating the mistake with the apology email](https://twitter.com/hellopablo/status/1255991899766349825)
- [Every person saving their profile got it deleted instead](https://twitter.com/capnfabs/status/1256002755933745152)
- [Word processor that formatted the hard drive every 1024 saves](https://twitter.com/GeePawHill/status/1256342997643526151)
- [Went to the wrong building, took down the network of completely unrelated company](https://twitter.com/AlanJohnstone2/status/1256368555487948801)
- [Steam](https://github.com/valvesoftware/steam-for-linux/issues/3671), [Windows](https://news.ycombinator.com/item?id=18189139), and [iTunes](https://www.wired.com/2001/11/glitch-in-itunes-deletes-drives/) deleted all user data.

It’s okay. You’ll survive.

> “To err is human; to really foul things up requires a computer.” - *[Bill Vaughan](https://quoteinvestigator.com/2010/12/07/foul-computer/)*

<a id="adding-value"></a>

## 4.3 Adding Value

As long as you’ve got your basic responsibilities down, you’re going to want to **say yes** to whatever comes your way. If you bite off more than you can chew, it is your manager/team’s responsibility to help you out, or to step in if things are going south. At the same time, make sure you **do good work** with the stuff you have committed to. Your personal brand is ultimately the work that you do.

You might feel intimidated at doing things beyond your comfort zone, but you’re going to have to get good at it to grow. Fight impostor syndrome by saying “This is what I do”.

Try to be a *work sink* instead of a *work generator*. Proactively ask managers and product owners what you can take off their plate. Your job is to support them: when they look good, you look good. Ryan Holiday calls this [the Canvas Strategy](https://www.businessinsider.com/ryan-holidays-canvas-strategy-2015-2) – Harry Truman puts it more pithily: “*It is amazing what you can accomplish if you do not care who gets the credit*.” Of course, if you feel you are being exploited, stop.

If you just wait around when you run out of things to do, you look lazy and unmotivated. Show initiative - there are always more things to do.

It is quite often that *doing the things nobody else wants to do* often ends up making you indispensable, because A) it has to be done and B) nobody else wants to do them. If you figure out a clever way of doing it, you could even make a career (or startup) out of it!

> Important caveat: Don’t let people take advantage of you. Pick your projects strategically if you can (see **the Strategy section**), and when you have wins, **Market Yourself** internally and externally.

**Tests** are the [most common example](https://twitter.com/JesusMurF/status/1064820162422034432) of this. In fact, [a really great way to start a new job](https://twitter.com/swyx/status/1064742523426430976) is to volunteer to write tests:

- **There are never enough tests**. There’s always something more to test, or tests can be faster, or you can remove/replace unhelpful tests.
- **Coworkers will be grateful**. Tests aren’t user facing, so they are often the place corners get cut, yet everyone understands the value of testing.
- **Learn the codebase**. To test the code, you’ll have to understand where to test the code. It’s an art, not a science - If you blanket the codebase in unit tests, you’ll have a lot of superficial code coverage, but also a lot to refactor when any minor detail is changed, while also duplicating a lot of framework tests. The prevailing advice is to “[Write tests. Not too many. Mostly integration.](https://kentcdodds.com/blog/write-tests/)”, after [the famous Michael Pollan quote](https://www.webmd.com/food-recipes/news/20090323/7-rules-for-eating).
- **You can’t break anything** - in fact quite the opposite - tests make code *more* resilient!
- **You will learn things you didn’t know** about how your product works. When you interact with the product, you only see what a user like you sees. When you look at the code, you will see all the edge cases that are addressed, and the ugly, hacky code that made it happen!

People have used this strategy at [Netflix](https://twitter.com/trentmwillis/status/1064921178228158465), [Ionic](https://twitter.com/jthoms1/status/1065029579826434048), [PayTM](https://twitter.com/kuldeepkeshwar/status/1064959419295776768) and more to get great starts at their companies, and you should too.

Your code only has value in the context of the business you work in. Understand the product end-to-end as an end-user. Do not assume things, ask questions and get things cleared when in doubt.

**Ask for what you want.** As you gain better knowledge of your company’s strategic priorities, complemented by better self knowledge of what you prefer and excel in, you can start to **go from reactive to proactive** in your project choice. The job you have right now doesn’t have to be the career you end up with, and it is much easier to switch focuses internally than as a job seeker. Actively seek out cross functional exposure to understand how other developers in your company work, and put yourself in the path of key projects that will have major impact at your company. Here are some [other career development prompts you can use in 1-on-1’s](https://github.com/VGraupera/1on1-questions) with your manager.

<a id="growing-your-knowledge"></a>

## 4.4 Growing Your Knowledge

You don’t stop learning just because you’ve landed your first job. You should continue with all the learning you did before but never finished! Now that you have some financial stability, you have the luxury of time to fill in gaps in your knowledge:

- Read technical books cover to cover. In a world of tweets and content-light blogposts, books are an oasis of expertise in the desert of serious technical discussion. Beware the “Tutorial Trap” - endlessly going through tutorial after tutorial. Go deep on a few important things. If you feel like you want to patch some holes in your CS knowledge, get [The Imposter’s Handbook](https://bigmachine.io/products/the-imposters-handbook/), which covers everything from Compilers to Lambda Calculus, or check out [TeachYourselfCS](https://teachyourselfcs.com/).
- Read framework/library source code. You can learn a lot by comparing experts’ code to yours - look for the intentional differences from what is normally taught in tutorials, and ask why they exist.
- Learn more languages/frameworks. Exposure therapy works when learning to **Bet on Technologies**! ([Chapter 24](29-betting-on-tech.md))
- Learn the intellectual history of all the tools you use - what existed before? What led to their creation? Who created them? What are they doing now? **Know Your Tools** ([Chapter 11](16-know-your-tools.md)).
- In fact, start following **People over Projects**. Trace their past and their mentors. What are they working on today? **Pick up what they put down** ([Chapter 19](24-pick-up-what-they-put-down.md)).
- Continue building **Useful Side Projects** ([Chapter 37](42-side-projects.md)).

Don’t memorize everything and trust that you can keep everything in your head. Start making cheatsheets and repos and blogposts to **Open Source your Knowledge** ([Chapter 13](18-open-source-knowledge.md)).

You really only know when you have learned anything when you can **teach what you learn**. In the process of writing and speaking, you will discover things you thought you knew but really didn’t, but also assemble a concentrated useful resource of everything you know about a particular topic, that you can (and will!) pull up in future.

Ways to teach what you learn:

- **Do talks**. At work, at meetups, to your family, to your dog, to yourself on your own YouTube channel. I don’t care that you’re an introvert. So am I. So are 90% of developers (I don’t know the real number, it’s a lot). Do you think you can get away from public speaking about technology for the rest of your career? Do you think it will *ever* get easier? Do you think you will learn faster if you just keep to yourself all day? **Do talks**. Speaking forces you to have skin in the game. Any embarrassment that results is only temporary - in fact it will drive you to be better. Worried that your talk will suck? Don’t worry - it will! Everyone has some amount of bad talks in them. Better to get them out earlier (when it doesn’t matter) than later (when you don’t have a choice). I challenge you to do [10 bad talks in a row](https://podtail.com/en/podcast/screaming-in-the-cloud/episode-39-give-10-bad-talks-all-in-a-row-and-then/) and not improve. **Do talks.**
- **Guest Writing for Industry Sites**. You can start with everybody-can-post community venues like Dev.to, but eventually you want to get yourself published in selective, peer-reviewed industry sites. For frontend developers, these are places like CSS Tricks, Smashing Magazine, and A List Apart. These are not only great resume items, but the work involved in putting together a high quality article builds your knowledge (and subsequently, your reputation) like no other. (*See ways to **get paid to write** in [Chapter 18](23-write-a-lot.md)!*)
- **Blog**. Blogging is the ultimate form of permissionless learning - you can **Learn in Public** on your own terms, under your own domain. If you want to build a brand or domain expertise, focus your writing on a specific topic so that people will start to recognize your work and subscribe for updates.
- **Answer Questions**. Believe it or not, you are limited by your interests and your own questions. The things you don’t even know that you don’t know. One way to get ideas for blogposts and to learn faster than you can alone, is to *answer other people’s questions*. There are an unlimited number of people looking for help on StackOverflow, Twitter, Reddit, and in GitHub issues. If you practice answering questions, you get better at answering questions ([Save your keystrokes](https://www.hanselman.com/blog/DoTheyDeserveTheGiftOfYourKeystrokes.aspx)! Put frequent answers into a blogpost!), but you also start *finding questions you never thought to ask*. Often, these questions will come up in your future work. The other benefit of “[being helpful on the Internet](https://twitter.com/patio11/status/991746610253086720)” is that you will get noticed by the maintainers of those communities, and recruited to help.

> “When one teaches, two learn.” - Robert Heinlein

All of this **learning in public** will also help you build your network. The benefits from your network compound over time, so you might as well start early.

Finally, you want to stay sharp at doing interviews. This will **not** be your last job. Look around and do interviews once a year. You have an upper hand in everything from networking to company selection to negotiating when your alternative is simply staying at the job you already have.
