# 24 押注技術

我們已經談過怎麼找到並選定一個專注的領域，也談過什麼時候該當專才、什麼時候該當通才。這兩件事都隱含著對某一項技術的押注。我們來談談押注的各種做法。

<a id="never-betting-on-anything"></a>

## 24.1 從不押注任何東西

> 「你並不會因為用憎惡的眼光看世界，就高人一等。」*—— François-René de Chateaubriand*

首先我們應該談談悲觀主義者那道陰鬱的幽影。要限制下檔風險，有個很棒的方法，就是乾脆永遠不冒任何風險。你常常會從厭世的開發者口中聽到這種論調，他們說某些技術被高估了，這點往往是對的，但他們同時也非常熱中於讓所有人知道自己有多不在乎。

這當然不是什麼好的個人品牌，但更重要的是，我總會想到那句老話：「**壞掉的鐘一天也會準兩次**」。沒錯，技術趨勢是循環的，舊的東西也常常又變成新的，但「技術從來沒有進步」這種說法，客觀上就是不對的。

悲觀主義者把技術看成一個來回擺盪的鐘擺，無止盡地滴答、滴答，卻哪裡也去不了。現實比較像是登山者上山的旅程，沿著一連串的之字形山路忽左忽右，有時候滑倒、有時候走進死路，但始終努力往上爬。

![憤世嫉俗的人把反覆的改變解讀成一個總會回到原點的鐘擺，建造者看到的則是之字形山路：方向雖然暫時反轉，卻仍然朝著目標往上爬。](../images/file21.jpg)

*憤世嫉俗者 vs 建造者*

套用 George Bernard Shaw 的話：

> 憤世嫉俗的開發者認為技術從來不會改變。樂觀的開發者則堅持不懈地嘗試改變技術。**所以一切進步都要靠樂觀的開發者**。

每個人都有權利在技術選擇上保守一點。但是，那些靠後見之明來下評斷的人，永遠不該貶低那些正試著打造未來的人所做的努力——**因為他們真的有可能成功**讓這些努力就此打住。

等到成功已經顯而易見之後才回頭去解釋它，我們也學不到任何東西。人類很擅長、甚至太擅長在*事後*（*ex post*）套上因果關係——太容易學到錯誤的教訓、印證既有的偏見、把「沒有證據」當成「證明沒有」。要學到這個世界背後真正的規則，科學方法是*事前*（*ex ante*）（也就是沒有後見之明的時候）就先提出假設，然後去檢驗那些理論。

比較有建設性的做法——同樣不必押注新技術——是單純提供過去的教訓。不從歷史中學習的人注定會重蹈覆轍，這句話是真的。

<a id="data-driven-investing"></a>

## 24.2 資料驅動的投資

