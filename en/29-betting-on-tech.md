# 24 Betting on Technologies

We’ve talked about finding and settling on an area of focus, and when to specialize vs generalize. Both of these actions implicitly involve betting on a particular technology. Let’s talk about the various approaches to doing this.

<a id="never-betting-on-anything"></a>

## 24.1 Never Betting On Anything

> “You are not superior just because you see the world in an odious light.” *- François-René de Chateaubriand*

First we should discuss the gloomy specter of the pessimists. A great way to limit downside risk is to simply never take any risks. You hear this a lot from jaded developers, who are often right about certain technologies being overrated, but are also very keen on making sure everyone knows how much they don’t care.

This is, of course, not a great personal brand, but more importantly, I always think about the adage that “**a broken clock is right twice a day**”. Yes, tech trends are cyclical, and often what’s old is new again, but it is objectively untrue that technology never progresses.

Pessimists view technology as a swinging pendulum, endlessly tick-ing and tock-ing while going nowhere. The reality is more like a climber’s journey up a mountain, tacking left and turning right in a series of switchbacks, sometimes slipping and running into dead ends, but always trying to climb upwards.

![Cynics interpret repeated change as a pendulum that returns to the same place, while builders see switchbacks that temporarily reverse direction but still climb toward a goal.](../images/file21.jpg)

*Cynics vs Builders*

To paraphrase George Bernard Shaw:

> The cynical dev thinks technology never changes. The optimistic dev persists in trying to change technology. **Therefore all progress depends on the optimistic dev**.

It is everyone’s prerogative to be conservative with their tech choices. But people who judge with the benefit of hindsight should never denigrate the efforts of people who are trying to build the future - **because they might actually succeed** in discouraging efforts.

We also don’t learn anything by retroactively explaining success after it is obvious. Humans are good, too good, at back-fitting causality *ex post* - it is too easy to draw the wrong lessons, to confirm existing biases, to take the absence of evidence as evidence of absence. The scientific method of learning the true underlying rules of the world is to form hypotheses *ex ante* (without the benefit of hindsight), and then to test those theories.

A more constructive approach - still without betting on new tech - is to simply offer up lessons from the past. It is true that people who don’t learn from history are doomed to repeat it.

<a id="data-driven-investing"></a>

## 24.2 Data Driven Investing

