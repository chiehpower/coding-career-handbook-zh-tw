# 27 軟體這門生意

> 作者註：這一章談的是*軟體這門生意*，而不是創造軟體本身的藝術與科學。這一章的標題原本是「Intro to Tech Strategy」（科技策略入門），但因為內容已經不再只是入門，所以後來升級了。「Business of Software」同時也是一個很棒的系列研討會的名字，對象是軟體創業者，你應該去看看[過去 Business of Software 研討會累積下來的豐富演講](https://businessofsoftware.org/videos/)。

不用說也知道，你寫的程式本身並沒有獨立的價值。它必須*有用地應用*在某個經濟問題上，才能在真實世界產生可長可久的影響。

<a id="tech-strategy-and-your-career"></a>

## 27.1 科技策略與你的職涯

跟你的職涯也許更相關的是：別人會把你的程式能力，跟你公司的成敗連在一起。對於一位 Uber 的早期工程師，就算我們完全不知道他實際貢獻了什麼，還是會推斷他的能力比較強；相較之下，一個待在沒沒無聞新創的人，可能做出了有趣得多的成果，卻得不到同樣的評價。

就算你不在乎這些，也從來沒打算當創辦人，了解你所在的這門生意，還是能讓你提出建議、排定工作的優先順序時，跟經濟上的機會對齊。感覺起來也許沒什麼，但身為離程式碼最近的人，對於最後交付出去的體驗，你其實有*非常大*的自主權：

- 你負責估算交付時程，並且對嚴重的技術阻礙提早示警
- 你在「快又髒」的做法和「正確」的做法之間做技術取捨
- 你要選擇為了擴展性和可插拔性而做抽象，還是拒絕過早的抽象
- 你會評估商用解決方案，並跟自行打造的成本做比較——也就是惡名昭彰的「[自建還是購買（build vs buy）](https://www.scalyr.com/blog/build-vs-buy/)」決策
- 你可以針對每一種可能發生的系統故障做防禦性的程式設計，也可以搞清楚在哪些地方，故障反而比解藥更能讓人接受
- 你會在無障礙（Accessibility）、UI/UX、上線時間（Uptime）和回應時間的小細節上斤斤計較，因為這些對使用者很重要
- 你能從你的資料模型和既有的框架（以及外掛）裡，找出容易實作、「唾手可得」的點子，並建議給你的 product owner。

隨著你的自主權越來越大，你會開始可以挑自己要做的專案，甚至提案新的計畫，最後由你來負責（這是一步*超棒*的職涯好棋）。

如果你[讀過 Google Maps 的衛星檢視差點被取名為「Bird Mode」的故事](https://9to5google.com/2019/02/25/sergey-brin-google-maps-bird-mode/)——那是 CEO 的決定，卻被產品團隊無視了——你就會明白，你那包山包海的權力甚至大到可以替產品*命名*，而這可不在任何開發者的職務說明裡。到了緊要關頭，**開發者就是最後一道防線的設計師和產品經理。**

隨著你的資歷越來越深，你的商業判斷力也必須跟著成長。事實上，隨便翻一下任何一份**工程職涯階梯**（[第 26 章](31-career-ladders.md)），你就會知道你對業務的影響，對你的職涯晉升有多重要。

最後——你所使用的技術，也深受它們背後的經濟誘因影響。「自由且開源」並不代表「不帶任何商業考量」，也不代表「方向開放、由直接民主決定」。你所依賴的平台
，不論是瀏覽器、公有雲、資料庫、金流／出貨平台，甚至是程式語言的發行版，背後全都有龐大的投資。*有些甚至遠遠超過 10 位數！*

<a id="software-is-eating-the-world"></a>

## 27.2 軟體正在吞噬世界

2011 年，[Marc Andreesen 寫了「Why Software is Eating the World」](https://a16z.com/2011/08/20/why-software-is-eating-the-world/)，闡述了他那家創投公司的根本論點。**我把這篇指定為你的必讀文章**。它預言了此後十年大型軟體公司的崛起，也論證了為什麼現在每個產業做的都是軟體這門生意。之後 Marc 又陸續更新了他對[醫療保健](https://a16z.com/2019/08/16/software-eaten-world-healthcare/)、[生技](https://a16z.com/2019/08/23/software-eats-healthcare-bio-next/)和[加密貨幣](https://a16z.com/2019/08/29/internet-past-crypto-future-crypto-regulatory-summit/)的看法。

這在軟體業現在已經是普遍的認知，就算你不同意，至少也該知道有這回事。（不過它確實把軟體工程師擺在新世界的中心，所以你大概多少會有點喜歡！）

<a id="horizontal-vs-vertical"></a>

## 27.3 水平 vs 垂直

科技策略裡最基本的分野，就是事業走的是**水平（Horizontal）還是垂直（Vertical）**。

如果你做的是基礎建設，你可能對「水平擴展 vs 垂直擴展」很熟。這裡講的不是那個。這裡我們是從你的客戶的角度來談：

- 如果你的事業從頭到尾就是設計來服務單一產業或單一類型的客戶，你就是**垂直**事業。垂直事業的成長方式，通常是提供越來越多功能來服務手上既有的客戶，儘管這些功能在別的地方早就有獨立的產品在賣。目標是成為「一站式服務（One Stop Shop）」。垂直整合的時候，使用者體驗可以好到*讓人驚豔*——但一碰到限制，就會讓人很挫折。
- 如果任何產業的客戶都能用你的事業，你就是**水平**事業。水平事業的成長方式，通常是觸及越來越多種類的客戶，需要什麼整合就做什麼整合，或是加上各種旋鈕和設定來配合他們的使用情境。目標是「把一件事做好（Do One Thing Well）」，並且做到世界第一。很多「[API 經濟（API Economy）](https://a16z.com/2018/03/13/api-economy-why-what-how/)」的開發者工具平台都是水平的：Stripe、Auth0、Okta、Twilio。

水平與垂直之爭，在電腦運算的歷史上是個永恆的主題。Intel 前 CEO Andy Grove 是這樣[描述他職涯當中電腦產業的轉變](https://www.goodreads.com/book/show/66863.Only_the_Paranoid_Survive_Lessons_from_the_CEO_of_INTEL_Corporation)的：

![比較 1980 年前後垂直整合的電腦產業（每家公司包辦每一層），以及 1995 年前後的水平產業（專業廠商各自在晶片、電腦、作業系統、應用程式和通路這幾層裡競爭）。](../images/file22.jpg)

*電腦運算的分拆*

新的技術類別通常從垂直起步，因為需要的所有零組件還沒有別人在做。到後來，各個角色的定義夠清楚了，水平的專業廠商才有存在的道理。[Clayton Christensen 把這個過程描述](https://claytonchristensen.com/books/the-innovators-solution/)為從「相互依存的架構走向模組化的架構」。這通常會變成各做各的、一團混亂，於是接著會出現一股反向制衡的力量，最後我們來到一個不太安穩的均衡，同一個產業裡同時有水平和垂直的玩家。兩者可以同時成功，就像我們在 [Slack vs Microsoft Teams](https://stratechery.com/2020/the-slack-social-network/) 看到的那樣。

要描述這個分野，通常還會用另外兩個類比：

- **Apple（垂直）vs Android（水平）**：Apple 在高階智慧型手機市場是 100% 垂直整合。從 Apple Pay、iMessage、iCloud、iOS，一路往下到用 [Apple Silicon](https://mondaynote.com/apple-silicon-the-passing-of-wintel-79a5ef66ad2b) 自己做處理器。Android 則是免費的開源作業系統，各式各樣的手機、手錶、汽車、家用裝置、相機、電視，甚至冰箱製造商都在用。
- **綑綁（Bundling，垂直）vs 分拆（Unbundling，水平）**：這指的是 Jim Barksdale／Marc Andreesen 的那句名言：「[在軟體業賺錢只有兩種方法——綑綁和分拆。](https://hbr.org/2014/06/how-to-succeed-in-business-by-bundling-and-unbundling)」看你問的是誰，我們現在正處在商用軟體[大分拆（Great Unbundling）](https://a16z.com/2019/09/11/platforms-verticals-unbundling/)的中段或尾聲——把 Microsoft Office 套裝軟體換成 Airtable、Zoom、Notion 和 Slack——然後等到我們厭倦了在幾十個訂閱服務之間跳來跳去，又會再一次要求整合的體驗。

技術一旦成熟，通常就是爆發分拆版「寒武紀大爆發」的大好時機，[Craigslist](https://www.cbinsights.com/research/craigslist-unbundling/)、[Excel](https://tomtunguz.com/unbundling-of-excel/) 和[晶片設計產業](https://stratechery.com/2020/chips-and-geopolitics/)碰上的正是這種事。還沒那麼成熟、最近才剛起步的分拆浪潮，則有[有線電視](https://twitter.com/benedictevans/status/1271767978200182784)（拆成 Disney+ 和 HBO Go 這類個別的訂閱服務）、大學（拆成線上課程）、廣播（拆成 podcast）和報紙（雖然報紙早就被社群媒體打得七零八落，現在頂尖的記者還紛紛出走，乾脆自己開電子報）。從 [LinkedIn](https://a16z.com/2019/09/11/platforms-verticals-unbundling/) 到[銀行](https://www.cbinsights.com/research/disrupting-banking-fintech-startups/)，其他所有東西也都有被分拆的理由。這些全都是新創很有希望的領域。

除了紀律最嚴明的那些公司以外，沒有哪個事業是 100% 水平或 100% 垂直的。公司內部通常會有一場健康的辯論，討論該往哪個方向走，因為兩者都是正當的成長方式。但如果兩邊都要，可能透露出缺乏願景、無法接受取捨，並且會在資源分配、產品開發和業務／行銷上造成問題。

你也會聽到這個概念被套用到商業的其他面向——水平整合 vs 垂直整合、水平併購 vs 垂直併購，以及水平策略 vs 垂直策略。它們全都是沿著這兩條線的其中之一擴張事業的變形。

<a id="business-models"></a>

## 27.4 商業模式

下一個你該知道的面向是**商業模式**。簡單來說，它回答的是「誰付錢？」、「什麼東西會直接讓營收上升？」以及（大家問得還不夠多的）「公司非得把錢花在什麼上面？」

最常見、你應該要知道的幾種是*接案公司（Agency）、廣告、訂閱和交易市集（Marketplace）*。其他雇用軟體工程師的公司，大多也都帶有這幾種模式的某些成分。這裡的篇幅沒辦法讓我把它們講得夠透徹，但我至少會介紹一下，並盡量給你足夠的線索去學更多。

<a id="agencies"></a>

### 27.4.1 接案公司

**接案公司**模式是小團隊最常見的模式。我手上沒有數字，但我猜大部分的科技業工作也都來自這種模式。

- 在接案公司模式下，你有一個或多個客戶，而**你是按時間收費**。
- 如果你是一家更大的非科技公司裡的開發團隊，你基本上就是只有一個客戶的內部接案公司。
- 如果你是顧問或接案者，你就是一人接案公司。
- 開發的配置和付款條件有千百種小地方可以調整，但大體來說，開發工時越多，流進接案公司的錢也就越多。

理想上，你應該努力讓每個小時的產出最大化，但說得酸一點，糟糕的誘因制度可能會讓人只是一味多報工時。共通點是，你的收入並沒有完全跟客戶事業的成敗綁在一起，這在[委託代理問題（Principal-Agent Problem）](https://www.intelligenteconomist.com/principal-agent-problem/)裡，有時候是 feature，更多時候是 bug。儘管有這些缺陷，接案公司還是這麼普遍，因為要做的工作實在太多了，而且某些高技術門檻的工作需要專門的人才。

<a id="advertising"></a>

### 27.4.2 廣告

**廣告**（或稱媒體）模式是第二常見的。在這種模式下，你賺錢的方式是提高網站的流量或產品的使用量，然後把廣告版位賣給廣告主。

- 有時候廣告是*展示型廣告*（為[每千次曝光成本（Cost Per Mille）](https://en.wikipedia.org/wiki/Cost_per_mille)付費——也就是買耳朵和眼球——只求露個臉、建立品牌知名度）。
- 但現在大多數的廣告主比較喜歡*成效型*行銷——為可以直接衡量的使用者行為付費，例如[每次點擊成本（Cost per Click）](https://sproutsocial.com/glossary/cost-per-click/)。

大多數的社群網路和新聞／評論網站都是這樣運作的，不過另外還有[種類多到嚇人的行銷科技](https://chiefmartec.com/2019/04/marketing-technology-landscape-supergraphic-2019/)，在幫廣告買家找到最好的廣告版位。因為終端使用者一毛錢都不用付，而廣告主付錢買的是接觸使用者的管道，所以有個嘲諷的說法是「使用者就是產品」。不過這未必總是壞事——[Wirecutter](https://thewirecutter.com/) 和 [The Points Guy](https://thepointsguy.com/) 都是評價很好的高品質內容網站，它們靠[聯盟行銷（affiliate marketing）](https://neilpatel.com/what-is-affiliate-marketing/)賺錢，而聯盟行銷是成效型行銷的一種變形（成交才付費，而不是點擊就付費）。

社群媒體和數位媒體有一個重要的差別——數位媒體公司得雇用記者和編輯來產出吸引人的內容，社群媒體公司則是免費拿到**使用者產生的內容（User-Generated Content）**。

社群媒體是科技與社會之間一個獨特的交會點，我們在這裡拿自己的資訊和注意力，去換新聞和社會地位。帳面上你也許是做廣告生意的，但對人類來說，你提供的是 [Status as a Service](https://www.eugenewei.com/blog/2019/2/19/status-as-a-service)（地位即服務）。**大家真的會搶著把自己最好的內容免費送給你**。這聽起來是個誘人到不行的主張，而一開始也確實如此。你可以看看 [Reid Hoffman 替 LinkedIn 做的 B 輪募資簡報](https://www.reidhoffman.org/linkedin-pitch-to-greylock/)，體會一下它到底有多吸引人。但近幾年，經營社群媒體公司的隱藏「成本」浮現了，那就是對內容審核的需求。你一開始也許是個技術人，最後卻把所有時間都花在爭論 [47 U.S.C. § 230](https://en.wikipedia.org/wiki/Section_230_of_the_Communications_Decency_Act) 的細節，以及針對下架帳號（deplatforming）和不實資訊進行複雜的辯論。

至於數位媒體公司，包括 podcast 在內，趨勢是大家逐漸意識到廣告不是唯一的賺錢方式——你可以直接跟你的受眾收費！這就帶我們來到訂閱。

> 小提醒：現在大多數媒體公司的實際狀況，是傾向採用某種廣告（針對免費使用者）加訂閱（針對高度投入的使用者）的混合模式，所以這不是二選一的問題。

<a id="subscription"></a>

### 27.4.3 訂閱

再下一種常見的商業模式是**訂閱**：

- 如果你賣的是軟體的使用權，這叫做軟體即服務（Software as a Service，SaaS），它本身就自成一個投資類別。[IaaS/PaaS/SaaS](https://www.bmc.com/blogs/saas-vs-paas-vs-iaas-whats-the-difference-and-how-to-choose/) 這幾種模式的共同特徵，是把[固定成本轉換成變動成本](https://www.investopedia.com/ask/answers/032515/what-difference-between-variable-cost-and-fixed-cost-economics.asp)，這對客戶來說是立即可見的價值。
- 內容訂閱是另一個主要類別。這包括音訊（例如 Spotify）、影片（例如 Netflix）、新聞（例如 New York Times）、部落格（例如 Stratechery）、資料（例如 Crunchbase），或是專業團體／社群的會員資格（例如 NomadList）。這些全都需要軟體來支撐。

因為使用者是直接為軟體／內容／會員資格付費，而且隨時可以走人，所以誘因的一致性很清楚——用訂閱收入把產品做得更好，進而帶來更多訂閱，進而有錢把產品做得更好，如此循環下去。因為數位內容可以無限複製，這類事業的[毛利率](https://en.wikipedia.org/wiki/Gross_margin)很高，現金流也因此很高。要成長，這門生意就得擴大[它的行銷漏斗](https://openviewpartners.com/blog/the-ultimate-saas-funnel-guide/)、提高[轉換率](https://www.custify.com/7-ways-saas-companies-can-increase-conversion-rates)、壓住內容成本（例如跟內容創作者的營收分潤），並且降低[流失率（churn）](https://en.wikipedia.org/wiki/Churn_rate)。

大多數的訂閱事業都是吃到飽餐廳——付了訂閱費，就隨你吃。這有個先天的缺陷——有些人就是吃得比大多數人多很多。要支撐這些人成本很高，結果變成輕度使用者在補貼那些「濫用」平台的人（靠的是把平均用量拉低）。因此，所有訂閱事業到頭來都會開始[按人頭（per-seat）](https://en.wikipedia.org/wiki/Per-seat_license)收費，然後一路摸索到某種形式的用量計費（採用某種[價值指標（value metrics）](https://www.chargebee.com/blog/saas-pricing-and-value-metrics/)）。這件事做得太急，可能會產生反效果，反而懲罰到你最投入的使用者。

> 冷知識：一般公認是 Marc Benioff 發明了 SaaS，而諷刺的是，他[在 1999 年是用那場著名的「No Software」行銷活動把它介紹給世人的](https://retool.com/blog/salesforce-for-engineers/)。

<a id="marketplaces"></a>

### 27.4.4 交易市集

交易市集是最難打造的軟體事業，所以數量也比其他種類的事業少。不過，一旦站穩腳步，它們就會展現出讓人目瞪口呆的雙邊[網路效應](https://www.investopedia.com/terms/n/network-effect.asp)，因此非常值錢（Bill Gurley 形容交易市集是在「[憑空變出錢來](http://abovethecrowd.com/2019/02/27/money-out-of-nowhere-how-internet-marketplaces-unlock-economic-wealth/)」）。開發者每天都在使用交易市集，也在替交易市集工作，只是自己沒意識到——從 Airbnb 和 Uber 到 Cameo 和 Udemy 都是（更多例子請看[這份清單](https://a16z.com/2020/02/18/marketplace-100/)）。

交易市集撮合買家和賣家，就跟它們在線下的同類一樣。交易市集向雙方保證：

- [**流動性**](https://medium.com/point-nine-news/wtf-is-marketplace-liquidity-f2caca3802c0)（買家找得到想要的東西，賣家賣得掉手上的東西，而且雙方都能[比在其他任何地方更快](https://medium.com/@ai/an-important-marketplace-metric-search-to-fill-6f2b31aa1051)辦到）
- 以及**品質**（買家是不會跳票的好客戶，賣家則不能賣假貨或瑕疵品，否則就會被踢出平台）。

作為交換，它會向買家或賣家，或是兩邊都收一筆費用。因為這筆費用通常是成交金額的某個百分比，所以叫做[抽成比例（take rate）](https://www.fool.com/investing/2017/01/08/why-the-take-rate-is-so-important-in-e-commerce.aspx)，而交易市集會想要把抽成所依據的[商品交易總額（Gross Merchandise Volume）](https://en.wikipedia.org/wiki/Gross_merchandise_volume)做大。抽成比例會隨平台的力量而有極大的差異——[Gumroad 收 3.5%](https://gumroad.com/features/pricing)，而 [Apple 和 Google 的 app store 抽 30%](https://www.theregister.co.uk/2018/08/29/app_store_duopoly_30_per_cent/)。

這個模式聽起來很簡單，但其實有很多方法可以創造額外的營收。舉例來說，供應商常常要付認證費或上架費，或者反過來，平台也可能*付錢*請他們加入。另外大家也發現，交易市集自己的網站就是黃金廣告版位，而且客戶願意為更好的服務付費。所以，當你的交易市集沿著 [Hierarchy of Marketplaces](https://medium.com/@sarahtavel/the-hierarchy-of-marketplaces-introduction-and-level-1-983995aa218e)（交易市集的層級）往上爬，你可以在一個交易市集事業*裡面*，同時蓋出一[整個廣告事業](https://www.marketingdive.com/news/amazons-ad-sales-surge-41-to-record-48b/571467/)，*再加上*一[整個訂閱事業](https://en.wikipedia.org/wiki/Amazon_Prime)，Amazon 就是這麼做的。

**從某個角度來看，這是終結所有商業模式的商業模式，因為你現在基本上是在經營自己的經濟體。**

大多數平台最後都會加上交易市集，有時候叫做 App Store。冷知識：[Salesforce AppExchange 的點子是 Steve Jobs 給 Marc Benioff 的](https://retool.com/blog/salesforce-for-engineers/)，那是 2005 年的第一個「App Store」。

最後還有兩個你需要知道的重大優勢：

- 交易市集不持有庫存，因為把庫存帶到市場上的是供應商。這讓它們屬於[輕資產（asset light）](https://www.monkshill.com/views/2019/3/5/bits-vs-atoms-why-we-invest-in-asset-light-businesses)，也就是說只要很少的投資就能大幅擴張。Airbnb 提供的住宿間夜數比世界上任何一家連鎖飯店都多，卻沒有擁有任何一間飯店。Uber 和 Lyft 載送的乘客比任何一家計程車行都多，卻連一輛車都沒有。
- 夠大的交易市集會驅使賣家和買家都**為彼此最佳化**——買家想要高評分（尤其是重複購買*服務*的時候），賣家想要很棒的評價。平台上最細微的眉角——從圖片尺寸到提供的產品——都會被充分利用，好精準滿足這個交易市集的需求。這不只代表買家和賣家在免費替彼此最佳化，也讓別人要另起一個競爭的交易市集變得極度困難，因為大家已經投入了心血、累積了聲譽。換句話說，優秀的交易市集有正向的良性循環。

這些好處不是白白得來的——**交易市集很難打造**，原因有幾個：

- **假貨與糾紛**：交易市集提供了或隱含或明示的品質保證，這表示出事的時候，它們得有辦法處理。
  - 如果賣的是商品，你就得處理假貨、瑕疵品（lemon）和退貨的問題。這看起來可能不怎麼好玩，但 [Zappos](https://www.zappos.com/c/shipping-and-returns) 把優秀的退貨政策變成了競爭優勢。
  - 如果賣的是服務，你就得處理人替人工作時可能出的千百種差錯，而且你還不在現場，沒辦法查證到底發生了什麼事。Airbnb 不得不推出[百萬美元責任保險方案](https://techcrunch.com/2014/11/20/airbnb-rolls-out-million-dollar-liability-insurance-program-for-hosts/)來讓房東安心，Uber 則是用它的評分系統讓司機守規矩。

    維持交易市集品質的這門藝術，本身就是一整門學問。整個討論的底層，是那個根本的問題：如何**在陌生人之間建立信任**。想了解更多，最好的去處是 [Lenny Rachitsky 的研究。](https://www.lennyrachitsky.com/p/maintaining-quality-kickstarting)
- **跳過中間人**：每個夠強的供應商，遲早都會對付抽成這件事感到不爽。這裡牽涉到的不只是更多營收，還有跟客戶之間更直接、更長期的關係，不必受交易市集未來可能做出的不利改變所影響。以服務型交易市集來說，買賣雙方只要夠喜歡彼此，直接把關係帶到「線下」就好了。這表示買家和賣家的*流失*（也叫做*平台滲漏（platform leakage）*）對交易市集是個天大的問題，它必須提供有說服力的理由，讓雙方在找到彼此之後還願意留下來。有兩種會讓人自然留下來的理由，剛好是兩個極端：要嘛是不常發生、金額很大、聲譽很重要的交易（Airbnb），要嘛是頻繁、金額很小、你根本不在乎是誰來做的交易，呈現出某種[完全競爭](https://a16z.com/2015/02/24/managing-tensions-in-online-marketplaces/)（Uber）。
- **雞生蛋、蛋生雞的問題**（又稱「冷啟動」問題）：如果買家不夠多，供應商就沒有動力加入平台。如果供應商不夠多，買家連來都不會來。一個交易市集在它的生命週期裡，可能會在[受限於需求或受限於供給](https://www.lennyrachitsky.com/p/how-to-know-if-youre-supply-or-demand)之間來回切換好幾次。有多達 40% 的交易市集終其一生都受限於供給，這也是為什麼[擁有一整本增加交易市集供給的方法大全](https://andrewchen.co/grow-marketplace-supply/)會是個熱門話題。
- **政治風險**：成功的交易市集會把既有賣家提供的東西變成大宗商品，因而對許多既有賣家的生計造成很大的衝擊。因為權力的轉移非常劇烈，幾乎一定會出現政治上的反彈。如果對方的遊說成功，你的交易市集可能會被一紙立法給毀掉。

要繞過其中許多問題，有個方法是自己當供應商——這樣你就只需要成長市場的需求端。這有時候被稱為「單人模式（single player mode）」。如果你的「交易市集」在沒有任何網路效應的情況下就有價值，那它就有相當不錯的機會能吸引到夠多人，進而*得到*網路效應（這常被稱為「[為工具而來，為網路而留](https://cdixon.org/2015/01/31/come-for-the-tool-stay-for-the-network)」）。你可以把所有電商事業都看成「單邊交易市集」，不過這種模式比較時髦的說法是[直接面對消費者（Direct to Consumer）](https://www.cbinsights.com/research/direct-to-consumer-retail-strategies/)，或簡稱「D2C」。

<a id="gaming"></a>

### 27.4.5 遊戲

在審閱這一節的時候，[Julian Garamendy](https://twitter.com/JulianGWeb) 指出還有一種商業模式沒有被好好涵蓋到：遊戲。既然[遊戲是個巨大的大趨勢](https://www.matthewball.vc/all/7reasonsgaming)（我們會在[第 29 章](34-megatrends.md)更詳細地討論大趨勢），我覺得我非得稍微談一下不可。有些遊戲，像 World of Warcraft，是訂閱事業。另外一些，像 Zelda 和 Red Dead Redemption 這類主機和 PC 遊戲，則是一次性買斷，類似賣純虛擬商品的 D2C 電商。

但還有一大類遊戲，是由微交易和現金拍賣場所構成的——像 Fortnite、Candy Crush、Star Wars Battlefront 和 Diablo 3 這些遊戲。它們靠的是讓「鯨魚（whale）」玩家上癮，其實比較像賭場。它們也許不是人類做出來最有益的軟體，但它們賺的錢多到讓人不得不承認它們的存在。

<a id="platforms-and-aggregators"></a>

## 27.5 平台與聚合者

「**平台（Platform）**」這個詞我已經用了好幾次，卻沒有給過定義。這個詞被濫用得很嚴重，承載了太多意思，所以沒有更多脈絡的話，你永遠沒辦法確定它指的是什麼。不過，談到軟體這門生意，聽聽 [Chamath Palihapitiya 轉述 Bill Gates 的話](https://stratechery.com/2018/the-bill-gates-line/)絕對錯不了：

> 我當時負責 Facebook Platform。我們把它吹得好像是什麼屌到不行的大事。我還記得我們跟 Bill Gates 募資的時候，那是 3、4 個月之後——我們的募資紀錄大概是 500 萬美元、8,300 萬美元、5 億美元，然後是 150 億美元。Facebook Platform 推出幾個月後，那筆 150 億美元談成的時候（……）Gates 說了大概像這樣的話：「那根本是一派胡言。這不是平台。**所謂平台，是所有使用它的人所得到的經濟價值，超過了創造它的那家公司的價值。那才叫平台。**

他說得對。這條「Bill Gates 線（Bill Gates Line）」把平台定義為：它服務的生態系因它而存在，卻又比它本身大得多。而正因為平台是這麼巨大的經濟重心，我們有必要把它們跟一般、普普通通的交易市集區分開來（而我希望我已經講清楚了，交易市集本身就已經是很強大的經濟引擎）。

有史以來最重要的三個平台是 Windows、iOS 和 Android。[依 Ben Thompson 的說法](https://stratechery.com/2017/amazons-operating-system/)，這三個全都是作業系統，並不是巧合：

- **Windows 是桌機時代的 OS**：開發者做出在 Windows 上跑的應用程式，製造商做出跑 Windows 的硬體，這讓 Windows 對兩邊都更有吸引力。引用 Ben 的話：

  > 最後的結果是有史以來最完美的商業模式之一：被商品化的硬體廠商互相競爭，把 Windows 電腦做得更快、更便宜，同一時間，軟體開發者又讓這些 Windows 電腦變得更強大、更讓人離不開。
- **iOS 和 Android 是行動時代的 OS**：開發者替 iOS 和 Android 做 App，使用者則被訓練成什麼都透過 Google 和 Apple 的 Play Store 來找，這讓 iOS 和 Android 對兩邊都更有吸引力。

  > 註：Ben 原本把 Google Search 稱為平台，但隨著他的理論進一步發展，他[改變了想法](https://stratechery.com/2018/techs-two-philosophies/)。

Epic Games 的 Unreal Engine 作為遊戲界最主要的跨平台平台，獲得了前所未有的成功，因此也必須被視為同一個等級。跟所有和遊戲有關的事情一樣，更多細節請看 [Matthew Ball 那篇*史詩級*（epic）的 Epic Games 入門](https://www.matthewball.vc/all/epicgamesprimermaster)。

平台存在於比商業模式更高的層次——對 Windows 來說是授權，對 Google 來說則是廣告。然而平台的雙邊特性讓它看起來很像交易市集，而 Bill Gates 的定義似乎也可以跟 GMV 相提並論。

但平台玩的不是交易量的遊戲——它們的慣用手法（M.O.）是去看最關鍵的使用情境，然後把它們做成後續的產品。Windows 做出了 Office（Word、Excel、Outlook 等等），接著是 Windows Server。Google 做了 GSuite（Docs、Sheets、Gmail 等等），並且收購了 YouTube。

我提過「平台」這個詞的用法相當氾濫。Hugh Durkin [歸納出三個特徵](https://www.developerecosystem.com/posts/wtf-is-a--platform/)：

- **服務多種不同類型的消費者**
- **透過建立並營運一個交易市集，促成有效率的價值交換**
- **透過標準化的對內和對外 API，建立一套共用的共通標準**

到處搜尋一下，你還會找到更多定義。每個人都想加上自己的一套詮釋，而這主要只說明了一件事：當個平台是件很重要的事。

並不是所有平台都是經濟上的強權。如果市場不是[自然獨占](https://www.investopedia.com/terms/n/natural_monopoly.asp)，就可能會有很多競爭者，並且在價格上演變成殺到見骨的割喉戰。從出版業到半導體業，很多產業都發生過這種事。事實上，還常常出現一種現象：平台變成供應鏈裡附加價值*最低*的一環，相對的力量則流向創作者和通路商。Acer 的創辦人[施振榮（Stan Shih）](https://en.wikipedia.org/wiki/Stan_Shih)把這個現象稱為[微笑曲線（Smiling Curve）](https://en.wikipedia.org/wiki/Smiling_curve)，這個說法非常有名，而這個概念也被延伸套用到各種事物上，從[自駕車](https://stratechery.com/2017/intel-mobileye-and-smiling-curves/)到 [Taylor Swift](https://stratechery.com/2014/differentiation-value-creation-internet-age/)（也就是音樂產業）都有。

![微笑曲線：在產業鏈中，研發、品牌、設計、行銷、銷售和服務的附加價值高，位於中段的製造和配銷附加價值較低。](../images/file23.png)

*微笑曲線*

平台要過得好，就得不斷增加價值，或是達成無人能敵的網路效應。有些金融家靠著把一批平台[整併（roll up）](https://corporatefinanceinstitute.com/resources/knowledge/deals/roll-up-strategy/)起來以減少競爭，獲得了很大的成功。

跟平台形成對比的另一種經濟模式，叫做**聚合者（Aggregator）**。

<a id="aggregators"></a>

### 27.5.1 聚合者

聚合者是[聚合理論（Aggregation Theory）](https://stratechery.com/2015/aggregation-theory/)的主角，由 [Ben Thompson](https://stratechery.com/2017/defining-aggregators/) 所定義。

> 註：如果你覺得這裡怎麼莫名地一直圍繞著某一個人的理論打轉，那是因為 Ben 用這套理論形塑了整個科技圈的時代思潮，甚至到了在 Apple 的 keynote 上被引用的程度——所以我覺得*非得*把它介紹給你不可。

聚合者必須具備三個特徵：

- 跟使用者有直接的關係（付款、帳號、經常性的使用）
- 服務使用者的[邊際成本](https://en.wikipedia.org/wiki/Marginal_cost)為零
- **由需求驅動**、獲取成本*遞減*的多邊網路（也就是我們討論過的雙邊網路效應裡，非常特定的一種）

聚合者利用的是網際網路和數位經濟所促成的一種根本性的權力轉移。因為數位商品的邊際成本是零，創造利潤的能力已經從掌控稀缺資源通路的公司（供應商），轉移到掌控豐沛資源之**需求**的公司（聚合者）手上。

**只要你*聚合了使用者*，就是你說了算**。這表示優秀的使用者體驗至關重要，也解釋了過去十年為什麼會有這麼龐大的投資砸在網頁和行動用戶端上。（這也是「為什麼 React 開發者這麼搶手」的其中一個答案。）

聚合者的層級：

1. **供給採購（Supply Acquisition）**——它們跟使用者的關係很好，但供給是買來的，例如 **Netflix** 和 **Spotify**。內容成本是個要操心的問題。
2. **供給交易成本（Supply Transaction Costs）**——它們不買供給，但要付出一些邊際成本來讓供應商上線，例如 **Uber** 和 **Airbnb**。
3. **零供給成本（Zero Supply Costs）**——它們不買供給，也沒有任何取得供應商的成本，例如 **Amazon**。
4. **超級聚合者（Super-Aggregators）**——它們至少有*三*邊——使用者、供應商、廣告主，而且在這三邊的邊際成本都是零。例如 **Facebook**（加上 Instagram）、**Snapchat** 和 **Google**。

<a id="platforms-vs-aggregators"></a>

### 27.5.2 平台 vs 聚合者

把這兩種模式拿來對照，有助於搞清楚它們各自的位置。我就直接請你去看 [Ben 在他網站上寫的那篇文章](https://stratechery.com/2019/a-framework-for-regulating-competition-on-the-internet/)。

平台（例如 Windows）對它的供應商（例如 Windows 應用程式）能不能運作至關重要，聚合者（例如 Google）對它的供應商（例如網站）能不能運作則不是關鍵。

平台是促成使用者和第三方開發者之間的關係，聚合者則是介入使用者和第三方開發者之間的關係，當起中間人。

平台幫助人做事（也就是[心智的腳踏車（Bicycles for the mind）](https://youtu.be/4x8wTj-n33A)），聚合者則是替人做事。

想找更多資訊，你可以去讀 Ben Thompson 的一系列著作——要注意，他的定義在 2015 到 2019 年之間有所改變。讀其他作者的文章時也要注意，「平台」這個詞一般公認的用法，是把聚合者也包含在內的。

最後還有一點跟我們有關——平台和聚合者都讓供應商接觸客戶變得容易太多了，容易到讓人可以在它們之上創造出新型態的事業。Apple、Microsoft、YouTube、Amazon、Teachable 等等，全都造就了許多百萬富翁，而開發者不論是在它們之上做東西，還是替它們工作，都能過得很不錯。

<a id="other-strategic-perspectives"></a>

## 27.6 其他策略觀點

你大概也看得出來，要分析是什麼在驅動科技公司的興衰，確實可以變得非常細膩。雖然鎂光燈全都打在科技巨頭身上，但好的想法是碎形的，你可以把它們套用在比較小的情境裡——你的人脈網路、程式語言生態系，以及公司內部的政治。

我已經沒有篇幅了，但還是想再分享幾個有趣的動態，你可以自己去研究：

- **開源的資金來源**一直是個爭議點——[Open Core 模式](https://coss.media/open-core-definition-examples-tradeoffs/)越來越可行，對開發者生態系有益，這些公司同時也是很棒的雇主。然而，如果你的核心是開放的，任何人都可以在「代管你的核心」這件事上跟你競爭，這也就引發了[大規模重新授權（the Great Relicensing）](https://coss.media/open-source-creator-licensing-fundamentals/)。
- **搶地盤（Land Grab）vs 有機成長（Organic Growth）**：有些商業機會因為有贏家拿走大部分（Winner-Takes-Most）的網路效應，必須快速成長，所以應該去募創投的錢。另外一些則永遠只會是眾多玩家之一，所以要靠[自力更生（bootstrapped）](https://www.investopedia.com/terms/b/bootstrap.asp)來成長，就應該把獲利和[單位經濟（unit economics）](https://www.quora.com/What-are-unit-economics)當作核心重點。[Joel Spolsky 對這個概念有一篇很好的介紹](https://www.joelonsoftware.com/2000/05/12/strategy-letter-i-ben-and-jerrys-vs-amazon/)。
- **定言令式（Categorical Imperatives）**：我有個猜想：軟體有它內在的慾望，而這些慾望會透過客戶和產品經理那些躲不掉又毫無想像力的功能需求表現出來。如果你把手上正在做的 codebase 擬人化，把它當成一個活生生、會呼吸的東西，你就可以去想*它*「想要」什麼。這樣一來，你就能預測自己將來非做不可的功能有哪些。例子：
  - [每個協作 App 都想要 email](http://www.catb.org/jargon/html/Z/Zawinskis-Law.html)
  - 每個資料分析 App 都想要 Excel 的威力
  - 每個交易市集都想要變成雙邊
  - 每個社群 App 都想要聊天功能
  - 每個[使用者產生內容（User Generated Content）](https://en.wikipedia.org/wiki/User-generated_content)的 App 都想要 Snapchat 的 Stories 格式
  - [每個 B2B App 都想要 dashboard](https://www.saastr.com/want-go-upmarket-need-great-dashboard/)
  - 每個網站作者最後都想要一套 CMS
