# 33 給趕時間的開發者的設計指南

你不需要有設計師，也能讓自己的作品令人怦然心動。但這件事很重要——不管合不合理，大家就是比較會注意設計好看的 demo，而不是不好看的。這就是怦然心動（Sparking Joy）的概念——加上一些輕量的巧思，讓使用者開心！

> 「我不認為自己是設計師。我認為自己是個會設計的開發者……**我做設計，是為了讓大家對我的程式碼感興趣**。」*- [Sarah Drasner](https://frontendmasters.com/courses/design-for-developers/designer-vs-developer/)*

對後端工程師來說，這也許只是加分項，但只要你會碰到一點前端的工作，能展現出你不必靠正牌設計師指導，就能加上一點設計巧思，肯定是個優勢。

<a id="spark-joy-repo"></a>

## 33.1 Spark Joy Repo

下面提到的所有東西，**都有一份完整、持續維護、精選過的目錄**，放在專屬的 repo 裡：<https://github.com/sw-yx/spark-joy>。這一節主要是想讓你從高處綜覽有哪些元素可以加進來，而不是鉅細靡遺地列出每一項資源。如果你發現有什麼沒提到的，歡迎過來貢獻！

<a id="frameworks"></a>

## 33.2 框架

想讓設計立刻升級，最簡單的方法就是用現成的設計框架。這類框架很多，所以你應該挑出一份自己喜歡的框架短名單——也就是你用來怦然心動的「工具箱」。

你應該根據使用情境選用不同的框架。我把它們分成「重量級」、「直接套用」和 CSS reset。這裡列出一份短名單讓你參考：

- **重量級**（提供很多元件，學習曲線比較陡）：[Bootstrap](https://getbootstrap.com/)（很受歡迎，但被用到爛了）、[Foundation](https://get.foundation/sites/docs/)、[Blaze UI](https://www.blazeui.com/)、[PatternFly](https://www.patternfly.org/v4/documentation/)、[UIKit](https://getuikit.com/docs/introduction)、[Weightless](https://weightless.dev/elements/checkbox)。這些通常都有針對特定框架移植的版本，包括 [ReactStrap](https://reactstrap.github.io/) 和 [Material-UI](https://material-ui.com/)
- **直接套用的 CSS**（只有 CSS，「輕量」而且往往很「有趣」的框架）。
  - 正經的：[Spectre.css](https://picturepan2.github.io/spectre/getting-started/installation.html)、[PureCSS](https://purecss.io/)、[LitCSS](https://ajusa.github.io/lit/)、[ScreenCSS](https://screencss.com/)、[MVPCSS](https://andybrewer.github.io/mvp/)，還有更多收在 [Drop-in Minimal CSS 這個 repo](https://github.com/dohliam/dropin-minimal-css) 裡
  - 有趣的：[PaperCSS](https://www.getpapercss.com/)（像手寫字的 CSS）、[TerminalCSS](https://terminalcss.xyz/)、[NES.css](https://nostalgic-css.github.io/NES.css/)、[98.css](https://github.com/jdan/98.css)
- **Reset**（最輕量的一種，只是把 user agent 的預設樣式重設成至少不醜的樣子）：[Nanoreset](https://github.com/tiaanduplessis/nanoreset)、[Destyle](https://nicolas-cusan.github.io/destyle.css/)、[Andy Bell](https://hankchizljaw.com/wrote/a-modern-css-reset/)、[Normalize.css](http://necolas.github.io/normalize.css/)

如果你是在做 demo，有趣的那類框架真的很容易讓你輕鬆得分。手寫風格大受歡迎，也催生了[受 XKCD 啟發的圖表](https://timqian.com/chart.xkcd/)和[圖形](https://roughjs.com/)。看到這樣的 demo，誰不會嘴角上揚！

![手繪風格的使用者介面範例，展示了五種不規則的邊框處理、帶有語意色彩的按鈕、文字輸入欄位、一個核取方塊、下拉選單、多行文字區塊、單選按鈕，以及一個送出按鈕。](../images/file31.png)

*手繪風格的 UI 元件範例*

很多廠商，像是 [Creative Tim](https://creative-tim.com) 和 [Tailwind UI](https://tailwindui.com/components)，都有提供免費和付費的客製樣式元件，你也可以去看看。

<a id="layout"></a>

## 33.3 版面配置

如果你需要的控制權比框架給的還多，你就得學一些設計的基本功。

在這裡最能立竿見影的做法，就是**多留一點間距**——開發者普遍喜歡把資訊擠在一起，所以為了一般讀者的閱讀體驗，我們得把東西拉開一點，拉到比我們自己覺得舒服的程度還要開。另外也可以考慮把網站的垂直「節奏」標準化。舉例來說，你可以限制自己只用一小組 CSS 變數，分別是某個基準大小（比如 `1em` 或 `16px`）的 0.5 倍、0.75 倍、1 倍、2 倍和 3 倍。因為 [margin collapsing](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Box_Model/Mastering_margin_collapsing)（外距合併）可能很難管理，所以用[單一方向的 margin 宣告](https://csswizardry.com/2012/06/single-direction-margin-declarations/)來簡化你的規則集。

接下來，你應該熟悉那些能做出常見版面配置模式的簡單 CSS 咒語——[CSSLayout](https://csslayout.io/patterns) 和 [Every Layout](https://every-layout.dev/) 是你可以參考的權威資源。其中 [Holy Grail](https://csslayout.io/patterns/holy-grail)（聖杯）版面之所以叫這個名字，就是因為它在 App 和網站裡實在太常見了。

當你把所有圖片和元素都排好之後，想想你的設計裡形成了多少條「線」。你應該盡可能讓頁面上的元素彼此對齊。如果你設定 `box-sizing: border-box`，讓版面的尺寸把 padding 和 border 算進去，這件事會[好做很多](https://css-tricks.com/international-box-sizing-awareness-day/)。

如果想更深入了解對齊、對稱、定錨，以及其他能吸引目光的出色版面技巧，[可以看看 Sarah Drasner 的 Design for Developers 工作坊](https://github.com/sdras/design-for-developers/blob/master/slides-pdf/Des4Dev2.pdf)。

<a id="typography"></a>

## 33.4 字體排印

標準的建議是：要嘛用 [System Font Stack](https://css-tricks.com/snippets/css/system-font-stack/)（系統字型堆疊）——裝置內建的字型，因為不需要下載所以比較快——要嘛最多用兩種自訂字型——一種給標題，一種給內文。[Canva 的 Font Combinations 工具](https://www.canva.com/font-combinations/)和 [Google Fonts](https://fonts.google.com/) 可以幫你建議搭配組合。

選字型是個無底洞，本身就是一門學問——只要記得，大方向的目標是根據你想傳達的個性來挑：

- **優雅／經典**：襯線體，像是 [`Freight Text`](https://fonts.adobe.com/fonts/freight-text)
- **俏皮**：圓角的無襯線體，像是 [`Proxima Soft`](https://fonts.adobe.com/fonts/proxima-soft)，或是[手寫字型](https://www.urbanfonts.com/fonts/handwritten-fonts.htm)
- **樸素／安全**：中性的無襯線體，像是 [`Freight Sans`](https://fonts.adobe.com/fonts/freight-sans)

別忘了，你也可以讓字型變成響應式的，用 [`font-size: calc(1rem + 2px + ((100vw - 550px) / 250))`](https://twitter.com/Kikobeats/status/1093620157912616966) 這招就行。

<a id="color-palette"></a>

## 33.5 配色

有一組受限制的配色，可以幫你維持一致的品牌識別，也能注入個性。

挑一個主要的「強調色」或「重點色」來搭配你的個性：

- **藍色**：安全、熟悉
- **金色**：昂貴、精緻
- **粉紅色**：有趣、沒那麼嚴肅

你可以把那個顏色和灰色調在一起，用在次要內容上，再用更淺的灰色處理第三層的內容。

顏色不要用系統預設值，那些通常太刺眼了。一組藍色系配色的例子：

- 黑色：`#1d1d1d`
- 紫色：`#b066ff`
- 藍色：`#203447`
- 淺藍色：`#1f4662`
- 藍色 2：`#1C2F40`
- 黃色：`#ffc600`
- 粉紅色：`#EB4471`
- 白色：`#d7d7d7`

免費的選色工具有好幾十種，像是 [Adobe Color](https://color.adobe.com/create)、[Coolors](https://coolors.co/) 和 [FlatUI](https://flatuicolors.com/)，你可以用它們來決定自己的配色。

用顏色來怦然心動，有兩點要特別注意：

- 務必確認你的色彩對比[符合無障礙指引](https://webaim.org/resources/contrastchecker/)——一般來說，淺色背景配深色文字會比反過來更容易過關
- 每個顏色都用 CSS 變數，可以幫你輕鬆做出很多使用者都喜歡的 [Dark Mode](https://darkmodedesign.xyz/)（深色模式）。要事先規劃——與其在程式碼裡用 `--black` 或 `--blue` 這類變數，你應該用 `--text-color` 或 `--link-color` 這種「有語意」的名稱，這樣在深色模式下換掉顏色才比較說得通。

<a id="backgrounds"></a>

## 33.6 背景

有意思的背景可以為你的作品增添不少質感和啟發人心的氛圍。但要用得有節制——使用者該看的是前景，這時候放一個讓人分心的背景並沒有幫助！

漸層只需要幾行 CSS，所以效能很好。你可以用 [WebGradients](https://webgradients.com)、[UI Gradients](https://uigradients.com/#Petrichor) 和 [Gradient Animator](https://www.gradient-animator.com/) 這些免費工具產生不錯的背景漸層。

如果你想玩得再有趣一點，可以用[更多 CSS](https://leaverou.github.io/css3patterns/)、[可以拼貼鋪滿的圖示](http://www.heropatterns.com/)或是[低調的紋理](https://www.transparenttextures.com/)。

行銷頁面應該要抓住目光。你可以用 Bootstrap 的 Jumbotron 或 [Hero Generator](https://hero-generator.netlify.app/) 這類東西，搭配 [Unsplash](http://unsplash.com/) 或 [Pexels](https://pexels.com) 上的免費圖庫照片，立刻增加視覺上的吸引力。

<a id="icons-and-illustrations"></a>

## 33.7 圖示與插圖

在尺度比較小的這一端，有一套你用得順手、風格一致的圖示集，可以讓你用圖示來傳達意圖，而不必用文字。[FontAwesome](https://fontawesome.com/) 最有名，不過像 [Shape.so](http://shape.so/) 和 [Streamline Icons](https://streamlineicons.com/) 這些付費選項，以及像 [The Noun Project](https://thenounproject.com/) 和 [CSS.GG](https://css.gg/) 這些很棒的免費替代方案，在各種情境下都會派上用場。

在尺度比較大的這一端，你可以取用免費的插圖資源，放在行銷頁面和空狀態（empty state）上。[Undraw](https://undraw.co/)、[Humaaans](https://www.humaaans.com/) 和 [Ouch!](https://icons8.com/ouch/) 只是其中幾個例子，外面還有一大堆超棒的免費插圖可以用在你的 demo 上。[LottieFiles](https://lottiefiles.com/) 則提供*會動的*插圖。

如果要自己做圖，[Canva](https://www.canva.com/) 和 [Snappa](https://snappa.com/) 是市場上領先的免費工具，讓非設計師也能做基本的平面設計。

<a id="animations-and-video"></a>

## 33.8 動畫與影片

動畫如果想做得好，可能會非常費工——像 [Svgator](https://www.svgator.com/) 和 [Greensock](https://greensock.com/) 這種專門的工具，得專門花時間研究才做得出客製動畫。

如果你沒有時間，可以直接拿現成的動畫來用，從載入中的轉圈圈（[CSSFX](https://cssfx.netlify.com/) 和 [SpinKit](https://tobiasahlin.com/spinkit/)）到按鈕（[Animista](http://animista.net) 和 [Animate.css](https://animate.style/)）都有。一般來說，你要做的是**為狀態的改變加上動畫**，這樣才能把使用者的視線順順地引導到下一個狀態。

如果你需要影片形式的更強火力，[Animoto](https://animoto.com/)、[Biteable](https://biteable.com/) 和 [Powtoon](https://powtoon.com) 這些影片製作工具可以幫上忙。

<a id="easter-eggs"></a>

## 33.9 彩蛋

你還可以用出乎意料的方式獎勵使用者，帶來更多驚喜：

- [Josh W. Comeau 的 useSound](https://joshwcomeau.com/react/announcing-use-sound-react-hook/) 可以幫你做出聽得見的 App
- [React-Rewards](https://github.com/thedevelobear/react-rewards) 可以幫你加上獎勵成功的微互動
- 以 Canvas 為基礎的互動式視覺化，2D 可以用 [Processing](http://processingjs.org/) 或 [D3](https://d3js.org/)，3D 可以用 [Three.js](https://threejs.org/)（[`react-three-fiber`](https://github.com/react-spring/react-three-fiber) 裡有很棒的 React demo）
- [Konami Code](https://github.com/snaptortoise/konami-js) 是很受歡迎的彩蛋——[GenieJS](https://github.com/kentcdodds/genie) 則是更通用的按鍵綁定函式庫
- 用 [Clippy.js](https://www.smore.com/clippy-js) 幫你的網站加一個小小的虛擬助理

整體來說，**懷舊**這個類別是很適合用來怦然心動的沃土。仿作舊版 [Windows](https://winmine-exe.now.sh/) 和 [iPod](https://www.reddit.com/r/reactjs/comments/ek181n/i_built_an_ipod_classic_using_react_hooks_styled/) 的作品，經常在 Reddit 上衝到很前面。

<a id="learning-design"></a>

## 33.10 學設計

把「真的去學設計」這件事能拖就拖之後，你終於可以一頭栽進外面那一大堆很棒的「給開發者的設計」資源了。下面是你應該去看看的經典、超級知名的資源：

- [7 Practical Tips for Cheating at Design](https://medium.com/refactoring-ui/7-practical-tips-for-cheating-at-design-40c736799886)，作者是 Adam Wathan 和 Steve Schoger（他們也寫了書籍版的 [Refactoring UI](http://refactoringui.com/)）
- [7 Rules for Creating Gorgeous UI](https://medium.com/@erikdkennedy/7-rules-for-creating-gorgeous-ui-part-1-559d4e805cda)，作者是 Erik Kennedy（他也開了 [Learn UI Design](https://learnui.design/) 這門課）
- [Design for Developers Frontend Masters Workshop](https://frontendmasters.com/courses/design-for-developers/)，講師是 Sarah Drasner（[repo 在這裡](https://github.com/sdras/design-for-developers)）
- [Degreeless Design](https://www.degreeless.design/#basics)，作者是 [Tregg Frank](https://twitter.com/treggify)

要磨練功力，沒有什麼比得上實際練習：追蹤 [Dribbble](https://dribbble.com/)、[CollectUI](https://collectui.com/) 和 [Codrops](https://tympanus.net/codrops/2019/06/04/inspirational-websites-roundup-5/) 這些熱門的設計靈感網站，照著練。

祝你好運，也別忘了去看看 [`spark-joy` 這個 repo](https://github.com/sw-yx/spark-joy)，裡面還有更多資源！
