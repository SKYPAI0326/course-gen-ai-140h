#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CH3-1 引導主線演練素材生成器
產出 1 組「研習活動報名表」髒 CSV + answer key + patterns.md。
正解（answer key / patterns）由本腳本與髒資料「同源計算」，可重跑驗證。
依 proposal.md §5（素材技術規格）、§8（禁止揣測素材正解）。

輸出目錄：courses/gen-ai-140h/assets/datasets/
本腳本置於 part3/_local/（內部工具，不對學員）。

埋入 4 個 pattern：
  P1 重複報名：同一人同一場次重複登錄（明顯，建立信心）
  P2 金額格式不一：NT$/元/逗號/全形數字混雜，統一後可加總
  P3 場次標籤不一致：同一場次多種寫法，標準化後分 3 類計數
  P4 邏輯異常（待確認）：金額為負數或 0、明顯打錯——不可自動清除，獨立計數
"""
import csv, os, re, unicodedata

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "assets", "datasets"))
os.makedirs(OUT, exist_ok=True)

HEADER = ["報名編號", "姓名", "Email", "場次", "報名費", "報名日期"]

# 三個標準場次（正解口徑）
# A 場「AI 入門場」票價 1200；B 場「進階應用場」票價 2000；C 場「企業包班場」票價 3500
SESSION_STD = {"A": ("AI 入門場", 1200), "B": ("進階應用場", 2000), "C": ("企業包班場", 3500)}

# 同一場次的「髒寫法」變體（P3）
SESSION_VARIANTS = {
    "A": ["AI入門場", "AI 入門場", "入門場", "ai入門", "A場 入門", "AI 入門"],
    "B": ["進階應用場", "進階場", "進階應用", "B場 進階", "進階應用 場", "AI進階應用場"],
    "C": ["企業包班場", "包班場", "企業包班", "C場 企業包班", "企業 包班場", "企業包班 場"],
}

# 金額髒寫法產生器（P2）——回傳 (顯示字串, 真實數值)
def amt_variants(value, idx):
    forms = [
        lambda v: f"NT${v}",
        lambda v: f"{v}元",
        lambda v: f"{v:,}" if v >= 1000 else str(v),       # 千分位逗號
        lambda v: f"NT$ {v:,}",
        lambda v: f"{v} 元整",
        lambda v: f"＄{v}",                                 # 全形錢號
        lambda v: str(v),
    ]
    return forms[idx % len(forms)](value), value

def to_fullwidth_digits(s):
    table = {ord(c): ord(c) + 0xFEE0 for c in "0123456789"}
    return s.translate(table)

# ── 基礎名單（48 位「真實不同的報名者」）──────────────────────
PEOPLE = [
    ("王思涵", "szuhan.wang@gmail.com", "A"),
    ("李宗翰", "tsunghan.lee@yahoo.com.tw", "B"),
    ("陳玟伶", "wenling.chen@mail.com", "A"),
    ("林佳蓉", "chiajung.lin@hotmail.com", "C"),
    ("張育誠", "yucheng.chang@gmail.com", "B"),
    ("黃郁雯", "yuwen.huang@outlook.com", "A"),
    ("吳柏宇", "boyu.wu@company.com", "A"),
    ("劉雅琪", "yachi.liu@gmail.com", "B"),
    ("蔡承翰", "chenghan.tsai@biznet.tw", "C"),
    ("鄭詠晴", "yungching.cheng@gmail.com", "A"),
    ("謝孟修", "menghsiu.hsieh@corp.com.tw", "B"),
    ("楊心怡", "hsinyi.yang@mail.net", "A"),
    ("許博鈞", "pochun.hsu@gmail.com", "C"),
    ("周筱涵", "hsiaohan.chou@yahoo.com", "B"),
    ("賴宥廷", "youting.lai@company.com", "A"),
    ("葉芷晴", "chihching.yeh@gmail.com", "A"),
    ("邱柏勳", "poshun.chiu@webmail.tw", "B"),
    ("洪詩涵", "shihhan.hung@gmail.com", "C"),
    ("曾子萱", "tzuhsuan.tseng@mail.com", "A"),
    ("廖建良", "chienliang.liao@yahoo.com.tw", "B"),
    ("簡又綸", "youlun.chien@gmail.com", "A"),
    ("江采蓁", "tsaichen.chiang@hotmail.com", "C"),
    ("沈彥廷", "yenting.shen@company.com", "B"),
    ("彭子瑜", "tzuyu.peng@gmail.com", "A"),
    ("呂庭瑋", "tingwei.lu@outlook.com", "A"),
    ("蘇怡安", "yian.su@gmail.com", "B"),
    ("高郁婷", "yuting.kao@biznet.tw", "C"),
    ("盧建宏", "chienhung.lu@gmail.com", "A"),
    ("丁可昕", "kohsin.ting@mail.net", "B"),
    ("范家瑜", "chiayu.fan@gmail.com", "A"),
    ("石翊軒", "yihsuan.shih@yahoo.com", "C"),
    ("董昱伶", "yuling.tung@company.com", "A"),
    ("傅子軒", "tzuhsuan.fu@gmail.com", "B"),
    ("唐雅文", "yawen.tang@webmail.tw", "A"),
    ("孫立群", "lichun.sun@gmail.com", "C"),
    ("方品妍", "pinyen.fang@hotmail.com", "B"),
    ("游雯琪", "wenchi.yu@gmail.com", "A"),
    ("巫宗霖", "tsunglin.wu@mail.com", "A"),
    ("鍾佳臻", "chiachen.chung@gmail.com", "B"),
    ("施宥安", "youan.shih@yahoo.com.tw", "C"),
    ("莊雨潔", "yuchieh.chuang@gmail.com", "A"),
    ("駱承恩", "chengen.lo@company.com", "B"),
    ("古宛蓁", "wanchen.ku@gmail.com", "A"),
    ("白思妤", "szuyu.pai@outlook.com", "C"),
    ("田耀程", "yaocheng.tien@gmail.com", "B"),
    ("尤千慧", "chienhui.yu@biznet.tw", "A"),
    ("溫昕妤", "hsinyu.wen@gmail.com", "A"),
    ("葛立偉", "liwei.ko@mail.net", "B"),
]

assert len(PEOPLE) == 48, len(PEOPLE)

def dirty_name(name, mode):
    """姓名髒寫法：mode 0 乾淨 / 1 前後空白 / 2 中間全形空白"""
    if mode == 1:
        return f" {name} "
    if mode == 2:
        return name[0] + "　" + name[1:]
    return name

def dirty_email(email, mode):
    """Email 髒寫法：mode 0 乾淨 / 1 全大寫 / 2 首字大寫"""
    if mode == 1:
        return email.upper()
    if mode == 2:
        local, dom = email.split("@")
        return ".".join(w.capitalize() for w in local.split(".")) + "@" + dom
    return email

DATE_FORMS = ["2026-05-04", "2026/5/5", "5月6日", "2026.05.07", "05/08/2026", "2026-5-9"]

# ── 組裝資料列 ───────────────────────────────────────────────
rows = []           # 髒 CSV 的列（不含 header）
truth = []          # 每列正解：dict
rid = 100

# 計畫：48 位獨立報名者 = 48 列基礎
# + 重複報名（P1）：選 8 位，各再生 1 筆完全重複登錄 → +8 列 → 共 56
# + 邏輯異常（P4）：選 8 位（不與重複者重疊），把報名費改成負數/0/明顯錯 → 仍是 1 列
# 最終列數 = 48 + 8 = 56 ... 不足 50-70 友善規模下限可，但目標 ~60-65。
# 調整：重複報名改 12 位、其中 4 位重複 2 次 → +12+4 = +16 → 共 64 列。

DUP_INDICES = [2, 6, 11, 17, 23, 29, 34, 38, 41, 5, 14, 26]   # 12 位會重複報名
DUP_TWICE = [2, 11, 23, 34]                                    # 其中這 4 位重複 2 次（共出現 3 列）
ANOMALY_INDICES = [0, 9, 19, 30, 36, 44, 47, 12]               # 8 位的報名費異常（P4）

assert not (set(DUP_INDICES) & set(ANOMALY_INDICES)), "重複與異常名單不可重疊"

def make_row(person_idx, occurrence, force_amount=None):
    """為某位報名者產生一列。occurrence 0=首次 1/2=重複登錄。"""
    global rid
    rid += 1
    name, email, sess = PEOPLE[person_idx]
    std_label, std_price = SESSION_STD[sess]
    # 場次寫法：每次出現用不同變體（P3）
    variants = SESSION_VARIANTS[sess]
    sess_disp = variants[(person_idx + occurrence) % len(variants)]
    # 金額
    if force_amount is not None:
        amt_disp, amt_true = force_amount
    else:
        amt_disp, amt_true = amt_variants(std_price, person_idx + occurrence)
    # 姓名 / Email / 日期髒化
    name_disp = dirty_name(name, (person_idx + occurrence) % 3)
    email_disp = dirty_email(email, (person_idx + occurrence) % 3)
    date_disp = DATE_FORMS[(person_idx + occurrence) % len(DATE_FORMS)]
    row = [f"R{rid}", name_disp, email_disp, sess_disp, amt_disp, date_disp]
    rec = dict(rid=f"R{rid}", person_idx=person_idx, name=name, email=email,
               session=sess, std_label=std_label, std_price=std_price,
               amount_true=amt_true, occurrence=occurrence, force_amount=force_amount)
    return row, rec

# 1) 全部 48 位的首次報名
for i in range(48):
    fa = None
    if i in ANOMALY_INDICES:
        # 邏輯異常：負數 / 0 / 明顯錯
        anomaly_map = {
            0:  ("-1200", -1200),       # 負數
            9:  ("0", 0),               # 0 元
            19: ("NT$-2000", -2000),    # 負數含錢號
            30: ("12000", 12000),       # 明顯多打一個 0（B 場應 2000）
            36: ("元", None),           # 只有單位、無數字 → 無法解析
            44: ("-3500", -3500),       # 負數
            47: ("0元", 0),             # 0 元
            12: ("NT$ 35000", 35000),   # 明顯多打一個 0（C 場應 3500）
        }
        fa = anomaly_map[i]
    row, rec = make_row(i, 0, force_amount=fa)
    rows.append(row); truth.append(rec)

# 2) 重複報名（P1）
for i in DUP_INDICES:
    # 重複登錄沿用標準票價（重複者不在異常名單內，金額正常）
    row, rec = make_row(i, 1)
    rows.append(row); truth.append(rec)
for i in DUP_TWICE:
    row, rec = make_row(i, 2)
    rows.append(row); truth.append(rec)

TOTAL_ROWS = len(rows)
assert TOTAL_ROWS == 64, TOTAL_ROWS

# 打散順序（用固定種子重排，讓重複列不相鄰）——以 rid 末碼排序近似隨機但可重現
order = sorted(range(TOTAL_ROWS), key=lambda k: (int(rows[k][0][1:]) * 7919) % 9973)
rows = [rows[k] for k in order]
truth = [truth[k] for k in order]

# ── 寫髒 CSV（學員素材）─────────────────────────────────────
write_path = os.path.join(OUT, "report-signups-64.csv")
with open(write_path, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(HEADER)
    w.writerows(rows)

# ── 計算正解 ─────────────────────────────────────────────────
# P1 重複報名：依 (person_idx) 出現次數 > 1
from collections import Counter
occ_counter = Counter(r["person_idx"] for r in truth)
dup_people = {pi for pi, c in occ_counter.items() if c > 1}
# 重複「列」數 = 每位重複者超過 1 次的列
dup_extra_rows = sum(c - 1 for c in occ_counter.values() if c > 1)
unique_people = len(occ_counter)

# P4 邏輯異常（待確認）：amount_true 為 None、<=0、或明顯偏離標準票價
def is_anomaly(rec):
    a = rec["amount_true"]
    if a is None:           # 無法解析
        return True
    if a <= 0:              # 負數或 0
        return True
    if a != rec["std_price"]:   # 偏離該場次標準票價
        return True
    return False

anomaly_rows = [r for r in truth if is_anomaly(r)]
n_anomaly = len(anomaly_rows)

# P2 金額加總：只加總「金額正常」的列（排除待確認列），按列計（含重複列）
normal_rows = [r for r in truth if not is_anomaly(r)]
amount_sum_all_normal = sum(r["amount_true"] for r in normal_rows)

# 去重後：每位獨立報名者算 1 筆，報名費取該場次標準票價
# 去重後「確定」名單 = 獨立報名者中、其所有列皆非異常者
# 若某人有任一列異常 → 該人列入「待確認」，不計入確定加總
person_has_anomaly = {}
for r in truth:
    pi = r["person_idx"]
    person_has_anomaly[pi] = person_has_anomaly.get(pi, False) or is_anomaly(r)

confirmed_people = [pi for pi in occ_counter if not person_has_anomaly[pi]]
pending_people = [pi for pi in occ_counter if person_has_anomaly[pi]]
n_confirmed = len(confirmed_people)
n_pending = len(pending_people)

# 去重後確定名單的報名費加總（每人 1 筆標準票價）
def std_price_of(pi):
    sess = PEOPLE[pi][2]
    return SESSION_STD[sess][1]
confirmed_amount_sum = sum(std_price_of(pi) for pi in confirmed_people)

# P3 場次分類：去重後「確定」名單按 3 標準場次計數
session_count = Counter()
for pi in confirmed_people:
    session_count[PEOPLE[pi][2]] += 1

# ── 寫 answer key CSV ────────────────────────────────────────
ans_path = os.path.join(OUT, "report-signups-64-answer.csv")
with open(ans_path, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(HEADER + ["__標準場次", "__標準票價", "__真實金額", "__判定"])
    for row, rec in zip(rows, truth):
        if is_anomaly(rec):
            verdict = "待確認(金額異常)"
        elif occ_counter[rec["person_idx"]] > 1:
            verdict = "重複報名(同人)"
        else:
            verdict = "正常"
        w.writerow(row + [rec["std_label"], rec["std_price"],
                          "" if rec["amount_true"] is None else rec["amount_true"],
                          verdict])

# ── 寫 patterns.md ───────────────────────────────────────────
pat_path = os.path.join(OUT, "report-signups-64-patterns.md")
with open(pat_path, "w", encoding="utf-8") as f:
    f.write(f"""# report-signups-64.csv — 埋入 Pattern 與正解清單

