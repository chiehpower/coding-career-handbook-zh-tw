# 翻譯規範（繁體中文・台灣用語）

本專案把 Shawn "swyx" Wang 的 *The Coding Career Handbook* 逐章翻成繁體中文。
`en/` 是原文，`zh-TW/` 是譯文，兩邊檔名一一對應。所有譯者（人或 AI）都依這份規範翻譯。

## 1. 基本原則

- **完整翻譯，不增不減。** 不摘要、不省略段落、不自行加入原文沒有的內容或譯註。
- **語氣**：原書是口語、直接、帶點幽默的「學長姐經驗談」。譯文要像台灣工程師寫的部落格文章，自然通順，不要逐字硬翻，不要翻譯腔。
- 「you」一律譯「你」，不用「您」。
- 雙關、俚語、文化梗：翻出意思即可，必要時在括號保留原文。

## 2. 結構必須與原文完全一致

- 標題的數量、層級（`#`、`##`、`###`）、章節編號（如 `9.1`）都不變，只翻標題文字。
- `<a id="..."></a>` 這種錨點行**原封不動保留**，位置不變。
- 連結：只翻 `[ ]` 內的文字，`( )` 內的網址或檔名**一個字都不能改**。
- 圖片：路徑不變，`![ ]` 內的替代文字要翻。
- 清單、引用區塊（`>`）、粗體、斜體的結構照原文。
- 程式碼區塊與行內程式碼（反引號內）不翻。

## 3. 什麼保留英文

- 人名、公司名、產品名、技術名稱（React、Netlify、Kubernetes…）保留英文。
- **連結文字若是文章、書籍、演講、podcast 的標題，保留英文原標題**（方便讀者搜尋）；若只是一般語句，就翻成中文。
- 書名若有通行的台灣中譯本，可寫成「*Atomic Habits*（《原子習慣》）」；不確定就只留英文，不要自己編譯名。
- 台灣工程師平常就講英文的詞保留英文：side project、code review、pull request（PR）、bug、debug、commit、deploy、onboarding、mentor、meetup、hackathon、bootcamp、offer、startup 可寫「新創」。
- 作者自創或書中反覆出現的概念，**每章第一次出現時寫「中文（English）」**，之後用中文。

## 4. 排版與標點

- 使用全形標點：，。、；：？！（）。
- 引號用「」，引號內再引用用『』。書名用《》，文章名用〈〉（保留英文原標題時可不加）。
- 中文與英文、數字之間加一個半形空格：「在 2020 年用 React 寫了 3 個專案」。
- 破折號用「——」，刪節號用「……」。

## 5. 用語（務必用台灣說法）

| 用這個 | 不要用 |
|---|---|
| 軟體、硬體 | 软件、硬件 |
| 程式、程式碼、寫程式 | 程序、代碼、編程 |
| 資料、資料庫 | 數據（指 data 時）、數據庫 |
| 網路、網站 | 網絡、互聯網 |
| 使用者 | 用戶 |
| 專案 | 項目 |
| 資訊 | 信息 |
| 品質 | 質量 |
| 影片 | 視頻 |
| 部落格 | 博客 |
| 伺服器、用戶端 | 服務器、客戶端 |
| 預設 | 默認 |
| 支援 | 支持（指 support 功能時） |
| 透過 | 通過（指 via 時） |
| 演算法、最佳化 | 算法、優化 |
| 函式庫、框架 | 庫 |
| 除錯 | 調試 |
| 面試、履歷、薪資 | 簡歷、工資 |
| 行動裝置、手機 App | 移動設備 |
| 智慧 | 智能 |
| 雲端 | 雲計算 |

## 6. 詞彙表

| English | 譯法 |
|---|---|
| The Coding Career Handbook | 《The Coding Career Handbook》（首次可加「程式職涯手冊」） |
| coding career | 程式職涯 |
| developer / engineer | 開發者 / 工程師（原書兩者通用；職稱一律用「工程師」） |
| Code Newbie | 程式新手 |
| Junior Developer / Senior Developer | 初階工程師 / 資深工程師 |
| Individual Contributor (IC) | 個人貢獻者（IC） |
| Engineering Manager | 工程經理 |
| Product Manager | 產品經理 |
| Developer Relations (DevRel) | 開發者關係（DevRel） |
| Guides / Principles / Strategies / Tactics / Concepts | 指南 / 原則 / 策略 / 戰術 / 概念 |
| Learn in Public | 公開學習 |
| Learn in Private | 私下學習 |
| Open Source Your Knowledge | 把你的知識開源 |
| open source | 開源 |
| Pick Up What They Put Down | 接住別人拋出的東西 |
| First Principles | 第一性原理 |
| Good Enough | 夠好 |
| tech debt / technical debt | 技術債 |
| Profit Center / Cost Center | 利潤中心 / 成本中心 |
| career ladder | 職涯階梯 |
| Specialist / Generalist | 專才 / 通才 |
| megatrend | 大趨勢 |
| Lampshading | Lampshading（不譯；首次出現時依原文說明） |
| Friendcatcher | Friendcatcher（不譯） |
| Mise en Place | Mise en Place（首次加「備料」） |
| Big L Notation | Big L 表示法 |
| luck surface area | 運氣表面積 |
| mentor / mentorship | mentor / 指導關係（mentorship） |
| sponsor / sponsorship | 贊助人（sponsor）/ 提攜（sponsorship） |
| allyship | 盟友關係（allyship） |
| frontend / backend / full stack | 前端 / 後端 / 全端 |
| tweet / thread | 推文 / 串文 |
| negotiation | 談判 |
| impostor syndrome | 冒牌者症候群 |
| Chapter N（交叉引用） | 第 N 章 |
| Part I / II / III / IV | 第一部 / 第二部 / 第三部 / 第四部 |

