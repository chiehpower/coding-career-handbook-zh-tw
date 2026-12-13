# 10 仿作開源應用程式

> 一直有人問我「我要怎麼升級？」我最喜歡的做法，是找一個看起來稍微超出我能力範圍的開源專案（……），然後試著把它做出來，只有在完全卡住的時候才去參考那個開源專案的原始碼。*- [Ryan Florence](https://mobile.twitter.com/ryanflorence/status/1119661699617787904)*

你早就知道應該要做專案來學東西，順便充實作品集。你讀過 Malcolm Gladwell，知道自己需要一萬小時的刻意練習。既然你才剛起步，我有個稍微有點爭議的建議給你：**「不要」做任何新東西。**

你的決策力是稀缺資源。每天一開始你的油箱是滿的，隨著一整天不斷做決定，油量會慢慢見底。我們都知道自己在深夜的深夜做出來的決定有多「好」。做一個新的 app 牽涉到上千個微小的決定——從這個 app 要做什麼、該長什麼樣子，到這之間的所有細節。現在就決定：你想練習的是做技術決策，還是做產品決策？

好，所以你要寫程式。你知道什麼事完全不需要做產品決策嗎？仿作。忍住想打造你那片獨一無二的小雪花的衝動（先忍一下）。喔，可是誰會去用又一個 Hacker News 的仿作呢？我有個消息要告訴你：反正本來也不會有人用你做的東西。你是在練習寫程式，不是在創業。還記得嗎？

先靠自己把仿作做出來，再去看原版的原始碼。這樣你就有「兩個」實作同一件事的範例，甚至還能練習一件大家通常要有好幾年經驗之後才會做的事：理解各種技術選擇的取捨！

你很幸運。你活在一個公司會把整個 app 開源的年代：

- [Spectrum](https://github.com/withspectrum/spectrum)
- [Codesandbox](https://github.com/CompuIves/codesandbox-client)
- [FreeCodeCamp](https://github.com/freeCodeCamp/freeCodeCamp/)
- [Ghost](https://github.com/TryGhost/Ghost)
- [DEV](https://github.com/thepracticaldev/dev.to)
- [GitLab](https://gitlab.com/gitlab-org/gitlab)
- [Fathom](https://github.com/usefathom/fathom)

如果這些 app 對你來說大～到沒辦法仿作（它們*確實*很龐大），那就去看看你的 mentor 們的 side project。舉例來說，給前端工程師：

- Ryan Florence 有 [Planner](https://planner.now.sh/)
- Kent C. Dodds 有 [TIL](https://til.netlify.com/)
- Christopher Chedeau 有 [Excalidraw](https://github.com/excalidraw/excalidraw)
- Daniel Vassallo 有 [Userbase](https://github.com/encrypted-dev/userbase)

做一個仿作，然後拿給他們看！你幾乎保證能得到免費的回饋。對象不一定要是名人。你甚至可以試著仿作別人的仿作：

- Smoen Sanders 的 [Instagram 仿作](https://github.com/Sandermoen/instaclone)
- Muzamil Sofi 的 [Twitter 仿作](https://github.com/muzam1l/tclone)
- [Trello](https://react-trello.app/) 仿作和 [JIRA](https://github.com/oldboyxx/jira_clone) 仿作
- [YouTube 仿作](https://www.reddit.com/r/reactjs/comments/hmu0dt/youtube_clone_pern_stack/)
- [復古 Windows UI](https://www.reddit.com/r/reactjs/search/?q=windows&restrict_sr=1) 非常受歡迎！

你甚至不一定要做 app，想要的話也可以自己動手仿作熱門的函式庫和框架。如果你需要幫忙，[Daniel Stefanovic 的 Build Your Own X](https://github.com/danistefanovic/build-your-own-x) repo 是這類教學的寶庫。

> 「在藝術／設計圈，這件事有個專門的說法，叫」[臨摹（copywork）](https://www.smashingmagazine.com/2017/02/improving-ui-design-skills-copywork/)「……複製現成的東西有很多好處：你不用去想互動該怎麼運作（照抄就好），可以一次專心學一件事，而且難度可以自己選。」- *[Dave Ceddia](https://www.reddit.com/r/reactjs/comments/gf2veh/react_trello_clone_httpsreacttrelloapp/)*

如果你已經選好要專攻的技術（[第 12 章](17-specialize-in-the-new.md)）：用你的技術去仿作 app，展示它好在哪裡，同時把它比較差的地方修好。這聽起來很平凡，但「替網路補洞」（Plugging Holes In The Internet）是一個可靠的策略，能讓你很快交到朋友，而且是交情很深的朋友。`react-router` 就是一群 React 的早期採用者做出來的，他們懷念 Ember 那套舊的 router，於是把 React 生態系裡的這個洞補了起來。他們的名聲也是這樣建立起來的。

**幫它設個時間限制。** 截止期限的效果好得驚人。而且，那些原版是由一整個團隊、比你有經驗得多的人做出來的，你的目標並不是做出像素級完美的複製品。你要的是給自己一段固定的時間，盡可能把有趣的功能做出來，然後就上線。這樣能保證你空得出手來做下一個仿作，然後再下一個。不同的專案讓你可以嘗試不同的函式庫和技術堆疊，摸索出自己喜歡哪些。另外，你還能練到軟體工程裡最難的技能之一：專案估時。因為你是在計時的情況下刻意練習做東西，你會替自己創造非常非常多機會，看看自己在固定的時間內能做到什麼程度。而且這些時間一點都沒有花在產品決策上！

**找出錯誤。** 你會很想把你的 mentor 捧上神壇，假設他們做的每件事都完美無瑕。但現實是，大多數人根本沒有仔細看過他們的作品，所以才看不到缺陷。[Allen Hemberger 和 Alinea 食譜書](https://twitter.com/kevinleeme/status/1284184707110809600)這個精彩的故事很有啟發性——你遲早會發現 mentor 的錯誤，把它們修好，而他們會開始把你當成同儕看待。要有信心在邊邊角角做實驗、處理你找到的缺陷，並且大方分享你的解法。

等你做得夠多、開始覺得無聊的時候，就是你盡情展現怪咖本色的時候了。你已經做過別人的 app，所以你掙得了做自己的 app 的資格。你知道每件事的成本，工具也用得夠熟練，足以把東西做出來。不過，你還是在公開學習！把你的經驗包裝成一場演講。開直播寫程式。把你的作戰計畫寫成部落格，然後在執行的過程中繼續寫。能夠 [**Work in Public**](https://chriscoyier.net/2012/09/23/working-in-public/)（公開工作）的開發者，比做不到的開發者搶手得多。

> 注意：關於如何開始與管理 side project，更多討論請見 **Side Project** 一章（[第 37 章](42-side-projects.md)）。
