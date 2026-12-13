# Codex 第二意見請求：gen-ai-140h 演練改造 — 素材完整性審核

## 背景

課程 `gen-ai-140h`（生成式AI職訓實務應用班）做了一輪「演練改造」：在 Part 2/3/4/5 的
CH／PRAC 頁面置頂加入「45 分鐘照著做引導主線」，原內容轉「進階練習池」。
案例操作型演練（跑 AI 對資料）會配一份可下載的資料集 + 講師對照 answer key；
工具生成型演練（用 AI 生工具）不配 answer-key 資料集。

請你做的事：審核「素材（資料集）有沒有缺少」，並對下面我已查出的狀況給第二意見。

## 我已查出的事實（確定性檢查，非推測）

### A. 頁面 → 資料集連結對應（共 7 條 href，全部指向存在的檔案、無斷鏈）

| 頁面 | 連結的資料集 | 檔案存在 |
|------|------------|---------|
| PRAC2-1 | mgmt-meeting-0508.txt | ✓ |
| PRAC2-2 | weekly-sync-meeting.txt | ✓ |
| PRAC2-3 | proposal-brief-ai-tool.txt | ✓ |
| PRAC2-4 | marketing-worklog-5day.txt | ✓ |
| PRAC3-1 | crm-customers-66.csv | ✓ |
| PRAC3-2 | customer-feedback-60.csv | ✓ |
| CH3-1 | report-signups-64.csv | ✓ |

Part 4、Part 5 全頁為「工具生成型 lite」，依改造規格不配資料集 —— 0 條連結，符合預期。

### B. `assets/datasets/` 目錄 git 已追蹤的學員檔（9 個 .csv/.txt）

7 個被連結（上表），外加 2 個 **未被任何 HTML 頁面引用** 的孤兒檔：
- `store-sales-60.csv`（60 列資料）
- `survey-feedback-59.csv`（59 列資料）

這兩檔與其 answer key（`-answer.csv`，已被 .gitignore 擋住不公開）由 PRAC3-1 試點的
資料生成器 `gen-prac3-1-datasets.py` 產出。但 PRAC3-1 的引導主線最後只用了
`crm-customers-66.csv`。

### C. PRAC3-1 進階練習池的「情境 B／C」狀況

PRAC3-1 進階練習池有「情境 A 客戶名單去重／情境 B 銷售紀錄格式統一／情境 C 問卷開放題清理」。
這三段是改造前的原始內容，用 inline「節選樣本」呈現，文案寫「實際 300 筆／180 筆／150 筆」，
**沒有下載連結**。其中：
- 情境 B（銷售）主題對應 `store-sales-60.csv`，但文案寫「180 筆」≠ 檔案 60 列
- 情境 C（問卷）主題對應 `survey-feedback-59.csv`，但文案寫「150 筆」≠ 檔案 59 列

亦即：生成器產出的 store-sales / survey-feedback 兩份素材，原意像是要接進情境 B／C，
但實際從未接上，情境 B／C 仍是舊的 inline 樣本 + 虛構筆數。

## 請你回答

1. 就「素材有沒有缺少」這題：我的結論是「無缺少、無斷鏈，但有 2 個孤兒資料集」。你同意嗎？有沒有我漏查的角度（例如 og 圖、字型、JS asset、其他課程引用）？
2. 這 2 個孤兒資料集（已 commit、在公開 GH Pages 上、但無頁面引用）該怎麼處理？
   - 選項①：刪除孤兒檔（視為生成器過量產出）
   - 選項②：把情境 B／C 正式接上這兩份素材（需同步修正「180/150 筆」口徑為 60/59、補下載連結、情境內容對齊 answer key）
   - 你建議哪個？理由？
3. 補充背景（不需深審）：剛對 12 個 PRAC5 頁補了一段 sectionDots 章節導航 JS，逐字取自 repo 既有標準實作 part3/CH3-1.html。此項尚未 commit。

請給簡潔判斷，不需要客套。