> 由 `part3/_local/gen-ch3-1-dataset.py` 同源生成，正解皆實際算過、可重跑驗證。
> 供講師對照、course-validator 真跑驗收用。**不放進學員下載清單。**
> 依 proposal.md §5.2 / §5.3 / §8。

## 素材概況

- 檔名：`report-signups-64.csv`
- 規模：**{TOTAL_ROWS} 列**（不含標題行）
- 欄位：報名編號、姓名、Email、場次、報名費、報名日期
- 主題：研習活動報名表（含 A 入門場 / B 進階應用場 / C 企業包班場 三場次）
- 獨立報名者：**{unique_people} 位**（48 位設計 → 實際 {unique_people} 位出現）

## 埋入的 4 個 Pattern

### P1 · 重複報名（明顯，建立信心）
同一人因系統重複登錄出現多列。
- 重複的報名者：**{len(dup_people)} 位**
- 重複造成的多餘列數：**{dup_extra_rows} 列**（{len(DUP_TWICE)} 位各重複 2 次、{len(dup_people)-len(DUP_TWICE)} 位各重複 1 次）
- 去重後獨立報名者：**{unique_people} 位**
- 驗證口徑：去重後列數應為 {unique_people}（其中含待確認列）

### P2 · 報名費格式不一（需統一才能加總）
報名費混用 `NT$1200`、`1200元`、`1,200`、`NT$ 2,000`、`2000 元整`、`＄3500`（全形錢號）、純數字等 7 種寫法。
- 標準票價：A 場 1200 / B 場 2000 / C 場 3500
- **去重後「確定」名單的報名費加總：NT$ {confirmed_amount_sum:,}**
  （每位確定報名者算 1 筆標準票價；待確認列不計入）

