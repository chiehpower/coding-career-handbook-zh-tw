# 6 Senior Developer

**Congrats**! You’ve made it as a Senior Developer!

I’m sure it feels a little different than you imagined, now that you’re in it. Getting a job as a Senior Developer isn’t the same thing as **excelling** as a Senior Developer.

It turns out that “Senior Developer” is a *very* broad title in this industry. Going from “ok, this person is *technically* not entry level anymore” to “anywhere else this person would be a Staff or Principal, but we believe in a flat hierarchy and call everyone Senior, deal with it.” It’s a little like a “**passport**” title. It is understood almost everywhere, but exactly how one title translates to another between companies is messy and case dependent.

Because I myself am somewhere on the Senior Developer spectrum, I can’t share from personal experience how to get to the next level. However, I can infer from advice of others, triangulate again from Engineering Ladders, and offer some informed opinions about how to do well. But my opinions are just that - my own, and *you should assess this chapter with more of a critical eye than others*. The further we depart from beginner territory, the more diverse and, let’s face it, **outright contradicting** people’s lived experiences become.

We briefly covered a lot of the idealized qualities of a Senior Developer in the **Junior to Senior** chapter ([Chapter 5](10-junior-to-senior.md)). This is because you should exhibit some of these qualities before actually getting hired as a Senior. But now that you are living the life, you *really* have to exemplify these qualities. If not for your own sake, then for your team and Juniors that look up to you.

<a id="solutions-vs-patterns"></a>

## 6.1 Solutions vs Patterns

You might be familiar with the industry standard set of solutions to common problems. You **know your tools** well and can wield them effectively to solve problems you or others have seen before. The challenge comes when you run into *new* problems. Problems your tools were never designed for, **under constraints** and **at scales** that invalidate convenient assumptions. When your tools stop serving you, your knowledge of them does too.

Knowing how to use your tools is good, but knowing when **not** to use them is *better*. If you define yourself by your tool (“*I am a ${FRAMEWORK} programmer*”) - you will try to solve every problem with that tool. This approach leads you to either fail or come up with unnecessarily convoluted solutions (still a failure, but way more expensive).

