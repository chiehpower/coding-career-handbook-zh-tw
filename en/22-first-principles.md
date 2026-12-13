# 17 First Principles Thinking

First Principles Thinking (FPT) is starting from unequivocal base facts and building up toward some vision or explanation of reality. It involves reasoning by deduction, rather than by analogy or appeal to authority. It’s been called the [Dumbest Thing Smart People Do](https://medium.com/@byrnehobart/reasoning-from-first-principles-the-dumbest-thing-smart-people-do-46ff1cbba867).

[Big O Notation](https://rob-bell.net/2009/06/a-beginners-guide-to-big-o-notation) is many developers’ first brush with FPT. As a developer, learning to reason from first principles makes you see the bigger picture behind all the engineering work you do, from project estimation to technology evaluation. As you get comfortable with your tools, you should start to look beyond them toward their underlying patterns and limitations. This is one of the key transitions you will make in the transition from Junior to Senior ([Chapter 5](10-junior-to-senior.md)).

Push yourself to think beyond labels. Questions like “is it production ready?” or “does it scale?” or “is it blazing fast?” have very little meaning absent your own context. For a **hilarious** take on this, check out this [parody video discussing the technical merits of Node.js between two developers](https://www.youtube.com/watch?v=bzkRVzciAZg). It’s funny because it is true. So many beginner developers, and too many senior developers, think and talk with labels and never go past that. Learn to break down how things work and derive your own answers based on first principles.

When you are told that something cannot be done, First Principles will help you ask “Why Not?” Conversely, if you are being tasked to do something impossible, First Principles will help you quickly demonstrate nonviability by breaking down the problem to a set of base facts.

- Jeff Dean was known to circulate a short list of [Latency Numbers Every Programmer Should Know](https://gist.github.com/jboner/2841832) at Google, reminding developers of the total futility of trying to do transatlantic roundtrips faster than 150ms because it is limited by the speed of light.
- John Carmack, working on gesture interfaces, points out that the [speed of thought is only 110m/s](https://twitter.com/ID_AA_Carmack/status/1260698271422570497), placing 9ms of latency in your arm. This is hugely sobering for his field of human-computer interfaces.
- You can keep your own list of base facts for performing [Napkin Math](https://github.com/sirupsen/napkin-math) in your own domain.

Having a good grounding in inviolable truths helps you dispel myths. If you break apart a bundle, whether it is a system or product or library or belief, and its constraints aren’t demanded by the sum of its parts and [Amdahl’s law](https://en.wikipedia.org/wiki/Amdahl%27s_law), there is probably opportunity.

Ironically, plenty of explainers ([1](https://fs.blog/2018/04/first-principles/), [2](https://jamesclear.com/first-principles), [3](https://blog.useproof.com/first-principles/)) on FPT immediately appeal to authority like [Naval Ravikant](https://twitter.com/naval/status/944303595771412480) or [Charlie Munger](https://fs.blog/2018/04/first-principles/) or [Elon Musk](https://www.youtube.com/watch?v=NV3sBlRgzTI). Elon probably has done the most to popularize it in recent memory, but if you must be sold on basis of authority then you haven’t really got the point of FPT.

To embrace FPT, you need to understand the philosophy of logic and epistemology.

<a id="logic"></a>

## 17.1 Logic

> Logic is the analysis and appraisal of arguments.

I first encountered this via a philosophy lecturer I had in junior college, Lionel Barnard (who was actually supposed to teach Economics, but preferred to turn our class into [a little PPE program](http://www.ox.ac.uk/admissions/undergraduate/courses-listing/philosophy-politics-and-economics) for our intellectual gratification). In particular I have always favored the format of [Syllogism](https://en.wikipedia.org/wiki/Syllogism), which takes a form like this:

- 1: All men are mortal.
- 2: All Greeks are men.
- Therefore: all Greeks are mortal.

“Therefore” denotes a logical and inevitable-to-the-point-of-truism consequence of the first two propositions. This underlies a lot of how proofs are done in Math, and the other basic sciences - take N facts, put them together, derive a new, more useful fact that is as real as those other facts because it is built on top of them.

You can’t get very far if you only rely on facts, though, because there are many more unknowns and indeterminate or stochastic processes than there are facts. So you can supplant your syllogisms with [Axioms](https://en.wikipedia.org/wiki/Axiom) - assumptions that you take to be true. You don’t HAVE to prove them true, but you can show by deduction that given an acknowledged set of assumptions, you can arrive at a logically sound conclusion. *This is FANTASTIC*, because it lets you enumerate your beliefs. It also allows you to change your mind instantly if your assumptions are proven wrong (especially handy because you [can’t prove a negative](https://en.wikipedia.org/wiki/Evidence_of_absence)).

So that’s great - who would argue against Logic?

It turns out that logical deduction has limits, and in fact takes a lot more effort (in corralling facts - sometimes [what you believe to be true isn’t true, as in the reproducability crisis in the social sciences](https://en.wikipedia.org/wiki/Replication_crisis) - and validating the integrity of the logical chain of arguments), and by far the more prevalent method we operate on is Induction. We study this in Epistemology.

<a id="epistemology"></a>

## 17.2 Epistemology

> The study of the nature of knowledge, justification, and the rationality of belief.

Epistemology addresses the question of **how do we know what we think we know**.

There are many approaches to the study of [Certainty](https://en.wikipedia.org/wiki/Certainty) so I will blithely ignore most of them and contrast two: **Induction vs Deduction**.

I have already presented **deductive reasoning** above - given a base set of general facts, we build up as high as we can to useful general conclusions.

**Inductive reasoning** is the opposite - taking specific real world observations and generalizing them to general truths. This is problematic in SO many ways, and we have known about the [problem of induction](https://en.wikipedia.org/wiki/Problem_of_induction) for hundreds of years. Yet this is how most of us conduct our businesses, lives, and core belief systems.

Induction is insidiously persuasive: You may laugh at someone taking a single anecdote and generalizing it to everybody. But this is philosophically only slightly worse than taking a population survey and generalizing, which is again only slightly worse than looking *outward* and seeing what else exists and inferring that that is all that *can* exist (the proverbial [frog in the well](https://www.nyrb.com/products/the-frog-in-the-well)).

*We do this every day*. We dress it up in statistics and numbers to make it feel more truthy. We call ourselves things like *empirical* or *data-driven*. We look at someone’s resume for assessing capability to do a job - unobjectionable at first glance, until you see how much people’s opinion changes when “A went to Harvard” or “B was the guy who took X from 10-100m in ARR”, implicitly projecting that that transfers. When hiring for a thing (say, a job in React) we overweight people who have done the thing (a previous job in React) over people who *could* do the thing (anyone with extensive experience in JavaScript/webdev). We keep up on news and trends and competitors and neighbors and peers and celebrities and friends and family and that represents our reality. And rarely [question its nature](https://twitter.com/hbo/status/783075652060663808?lang=en) and limits.

Induction and Deduction are not on equal footing. As a rule, induction datapoints are far more readily available, while deductive facts are far more timeless, but costly to pin down. Only logicians, mathematicians and theoretical physicists have the luxury of starting entirely from the basis of First Principles. Everyone else must make do with some axioms accepted on faith to have a hope of getting somewhere useful. The problem arises when we go too far and construct our entire worldview out of axioms and received, untested wisdom. Humans are GREAT at [backfitting/rationalizing](https://en.wikipedia.org/wiki/Rationalization_(psychology)) from present datapoints, but terrible at examining the basis of their beliefs.

> “1500 years ago, everybody ‘knew’ that the earth was the center of the universe. 500 years ago, everybody ‘knew’ that the earth was flat. And 15 minutes ago, you ‘knew’ that humans were alone on this planet. Imagine what you’ll ‘know’ tomorrow.” - *[Men in Black](https://www.quotes.net/mquote/61238)*

Addressing your Epistemology head-on is very important for decision-making - because if you don’t know *how you know what you know*, then how do you have any faith in the decisions you make, based on that knowledge?

Acknowledging Epistemology is also important for building mental models - because you can either fill your explanations with a bunch of incidental junk complexity with the redeeming quality of being real, or you can start from a bunch of irrefutable base facts and build up to something theoretically possible.

<a id="applications"></a>

## 17.3 Applications

My talk on [Getting Closure on Hooks](https://www.swyx.io/speaking/react-hooks/) was cited as a “First Principles” talk, as is the [followup on Concurrent React](https://egghead.io/lessons/react-egghead-talks-concurrent-react-from-scratch?af=95qfq1). I think all talks and blogposts in the *From Scratch* genre, like [this on React Router](https://tylermcginnis.com/build-your-own-react-router-v4/) or [this on Redux](https://egghead.io/courses/getting-started-with-redux) or [this on the hardware-software interface](https://www.nand2tetris.org/) is great First Principles fodder. There’s even an entire repo on [GitHub for Build Your Own X projects!](https://github.com/danistefanovic/build-your-own-x)

But of course, First Principles can be applied far beyond code. The [Drake Equation](https://en.wikipedia.org/wiki/Drake_equation) is a well known first principles decomposition of the number of alien civilizations in our galaxy. You can explain everything from [Music](https://www.lightnote.co/) to [Computing](https://www.nand2tetris.org/) (to Coding Careers!) with First Principles.

<a id="systems-thinking"></a>

## 17.4 Systems Thinking

More generally, a quantifiable set of first principles for any system is [now in vogue as Systems Thinking](http://donellameadows.org/archives/leverage-points-places-to-intervene-in-a-system/), quoting Donella Meadows:

**PLACES TO INTERVENE IN A SYSTEM** (in increasing order of effectiveness):

```
12. Constants, parameters, numbers.
11. The sizes of buffers and other stabilizing stocks, relative to their flows.
10. The structure of material stocks and flows.
9. The lengths of delays, relative to the rate of system change.
8. The strength of negative feedback loops.
7. The gain around driving positive feedback loops.
6. The structure of information flows.
5. The rules of the system.
4. The power to add, change, evolve, or self-organize system structure.
3. The goals of the system.
2. The mindset or paradigm out of which the system arises.
1. The power to transcend paradigms.
```

When you are trying to change a system and it feels too hard, a reliable trick is to find out where you are in Donella’s list and work your way downwards.

I have in my head a set of other questions I also like asking:

- **What do people really want?** Usually it is something simple, but not easy. For businesses, this involves identifying [Jobs to Be Done](https://jtbd.info/). For people, Maslow’s Hierarchy is a good reference, as is the list of Things You Can’t Buy: Happiness, Freedom, Time, Health, Wealth, Family, Purpose, and so on.
- **What are the physical limits?** For example, the speed of light, but also you can do thought experiments on [the limits of Moore’s Law vs Wirth’s Law](https://www.swyx.io/writing/collapsing-layers/) or use [Big O notation to model scaling factors of Personal Growth](https://www.swyx.io/writing/big-l-notation/)
- **What are the units of output?** Related to systems thinking, but this is a reductive method that has been very helpful in taking the hype out of tech startups and reducing Uber and AirBnb to driver miles and room nights.
- **What is your success metric?** How do you know if you succeeded? Starting with the End in Mind is a [good habit for productivity](https://www.franklincovey.com/the-7-habits/habit-2.html) but [Christine Yen likes to ask this to help guide what Honeycomb.io does](https://youtu.be/VA0b6v9vaEM).
- **Who cares?** [Don Valentine’s](https://www.sequoiacap.com/article/remembering-don-valentine/) cryptic [two word](https://www.swyx.io/writing/two-words) test on who the end customer really is and how much they care.
- **What are the rules of the game, and how are they changing?** When you play any game, you first find out the current rules for winning, but you must also find out how the rules are changing in order to win in future. This is also called [Game vs Metagame](https://www.swyx.io/writing/learn-in-private/).

In the software domain, [Will Larson](https://lethain.com/systems-thinking/) is a leading voice on how to apply systems thinking to engineering management.

<a id="further-reading"></a>

## 17.5 Further Reading

- [Napkin Math](https://github.com/sirupsen/napkin-math)
- [Boring Technology](http://boringtechnology.club/#23)
- [Wait But Why on Elon Musk](https://waitbutwhy.com/2015/11/the-cook-and-the-chef-musks-secret-sauce.html)
- [Neil Kakkar on First Principles Thinking](https://neilkakkar.com/A-framework-for-First-Principles-Thinking.html)
- [Donella Meadows on Leverage Points](http://donellameadows.org/archives/leverage-points-places-to-intervene-in-a-system/)
- [Li Haoyi on First Principles](http://www.lihaoyi.com/post/FromfirstprinciplesWhyIbetonScalajs.html)
- [Venkatesh Rao on the Cactus and the Weasel](https://www.ribbonfarm.com/2014/02/20/the-cactus-and-the-weasel/) - the difference between having strong views and holding views strongly. We should ideally [state the strength of our beliefs in decibels](https://news.ycombinator.com/item?id=24864782).
