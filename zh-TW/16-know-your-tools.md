# 11 了解你的工具

你在學習的過程中跳過了很多東西。這是因為針對開發者的行銷有*非常強*的誘因，要把事情弄得看起來很簡單。看，做 X 有多快！看，做 Y 只要這麼幾行程式碼！這招有效，你也因此受益，很快就有了生產力。

但沒過多久你就會碰上問題。你的「Hello World」一 deploy 就壞了（大多數教學都不講怎麼 deploy）。你的程式碼不安全（講安全性會讓 demo 變慢）。你不敢改設定檔，因為你光是*看*它一眼它就會炸掉。

這不是你的錯，但把這些缺口補起來是你做得到的事。教學文章或 bootcamp 讓你贏在起跑點，接下來你得自己跑完全程。

**差勁的工匠怪罪工具。優秀的工匠對自己的工具瞭若指掌。**

如果你是前端工程師：去學 Webpack。去學 Babel。去了解 CSSWG 和 TC39 在做什麼。乾脆把 Javascript 和 CSS 整個重學一遍。你知道 Chrome Devtools 可以拿來當 profiler 和 IDE 嗎？去學 bash。去學 git。去學 CI/CD。打開 `node_modules` 看看。沒錯，東西很多，而且沒有人什麼都懂。但請花點力氣，去學你手上工具的訣竅、技巧和失效模式。

同樣重要的是搞清楚哪些東西漏掉也沒關係。我有我自己的清單，要是公開出來會惹毛一大票人。不過，有些東西不管你最後走上哪一種職涯都會天天用到，另外有些東西看起來很重要，其實只是有了更好、沒有也行。把這兩者分清楚。科技是一座一英里高的紙牌屋，抽象層疊著抽象層。較低的抽象層，半衰期比較高的抽象層更長。Kyle Simpson 說，你應該**往下學一層，學到比你工作所在的抽象層再低一層的地方**。

<a id="avoid-fomo"></a>

## 11.1 避免 FOMO

你最愛的意見領袖說你該去看看 ReasonML，所以 Javascript 死了嗎？為什麼大家拚了命想幹掉 Redux？CSS-in-JS 真的就是惡魔本人嗎？Vue 的 Github 星星數超過 React 了，你該轉去寫 Vue 嗎？我不知道耶，*你的薪水是用 Github 星星發的嗎？*

把「你自己」的缺口補起來。**把技術書從頭到尾讀完。** 花不到 100 美元，加上專心的幾天，你就能把任何主題的世界級專業知識下載進腦袋。

專注在你自己和你雇主的需求上。科技業的機會多到你幾乎可以圈一塊自己的地盤，完全只在裡面活動，「而且」對其他東西一無所知，「而且」照樣過得很好！

別誤會：我非常喜歡玩後設賽局（meta-game）。你確實有可能犯下策略上的大錯，但要完全避免也是不可能的。別再試了。更好的做法是專注在「夠好」，求方向正確，而不是字字精確（[第 16 章](21-good-enough.md)）。**目標是準確，不是精確。** 盡力做對，但錯了也別擔心。

<a id="beyond-the-tool"></a>

## 11.2 工具之外

了解你的工具，不只是知道它們*是什麼*而已。當你的需求超出了工具在設計時對規模和速度所做的假設，工具就不再好用了。在這種情況下，了解這些工具背後的**設計模式**，並且有能力去找新工具或自己做一個，會非常有幫助。

另外還有*為什麼*和*誰*。我們現在身處的這些典範是誰創造的？今天是誰在維護？API 為什麼長這樣？它為什麼跟過去的版本不一樣？（如果你有冒險精神：這個工具的底層是*怎麼*運作的？）讓你的求知欲帶著你走，用那些沒有其他人願意費心去做的研究，補上你經驗的不足。

用 React 舉個走訪知識圖譜的例子：很多工作坊把「進階 React」描繪成使用一些比較少人知道的 hook，或是部署 Next.js 這類正式環境用的後設框架（metaframework）。但這漏掉了太多東西：

- [React 最初的原型](https://github.com/jordwalke/FaxJs)長什麼樣子？
- React 是怎麼在 Clojurescript 社群[第一次獲得外界的大量採用](https://futureofcoding.org/episodes/011)的？
- React [最初](https://github.com/reactjs/react-basic/pull/7)與[持續演進中](https://www.swyx.io/speaking/react-from-scratch/)的設計，背後的基本原則是什麼？
- 關於 React，有哪些普遍被接受的觀念其實[讓人後悔](https://twitter.com/dan_abramov/status/1064248583229243392)，或是[經常被誤解](https://twitter.com/dan_abramov/status/984102762865745920)？
- 有哪些 [API 試過但失敗了](https://cdb.reacttraining.com/react-call-return-what-and-why-7e7761f81843)，它們為什麼沒有成功？
- 你要怎麼[貢獻 React](https://www.swyx.io/speaking/contributing-to-react/)，又[會怎麼加入一個新功能](https://www.youtube.com/watch?v=aS41Y_eyNrU)？
- 使用 React 主要替代方案的人，怎麼評論 [React 的取捨](https://www.youtube.com/watch?v=ANtSWq-zI0s&vl=en)和[缺點](https://blog.jim-nielsen.com/2019/thoughts-on-rich-harris-talk/)？
- 如果你做得出[一個迷你版的 React 仿作](https://preactjs.com/)，而且你平常用 React 做的事它全都做得到，那 [React 還做了哪些](https://preactjs.com/guide/v10/differences-to-react)你不知道的事？

把 React 換成任何你正在學的技術都行。知道*如何*了解你的工具，是不會過時的本事。要能從第一性原理（[第 17 章](22-first-principles.md)）解釋它們！

跟其他學術研究比起來，再也找不到比這更容易研究的題材了：這些東西真的全都在網路上，而且用 git 做了版本控制，所有參與其中的人也都還活著，很容易聯絡得上。

而當你補上了某個缺口、在研究中發現了什麼很酷的東西，就把它寫下來。最好是公開地寫！