## 7. 章節標題對照（交叉引用時務必使用這些譯名）

| 檔案 | 原標題 | 譯名 |
|---|---|---|
| 01 | The Coding Career Handbook | The Coding Career Handbook（程式職涯手冊） |
| 02 | Audiobook | 有聲書 |
| 03 | Foreword by Quincy Larson | 推薦序／Quincy Larson |
| 04 | Preface: Real Talk | 前言：說點真話 |
| 05 | Changelog | 更新紀錄 |
| 06 | Part I: Your Coding Career | 第一部：你的程式職涯 |
| 07 | Code Newbies | 程式新手 |
| 08 | The (First) Job Hunt | （第一次）求職 |
| 09 | Junior Developer | 初階工程師 |
| 10 | From Junior to Senior | 從初階到資深 |
| 11 | Senior Developer | 資深工程師 |
| 12 | Beyond your Coding Career | 程式職涯之後 |
| 13 | Part II: Principles | 第二部：原則 |
| 14 | Learn in Public | 公開學習 |
| 15 | Clone Open Source Apps | 仿作開源應用程式 |
| 16 | Know Your Tools | 了解你的工具 |
| 17 | Specialize in the New | 專攻新事物 |
| 18 | Open Source Your Knowledge | 把你的知識開源 |
| 19 | Spark Joy | 怦然心動 |
| 20 | The Platinum Rule | 白金法則 |
| 21 | Good Enough is Better than Best | 夠好勝過最好 |
| 22 | First Principles Thinking | 第一性原理思考 |
| 23 | Write, A Lot | 寫，大量地寫 |
| 24 | Pick Up What They Put Down | 接住別人拋出的東西 |
| 25 | Part III: Strategy | 第三部：策略 |
| 26 | Intro to Strategy | 策略入門 |
| 27 | Learning Gears | 學習的檔位 |
| 28 | Specialist or Generalist? | 專才還是通才？ |
| 29 | Betting on Technologies | 押注技術 |
| 30 | Profit Centers vs Cost Centers | 利潤中心 vs 成本中心 |
| 31 | Career Ladders | 職涯階梯 |
| 32 | The Business of Software | 軟體這門生意 |
| 33 | Strategic Awareness | 策略意識 |
| 34 | Megatrends | 大趨勢 |
| 35 | Part IV: Tactics | 第四部：戰術 |
| 36 | Negotiating | 談判 |
| 37 | Learning in Private | 私下學習 |
| 38 | Design for Developers in a Hurry | 給趕時間的開發者的設計指南 |
| 39 | Lampshading | Lampshading |
| 40 | Conference CFPs | 研討會投稿（CFP） |
| 41 | Mise en Place Writing | 備料式寫作（Mise en Place） |
| 42 | Side Projects | Side Project |
| 43 | Developer's Guide to Twitter | 開發者的 Twitter 指南 |
| 44 | Marketing Yourself (without Being a Celebrity) | 行銷自己（不必成為名人） |
| 45 | The Operating System of You | 你的作業系統 |
| 46 | Acknowledgements | 致謝 |
| 47 | Bonus Chapters: Concepts | 加碼章節：概念 |
| 48 | Big L Notation | Big L 表示法 |
| 49 | Friendcatchers | Friendcatcher |
| 50 | Luck Creation | 創造運氣 |
| 51 | Appendix A — Bibliography | 附錄 A — 參考書目 |

## 8. 完成後自我檢查

翻完每一章都要跑：

```bash
python3 scripts/check_translation.py 14-learn-in-public.md
```

它會比對原文與譯文的標題、錨點、連結網址、圖片、程式碼區塊數量，並抓出疑似漏翻的英文段落與簡體字。必須全部通過。
