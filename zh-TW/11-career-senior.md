# 6 資深工程師

**恭喜**！你成為資深工程師（Senior Developer）了！

真的身在其中之後，我想感覺一定跟你當初想像的有點不一樣。拿到一份資深工程師的工作，跟把資深工程師這個角色做得**出色**，是兩回事。

事實上，「資深工程師」在這個產業裡是個涵蓋範圍*非常*廣的頭銜。從「好吧，這個人*嚴格說來*已經不算新人了」，到「這個人去任何別的地方都會是 Staff 或 Principal，但我們相信扁平化組織，所以大家一律叫 Senior，就是這樣」，全都算在內。它有點像一種「**護照**」式的頭銜：幾乎到哪裡大家都看得懂，但一家公司的頭銜到底對應另一家公司的哪個頭銜，就很混亂，得看個案而定。

因為我自己也還在資深工程師這道光譜上的某個位置，所以沒辦法用親身經驗告訴你怎麼到達下一個階段。不過，我可以從別人的建議中推敲，再對照各家的工程職涯階梯（Engineering Ladder）交叉比對，提出一些有憑有據的看法，談談怎樣才能做得好。但我的看法就只是這樣——我個人的看法，所以*比起其他章節，你應該用更批判的眼光來看待這一章*。我們離新手的領域愈遠，每個人的親身經歷就愈多元，而且老實說，也愈是**徹底互相矛盾**。

在**從初階到資深**那一章（[第 5 章](10-junior-to-senior.md)），我們已經簡單談過許多資深工程師的理想特質。那是因為在你真正被聘為資深工程師之前，就應該展現出其中一些特質。但現在你已經過著這樣的生活了，你就*真的*必須成為這些特質的表率。就算不是為了你自己，也是為了你的團隊，以及那些仰望著你的初階工程師。

<a id="solutions-vs-patterns"></a>

## 6.1 解法 vs 模式

你或許很熟悉業界針對常見問題的那一套標準解法。你很**了解你的工具**，也能有效地運用它們，解決你或別人以前碰過的問題。真正的挑戰，是在你碰上*新*問題的時候。這些問題是你的工具當初根本沒打算處理的，而且**所處的限制**與**所面對的規模**，會讓那些方便好用的假設全部失效。當你的工具不再派得上用場，你對這些工具的知識也一樣。

知道怎麼使用工具很好，但知道什麼時候**不該**用，*更好*。如果你用工具來定義自己（「*我是 ${FRAMEWORK} 工程師*」），你就會想用那個工具解決每一個問題。這種做法的下場，不是失敗，就是做出沒必要那麼迂迴複雜的解法（這仍然是失敗，只是貴上許多）。