### P3 · 場次標籤不一致（需追問才看得出，訓練驗證習慣）
同一場次混用多種寫法（例：A 場有「AI入門場 / AI 入門場 / 入門場 / ai入門 / A場 入門 / AI 入門」）。
標準化為 3 場次後，**去重後「確定」名單的場次分布**：
- AI 入門場（A）：**{session_count['A']} 位**
- 進階應用場（B）：**{session_count['B']} 位**
- 企業包班場（C）：**{session_count['C']} 位**
- 合計：{session_count['A']+session_count['B']+session_count['C']} 位（= 確定報名者 {n_confirmed} 位）

### P4 · 邏輯異常 → 待確認（不可自動清除，獨立計數）
報名費為負數、0、或明顯多打一個 0、或只有單位無數字。**這類列不可自動刪除或硬清成 0，必須標「待確認」交人工。**
- 待確認的報名者：**{n_pending} 位**
- 異常列明細：
""")
    for r in sorted(anomaly_rows, key=lambda x: x["rid"]):
        a = "(無法解析)" if r["amount_true"] is None else r["amount_true"]
        f.write(f"  - {r['rid']} {r['name']}（{r['std_label']}，標準票價 {r['std_price']}）→ 報名費填 `{a}`\n")
    f.write(f"""
## 正解總表（口徑 SSOT — Prompt / 預期輸出 / 驗證卡三處須一致）

