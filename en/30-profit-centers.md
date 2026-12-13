# 25 Profit Centers vs Cost Centers

As an employee, you should be aware of whether you work in a “profit center”, a “cost center”, or an “investment center”. This is a somewhat artificial, and arguably toxic, classification, but it can predict company behavior, so it is worth discussing.

<a id="a-disclaimer"></a>

## 25.1 A Disclaimer

If you see people acting one way while vehemently denying it, you may have hit on some fundamental, inconvenient, truth. That is how I warily, carefully, approach this loaded topic. It is extremely loaded because it concerns the relative worth of employees, which is *not at all* polite conversation.

My only goal here is to offer you first exposure to the received wisdom on this topic for those who haven’t even heard of this, and then to leave you to come to your own conclusions. I don’t even know how to feel about it myself, apart from the fact that I very definitely have mixed feelings on the topic.

<a id="definitions"></a>

## 25.2 Definitions

Alright, I’ve covered my ass. Here goes:

- **Profit centers** bring in money to the company. There is no limit to how much they can bring in, however their outcomes are not always within their control (e.g. due to the economy and competitive landscape).
- **Cost centers** spend the company’s money as efficiently as possible. The maximum possible savings is 100%, however, paradoxically, cost centers derive political power from the size of spend, so they have an incentive not to make too much change. Controlling spending is more predictable than generating revenue (as it is tied to more things within company control).
- **Investment centers** hemorrhage the company’s money today in hopes of profit tomorrow. This can take the form of conducting R&D, or creating *loss leaders* that draw future customers.

Now, as a developer in a dev team: **Which are you in?** Which do you *want* to be in?

The problem is that these concepts don’t exist in formal accounting. They are a matter of *perception*, and therefore sometimes the subject of intense politics and spin:

- An out of control cost center might justify itself as an investment center based on promising future benefit that never arrives.
- A desparate or greedy profit center might find a loophole that lets them book profit upfront and misattribute the true cost to a cost center.
- Investment centers get set up when business is going well, waste money for years with no accountability, and get shut down at the first sign of trouble.

These shenanigans aren’t theoretical, they *happen all the time*.

<a id="close-to-the-money"></a>

## 25.3 “Close to The Money”

Time for a quick anecdote to help you understand how real this is outside of tech.

When I was in investment banking, we not only directly acknowledged the profit center/cost center divide, we formalized it in department group names:

- “Sales and Trading” and Corporate Finance directly dealt with clients, closed deals, and booked revenues, hence they were the **Front Office**.
- Risk and Compliance reviewed deals for regulatory, market, and counterparty exposure limits, therefore they were the **Middle Office**.
- Accounting, Logistics, and Operations did the dirty jobs of confirming and clearing trades with their counterparts at other institutions, the final step of any trade or deal, hence they were the **Back Office**.

The bewildering array of departments in the bank was originally hard to remember, until a trader pulled me over and explained, “Look, it’s simple. You make more money the closer you are to The Money.” (In a bank, “The Money” meant either the clients, who had the money, or having executive decision on deals, where the bank made money.)

It was true. Front Office people could make millions as a cut of the revenue they brought in. Sharp suits, flashy smiles, corner offices, busy busy. Middle Office people mostly consisted of retired Front Office people or model quants (people who measure risk rather than take it). Back Office was generally the lowest paid and had the worst literal office space and budget. Dim lighting, TPS reports. Promotions went one way (from Back to Middle to Front) but never the other.

Can you spot the profit center and the cost centers? Look, I pass no judgment on whether this is the right way to run a business and treat employees. I merely observe that this is a thing that happens.

It isn’t about power - if you screwed up something, the social structure inverted. Middle Office’s sole job is to rein in Front Office people when they overstep, and Back Office can make Front Office’s lives a living hell pretty much on command, as there is always something they screwed up.

We had no “investment centers” - banks aren’t in the business of innovation or rapid customer acquisition. I’d say they’re pretty rare in most companies, but tech companies may have them because they understand the importance of playing long term games. This is one of the responsibilities of the CTO compared to the VP of Engineering.

