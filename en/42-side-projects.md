# 37 Side Projects

Side Projects aren’t necessary to succeed in this industry, but they offer a huge advantage for your learning and career development. I make a **strong** recommendation that, if at all possible, you **have one or two side projects you are constantly shipping**.

<a id="why-side-projects"></a>

## 37.1 Why Side Projects?

**Learn better**. All side projects are forms of applying what you learn. It’s amazing how much you learn when you try to **use** what you have learned in theory. You quickly find the holes in your understanding. You learn what is true and what is marketing BS. You learn that not everyone knows what they’re talking about, despite sounding smart. And of course **you remember what you use** a whole lot better.

**Breakable Toys**. The book [Apprenticeship Patterns](https://www.oreilly.com/library/view/apprenticeship-patterns/9780596806842/ch05.html#breakable_toys) popularized this way of viewing side projects. Many software developers work in an environment where the consequences of failure are high. But experience is built upon failure. Exceptional progress can only be made when exceptional risks are safe to take. By working on smaller projects outside of work, you have a way to experiment and make mistakes, without the usual consequences. **You can get past Hello World quicker** with a Breakable Toy. When you encounter a new way to do something, like a new library or framework, you can put it into your side project to see how it feels in a nontrivial use case you know well. When your colleagues ask for your opinion on certain technologies, you’re no longer making a decision based on docs or marketing, you can assert some authority from actually having used it in something “real.”

> Examples: Both Kent C. Dodds and Adam Rackis maintain bookshelf apps ([Kent’s](https://github.com/kentcdodds/bookshelf), [Adam’s](https://github.com/arackaf/booklist)) as breakable toys - must be something about avid book readers! If learning a language, [Vincent Prouillet notes](https://www.softwaresessions.com/episodes/creating-static-sites-in-rust-with-vincent-prouillet/) that creating a static site generator is a great side project because of all the functionality needed.

**Prototyping new things**. You don’t just have to work on apps. You can try [building your own X from scratch](https://github.com/danistefanovic/build-your-own-x), or creating a “Lite” version of something you already use. People often learn so much from building a “Lite version” of their main app or tool that they end up applying it to their actual work, like Dominic Gannaway did with [Inferno.js](https://github.com/infernojs/inferno) (now he is on the React core team), or [Zack Argyle building a Pinterest PWA](https://medium.com/pinterest-engineering/a-one-year-pwa-retrospective-f4a2f4129e05) at a company hackathon and convincing the CEO to switch the real Pinterest site over to a PWA (now he manages the React Native team). Google used to be famous for its 20% rule, which spawned amazing side projects like [Gmail, Chromecast, and AdSense](https://twitter.com/roxinekee_/status/1247895314150744065) (worth billions of dollars).

**Practice Shipping**. Shipping is a whole other discipline than coding. When you ship code at work, you are doing the shipping equivalent of **bumper bowling**. The system is set up to not let you fail as much as possible. You have coworkers and bosses around you to help you decide what to do, when to do it, how to market it, what your budget is, what *not* to do. When you ship, your coworkers are obliged to pay attention. **None of this true in real life**. When you work on side projects you practice all the other noncode aspects of coding that make your code *matter*: decision making, prioritizing, marketing, documenting. If you dream of founding a startup someday, you should practice these skills before you start relying on them for a living. If you are a Junior Engineer looking to grow to Senior, understand that one of the few things everybody identifies as a key quality of a Senior Engineer is the ability to independently execute. Act for the job you want.

**Permissionless Improvement**. The other thing about Side Projects is that nobody can tell you no. As long as you don’t give away company secrets, you can usually work on whatever you want. The danger with company laddering, however well intentioned, is that it puts a cap on your career progression, tuned to a theoretical expectation of an average engineer. But you are **not** an average engineer. You’re reading this book in your free time for crying out loud! If you are feeling undervalued or artificially limited at work, your side projects are an outlet where you can put your full awesome on display. You shouldn’t have to keep your project a secret: If you have a supportive manager, they will not only recognize that you are trying to stretch your wings, but actively encourage you and give you resources. A manager that is afraid of you improving yourself shouldn’t be your manager at all. Which leads us nicely to….

**Resume Builder**. Side Projects should never be a required part of any job application, but it usually helps to show that you can work independently and that you are passionate and curious about technology. Your current job might work on some legacy technologies for good reason, but if you want to switch jobs to work on a newer tech stack and have no experience in that stack, it can be a resume **saver** to have a Side Project that demonstrates you have built something nontrivial with the stack you want to work with. Of course, some people take this too far and do **Resume Driven Development**. In practice, I find that this is more often a criticism by bitter Reddit trolls than actual dev behavior. If you are pursuing a career in Infosec, [getting bug bounties on BugCrowd and HackerOne](https://danielmiessler.com/blog/build-successful-infosec-career/#bounty) are excellent resume items.

**Improve your productivity**. Your Side Project can be a dev tool that makes you more efficient at work. This can often be the **best** kind of side project to do, because **the Side Projects you learn the most from are the Side Projects you use**, plus it saves you valuable time at work. Think expansively of the entire range of tasks you do - from things you do 50 times a day to things you only do once a month. [Randall Munroe of xkcd](https://xkcd.com/) has a great chart that does the math on [how much time you should invest in automating tasks](https://xkcd.com/1205/):

![XKCD table showing how long an efficiency improvement can take before it exceeds five years of savings, based on task frequency and time saved per occurrence.](../images/file33.png)

*Is it worth the time? XKCD 1205*

**User Empathy**. Your Side Project can often put you in the shoes of your company’s end user. As an employee, you can usually try it for free. Since you build the product, you might think you understand it intimately - until you actually try to use it as a user. Suddenly all the bug reports become *real*. Suddenly the bad design decisions *matter*. Suddenly documentation and good copy are critical, rather than a chore.

**Making Money**. If your Side Project makes money, you suddenly gain options. You don’t have to go all [Pieter Levels-level Indie Hacker](https://www.indiehackers.com/podcast/043-pieter-levels-of-nomad-list), but a little passive income on the side never hurts. But if it ends up going unexpectedly well, as happened for devs like [Taylor Otwell](https://twitter.com/mijustin/status/1118143652943945728?lang=en), [Mike Perham](https://www.indiehackers.com/podcast/016-mike-perham-of-sidekiq), and [Anne Laure](https://www.indiehackers.com/podcast/133-quick-chat-with-anne-laure-le-cunff), you now have unlimited upside. Mikael Cho ended up pivoting his entire business to [his side project, Unsplash](https://www.freecodecamp.org/news/the-unsplash-formula-how-crew-went-from-almost-broke-to-getting-5-million-visitors-ec4db8e7d6cd/). When you work, you are renting out your time. When you do a Side Project, you own equity. Rich people own equity. Be like rich people. Your project also serves as a good **BATNA** (see the **Negotiation** chapter, [Chapter 31](36-negotiating.md), for more) - when negotiating your next role.

> A brief note on potentially money making projects: **Be careful of IP Assignment**. Most developers sign a “[proprietary invention agreement](https://www.joelonsoftware.com/2016/12/09/developers-side-projects/)”, which may range from “we don’t care what you do in your own time” to “we own you 24/7”, and may be variously unenforceable depending on what jurisdiction you are in. Negative outcomes may range from getting fired (though it worked out for [Reilly Chase](https://twitter.com/_rchase_/status/1214534938441273344) - always good to have options!) to the company claiming they own your project (!). Try to make clear what the acceptable boundaries are - this is easier if you don’t keep your project a secret from your manager. Common sense rules apply. Don’t directly compete with or clone your employer’s products. Get explicit permission if you need to work on it during work hours. Don’t use company equipment to make your project (just for avoidance of doubt down the line).

**Productive Fun**. Don’t forget you can work on things simply because it is fun. You don’t need a better reason than that. However there is a difference between passive fun (leaning back, watching Netflix, reading) and productive fun (making, experimenting, failing). Most people are extremely imbalanced in their Consume:Create ratio - correct it with a fun Side Project!

<a id="code-life-balance"></a>

## 37.2 Code-Life Balance

Be wary of burnout. If you code at work and code for fun, you are burning the candle at both ends. It’s fine if you have a long wick, just recognize that even you need some days off. You are building a career, not running a short sprint. And excelling at your career can be meaningless if it comes at the cost of health, family, and friends.

You are a developer, but you are also more than a developer. Your Side Project does not have to be writing more code, it can be code-adjacent, or just nothing to do with code at all. You can still experience a lot of the benefits enumerated above.

<a id="project-ideas"></a>

## 37.3 Project Ideas

Some project ideas for you to think about:

- **Work on your own open source library**. This is a common one for developers because the risk is low. But the reward is often low too. It is usually unpaid work and a maintenance burden. But it can help you be more productive at work or get some conference/networking opportunities, while giving back to your community. Don’t forget that you can clone existing open source apps as well! ([Chapter 10](15-open-source-apps.md))
- **Open Source your Knowledge**. See [Chapter 13](18-open-source-knowledge.md)!
- **Contribute to your local meetup/community/nonprofit**. Your valuable skills can be put to great use helping out on projects that other people need and cannot make. Many developers got their start in web dev making a site for their band. Everyone needs a site!
- **Build your Portfolio or Blog**. A portfolio or blog is a project too - spend a bit of time every year making sure your online profile is updated to reflect your latest skills and interests. See **Marketing Yourself** ([Chapter 39](44-marketing-yourself.md)) for more. Other forms of content are also interesting: running a podcast, newsletter, livestream, or YouTube channel - but know that they are higher effort and bigger commitments.
- **Teaching**. If you want to make your first money in the content creation game, there can be no better place to start than a platform like Egghead, Frontend Masters, Pluralsight, or LinkedIn Learning. They will give you the resources you need to record your first lessons, market them for you to their existing audience, and take care of payments. All you need to do is create compelling content.
- **Writing a Book**. If you’re feeling particularly adventurous and your blogging/other content has seen some good results, you can also go for writing and selling your first book. You’re looking at the result of one such Side Project!
- **Closed Source Side Hustle**. You can also create and operate an app for money. This is basically a full-on Side Hustle, and involves the highest level of responsibility and support because you have recurring customers. To get ideas you can check out [Ideaswatch](https://ideaswatch.com/), or you can simply look for problems to solve at work. Dylan Feltus saw a need for a feature request tracker at his company, so he built NextPlease.io, and [his own CEO is a now proud customer](https://twitter.com/nathanbarry/status/1247893869045276681).

<a id="project-advice"></a>

## 37.4 Project Advice

**Start small and break it up**. The biggest mistake people make when they’re doing a Side Project is they start too large. They try to build a massive project that solves 100 different problems they see in the world, rather than something that does one thing better. When you let the project scope blow up, you become unable to finish it. Repeat this too many times, and you start thinking that **you** are the problem - that you are the type of person who doesn’t finish projects. Don’t let yourself get there. Beware the yak shave and jealously guard the scope of your project. [It’s OK for your open source library to be a little bit shitty](https://news.ycombinator.com/item?id=23208779).

**Pick constraints**. Scott Young decided he would go through MIT’s four year computer science curriculum (all of it, no cut corners) in 1 year. This is [how he frames the MIT Challenge](https://www.scotthyoung.com/blog/2013/07/09/side-project/) that made him famous:

> A good rule of thumb is that a project should have at least three constraints: **scope, content and mission**. Scope means you constrain the project to be only a **certain amount of time or a clearly defined size**. Content means what you’re actually going to do—I chose exams and programming for my MIT Challenge, but I could have gone with something different (say a research project). Mission means you **narrowly pick what your project stands for,** which then lets you make cuts more easily when things start to grow.

One such useful constraint is to decide up front whether your project is about shipping a new product or about learning a new technology. Don’t let yourself do both. You can also put a time limit and take dedicated time off for this project. Ben Orenstein reserved his Side Projects for short, one week “[Codecations](https://thoughtbot.com/blog/you-should-take-a-codecation)”, which gave him the skills and confidence to strike out and found his own bootstrapped startup. However, **don’t limit your projects to things you already know**. It is good to practice having to learn on demand too. If you only stay within your comfort zone, you never really grow.

**Consistency and Momentum are King**. A project that you leave for too long gathers dust and dies. It’s easy to look at that project you haven’t touched in a week and say you’ll get back to it next week. Then a month. Then a year. **Making a regular commitment** that you don’t break helps you see forward momentum on this project, and helps others see it too so that they know that they can keep cheering you on. When your friends check in on you you’ll have something positive to report, instead of the awkward “yeah I haven’t got any updates”.

**Have an end date**. Projects that drag on forever cause guilt due to their incomplete state. Having no end in sight can be strangely demotivating, even if you are doing it for fun. Being able to get closure and move on frees you of responsibility so that you can tackle the next thing. Define “**Good Enough**” up front, and don’t let your scope expand when you get there.

One great “forcing function” for you to ship your project and get closure is to **commit to giving a live demo or talk** at a meetup or some other event in the near future. *Not everyone responds well to this kind of pressure!* But it works for chronic procrastinators like me.

> “Fixed deadline, negotiable scope” has to be the most underrated pattern in product management. It’s the secret to shipping. *- [Ryan Singer](https://twitter.com/rjs/status/650875194345697280)*

**Check Multiple Boxes**. In [Sarah Drasner’s timeless post on Prioritizing](https://css-tricks.com/prioritizing/), she advocates picking projects based on whether it helps to fulfil multiple goals at once. If you have four areas of concern, like community, mentorship, money, and personal fulfilment, then picking a project at the intersection of two or more of those areas can have higher mileage for your time. I have four that you can use:

- Project benefits you personally (money, network, etc)
- Project is one you enjoy/get excited about
- Project benefits people you love/care about (can be broader community)
- Project brings in my domain knowledge from prior hobbies/interests (e.g. finance, fiction, games, movies)

> When I think about the best project choices I have made, I tend to think about **winning even if I fail**. What that means is I’m choosing my projects based on the skills and relationships I develop that can transcend or persist after that project. *- [Tim Ferris](https://www.youtube.com/watch?v=wCPbPMRNnvk)*

<a id="further-inspiration"></a>

## 37.5 Further Inspiration

Here are some life changing side projects that people have shipped and that you could do:

- [Jennifer Dewalt](https://jenniferdewalt.com/) shipped 180 sites in 180 days while learning to code, and now is technical cofounder of a YCombinator-backed startup.
- [Jessica Hische](http://www.dailydropcap.com/) practiced design by shipping one drop cap a day every day since Sept 2009.
- [Niklas Göke](https://fourminutebooks.com/) built a massive audience writing one book summary a day from 2016.
- [Casey Neistat put up a daily vlog for 550 days](https://campfirelabs.co/blog/2019/1/8/the-art-of-pitching-how-i-got-published-in-the-atlantic) and became “one of the Internet’s most famous celebrities”.
- [Kate Bingaman](https://www.katebingamanburt.com/daily-purchase-drawings) practiced illustration by drawing something she purchased everyday from 2006 to 2014.
- [Michelle Poler](http://100dayswithoutfear.com/) decided to get over fear by spending 100 days facing her fears. This kick-started her motivational speaking career. [Jia Jiang](http://rejectiontherapy.com/100-days-of-rejection-therapy/) did the same with rejection.
- [Megan Gebhart](https://www.amazon.com/52-Cups-Coffee-Megan-Gebhart/dp/150060206X) couldn’t decide what she wanted to do, so she decided to have a cup of coffee with a different person every week for a year.
- Both [Pieter Levels](https://levels.io/12-startups-12-months/) and [the Shooting Unicorns duo](https://medium.com/shooting-unicorns/were-shipping-12-passion-projects-in-12-months-74903671cd4d) decided to do 12 projects in 12 months, and both didn’t complete it because they found something so successful that it became their full time gig.
- This book was shipped by writing 2-4000 words every day from April 10th to June 1st 2020.

Of course, entire companies have emerged out of side projects, from Slack ([offshoot of a failed MMORPG](https://techcrunch.com/2019/05/30/the-slack-origin-story/)) to Apple ([a side project of an Atari employee](https://www.acquired.fm/episodes/atari-with-nolan-bushnell)).
