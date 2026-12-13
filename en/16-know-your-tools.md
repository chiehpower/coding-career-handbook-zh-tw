# 11 Know Your Tools

You skim over a lot in your learning. This is because developer marketing is *heavily* incentivized to make things look easy. Look how fast you can do X! Look how few lines of code it takes to do Y! It works, and you benefited by getting productive fast.

But soon enough you run into problems. Your “Hello World” stops working when you deploy it (most tutorials neglect deployment instructions). Your code is insecure (security makes for slow demos). You are scared to make changes to your config because it blows up when you so much as *look* at it.

It’s not your fault, but it’s in your power to fix your gaps. The tutorial/bootcamp gave you a head start, now you have to go the distance.

**A poor craftsperson blames their tools. A great craftsperson knows their tools intimately.**

If you’re a frontend dev: Learn Webpack. Learn Babel. Learn what the CSSWG and TC39 do. Heck, learn Javascript and CSS all over again. Did you know you can use the Chrome Devtools as a profiler and an IDE? Learn bash. Learn git. Learn CI/CD. Open `node_modules`. Yeah, it’s a lot, and nobody knows everything. But take the effort to learn the tips and tricks and failure modes of your tools.

Equally important is figuring out what is OK to miss. I have my list, if I shared it I’d piss off a lot of people. But there are some things you will use daily in whatever career you end up in, and some other things seem important but are really just nice-to-have. Figure out the difference. Tech is a house of cards a mile high, abstractions atop abstractions. Lower levels of abstraction have a longer half-life than higher ones. Kyle Simpson says you should **learn one abstraction level below where you work**.

<a id="avoid-fomo"></a>

## 11.1 Avoid FOMO

Your favorite thought leader says you should check out ReasonML, is Javascript dead? Why the hell do people want to kill Redux so bad? Is CSS-in-JS literally the devil? Vue passed React in Github stars, should you pivot to Vue? I dunno, *do you get paid in Github stars?*

Fill in -your- gaps. **Read technical books cover to cover**. For <$100 and a few focused days you can download world class expertise on anything.

Focus on you and your employer’s needs. There are so many opportunities in tech that you can pretty much pick out your turf and play entirely within it AND be completely ignorant of all the other stuff AND still do great!

Don’t get me wrong: I’m a big fan of playing the meta-game. It is possible to make strategic blunders but it’s also impossible to avoid them altogether. Stop trying. It’s much better to focus on the “good enough” and be directionally but not literally correct ([Chapter 16](21-good-enough.md)). **The goal is to be accurate, not precise**. Try your best to be right, but don’t worry when you’re wrong.

<a id="beyond-the-tool"></a>

## 11.2 Beyond the Tool

There’s more to knowing your tools than just knowing *what* they are. Your tools will stop serving you well when your needs go beyond the scale and speed assumptions they were designed for. In those cases, knowing the **design patterns** that underlie those tools, and being able to look for new tools or make your own will come in extremely helpful.

There’s also the *why* and the *who*. Who made the paradigms we live in now? Who’s maintaining it today? Why is the API the way it is? Why did it change from past versions? (If you’re feeling adventurous: *how* does the tool work under the hood?) Let your intellectual curiosity carry you and fill in your lack of experience with research that nobody else bothers to do.

To give you an example knowledge graph traversal with React: Many workshops portray “Advanced React” as using some lesser known hooks or deploying production metaframeworks like Next.js. But this omits so much:

- What did the [initial prototype of React](https://github.com/jordwalke/FaxJs) look like?
- How did React [first find significant outside traction](https://futureofcoding.org/episodes/011) with the Clojurescript community?
- What are the founding principles behind React’s [initial](https://github.com/reactjs/react-basic/pull/7) and [ongoing](https://www.swyx.io/speaking/react-from-scratch/) design?
- What conventional wisdom is [regretted](https://twitter.com/dan_abramov/status/1064248583229243392) or [often misunderstood](https://twitter.com/dan_abramov/status/984102762865745920) about React?
- What [APIs were tried and failed](https://cdb.reacttraining.com/react-call-return-what-and-why-7e7761f81843), and why did they not succeed?
- How do you [contribute to React](https://www.swyx.io/speaking/contributing-to-react/) and [how would you add a new feature](https://www.youtube.com/watch?v=aS41Y_eyNrU)?
- What do people who use React’s major alternatives say about [React’s tradeoffs](https://www.youtube.com/watch?v=ANtSWq-zI0s&vl=en) and [drawbacks](https://blog.jim-nielsen.com/2019/thoughts-on-rich-harris-talk/)?
- If you can make [a tiny clone of React](https://preactjs.com/) that does everything you normally use React for, [what else does React do](https://preactjs.com/guide/v10/differences-to-react) that you don’t know about?

Swap React for whatever technology you are trying to learn. Knowing *how* to know your tools is timeless. Be able to explain them from first principles ([Chapter 17](22-first-principles.md))!

Compared to other academic pursuits, there could not be an easier subject matter to research, this stuff is literally all online and version controlled with git, and all the people involved are still alive and easily contactable.

And when you’ve filled something in, when you’ve found something cool in your research, write it up. Preferably in public!
