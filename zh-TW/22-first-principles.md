# 17 第一性原理思考

第一性原理思考（First Principles Thinking，FPT）是從毫無疑義的基本事實出發，一步步往上建構出對現實的某種願景或解釋。它靠的是演繹推理，而不是類比或訴諸權威。有人稱它為 [Dumbest Thing Smart People Do](https://medium.com/@byrnehobart/reasoning-from-first-principles-the-dumbest-thing-smart-people-do-46ff1cbba867)（聰明人做的最蠢的事）。

[Big O 表示法](https://rob-bell.net/2009/06/a-beginners-guide-to-big-o-notation)是許多開發者第一次接觸 FPT 的地方。身為開發者，學會從第一性原理推理，能讓你看見所有工程工作背後更大的全貌，從專案估時到技術評估都是如此。當你對手上的工具越來越熟悉，就該開始把眼光放到工具之外，去看它們底層的模式與限制。這是你在「從初階到資深」（[第 5 章](10-junior-to-senior.md)）的過程中，會經歷的關鍵轉變之一。

逼自己跳脫標籤去思考。像「它 production ready 了嗎？」、「它能 scale 嗎？」或「它是不是快到飛起來？」這類問題，一旦脫離你自己的情境，就幾乎沒有意義。想看看對這件事**超爆笑**的詮釋，可以看這支[兩位開發者討論 Node.js 技術優劣的惡搞影片](https://www.youtube.com/watch?v=bzkRVzciAZg)。它好笑，是因為它很真實。有太多新手開發者，以及為數不少的資深開發者，用標籤來思考、用標籤來講話，而且從來不往下深究。學著拆解事物如何運作，然後根據第一性原理推導出你自己的答案。

當有人告訴你某件事做不到，第一性原理會幫你問出「為什麼不行？」反過來說，如果你被指派去做一件不可能的事，第一性原理會幫你把問題拆解成一組基本事實，迅速證明它不可行。

- 大家都知道 Jeff Dean 在 Google 會四處傳閱一份簡短的清單 [Latency Numbers Every Programmer Should Know](https://gist.github.com/jboner/2841832)，提醒開發者：想讓橫跨大西洋的來回傳輸快過 150ms 完全是白費力氣，因為這受限於光速。
- John Carmack 在研究手勢介面時指出，[思考的速度只有 110m/s](https://twitter.com/ID_AA_Carmack/status/1260698271422570497)，這等於在你的手臂上放了 9ms 的延遲。對他所在的人機介面領域來說，這是一記非常清醒的當頭棒喝。
- 你也可以為自己的領域整理一份基本事實清單，用來做 [Napkin Math](https://github.com/sirupsen/napkin-math)。

對不可違背的真理有扎實的掌握，能幫你破除迷思。當你把一整包東西拆開來看，不管它是系統、產品、函式庫還是信念，如果它的限制並不是其各部分的總和與 [Amdahl 定律](https://en.wikipedia.org/wiki/Amdahl%27s_law)所必然要求的，那裡大概就有機會。

諷刺的是，許多解說 FPT 的文章（[1](https://fs.blog/2018/04/first-principles/)、[2](https://jamesclear.com/first-principles)、[3](https://blog.useproof.com/first-principles/)）一開頭就訴諸權威，例如 [Naval Ravikant](https://twitter.com/naval/status/944303595771412480)、[Charlie Munger](https://fs.blog/2018/04/first-principles/) 或 [Elon Musk](https://www.youtube.com/watch?v=NV3sBlRgzTI)。在近年的記憶裡，Elon 大概是推廣它最力的人，但如果你非得靠權威才會被說服，那你其實還沒抓到 FPT 的重點。

要擁抱 FPT，你需要了解邏輯與知識論這兩門哲學。

<a id="logic"></a>

## 17.1 邏輯

> 邏輯是對論證的分析與評估。

我第一次接觸這個，是透過我在初級學院時的哲學講師 Lionel Barnard（他其實應該教經濟學，卻偏好把我們班變成[一個小型的 PPE 學程](http://www.ox.ac.uk/admissions/undergraduate/courses-listing/philosophy-politics-and-economics)，來滿足我們的求知慾）。我尤其一直偏愛[三段論](https://en.wikipedia.org/wiki/Syllogism)這種格式，它的形式像這樣：

- 1：所有人都會死。
- 2：所有希臘人都是人。
- 因此：所有希臘人都會死。

「因此」代表的是前兩個命題在邏輯上必然、必然到近乎廢話的結果。數學和其他基礎科學裡，很多證明就是建立在這上面——拿 N 個事實，把它們放在一起，推導出一個新的、更有用的事實，而且它跟原本那些事實一樣真實，因為它就是建立在它們之上。

不過，如果你只仰賴事實，是走不了多遠的，因為未知數、不確定或隨機的過程，遠比事實多得多。所以你可以用[公理](https://en.wikipedia.org/wiki/Axiom)來補充你的三段論——也就是你認定為真的假設。你「不必」證明它們為真，但你可以透過演繹來說明：在一組大家都認可的假設之下，可以得出邏輯上站得住腳的結論。*這實在太棒了*，因為這讓你可以把自己的信念一條一條列出來。一旦你的假設被證明是錯的，你也能立刻改變想法（這特別好用，因為你[無法證明否定命題](https://en.wikipedia.org/wiki/Evidence_of_absence)）。

這樣很好啊——誰會反對邏輯呢？

事實上，邏輯演繹有它的極限，而且其實要花上多得多的力氣（要蒐集事實——有時候[你以為是真的東西並不是真的，社會科學的再現性危機就是一例](https://en.wikipedia.org/wiki/Replication_crisis)——還要驗證整條邏輯論證鏈的完整性），而我們實際運作時遠遠更常用的方法是歸納。這是我們在知識論裡研究的東西。

<a id="epistemology"></a>

## 17.2 知識論

> 研究知識的本質、證成，以及信念的合理性的學問。

知識論處理的問題是：**我們怎麼知道我們以為自己知道的事**。

研究[確定性](https://en.wikipedia.org/wiki/Certainty)的取徑有很多種，所以我會毫不在意地略過其中大部分，只對比兩種：**歸納 vs 演繹**。

我在前面已經介紹過**演繹推理**——給定一組一般性的基本事實，我們盡可能往上建構，得出有用的一般性結論。

**歸納推理**則相反——拿特定的真實世界觀察，把它們推廣成一般性的真理。這在「太多」方面都有問題，而我們知道[歸納問題](https://en.wikipedia.org/wiki/Problem_of_induction)已經好幾百年了。然而，我們大多數人就是這樣在經營事業、過生活，以及建立核心信念體系的。

歸納有一種不知不覺的說服力：看到有人拿單一則軼事去推論到所有人身上，你可能會笑他。但在哲學上，這只比做一份母體調查再去推論稍微糟一點而已，而後者又只比往*外*看、看看還有什麼東西存在，就推斷那是*能夠*存在的全部（也就是俗話說的[井底之蛙](https://www.nyrb.com/products/the-frog-in-the-well)）稍微糟一點而已。

*我們每天都在這樣做*。我們用統計和數字把它包裝起來，讓它感覺更像真的。我們說自己是*實證的*或*資料驅動的*。我們看一個人的履歷來評估他勝任某份工作的能力——乍看之下無可挑剔，直到你發現，只要出現「A 讀過 Harvard」或「B 就是把 X 的 ARR 從 1,000 萬做到 1 億的那個人」，大家的看法就會差多少，而且默默假定那些成就可以原封不動搬過來。在為某件事徵人時（比方說一份 React 的工作），比起*有能力*做這件事的人（任何在 JavaScript 或網頁開發上有豐富經驗的人），我們會過度看重做過這件事的人（上一份工作就是寫 React）。我們追新聞、追趨勢、關注競爭對手、鄰居、同儕、名人、朋友和家人，而這些就構成了我們的現實。卻很少[質疑它的本質](https://twitter.com/hbo/status/783075652060663808?lang=en)和極限。

歸納與演繹的地位並不對等。一般而言，歸納用的資料點容易取得得多，而演繹用的事實則恆久得多，但要確立下來代價很高。只有邏輯學家、數學家和理論物理學家，才有完全從第一性原理出發的餘裕。其他所有人都得憑信念接受一些公理將就著用，才有希望走到某個有用的地方。問題出在我們走過了頭，用公理和未經檢驗的既有智慧，建構出整個世界觀。人類「超會」根據眼前的資料點[事後套用解釋／合理化](https://en.wikipedia.org/wiki/Rationalization_(psychology))，卻很不擅長檢視自己信念的基礎。

> 「1500 年前，每個人都『知道』地球是宇宙的中心。500 年前，每個人都『知道』地球是平的。而 15 分鐘前，你『知道』這顆星球上只有人類。想像一下你明天會『知道』什麼。」——*[Men in Black](https://www.quotes.net/mquote/61238)*

正面處理你的知識論，對做決策非常重要——因為如果你不知道*你是怎麼知道你所知道的事*，那你又怎麼能對基於那些知識所做的決定有任何信心？

承認知識論的存在，對建立心智模型也很重要——因為你可以選擇在你的解釋裡塞滿一堆偶然的垃圾複雜度，它唯一的優點是真實存在；或者你可以從一組無可辯駁的基本事實出發，往上建構出某個理論上可能的東西。

<a id="applications"></a>

## 17.3 應用

我的演講 [Getting Closure on Hooks](https://www.swyx.io/speaking/react-hooks/) 曾被人稱為一場「第一性原理」演講，[後續談 Concurrent React 的那場](https://egghead.io/lessons/react-egghead-talks-concurrent-react-from-scratch?af=95qfq1)也是。我認為所有「從零打造」（*From Scratch*）類型的演講和部落格文章，像是[這篇談 React Router 的](https://tylermcginnis.com/build-your-own-react-router-v4/)、[這個談 Redux 的](https://egghead.io/courses/getting-started-with-redux)，或是[這個談硬體與軟體介面的](https://www.nand2tetris.org/)，都是很棒的第一性原理素材。甚至還有一整個 repo 專門收錄 [GitHub 上的 Build Your Own X 專案！](https://github.com/danistefanovic/build-your-own-x)

不過當然，第一性原理的應用範圍遠遠超出程式碼。[Drake 方程式](https://en.wikipedia.org/wiki/Drake_equation)就是一個很有名的例子，它用第一性原理拆解我們銀河系裡外星文明的數量。從[音樂](https://www.lightnote.co/)到[計算機](https://www.nand2tetris.org/)（再到程式職涯！），你都可以用第一性原理來解釋。

<a id="systems-thinking"></a>

## 17.4 系統思考

更廣泛地說，為任何系統找出一組可量化的第一性原理，[現在正以「系統思考」之名蔚為風潮](http://donellameadows.org/archives/leverage-points-places-to-intervene-in-a-system/)，以下引用 Donella Meadows：

**介入系統的著力點**（依效果由低到高排列）：

```
12. 常數、參數、數字。
11. 緩衝與其他穩定性存量的大小（相對於其流量）。
10. 實體存量與流量的結構。
9. 延遲的長度（相對於系統變化的速率）。
8. 負回饋迴路的強度。
7. 驅動正回饋迴路的增益。
6. 資訊流的結構。
5. 系統的規則。
4. 增加、改變、演化或自我組織系統結構的力量。
3. 系統的目標。
2. 孕育出這個系統的心態或典範。
1. 超越典範的力量。
```

當你想改變一個系統卻覺得太難時，有個可靠的訣竅：找出你在 Donella 這份清單上的位置，然後一路往下走。

我腦中還有另一組我也很喜歡問的問題：

- **大家真正想要的是什麼？** 通常是很簡單、但不容易的東西。對企業來說，這牽涉到找出 [Jobs to Be Done](https://jtbd.info/)。對個人來說，Maslow 的需求層次是很好的參考，另外還有那份「錢買不到的東西」清單：快樂、自由、時間、健康、財富、家庭、人生目的，等等。
- **物理極限在哪裡？** 例如光速，不過你也可以針對 [Moore 定律 vs Wirth 定律的極限](https://www.swyx.io/writing/collapsing-layers/)做思想實驗，或是用 [Big O 表示法為個人成長的規模因子建模](https://www.swyx.io/writing/big-l-notation/)
- **產出的單位是什麼？** 這跟系統思考有關，不過它是一種化約的方法，在戳破科技新創的炒作時非常好用，可以把 Uber 和 AirBnb 化約成司機里程數和住房晚數。
- **你的成功指標是什麼？** 你怎麼知道自己成功了？以終為始是[提升生產力的好習慣](https://www.franklincovey.com/the-7-habits/habit-2.html)，而 [Christine Yen 喜歡用這個問題來引導 Honeycomb.io 該做什麼](https://youtu.be/VA0b6v9vaEM)。
- **誰在乎？** 這是 [Don Valentine](https://www.sequoiacap.com/article/remembering-don-valentine/) 那道耐人尋味的[兩字](https://www.swyx.io/writing/two-words)測驗（Who cares?），問的是最終客戶到底是誰，以及他們有多在乎。
- **遊戲規則是什麼，又正在怎麼改變？** 玩任何遊戲時，你會先弄清楚目前的致勝規則，但你也必須弄清楚規則正在怎麼變，才能在未來獲勝。這也叫做 [Game vs Metagame](https://www.swyx.io/writing/learn-in-private/)。

在軟體領域，[Will Larson](https://lethain.com/systems-thinking/) 是把系統思考應用到工程管理上的代表性人物。

<a id="further-reading"></a>

## 17.5 延伸閱讀

- [Napkin Math](https://github.com/sirupsen/napkin-math)
- [Boring Technology](http://boringtechnology.club/#23)
- [Wait But Why 談 Elon Musk](https://waitbutwhy.com/2015/11/the-cook-and-the-chef-musks-secret-sauce.html)
- [Neil Kakkar 談第一性原理思考](https://neilkakkar.com/A-framework-for-First-Principles-Thinking.html)
- [Donella Meadows 談槓桿點](http://donellameadows.org/archives/leverage-points-places-to-intervene-in-a-system/)
- [Li Haoyi 談第一性原理](http://www.lihaoyi.com/post/FromfirstprinciplesWhyIbetonScalajs.html)
- [Venkatesh Rao 談 The Cactus and the Weasel](https://www.ribbonfarm.com/2014/02/20/the-cactus-and-the-weasel/)——擁有強烈的觀點，跟強烈地堅持觀點，兩者的差別。理想上，我們應該[用分貝來表示自己信念的強度](https://news.ycombinator.com/item?id=24864782)。