The other way to avoid taking risks is to suspend judgment and try to base our betting decisions on objective data instead. There are plenty of empty metrics in development - GitHub stars, npm downloads, Hacker News upvotes, Twitter mentions. There are even great automated tools that track these - [the Changelog](https://changelog.com/nightly) and [Mikeal Rogers’ daily newsletter](https://github.com/mikeal/daily) are two examples in general open source. Programmer Surveys are another source of high level trend data, for example the [Tiobe Index](https://www.tiobe.com/tiobe-index/), [GitHub Octoverse](https://octoverse.github.com/), and [StackOverflow](https://insights.stackoverflow.com/survey/2019) surveys for languages, and then ecosystem specific ones like the [npm](https://www.businesswire.com/news/home/20190423005225/en/npm-Survey-What%E2%80%99s-New-JavaScript-2019) and [State of JavaScript](https://stateofjs.com/) surveys. Outside of tech, investors often use trackers like [ExplodingTopics](https://explodingtopics.com/) or [RedditList](http://redditlist.com/) to be late arrivals to new trends.

These are fine, but they are all imperfect proxies for things we actually care about - **how useful the technology is for our needs.** As a rule, the easier to obtain the data is, the less value it has. We care about popularity to the extent that it de-risks your choices - bugs are more likely to be caught, documentation is likely to be complete, and third party libraries are available to fill any gaps. For the really big technologies, jobs are likely to be available. But as we grow in our dev capabilities and preferences, what other people like is increasingly less relevant to us.

> Note: see **Good Enough is better than Best** ([Chapter 16](21-good-enough.md)) for a deeper discussion!

<a id="how-to-be-early"></a>

## 24.3 How To Be Early

As a technologist, you will frequently find yourself on either side of Geoffrey Moore’s “chasm”, either as an Early Adopter or as part of the Early or Late Majority (*see [Chapter 28](33-strategic-awareness.md), **Strategic Awareness** for an in-depth explanation*). The career upside, and risk, of betting on tech early is well understood, but it is worth discussing *how* early to be and where in the stack to take risks.

<a id="managing-risk"></a>

### 24.3.1 Managing Risk

Your primary job in betting on technology is to manage your overall technology risk while picking up new tech that helps you write better software. Technology is a means to an end. You should try to avoid making bets that could jeopardize your ultimate end goal. If your goal is getting a job, then your risk appetite is fairly low - just aim to gain expertise in what your target companies already use. If you have job security, or already have a stack that you are comfortable with, then you have a higher risk appetite for expanding your toolkit. If you’re trying to do something *truly cutting edge*, then you should absolutely be trying out all sorts of new and unproven approaches.

[Thoughtbot](https://thoughtbot.com/) and [Echobind](https://blog.echobind.com/the-roi-of-self-directed-investment-time-for-software-engineers-a9ad633f882) have a good approach that I liken to “**Inno-vation Credits**”. The rule is basically that when picking a stack for a client project, you’re only allowed to pick one or two new technologies to use, and everything else should be familiar tech. They go so far as to allocate 1 day a week as “investment time”, and budget in delays to their estimates for things to go wrong. You don’t have to go to the same extent, but allocating some exploration time is a great idea.

<a id="know-whats-missing"></a>

### 24.3.2 Know What’s Missing

As you build things and grow comfortable with your stack, you should be mindful of where your productivity isn’t as great as it could be. Some of the best developers you’ve heard of made their names because they have a “*low bullshit tolerance*” - leading them to create the tools, libraries, and languages that they then become famous for. It turns out that a lot of developers share the same frustrations as you do - but don’t do anything about it, because they can’t imagine a better way, or don’t mind working around the technology’s limitations.

One way to inoculate yourself against acquiring “bullshit tolerance” is to occasionally look across the bow to other developer ecosystems. If you’re in Full-stack JavaScript, check out Rails. If you’re in Rails, check out Laravel. If you’re in React Native, check out Flutter. And so on. You’ll see a lot of things that are the same or worse, but every now and then you’ll find something that that community takes for granted, but you find absolutely mind-blowing. That’s an idea you should steal, or a standard you should start demanding of your own stack.

I call this “**Exposure Therapy**”. It’s like a neat inverse to [Second System Syndrome](https://en.wikipedia.org/wiki/Second-system_effect). You’re not evaluating things in order to switch - you’re opening your mind to what’s possible out there, so that you don’t get too comfortable with the status quo. Conferences and YouTube channels are very good ways of exposing yourself to alternative ecosystems, because you can try to understand ideas and observe effectiveness at a high level without getting lost in the details.

Keep a list of the problems you constantly run into again and again. [Here’s a list for UI Engineering](https://overreacted.io/the-elements-of-ui-engineering/). **Solutions come and go, problems always remain**.

**When you know what you’re looking for, it’s easier to sift through the noise and evaluate new solutions.** Having built a sense of what’s missing in your world, it’s much easier to go through the constant stream of new projects and launches, and pattern match against how the new technology could fit in your workflow.

<a id="evaluation"></a>

### 24.3.3 Evaluation

Be careful not to only judge the project based on how it is today. If you’re early, there will almost always be problems with it. It may have lousy docs, be full of bugs or have missing functionality. This will make it look inferior to alternatives that exist today. *That’s not what you’re looking for.* You’re looking for the core idea, the thing it does differently, and, assuming everything else is fixable (it is), **how game changing that would be to your world**.

Ben Horowitz, of Andreesen Horowitz, is [fond of explaining](https://www.youtube.com/watch?v=l7QdIQVTly0) it this way - **New technology is usually inferior to existing alternatives in every way but one**. He applies it most to crypto, but we could easily argue this for NoSQL or React or any other major new wave in tech. In Thomas Kuhn’s [The Structure of Scientific Revolutions](https://en.wikipedia.org/wiki/The_Structure_of_Scientific_Revolutions), he shows how almost every significant scientific breakthrough is first a break with tradition, old ways of thinking, and old paradigms. This is why we sometimes call them [paradigm shifts](https://en.wikipedia.org/wiki/Paradigm_shift).

You should also be aware that the technically superior project often does not “win”. Sometimes this is because the superior qualities require too much change, whereas the “less superior” project compromises technical merit for compatibility. Economics rewards evolution over revolution. This happens again and again in tech history, from [VHS vs Betamax](https://en.wikipedia.org/wiki/Videotape_format_war), to [React + Redux + TypeScript vs Elm](https://www.reddit.com/r/javascript/comments/2z5lci/why_are_people_using_react_over_elm/). Of course, in personal projects, you shouldn’t need to care who “wins” (as we discussed in [Chapter 16](21-good-enough.md)), but that changes when you are literally trying to bet on a winner for career or investment purposes.

<a id="dont-surf-every-wave"></a>

### 24.3.4 Don’t Surf Every Wave

Even after careful risk management, selection, and evaluation, there are still many people who try to keep up on every new thing. Unless this is literally your sole job, don’t do this. It is a fast track to burnout. Try to have an investment thesis for how the technology fits into a longer lasting **Megatrend** ([Chapter 29](34-megatrends.md)) that makes your investment worth it.

Dave Rupert of the Shop Talk Show had [a great analogy for this](https://shoptalkshow.com/418/):

> “When you surf, if you paddle for every wave, you just get destroyed… You’re hurt and out of breath and it’s dangerous, to be honest, because you could literally drown. You see the good surfers. They just effortlessly paddle out. They figured out how to do that. They sit out there until a big wave comes. They know how to find a big wave. Then they say, ‘Yeah, I’ll ride that big wave because **that big wave is worth my time**.’ They don’t waste energy. All energy is put towards good surfing.”

<a id="people"></a>

### 24.3.5 People

The other factor to weigh heavily is **the people behind the project**. If the project maintainers have a track record of running high quality projects, that should be an immediate upgrade in terms of your interest level. Of course, famous maintainers will already have this halo effect surrounding all their work. But you should be paying attention to the lesser known ones as well, who aren’t as much in the limelight but who steadfastly put out quality open source and tooling that you rely on.

When it comes to People involved early in a new project, you have an ace in your hand. **You.** When you choose to become actively involved as a maintainer/contributor, instead of just as a passive user, you gain the power to affect the direction and potential upside of the technology. **Being Early is the best time you can tie your career to a technology and grow as it grows**. You basically buy a career **[call option](https://www.investopedia.com/terms/c/calloption.asp)** on the tech, which is even better than owning equity. If it works out, your career benefits from your involvement and contributions. [Jessie Frazelle](https://www.codenewbie.org/podcast/can-you-do-open-source-full-time)’s career rose with Docker, [Charity Majors](https://twitter.com/mipsytipsy/status/1247705319339368448) with MongoDB, [Ryan Florence](https://softwareengineeringdaily.com/2020/03/03/react-fundamentals-with-ryan-florence/) with React, [Kelsey Hightower](https://www.lastweekinaws.com/podcast/screaming-in-the-cloud/the-staying-power-of-kubernetes-with-kelsey-hightower/) with Kubernetes. None were project originators, all just decided to join while still early and reaped the rewards of the contributions.

> “The best way to predict the future is to create it.” - [Dennis Gabor](https://quoteinvestigator.com/2012/09/27/invent-the-future/)

It shouldn’t come as a surprise that when betting on technology, it isn’t just about the technology itself. Technology happens as the result of superhuman efforts by very human people, and betting on tech is almost the same as betting on the people.

It is with this framing that we come to the topic of project values.

<a id="the-value-of-values"></a>

## 24.4 The Value of Values

**Values are destiny.**

I was first exposed to this idea via [Bryan Cantrill, CTO of Joyent](https://www.youtube.com/watch?v=9QMGAtxUlAc&t=2225s). Here is a sampling of software platform values:

- Resiliency
- Velocity
- Interoperability
- Simplicity
- Security
- Maintainability
- Performance
- Compatibility
- Availability

Building technology involves making tradeoff after tradeoff. As much as these are all desirable values, and we of course want to achieve all of these qualities, our decisions reveal what we actually value when we have to sacrifice one for the other. For example, [“Internet Architecture” values availability and simplicity over security and performance](https://www.swyx.io/writing/networking-essentials-architecture-and-principles-2g5e/). It isn’t good enough to have stated values; what truly matters is the values that are evidenced by repeated action. The people who run the software project vote for the values espoused by the project with every decision.

Sometimes you get lucky, and the community leaders actually write down their values on a document. The published [Goals and priorities for C++](http://www.open-std.org/jtc1/sc22/wg21/docs/papers/2020/p2137r0.html) list just six goals and four non-goals. Even then, proclaimed values are only half the story - actions tell the other 99%.

If you fundamentally disagree with the values of the community, you will increasingly disagree with decisions made, actions taken, and even the way public communication is done. These things can matter even more than the underlying tech. When you go to industry events or get clients and customers, you will eventually have to deal with people in your community, and you will enjoy this a lot more if you share the same values. The more critical the technology is to your workflow, the more you must align in values, because it impacts everything from future development right down to the gritty details of test suite quality and semantic versioning (Versioning is subjective because what is considered a bug is subjective).

This is why you see things like [the Angular Team mass exodus](https://medium.com/@jeffbcross/jeffs-letter-to-the-angular-team-and-community-5367934a16c9), [TJ Holowaychuk leaving Node.js](https://medium.com/code-adventures/farewell-node-js-4ba9e7f3e52b) and [Guido van Rossum laying down his Python leadership](https://hub.packtpub.com/why-guido-van-rossum-quit/). Values conflict is the ultimate reason why a technology will fail to work out for you, as it is the hardest to fix. So when betting on a technology, you would do well to get as much clarity as possible on what it values, and to contribute to shaping positive values as you get involved.
