# 生成式 AI 職訓實務應用班（140h） — 獨立課程倉指引

> **唯一真相源（SSOT）聲明**：本倉庫 `SKYPAI0326/course-gen-ai-140h` 為 `gen-ai-140h` 課程的唯一開發與發布來源。
> **嚴禁回改舊單體倉 `SKYPAI0326/courses` 內的 `courses/gen-ai-140h/`**（舊倉僅保留靜態轉址空殼）。

- **線上發布網址**：https://skypai0326.github.io/course-gen-ai-140h/
- **課程大綱**：`_outlines/`
- **單元教案**：`_lessons/gen-ai-140h/`

---

# 生成式AI職訓實務應用班 — 專案規範

---

## 專案定位

弄一下工作室出品的 140 小時任務導向生成式 AI 課程網頁，純 HTML/CSS/JS，無框架依賴。
設計風格與規範對齊同目錄下其他課程（無印良品風，背景 #f5f3ee，禁止漸層）。

- **課程根目錄**：`courses/gen-ai-140h/`（已整合至課程專用網頁系統）
- **課程入口**：`courses/gen-ai-140h/index.html`
- **進度追蹤**：`_進度/140h-進度追蹤.md`
- **課程大綱**：`_outlines/gen-ai-140h.md`
- **v2 架構**：`_規範/140h-樣本化課程架構.md`

---

## 接續工作

使用者說「繼續 140h 課程」時，先讀 `courses/gen-ai-140h/index.html` 確認目前解鎖狀態。

---

## 檔案結構

```
gen ai/
├── index.html          ← 課程總目錄（含所有 Part 導覽）
├── part1/              ← Part 1：解鎖 AI 工作模式（4 CH + 4 PRAC）
├── part2/              ← Part 2：建立文字與知識產能（4 CH + 4 PRAC）
├── part3/              ← Part 3：把資料變成流程（3 CH + 4 PRAC）
├── part4/              ← Part 4：零代碼工具工坊（3 CH + 4 PRAC）
├── part5/              ← Part 5：前端與部署實戰（6 CH + 4 PRAC + 4 主題演練 + 8 自由演練）
│                          ⚠ 目前放的是 12 個「自由演練」工具頁，尚未對應 index.html
├── part6/              ← Part 6：AI 應用開發進階（6 CH + 5 PRAC）
└── part7/              ← Part 7：專題衝刺與成果發表（4 CH + 5 PRAC）【待建】
```

**檔案命名規則：**
- 章節頁：`CH章-節.html`（如 CH3-4.html）
- 實例演練：`PRAC章-號.html`（如 PRAC3-4.html）

---

## 課程單元總覽（60 單元 · 140h）

| Part | 主題 | 單元數 | 時數 |
|------|------|--------|------|
| 1 | 解鎖 AI 工作模式 | 4 CH + 4 PRAC | 20h |
| 2 | 建立文字與知識產能 | 4 CH + 4 PRAC | 20h |
| 3 | 把資料變成流程 | 3 CH + 4 PRAC | 18h |
| 4 | 零代碼工具工坊 | 3 CH + 4 PRAC | 20h |
| 5 | 前端與部署實戰 | 6 CH + 4 PRAC + 4 主題演練 + 8 自由演練 | 20h + 加碼 5h |
| 6 | AI 應用開發進階 | 6 CH + 5 PRAC | 22h |
| 7 | 專題衝刺與成果發表 | 4 CH + 5 PRAC | 20h |

---

## 新增頁面標準流程

每次建立一個新的 CH 或 PRAC 頁面：

1. 讀 `140h-樣本化課程架構.md` 取得該單元的學習目標與內容要點
2. 參考同 Part 已有的 HTML 確認配色、版型、字型一致
3. 建立 HTML 檔案
4. 更新 `gen ai/index.html`：將對應卡片從 `locked href="#"` 改為 `href="partX/CHXX.html"`，並將 `status-lock` 改為 `status-available`，`建置中` 改為 `可學習`
5. 更新 `進度追蹤.md`

---

## 設計規範（對齊其他課程網頁）

- 背景：`#f5f3ee`（米白）
- 卡片/內容區：`#ffffff`
- 邊框：`#d8d4cb`
- 文字主色：`#2c2c2c`
- 輔助文字：`#8a8278`
- 禁止漸層、禁止 box-shadow 過重、圓角 6px
- 標題字型：Shippori Mincho 700
- 內文字型：Noto Sans TC

**Part 標識色：**
- Part 1：陶土橘 `#b5703a`（--c-a1）
- Part 2：芥末黃 `#c9963a`（--c-a2）
- Part 3：鼠尾草綠 `#5a7a5a`（--c-a3）
- Part 4：霧藍 `#6b7fa3`（--c-a4）
- Part 5：用 band-1 至 band-4 交替（同 index.html 現有做法）
- Part 6 & 7：待定

---

## 行為規則

- 建頁面前必讀同 Part 的現有 HTML，確認格式
- 只做使用者要求的範圍，不要順便修改其他檔案
- 每完成一個檔案立刻更新 `進度追蹤.md`，不要等全部做完才更新
- 不確定內容架構時，先讀 `140h-樣本化課程架構.md` 對應段落，不要自行發明

## 內部教案與規劃文件位址（2026-12-14 公私分離）
- 本課程講師教案（`_lessons/`）與內部品質關卡／規劃文件已於 `2026-12-14` 依公私分離原則遷入私有倉庫：
  - https://github.com/SKYPAI0326/private-course-lessons/tree/main/course-gen-ai-140h
- 公開倉僅保留學員講義頁面、公開資源與 `_outlines/` 大綱。
