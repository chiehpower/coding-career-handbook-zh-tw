# 1 Part I: Your Coding Career

Congrats on choosing a coding career! Demand for software engineers has never been greater, and it can be a very rewarding and lucrative journey.

While there are many resources on how to code, from beginner to advanced, there aren’t enough covering *everything else*. This book is dedicated to solving that. It will give you principles, strategies, and tactics for the five stages of your early coding career:

- **Code Newbie**: Just learning to code - via a bootcamp, college, online course, or self-teaching.
- **Job Hunter**: Landing that first developer job!
- **Junior Developer**: Surviving and thriving in your new job.
- **Junior to Senior**: Getting promoted or hired as a Senior Developer.
- **Senior Developer**: Growing into your own as a Senior in the industry.
- and we will end with some insight into things people do **Beyond their Coding Career**.

> Note: we use “Developer” and “Engineer” interchangeably in this book. Some studies suggest that you would [make about 20% more money](https://careerkarma.com/blog/software-engineer-vs-developer/) with an “Engineer” title. I suggest that shallow minds fixate on shallow causes. This book is not for shallow minds.

For most people, this covers **the first 4-8 years** of their career as a developer. There are, of course, many titles and stages beyond that, but that is out of scope for this book. Our primary objective is simply to give you as good a start as possible, with the expectation that it will compound later into your journey.

We also focus on the *coding* career. The part of your career where you are primarily expected to write code as an “Individual Contributor”. Sometimes, coding careers end as developers move up into management, entrepreneurship, and other “code-adjacent” roles ([Chapter 7](12-career-beyond.md)).

<a id="principles-over-titles"></a>

## 1.1 Principles over Titles

The first recommendation is that you **don’t take titles too seriously**.

> Welcome to tech, where the roles are made up and titles don’t matter. *- [Kelly Vaughn](https://twitter.com/kvlly/status/1262887951878537216)*

Everyone is junior at some things, and senior at others. You don’t magically stop needing to learn new things once you’re a Senior Developer, and even Code Newbies can practice all of the tactics available to the professionals.

Which is why this is the only part of the book that is linear - offering point-in-time advice for each career stage - while the rest of the book lets you skim and jump and revisit it over the next X years of your coding career.

Titles *do* matter - mainly because that’s how salary and responsibility get assigned. Companies establish career ladders with specific expectations you must meet to reach each level (not always true, especially for early stage startups). But the point remains that you ought to keep working on your principles, strategies, and tactics throughout your entire coding career.

<a id="company-types"></a>

## 1.2 Company Types

As you progress from Code Newbie to Senior Developer, you will also have the opportunity to explore careers with different types of company and employment situations. It’s impossible to account for all the types that you might encounter, but here’s a quick list together with some things you should know:

- **Startups (Especially before Series C)**: You’ll have high autonomy and responsibility, but get ready for things to change on a dime. It’s rare for startup stock options to actually turn into a [life-changing amount of money](https://danluu.com/startup-tradeoffs/). The career capital you’ll gain from doing great work at a high-growth startup is more bankable. Process is minimal, which is either a pro or a con depending on what you need to do your best work. **Bootstrapped Startups** and **Indie Hacking** are increasingly popular alternatives to VC-backed startups, emphasizing profitability over growth.
- **Agencies**: You’ll learn a lot by working on a diversity of projects, often with a handoff date. This affords you a lot of room for experimentation, especially since many projects will be [greenfield](https://en.wikipedia.org/wiki/Greenfield_project). You’ll gain experience with project/client management, but sometimes at the cost of long hours and high stress. Work can also be sensitive to economic cycles. Starting pay can be *very* low (and rates differ a lot by country – [see this agency survey](https://devquarterly.com/report/q2_2020/web)), until you start landing high-profile clients, winning industry awards, and building a reputation that can get you 5x to 10x the average. **Freelancing** and **Consulting** are similar to this, on an individual scale.
- **BigCos**: You’ll have high pay and high impact (often impacting millions of users). You’ll encounter unique problems that show up only at massive scale. People often talk about [FAANG](https://www.investopedia.com/terms/f/faang-stocks.asp), but of course there are thousands of great tech employers that are no longer startups. Some BigCo/enterprise tech work involves working with older technology, which is also why it pays well. You’ll learn to evolve legacy code to clear technical debt, while still maintaining a great experience for users throughout. BigCos can be great for juniors as they offer more support and structure. Some people thrive with the scale; others dread being a [cog in the wheel](https://news.ycombinator.com/item?id=21961560) and a [glacial development pace](https://news.ycombinator.com/item?id=23917131).

Whenever you change jobs you will have a chance to jump between one of these types of companies (of course, there are more types than I listed). It’s important to learn what kind of environment you thrive in - **finding your best fit is going to be more rewarding for your career in the long-term** than chasing pay or prestige in the short-term.

> Tip: See the **The Business of Software** Chapter ([Chapter 27](32-strategy-tech.md)) for a deeper discussion of tech business models and how that translates to what you work on.

<a id="career-layers"></a>

## 1.3 Career Layers

The third dimension you will want to explore is where in the stack you want to work.

Here we can explore a mental model inspired by [the OSI Model](https://en.wikipedia.org/wiki/OSI_model). The OSI Model provides a mental framework for how different technologies like HTTP, TCP, IP, and 802.11 come together, each solving their assigned problems, and (for the most part) seamlessly interoperating (with the help of some [Narrow Waists](https://www.swyx.io/writing/narrow-waists/)).

You can divvy up the universe of software jobs along the same lines. I always think of how the value chain for humans is kind of similar to our underlying tech. From the folks who write firmware that provides raw Hardware capability, all the way up to End Users who create software with software, and all the interesting software jobs in between.

So without further ado:

![Inverted technology stack from user-facing content and applications through services, runtime, cloud, and hardware, with example careers at each layer and a product-to-platform axis.](../images/file1.png)

*Coding Career Layers*

My focus here is on people who are primarily expected to code for their jobs. If you’re a founder or a PM or a developer advocate, you might code every so often, but during that time you’ll be acting in a coding role rather than doing it as your main job.

Because I primarily work at the App layer, you may see some bias due to my lack of knowledge. For example, there are other guides to careers in [Data Science](http://datascicareer.com/) and [Cybersecurity](https://danielmiessler.com/blog/build-successful-infosec-career/). I’ve reviewed many and the advice in this book represents what stuck.

Descriptively, I see the primary axis of software jobs as adding value from **Machines** all the way to **End Users**:

- At the lowest level, we have people who work with **Hardware**. They still code, but their task is to design the chips, firmware, and operating systems to expose raw **Capability** for us hungry, hungry software devs [to eat up](https://en.wikipedia.org/wiki/Wirth%27s_law).
- Then, we have the **Cloud/Datacenter** people, who are technically not required but a practical reality these days. Their main job is **Availability**, often with Distributed Systems, which also helps offer easy Scalability. They basically fight [CAP theorem](https://en.wikipedia.org/wiki/CAP_theorem) for a living. Arguably you could view them and other [Cloud Distros](https://gist.github.com/sw-yx/ff8a4f6757286444fa20b43f6b98b205) as providing distributed “virtual hardware” for the rest of us devs to run on.
- Next, we have people who make **Runtimes**. This includes Browser Devs, Language Designers, and Framework, Tooling, or Infrastructure Devs that are basically responsible for all the **Developer Experience** we enjoy.

> The three layers we just covered I call **Platform** development. They don’t have anything specific to do with the **Products** that the next three layers create, but they do make it all possible.

- Backend developers create internal/private/non-user-facing **Services** that encode the secure **Business Logic** of the apps. I’ve taken a rather expansive definition here, including Machine Learning, Research, Process Automation, Security, Compliance, and Billing. The idea is that UX isn’t their focus - it’s more about the functionality.
- Then, we have developers who work on **Applications** of all the prior layers. This is everyone else who codes - from Game Devs to Plugin Devs, to Sales/Support engineers and Mobile/Web Devs. They are uniquely responsible for creating a great **user experience**.
- Lastly, we have end users who create software with the software we give them. **End User Computing** lets users create software, but without traditional coding. This includes everyone else from Business Analysts working in Excel to [productivity geeks setting up #NoCode automation](https://www.swyx.io/writing/no-code-rpa/).

The assertion is that these jobs get more numerous as we get closer to users, who are more diverse and therefore require more customization. Work is also “further away from the metal.” When we code at higher layers, we’re increasingly encouraged to pretend that the resource constraints of the below layers don’t exist (for developer experience). This is, of course, a leaky abstraction – but it works a lot of the time.

Some parts of the software industry are so self-contained that they don’t match this model at all. For example, with gaming you’re often working with game AI, procedural generation, physics engines, and massively multiplayer realtime backends – none of which are common tasks in any other stack. At the end of the day, software jobs appear whenever there is money to be made writing software. And they don’t have to conform to any layer model – think of this as an illustration rather than a precise map.

<a id="diversity"></a>

## 1.4 Diversity

Often the people who *can* ignore diversity issues in a career discussion are [cishet](https://web.archive.org/web/20210916222210/https://lgbtqexperiment.com/2019/04/06/what-is-the-intent-behind-cishet-and-does-it-matter/) white men. For everyone else, it colors every job, every interaction, every moment of self-doubt.*Regardless of your political persuasion*, you should recognize that tech **objectively** does a worse job at diversity than any other well paid white collar industry. This isn’t mere perception – it is greatly statistically significant by any measure.

![Line chart showing women rising to roughly half of majors in medicine, law, and physical sciences, while computer science peaks near 37 percent in the mid-1980s and falls to about 18 percent by 2010.](../images/file2.png)

*Women in CS*

Today [only 17% of Computer Science majors are women](https://jaxenter.com/women-in-computer-science-majors-133646.html). We do worse than medicine, law, and the hard sciences! This effect worsens once you get into the industry - [industry surveys](https://insights.stackoverflow.com/survey/2020#developer-profile-gender%E2%80%A6) of programmers regularly come in around 8-12% non-male. This means there is **~40% average attrition** of non-male coders relative to male ones, which is indicative of problems in the industry and a problem in itself for diversity in senior ranks - if they even get there. We can’t argue “equal pay for equal work” if we (intentionally or not) don’t recognize the work that people do: [Pinterest’s charges in 2020](https://www.fastcompany.com/90523292/discrimination-charges-at-pinterest-reveal-a-hidden-silicon-valley-hiring-problem) are just the latest in a long series of reports of women and minorities being underleveled. Imagine how many don’t get reported.

*You will see this happen in your own career journey*.

It wasn’t always like this. You can see in the chart we used to have twice as many women in the college pipeline in the 1980’s. The first [professional programmers in the 1940s were female](https://www.history.com/news/coding-used-to-be-a-womans-job-so-it-was-paid-less-and-undervalued). The first compiler was created by [Rear Admiral Grace Hopper](https://en.wikipedia.org/wiki/Grace_Hopper#UNIVAC). Before Charles Babbage’s Analytical Engine even *existed*, [Ada Lovelace was programming for it](https://www.mentalfloss.com/article/53131/ada-lovelace-first-computer-programmer).

Programming ability isn’t limited by gender or race or sexual orientation or age. It is far more likely to be human factors – the non-code parts of coding careers – that systematically alienate our fellow humans from this lucrative, powerful field.

If you are not part of the underrepresented minority in tech, have the compassion and empathy to recognize that this problem is an
**inescapable** fact of life for those who are. First, do no harm: Recognize when you are contributing to the problem and stop. Then be an ally by calling it out in others and [lending your privilege](https://www.youtube.com/watch?v=hyiMathkUrQ).

If you are part of the underrepresented minority, know that you are *desperately* needed and if your current company doesn’t value you, there are lots of other inclusive companies that would love to work with you. There are also extensive support networks by your peers, from dedicated industry groups like [Women in Games International](https://www.getwigi.com/) to language groups like [PyLadies](https://www.pyladies.com/) to framework groups like [Front-End Foxes](https://www.vuevixens.org/about/) to more generalist networking and mentorship groups like [BlacksInTechnology](https://www.blacksintechnology.net/), [Latina Geeks](https://latinageeks.com/), and [Lesbians Who Tech](https://lesbianswhotech.org/). You can even find others with the same background as you like [MotherCoders](http://www.mothercoders.org/) and [VetsinTech](https://vetsintech.co/). These aren’t mere toothless social groups – before you join a company or collaborate with someone, it can be very helpful to do a quick reference check, or you might hear about a perfect job opportunity before anyone else because the hiring manager values reaching out to communities like yours, or you can just ask for help from people who’ve been in your exact shoes.

Tech’s diversity problem is the world’s diversity problem. Because so much of our world is now run and intermediated by software, it is increasingly important that the people who design and code that software have a visceral empathy with their users. It starts with making sure representative voices are heard.

<a id="the-five-career-stages"></a>

## 1.5 The Five Career Stages

So now that we know about company types, career layers, diversity, and not to take titles too seriously… Let’s talk about titles.

Here I will introduce you to each of the stages we target in this book. I will offer tips on things you can try, and bold **Principles, Strategies and Tactics** that you should check out depending on which stage you are at.

- Code Newbies ([Chapter 2](07-career-newbies.md))
- Job Hunt ([Chapter 3](08-career-jobhunt.md))
- Junior Dev ([Chapter 4](09-career-junior.md))
- Junior to Senior ([Chapter 5](10-junior-to-senior.md))
- Senior Dev ([Chapter 6](11-career-senior.md))
- Beyond your Coding Career ([Chapter 7](12-career-beyond.md))
