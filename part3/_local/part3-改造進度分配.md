# Part 3 演練改造 — 進度分配與 subagent 派發規格

> 主 Agent 監督用的總進度文件。subagent 完成一頁即更新本檔「進度追蹤表」。
> 改造規格依 `_規範/proposal.md`（Model B 引導主線疊加）。
> 本檔位於 `_local/`，gitignore、不公開。建立日期：2026-05-19。

---

## 1. 範圍與目標

範圍：Part 3 共 6 頁（PRAC3-1 已於試點完成，不列入）。
目標：每頁置頂「45 分鐘照著做引導主線」，原內容轉「進階練習池」，降低學員上手門檻。

每頁改造後須滿足：
- `python3 docs/lint-page.py <檔>` Exit 0、0 BLOCKER、0 ERROR
- 口徑一致：Prompt／預期輸出／驗證卡的數字三處同步（PRAC3-1 的 Codex P2 教訓）
- 沿用該頁既有 CSS class 慣例，不新增組件
- answer key 命名 `*-answer.*`、`*-patterns.md`（已被 .gitignore 擋下，不公開）

---

## 2. 每頁 Gate 預判與模組類型

| 模組 | 頁面 | 類型 | Gate 預判 | 改造法 |
|------|------|------|-----------|--------|
| M1 | CH3-1 表格資料清理 | CH 講解頁 | 演練段為案例操作型 | CH 改造 + 完整 Model B（建小資料集）|
| M2 | PRAC3-2 客戶意見分類板 | PRAC 演練頁 | 案例操作型 ✅ | 完整 Model B（建意見資料集 + answer key）|
| M3 | CH3-2 從單次任務變成工作流 | CH 講解頁 | 概念型 | CH 改造 + 引導主線 lite |
| M4 | CH3-3 表單／自動化／Webhook | CH 講解頁 | 工具操作型 | CH 改造 + 引導主線 lite |
| M5 | PRAC3-3 表單→AI摘要→通知 | PRAC 演練頁 | 工具操作型（Make/n8n）| 引導主線 lite（聚焦「AI 摘要」可驗證段）|
| M6 | PRAC3-4 工作流文件化 | PRAC 演練頁 | 文件生成型 | 引導主線 lite |

> 預判僅供分批；subagent 仍須在模組第 1 步實跑 Gate 確認，與預判不符時回報主 Agent。

---

## 3. 標準模組工作流（subagent 每頁固定 5 步）

1. **診斷**：讀 `_規範/proposal.md` §1 §2.1 §3.3；讀目標頁；跑 Gate 與對標表，判定完整 Model B / lite。
2. **素材**（僅完整 Model B）：建資料集 + answer key，放 `courses/gen-ai-140h/assets/datasets/`。
   - 人工撰寫，正解須可回溯到素材、實際算過（proposal §8）。
   - 學員素材用一般檔名；answer key 用 `-answer` 後綴；pattern 正解用 `-patterns.md`。
3. **引導主線注入**：頁面置頂插入 5 段（場景設定→看示範→主版 Prompt→上機→結果驗證）。
   - 沿用該頁既有 class（先 grep 確認；inline-style 慣例的頁就照 inline）。
   - 原內容前加「PRACTICE POOL · 進階練習池」分隔，原結構不刪不改。
   - lite 頁：STEP 5 用「對照預期範例」檢查；完整 Model B：STEP 5 用對 answer key 的驗證卡。
4. **自檢**：跑 lint（Exit 0）；逐項核對 Prompt／預期輸出／驗證卡口徑一致。
5. **回報**：回主 Agent 一段摘要（改造法／素材檔名／pattern 正解／lint 結果／口徑檢查）。**不要自己改本檔進度表**——主 Agent 統一更新，避免並行寫衝突。

---

## 4. CH 講解頁改造方法（新定義 — 超出 proposal 現有規格，本次先用）

CH 是講解頁，但每頁都含「情境演練」段與一份 assignment。CH 改造法：

- 在 CH 頁**全部講解正文之前**置頂一條「照著做主線」，5 段同 PRAC。
- 主線案例取自**該章最核心、最具體的一個任務**（例：CH3-1 取「清理一份髒表」）。
- CH 原本的講解正文、情境演練、assignment **全部保留**，前加「進階練習池」分隔，框定為「主線跑完後的完整學習內容」。
- 判型同 PRAC：該章核心任務是案例操作型→完整 Model B；概念／工具型→lite。

> 此法待主 Agent 在 M1（CH3-1）驗收後確認可行，再套用到 M3／M4。

---

## 5. 批次計畫（一頁一模組、分批並行）

