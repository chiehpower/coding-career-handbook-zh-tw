# 40 The Operating System of You

Human “hardware” doesn’t differ by much. We have mostly the same bodies. We consume and exert the same amount of energy. 70% of us have IQ’s between 85-115. Just a 30-point difference.

Therefore the spectacular variations in human performance we observe **must be due to the “software” we run**.

Here’s the kicker: **software can be upgraded**.

> “Human beings are works in progress that mistakenly think they are finished.” - *[Dan Gilbert](https://www.youtube.com/watch?v=XNbaR54Gpj4&feature=youtu.be)*

> Author’s Note: This chapter has been [given as a talk at CascadiaJS 2020](https://www.youtube.com/watch?v=D-Sj6jo4o1I) with more examples.

<a id="your-applications"></a>

## 40.1 Your “Applications”

Throughout this book, I have endeavored to give you the knowledge you need to succeed, but I have intentionally structured it in a nonlinear fashion. The idea is that throughout your 4-8 year early dev career, you will be able to revisit different parts of this book as they become relevant.

In other words, I have installed **35 new applications** into your memory that you can boot up and run on demand. I really hope you use them well.

**Tactics** are like utilities. You pull them up for a quick reference when you need them, drop them again when you are done.

**Strategies** are like big apps. You will almost constantly run them and all your data is in them, so you take your time to choose. Slack or Discord? Notion or OneNote? Figma or Sketch? Visual Studio or IntelliJ?

**Principles** are like daemons (*or services, which is Windows’ much less interesting word for the same thing*). You should always have them on. They protect you from malware, they prompt you to take action, they help you handle the thousands of inbound decisions and choices that you make every day.

If you find any bugs in these apps, [send a bug report to me](https://twitter.com/swyx)!

But what about your underlying **operating system** itself? Who is taking care of that? That’s where your underlying **Habits** come in. If your **Principles**, **Strategies** and **Tactics** operate at the conscious level, then your **Habits** work on your subconscious.

> “I’m not a great programmer; I’m just a good programmer with great habits.” *- [Kent Beck](https://www.jorgemanrubia.com/2019/09/19/programming-quotes-that-blew-my-mind/)*

![Layered model with broad principles as the foundation, strategies building on those principles, and specific tactics forming the narrow top layer.](../images/file36.png)

*Operating System of You*

<a id="coding-career-habits"></a>

## 40.2 Coding Career Habits

Because your habits are automatic, and regular, they have *tremendous* compounding power, both good and bad. The authorities on this are James Clear’s [Atomic Habits](https://www.amazon.com/Atomic-Habits-Proven-Build-Break/dp/0735211299), Charles Duhigg’s [The Power of Habit](https://charlesduhigg.com/the-power-of-habit/), and Stephen Covey’s [7 Habits of Highly Effective People](https://www.goodreads.com/book/show/36072.The_7_Habits_of_Highly_Effective_People?ac=1&from_search=true&qid=BD2xhTaw8s&rank=1) - they offer more detail than I can do justice to here, so I recommend you read them.

> “**Your outcomes are a lagging measure of your habits.** Your net worth is a lagging measure of your financial habits. Your weight is a lagging measure of your eating habits. Your knowledge is a lagging measure of your learning habits. Your clutter is a lagging measure of your cleaning habits. **You get what you repeat.**” - [James Clear](https://twitter.com/jamesclear/status/952316052599427072)

However, it is possible to stretch our “Operating Systems” analogy further. We can think about how we can take the concrete concepts we have learned from half a century of programming operating systems, and apply them to the rather fuzzier goal of running our careers and lives.

<a id="your-firmware"></a>

### 40.2.1 Your “Firmware”

The first category of habit to get control of are the habits that directly operate your “hardware”: **Your physical and mental health**. Family, faith, hobbies, fitness, sleep. If these habits aren’t maintained well, they can cause a hard-to-diagnose system failure in yourself.

Sleep is important, not least because we spend a third of each day doing it. You should know [Why We Sleep](https://en.wikipedia.org/wiki/Why_We_Sleep).

> “Sleep produces complex neurochemical baths that improve our brains in various ways. And it “restocks the armory of our immune system, helping fight malignancy, preventing infection, and warding off all manner of sickness.” In other words, **sleep greatly enhances our evolutionary fitness**—just in ways we can’t see.” *- [Bill Gates](https://www.gatesnotes.com/Books/Why-We-Sleep)*

Don’t forget to sweat your **ergonomics** too. Consider this basic 4 step checklist from [Pieter Levels](https://levels.io/rsi/):

- Is your screen at arm length away from you?
- Is the top of your screen at the same level as your eyes?
- Is your elbow in a 90° rectangular angle on the table?
- Are your feet on the ground?

As [Scott Hanselman says](https://twitter.com/shanselman/status/1256499721029316608):

> “Take care of yourself. This job can destroy your hands, back, shoulders. Walk, talk, stand, squat, whatever. **Your hands and back and brain are your money.** Treat them right now and they’ll last you 30-50 years.”

[Repetitive Strain Injury](https://en.wikipedia.org/wiki/Repetitive_strain_injury) can end your coding career unexpectedly. It doesn’t feel serious at first, but accumulated damage over years can be too late to reverse when it starts getting serious. Check [my compilation of RSI resources](https://www.swyx.io/rsi-tips/) for more.

<a id="your-external-devices"></a>

### 40.2.2 Your “External Devices”

The second kind of Habit handles all your interactions with everything directly connected to you that *isn’t actually you*. There are *many* such angles to consider, but I will pick out **Storage**, **Networking**, and **Virtualization** as examples.

Modern CPU’s have [a series of caches](https://en.wikipedia.org/wiki/CPU_cache), from L1 to [RAM](https://en.wikipedia.org/wiki/Random-access_memory). The further away you go, the slower the speed of recall. This is loosely analogous to the human [Forgetting Curve](https://en.wikipedia.org/wiki/Forgetting_curve). But for true, persistent, durable storage, we need to store our information on hard disks.

For humans, the most efficient form of storage is writing. Therefore the habit of **Writing A Lot** helps you increase the bandwidth of everything you communicate to your future self and the outside world. This seems costly in terms of time, but remember that the speed of most algorithms are *drastically* improved with just a little bit of memoization and judiciously stored data structures. Even [context switching](https://whatis.techtarget.com/definition/context-switch) becomes a lot cheaper!

Your current brain is good, but see what happens when you [build a “Second Brain”](https://fortelabs.co/blog/basboverview/) that does everything your first is bad at!

Computers got a lot more interesting once they started talking to other computers. In fact, there’s a rule for just *how much* more interesting: [Metcalfe’s Law](https://en.wikipedia.org/wiki/Metcalfe%27s_law) says the value of your network grows quadratically! This is why you are well served spending time building your network, including outside of your current company. Whatever you choose, whether **open sourcing your knowledge**, **speaking at conferences**, or **marketing yourself**, will help.

**Learning in Public** is so powerful precisely because it lets you do both Storage and Networking at the same time, with a built-in infinite feedback loop.

Finally, many apps are better easier run inside virtualized containers, where a constrained environment helps provide better reliability and scalability. In the same way, you can make your **environment** conducive to your productivity. Use an applied understanding of psychology to turn yourself [Indistractable](https://www.nirandfar.com/indistractable/), offering some process isolation from the diversions of our modern Attention Economy. Don’t overcomplicate your work rituals – start with simple tricks like [the Pomodoro Technique](https://en.wikipedia.org/wiki/Pomodoro_Technique) and work your way up. Learn [the impacts of your work environment on your own productivity and satisfaction](https://www.microsoft.com/en-us/research/publication/the-effect-of-work-environments-on-productivity-and-satisfaction-of-software-engineers/). Remote workers universally report much better productivity when they have a clear separation between where they work and where they sleep. Don’t run “work apps” in your “home container” and don’t intermix personal affairs with work!

<a id="your-scheduler"></a>

### 40.2.3 Your “Scheduler”

The third category of Habit concerns **your scheduler** (*also known as a process manager*). Does it drop tasks? Does it prioritize low priority tasks over high priority ones? Is it bad at task switching or terminating clearly stalled apps? If so, it may be buggy. **Get control of your schedule**. Create a single source of truth (per category), put everything in it, and make time for things that matter.

> Note: If you feel constant background anxiety and need a more prescriptive guide, the classic text on handling this is [Getting Things Done](https://gettingthingsdone.com/). If that goes *too far* and you want something more relatable to developers, see Marc Andreesen’s [Guide to Personal Productivity](https://pmarchive.com/guide_to_personal_productivity.html) (balance it with his [2020 update](https://www.theobservereffect.org/marc.html)).

To tell if things matter, defer execution as much as possible: **Say “No” more to your impulses and other people’s requests**. Just like you would want any API to behave, rejecting tasks is better than accepting and never doing them. Knowing how to say No well **Sparks Joy**.

Remember our biases in the Eisenhower Matrix - we often neglect the Not Urgent yet Important things for the Urgent yet Not Important ones:

![Eisenhower matrix with four actions: do an urgent task now, decide when to schedule it, delegate it to someone else, or delete it.](../images/file37.png)

*Eisenhower Matrix*

Almost every endeavor of lasting, long term value is Not Urgent, yet Important. If time is more valuable than money, then the skill of making time is *more valuable* than the skill of making money. **Learn to make time.**

> Note: an enhanced form of [this matrix is used by NASA to assess risk](https://nesslabs.com/nasa-risk-matrix): “Given that [CONDITION], there is a possibility of [DEPARTURE] adversely impacting [ASSET], thereby leading to [CONSEQUENCE].” Instead of Urgency and Importance, we consider Likelihood and Consequence.

**Strategy matters.** Make time for the big strategic decisions in your life. Time is uneven – Some years will pass like days, but some days will feel like years. You can’t control when your big career breaks will happen, but you can periodically step back to reassess the big picture, everything from **Business Strategy** to industry **Megatrends** to how you are progressing on **Career Ladders**. Luck will favor the prepared mind.

**When** you do work also matters. Your focus and energy do not stay constant at all times of the day. The science of [chronotypes](https://en.wikipedia.org/wiki/Chronotype) has found widespread acceptance and it is worth [figuring out which you are](https://www.cake.co/conversations/85qgS1V/the-power-of-when-or-what-s-your-chronotype-dolphin-lion-bear-or-wolf). This will help you batch focused work to times when your mental acuity is high, and leave administrative chores to afternoon lulls. The best discussion of this I’ve come across is Dan Pink’s [When: The Scientific Secrets of Perfect Timing](https://www.goodreads.com/book/show/35412097-when).

The idea of optimal batching doesn’t just apply to diurnal rhythms, it also applies to the work week. For example, [Sarah Drasner dedicates the start of her week to meetings](https://css-tricks.com/prioritizing/), and blocks out large chunks toward the end of the week for uninterrupted coding. Paul Graham’s term for this is [Maker’s Schedule, Manager’s Schedule](http://www.paulgraham.com/makersschedule.html) – if you have to do both, try to alternate between modes rather than constantly intermix them. [The road to burnout is paved with context switching](http://sophieshepherd.com/2017/06/14/learning-to-be-chill.html).

<a id="your-kernel"></a>

### 40.2.4 Your “Kernel”

The last kind of Habit is one I cannot articulate for you. You’ll have to find it within yourself. It has many names:

- Purpose
- Vision
- Mission
- Calling
- Intrinsic motivation

But I like the word **Drive**. Lose it, and you will eventually burn out. **Keep your drive alive**. In [Dan Pink’s book on the topic](https://www.danpink.com/drive./), he notes:

> “As children, we are driven by our inner desires to learn, to discover and to help others. But as we grow, we are programmed by our society to need extrinsic motivations: if we take out the trash, study hard, and work tirelessly, we will be rewarded with friendly praise, high grades, and good paychecks. Slowly, we lose more and more of our intrinsic motivation. **Extrinsic promises destroy intrinsic motivation.**”

If you were an operating system, this is your equivalent of [`pid 0`](https://www.quora.com/How-can-an-operating-system-be-reactive-in-the-low-level-and-not-requiring-a-main-loop-considering-they-are-already-event-based). The “system process” that makes your whole system run. It’s the process that runs all the other processes. Except instead of calling it a process, we might call it a principle. When you lack direction, when you have nothing else to do, when you have too much to do, or when everything is going horribly wrong, this is the one principle you fall back onto. We covered some in this book, but there are many more that could work for you. Pick one, internalize it, make it your guiding light, pass it on to others.

It took me >30 years to find mine, but you can have it too: **Lifelong learning in public**.

> “The worst thing you can ever do is think that you know enough. **Never stop learning. Ever.**” *- [Arnold Schwarzenegger](https://www.goodreads.com/book/show/31823677-tools-of-titans)*

<a id="recap-1"></a>

### 40.2.5 Recap

I am not the first to make the analogy of humans to computers – it makes sense that the same algorithms we use to maximize performance of our machines, are probably also great [Algorithms to Live By](https://www.goodreads.com/book/show/25666050-algorithms-to-live-by). But for our context, we just focused on four categories of habits:

- **Firmware**: Mental and Physical Health
- **External Devices**: Writing, Networking, and Environment
- **Scheduler**: Prioritization and Scheduling
- **Kernel**: Drive

Nobody is perfect at any of this – so don’t expect this of yourself. But every little bit you can do to improve your baseline habits helps. You can backslide on any given day, week, month, or year. It’s fine – just get back on the horse.

> “**Every action you take is a vote for the type of person you wish to become.** No single instance will transform your beliefs, but as the votes build up, so does the evidence of your identity. This is why habits are crucial. They cast repeated votes for being a type of person.” *- [James Clear](https://twitter.com/jamesclear/status/1048612840615997441)*

<a id="the-emotional-journey-of-your-coding-career"></a>

## 40.3 The Emotional Journey of your Coding Career

The ultimate “health check” for your “operating system” is **how you feel**. Your emotions and mental health. We haven’t talked much about it in this book, but **how you feel is valid and it matters**. It’s OK to take mental health days off work, and it’s OK to talk about your feelings and ask for help.

Our culture, our mentors, and even this book, venerates constant learning and [learning how to learn](https://max2c.com/learning-how-to-learn/). That is *great* for personal growth, but it has downsides.

We have so many workaholics that the industry constantly stresses [work life balance](http://katemats.com/letter-on-importance-of-work-life-balance/) and many successful people [ignore it](http://janjanjan.uk/2018/05/18/constant-learning-commitment-determination/). We will never be satisfied until we also [**learn how to be happy**](https://www.coursera.org/learn/the-science-of-well-being). Despite reading everything in this book, you’re still going to make strategic mistakes and tactical errors. **Learn to forgive yourself.** There will always be someone smarter, richer, better looking, more successful than you. Stop comparing yourself to them, just be better than you were yesterday. **Comparison is the death of joy**.

When we wake up one day and find what we have is **Good Enough**, we find *peace*.

Keep in mind the emotional journey of creating anything great:

![Emotional journey of creating something great, descending from initial excitement into a dark swamp of despair, crossing through persistence, and rising toward pride in the finished work.](../images/file38.jpg)

*The Emotional Journey of Creating Anything Great*

We all go through these peaks and troughs. You’ll feel this on any project, learning any skill, and *especially* when building a great coding career.

Everything that makes you **you**, is your operating system. Take care of it. It’s all you’ve got.
