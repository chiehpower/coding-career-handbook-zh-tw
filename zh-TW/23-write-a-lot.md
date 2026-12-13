# 18 寫，大量地寫

> 「很多人低估了一件事：當個好的寫作者，不管是寫 email 還是寫文件，都能讓你更有影響力。我看到很多工程師忽略這項技能。你或許以自己的*程式碼*為傲，那你也應該同樣以*寫作*這門手藝為傲……**對工程師來說，寫作是一項被嚴重低估的技能**。」——*[Urs Hölzle，Google 第一任工程副總裁](https://www.linkedin.com/feed/update/urn:li:activity:6530173230102122496)*

如果你是認真想在程式職涯中發揮影響力，**你除了要會寫程式，也應該把文字寫好**。不管是在工作上，還是為了自己的職涯，開發者需要動筆的場合多得不得了；而對你這樣的知識工作者來說，把自己的知識寫下來，有一大堆特性讓這件事格外值得。

我最終的建議是：**養成高產出的寫作習慣**，最後拿到一個「**自己動手做的博士學位（Do-It-Yourself PhD）**」。

<a id="why-developers-write"></a>

## 18.1 開發者為什麼要寫作

開發者寫作最直接的理由，就是**工作上非寫不可**：

- 寫 email、code review、issue 和 pull request。
- 開發者想做某個專案，得先寫提案。
- 事情出包的時候，也得說明卡在哪裡、為什麼會當機。[Shit Happens](https://twitter.com/timbray/status/1260393664196403200)——如果你能寫出一份精彩的說明，展現你理解根本原因、也知道怎麼修，那任何失誤都能多一線曙光。
- 升遷時*一定*得寫自我評估，還要幫隊友寫同儕評量！
- 資深工程師在動手實作之前，都被期待先寫好設計文件。
- 有些公司甚至會根據開發者能否與內外部夥伴有效溝通，來評估他的影響力。
- [60-70% 的溝通是非語言的](https://www.pgi.com/blog/2020/03/how-much-of-communication-is-really-nonverbal/)。**遠端工作用寫作取代了肢體語言**。而要讓遠端工作規模化，唯一的辦法——[根據 Matt Mullenweg 的說法](https://ma.tt/2020/04/five-levels-of-autonomy/)，他經營的 Automattic（Wordpress 的母公司）是地球上數一數二大的遠端公司——就是走向非同步，也就是用*更多的寫作*來取代*面對面的時間*。因此寫作成了一種[遠端工作的超能力](https://snir.dev/blog/remote-async-communication/)。

寫作是[相鄰技能（adjacent skill）](https://nesslabs.com/adjacent-skills)的經典例子：一項你可以額外培養、能替你既有技能帶來乘數效果的技能。

有些開發者在工作上寫的文字比程式碼還多，影響力卻比只寫程式的人更大。當你走到程式職涯之後，不管是當工程經理帶人，還是當創辦人募資，這個現實只會越來越明顯。每個人的寫作風格可以天差地遠，只要研究一下 [Steve Jobs](https://sriramk.com/memos/jobs-top-100.pdf)、[Bill Gates](https://sriramk.com/memos/billgates-moviemaker.pdf) 和 [Mark Zuckerberg](https://sriramk.com/memos/zuck-unity.pdf) 這些領導者的內部備忘錄就一目了然。但他們都同意一件事：要放大自己的影響力，寫作至關重要。如果你有能力的話，請[鼓勵書面溝通的文化](https://www.mcls.io/blog/encouraging-a-culture-of-written-communication)，把寫作的好處擴散到整個組織。

> 「把文字寫好，你就能把有效溝通的能力放大到多個團隊、一整個組織，甚至全公司。而能夠跨出自己所在的團隊去溝通、去影響別人，正是工程師一路往上升時不可或缺的技能——從資深工程師，到各家組織所謂的 lead、principal、staff 或 distinguished engineer。」——*[Gergely Orosz](https://blog.pragmaticengineer.com/on-writing-well/)*

如果你偏好技術一點的比喻，可以把寫作想成**幫自己做快取**：

> 「資料庫就像是唯一的事實來源，所有關於使用者和客戶的資料都住在那裡……隨著你慢慢成長，資料庫沒辦法回應所有請求，於是你加上一層快取。大多數網路應用程式都是這樣擴展的。**寫作就是快取**。文件是快取。程式碼是快取。公司裡的*人*——也就是我——我是資料庫。」*——[Sahil Lavingia](https://www.youtube.com/watch?v=grXrGaT7DLw)*

你也可以純粹為了分享所學的樂趣而寫，光這樣就夠了。套一句我認識最多產的開發者作家之一說過的話：

> 說到底，我就是真的很喜歡分享我學到的東西。這是「提供資訊」、「傳承下去」、「幫忙」、「教學」、「不想重複講同樣的話」，以及「炫耀／臭屁」的某種綜合體。**我寫作，是因為我有話要說，因為我知道我在幫助別人，也因為我真的沒辦法*不*寫。** *——[Mark Erikson](https://blog.isquaredsoftware.com/2020/05/blogged-answers-why-i-write/)*

<a id="documentation"></a>

### 18.1.1 文件

我把**文件**（Documentation）獨立成一個特別的類別，因為它是打算長久留存的工作寫作。你可能得替自己的應用程式或服務寫文件，或是替未來的新人寫 onboarding 文件。

有些公司甚至奉行 [Documentation Driven Development](https://gist.github.com/zsup/9434452)（文件驅動開發）——在大家對某段程式碼的文件達成共識之前，一行程式都不寫。Jeff Bezos 以引進[「六頁」敘事備忘錄（“Six Pager” Narrative Memos）](https://www.anecdote.com/2018/05/amazons-six-page-narrative-structure/)聞名，這種簡報的結構就像一份模擬的新聞稿，目的是讓人先演練一遍、想像專案上線當天會是什麼樣子，再往回推。在 Amazon，任何重大專案啟動之前都必須先寫這個，因為[清楚的寫作和清楚的思考是相輔相成的](https://slab.com/blog/jeff-bezos-writing-management-strategy/)。

對開發者工具公司、遠端公司和開源專案來說，寫出優秀的技術文件同樣至關重要：

- [John Resig 把](https://www.khanacademy.org/computing/computer-programming/html-js-jquery/jquery-dom-access/a/history-of-jquery) jQuery 的成功歸功於文件：「*在它發布的第一天，我就寫好了文件。我坐下來把每個方法都看過一遍，記錄它是什麼、怎麼運作，還附上小範例……（在 2006 年）jQuery 是唯一有文件的 JavaScript 函式庫！*」
- Taylor Otwell（幾乎）一個人經營 Laravel，賺進八位數美元，他講得更直白：[「誰的文件寫得最好，誰就贏！」](https://saas.transistor.fm/episodes/taylor-otwell-didnt-even-like-computers)
- [GitLab 的手冊](https://about.gitlab.com/company/culture/all-remote/handbook-first-documentation/)開頭就寫：「*手冊優先（handbook-first）的文件做法，對一家運作良好的公司來說，其實是不知不覺中極為關鍵的事。雖然它感覺可以跳過——甚至沒效率——**但刻意把流程、文化和解法寫下來並整理好，所帶來的超額效益十分驚人**。反過來說，逃避有結構的文件，正是在公司裡灌輸一種**隱隱約約的混亂與困惑感**的最佳方法，會全面拖累成長。*」

技術寫作是一門很深的學問，裡頭的專門知識遠超過我這裡的篇幅所能涵蓋。[Google 有一門很棒的課](https://developers.google.com/tech-writing)可以去看看，不過要知道，你不必寫得跟專業技術寫手一樣，才算得上好的技術寫作。

<a id="career-capital"></a>

### 18.1.2 職涯資本

大多數開發者不公開寫作——他們寫的東西有一大堆就只是躺在公司的伺服器上。聰明的開發者會寫作，好讓自己 [Don’t Go Home with Nothing](https://training.kalzumeus.com/newsletters/archive/do-not-end-the-week-with-nothing)（別兩手空空回家）。他們明白，絕大多數開發者的職涯都比在現任公司的年資還長，而要在業界建立專業形象與名聲，最簡單的方法就是用自己的名字寫作。

為自己的職涯而寫，有個好方法是在業界頂尖的部落格和論壇上發表——任何付錢請你寫的人都會有嚴格的編輯標準，你可以一邊練習技術寫作，一邊賺錢、累積讀者：

- [Twilio Voices](https://go.twilio.com/twilio-voices/) 每篇技術文章付 500 美元，而且不一定要用到 Twilio！
- [Digital Ocean](https://www.digitalocean.com/community/get-paid-to-write) 和 [Linode](https://www.linode.com/docs/contribute/) 付 300 美元請你寫 Python、JS 或 Linux
- [WonderProxy](https://wonderproxy.com/blog/looking-for-authors/) 付 500 美元徵求測試相關的內容
- [ClubHouse](https://clubhouse.io/clubhouse-write-earn-give-program/) 付約 500 美元徵求給資深開發者／工程經理看的內容
- [Smashing Magazine](https://www.smashingmagazine.com/write-for-us/)、[CSS Tricks](https://css-tricks.com/guest-posting/)、[A List Apart](https://alistapart.com/about/contribute/) 和 [LogRocket](https://blog.logrocket.com/become-a-logrocket-guest-author-7d970eb673f9/) 付約 250 美元徵求前端文章
- [FloydHub](https://blog.floydhub.com/write-for-floydhub/) 付 150 美元徵求資料科學／AI／ML 的內容
- [Stack Overflow](https://stackoverflow.blog/2020/01/27/blog-contributor-guidelines/) 付 500 美元徵求一般程式設計的內容

你可以在 [WhoPaysTechnicalWriters.com](https://whopaystechnicalwriters.com/) 上找到更多。有些其他平台會視個案付稿費——幾乎所有影片課程網站，像 Treehouse、Lynda、Pluralsight 和 Egghead，都有某種形式的文字出版內容。

替其他平台寫作有兩點要注意——你會失去著作權（畢竟人家付了錢，不過這通常沒關係，因為在早期，把名字打出去更重要），而且你得經過編輯流程（這是好事！你要的就是這個！）。

不是每件事都得為了錢——最容易起步的方式，往往就是在成熟的平台上寫出很棒的回答。Jon Skeet 就是靠著在 StackOverflow 上大量回答而成名，一路寫到成為史上[貢獻第一名](https://stackoverflow.com/users/22656/jon-skeet)。

個人技術部落格是一種不需要任何人許可、而且歸你所有的寫作形式。Mattt Thompson 創辦了 NSHipster，「一份每週更新的刊物，專寫 Objective-C、Swift 和 Cocoa 中被忽略的小地方」，並建立起 [iOS 與 Swift 專家](https://flight.school/)的名聲。Jeff Atwood 和 Joel Spolsky 完全是[透過各自的部落格認識的](https://blog.codinghorror.com/introducing-stackoverflow-com/)，後來一起創辦了 StackOverflow。

你也從本書其他原則中看到了，你可以在**公開學習**（Learn in Public）的同時**把你的知識開源**（Open Source your Knowledge）並打造 **Friendcatcher**——只要網域是你的，你就不需要任何人許可就能發表，還能在自己掌握的發行管道上建立品牌。

就算你寫出了下一個偉大的開源專案，你還是得行銷它。來看 Dan Abramov 怎麼談[打造成功的開源專案](https://github.com/facebook/create-react-app/pull/489#issuecomment-244574463)：「*這也代表要寫部落格文章、做教學、發 pull request 到熱門開源專案的範例裡讓它們改用你的工具、在社群平台上和使用者聊聊他們想要什麼、準備宣傳素材（例如推文）、聯絡有影響力的人等等。開源是很大量的工作，光有一個專案是不夠的。*」

<a id="what-writing-does-for-you"></a>

## 18.2 寫作能為你做什麼

> 「寫作不只是傳達想法，它還會產生想法。如果你不擅長寫作、也不喜歡寫，你就會錯過寫作本來能產生的大部分想法。」——*[Paul Graham](http://www.paulgraham.com/writing44.html)*

寫作逼你去創造而不是消費，而且在你寫的時候，帶給你**規模**、**結構**與**力量**。

<a id="scale"></a>

### 18.2.1 規模

**寫作可以無限擴展**。我們以前寫在石板上，後來寫在羊皮紙上，靠人工一份一份抄寫。現代文明始於古騰堡印刷機的發明，它讓文字得以大量複製，也讓最優秀的寫作者得到了**不朽**。電腦把這個過程數位化，複製文字變得更便宜。網際網路則讓好文章能在幾秒內輕易傳遍全世界。人類史上頭一遭，好文章可以***爆紅***。其他媒體形式當然存在，互動性和資訊密度都更高，但論純粹的觸及範圍，寫作永遠不會被打敗。**當你寫作，你就把你的想法、你的品牌，還有你*自己*無限地放大。**

> 「掌握溝通能力，不論是口語還是書面，都等於替你其他任何技能配上一根阿基米德槓桿。」*——[Tim Ferriss](https://www.youtube.com/watch?v=wCPbPMRNnvk&feature=youtu.be)*

**寫作可以被搜尋**，而且**寫作永遠存在**。搜尋和儲存正是人腦特別不擅長的事——我們應該盡可能把這些丟給電腦處理。而剛好，最容易被索引、也最耐久的資訊儲存格式，就是*文字*。你記得五年前的 5 月 10 日你在忙什麼嗎？不記得，但你的日誌記得。

> 「當你寫作，你就成了未來的自己可以取用的資源。它會幫你省時間（翻出自己的部落格文章比重新 Google 一次快多了），功勞全歸你（而不是某篇 Stack Overflow 的文章），也會讓那些寫作感覺更加值得。」*——[Alex MacArthur](https://macarthur.me/posts/blog-for-your-own-sake)*

關於搜尋，順帶一提：**寫作讓你掌握自己的敘事**。對不認識你的人來說，你在網路上的形象就只有他們在 Google 上找到的東西。大多數人的「個人 SEO」都很糟。網路上大概不會有關於他們的*負面*報導，但通常會有一大堆數位足跡留下的雜七雜八。**寫作可以填滿那片空白**。如果我 Google 你，找到的是出色的文章，那我還沒見到你，對你的印象就已經好很多了。（*而且每個人在面試前都會 Google 你！這不「公平」，但這是事實。*）

> 「如果你沒有在網路上寫東西，那別人搜尋你的時候，找到的就會是你無法掌控的東西。」*——[Joel Spolsky](https://stackoverflow.fogbugz.com/default.asp?W25795)*

<a id="structure"></a>

### 18.2.2 結構

> 「寫作是思考的工具。如果你沒辦法隨著時間慢慢搭起一個思考結構，並且不斷回頭重新思考、修改它，你就只能受限於腦袋裡裝得下的那些東西。」*——[Conor White Sullivan](https://thetwentyminutevc.com/conorwhitesullivan/)*

大腦不擅長的另一件事，是替一團模糊、彼此鬆散相關的想法賦予結構。**寫作能整理你的思緒**。帶領過 Office 95 和 Windows 8 開發的 Steven Sinofsky 說得更直接：[Writing is Thinking](https://medium.learningbyshipping.com/writing-is-thinking-an-annotated-twitter-thread-2a75fe07fade)（寫作就是思考）。寫作的時候，你被迫排出一個明確的先後順序——就連無序清單也有隱含的順序。我們一邊寫，一邊替關鍵想法**加重份量**，並在用字遣詞上有所*強調*。連結是網路為寫作帶來的最棒的東西——你可以[用超連結指向原始出處](https://www.dw.com/en/hyperlink-when-tim-berners-lee-invented-the-world-wide-web-not-the-internet/a-19448729)，讀者想深入就能自己追下去，而你還是能不離題地繼續講你要講的。

> 「寫作是一個線性的過程，它逼你把腦中那團糾結鬆散的連結硬擠過一個狹窄的孔，讓它們攤在更嚴格的檢視之下。」——*[Andrew Bosworth](https://boz.com/articles/writing-thinking)*

**寫作是**忙碌心靈的**冥想**。它**逼你展開一場內心獨白**：你優先看重什麼？哪些抽象概念和分類最能描述你的世界？你可以說，**寫作替你的大腦做磁碟重組**，也**讓你保持誠實**。當你把自己為了解決某個問題所做的所有嘗試都寫下來，你其實就是在做[小黃鴨除錯法](https://en.wikipedia.org/wiki/Rubber_duck_debugging)，逼自己再次確認試過的做法合不合邏輯，同時建立一個「存檔點」，方便日後回頭查看。經過深思熟慮的寫作之後才產出的軟體，設計往往遠勝於那些事後才補寫文字的軟體。

> 「把事情寫下來，幫助我把自己真正在乎的東西整理成條文，也幫助我們在成長的過程中忠於自己的原則。」*——[Charity Majors](https://charity.wtf/2019/10/30/a-managers-bill-of-responsibilities-and-rights/)*

> 「把事情寫下來，是一種自律的媒介。」*——[Andy Grove](https://www.amazon.com/High-Output-Management-Andrew-Grove-ebook/dp/B015VACHOK/)*

**寫作讓別人覺得你更聰明**。一顆有條理的腦袋，每次都會立刻顯得比雜亂無章的腦袋聰明。正因為我們的大腦缺乏結構，我們才*渴望*結構。我最好的幾場演講都是從寫大綱開始的，因為**一份寫下來的大綱就是最小可行演講**。光是做過整理思緒這個練習，寫作甚至能讓你在毫無準備地開口時*聽起來*更聰明，不管是面對一大群人，還是只對一位同事。你知道那種時刻吧：講者說了一句很有深度的話，大家都急著抄下來？*那句話八成在說出口之前，早就先被寫在某個地方了。* 換個角度說：寫作讓*你實際上有多聰明*得以顯露出來。

> 「我在公開場合說的話，幾乎沒有哪一句是我沒先寫下來過的。」*——[Neil DeGrasse Tyson](https://www.perell.com/podcast/neil-degrasse-tyson) 談他為什麼這麼會溝通*

<a id="power"></a>

### 18.2.3 力量

**寫作讓你用很低的成本探索想法**：一篇文章寫到一半要轉向很容易，剪下貼上就能重新組織，在定案之前還能試試不同的用字和結構。這是因為**寫作很便宜**——你只要幾段文字就能勾勒出一整套架構或商業計畫，完全不必實作！但寫作的便宜不只在於實驗——你還可以把各種假設情境攤開來、把邊界情況想過一遍，而不必馬上真的去處理它們。

> 「寫作是我表達——並藉此消除——我們種種可能想偏的方式的方法。」*——Zadie Smith*

**寫作是抽象的**。你可以傳達還不存在的感受、系統、概念和故事。寫作是創作者最好的朋友，因為它不受*現實*這類麻煩東西的限制。然而，**寫作同時也是有限制的**——你不能挑顏色、不必煩惱音訊、不用瞎調螢幕解析度，也不必做那成千上萬個完美主義者拿來東摸西摸、藉以逃避創作的小小設計決定。於是你消除了選擇的弔詭，**直接動手**，把你的想法和所學搬上印刷的紙頁和數位的文件。

**寫作替你把輸入緩衝起來，直到你準備好為止**。想法、資訊和學習都是隨機、連續不斷地發生的，它們才不管你個人的行程表。可是你能用來創作的時間有限。**你需要讓機緣巧合與專注並存**。想法一來就寫下來，能幫你「儲存心理狀態」，把創作延後到時機成熟、而且你手上的材料足以做出真正*了不起*的東西的時候。**寫作把「推」變成「拉」（push 變 pull）。**

> 註：這和**備料式寫作（Mise en Place Writing）**（[第 36 章](41-mise-en-place-writing.md)）有關。

**寫作不需要任何人許可**。有權威的人確實更容易立刻取得信任，但理想上，好想法只要被寫下來，就可以來自任何地方。Paul Graham [說得最好](http://www.paulgraham.com/essay.html)：

> 「*任何人都可以在網路上發表文章，而它會像所有文字該有的待遇那樣，依據它說了什麼而不是誰寫的來被評斷。你憑什麼寫 x？**你寫了什麼，你就是什麼**……網路很可能會讓這個時代成為散文的黃金年代。*」

網際網路再怎麼說都稱不上嚴格的功績主義，但大概比現實世界中任何類似的機構都更接近。

<a id="how-to-become-a-good-public-writer"></a>

## 18.3 如何成為一個好的公開寫作者

**你應該大量地寫。**

請注意，我沒有把這一節寫成如何當個「偉大」的寫作者。因為我自己就不是。但重點也在於：你不必是個「偉大」的寫作者，也能把程式職涯走好。你只需要**夠好（Good Enough）**（[第 16 章](21-good-enough.md)）。

<a id="getting-started-1"></a>

### 18.3.1 起步

平常沒在寫作的人，被要求開始公開寫作時會有所遲疑，這很可以理解。你可以用三個簡單的步驟起步：

- **找個地方寫**：對有些人來說是老派的紙本筆記本，對另一些人來說，[Emacs Org mode](https://orgmode.org/) 可能很合用。我用 OneNote 或 Notion 寫，因為可搜尋和跨平台對我來說很重要。
- **找時間寫**：排除讓你分心的事物。你在分心上浪費了大把時間。用寫作來填補日常作息裡那些無聊的空檔。寫作時開飛航模式。你大概花了很多時間在讀／看／聽給開發者的內容——從中撥一些出來，*把你學到的寫下來*——不然的話，其中 99% 都會從你的記憶裡消失，那你當初乾脆別看算了。你也可以犧牲一項壞習慣，像是看電視或滑社群媒體的時間，換來更多時間寫作。
- **拿不定主意，就先別發表**：我永遠都會鼓勵你把作品發表出來，但如果你不確定該不該發，那就先留著別公開。更重要的是建立寫作的習慣——等你找到自己的風格之後，再把寫好的東西發表也不遲。

很多人不發表自己寫的東西，是因為**冒牌者症候群**。我肯定不是第一個、也不會是最後一個告訴你這句話的人：**你不必是專家**，也可以寫某個主題。真有必要的話，就放一個大大的免責聲明，說明你對這個主題做過哪些研究，寫錯了就讓大家糾正你。**專家就是這樣變成專家的。**

另一種反對意見是，你還是**沒時間寫**。別忘了，你可以明確地抱著幫*自己*省時間的目的來寫。當你替讀過的東西做摘要，你不只把它在記憶裡鞏固下來，也替未來的自己省了時間，哪天再碰到它或需要引用它的時候就用得上。至於回答問題——與其同一件事解釋了一遍又一遍——你只要把解釋寫一次、發表出去，就搞定了。從此以後，直接叫人去看那篇就好。就像 Scott Hanselman 說的：[Do they deserve the gift of your keystrokes](https://www.hanselman.com/blog/DoTheyDeserveTheGiftOfYourKeystrokes.aspx)？（他們值得你送上這份敲鍵盤的禮物嗎？）

有些人覺得自己**沒有靈感、不知道要寫什麼**。簡單！我有四個類別讓你開始動筆：

- 替你學到的東西（演講、podcast、部落格文章、書）寫摘要。[Bloom’s Taxonomy](https://cft.vanderbilt.edu/guides-sub-pages/blooms-taxonomy/)（Bloom 的教育目標分類法）告訴我們，記憶只是學習的開端；我們得用自己的話去**理解、應用、分析、評鑑和創造**，它才會成為我們的*一部分*。
- 寫下你「如何工作」的標準流程，就像這篇〈[How I Write Backends](https://github.com/fpereiro/backendlore)〉
- 寫下有趣的實戰故事：服務中斷、惱人的 bug、效能改善
- 找找別人在問的問題（例如在 Twitter、Reddit、StackOverflow 等地方），用你自己的話回答

寫新聞類的東西（例如「本週 X 大小事」）很誘人，但那種內容的半衰期非常短。可以的話，優先選擇[長青內容（evergreen content）](https://ahrefs.com/blog/evergreen-content/)——5 到 10 年後依然有參考價值的主題——才能享受到 Lindy 複利（在[第 12 章](17-specialize-in-the-new.md)討論過）。

**把對你來說顯而易見的事寫下來。** Derek Sivers 很愛說：[What’s Obvious to you is Amazing to Others](https://sivers.org/obvious)（對你顯而易見的事，對別人來說很驚奇）：

- 首先你可以從 **What** 類的主題開始：「Kubernetes 是什麼？」「Agile 是什麼？」（Julia Evans 的[免費小誌（zine）](https://wizardzines.com/)就是很棒的例子，不過你的當然可以只有文字）
- 接著進展到 **How**：「我要怎麼在 Y 裡面做 X？」（Josh Branchaud 多年來只靠發[小小一口大小的 TIL](https://github.com/jbranchaud/til)，就累積了龐大的讀者群）
- 然後用 **Why** 來做點內省：[Why Do We Write `super(props)`?](https://overreacted.io/why-do-we-write-super-props/) 這種探討大家習以為常卻很少深究的事
- 再來用 **When** 和 **Who** 類的主題，寫得更有歷史感、更內省。小心別洩漏機密資訊！

要特別留意*你自己*問的問題。當你找出答案之後，別就這樣繼續過你的日子——**把它寫下來！** 就像 [Chris Coyier 說的](https://twitter.com/chriscoyier/status/925081793576837120)：「寫出那篇你當初 Google 時希望能找到的文章」。你不會知道，當同樣的需求再次出現、或是別人遇到同樣的問題時，你會多常回頭參考自己寫的東西。

<a id="going-public"></a>

### 18.3.2 公開發表

你終究應該試著把寫的東西發表出來，尤其是因為：讓別人讀你的文章、糾正你的錯誤、成為你作品的粉絲，就佔了寫作好處的一半！Andrej Karpathy，那位負責 Tesla Autopilot 的 Stanford 超級明星，就[提到](https://twitter.com/karpathy/status/1159699558172991488)他會「多走一哩路，因為知道別人可能會仔細檢視［他］發表的作品……［所以他會］更努力把東西做得正確、一致」。

> 「寫成部落格文章，讓我被要求負責的標準，比在公司內部**任何時候**都還要高。」*——[Troy Hunt](https://www.youtube.com/watch?v=-MUhcgXBj_A&feature=youtu.be)*

你可能是那種作品一放出去就**渴望回饋**的人（我們大多數人都是）。請接受一個事實：每個人在找到讀者之前，都會在荒野中遊蕩很長一段時間。David Perell 把這稱為 [Four Months of Quiet](https://www.youtube.com/watch?v=7HI5CISSPms&feature=youtu.be)（四個月的寂靜）：你可能連續 15 週每週發一篇部落格文章，到了第 16 週才被注意到。我自己大概花了一年。至於 Troy Hunt，[他花了好幾年寫天南地北的各種主題](https://www.youtube.com/watch?v=-MUhcgXBj_A)，才找到自己的利基，成了「那個搞資安的」。也想一想你所服務的**社群**。專注在單一平台，不要亂槍打鳥——每個平台都有自己的怪癖和眉角，讓某些類型的內容在那裡的表現比在其他任何地方都好。先在那個平台上把讀者群養起來，再把他們帶到你自己掌控的網域。

> 註：關於「擁有自己的網域」，詳見**行銷自己**（[第 39 章](44-marketing-yourself.md)）

結論是：要有耐心，好好磨練你的寫作。你終究會找到自己的節奏。[撐得夠久，就會被注意到](https://nathanbarry.com/endure/)——你*一定*會被注意到，因為做過這件事的人，會注意到其他正在做這件事的人。高手認得出高手（Game recognizes game）。

你寫什麼，深受你讀什麼影響。**去讀、去做有趣的事**。鑽進兔子洞裡。回到過去挖寶。如果你讀的東西跟其他人都一樣，那就別納悶為什麼沒人讀你寫的。

把「大家」都*知道*、卻沒人寫下來的事寫下來。回答每個人都想知道的兩個問題：「**所以呢？（So What?）**」和「**那現在怎麼辦？（Now What?）**」把複雜的事情用簡單的方式解釋。保證會有人對你感激不盡。**每個部落都需要一位書記（Every tribe needs a scribe）**。不是所有東西都能寫下來——[Polanyi 悖論](https://en.wikipedia.org/wiki/Polanyi%E2%80%99s_paradox)告訴我們有很多東西寫不出來——但有大量的知識沒被寫下來，純粹只是因為*沒人肯花那個工夫*。這本書彙整了從*多年*的個人與集體經驗中學到的內隱知識，但只要夠有決心，任何人都寫得出來。

如果你想把 SEO 做好，可以試試 TDD：**Title Driven Development（標題驅動開發）**。用 [KeySearch](https://keysearch.co/research) 這類關鍵字研究工具，找出你排得上名次的關鍵字。然後挑一個你知道有效的標準標題格式——因為這種標題你早就讀過幾十篇了（這些點子來自 [Monica Lent 的免費部落格寫作課程](https://bloggingfordevs.com/)）：

- React Router with TypeScript: The Complete Guide
- How to use React Router with TypeScript
- Step-by-step: How to use React Router with TypeScript
- Use React Router with TypeScript (2020 Guide)

或者，如果你想提供*更多*脈絡，有個很流行的寫作範本，分成 4 個步驟：

- 講一個吸引人的故事
- 把它連結到你的個人經驗
- 提出一個解決方案
- 以實用的操作技巧作結。

從心靈勵志到食譜部落格，到處都愛用這個格式，因為它*有效*。

話雖如此，有時候讀者就是想看深入的長文——那就針對你的主題，寫出最全面、最終極的資源吧！這在內容行銷的世界裡叫做[摩天大樓技巧（the Skyscraper technique）](https://ahrefs.com/blog/skyscraper-technique/)。Corbett Barr 把這稱為 [Write Epic Shit](https://fizzle.co/sparkline/write-epic-shit)（寫出史詩級的東西）——網路會不成比例地獎勵高投入、高品質的內容。主題可以是*任何東西*，從 [A Complete Guide to CSS Grid](https://css-tricks.com/snippets/css/complete-guide-grid/) 到 [Falsehoods Programmers Believe About Names](https://www.kalzumeus.com/2010/06/17/falsehoods-programmers-believe-about-names/) 都行。不過，如果你*每次*都想這樣搞，會把自己累垮，所以別覺得你做的*每件事*都得達到高不可攀的標準。另外也可以參考 Flavio 的 [SEO learnings from blogging every day](https://flaviocopes.com/blog-seo/)（每天寫部落格學到的 SEO 心得）。

不要害怕把自己寫過的東西拿來重新混搭。幾乎可以肯定，沒有人會把你寫的*每一篇*都讀完。David Perell 的 [Five Pillars of Writing](https://www.perell.com/blog/the-ultimate-guide-to-writing-online#block-yui_3_17_2_1_1555023647237_47521)（寫作的五大支柱）最後一項，就是*重新包裝既有的作品*。如果想法之間有關聯，就連結回去，或是整段搬過來，或是乾脆丟掉、重寫得更好。在不知道你是在混搭舊作的人眼裡，你會顯得產量驚人，作品品質也高得不可思議。舉個例子：這本書大約有 10 章原本是部落格文章，這讓本書更快完成，不過每一章都經過大幅改寫。

如果你想**快速**得到回饋，有個幾乎保證有效的方法——**接住別人拋出的東西（Pick Up What They Put Down）**（[第 19 章](24-pick-up-what-they-put-down.md)）。套一句 Dale Carnegie 的話：「[想當個有趣的人，就先對（別人）感興趣](https://dramatictrainingsolutions.com/interesting-interested-dale-carnegie/)」。一個一個地建立關係，而不是把你的文章灑向冷漠的網路，然後祈禱它有用。

> 要我給人釋放創造力的建議，其實就是**去把東西放到這個世界上**。什麼舊東西都好——不必是*厲害*的東西——就是**隨便什麼都行**。你可以去模仿，就像翻唱歌曲的音樂人那樣……創造力就只是動手做，就只是把東西放出去，不必原創到嚇死人。*——[Derek Sivers](https://robhope.com/yo-sivers)*

<a id="the-diy-phd"></a>

### 18.3.3 DIY 博士學位

你可以靠著拿到一個「自己動手做的博士學位」，成為一個非常優秀、備受敬重的寫作者：

- **尋找一個興趣交會點（Nexus of Interest）**，也就是你最感興趣、同時別人也感興趣的主題
- **寫一百萬字**，刻意地從你現在的位置不斷進步，直到成為那個主題在全世界首屈一指的專家

第一部分很直觀。大多數的人生建議最後都會收斂到某種形式的 [Ikigai](https://medium.com/thrive-global/ikigai-the-japanese-secret-to-a-long-and-happy-life-might-just-help-you-live-a-more-fulfilling-9871d01992b7)（生き甲斐，生存的意義），也就是你應該去做「你熱愛的事、你擅長的事、世界需要的事、有人願意付錢請你做的事」四者的交集：

![四個圓圈組成的 Ikigai 圖，結合了你熱愛的事、你擅長的事、世界需要的事，以及有人願意付錢請你做的事，重疊處分別是熱情、使命、專業與志業。](../images/file15.png)

*Ikigai*

然而，如果這四樣你一樣都還不知道，這就遙不可及。寫作正是通往那裡的路。所以我們可以做兩個簡化的假設：

- 與其聽「做你所愛」這種老掉牙的建議，我們假設你會學著**愛上你做得好的事**。這才是比較貼近現實的真相，也更能解釋為什麼有人會毫不反諷地熱愛並擅長各式各樣的事情，從稅法最佳化，到替市值數十億美元的企業設計高可用性系統。
- **世界需要的任何東西，你都能靠它賺到錢。** 就像 Naval Ravikant [常說的](https://nav.al/possible-careers)：「網際網路大幅拓寬了職涯的可能空間。大多數人還沒想通這一點。」全球性的觸及讓每個利基都擺脫了地理限制，而全球性的支付系統則讓每個人都能打造出服務各個利基、而且活得下去的事業。

這樣一來，我們就把 Ikigai 概念的四個部分壓縮成兩個：找到你最感興趣、同時別人也感興趣的東西。這就是 Ikigai 最原始的精髓，也就是我所說的**興趣交會點**。

第二部分就沒那麼顯而易見了——寫一百萬字，藉此找到你的興趣交會點，同時也讓自己成長為那個領域首屈一指的專家。

**為什麼是一百萬字？**

重點不在精確的數字，而在於那個能把你變成世界級權威的努力量級。你這輩子已經寫過一次一百萬字了，搞不好是兩次。把你從寫下第一個字到最後一場高中考試（或是你人生路上相當於那個階段的時間點）寫過的所有東西加起來。那大約是一百萬字，讓你從不識字變成讀寫能力很強。接著，如果你上了大學，尤其是文理學院，你又寫了差不多一百萬字才拿到學位，涵蓋你的報告、畢業論文、課堂專題、課外活動等等。

光是寫別人指定你寫的東西，你就已經有了這麼多成就。現在，身為成年人，想像一下：如果你寫一百萬字，去尋找、研究並分享你指派給*自己*的題目，會發生什麼事。你不需要任何招生委員會的許可。你不需要指導教授來支持你的研究（雖然 mentor 會有幫助！）。你不需要一個已經存在、有系所、有補助、有捐贈基金的學門。你只需要找到你的興趣交會點，然後朝著它寫出並發表比地球上任何人都多的作品。

**「這」就是 DIY 博士學位。**

步調隨你高興。我喜歡 1000 天、每天 1000 字這種對稱感。扣掉週末和休假，一年大約有 250 天，所以算下來就是連續四年，每天寫四頁、每頁 250 字的筆記、想法、部落格文章、文件和程式碼註解。

> 那麼，你要怎麼學會把（任何東西）寫好？答案只有一個：**只要你寫，你就會學會把東西寫好。大量地寫。**——[Jacob Kaplan-Moss](https://jacobian.org/2009/nov/11/technical-style/)，談 Django 文件

在寫作專家之間，幾乎所有人都同意**量會帶來質**（但它不會「自己發生」，你得**刻意進步**）：

- Jeff Atwood 的 [How To Achieve Ultimate Blog Success In One Easy Step](https://blog.codinghorror.com/how-to-achieve-ultimate-blog-success-in-one-easy-step/) 只有一個步驟：「**挑一個你過得下去的發文頻率，然後堅持下去**……只要你能展現出寫作的意願，以及**不斷持續進步**的渴望，你最後一定會成功。」
- 暢銷作家 Tim Ferriss 用的是這條規則：**每天寫[兩頁爛東西](https://99u.adobe.com/articles/7252/tim-ferriss-on-the-creative-process-and-getting-your-work-noticed)**。他把期待壓得夠低，才不會被嚇到連開始都不敢。
- Julia Cameron 每天一早先手寫三頁意識流文字，她稱之為 [Morning Pages](https://littlecoffeefox.com/morning-pages-changed-life/)（晨間隨筆）——[Brian Koppelman 也這麼做](https://fs.blog/knowledge-project/brian-koppelman/)，藉此壓過負面情緒、啟動自己的創造力，寫出有數十億人收看的精彩影集。
- **剛好，2 頁、每頁 500 字，加起來就是一天 1000 字。** 這正是 Nathan Barry 在 2012 年做出的承諾，在那之後他才出版了第一本書、累積了追隨者，最後打造出一家九位數美元的 email 行銷公司。[他承諾每天寫 1000 字](https://nathanbarry.com/commitment-changed-career/)，甚至還做了一個 App 來追蹤。他的體悟是：「[緩慢而持續的進展，是成就大事的唯一方法](https://nathanbarry.com/365/)」。

你大概在想：*不可能這麼簡單吧*。要寫出好作品還牽涉到其他千百件事，而這個簡單的目標完全沒有處理到那些。沒錯，那是本書之後的章節，但我賭你會在過程中自己摸索出來。只不過，**如果你連最起碼的「多寫一點」都沒做到，你就到不了那裡**。

事實是：你寫得*多好*幾乎不重要。一些最受推崇的開發者作家，像是 [Steve Yegge](https://gist.github.com/chitchcock/1281611)、[Patrick McKenzie](https://kalzumeus.com/) 和 [Dan Luu](https://danluu.com/)，都不遵守任何傳統的「好文章」模式。一句拖到天邊的長句、落落長又沒結構的碎念段落、冷僻又滿是行話的典故，這些通通不重要。重要的是，他們知道自己喜歡談什麼，也知道什麼能抓住讀者的興趣。

> 我們在學校得到的傳統寫作建議非常糟，因為它沒有把重點放在寫作真正重要的事情上。文法、風格、結構，這些都不重要。你知道什麼才重要嗎？**娛樂你的讀者，或是讓你的讀者長知識**。*——[Nick Maggiuli](https://www.youtube.com/watch?v=7HI5CISSPms&feature=youtu.be)，Of Dollars and Data*

一天 1000 字是不小的承諾——大約要寫 2 到 5 個小時，看你的流程和目的而定。記得，它不必寫得*好*——只要對未來的你有用就行。你可以這樣達標：

- 500 字的筆記，記下你讀到、學到、看到、聽到的一切
- 250 字的日誌，記錄你的心理狀態和目標（寫日誌是很棒的時光旅行方式）
- 250 字真正寫給別人看的東西——文件、部落格文章等等。

看起來沒那麼可怕，對吧？當然，你想怎麼調整都可以。字數怎麼算，真的完全看你。Nathan Barry 承諾每天 1000 字的時候，分量夠重的創作——例如錄一支 YouTube 影片或一集 podcast——也算進他的額度。對我來說，推文和程式碼不算。把腦中的點子一股腦倒成一份清單，就像我寫這篇文章之前做的那樣，算。替文章寫摘要、寫私人日誌，算。你可以用不同的標準要求自己。你的人生，你說了算。

如果以你現有的責任來看，一天 1000 字的步調太吃力，那就放慢速度、拉長時間。每天 800 字寫五年。每天 666 字寫六年。每天 400 字寫十年。依個人口味調整！**這是馬拉松，不是短跑**。

**當你承諾要寫一百萬字，會發生幾件事**：

- **你會對自己吸收的內容更挑剔**。寫筆記和做摘要都要花時間。如果你是抱著要把所學寫下來的打算去吸收內容，你的時間就會變少，因此不得不更挑。當你從「*為了消費而消費*」切換到「*為了創造而消費*」，你自然會少花時間當被動的消費者，多花時間當主動的混搭者和創作者。
- **你會想從自己寫的東西裡得到更多**。你會想用寫作來幫你想通或學會那些對正職工作有幫助的事。[引用 Addy Osmani 的話](https://twitter.com/addyosmani/status/1260779133769924608)：「*把你學到的東西寫下來。這會逼你把主題理解得更透徹。有時候，你知識上的缺口要到你試著向別人解釋時才會變得清楚。就算沒人讀你寫的東西也沒關係。光是為了**你自己**去做，你就能收穫很多*。」久而久之，你可能會想試著寫出篇幅長、內容集中、隨時間不斷累積的資訊庫（[第 13 章](18-open-source-knowledge.md)），而不是一連串互不相干的單篇文章。
- **你會想把它分享出去**。既然都花時間寫了，你會想確保它觸及最廣的合適讀者，來提高投資報酬率。大多數開發者寫的東西，都死在聊天室和私人 email 裡。你應該以擴大觸及、延長壽命為目標，讓你的影響力產生複利。（*先說清楚：你不該把你寫的**每樣東西**都發表出來！*）
- **你會引用你自己**。因為你的寫作量這麼大，久了以後，任何一個主題你都會寫下自己的立場和一份權威的資源清單。你的文字成了你自己的第二大腦（Second Brain）。（別人也會引用你！）
- **你不會害怕寫作**。當工作上有真正要緊的東西需要你來寫，別人可能會退縮，但你早就以遠高於任何人的標準、高強度地練習了比誰都久的時間。
- **你會想投資在把文章寫得更好這件事上**。既然都下定決心了，不如就把它練好。一種方法是建立一套寫作系統，把寫作前的準備和寫作本身分開（*見：備料式寫作（Mise en Place Writing），[第 36 章](41-mise-en-place-writing.md)*），甚至去找專業的教練或訓練。這筆投資很划算，因為你已經承諾要寫很久很久。
- **你的寫作會進步**。光是因為你在各種人生情境下、用各種形式、寫過各種主題。別人看了你的作品，會好奇你是怎麼做到的。你會告訴他們——就像我現在告訴你一樣——但他們不會相信。*一定有什麼祕訣吧*。沒有。

這一切，都來自一個簡單的承諾：針對你最感興趣、同時別人也感興趣的事，寫一百萬字。這件事很簡單，但不容易。在完成它的路上，你可能會遇到許多個人的阻礙。但如果你能克服它們，我真的想不出你怎麼可能不成功。

<a id="committing-to-writing"></a>

## 18.4 對寫作許下承諾

我沒有當過父母，但我把這件事比作我聽說的、帶著第一個孩子回家的那第一天。你很害怕，你不知道自己是不是那塊料，你不知道自己有哪些事不知道。但你才剛簽下去，接下來大約 20 年都要養育這個孩子。**在你人生接下來的 1000 萬分鐘裡**，你都會是個爸媽。所以，你找資料來讀、動手嘗試、從錯誤中學習，然後每天都在「當爸媽」。每年都有數百萬人*許下這個承諾*，最後也多多少少摸索出如何成為孩子深愛的好爸媽。

你的寫作、你的個人品牌、你的職涯也是一樣。**那是你的寶寶**。一旦你意識到它是你的，而你別無選擇、只能每天做下去，你就會摸索出該怎麼養它。

找到一群正在經歷同樣事情的人會有幫助。現在有一堆幫你堅持寫作的平台：[750 Words](https://750words.com/)、[Diary Email](https://diaryemail.com/)、[WriteNext](http://writenext.io/)、[Commit](https://www.producthunt.com/posts/commit)、Reddit 的 [No Zero Days](https://www.reddit.com/r/NonZeroDay/) 和 [Writing Prompts](https://www.reddit.com/r/WritingPrompts/)，或是[這本書自己的社群](https://twitter.com/coding_career)。你甚至可以寫在 Git repo 裡，把 GitHub 的連續紀錄追蹤功能當成逼自己履行承諾的工具。又或者，你可以乾脆公開發誓要[像 Pat Walls 那樣每天寫部落格](https://patwalls.com/this-new-blog)，然後*做就對了*。你高興就好！

這一章不是寫作建議。**這是建議你*去*寫**。寫作建議我也有，但你得先**寫得像呼吸一樣自然**，才走得到那一步。

> 「我寫作是因為我害怕寫作，但我*更*害怕不寫。」*——Gloria E. Anzaldúa*
