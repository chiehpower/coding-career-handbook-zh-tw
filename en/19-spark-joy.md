# 14 Spark Joy

**Your work should spark joy.** Therefore, you should get very good at adding sparks of joy in your work.

This may seem like a really weird principle to have in a book about coding careers. But it can add so much value and impact to your work, disproportionate to the amount of effort spent, that it had to be included.

<a id="what-is-sparking-joy"></a>

## 14.1 What is Sparking Joy?

[Marie Kondo’s 2019 Netflix series](https://en.wikipedia.org/wiki/Tidying_Up_with_Marie_Kondo) swept the zeitgeist with the idea that we should declutter by getting rid of everything that doesn’t *tokimeku*, translated as “Spark Joy”.

While we are used to this idea from the perspective of the consumer, the principle cuts equally the other way as well. We live in an **Age of Abundance**, which is also an **Age of Noise**. We creators, producers, and developers should all think about how to make our work “spark joy” - lest it be “Marie Kondo”-ed away like everything else.

“Spark Joy” is hard to define, because it is exactly as precise as the human emotion of “Joy”. But in embracing that vagueness, we understand that **people are primarily not rational** - not in what we are drawn to pay attention to, nor what we decide to use, nor what we choose to talk about. We might have perfectly good *rationalizations* of why we like something, but often the real reason can reach deep into the subconscious.

> “I’ve learned that people will forget what you said, people will forget what you did, but **people will never forget how you made them feel**.” *- Maya Angelou*

<a id="why-it-works"></a>

## 14.2 Why It Works

Look at this group of tomatoes:

![A single ripe red tomato stands out among dozens of tightly packed unripe green tomatoes.](../images/file10.png)

*One red tomato in a sea of green tomatoes.*

Your eye went straight to the red tomato. We notice when things stand out. This is known as [the Von Restorff Isolation effect](https://en.wikipedia.org/wiki/Von_Restorff_effect) - when multiple similar objects are present, the one that differs from the rest is most likely to be remembered. And **what we remember is what we value**.

You’ve seen Von Restorff at work all over the Internet:

![Four-column pricing table with the Small Business plan elevated, shaded, and marked Recommended between the Growth, Startup, and Enterprise plans.](../images/file11.png)

*A pricing page with one plan highlighted*

You can’t help it, your eye goes straight where they want it to go.

In the same way, you should want your work to stand out in the memory of everyone from your colleagues to your potential customers. Because you’ve given them something remarkable to hinge on, they can then become your biggest advocates.

Sparking Joy isn’t just about standing out, though: so long as your work evokes good vibes with people, they’ll associate you with positive emotions.

In the same way that [Broken Windows can encourage further crime](https://en.wikipedia.org/wiki/Broken_windows_theory), having examples of excellence in your work causes the reverse effect, which has been called [the Aesthetic Domino Effect](https://www.itdp.org/2019/08/20/what-is-the-opposite-of-broken-windows/). Putting sparks of joy in your work shows people you care and inspires other people to do the same.

<a id="examples"></a>

## 14.3 Examples

We’ll start close to home, in code, and widen out in concentric circles of opportunities you will come across. This isn’t an exhaustive list; it is just meant to give some inspiration for how you can Spark Joy with the things you do day-to-day.

<a id="sparking-joy-in-code"></a>

### 14.3.1 Sparking Joy in Code

> Hell is not understanding my own code. *- [Kyle Simpson](https://fronteers.nl/congres/2014/sessions/kyle-simpson-choose-your-own-js-adventure)*

Code is read more than it is written. If your code isn’t a joy to read, then it will be difficult to use and dreadful to refactor. [Avoid Hasty Abstractions](https://kentcdodds.com/blog/aha-programming/) as much as possible. We constantly need reminders to avoid Code Complexity:

- from [Fred Brooks warning us about Accidental Complexity](https://en.wikipedia.org/wiki/No_Silver_Bullet), to [Rich Hickey exhorting us to decomplect](https://www.infoq.com/presentations/Simple-Made-Easy/)
- from Bob Martin teaching us to write [Clean Code](https://www.amazon.com/Clean-Code-Handbook-Software-Craftsmanship-ebook/dp/B001GSTOAM) to Kent Beck teaching us to [write sensible tests for them](https://medium.com/@kentbeck_7670/test-desiderata-94150638a4b3)
- from Sophie Alpert (former manager of React) encouraging us to [facilitate local reasoning](https://sophiebits.com/2020/01/01/fast-maintainable-db-patterns.html), to Dan Abramov showing us to design code that is [Optimized for Change](https://overreacted.io/optimized-for-change/).

Everyone knows naming things are hard - [there are many opinions here](https://www.swyx.io/writing/how-to-name-things/) - if something is too complicated to give a good name to it, you’re probably giving it too much responsibility. Heed your code readability as a code smell.

> Comments explain **why**, Code explains the **how**. *- [Jem Young](https://frontendhappyhour.com/episodes/complex-flavors-complex-systems/)*

**Code comments are a developer communication cheat code.** They don’t have any performance impact (usually!), and can help avoid others [wasting time](https://stackoverflow.com/questions/184618/what-is-the-best-comment-in-source-code-you-have-ever-encountered). Instead of explaining **what** the code is doing, which is often evident from just reading the code itself and liable to go out of date when code is changed, you can try to note **why** some choices were made, or why the “obvious” approach wasn’t chosen, or give an [ASCII art diagram of how the code works](https://github.com/facebook/react/blob/b87aabdfe1b7461e7331abb3601d9e6bb27544bc/packages/react-dom/src/events/ReactBrowserEventEmitter.js). When you anticipate what I’m going to ask as I read your code, believe me, that Sparks Joy.

[According to Sarah Drasner](https://css-tricks.com/the-art-of-comments/) (elaborated in [talk form here](https://www.youtube.com/watch?v=yhF7OmuIILc)), comments can serve these other good purposes as well:

- Clarifying something that is not legible by regular human beings
- Break up chunks of code, like chapters of a book
- Pseudocode to keep the logic straight while writing the code
- Indicating TODOs or what parts of code are OK to refactor
- Serving as a teaching tool to fellow teammates
- Admitting where you got it from StackOverflow

> I think the best written, most elegant code in the world cannot compare even *remotely* to well done, natural language documentation when it comes to **communicating the intention and context of what was built**. How this thing works, why we built this thing. The code can explain what it does and at a technical level how it does it, but it doesn’t **explain the business reasons and impact**, or even some of the other systems that might depend on it… A lot of people underestimate the value *to the doc writer* of having to sit down and write those docs… You might **discover things about what you just built** and realize: “Oh wait, I missed something!” *- [Jared Short](https://www.youtube.com/watch?v=rA4eVtpFnVs)*

**Great error design sparks joy.** Developers often write services and modules to be used by other developers, even from within the same app. Most of these interactions will be governed by some sort of contract, explicitly specified by design documents or an OpenAPI spec or something similar. However, what is usually underspecified is what to do when things go *wrong*:

- A normal error message tells you an error happened somewhere.
- A good error message tells you the local state that caused the error.
- A *great* error message tells you probable causes and how to fix it.
- A *terrible* error design doesn’t show up at all - a silent error.

The quantity of error messages also matter. *Never normalize errors*. Don’t cry wolf. If you train people that they can ignore your errors, they will ignore important errors, and you will get lazy in when and how you error. You can at least have a hierarchy of errors - a simple `info`, `warning`, or `error` hierarchy will usually do, but you can explore [Syslog severity levels](https://en.wikipedia.org/wiki/Syslog#Severity_level) for something more formally designed. Erroring too *eagerly* can also cause a lot of start-and-stop debugging - instead, **make your errors as lazy as possible** - if the program doesn’t absolutely have to stop, don’t. Use a `notify()` function that users can configure to buffer and log these errors.

You might expect these things to be covered in code standards documents. But Code Standards usually address the *minimum* required standards (for good reason, to avoid being onerous). To Spark Joy, we look for opportunities to go above and beyond. One way to be a developer that others enjoy working with is to **write code others enjoy reading and using**.

<a id="sparking-joy-in-prs-and-issues"></a>

### 14.3.2 Sparking Joy in PRs and Issues

**Well crafted PRs and issues spark joy.** Even when you are writing out of frustration in dealing with a problem, the ability to keep your cool, provide context and concise information, and *help them help you* is a boon.

StackOverflow has a good guide on [How to ask a good question](https://stackoverflow.com/help/how-to-ask), but you can also go above and beyond in easy ways:

- GitHub makes it very easy to attach images and gifs to issues, so we should use that wherever appropriate to convey information as that is very high-bandwidth.
- Use an app like [Annotate](https://apps.apple.com/us/app/annotate-capture-and-share/id918207447?mt=12) or [Zappy](https://zapier.com/zappy) to take and annotate screenshots.
- For gifs, the open source [LICEcap](https://www.cockos.com/licecap/) app lets you control everything down to the framerate and recorded screen area. This helps you isolate bugs in motion.
- Sometimes you need longer form commentary than just screenshots or gifs. **Record quick video demos or bug reports** with narration and post it up to YouTube as an unlisted video, and include the link to your report. A five minute effort from you can help resolve a lot of back and forth with the maintainer/potential user of the project.

A lot of GitHub collaboration is asynchronous and faceless. It’s common for people to say they will do something - create a repro, try out a beta, work on a fix - and then never return. Simply **doing what you say you are going to do sparks joy**.

Maintainers can also do a lot to make contributors feel welcome:

- [The All Contributors Bot](https://allcontributors.org/) helps recognize contributions from everyone, even non-code contributions like design, financial support, and docs translations.
- Use a feedback grading system like [Netlify’s Feedback Ladder](https://www.netlify.com/blog/2020/03/05/feedback-ladders-how-we-encode-code-reviews-at-netlify/) or [Conventional: Comments](https://conventionalcomments.org/) to give praise and indicate severity of issue
- When merged PR’s are released, [the semantic release bot](https://github.com/semantic-release/semantic-release) can notify contributors that they can now use their PR as part of the standard distribution!

<a id="sparking-joy-in-docs"></a>

### 14.3.3 Sparking Joy in Docs

The most high impact way a developer can spark joy is in writing good docs. It is the first thing every new user and team-mate reads, and shows that you care about the project.

You don’t have to create a bells-and-whistles docs site for every little project. For most things, a really good README is more than enough - but you can do a lot to “sweat the README”.

**Get straight to the point**. [Place Installation, Examples, and API docs up front](https://twitter.com/DavidKPiano/status/1046833198146228225) and use a [Table of Contents generator](https://github.com/technote-space/toc-generator) to make it easy to navigate. Keep them up to date, and write example code with the understanding that developers will copy and paste while skimming over most of the explanations. Even where copy and paste is not possible, for example when developer keys are concerned, you can show the expected form of the key for people to visually verify they have the right one, e.g. `API_TOKEN= # e.g. MY_API_TOKEN_1234`

> Tip: In the Node.js ecosystem, [`dotenv-safe`](https://www.npmjs.com/package/dotenv-safe) is helpful for enforcing checks that environment variables are specified properly.

Licenses matter in open source. Some legal interpretations don’t allow developers to even *look* at unlicensed code, much less use or contribute to it. Learn the difference between copyright and [copyleft](https://en.wikipedia.org/wiki/Copyleft), and pick a license that reflects your values. More importantly, don’t use software that might compromise your company’s intellectual property. You can use [tldrlegal](https://tldrlegal.com/) to understand licenses, or rely on [approved licenses from the Open Source Initiative](https://opensource.org/licenses). If in doubt, use MIT. It takes seconds to add a license, either through a CLI (`npx license mit`) or [through GitHub’s UI](https://help.github.com/en/github/building-a-strong-community/adding-a-license-to-a-repository). Make it a habit!

CI Badges are associated with quality. It’s tempting to regard docs badges as performative “pieces of flair”, but [an academic study of this phenomenon](https://cmustrudel.github.io/papers/icse18badges.pdf) has actually found that badges with underlying analyses, e.g. displaying build status, issue resolution times, and code coverage are predictive of project quality. [Shields.io](https://shields.io/) makes it easy to set up a selection of great badges. Correlation isn’t causation: this probably has more to do with the kind of maintainer that adds badges than implying that badges cause project quality. But you could be the kind of maintainer that shows they care!

> Side note: Not too many badges! 4-6 badges seems like the sweet spot - any more and [the “Christmas Tree” effect](https://cmustrudel.github.io/announcement/badges) starts showing you are “trying too hard”.

Repo Metadata should also be given proper attention. GitHub allows you to place a description of the project at the top, as well as to place a link. Be sure to put your best oneliner pitch in there, and to link to a live project of the demo! That is literally the first place developers look.

READMEs are typically written in Markdown, which imposes some strict order on your content, but you can often break that monotony by using some HTML alignment with `<div align="center">`, or adding a logo or banner (either ask for contributions or use a generator like [Hipster Logo Generator](https://hipsterlogogenerator.com/), [Hatchful](https://hatchful.shopify.com/), or [Excalidraw](https://excalidraw.com)). You can peek at the [Awesome README](https://github.com/matiassingers/awesome-readme) list for inspiration. If you have a GitHub profile, don’t forget to spruce up your [Profile README](https://github.com/abhisheknaiidu/awesome-github-profile-readme) as well!

Pay attention to the *structure* and relative **weight** of your documentation. Nobody enjoys reading big blocks of text - break it up into bullet points or tables where possible. With [GitHub-flavored Markdown](https://github.github.com/gfm/), you can even hide lengthy explanations of edge cases in HTML `<details>` and `<summary>` tags interspersed with Markdown, which helps make your docs useful for both the skimmer and the dev who wants to dig deeper.

Automate formatting for your docs. You can run [`prettier`](http://prettier.io/) as a git hook (with [husky and pretty-quick](https://github.com/azz/pretty-quick) for a fast experience), and use [`doctoc`](https://github.com/thlorenz/doctoc) to keep your Table of Contents up to date (also available as a [GitHub action](https://github.com/technote-space/toc-generator)).

Sometimes a picture speaks a thousand words. Feature screenshots or a demo gif if possible. For “How it Works” sections, you can also create simple ASCII diagrams using tools like [ASCII Flow](http://asciiflow.com/) and [Monodraw](https://monodraw.helftone.com/) to explain systems and concepts. You can even use free drawing tools like [Excalidraw](https://excalidraw.com/), [Draw.io](https://draw.io) (in [VS Code](https://marketplace.visualstudio.com/items?itemName=hediet.vscode-drawio) too!) and [Miro](https://miro.com) to illustrate with color.

> “I swear by the README.md svg logo. No matter how good/bad the code is, you put a logo on there, and I’ll probably npm install it.” - *[Matt Hova](https://twitter.com/Matt_Hova/status/1259940583793033216) (somewhat joking)*

There’s no end to things you can add for Great Documentation - so it is best to [match your documentation to the project maturity](https://www.swyx.io/writing/documentation-levels/). Two nice features that are always appreciated: Searchability, and a “Tradeoffs” or “When NOT to use this” section.

Anecdote time: **Great docs aren’t only important for open source marketing and adoption**. One of my best dev memories was hearing a new employee coming across an internal repo for the first time, and finding an extensively well explained README with diagrams to show how everything worked and even a short explanation of project file structure. The engineer responsible for that hadn’t even touched the repo in over a year, but the new person was able to pick it up right away. You BET the new person was *overjoyed* to find such great docs, and sang its praises all over the company’s internal chat. As for the original engineer? She was promoted to Principal Backend Engineer not long after.

<a id="sparking-joy-in-demos-and-products"></a>

### 14.3.4 Sparking Joy in Demos and Products

Demos are GREAT opportunities to spark joy, because of the relative freedom of a non-production, non-core code app. On-brand humor can really help to sell the intent of your project while also helping with marketing - just check out the landing page of and social media reactions to [Muzzle](https://muzzleapp.com/).

Even when you are demonstrating how to interact with an API, you can use joke APIs like [this one for “clean” jokes](https://github.com/15Dkatz/official_joke_api) or [this one for developer jokes](https://github.com/wesbos/dad-jokes) or [this one for devops jokes](https://github.com/cardsagainstcontainers). If you need to be more serious, check [Public API Lists](https://github.com/public-api-lists/public-api-lists) for interesting APIs you can demo with.

The best demos **localize for their audience**. People notice when the talk they are watching could not *possibly* work for any audience except for *them*. When [Divya Tagtachian](http://twitter.com/shortdiv) gives a talk in Boston, she talks about [local seafood joints](https://noti.st/shortdiv/N2JWhh/the-quest-for-serverless#s84HNCu). The same demo switches to [Deep Dish Pizza in Chicago](https://www.youtube.com/watch?v=5tMduUTAMSU). When she speaks in Amsterdam, she makes [funny Dutch puns and discusses GDPR](https://www.youtube.com/watch?v=Faaf5tzqvZg). In Nigeria, [a demo using milk tea](https://www.vuemastery.com/conferences/vueconf-us-2018/a-react-point-of-vue-divya-sasidharan/) gets swapped for [Jollof Rice](https://www.netlify.com/blog/2018/08/17/reflections-on-speaking-at-concatenate-conf-nigerias-first-international-developer-conference/). In your marketing pages, you could use [avatars](https://www.humaaans.com/) and [illustrations](https://www.blackillustrations.com/) that reflect the colorful variety of your intended audience. Audiences notice when you go the extra mile for them, and this *sparks joy*.

Sweat the **accessibility**. It’s not only a good habit to do it even in non-production demos, it truly sparks joy for keyboard and screenreader users used to a sea of inaccessible apps. Accessibility isn’t just for those with disabilities – it is becoming a key product differentiator among productivity and developer tools (even for [heavily visual apps like Slides.com](https://www.youtube.com/watch?v=o0NtjY17v5w)) and apps for outdoor or industrial use. [Marcy Sutton](https://marcysutton.com/web-accessibility-resources), [Lindsey Kopacz](https://www.a11ywithlindsey.com/blog) and [Jen Luker](https://github.com/knitcodemonkey/presentation-proposals) offer a wealth of talks, resources and workshops you can check out.

**Storytelling** can make for a compelling demo. Your visitors can get invested in characters, whether made up or [referencing pop culture](https://www.matthewgerstman.com/tech/ts-tricks-higher-order-components/). One of the most compelling DevOps demos I have ever seen was delivered through [telling the story of a coworker named Pavel](https://www.linkedin.com/pulse/continuous-deployment-docker-lessons-learned-stefana-muller). Years later I still remember Pavel’s name and what he went through.

Don’t forget your **empty states**! Empty states are common to see with demos, especially when users create a trial account and see nothing in their dashboard because they don’t have any data yet. Most programmers leave empty states empty. But that blank space is free real estate to prompt the user to do the next action! For [apps like Superhuman](https://blog.superhuman.com/how-leaders-achieve-inbox-zero-2788fe8759bc?gi=687e80b5dd85), the empty state is not only a goal, it is a competitive advantage. Check [emptystat.es](http://emptystat.es/) for more inspiration in real apps.

Our discussion of demos is starting to veer into the dreaded Full App Design territory. Beautifully designed demos definitely spark joy - but does that mean we should hire designers? *Become* designers?

> Note: Maybe… Maybe not! Check out **Design for Developers in a Hurry** ([Chapter 33](38-design-tips.md)) for simple tips on sparking joy with design!

<a id="the-extra-mile"></a>

## 14.4 The Extra Mile

There is no end to the possibilities of sparking joy in your work. Here are some more ideas that just didn’t fit in the above categories:

- **Quick Feedback**: This is the age where “ghosting” people is common, where people laugh off being “bad at email”. If you make the effort to be responsive, it will get noticed. Think about how much you crave feedback for your own work. Others want that too. You can be a **feedback fountain** and people will keep coming back to you for more.

  Getting great at email is simple, but not easy. Your humble author is still working on it. But the core idea is the same as [David Allen’s Getting Things Done](https://gettingthingsdone.com/) methodology - if something can be done in under 2 minutes, do it right away. Most email can be dealt with like that. Ditto chat, GitHub notifications, text messages, and so on. You don’t have to be checking them all the time, but making sure you check and respond once or twice a day keeps you responsive to others who care about you and work with you. This sparks joy.
- **Care about others**: It’s not always about you. Keep watch on others’ work and comment with encouragement as they go. I even add a star onto private GitHub repos, which no-one else sees, just to send a little sign to my coworkers that I am watching and they have my support.
- **Take minutes**: Meetings happen too casually in the modern workplace. Especially if information is scattered through a bunch of asynchronous chat logs, it can be hard to search for and reference in future. Taking the effort to gather up what was said, what positions were considered and what decisions were made not only helps improve your image but it genuinely makes team communication better! **Bonus points** if you are male and see minute-taking fall disproportionately on female coworkers (it does, and they appreciate allies calling it out).
- **Deep research**: Doing deep background research on a podcast guest and dropping a hint to let them know! ([Example](https://twitter.com/adamwathan/status/1250575985264734209) - when Rob Hope interviewed Adam Wathan, he discovered Adam’s heavy metal preferences and asked him about it)
- **Secret compliment**: When someone does you a favor or does particularly good work - send in a compliment or thanks to their manager. This will help during their annual review!
- **Handwritten thank you note**. Enough said. Even if the thank you is *years* too late, a sincere [gratitude letter](https://workingoutloud.com/blog//the-gratitude-letter) can make a person’s day.
- **Easter Eggs**: [Sign bunnys](https://www.npmjs.com/package/sign-bunny) and [Cowsay](http://npm.im/cowsay) in CLI output

  ![Side-by-side package examples showing Sign Bunny holding a multiline ASCII sign and cowsay placing text in a speech bubble above an ASCII cow.](../images/file12.png)

  *Sign Bunny and cowsay*
- **Being hilariously on brand**: Example - [Design Pickle wearing a pickle suit and handing out pickles](https://www.chargify.com/blog/subscription-rockstars-design-pickle/) made them memorable and viral
- **Personal Tokens**: Shirley Wu does data visualization, so she [printed out business cards](https://twitter.com/sxywu/status/877357398054141952) that show off her work, that you can only get if you have met her in person.
- **Unusual Analogies**: In reviewing his friend’s book, “Exactly What To Say”, Clay Hebert could have said that it contains “only the good stuff”, which is on-theme with its topic. Instead, he called it the “[balsamic vinegar reduction of books](https://www.sjo.com/dont-be-lazy/)”. That unusual image sticks with readers, and you can be sure that Clay strengthened his friendship that day.

Your capacity to inspire joy is only limited by your creativity. But **people always notice** when you do. Going the extra mile to delight people invokes [the principle of reciprocity](https://senseimarketing.com/the-principle-of-reciprocity-and-influence-marketing/), which is one of the most powerful forms of influence.

> “There are no traffic jams along the extra mile.” - [Roger Staubach, the Hall-of-Fame football player](https://www.forbes.com/sites/shephyken/2016/02/27/theres-no-traffic-jam-on-the-extra-mile/)

If you didn’t know about the power of sparking joy in others, now you know.
