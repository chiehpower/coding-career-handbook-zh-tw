# 32 私下學習

大家知道我，多半是因為我那套[公開學習（Learning in Public）](http://swyx.io/LIP)的建議。你很容易就會以為，我覺得什麼事都該公開做，不然你的人生就是「過錯了」。

但當然不是，**我並不認為所有事情都該公開**。我甚至不認為每個人都該公開學習，這點我在每一場[演講](https://www.swyx.io/speaking/learn-in-public-nyc)和每一集 [podcast](https://www.swyx.io/speaking/freecodecamp-podcast) 裡都費了很大的力氣解釋。

「公開學習」比較貼近現實的說法是「*多*公開學習一點」，我的意思是，絕大多數人的預設值是 0% 公開，而大部分人只要比 0% 再公開一點點，就會有所收穫。實際上，這只代表從 0% 變成大概 1%、5% 或 30% 公開。大多數時候，你還是在私下學習（Learn in Private）。

所以，下面是我對於怎麼把私下學習做好的一些想法。

<a id="improving-what-you-consume"></a>

## 32.1 提升你吸收的內容

**人比內容重要**：追蹤人，而不是追蹤內容來源。當你碰到一個有品質的部落格、podcast 或演講，留意一下背後的那個人，然後去追他還做了哪些事。現在的內容很多都是透過聚合平台在流通，像是 Reddit 或 Hacker News，或是某個業界部落格、podcast、研討會。就算策展的人再用心，品質還是可能參差不齊。標題和讚數也可能為了 SEO 被動過手腳。但是**一個有品質的人，很可能一輩子都有品質**。你早就知道，你是你花時間相處的那 X 個人的平均值——那就好好挑選這些人吧。[RSS feed 在這裡很有幫助。](https://twitter.com/chriscoyier/status/1214606808125341696#m)

這個做法的進階版是[**順著關係圖追下去（Following the Graph）**](https://twitter.com/swyx/status/1216519772210388992)——不只追蹤人，還去追蹤*他們*追蹤的人（這是鑽進他們腦袋裡最好的方法）。往*回*追溯他們的工作經歷，往*前*追蹤他們新開的工作方向。大部分的東西都只出自一小群原動者之手，而且（照定義來說）他們通常不難找。

**把好書從頭讀到尾**：書一旦出版就是永久的，所以作者會花很多時間把書裡的細節敲定。他們也會花很多時間，抱著某個教學目標去*安排*內容的結構和相對比重。如果你碰到一本大家強力推薦的書（或只是一本開頭寫得不錯的書），就好好對待它，從頭讀到尾。你可能會讀到很爛的章節或段落，但是不硬著頭皮讀完，你不會知道。尤其要留意結尾，因為大家常常讀不到最後，但是**很多作者都把「好料」放在最後面**（*咳咳！*）。這些通常是他們不想塞在前言裡礙事的「不重要的細節」。如果你在自己做的事情上屬於中階程度，這一點特別適用。想想看：初學者需要教學文，因為那是通往成功最短的路；專家只需要東摸西摸、跟上最新動態；但是中階的人需要脈絡，以及把細節講清楚的解釋。

**讀那些至今仍然適用的舊東西**：Lindy 效應（Lindy Effect，在[第 12 章](17-specialize-in-the-new.md)討論過）也適用在你讀的東西上。

- 我們現在讀的東西，有太多是今天才產生、明天就不再重要的。當然，我們應該多少花點力氣掌握新聞，甚至是業界八卦，但除非我們的工作真的得靠掌握每一個轉折才做得下去，否則不該在這上面花太多時間。
- 衡量閱讀品質的一個方法，是看我們在讀完 1 年、2 年、5 年、甚至 10 年之後，是不是還在引用它們。這樣我們花在閱讀上的力氣就能隨時間產生複利，而不是馬上就過時。
- 事情發生的當下，我們很不會預測什麼才重要。就我們所知，判斷一樣東西重不重要最好的方法，就是去看哪些東西很舊卻依然適用，也就是 Lindy 效應！
- 所以這裡的解法是建立一座 **Lindy 圖書館（Lindy Library）**——一個收藏經得起時間考驗的內容的別館（例如超過 3 年、而且仍然非常適用的內容）。比起不停地滑社群媒體的動態，回頭重訪這座圖書館（或是別人的圖書館），你花的時間會有更高的報酬。

> 題外話：這本書本身就是一座 Lindy 圖書館——而且已經好幾次幫上它的作者的忙了。

**讀原始碼**：大家常把開源運動當成「我可以免費用的程式碼」，卻忘了它的前提還包括「你可以依自己的需求自由 fork 的程式碼」。但我們實在被寵壞了，甚至忘了它也是「你可以拿來讀、向大師學習的程式碼」。就像 Ryan Florence 說過的，升級最好的方法就是[「去讀你在用的東西的原始碼。」](https://twitter.com/ryanflorence/status/1281052845836431361)這很簡單，但不容易。Paul Irish 早期的成名作之一就是 [10 Things I Learned from the jQuery Source](https://paulirish.com/2010/10-things-i-learned-from-the-jquery-source/)（後面還接著[另外 11 件事](https://www.youtube.com/watch?v=ARnp9Y8xgR4)）——沒錯，這是一場公開的演講，但它完全可以是私下的學習。我就是為了這個原因，才在 /r/reactjs 上整理了那份[開源 React 專案點子清單](https://www.reddit.com/r/reactjs/?f=flair_name%3A%22Project%20Ideas%22)。

**訂閱 repo 和 issue**：就像[語言背後有一套後設語言](https://www.youtube.com/watch?v=_0T5OSSzxms)，程式碼背後也有後設程式碼（metacode）——協作者在 Github 的 repo 和 issue 上的討論與嘗試，全都攤在陽光下。如果說讀原始碼是在讀「凍結在某個時間點的程式碼」，那麼訂閱 repo 和 issue 就是在讀「動起來的程式碼」。既然開發者的工作就是讓程式碼動起來，那麼看別人怎麼做、從中學習，是個很棒的主意。

<a id="getting-more-out-of-what-you-consume"></a>

## 32.2 從你吸收的內容裡得到更多

如果你從來沒有認真想過自己是怎麼學習的，你可能會把學習和硬塞一大堆資訊劃上等號。這樣是撐不久的。光是吸收得更快，並不會讓你記住更多——如果你不記得自己學了什麼，那跟沒學也差不多！

所以學習的問題就變成了兩個：**有效率地整理知識**，以及拿你學到的東西去**應用、動手做、創作和幫助別人**。

**要有目標**：比起東學一點、西學一點，把力氣分散掉，你把更多心力放在學一件事情上，會走得更遠。你還會得到一項超能力：只要某件事目前跟目標無關，你就有*忽略*它的許可——如果之後目標變了，你隨時可以再回來。

我確實相信系統比目標更重要。你正在讀的這整本書，就是一套系統的雛形。但是系統可以靠目標來聚焦。有時候你可以把一套系統塞進一個目標裡——[Ultralearning](https://www.scotthyoung.com/blog/ultralearning/) 這種超高強度、沉浸式的學習方式，最近似乎有點紅起來。[Joe Previte](https://twitter.com/jsjoeio) 是這樣總結的：「*設一個目標，比方說用 31 天來實驗一項新技術。去試試看。看看你有什麼想法。把你學到的寫下來。*」注意，我不是說你*隨時*都得有個目標。有時候沒有方向的學習很好玩，還會帶來意外的收穫。

**做筆記**：一個[三段論](https://en.wikipedia.org/wiki/List_of_valid_argument_forms)：

- 如果你想不起來，那學什麼都沒有意義——或者應該說，你能想起來的越多，你*真正*學到的就越多。
- 你在任何時候能想起來的東西，都有一個自然的上限。
- 所以，要學到比你大腦裝得下的還多，你就必須做筆記。

這件事現在正以 [Building a Second Brain](https://praxis.fortelabs.co/5-steps-to-build-a-second-brain-7eddbae5af95/) 的名號流行著，不過「個人知識管理」是知識工作者的關鍵生活習慣，這應該一點也不讓人意外。這不是一時的風潮。專業人士為了變強，一直以來都在學這件事。

我偏好數位筆記，因為搜尋是一種超能力。但是搜尋取代不了**整理**，整理最簡單的形式是一套標籤系統，而最好的形式，則是針對這個主題的一套「最小生成分類法（minimum spanning taxonomy）」。

有時候，最好的筆記是圖。畫地圖、畫示意圖、畫理想化的圖表。

存了同樣多的內容，有條理的頭腦永遠會贏過沒條理的頭腦。

**間隔重複**：另一個戰術就是直接想辦法增加你能想起來的量。[Michael Nielsen 出名的地方，就是對長期記憶的容量做出很誇張的宣稱](http://augmentingcognition.com/ltm.html)，不過基本原理是站得住腳的：用間隔重複（spaced repetition）來學習。[Anki](https://apps.ankiweb.net/) 是這個領域的龍頭。老實說，我自己不太做這件事。某種程度上，養成每天鑽研同一個主題的習慣，並且確實留下可以搜尋的筆記，本來就會把你帶往間隔重複。不過當然，我在這方面永遠可以做得更好，因為我常常得在訪談和工作坊裡當場把東西想起來。

**刻意練習**：[Gladwell 讓一萬小時法則廣為人知](https://en.wikipedia.org/wiki/Outliers_(book))這件事，已經有很多人討論過了，但有一點沒有爭議：在自己能力的邊緣練習，你成長得最多。如果你花了一萬個小時待在舒適圈裡，結果一點都沒有進步，那也別太驚訝。你練習的時候必須刻意去推自己的極限，不然你的極限永遠不會動。這樣講夠清楚了吧？

我倒是想特別提兩個方法，可以幫你精準找出自己能力的極限在哪裡：

- **接住別人拋出的東西（Pick Up What They Put Down）**：我說過這是「公開學習的終極密技」（[第 19 章](24-pick-up-what-they-put-down.md)），但你當然也可以私下做。只要是那位還不知情的 mentor 說好的東西、說還沒有人做的東西，通通去跟進，或者乾脆直接把他們的作品重做一遍。而這就帶到了……
- **Ben Franklin 方法**：我以前就讀過這個，不過最近是 [Mike White](https://twitter.com/myquite/status/1215340113468755968#m) 提醒了我。「Ben Franklin」方法是一套[拆解再重建（Dissect and Reconstruct）](https://observer.com/2016/12/the-benjamin-franklin-method-how-to-actually-be-a-better-writer/)流程的簡稱，用來訓練自己察覺你的產出和你的輸入之間的品質差異。這就是為什麼你覺得自己的作品很爛——你的品味已經遠遠跑在你的能力前面了。Ira Glass 把這個叫做 [The Gap](https://jamesclear.com/ira-glass-failure)（落差）。Ben Franklin 方法就是一個用來補上這段落差的回饋循環。把 Ben Franklin 方法套用到程式碼上，就會得出**仿作開源應用程式**這條原則（[第 10 章](15-open-source-apps.md)）。你可能也聽過[**費曼技巧（the Feynman technique）**](https://fs.blog/2012/04/feynman-technique/)，它很類似，不過比較以自己為中心，而不是著重在重現別人的技巧。

<a id="go-meta"></a>

## 32.3 往後設層次走

**主動勝過被動**：主動學習（Active Learning）是**拉式**（Pull-based）的——你試著做某件事，發現缺口，然後去找你需要的東西來把事情完成。大部分的學習一開始都是被動的（Reactive）——你看到新東西，就去學它。這是**推式**（Push-based）的。問題在於，內容產業已經往另一頭擺得太太太過頭了，用排山倒海的內容把你淹沒。而且，被動學習服務的不是你的目標——而是別人的目標。學習有一部分就是在學該學什麼，意外的收穫也是很美好的事，但是**以防萬一**（Just-In-Case）式的學習，長期來看並沒有生產力。恰當的學習組合裡，**即時**（Just-in-Time）的主動學習所占的比例，會比你自然而然會做的、或覺得舒服的還要多。

我承認這件事我做得一點都不好，如果有什麼點子能讓主動學習更像一種習慣，我很樂意聽聽。

**比較與對照多種觀點**：我發現，沒辦法客觀地在腦中同時容納互相競爭的想法的開發者，多到嚇人。他們只會一遍又一遍又一遍地講自己的觀點，然後攻擊對手最弱的論點。這對我來說是無法接受的。七個習慣裡的第五個是 [Seek First to Understand, then To Be Understood](https://www.franklincovey.com/the-7-habits/habit-5.html)（知彼解己）。如果你能把所有主要陣營*最強*的論點整理出來，而且整理得連*他們自己*都同意，你會更有成效。這是一種不帶批判、以「各家學派」來看事情的學習模式，我希望有更多人採用。

額外的好處是，一旦你能把這件事做好，面對**不同意**你的人，你也會變得更有說服力。因為你花了時間去理解他們。這有時候被稱為 [Steel-manning](https://lifehacker.com/utilize-the-steel-man-tactic-to-argue-more-effectivel-1632402742)（鋼鐵人論證）（[Andrew Chen 有更多說明](https://twitter.com/andrewchen/status/1190721336252829696)），相對於 [Straw-manning](https://en.wikipedia.org/wiki/Straw_man)（稻草人論證）。

**分清楚遊戲和後設遊戲**：學習大多聚焦在怎麼把你正在玩的那場遊戲（Game）玩得更好，不管那是什麼遊戲。但是最頂尖的玩家看得出來，*遊戲規則*在遊戲進行的同時就在改變。如果他們夠聰明，或是夠有熱情，他們還會一邊玩，一邊積極參與*改變遊戲規則*。如果你不想一直在「打上一場戰爭」，不想好不容易爬到巔峰，卻發現遊戲已經變了，你就必須同時留意遊戲正在怎麼變。這往往會以這種形式出現：你發現外面有一場更大的遊戲，比你曾經以為是全世界的那一場還要大。

<a id="further-references"></a>

## 32.4 延伸參考

- Sarah Drasner：[Learning to Learn](https://css-tricks.com/learning-to-learn/)
- The Ladybug Podcast：[Learning to Learn](https://ladybug.dev/learning-to-learn)
- Cory House：[Programming Your Brain: The Art of Learning in Three Steps](https://www.bitnative.com/2013/12/14/programming-your-brain-the-art-of-learning-in-three-steps/)
- Lindy 圖書館的例子：
  - [Leadership Library for Engineers](https://leadership-library.dev/The-Leadership-Library-for-Engineers-c3a6bf9482a74fffa5b8c0e85ea5014a)
  - [Essays on Programming I think about a lot](https://www.benkuhn.net/progessays/)
  - Chris Coyier 的 [Timeless Web Dev Articles](https://css-tricks.com/timeless-web-dev-articles/)