| 項目 | 正解 |
|------|------|
| 原始總列數 | {TOTAL_ROWS} 列 |
| 去重後獨立報名者 | {unique_people} 位 |
| 其中「確定」報名者 | {n_confirmed} 位 |
| 其中「待確認」報名者（金額異常，獨立計） | {n_pending} 位 |
| 確定名單報名費加總 | NT$ {confirmed_amount_sum:,} |
| 確定名單場次分布 | 入門 {session_count['A']} / 進階 {session_count['B']} / 企業包班 {session_count['C']} 位 |

> 注意：去重後名單列數 = 確定 {n_confirmed} + 待確認 {n_pending} = {n_confirmed + n_pending} 列。
> 「待確認」列必須獨立計，不可混入確定計數，也不可計入報名費加總。
""")

print(f"[OK] 髒 CSV        : {write_path}  ({TOTAL_ROWS} 列)")
print(f"[OK] answer key    : {ans_path}")
print(f"[OK] patterns.md   : {pat_path}")
print("─" * 56)
print(f"原始總列數          : {TOTAL_ROWS}")
print(f"去重後獨立報名者    : {unique_people}")
print(f"  確定報名者        : {n_confirmed}")
print(f"  待確認報名者      : {n_pending}")
print(f"重複報名者 / 多餘列 : {len(dup_people)} 位 / {dup_extra_rows} 列")
print(f"確定名單報名費加總  : NT$ {confirmed_amount_sum:,}")
print(f"確定名單場次分布    : A 入門 {session_count['A']} / B 進階 {session_count['B']} / C 企業 {session_count['C']}")
