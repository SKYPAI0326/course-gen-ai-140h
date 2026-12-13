# Part 5 演練改造 — 進度分配與 subagent 派發規格

> 主 Agent 監督用的總進度文件。改造規格依 `_規範/proposal.md`（Model B 引導主線疊加）
> 與 Part 3／4 已驗證做法。本檔位於 `_local/`，gitignore、不公開。建立日期：2026-05-19。

---

## 1. 範圍與目標

範圍：Part 5「前端與部署實戰」全 16 頁（CH5-1~5-4、PRAC5-1~5-4 主課、PRAC5-5~5-12 自由演練庫）。
Part 5 是「寫前端／部署／Git」型，混合三種演練本質——每頁置頂「照著做引導主線」、原內容轉「進階練習池」。

每頁改造後須滿足：
- `python3 docs/lint-page.py <檔>` Exit 0、0 BLOCKER、0 ERROR
- 引導主線新增內容**不得造成新 WARN**（callout 超量、『您』字）
- 沿用該頁既有 CSS class 慣例，不新增組件；場景卡用 inline-style 框、不用 callout
- 口徑一致：主版指令／看成品／檢查表 三處描述一致
- **工具生成型 Prompt 一律只輸出 HTML、不可要求 AI 附尾段報告**（Part 4 Codex 教訓——報告會被存進 .html 污染工具）

---

## 2. 每頁 Gate 預判與改造法

| 模組 | 頁面 | 型態 | 改造法 |
|------|------|------|--------|
| P1 | CH5-1 看懂 HTML/CSS/JS | 概念型 | CH 改造 + **D 讀碼型 lite** |
| P2 | CH5-2 與 AI 協作改頁面 | 工具生成型 | CH 改造 + **A 工具生成型 lite** |
| P3 | CH5-3 Git 與版本保存 | 工具操作型 | CH 改造 + **C 部署／操作 walkthrough lite** |
| P4 | CH5-4 含後端的完整部署 | 部署型 | CH 改造 + **C walkthrough lite** |
| P5 | PRAC5-1 單頁工具 v2 改版 | 工具生成型 | **A 工具生成型 lite** |
| P6 | PRAC5-2 靜態頁部署 Vercel/Netlify | 部署型 | **C walkthrough lite** |
| P7 | PRAC5-3 個人作品展示首頁 | 工具生成型 | **A 工具生成型 lite** |
| P8 | PRAC5-4 含後端代理的完整部署 | 部署型 | **C walkthrough lite** |
| P9–P16 | PRAC5-5~5-12 自由演練庫（8 頁，每頁 0.5h）| 工具生成型 | **B 工具生成型 lite · 縮短版** |

---

## 3. 標準模組工作流（subagent 每頁固定 5 步）

1. **診斷**：讀 `_規範/proposal.md` §1 §3.3；讀目標頁；跑 Gate 確認型態與改造法。
2. **素材**：Part 5 全 lite，**不建 answer-key 資料集**。STEP 2／看成品段內嵌成品描述當對照基準。
3. **引導主線注入**：頁面置頂插入引導主線（A/B/C/D 見 §4）。沿用既有 class，原內容前加「PRACTICE POOL · 進階練習池」分隔，原結構不刪不改。
4. **自檢**：跑 lint（Exit 0、無新 WARN）；核對主版指令／看成品／檢查表三處口徑一致。
5. **回報**：回主 Agent 摘要（Gate 結論／改造法／引導主線案例／lint 每條 WARN 標既有或新增／口徑自查）。**不改本檔進度表**（主 Agent 統一更新）。

---

## 4. 四種改造法定義

**A · 工具生成型 lite**（CH5-2、PRAC5-1、PRAC5-3）— 同 Part 4 已驗證做法。
5 段：場景設定 → 看成品 → 主版工具生成 Prompt（完整可複製，「規格→請 AI 生成單檔 HTML」）→ 上機（貼進 AI→存 .html→開來測）→ 工具功能對照檢查表。**Prompt 只輸出 HTML、不附報告。** 約 45 分鐘。