If you are interested in doing research and doing cutting edge work, get an Investment Center job, free from the shackles of financial accountability. You’ve probably heard of the amazing advancements that came out of [Xerox PARC](https://en.wikipedia.org/wiki/PARC_(company)) and today [Microsoft Research](https://www.microsoft.com/en-us/research/) and [Google X](https://x.company/) are probably its spiritual successor. However it is true that [there are much fewer corporate research labs today than before](https://blog.dshr.org/2020/05/the-death-of-corporate-research-labs.html).

<a id="profit-center-cost-center"></a>

## 25.4 Profit Center, Cost Center

Profit Center “budgets” are “revenue budgets” - i.e. how much they are on hook to make according to that year’s plan. Profit Centers think about growth, and what could go *right*. Cost Center budgets are what we normal human beings call budgets - an amount of money set aside that you are cleared to spend. Cost Centers think about efficiency, and what could go *wrong*.

Profit Center headcount is based on external opportunity - if someone with a great network can be brought in that will boost revenues, or a new market opportunity opens up that requires more hires, objections are few and far between.

Cost Center headcount is based on internal efficiency - you look for credentials, stability, track record, and you win by doing more with less. Headcount increases go through heavy vetting and political horsetrading (not always true; a company in hypergrowth may actually need to grow Cost Centers faster than any other department).

When the company isn’t doing well, the company is loath to let go of top Profit Center people, because they have to do the math around the loss in revenue vs the money saved. Cost Center people are net money burners though, so it is easier to let some go and ask those who remain to do more. This isn’t always true; when the economy is tanking or the competitive landscape has shifted, there might be not enough market opportunity to keep around Profit Center people. If your company has salespeople, talk to them about how they break down sales pipelines for more information.

Profit Centers and Cost Centers can’t live without each other. They are partners more than competitors. Profit Centers don’t deserve 100% credit for all the profit they make, because Cost Centers make it possible for them to get that revenue. Cost Centers aren’t to blame for 100% of the money they spend, because they to a large part spend it on behalf of Profit Centers. And yet companies sometimes forget.

If you personally have been through some of this - I’m sorry for bringing it up - but also we should consider where the developer sits in all of this.

<a id="the-developers-choice"></a>

## 25.5 The Developer’s Choice

Where does the developer sit? There’s a take going around that developers are treated like profit centers but are just highly paid cost centers. I don’t know that it’s always true. It is all a matter of framing.

On one hand, developer efficiency is a point of pride. The company does want you to get more done with less. Developers don’t have direct revenue attribution, and dev teams sure do spend a lot of money. When you design scalable systems, you are “doing more with less” - hopefully the cost to maintain the system grows sub-linearly relative to the number of users of the system, for example. Arguably you are a high-performing cost center.

On the other, developers are highly paid, highly in demand, have great offices, and when a new market opportunity opens up, more developers are needed to write the code to go after that opportunity. When you create a feature used by millions, like Snapchat Stories or Facebook’s Newsfeed, that then drives billions of market value to the company, you are most definitely a profit center.

You can make a good case for either side, even for the exact same job! Consider the Billing Engineer - their job is to make sure bills go out, and payments get processed, with discounts, dunning, and upgrades applied appropriately. Seems like a reliability/stability/efficiency issue. But if they make even a 1% improvement in recovery rates, that’s real money. You literally cannot get closer to The Money than the Billing Engineer.

I think what you are depends on how you are perceived by management. If you sit on a product team that is going gangbusters, you are now a profit center, because you helped make that. If you work on a project that doesn’t make revenue yet, you work on an investment center. If your company/team/manager fails to translate your work into business results, you are a very expensive cost center. Regardless of what you are, **it is possible to do well in any of these roles** by beating expectations. Just understand how beating your quarterly goals might not translate to long term reward from the company if you’re simply in the wrong strategic place at the wrong time.

The entire Strategy section of this book is dedicated to helping you select projects and companies where you will be a profit center, and if you aren’t in one, to understand how to potentially turn or pitch your work into something that is a profit center. But regardless of where you sit, do always acknowledge the contributions of the people who helped you along the way.