另一種避開風險的方式，是先不下判斷，試著改用客觀的資料來決定怎麼押注。開發圈裡有一大堆空洞的指標——GitHub 星星數、npm 下載量、Hacker News 的推數、Twitter 上被提到的次數。甚至還有很棒的自動化工具在追蹤這些——在一般的開源領域，[the Changelog](https://changelog.com/nightly) 和 [Mikeal Rogers 的每日電子報](https://github.com/mikeal/daily)就是兩個例子。程式設計師問卷調查是另一種高層次趨勢資料的來源，例如針對程式語言的 [Tiobe Index](https://www.tiobe.com/tiobe-index/)、[GitHub Octoverse](https://octoverse.github.com/) 和 [StackOverflow](https://insights.stackoverflow.com/survey/2019) 調查，再來是針對特定生態系的，像是 [npm](https://www.businesswire.com/news/home/20190423005225/en/npm-Survey-What%E2%80%99s-New-JavaScript-2019) 和 [State of JavaScript](https://stateofjs.com/) 調查。在科技業之外，投資人常常用 [ExplodingTopics](https://explodingtopics.com/) 或 [RedditList](http://redditlist.com/) 這類追蹤工具，好在新趨勢出現之後晚一步跟上。

這些都還可以，但對於我們真正在乎的事——**這項技術對我們的需求有多大用處**——它們全都只是不完美的替代指標。原則上，資料越容易取得，價值就越低。我們之所以在乎熱門程度，是因為它能降低你的選擇所帶來的風險——bug 比較可能被抓出來，文件比較可能完整，也會有第三方函式庫來補上各種缺口。如果是真的很大的技術，也比較可能找得到工作。但是隨著我們身為開發者的能力和偏好逐漸成長，別人喜歡什麼，跟我們的關係就越來越小了。

> 註：更深入的討論請見**夠好勝過最好**（[第 16 章](21-good-enough.md)）！

<a id="how-to-be-early"></a>

## 24.3 如何搶在前頭

身為技術人，你會經常發現自己站在 Geoffrey Moore 所說的「鴻溝」的其中一邊，要嘛是早期採用者（Early Adopter），要嘛是早期大眾或晚期大眾（Early or Late Majority）的一員（*深入的說明請見[第 28 章](33-strategic-awareness.md)〈**策略意識**〉*）。提早押注技術對職涯的好處和風險，大家都很清楚，但值得討論的是要早到「*什麼程度*」，以及要在技術堆疊的哪一層冒險。

<a id="managing-risk"></a>

### 24.3.1 管理風險

押注技術的時候，你的首要工作是管理整體的技術風險，同時學會那些能幫你寫出更好軟體的新技術。技術是達成目的的手段。你應該盡量避免做出可能危及最終目標的押注。如果你的目標是找到工作，那你的風險胃納就相當低——只要把目標放在精通你想去的公司已經在用的東西就好。如果你的工作很穩定，或是已經有一套用得很順手的技術堆疊，那你就有比較高的風險胃納可以去擴充自己的工具箱。如果你想做的是「*真正最尖端*」的東西，那你絕對應該去嘗試各式各樣未經驗證的新做法。

[Thoughtbot](https://thoughtbot.com/) 和 [Echobind](https://blog.echobind.com/the-roi-of-self-directed-investment-time-for-software-engineers-a9ad633f882) 有個不錯的做法，我把它比喻成「**創新額度**（Innovation Credits）」。規則基本上是：替客戶專案挑選技術堆疊的時候，你只能挑一兩項新技術來用，其他的都應該是熟悉的技術。他們甚至做到每週撥出 1 天當作「投資時間」，並且在估時裡替可能出的差錯預留延遲的空間。你不必做到同樣的程度，但撥出一些探索的時間是個很棒的主意。

<a id="know-whats-missing"></a>

### 24.3.2 知道缺了什麼

當你一邊做東西、一邊對自己的技術堆疊越來越順手，你應該留意自己在哪些地方的生產力其實還可以更好。你聽過的一些頂尖開發者之所以成名，是因為他們「*對鳥事的容忍度很低*」——這讓他們做出了後來使他們出名的那些工具、函式庫和語言。事實上，很多開發者都跟你有一樣的挫折——卻什麼也沒做，因為他們想像不出更好的做法，或是不介意繞過技術的限制將就著用。

想讓自己不染上「對鳥事的容忍度」，有個方法是偶爾探頭看看其他的開發者生態系。如果你在全端 JavaScript 的世界，去看看 Rails。如果你在 Rails，去看看 Laravel。如果你在 React Native，去看看 Flutter。依此類推。你會看到很多差不多、甚至更糟的東西，但偶爾你會發現某個那邊的社群視為理所當然、你卻覺得完全不可思議的東西。那就是你該偷過來的點子，或是你該開始對自己的技術堆疊要求的標準。

我把這個叫做「**暴露療法**（Exposure Therapy）」。它就像是[第二系統症候群（Second System Syndrome）](https://en.wikipedia.org/wiki/Second-system_effect)一個巧妙的反面。你去評估這些東西不是為了要換過去——你是在打開自己的眼界，看看外面有什麼可能，才不會對現狀太過安逸。研討會和 YouTube 頻道是讓自己接觸其他生態系的好方法，因為你可以試著在高層次上理解各種想法、觀察它們的成效，而不會迷失在細節裡。

把你一再遇到的問題列成一份清單。[這裡有一份 UI 工程的清單](https://overreacted.io/the-elements-of-ui-engineering/)。**解法來來去去，問題永遠都在**。

**當你知道自己在找什麼，就比較容易從雜訊中篩選、評估新的解法。** 一旦你對自己的世界裡缺了什麼有了概念，面對源源不絕的新專案和新發表，要一一看過、比對新技術可以怎麼放進你的工作流程，就容易多了。

<a id="evaluation"></a>

### 24.3.3 評估

小心不要只根據專案今天的樣子來評斷它。如果你來得早，它幾乎一定會有問題。它的文件可能很爛、滿是 bug，或是缺少功能。這會讓它看起來比現有的替代方案差。*那不是你要找的東西。* 你要找的是核心的想法，是它做得不一樣的那件事，以及假設其他一切都修得好（確實修得好），**它會為你的世界帶來多大的顛覆**。

Andreesen Horowitz 的 Ben Horowitz [很喜歡這樣解釋](https://www.youtube.com/watch?v=l7QdIQVTly0)——**新技術通常在每個方面都比現有的替代方案差，只有一個方面例外**。他最常把這套說法用在加密貨幣上，但我們可以很輕易地用同樣的道理來談 NoSQL、React，或是科技業任何一波重大的新浪潮。Thomas Kuhn 在 [The Structure of Scientific Revolutions](https://en.wikipedia.org/wiki/The_Structure_of_Scientific_Revolutions)（《科學革命的結構》）裡說明了，幾乎每一項重大的科學突破，一開始都是與傳統、舊的思考方式和舊典範的決裂。這就是為什麼我們有時候把它們稱為[典範轉移](https://en.wikipedia.org/wiki/Paradigm_shift)。

你也應該知道，技術上比較優越的專案常常不會「贏」。有時候是因為那些優越的特質需要太多改變，而「沒那麼優越」的專案則是犧牲了技術上的優點來換取相容性。經濟學獎勵的是演進，而不是革命。這在科技史上一再發生，從 [VHS vs Betamax](https://en.wikipedia.org/wiki/Videotape_format_war)，到 [React + Redux + TypeScript vs Elm](https://www.reddit.com/r/javascript/comments/2z5lci/why_are_people_using_react_over_elm/)。當然，在個人專案裡，你應該不需要在乎誰「贏」（就像我們在[第 16 章](21-good-enough.md)討論過的），但如果你是為了職涯或投資的目的，真的要押一個贏家，那就另當別論了。

<a id="dont-surf-every-wave"></a>

### 24.3.4 不要每道浪都衝

即使經過了仔細的風險管理、篩選和評估，還是有很多人想跟上每一樣新東西。除非這真的就是你唯一的工作，否則不要這樣做。這是通往 burnout 的快速道路。試著建立一套投資論點，說明這項技術如何切合某個更長久的**大趨勢**（Megatrend）（[第 29 章](34-megatrends.md)），讓你的投資值回票價。

Shop Talk Show 的 Dave Rupert 對此有[一個很棒的比喻](https://shoptalkshow.com/418/)：

> 「衝浪的時候，如果你每道浪都去划，你只會被打得七零八落……你會受傷、喘不過氣，而且老實說很危險，因為你真的有可能溺水。你看那些厲害的衝浪手。他們毫不費力地划出去。他們已經摸清楚該怎麼做了。他們就坐在外面，等到大浪來。他們知道怎麼找到大浪。然後他們說：『好，我要衝那道大浪，因為**那道大浪值得我花時間**。』他們不浪費力氣。所有的力氣都用在好好衝浪上。」

<a id="people"></a>

### 24.3.5 人

另一個要重重考量的因素是**專案背後的人**。如果專案的維護者過去有經營高品質專案的紀錄，那你對它的興趣應該馬上往上調一級。當然，知名的維護者做的每樣東西本來就都罩著這種光環效應。但你也應該留意那些比較不出名的人，他們沒那麼常站在鎂光燈下，卻始終如一地產出你所仰賴的高品質開源專案和工具。

說到一個新專案早期參與的「人」，你手上握著一張王牌。**你。** 當你選擇以維護者／貢獻者的身分積極參與，而不只是當個被動的使用者，你就有了影響這項技術的方向和潛在上檔空間的力量。**及早加入，是把你的職涯跟一項技術綁在一起、隨著它一起成長的最佳時機**。你基本上是買了這項技術的一張職涯[**買權（call option）**](https://www.investopedia.com/terms/c/calloption.asp)，這甚至比持有股權還好。如果它成功了，你的職涯就會因為你的參與和貢獻而受益。[Jessie Frazelle](https://www.codenewbie.org/podcast/can-you-do-open-source-full-time) 的職涯跟著 Docker 起飛，[Charity Majors](https://twitter.com/mipsytipsy/status/1247705319339368448) 跟著 MongoDB，[Ryan Florence](https://softwareengineeringdaily.com/2020/03/03/react-fundamentals-with-ryan-florence/) 跟著 React，[Kelsey Hightower](https://www.lastweekinaws.com/podcast/screaming-in-the-cloud/the-staying-power-of-kubernetes-with-kelsey-hightower/) 跟著 Kubernetes。他們沒有一個是專案的發起人，都只是在還很早期的時候決定加入，然後收穫了這些貢獻帶來的回報。

> 「預測未來最好的方法，就是創造它。」—— [Dennis Gabor](https://quoteinvestigator.com/2012/09/27/invent-the-future/)

押注技術的時候，重點不只是技術本身，這應該不令人意外。技術是一群非常有血有肉的人付出超乎常人的努力所產生的結果，押注技術幾乎就等於押注這些人。

帶著這樣的觀點，我們就來到了「專案價值觀」這個主題。

<a id="the-value-of-values"></a>

## 24.4 價值觀的價值

**價值觀即命運。**

我最早是透過 [Joyent 的 CTO Bryan Cantrill](https://www.youtube.com/watch?v=9QMGAtxUlAc&t=2225s) 接觸到這個想法的。以下是軟體平台價值觀的一些例子：

- 韌性（Resiliency）
- 速度（Velocity）
- 互通性（Interoperability）
- 簡單（Simplicity）
- 安全性（Security）
- 可維護性（Maintainability）
- 效能（Performance）
- 相容性（Compatibility）
- 可用性（Availability）

打造技術就是做出一個又一個的取捨。儘管這些全都是令人嚮往的價值，我們當然也想把這些特質全部做到，但當我們必須犧牲其中一個來換另一個的時候，我們的決定就會透露出我們真正重視的是什麼。舉例來說，[「網際網路架構」重視可用性和簡單，勝過安全性和效能](https://www.swyx.io/writing/networking-essentials-architecture-and-principles-2g5e/)。光是把價值觀講出來是不夠的；真正重要的，是由一再重複的行動所印證的價值觀。經營軟體專案的人，每做一個決定，都是在替這個專案所標榜的價值觀投票。

有時候你運氣好，社群的領導者真的會把他們的價值觀寫成文件。公開發表的 [Goals and priorities for C++](http://www.open-std.org/jtc1/sc22/wg21/docs/papers/2020/p2137r0.html) 只列了六個目標和四個非目標。即使如此，宣稱的價值觀也只說了一半的故事——剩下的 99% 要看行動。

如果你從根本上不認同社群的價值觀，你就會越來越不認同他們做的決定、採取的行動，甚至是對外溝通的方式。這些事情可能比底層的技術還重要。當你去參加業界活動，或是接到客戶和顧客的時候，你終究得跟社群裡的人打交道，而如果你們有共同的價值觀，你會愉快得多。這項技術對你的工作流程越關鍵，你們的價值觀就越需要一致，因為它影響的範圍，從未來的發展一路到測試套件品質和語意化版本這類瑣碎的細節（版本號是主觀的，因為什麼算是 bug 本身就是主觀的）。

這就是為什麼你會看到像是 [Angular 團隊集體出走](https://medium.com/@jeffbcross/jeffs-letter-to-the-angular-team-and-community-5367934a16c9)、[TJ Holowaychuk 離開 Node.js](https://medium.com/code-adventures/farewell-node-js-4ba9e7f3e52b)，以及 [Guido van Rossum 卸下他在 Python 的領導職](https://hub.packtpub.com/why-guido-van-rossum-quit/)這樣的事。價值觀的衝突，是一項技術最後不適合你的終極原因，因為這是最難修正的。所以在押注一項技術的時候，你最好盡可能弄清楚它重視的是什麼，並且在參與的過程中，為塑造正向的價值觀盡一份力。