**B · 工具生成型 lite · 縮短版**（PRAC5-5~5-12 八頁，每頁僅 0.5h）— 壓成精簡照著做，約 15–20 分鐘。
4 段：場景設定（1 短段，順帶點出成品長相）→ 主版工具生成 Prompt（完整可複製）→ 上機（3–4 步）→ 工具功能對照檢查表。**省略獨立的「看示範」段**。原 TOOL／HOW TO REPLICATE／CHALLENGE 保留為進階池。

**C · 部署／工具操作 walkthrough lite**（CH5-3 Git、CH5-4 部署、PRAC5-2、PRAC5-4）— 部署／Git 不是「生成」、引導主線＝照著做完成一次。
5 段：場景設定 → 看成品（成功長什麼樣——例：網址打得開、`git log` 有提交紀錄）→ **照著做步驟清單**（取代「主版 Prompt」——逐步 CLI／平台操作指令，每步寫死、可照打）→ 上機（實際做一次）→ 結果檢查表（部署／操作成功的徵兆）。lite、無 answer-key。

**D · 讀碼型 lite**（CH5-1）— CH5-1 是「看懂」HTML/CSS/JS，引導主線＝照著做讀懂一段碼。
5 段：場景設定（你拿到一段 AI 生的程式碼、看不懂）→ 看示範（一段小頁程式碼，三區塊已標註解）→ 主版 Prompt（完整可複製：「請把這段程式碼逐段拆解，標出哪幾行是 HTML／CSS／JavaScript、各自負責什麼、改其中一個值畫面會怎樣」）→ 上機（自己拿一段碼丟 AI 解釋、對照示範）→ 看懂檢查表（能不能說出三段各做什麼、預測改一個值的效果）。lite。

> CH 頁（P1–P4）一律依 Part 3 §4 CH 改造法：引導主線置頂於全部講解正文之前，原講解／演練保留為進階練習池。

---

## 5. 批次計畫（一頁一模組、分批並行）

| 批次 | 模組（並行）| 用意 | 放行條件 |
|------|------------|------|---------|
| Batch 1 | P1 CH5-1、P3 CH5-3、P9 PRAC5-5 | 試點批：驗證 3 個新改造法 D 讀碼型／C walkthrough／B 縮短版 | 三頁 lint Exit 0、無新 WARN、口徑過、主 Agent 抽查 |
| Batch 2 | P2 CH5-2、P4 CH5-4、P5 PRAC5-1 | A 工具生成 + C walkthrough + A | 同上 |
| Batch 3 | P6 PRAC5-2、P7 PRAC5-3、P8 PRAC5-4 | C + A + C | 同上 |
| Batch 4 | P10–P13 PRAC5-6/5-7/5-8/5-9 | 自由演練縮短版（內容輕，4 並行）| 同上 |
| Batch 5 | P14–P16 PRAC5-10/5-11/5-12 | 自由演練縮短版 | 同上 |

- 每批主 Agent 驗收通過才派下一批。Batch 1 是關卡：3 個新改造法在此確立，過了才套到後批。

---

## 6. 主 Agent 監督協議

1. 派一批 → subagent 並行 → 各自回報摘要。
2. 主 Agent 逐頁驗收：(a) 重跑 `lint-page.py` 確認 Exit 0、無 subagent 新增 WARN；(b) 抽讀引導主線、核口徑；(c) 工具生成型抽驗「Prompt 只輸出 HTML」、部署型抽驗步驟可照打。
3. 整批通過才派下一批；未過退回修正。
4. 16 頁全完成 → 主 Agent 發包 Codex `review-uncommitted` 整批審查；有問題修正後再覆審一輪。
5. commit／push 待使用者指示。

---

## 7. 進度追蹤表（主 Agent 統一更新）

狀態：`待派` / `進行中` / `待驗收` / `已完成` / `退回修正`