| 批次 | 模組（並行）| 用意 | 放行條件 |
|------|------------|------|---------|
| Batch 1 | M1 CH3-1、M2 PRAC3-2 | 試點批：同時驗證「CH 改造法」與「PRAC 完整 Model B」兩個樣本 | 兩頁 lint Exit 0 + 口徑過 + 主 Agent 抽查內容 |
| Batch 2 | M3 CH3-2、M4 CH3-3 | CH lite 兩頁（沿用 Batch 1 確認的 CH 改造法）| 同上 |
| Batch 3 | M5 PRAC3-3、M6 PRAC3-4 | PRAC lite 兩頁 | 同上 |

- 每批 2 頁並行派 subagent；**前一批主 Agent 驗收通過才派下一批**。
- Batch 1 是關卡：CH 改造法若被驗收推翻，先修正方法再進 Batch 2。

---

## 6. 主 Agent 監督協議

1. 派一批 → subagent 並行執行 → 各自更新進度表、回報摘要。
2. 主 Agent 逐頁驗收：(a) 重跑 `lint-page.py` 確認 Exit 0；(b) 抽讀引導主線，核口徑一致；(c) 完整 Model B 頁抽驗 answer key 正解。
3. 整批通過才派下一批；未過則退回該模組修正。
4. 6 頁全完成 → 主 Agent 發包 Codex `review-uncommitted` 整批審查。
5. commit／push 一律待使用者指示，不自動執行。

---

## 7. 進度追蹤表（subagent 完成即改狀態）

狀態：`待派` / `進行中` / `待驗收` / `已完成` / `退回修正`

| 模組 | 頁面 | 批次 | 狀態 | 改造法（subagent 實判）| 素材檔 | lint | 備註 |
|------|------|------|------|----------------------|--------|------|------|
| M1 | CH3-1 | 1 | 已完成 | CH改造+完整Model B | report-signups-64.csv | Exit 0 | 去重48=40確定+8待確認、加總76,800、場次19/13/8 — 主Agent獨立核算吻合 |
| M2 | PRAC3-2 | 1 | 已完成 | 完整Model B | customer-feedback-60.csv | Exit 0 | 主題53/情緒53/無效7 — 主Agent獨立核算吻合 |
| M3 | CH3-2 | 2 | 已完成 | CH改造+lite | （無，lite）| Exit 0 | 工作流文件案例、口徑一致 — 主Agent驗收 |
| M4 | CH3-3 | 2 | 已完成 | CH改造+lite | （無，lite）| Exit 0 | 主線聚焦「AI 摘要」段、5筆/3.4/2筆口徑一致；場景卡 callout 經主Agent改 inline 框 |
| M5 | PRAC3-3 | 3 | 已完成 | lite（工具型）| （無，lite）| Exit 0 | 主線聚焦「AI 摘要」段、6筆/3.3/2筆口徑一致 — 主Agent驗收 |
| M6 | PRAC3-4 | 3 | 已完成 | lite（文件型）| （無，lite）| Exit 0 | 六段式 SOP 案例、口徑一致；新增 copyGuidedPrompt() JS（複製鈕必要 plumbing）— 主Agent驗收 |

---

## 8. subagent 派發 prompt 範本

> 主 Agent 派每個模組時，用下列範本填入該模組資訊。

```
你是課程演練改造員。改造 gen-ai-140h 的單一頁面，依既定規格執行，不要擴張範圍。

【規格】先完整讀：
- /Users/paichenwei/Library/Mobile Documents/com~apple~CloudDocs/01-PROJECTS/課程專用網頁/_規範/proposal.md（§1 Gate、§2.1 對標、§3.3 Model B 引導主線）
- 進度檔：courses/gen-ai-140h/part3/_local/part3-改造進度分配.md（§3 標準工作流、§4 CH 改造法）
- 參考已完成樣本：part3/PRAC3-1.html、part2/PRAC2-2.html（完整 Model B）、part2/PRAC2-1.html（lite）

【你的目標頁】{頁面路徑}
【類型】{CH 講解頁 / PRAC 演練頁}
【預判】{完整 Model B / lite}

【你要做】依進度檔 §3 的標準 5 步：診斷 → 素材（若需）→ 引導主線注入 → lint 自檢 → 回報。
- 沿用該頁既有 CSS class 慣例，不新增組件。
- 完整 Model B 須建素材 + answer key；answer key 命名 -answer，正解須實際算過。
- 口徑一致：Prompt／預期輸出／驗證卡數字三處必須同步。
- 收尾跑 `python3 docs/lint-page.py <檔>`，須 Exit 0。
- 完成後回報主 Agent：改造法／素材檔名／pattern 正解／lint 結果／口徑自查結果。**不要自己改進度檔**（主 Agent 統一更新，避免並行寫衝突）。

【禁止】不 commit、不 push、不動目標頁以外的檔案、不改既有講解內容結構。
```

---

*主 Agent 起點：經使用者確認本分配後，建立 TodoWrite 任務（6 項）→ 派 Batch 1。*