要突破這一點，你需要理解工具背後的**設計模式（design pattern）**，並且接受**天下沒有真正免費的東西**。當你擁有一個裝滿各種設計模式的大工具箱，也很清楚它們各自解決了什麼、又做了哪些取捨，你就有辦法把工具挪作他用，或是打造自己的工具。這種知識不受程式語言限制，能一直用下去，還能在技術堆疊的好幾個層級上重複運用。它的擴展性*好得驚人*，而且**能讓你學得愈多就學得愈快**——這正是讓 **Big L** 呈現超線性成長的核心動力之一（[第 42 章](48-big-l-notation.md)）。設計模式的經典之作出自 [Gang of Four](https://springframework.guru/gang-of-four-design-patterns/)（四人幫）之手（如果你喜歡 JavaScript，可以看 [Addy Osmani 的書](https://addyosmani.com/resources/essentialjsdesignpatterns/book/)）。但也別忘了其他奠基性的經典，例如[講編譯器的龍書](https://en.wikipedia.org/wiki/Compilers:_Principles,_Techniques,_and_Tools)、[講作業系統的恐龍書](https://www.os-book.com/OS10/)，以及 [Game Programming Patterns](http://gameprogrammingpatterns.com/)。你所有關於[系統設計](https://github.com/donnemartin/system-design-primer)、[演算法](https://github.com/williamfiset/Algorithms/)和資料結構的知識，也都是有用的模式——只不過這次不是為了面試臨時抱佛腳，而是工作上*真的*要用！這裡有一份[你在工作上可能真的會用到的資料結構與演算法範例清單](https://blog.pragmaticengineer.com/data-structures-and-algorithms-i-actually-used-day-to-day/)。

<a id="velocity-vs-maintainability"></a>

## 6.2 開發速度 vs 可維護性

現在大多數人都明白「Move Fast and Break Things」（快速行動，打破成規）原本想傳達的精神，以及它意料之外的後果。然而，比較少人理解的是**取捨如何隨著專案的成熟度而改變**。當你在一家小新創做研發時，你*絕對*應該快速行動——失敗的代價微乎其微，所以制度和流程的價值很低。但當你要把一項程式碼變更推上一個龐大的基礎設施系統時，[一個小小的失誤就可能在幾秒鐘內造成數億美元的損失](https://www.henricodolfing.com/2019/06/project-failure-case-study-knight-capital.html)。而[一旦攸關人命](https://www.theverge.com/2019/3/22/18275736/boeing-737-max-plane-crashes-grounded-problems-info-details-explained-reasons#B10ojB)，後果還會更加慘重。

適用於專案成熟度的道理，同樣適用於開發者的成熟度。

身為初階工程師，你的開發速度和影響力都很低。你的主要任務是讓程式碼跑起來，跌倒時有資深工程師接住你。把提升自己的速度擺在優先，是完全合理的事——如果你做的東西不符合程式碼規範，你的資深同事會要你負起責任。

但當你成為資深工程師之後，這種餘裕就沒有了。現在大家期待你能夠**獨立交付**。這份獨立有一部分來自**信任**——相信你會在開發速度與可維護性之間做出正確的取捨。重點不再是挑戰自己能力的極限——任何人都能蓋出比自己能輕鬆維護的程度還複雜兩倍的系統——而是打造出在對未來的各種假設下依然撐得住的系統。

如果你寫的軟體不好維護，你只是在替未來的自己製造麻煩。所以：

- 你寫測試不再是因為被要求，而是因為這是讓自己得以擴展的**唯一**方法。你也會更不願意寫脆弱的測試，因為它們製造的工作比省下的還多。這種測試測的是實作細節，而且會妨礙**遷移（migration）**（後面會再多談遷移）。你會堅持正式上線的程式碼要嘛跟它的測試一起合併進去，要嘛就完全不合併，只有在[明確列舉的緊急狀況](https://google.github.io/eng-practices/review/emergencies.html)下才能例外。
- 你不再只是等 bug 被做出來之後才去修，而是努力從一開始就避免它們。你倚靠過去留下的傷疤，並在從 API 設計到[變數命名](https://www.joelonsoftware.com/2005/05/11/making-wrong-code-look-wrong/)的每一件事上，運用工具並做出謹慎的選擇。
- 你會替程式碼寫文件、寫註解。不只是為了未來的自己，也是為了在你轉去做更大、更好的事情之後，接手這些程式碼的人。

警告：如果你愛上了寫出完美的程式碼，你的開發速度可能會掉到讓人無法接受的地步。請記得**完成比完美重要**，以及**夠好勝過最好**（[第 16 章](21-good-enough.md)）。

不過，大多數組織設下的誘因，都是把速度看得比可維護性重要。有個判斷方法是：看看花在從錯誤中學習、追蹤錯誤的心力，是否跟花在交付功能上的心力一樣多。很好的第一步，是建立不究責的事後檢討（blameless postmortem）文化（你可以借用 AWS 的[事故事後檢討範本](https://medium.com/@adhorn/incident-postmortem-template-7b0e0a04f7a8)當作起點）。犯錯沒關係，但*重複*犯同樣的錯就不行。重大事故應該要成為速度的煞車。別把這看成是開倒車——你的工作不只是做出功能，你同時也在打造一個能長久運作、能擴展、遇到任何狀況都能復原的系統。如果你[**把事後檢討公開**](https://github.com/danluu/post-mortems)，就能大幅提升客戶的信任，也有助於整個產業進步。

<a id="technical-debt"></a>

## 6.3 技術債

[Ward Cunningham](https://en.wikipedia.org/wiki/Ward_Cunningham) 是敏捷宣言（Agile Manifesto）的共同作者，也是那條[以他為名的定律](https://en.wikipedia.org/wiki/Ward_Cunningham#Cunningham's_Law)的提出者。他在 1992 年創造了這個詞：

> 「把第一版的程式碼交付出去，就像是舉債。只要能及時用重寫來償還，一點點債務可以加快開發速度……危險發生在債務沒有償還的時候。花在那些不太對勁的程式碼上的每一分鐘，都算是那筆債的利息。未經整併的實作所帶來的債務負擔，可以**讓整個工程組織陷入停擺**。」

天啊！債聽起來好可怕！到底有誰會想要欠債？馬上把債還清！

**技術債有兩種**。Martin Fowler 把它區分成[審慎的債與魯莽的債（Prudent and Reckless Debt）](https://martinfowler.com/bliki/TechnicalDebtQuadrant.html)。Hashicorp 則歸納出[三類債務](https://web.archive.org/web/20210813090113/https://guides.hashicorp.vercel.app/general-code/tech-debt)：**過時型**（outdated）、**槓桿型**（leverage）與**意外型**（accidental）債務，不過它們跟 Martin 的想法相當接近，所以本書就沿用 Martin 的分類。

<a id="prudent-debt"></a>

### 6.3.1 審慎的債

**審慎的技術債**（Prudent Technical Debt）可以看成是「過時的程式碼」。沒有全面採用最新版本的程式碼。用了已經退流行的模式的程式碼。跑得很慢的程式碼。有著存在了好久好久好久的 bug 的程式碼。因為要支援早就沒人在用的功能和抽象而變得冗長的程式碼。

> 我們是程式設計師。程式設計師骨子裡都是建築師，他們到了一塊地，想做的第一件事就是**用推土機把整個地方夷為平地**，然後蓋出宏偉的東西。漸進式的整修——東修西補、改善、種種花圃——無法讓我們興奮。*- [Joel Spolsky](https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/)*

初階工程師厭惡這種債。它跟他們學到的所有「最佳做法」背道而馳，而最佳做法當然就是唯一的做法。

資深工程師明白，只有成功的程式碼庫才活得夠久，久到變成技術債。他們之所以明白，是因為他們寫過後來*變成*債的程式碼。他們也試過把那些債換掉，然後學到了每個人都會學到的同一課：**那些技術債會賺錢**。它不只會賺錢，還很可能比任何想取代它的嘗試都來得好。舊程式碼是*被用過*的。它*在正式環境、在大規模之下被考驗過*。*很多* bug 已經被找出來，而且*被修掉了*。就定義上來說，*剩下的只有不關鍵的 bug*！[Hyrum’s Law](https://www.hyrumslaw.com/)（海倫定律）告訴我們，一個程式所有觀察得到的行為，就算是 *bug*，都會有使用者依賴它。想像一下，你修了一個 bug，結果卻收到抱怨，要你把修正撤回去！

有時候你應該**刻意多背一些債**，因為你對問題領域還不夠了解。初階工程師[急著讓程式碼保持 DRY](https://overreacted.io/goodbye-clean-code/)——但這會造成[倉促的抽象化（Hasty Abstractions）](https://kentcdodds.com/blog/aha-programming/)，讓他們事後後悔，還得再拆掉重來。資深工程師明白，**程式碼被複製、閱讀、搬移和刪除的次數，遠遠多於被寫下的次數**。與其為了簡潔或巧妙而最佳化，不如[為了必然會發生的改變而最佳化](https://overreacted.io/optimized-for-change/)。

> 小提示：想看這個觀念的精彩視覺化呈現，請看 [Dan Abramov 在 Deconstruct 2019 的演講](https://www.deconstructconf.com/2019/dan-abramov-the-wet-codebase)。

身為資深工程師，公司*付錢*給你，就是要你去駕馭技術債。這就是為什麼某些薪水最高的工作處理的是龐大的老舊系統，而熱情的玩家和業餘愛好者卻願意免費鑽研最尖端的技術。但這不代表你可以任由債務無止境地累積。你必須有能力判斷多少算是太多，以及如何在還債的同時，*依然*達成業務目標。

談到技術債管理的工具箱，最常被提到的是 [Strangler 模式（又稱 Facade 模式）](https://docs.microsoft.com/en-us/azure/architecture/patterns/strangler)。它有助於在系統持續運作的同時，抽換底層的實作。它有個不錯的變形是 [Bridge 模式](https://en.wikipedia.org/wiki/Bridge_pattern)：把*所有*第三方相依套件都包上一層抽象，而不是只在升級時才這麼做。

> 我最喜歡的軟體開發實務之一，就是把相依套件包進自訂的抽象裡。我很討厭第三方的東西滲得我的程式碼到處都是，害一次重構要花上好幾個小時（甚至好幾天）。*- [Sarah Dayan](https://twitter.com/frontstuff_io/status/1264189583220244480)*

但這裡真正的核心技能（尤其是在系統層級，而不是程式碼層級），是執行**遷移**。在高速成長的新創尤其如此，因為每成長一個數量級，程式碼就會跟著過時，這是直接而且頻繁出現的副作用。在這種情況下，標準打法是[降低風險（Derisk）、賦能（Enable），然後漂亮收尾（Finish）](https://lethain.com/migrations/)。

> 在快速成長的公司裡，軟體遷移是家常便飯，而我愈來愈覺得，**你能不能有效地完成遷移，就是限制你成長的決定性因素**。*- [Will Larson](https://lethain.com/migrations/)*

在大規模之下運作時，原本可能是劣勢的東西會變成優勢——你可以用正式環境的流量，對自己的程式碼取得確切的信心。大多數大公司都已經避免使用長期存在的分支，並且殊途同歸地改用 **Feature Flag** 來做這件事。[CircleCI 和 Darklang 的創辦人 Paul Biggar 是這麼說的](https://medium.com/darklang/how-dark-deploys-code-in-50ms-771c6dd60671#bf0c)：

> 在 Dark 裡，降低附帶複雜度（accidental complexity）的方法之一，就是**用單一的解法解決許多不同的問題**。Feature flag 是我們的主力：它取代了本機開發環境、git 分支、程式碼部署，當然也仍然提供傳統的用途，也就是**緩慢、受控地逐步推出新程式碼**。

接著是 [Dan Abramov 談 Facebook 怎麼做遷移](https://www.software-engineering-unlocked.com/episode-13-bad-tests-dan-abramov/)：

> **我們大量仰賴 feature flag** 來啟用和停用功能，或是在不同的實作之間切換。所以我們可能會把 v1 和 v2 都 check in 進去，然後（*我們**有一個動態檢查，會把 v2 推出**給*）1% 的使用者，接著是 50% 的使用者，然後看看各項指標有沒有退步。等到我們有信心這個修正真的有效，而且沒有讓任何東西變糟，我們就會把它切到 100%，並刪掉舊的實作。

不過 feature flag 也不是免費的。Uber 發現有一大堆過期的 flag 塞滿了它的程式碼庫，讓程式碼變得更複雜，可能還拖慢了建置和測試。問題嚴重到他們寫了一個內部工具來偵測並清理這些 flag，叫做 [Piranha](https://eng.uber.com/piranha/)。它找出了 6601 個 flag，而且[其中有 17% 根本沒在用](https://manu.sridharan.net/files/ICSE20-SEIP-Piranha.pdf)。**你的 flag 本身就可能是技術債**。

<a id="reckless-debt"></a>

### 6.3.2 魯莽的債

另一種技術債跟年紀或成長一點關係也沒有：**魯莽的債（Reckless Debt）**。你可以把它想成是跳過步驟所造成的債。[Thoughtbot 的 Joël Quenneville](https://thoughtbot.com/blog/addressing-technical-debt) 是這麼說的：「（魯莽的）技術債指的是為了加快開發速度，而在程式碼品質上**抄捷徑**、**偷工減料**。」

光是要辨認出「魯莽的」債就已經很有挑戰性——沒有人想承認自己偷工減料，但我們每個人都這麼做過。[Kent Beck 告誡](https://wiki.c2.com/?MakeItWorkMakeItRightMakeItFast)我們要「Make it Work, Make it Right, then Make it Fast」（先讓它能動，再把它做對，然後才讓它變快），但許多誘因制度鼓勵開發者的卻只是「讓它能動、讓它能動、讓它能動」。

有一種很流行、但並不完整的處理方式，是使用自動化的程式碼品質系統：只要你的程式碼讓指標惡化到超出可接受的範圍，它就不讓你 commit。這類工具能把未來的債拉到現在，逼你在交付之前就先處理掉，而不是無限期地往後拖，拖到變成不可能的任務。

> **能守住底線、不讓事情變得更糟的工具，威力非常強大**。例如測試覆蓋率、型別覆蓋率、bundle 大小、效能指標等等。API 有很大一部分都是在處理怎樣才不會弄壞曾經測試過的東西。這在開源界投資不足，在大型科技公司卻是業務命脈。*- [Sebastian Markbåge](https://twitter.com/sebmarkbage/status/1063585097545220096)*

凡是能自動偵測的程式碼品質問題，你都應該自動化，包括建置時間、建置大小、檔案長度、測試覆蓋率，以及對程式碼庫做 lint 或自動排版。code review 時每花一個小時在可以自動偵測的錯誤上，就等於讓你的開發者在一來一往之間浪費好幾個小時。[**讓機器來當黑臉**](https://hackernoon.com/dont-be-the-bad-cop-in-pull-request-reviews-let-software-do-that-job-1eb9e574c2d1)。反過來說，盡量不要抱持太多無法寫進系統裡的主張，因為那會增加認知負擔、引來無謂的細節之爭（bikeshedding），甚至可能在開發者遇到預料之外的問題時，反過來妨礙他們。

魯莽的債另一個值得擔心的地方，來自[金融債務這個比喻的不貼切之處](https://twitter.com/jessitron/status/1123310331957145601)：

- 技術債這個類比暗示的是一種**可互相替代**（每一筆債的問題都一樣）、**可預測**、隨時間增加的成本，而你可以**投入更多資源**來處理（也就是砸人力去解決問題）。它把責任完全歸在**程式碼庫內部**。
- 實際上，我們經歷的是**失去可預測性**（因為我們跳過了自己的制度，所以對系統失去了掌控）。這會造成**獨一無二**（每個程式碼庫的問題都是獨特的）的局面，在這種局面下，**增加資源反而會提高風險**（[《人月神話》談的那個問題](https://en.wikipedia.org/wiki/The_Mythical_Man-Month)），而問題出在**人與程式碼之間的互動**。

所以，對魯莽的技術債來說，比起「技術債」，更好的比喻或許是「風險升高」。這個說法剛好也讓「把它修好」這件事好推銷得多。就像 [Rachel Stephens 指出的](https://redmonk.com/rstephens/2017/08/08/technical-debt/)：「你的主管不在乎利息支出……但他們非常、非常在乎**風險**。」

要從源頭控制魯莽的債產生，比較審慎的做法是訂出一套經過認可、全公司每個人都使用的技術。Google 維護了一份 Google 員工可以使用的「官方語言」清單，並且有專門的語言基礎設施團隊來支援這些語言。當你**使用標準化的工具組**，並且只給自己有限的「創新點數」去實驗新技術或新模式時，你就比較沒有藉口偷工減料。每樣東西都很熟悉，你甚至可以**打造自己的工具**，讓遵守程式碼規範變得更容易。

就算這些制度和政策都到位了，魯莽的債還是一定會在你的程式碼庫裡出現。你最好在某個地方寫下一份政策，說明如何辨認這些債、如何排定優先順序。如果有幫助的話，可以參考 [Hashicorp 的技術債政策](https://guides.hashicorp.now.sh/general-code/tech-debt#what-if-you-discover-technical-debt)。這不只是一套讓你和團隊有所依循、經過核可的流程，也是你可以跟管理階層和其他利害關係人訂下的一份契約——對於那些沒有讓他們感受到*立即*痛苦的問題，他們往往傾向擱在一旁不管。

<a id="mentorship-allyship-sponsorship"></a>

## 6.4 指導關係、盟友關係與提攜

說到當資深工程師，**「個人貢獻者」（Individual Contributor）這個稱呼其實名不副實**。這件事一點也不「個人」——幾乎每家公司都期待資深工程師成為初階工程師的 mentor，並且成為放大團隊戰力的乘數。

你也許是全公司最聰明的人。你也許擁有最深厚的知識、寫出最好的程式碼、解 ticket 比程式設計史上任何人都快又乾淨。**但如果你沒辦法擴展自己，這些都不重要**。如果你把所有知識都藏起來，不指導別人、不與人合作，那麼你對公司的用處，就跟一家外聘的接案公司沒兩樣。

聽聽 [Rick 的真實故事](https://www.freecodecamp.org/news/we-fired-our-top-talent-best-decision-we-ever-made-4c0a99728fde/)：他是個天才開發者，工作成果很出色，卻也成了巨大的瓶頸，還拒絕接受任何制度面的改善方案。他確實是個「個人貢獻者」沒錯。他貢獻了公司最大的問題，然後被開除了。

**成為 10 倍工程師最好的方法，就是把你會的東西教給 10 個人**。花時間確保那些對技術或流程不熟悉的工程師，不只了解自己在做什麼，也了解為什麼要這麼做。「教他們釣魚」是資深工程師的必備技能，這需要耐心，也需要把組織裡的其他人當成一種投資的眼光。你應該要像宣揚設計模式一樣，大力宣揚 [Apprenticeship Patterns](https://www.oreilly.com/library/view/apprenticeship-patterns/9780596806842/)（學徒模式）。等他們有能力之後，再讓他們去做同樣的事。鼓勵知識分享的文化。**資深工程師會拉抬身邊的人的技能與專業**。

做到這件事的方法之一，就是**寫，大量地寫**（[第 18 章](23-write-a-lot.md)）。這能讓你的經驗跨越不同的人、不同的時間而擴展開來。就像你會替自己的程式碼寫文件一樣，你也應該替你自己的「API」寫文件（例如寫一份個人 README），並且把你說得出來的脈絡和學到的經驗，盡可能都記錄下來。

身為掛著資深頭銜的人，你有很大的力量，可以指出公司裡對弱勢少數族群的無意識偏見和系統性偏見。**當個盟友**——我們這個產業在過去半個世紀累積了龐大的*多元債*（diversity debt），而它*現在*正在傷害我們，也傷害整個社會。你不必「超級覺醒」，也能認清這個簡單的事實。無心的性別歧視和種族歧視，大至招募管道、升遷和專案分配這類大事，小至 code review 和講者組成這類小事，都在發生。

你也許同意這是個問題，卻覺得這「不是我的工作」。這樣想是嚴重低估了你的力量，也因此低估了你在自己的影響圈內推動改變的責任。**一切*就從*你開始**。如果希望這個產業在我們有生之年變得更好，我們就必須扮演主動的角色，而不是等著某個「D&I 計畫」神奇地替我們把問題解決。

這裡有一份很棒的清單，列出你可以幫上忙的五件事，[來自 Better Allies 的 Karen Catlin](https://medium.com/@betterallies/5-things-allies-can-do-to-sponsor-coworkers-from-underrepresented-groups-266cd512e289)：

- 在他們不在場時提起他們的名字
- 公開為他們背書
- 邀請他們參加高能見度的會議
- 把他們的職涯目標告訴決策者
- 推薦他們接下有挑戰性的任務和演講機會

指導關係（mentorship）和盟友關係（allyship）很棒，提攜（sponsorship）更棒。光說不練誰都會——請主動出手，替弱勢族群的人打開一扇扇門！關於如何當一位贊助人（sponsor），[Lara Hogan](https://larahogan.me/blog/what-sponsorship-looks-like/) 和 [Samantha Bretous](https://www.samanthabretous.com/blog/black-women-equal-pay-day-heres-how-you-can-help/) 都有很棒的建議，但能不能把這些建議*活出來*，要靠我們每一個人。當你主動把某個人提攜到有影響力的位置上，這件事的效應可以向外擴散數十年，因為他們之後也能回過頭來提攜其他人。

很重要的一點是，別讓頭銜沖昏了頭。在某些事情上，你*確實*還是初階。你確實還有東西要學。比你資淺的人，還是能告訴你一些你不知道的事。你在別人身上看到的那些[軟體開發中的認知偏誤](http://smyachenkov.com/posts/cognitive-biases-software-development/)，你自己也一樣容易犯。保持謙虛，[求知若飢，虛心若愚](https://www.youtube.com/watch?v=UF8uR6Z6KLc)。

> 「每個人身上都有某些值得我學習的地方，在那一點上，我就是他的學生。」*- Ralph Waldo Emerson*

<a id="business-impact"></a>

## 6.5 業務影響力

> 最有價值的工程師，是那些習慣從「公司的業務需要什麼才能成功」這個角度來看待自己工作的人。這是一項你必須練習、培養、灌溉的技能，就跟其他任何技能一樣。*- [Charity Majors](https://twitter.com/mipsytipsy/status/998075428169383937)*

大家對資深工程師的最後一項期待，是對「更大的格局」（Bigger Picture）有一定的概念。人們通常說不太清楚這指的是什麼，但大體上，他們指的是：你知道自己的程式碼和系統，在公司如何賺錢、如何花錢這個更大的脈絡裡，處於什麼位置。

**成果重於功能**。身為資深工程師，你會明白：如果有某個干擾因素讓使用者看不到預期的成果，那麼就算你交付了完美的功能也沒有用。**別人交代的需求、或是大家講好的需求，都有可能是錯的**。

如果說聘請初階工程師是為了找出對的答案，那麼資深工程師就應該時時留意，要**問出對的問題**。在這裡，你的溝通能力——尤其是寫作能力——不可或缺，它讓你能把事情釐清，並且得體地提出異議。花時間確保每個人對術語的定義一致、對想達成的目標有相同的脈絡，可以在日後程式碼都已經寫好的時候，替你省下 100 倍的時間。這個概念叫做 [Shift Left](https://www.infostretch.com/resources/white-papers/shift-left/)（左移）：

> IBM Research 也研究了修正 bug 和缺陷的相對成本，看它如何隨著缺陷在軟體開發生命週期中被發現並解決的時間點而不同。研究顯示，在開發的需求與設計階段就被發現並解決的缺陷，**修正成本比**產品發布之後才發現並修正的缺陷**便宜 60 到 100 倍**。（來源：[Infostretch](https://www.infostretch.com/resources/white-papers/shift-left/)）

![長條圖：解決缺陷所需的相對時間，從需求階段的 1 個單位，增加到設計階段的 5、寫程式階段的 10、整合測試的 25、驗收測試的 50，以及正式環境的 150。](../images/file6.jpg)

*愈晚修正缺陷，成本愈高*

事實上，**有策略地說「不」** 可能是你最有價值的一個舉動。因為以前犯過類似的錯，你有能力預見潛在的問題。用這種方式做出貢獻，往往比馬上提出一個解法還要好。有時候，如果你發現自己做的不是對的事，這甚至會延伸到**重新設計你自己的工作**。如果說身為初階工程師時，你的目標是融入團隊，那麼身為資深工程師，你就有力量在關鍵時刻挺身而出、與眾不同。

> 「我對我們**沒有**去做的事，跟對我們做了的事一樣感到自豪。」- *[Steve Jobs](https://www.forbes.com/sites/carminegallo/2011/01/04/the-7-success-principles-of-steve-jobs/)*

你對自身影響力的覺察，確實不只限於業務，還會延伸到你的產業和你的社群。如果我們相信科技的力量強大，那我們也必須相信，掌握科技的人要為這股力量負起責任。醫界有[希波克拉底誓詞（Hippocratic Oath）](https://en.wikipedia.org/wiki/Hippocratic_Oath)，一般的解讀是「首要之務是不造成傷害」。我們這一行最接近的版本，是科技先驅 [Ted Nelson](https://en.wikipedia.org/wiki/Computer_Lib/Dream_Machines) 在 1974 年的 [Dream Machines](http://dreammachin.es/) 中提出的「Computer Lib 誓言」（the Computer Lib Pledge）：

**電腦的目的是人類的自由。**

**我要透過電腦，幫助人們獲得自由。**

**我不會幫著電腦祭司階級去迷惑、欺壓大眾。**

**我會努力耐心地解釋電腦系統實際上在做什麼。**

**我不會為了打發別人而給出誤導的答案，例如用「因為電腦就是這樣運作的」來取代「因為我就是這樣設計的」。**

**我會堅定地對抗邪惡的勢力。**

**對於壓迫人、侮辱人或不友善的電腦系統，我會挺身發聲；如果我無法從一開始就阻止它們被購買或被做出來，我會盡我所能去改善或取代它們。**

**我會對抗不公不義、對抗繁複，也對抗任何故意把事情搞得很難的公司。**

**我會竭盡所能增進人類的理解，尤其是透過互動式電腦繪圖這種新的視覺化工具。**

**我會盡我所能，讓系統容易理解、盡可能具備互動性，而且讓使用者覺得有趣。**

**我會盡量不去取笑別的使用者最愛的電腦語言，就算那是 COBOL 或 BASIC。**

<a id="recommended-reading"></a>

## 6.6 推薦閱讀

資深工程師之後，繼續走個人貢獻者（IC）這條路要怎麼發展，已經超出本書的範圍，不過我可以推薦一些資源讓你起步：

- GitHub 上的 [Hacker Laws repo](https://github.com/dwmkerr/hacker-laws)
- Shreyas Doshi 的 [7 biases of Product Teams](https://www.linkedin.com/pulse/why-products-dont-succeed-7-biases-product-teams-shreyas-doshi/)
- Alan Perlis 的 [Epigrams on Programming](http://pu.inf.uni-tuebingen.de/users/klaeren/epigrams.html)
- Yan Cui 的 [Breaking the Senior Developer Ceiling](https://dev.to/theburningmonk/breaking-the-senior-developer-ceiling-bj2)
- Keavy McMinn：[Thriving on the Technical Leadership Path](https://keavy.com/work/thriving-on-the-technical-leadership-path/)
- John Allspaw 的 [On Being a Senior Engineer](https://www.kitchensoap.com/2012/10/25/on-being-a-senior-engineer/)
- Tom Limoncelli：[What makes a sysadmin a “senior sysadmin”?](https://everythingsysadmin.com/2012/09/seniorsysadmins.html)
- Will Larson 談 Staff Engineering 的書和訪談：<https://staffeng.com/stories>
- Hacker News 上關於[升上 Architect（架構師）](https://news.ycombinator.com/item?id=23152092)的討論
