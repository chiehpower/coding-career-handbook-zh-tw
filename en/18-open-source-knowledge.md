# 13 Open Source Your Knowledge

**Open Source Code** wasn’t always the norm.

The Unix operating system was created in the 1970s and freely licensed to academic and business institutions for a decade, before Bell Labs decided to charge for it as a proprietary product. Frustrated with this, Linus Torvalds created and released Linux in 1991. Today, 97% of web servers run Linux.

Similarly, most software you use today is mostly open source. The expectation is that **the open source alternative to a closed source codebase will eventually win**:

- [PostgreSQL has superceded Oracle in every dimension from features to developer experience, on a fraction of the budget.](https://news.ycombinator.com/item?id=22768834)
- Anders Hjelsberg, creator of Turbo Pascal, Delphi, J++, C# and TypeScript, now says [no language will be closed source ever again](https://www.youtube.com/watch?v=jmPZztKIFf4). Can you imagine having to pay a company just to use a language today?
- Even in proprietary application code, 97% of it is open source libraries and components, [according to npm](https://blog.npmjs.org/post/173260195980/announcing-npm6).

**What happened to Code is happening to Knowledge.**

<a id="open-knowledge"></a>

## 13.1 Open Knowledge

We can all do more to share knowledge openly. **Open Knowledge** is polished, highly produced information shared in public - books, blogposts, cheatsheets, talks, libraries, and, increasingly, data, which the [Open Knowledge Foundation](http://okfn.org/) promotes.

In my former Finance career, everything I did was property of my fund, and we never shared our insights to advance the industry. This arises from a Zero-Sum view of value creation. It’s a shame - I did some of the best work of my life in that job, and it is trapped in some mailbox somewhere and nobody will ever see it again. Not even me.

The Tech Industry is fundamentally more open. This is *wonderful*. Now we not only share most of our secrets, we can get up on stage and tell our peers about it, and get rewarded for it! Every company understands the value of blogging, and we often even give away our *code*.

But even this is a highly choreographed, high-barrier-to-entry process. Open Knowledge (for example, a technical book) is usually produced as a heavy lift, by one person or group of people, and it has a finite release date after which the released knowledge can be assumed to gradually decay in relevance over time.

<a id="open-source-knowledge"></a>

## 13.2 Open Source Knowledge

How **Open Source Knowledge** differs from Open Knowledge is it’s link-rich, collaborative nature.

**Open Source Knowledge** wasn’t always the norm. We used to have door-to-door Encyclopedia salesmen, who sold us giant sets of books that contained Everything There Was To Know on Earth. Then computers happened, and I remember being awed that all the knowledge on Earth could fit into a single Microsoft Encarta CD-ROM.

Of course we know what happened next - Wikipedia came along and obsoleted all commercial encyclopedias with sheer breadth, then depth - on a shoestring, nonprofit budget. It was released in 2001. By 2005, the prestigious journal *Nature* found it comparably accurate with Encyclopædia Britannica. By 2018, Google, Facebook and YouTube began to combat fake news by linking to Wikipedia articles.

**“Citations needed” is a fundamental requirement of Open Source Knowledge.** Wikipedia isn’t credible in and of itself - it derives credibility from linking to credible sources. This is wonderful - it allows the reader to check their sources, while still making information more accessible by synthesizing it for a specific point of view. This is a fundamental innovation on the encyclopedia, that takes advantage of the #1 feature of the Web: Hyperlinks.

Wikipedia isn’t without its problems. But it’s ability to leverage collaboration and crowdsourced knowledge has produced great value for society - and for authors and curators of individual articles. **We should let a thousand Wikipedias bloom.**

Open Source Knowledge is spreading in software, too. This should seem obvious - Code is just one materialization of all Knowledge. You may be familiar with one of [the Awesome repos inspired by Sindre Sorhus](https://github.com/sindresorhus/awesome). Or perhaps you’ve read great documentation via a [Gitbook](https://www.gitbook.com/). And more recently, code livestreaming via Twitch and YouTube is on the rise. You can even start a business off of this - Nomadlist started life as a [simple open source Google Sheet](https://docs.google.com/spreadsheets/d/1zlKo3f_qMPA4I5OCI1oIwNxoSCtPTJtOgG8lEwViSg0/edit#gid=385172494).

<a id="personal-anecdote"></a>

## 13.3 Personal Anecdote

Open Source Knowledge has had a profound impact on my own career. I tell you this not to promote my own work, but to give you the most genuine endorsement of this idea that I can offer.

On the first day of my first job as a developer, my tech lead casually mentioned that we’d be using React with TypeScript, and it wasn’t up for debate. I had never used TypeScript before. So a forced introduction to TypeScript began. I read through the TypeScript docs, and they ranged wildly from very basic (assuming no ES6 knowledge) to very advanced (assuming extreme facility with generic types), with no mention at all of accommodations needed for React. The React docs had even less to offer.

So I [started my own cheatsheet](https://github.com/typescript-cheatsheets/react-typescript-cheatsheet/) of tips and tricks, purely for React developers who needed to add TypeScript to their repertoire, aka me.

It turned out there were a lot of people like me - the repo stands at 12k stars as of time of writing. I definitely got lucky there - but I’ve extended this approach to cover everything else from [React Suspense](https://github.com/sw-yx/concurrent-react-notes) to [Design tricks](https://github.com/sw-yx/spark-joy/) to [Node.js CLI’s](https://github.com/sw-yx/cli-cheatsheet) and it works for me just the same. The “README in a Git Repo” thing isn’t the only way to do Open Source Knowledge, but it is a damn good one.

<a id="why-open-source-your-knowledge"></a>

## 13.4 Why Open Source YOUR Knowledge

Open Sourcing Knowledge is *not* an act of pure altruism. Even if not a single soul sees it, the act of organizing your knowledge and writing it down solidifies it in your head. But you need not remember everything - your repo is a Second Brain that can store and search infinitely more information than you can. In this limited sense, there’s no difference whether this knowledge is private or public - except that it’s nice to be able to punch in a few terms to Google and find your own notes!

Of course, it is a short step to helping beginners too. Because you were recently a beginner yourself, you can explain things at an accessible level, and arrange topics in logical introductory order (whereas an expert might be too far away from the basics to relate).

The unexpected benefit comes when your Open Source Knowledge starts being useful to people who know **more** than you. Experts are *always* busy with a million things, and get more opportunities and requests for help than they can handle. You’re effectively building a resource they can point people to. Now they are incentivized to help you be the best resource, for example, by fixing mistakes and holes in your Open Source Knowledge. In this way I’ve been taught TypeScript by experts from AirBnb, Artsy, Paypal, and the TypeScript core team, for free.

Other reasons to open source knowledge:

- It is a Friendcatcher ([Chapter 43](49-friendcatchers.md)), a great starter form of leveraging your time.
- It **slowly** grows your network, expertise and association with the domain - the expectations are low, and your work is open for all to see, so you never feel like you have to be an overnight expert. But it grows with you, so once you *do* know a lot, you will have built up a wealth of credibility and the resources to back it up.
- It is **living** - it is never “done”, and has the advantage of always being up to date compared to more highly produced pieces of work.
- It has a **Big L** ([Chapter 42](48-big-l-notation.md)) of `L(PN)`, and possibly more if you spark a self-sustaining community.
- **It is easy and permissionless**. Anyone can livestream, or tweet, or write markdown in a repo. Unlike speaking at a conference or publishing an O’Reilly book, you don’t need anyone’s permission to get started.
- It can be **repurposed for anything**. Because you’ve laid down all your sources **Mise en Place** ([Chapter 36](41-mise-en-place-writing.md)) style, you can adapt that to creating a talk, a workshop, a blogpost, a library, or anything else based on your needs. You will find that Open Source Knowledge has a longer useful life than any Open Source Code you write.

<a id="tips"></a>

## 13.5 Tips

Some tips for doing it well:

- **Optimize for Copy and Paste** - the most immediate value you can provide to yourself and others is to offer copy-and-pasteable examples. Make the examples clearly self-contained, well annotated, and made for Copy and Paste.
- **Help others help their friends** - when people look good by linking to your work, you look good. So be timeless, don’t add junk like ads and random jokes.
- **Add an Open License** - just like you should license your code, make explicit that people are welcome to read, contribute, and fork your accumulated knowledge, and what attributions you require.
- **Look out for under-served community needs**. Just like with any venture, it is not a requirement that you be the first or only attempt to do something. But it can help you get initial traction. The intersections of two domains are usually under-served. This helps your effort be **Tractable** (don’t bite off more than you can chew) and **Resonant** (do people say “Hell yeah! I wish I’d seen this when I started!”)
- **Structure is as important as Content**. Your role is as much organizing information as it is providing information. Everything down to the relative length of sections, the structure of headings, and even what *not* to include, is worth paying attention to.
- **Ask for Specific Help**. If you have known gaps in your knowledge, ask for help there rather than ask for general help. It may or may not come, but at least you stand a higher chance. *The world punishes the vague wish and rewards the Specific Ask*.
- **Internal OSK**. Not all information should be public. But you can still do extremely well open sourcing knowledge internally in a company.