To go past this, you need to understand the underlying **design patterns** that inform your tools, and accept that **nothing comes truly free**. When you have a wide toolkit of design patterns and a good understanding of what they solve and what they trade off, you will be able to repurpose tools or build your own. This knowledge will last regardless of language, and can be reapplied at multiple levels of your stack. It scales *incredibly well* and **helps you learn faster the more you learn** - one of the core drivers to a superlinear **Big L** ([Chapter 42](48-big-l-notation.md)). The [Gang of Four](https://springframework.guru/gang-of-four-design-patterns/) wrote the book on design patterns (see [Addy Osmani’s book](https://addyosmani.com/resources/essentialjsdesignpatterns/book/) if you like JavaScript). But don’t forget other foundational classics like [the Dragon book on Compilers](https://en.wikipedia.org/wiki/Compilers:_Principles,_Techniques,_and_Tools), [the Dinosaur book on Operating Systems](https://www.os-book.com/OS10/), and [Game Programming Patterns](http://gameprogrammingpatterns.com/). All your [system design](https://github.com/donnemartin/system-design-primer), [algorithms](https://github.com/williamfiset/Algorithms/) and data structures knowledge are also useful patterns - except instead of just cramming for an interview, you *actually* need to use them at work! Here is an [example list of Data Structures & Algorithms that you may actually use at work](https://blog.pragmaticengineer.com/data-structures-and-algorithms-i-actually-used-day-to-day/).

<a id="velocity-vs-maintainability"></a>

## 6.2 Velocity vs Maintainability

Most people today understand both the intended spirit and unintended consequences of “Move Fast and Break Things.” However, what is less well understood is how **tradeoffs change as project maturity changes**. When you are conducting R&D in a small startup, you should *absolutely* move fast - the downside of failure is minimal, so the value of systems and processes is low. When you are pushing a code change to a massive infrastructure system, [one tiny mistake can cause hundreds of millions of losses](https://www.henricodolfing.com/2019/06/project-failure-case-study-knight-capital.html) in seconds. The results get even more dire [when human lives are at stake](https://www.theverge.com/2019/3/22/18275736/boeing-737-max-plane-crashes-grounded-problems-info-details-explained-reasons#B10ojB).

What applies to project maturity also applies to developer maturity.

As a Junior, your velocity and impact is low. Your main task is to get code working, with Seniors to catch you when you fall. Improving your own velocity is a perfectly reasonable thing to prioritize - if you’ve done anything that isn’t up to code standards, your Seniors will hold you accountable.

But this luxury goes away when you become a Senior. Now you are expected to be able to **independently ship**. Part of that independence comes from **trust** that you will make the right tradeoffs between velocity and maintainability. It’s less about pushing the limits of what you can do – anyone can build systems that are twice as complex as they can easily maintain – and more about creating systems that last under forward assumptions.

If you don’t write maintainable software, you are just causing future problems for yourself. So:

- Instead of testing because you’re told to, you test because it’s the **only** way to scale yourself. You also are much more hesitant to write fragile tests because they cause more work than they save. They test implementation detail and hurt **migrations** (more on Migrations below). You insist that either production code be merged in together with tests for that code, or not at all, except under [specifically enumerated emergencies](https://google.github.io/eng-practices/review/emergencies.html).
- Instead of only fixing bugs after you create them, you work to avoid them in the first place. You lean on your past scars, and use tooling and careful choices in everything from API design to [variable naming](https://www.joelonsoftware.com/2005/05/11/making-wrong-code-look-wrong/).
- You document and comment your code. Not just for your future self, but also for the people who take over the code when you move on to bigger, better things.

Warning: If you fall in love with writing perfect code, your velocity can suffer to unacceptable levels. Remember that **done is better than perfect** and **Good Enough is Better than Best** ([Chapter 16](21-good-enough.md)).

However, most organizations create incentives to optimize for velocity over maintainability. One way to tell is whether equal effort is spent learning from and tracking mistakes as is spent shipping features. A good first step is to establish a culture of blameless postmortem (you can borrow AWS’ [incident postmortem template](https://medium.com/@adhorn/incident-postmortem-template-7b0e0a04f7a8) as a starting point). It’s fine to make mistakes, but it is not fine to *repeat* mistakes. Critical incidents should act as brakes on velocity. Don’t view this as a step backwards – your job isn’t just building features, you’re also building a system to last, scale, and recover from anything. If you **[make your postmortems public](https://github.com/danluu/post-mortems)** it can greatly increase customer trust and help improve the industry.

<a id="technical-debt"></a>

## 6.3 Technical Debt

[Ward Cunningham](https://en.wikipedia.org/wiki/Ward_Cunningham), co-author of the Agile Manifesto and creator of the [eponymous law](https://en.wikipedia.org/wiki/Ward_Cunningham#Cunningham's_Law), coined this term in 1992:

> “Shipping first time code is like going into debt. A little debt speeds development so long as it is paid back promptly with a rewrite… The danger occurs when the debt is not repaid. Every minute spent on not-quite-right code counts as interest on that debt. **Entire engineering organizations can be brought to a stand-still under the debt** load of an unconsolidated implementation.”

Goodness! Debt sounds terrible! Who on earth could want debt? Get debt free right away!

**There are two kinds of Technical Debt.** Martin Fowler makes the distinction between [Prudent and Reckless Debt](https://martinfowler.com/bliki/TechnicalDebtQuadrant.html). Hashicorp identifies [three categories of debt](https://web.archive.org/web/20210813090113/https://guides.hashicorp.vercel.app/general-code/tech-debt): **outdated**, **leverage**, and **accidental** debt, but they map closely enough to Martin’s thinking that we will stick to those for the purposes of this book.

<a id="prudent-debt"></a>

### 6.3.1 Prudent Debt

**Prudent Technical Debt** can be considered “outdated code”. Code that doesn’t use the latest versions of everything. Code that uses patterns that have fallen out of favor. Code that is slow. Code that has loooooongstanding bugs. Code that is verbose because it supports features and abstractions nobody uses anymore.

> We’re programmers. Programmers are, in their hearts, architects, and the first thing they want to do when they get to a site is to **bulldoze the place** flat and build something grand. We’re not excited by incremental renovation: tinkering, improving, planting flower beds. *- [Joel Spolsky](https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/)*

Juniors loathe this kind of debt. It runs against everything they’ve been taught is the best way to do things, and of course the best way is the only way.

Seniors understand that only successful codebases live long enough to become technical debt. They understand this because they have written code that *became* debt. They have also tried to replace that debt and learned the same lesson everyone learns: **That technical debt makes money**. Not only does it make money: it is probably superior to any replacement attempt. Old code has been *used*. It has been *tested in production and at scale*. *Lots* of bugs have been found, and they’ve been *fixed*. By definition, *only the noncritical bugs remain*! [Hyrum’s Law](https://www.hyrumslaw.com/) teaches us that all observable behaviors of a program, even *bugs*, will be relied on by users. Imagine fixing a bug to get complaints to undo your fix!

Sometimes you should **intentionally load up debt** because you don’t yet know the problem space well. Juniors [rush to keep things DRY](https://overreacted.io/goodbye-clean-code/) - but this causes [Hasty Abstractions](https://kentcdodds.com/blog/aha-programming/) that they then regret and have to unwind later. Seniors understand that **code is copied, read, moved, and deleted, far more than it is written**. Instead of optimizing for conciseness or cleverness, it is better to [optimize for inevitable change](https://overreacted.io/optimized-for-change/).

> Tip: For a great visualization of this, see [Dan Abramov’s Deconstruct 2019 talk](https://www.deconstructconf.com/2019/dan-abramov-the-wet-codebase).

As a Senior, you’re *paid* to wrangle Technical Debt. That’s why some of the highest paying jobs deal with huge legacy systems, whereas enthusiasts and hobbyists will hack on cutting edge technology for free. But it’s not like you can let debt build up forever. You need to be able to figure out how much is too much, and how to pay it down while *still* delivering business objectives.

[The Strangler or Facade Pattern](https://docs.microsoft.com/en-us/azure/architecture/patterns/strangler) is most often mentioned as part of the Technical Debt Management toolkit. It is helpful for swapping out underlying implementations while running-in-place. A good variant of this is [the Bridge pattern](https://en.wikipedia.org/wiki/Bridge_pattern), where you abstract over *all* third party dependencies, instead of only when upgrading.

> One of my favorite software development practices is to wrap dependencies into custom abstractions. I hate it when a third-party leaks all over my code and a refactor takes hours (if not days) because of it. *- [Sarah Dayan](https://twitter.com/frontstuff_io/status/1264189583220244480)*

But the core skill at hand (especially at the level of systems, not code) is running **migrations**. This is especially true at high growth startups, where code becomes outdated as a direct and frequent side effect of growing yet another order of magnitude. Here, the playbook is to [Derisk, Enable, and Finish](https://lethain.com/migrations/) strong.

> Software migrations are a way of life at rapidly growing companies, and increasingly I think **your ability to migrate effectively is the defining constraint for your growth.** *- [Will Larson](https://lethain.com/migrations/)*

When operating at scale, what might be a disadvantage can turn into an advantage - using your production traffic to gain definitive confidence in your code. Most big companies have avoided long lived branches, and converged on using **Feature Flags** for this. [Here’s Paul Biggar, founder of CircleCI and Darklang](https://medium.com/darklang/how-dark-deploys-code-in-50ms-771c6dd60671#bf0c):

> One way to reduce accidental complexity in Dark is by **solving many different problems with a single solution**. Feature flags is our workhorse: replacing local dev environments, git branches, code deployment, and of course still providing the traditional use-case of **slow, controlled roll-out of new code**.

And here’s [Dan Abramov on how Facebook does migrations](https://www.software-engineering-unlocked.com/episode-13-bad-tests-dan-abramov/):

> **We rely extensively on feature flags** to enable and disable functionality or to switch between different implementations. So we might have a v1 and a v2 checked in and (*we **have a dynamic check that rolls v2 out** to*) 1% of users and then 50% of users, and we’ll see if there are any regressions in metrics. And then when we’re confident that the fix actually works and it doesn’t make anything worse, then we’ll switch it over to 100% and delete the old implementation.

Feature Flags aren’t free though. Uber discovered a ton of stale flags clogging up its codebase, making it more complex, and possibly slowing down builds and tests. The problem was so bad they wrote an internal tool to detect and clean them up, called [Piranha](https://eng.uber.com/piranha/). It found 6601 flags and that [17% of them weren’t used](https://manu.sridharan.net/files/ICSE20-SEIP-Piranha.pdf). **Your flags themselves can be Technical Debt**.

<a id="reckless-debt"></a>

### 6.3.2 Reckless Debt

The other kind of Technical Debt doesn’t have anything to do with age or growth: **Reckless Debt**. You can think about this as debt resulting from skipped steps. Here’s [Joël Quenneville of Thoughtbot](https://thoughtbot.com/blog/addressing-technical-debt): “(Reckless) Technical Debt is described as **taking shortcuts** and **cutting corners** in code quality in order to speed up development.”

Identifying “Reckless” Debt is challenging in itself - nobody wants to cop to cutting corners, but we all do it. [Kent Beck exhorted](https://wiki.c2.com/?MakeItWorkMakeItRightMakeItFast) us to “Make it Work, Make it Right, then Make it Fast”, but many incentive systems encourage developers to just “Make it Work, Make it Work, Make it Work.”

One popular, but incomplete, way to deal with this is to use automated code quality systems that don’t let you commit code that worsens metrics beyond an acceptable point. These tools help bring future debt into the present, and forces you to deal with them now before you ship, rather than put things off forever until it becomes an impossible task.

> **Tools that hold the line and don’t let things get worse are so powerful**. E.g. test coverage, type coverage, bundle sizes, perf metrics, etc. Much of APIs are about how not to break something that was once tested. Under-invested in open source and business critical in Big Tech. *- [Sebastian Markbåge](https://twitter.com/sebmarkbage/status/1063585097545220096)*

You should automate detection of every code quality issue you can, including build times, build sizes, file length, test coverage, and linting or pretty-printing your codebase. Every hour spent in code review on automatically detectable errors is multiple hours wasted in the back and forth between your developers. [**Let the machine be the Bad Cop**](https://hackernoon.com/dont-be-the-bad-cop-in-pull-request-reviews-let-software-do-that-job-1eb9e574c2d1). Conversely, try not to hold too many opinions that cannot be encoded in your systems, as that adds cognitive load, invites bikeshedding, and may actively hinder your developers when they face unanticipated problems.

The other concern with Reckless Debt comes from the [mismatch of the financial debt metaphor](https://twitter.com/jessitron/status/1123310331957145601):

- The Technical Debt analogy suggests a **fungible** (every debt issue is the same), **predictable** increase in cost over time, which you can **add resources** to deal with (aka throw people at the problem). It places blame squarely **inside the codebase**.
- In reality, we experience a **loss of predictability** (because we skip our systems, we lose control of our systems). This creates a **unique** (every codebase’s problems are unique) scenario where **adding resources increases risk** ([the Mythical Man Month issue](https://en.wikipedia.org/wiki/The_Mythical_Man-Month)), and the problem is in the **interactions between people and code**.

So instead of “Technical Debt”, the better metaphor for Reckless Technical Debt might be “Increasing Risk”. This happens to help sell the idea of fixing it a lot better. As [Rachel Stephens notes](https://redmonk.com/rstephens/2017/08/08/technical-debt/): “Your manager doesn’t care about interest payments… but they care A LOT about **RISK**.”

To control the creation of Reckless Debt at the source, it can be prudent to have a blessed set of technologies everyone at the company uses. Google maintains a list of “Official Languages” Googlers can use, with dedicated language infrastructure teams to support them. When you **use a standardized toolset** and only allow yourself limited “innovation credits” to experiment with new technologies or patterns, you have less of an excuse to cut corners. Everything is familiar and you can even **build your own tooling** to make adhering to code standards easier.

Even with all these systems and policies in place, Reckless Debt will no doubt arise in your codebase. You would do well to have a policy written down somewhere for identifying and prioritizing this. Use [Hashicorp’s Technical Debt policy](https://guides.hashicorp.now.sh/general-code/tech-debt#what-if-you-discover-technical-debt) if it helps. This not only serves as an approved process for you and your team to follow, it is also a contract that you can have with management and other stakeholders, who might be inclined to brush aside issues where they don’t feel *immediate* pain.

<a id="mentorship-allyship-sponsorship"></a>

## 6.4 Mentorship, Allyship & Sponsorship

**“Individual Contributor” is a misnomer** when it comes to being a Senior Developer. There’s nothing individual about it - virtually every company expects their Senior Devs to be mentors for their Juniors and force multipliers for their teams.

You might be the smartest person in the company. You might have the deepest knowledge, write the best code, crush tickets faster and cleaner than anyone else in the history of programming. **It doesn’t matter if you cannot scale yourself**. If you hoard all the knowledge and don’t mentor and collaborate, you are only as useful to the company as an external hired agency.

Listen to [the true story of Rick](https://www.freecodecamp.org/news/we-fired-our-top-talent-best-decision-we-ever-made-4c0a99728fde/), a genius developer who did great work but also became a huge bottleneck and refused to accept any systematic remedy. He was an individual contributor, alright. He contributed the company’s greatest problems, and was fired.

**The best way to be a 10x developer is to teach 10 people what you know**. Spend time making sure that engineers who are unfamiliar with the tech or processes not only understand what they are doing, but also why they are doing it. “Teach them to fish” is a mandatory skill as a Senior Engineer, and that requires having both patience and a perspective of investment in the rest of the organization. You should come to preach [Apprenticeship Patterns](https://www.oreilly.com/library/view/apprenticeship-patterns/9780596806842/) as much as you do design patterns. Once they are capable, have them do the same. Encourage a knowledge sharing culture. **Senior engineers lift the skills & expertise of those around them.**

Part of the way you will do this is to **Write, A Lot** ([Chapter 18](23-write-a-lot.md)). This scales your experience across people and time. Just like you document your own code, you should document your own “API” (for example, by writing a personal README) and as much context and learned experience as you can articulate.

As someone with a senior title, you have a lot of power to call out unconscious and systematic bias toward underrepresented minorities in your company. **Be an ally** – our industry has tremendous *diversity debt* accumulated over the past half century and this is hurting us and society at large *now*. You don’t have to be “super woke” to recognize this simple fact. Unintentional sexism and racism happens from the big things like hiring pipeline, promotion, and project distribution, right down to smaller things like code review and speaker representation.

You might agree this is a problem but view this as “not my job”. This severely underestimates your power and therefore your responsibility to effect change within your own circle of influence. **It *starts* with you**. If we want our industry to be better in our lifetimes, we need to play an active role, instead of waiting on some “D&I initiative” to magically fix it for us.

A great list of five things you can do to help, [from Karen Catlin of Better Allies](https://medium.com/@betterallies/5-things-allies-can-do-to-sponsor-coworkers-from-underrepresented-groups-266cd512e289):

- Speak their name when they aren’t around
- Endorse them publicly
- Invite them to high-profile meetings
- Share their career goals with decision-makers
- Recommend them for stretch assignments and speaking opportunities

Mentorship and Allyship is great, Sponsorship is even better. Talk is cheap - take an active role in opening doors for underrepresented people! [Lara Hogan](https://larahogan.me/blog/what-sponsorship-looks-like/) and [Samantha Bretous](https://www.samanthabretous.com/blog/black-women-equal-pay-day-heres-how-you-can-help/) have great advice on how to be a sponsor, but it is up to each of us to *live* this advice. When you actively sponsor someone up to a position of influence, the effects of that can ripple out for decades, because they can then turn around and sponsor others.

It’s important to not let the title get to your head. You *are* still junior in some things. You do still have things to learn. People junior to you can still tell you things you don’t know. You are as liable to the same [cognitive biases in software development](http://smyachenkov.com/posts/cognitive-biases-software-development/) you spot in others. Stay humble, [stay hungry, stay foolish](https://www.youtube.com/watch?v=UF8uR6Z6KLc).

> “In every man there is something wherein I may learn of him, and in that I am his pupil.” *- Ralph Waldo Emerson*

<a id="business-impact"></a>

## 6.5 Business Impact

> The most valuable engineers are the ones who habitually view their work through the lens of what the business needs to succeed. Which is a skill you have to practice and foster and cultivate, just like any other. *- [Charity Majors](https://twitter.com/mipsytipsy/status/998075428169383937)*

The final element that everyone expects out of Senior Engineers is having some sense of the “Bigger Picture”. People are usually vague on what they mean by that, but by and large, they mean having a sense of where your code and systems fit into the broader context of how the company makes and spends money.

**Outcomes over Features**. As a Senior Engineer, you realize that it doesn’t matter if you deliver the perfect feature if a confounding factor prevents the user from seeing the desired outcome. **Requirements that are given or agreed upon can be wrong**.

If Junior Engineers are hired to find the right answers, then Senior Engineers should constantly be on the watch to **ask the right questions**. Your communication skills, especially your writing skills, are essential here to clarify and push back with tact. Time spent on ensuring everybody has the same definitions of terminology, and shares the same context on desired goals, can save 100x that amount of time down the line, when code is already written. This concept is called [Shift Left](https://www.infostretch.com/resources/white-papers/shift-left/):

> IBM Research also looked at the relative cost to correct bugs and defects based on when in the software development lifecycle they were identified and resolved. The study showed that defects identified and resolved during the Requirements and Design phase of development are **60-100X less expensive to fix** than those discovered and fixed after product release. (Source: [Infostretch](https://www.infostretch.com/resources/white-papers/shift-left/))

![Bar chart showing relative defect-resolution time growing from 1 unit at requirements to 5 in design, 10 in coding, 25 in integration testing, 50 in acceptance testing, and 150 in production.](../images/file6.jpg)

*The rising cost of fixing defects later*

In fact, the **strategic saying of No** can be your single most valuable action. Having made similar mistakes before, you are able to anticipate potential problems. Contributing in this way is often even better than suggesting an immediate solution. Sometimes, this goes as far as **redesigning your own job** if you realize you are not working on the right thing. If as a Junior Dev your goal was to fit in, as a Senior you have the power to stand out when it matters.

> “I’m as proud of what we **don’t** do as I am of what we do.” - *[Steve Jobs](https://www.forbes.com/sites/carminegallo/2011/01/04/the-7-success-principles-of-steve-jobs/)*

Awareness of your impact does extend beyond business toward your industry and your community. If we believe that technology is powerful, then we must also believe that the people who wield it have a responsibility for that power. The medical industry has the [Hippocratic Oath](https://en.wikipedia.org/wiki/Hippocratic_Oath), commonly interpreted as “First do no harm”. The closest version we have is “the Computer Lib Pledge” articulated by tech pioneer [Ted Nelson](https://en.wikipedia.org/wiki/Computer_Lib/Dream_Machines) in 1974’s [Dream Machines](http://dreammachin.es/):

**The purpose of computers is human freedom.**

**I am going to help make people free through computers.**

**I will not help the computer priesthood confuse and bully the public.**

**I will endeavor to explain patiently what computer systems really do.**

**I will not give misleading answers to get people off my back, like “Because that’s the way computers work” instead of “Because that’s the way I designed it.”**

**I will stand firm against the forces of evil.**

**I will speak up against computer systems that are oppressive, insulting, or unkind, and do the best I can to improve or replace them, if I cannot prevent them from being bought or created in the first place.**

**I will fight injustice, complication, and any company that makes things difficult on purpose.**

**I will do all I can to further human understanding, especially through the new visualizing tools of interactive computer graphics.**

**I will do what I can to make systems easy to understand, interactive wherever possible, and fun for the user.**

**I will try not to make fun of another user’s favorite computer language, even if it is COBOL or BASIC.**

<a id="recommended-reading"></a>

## 6.6 Recommended Reading

Continuing on the Individual Contributor track beyond Senior Dev is out of scope for this book, but I can refer you to some resources to get you started:

- The [Hacker Laws repo](https://github.com/dwmkerr/hacker-laws) on GitHub
- Shreyas Doshi’s [7 biases of Product Teams](https://www.linkedin.com/pulse/why-products-dont-succeed-7-biases-product-teams-shreyas-doshi/)
- Alan Perlis’ [Epigrams on Programming](http://pu.inf.uni-tuebingen.de/users/klaeren/epigrams.html)
- Yan Cui’s [Breaking the Senior Developer Ceiling](https://dev.to/theburningmonk/breaking-the-senior-developer-ceiling-bj2)
- Keavy McMinn: [Thriving on the Technical Leadership Path](https://keavy.com/work/thriving-on-the-technical-leadership-path/)
- John Allspaw’s [On Being a Senior Engineer](https://www.kitchensoap.com/2012/10/25/on-being-a-senior-engineer/)
- Tom Limoncelli: [What makes a sysadmin a “senior sysadmin”?](https://everythingsysadmin.com/2012/09/seniorsysadmins.html)
- Will Larson’s book and interviews on Staff Engineering: <https://staffeng.com/stories>
- Hacker News on [getting promoted to Architect](https://news.ycombinator.com/item?id=23152092)