| 模組 | 頁面 | 批次 | 狀態 | 改造法 | lint | 備註 |
|------|------|------|------|--------|------|------|
| P1 | CH5-1 | 1 | 已完成 | D 讀碼型 | Exit 0 | 讀碼 walkthrough、口徑一致 — 主Agent驗收 |
| P2 | CH5-2 | 2 | 已完成 | A 工具生成 | Exit 0 | 個人連結頁生成、Prompt HTML-only、口徑一致 — 主Agent驗收 |
| P3 | CH5-3 | 1 | 已完成 | C walkthrough | Exit 0 | Git 步驟清單 walkthrough、口徑一致 — 主Agent驗收 |
| P4 | CH5-4 | 2 | 已完成 | C walkthrough | Exit 0 | 含後端部署 11 步 walkthrough、口徑一致 — 主Agent驗收 |
| P5 | PRAC5-1 | 2 | 已完成 | A 工具生成 | Exit 0 | 工具 v2 改版、v1 自包含、Prompt HTML-only — 主Agent驗收 |
| P6 | PRAC5-2 | 3 | 已完成 | C walkthrough | Exit 0 | 部署 Vercel 6 步 walkthrough、口徑一致 — 主Agent驗收 |
| P7 | PRAC5-3 | 3 | 已完成 | A 工具生成 | Exit 0 | 作品首頁生成、Prompt HTML-only、口徑一致 — 主Agent驗收 |
| P8 | PRAC5-4 | 3 | 已完成 | C walkthrough | Exit 0 | 含後端代理部署 walkthrough、口徑一致 — 主Agent驗收 |
| P9 | PRAC5-5 | 1 | 已完成 | B 縮短版 | Exit 0 | 縮短版 4 段約 17 分、Prompt HTML-only、口徑一致 — 主Agent驗收 |
| P10 | PRAC5-6 | 4 | 已完成 | B 縮短版 | Exit 0 | 面試對比表、口徑一致 — 主Agent驗收（socket 斷線後重派）|
| P11 | PRAC5-7 | 4 | 已完成 | B 縮短版 | Exit 0 | 發言抽籤器、口徑一致 — 主Agent驗收（重派）|
| P12 | PRAC5-8 | 4 | 已完成 | B 縮短版 | Exit 0 | Markdown 轉報表、口徑一致 — 主Agent驗收（重派）|
| P13 | PRAC5-9 | 4 | 已完成 | B 縮短版 | Exit 0 | 活動倒數壓力牆、口徑一致 — 主Agent驗收（重派）|
| P14 | PRAC5-10 | 5 | 已完成 | B 縮短版 | Exit 0 | 敏感詞過濾器、口徑一致 — 主Agent驗收 |
| P15 | PRAC5-11 | 5 | 已完成 | B 縮短版 | Exit 0 | 排班熱點圖、口徑一致 — 主Agent驗收 |
| P16 | PRAC5-12 | 5 | 已完成 | B 縮短版 | Exit 0 | Kanban 任務板、口徑一致 — 主Agent驗收 |

---

## 8. subagent 派發 prompt 範本

```
你是課程演練改造員。改造 gen-ai-140h 的單一頁面，依既定規格執行，不要擴張範圍。

【規格】先完整讀：
- ROOT/_規範/proposal.md（§1 Gate、§3.3 Model B 引導主線）
- ROOT/courses/gen-ai-140h/part5/_local/part5-改造進度分配.md（§3 工作流、§4 改造法 A/B/C/D）
- 已驗證樣本：A 工具生成型看 part4/CH4-1.html、part4/PRAC4-1.html；CH 改造法看 part3/CH3-1.html；lite 看 part3/CH3-3.html

【你的目標頁】{頁面路徑}　【類型】{CH / PRAC}　【改造法】{A / B / C / D}

【你要做】進度檔 §3 標準 5 步：診斷 → 素材（內嵌成品描述，不建 answer-key 檔）→ 引導主線注入（依 §4 對應改造法）→ lint 自檢 → 回報。
- 沿用既有 CSS class，不新增組件；場景卡用 inline-style 框、不用 callout。
- 引導主線新增內容不可造成新 WARN。
- 工具生成型 Prompt 只輸出 HTML、不可要求 AI 附尾段驗證報告。
- 主版指令／看成品／檢查表 三處口徑一致。
- 收尾跑 lint 須 Exit 0。完成回報主 Agent（不改進度檔）。

【禁止】不 commit、不 push、不動目標頁以外檔案、不改既有講解／演練內容結構。
ROOT = /Users/paichenwei/Library/Mobile Documents/com~apple~CloudDocs/01-PROJECTS/課程專用網頁
```

---

*主 Agent 起點：經使用者確認本分配後，派 Batch 1（P1 CH5-1、P3 CH5-3、P9 PRAC5-5）。*
