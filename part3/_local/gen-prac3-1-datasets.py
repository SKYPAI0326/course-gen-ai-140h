#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PRAC3-1 演練素材生成器
產出 CRM 客戶名單去重資料集 + answer key + patterns.md。
正解（answer key / patterns）由本腳本與髒資料「同源計算」，可重跑驗證。
依 proposal.md §5（素材技術規格）、§8（禁止揣測素材正解）。

輸出目錄：courses/gen-ai-140h/assets/datasets/
本腳本置於 part3/_local/（內部工具，不對學員）。

註：原版另產 store-sales-60 / survey-feedback-59 兩組資料，因 PRAC3-1
引導主線未採用，已於 2026-05-19（commit a9131c3）連同生成程式一併移除。
"""
import csv, os

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "assets", "datasets"))
os.makedirs(OUT, exist_ok=True)


def write_csv(name, header, rows):
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    return path


# ─────────────────────────────────────────────────────────────
# 資料集 A：CRM 客戶名單去重（主線案例）
# 埋入 pattern：同一人因「姓名空白 / Email 大小寫 / 手機格式 / 中英姓名」
# 被當成多筆；另埋「同名不同人」陷阱與「Email 同但姓名差異大」待確認案例。
# ─────────────────────────────────────────────────────────────
def phone_dashed(p):  return f"{p[:4]}-{p[4:7]}-{p[7:]}"
def phone_plain(p):   return p
def phone_spaced(p):  return f"{p[:4]} {p[4:7]} {p[7:]}"
def phone_paren(p):   return f"({p[:4]}){p[4:7]}-{p[7:]}"
def phone_intl(p):    return f"+886-{p[1:4]}-{p[4:7]}-{p[7:]}"

def email_mixed(e):
    local, dom = e.split("@")
    local = ".".join(w.capitalize() for w in local.split("."))
    return f"{local}@{dom}"

CUSTOMERS = [
    ("王志明", "Wang Chih-Ming",   "chihming.wang@gmail.com",   "0912345678"),
    ("李美華", "Lee Mei-Hua",      "meihua.lee@yahoo.com.tw",   "0923456789"),
    ("陳建宏", "Chen Chien-Hung",  "ch.chen@company.com",       "0934567890"),
    ("林雅婷", "Lin Ya-Ting",      "yating.lin@mail.com",       "0945678901"),
    ("張家豪", "Chang Chia-Hao",   "chiahao@techmail.co",       "0956789012"),
    ("黃淑芬", "Huang Shu-Fen",    "shufen.h@gmail.com",        "0967890123"),
    ("吳俊傑", "Wu Chun-Chieh",    "cc.wu@outlook.com",         "0978901234"),
    ("劉怡君", "Liu Yi-Chun",      "yichun.liu@hotmail.com",    "0989012345"),
    ("蔡明哲", "Tsai Ming-Che",    "mingche@biznet.tw",         "0911223344"),
    ("鄭佳玲", "Cheng Chia-Ling",  "chialing.cheng@gmail.com",  "0922334455"),
    ("謝宗翰", "Hsieh Tsung-Han",  "th.hsieh@corp.com.tw",      "0933445566"),
    ("楊雅雯", "Yang Ya-Wen",      "yawen.yang@mail.net",       "0944556677"),
    ("許文傑", "Hsu Wen-Chieh",    "wenchieh@gmail.com",        "0955667788"),
    ("周思穎", "Chou Szu-Ying",    "szuying.chou@yahoo.com",    "0966778899"),
    ("賴冠廷", "Lai Kuan-Ting",    "kt.lai@company.com",        "0977889900"),
    ("葉佩珊", "Yeh Pei-Shan",     "peishan.yeh@gmail.com",     "0988990011"),
    ("邱志強", "Chiu Chih-Chiang", "cc.chiu@webmail.tw",        "0910111213"),
    ("高麗雯", "Kao Li-Wen",       "liwen.kao@mail.com",        "0921222324"),
    ("羅建良", "Lo Chien-Liang",   "cl.lo@bizmail.com",         "0932333435"),
    ("何欣怡", "Ho Hsin-Yi",       "hsinyi.ho@gmail.com",       "0943444546"),
    ("曾國輝", "Tseng Kuo-Hui",    "kh.tseng@corp.com",         "0954555657"),
    ("蕭雅琪", "Hsiao Ya-Chi",     "yachi.hsiao@yahoo.com.tw",  "0965666768"),
    ("馮俊宏", "Feng Chun-Hung",   "chunhung@techco.tw",        "0976777879"),
    ("董淑惠", "Tung Shu-Hui",     "shuhui.tung@gmail.com",     "0987888980"),
    ("潘建志", "Pan Chien-Chih",   "cc.pan@mail.com",           "0918999091"),
    ("范維倫", "Fan Wei-Lun",      "weilun.fan@outlook.com",    "0929000102"),
    ("蘇怡如", "Su Yi-Ju",         "yiju.su@gmail.com",         "0930111213"),
    ("杜俊男", "Tu Chun-Nan",      "chunnan.tu@bizmail.tw",     "0941222324"),
]
SOURCES = ["官網表單", "展場名片", "電話陌開", "LinkedIn", "轉介",
           "電子報訂閱", "線上活動報名", "FB 私訊"]
DUP_COUNTS = [3] * 12 + [2] * 12 + [1] * 4   # 28 人，共 36+24+4 = 64 列

PHONE_R2 = [phone_intl, phone_spaced, phone_paren]


def build_crm():
    rows = []        # (group, role, basis, note, 姓名, Email, 手機, 來源)
    cnt = dict(space=0, emailcase=0, phonefmt=0, enname=0, pending=0, trap=0)

    for ci, (zh, en, email, phone) in enumerate(CUSTOMERS):
        n = DUP_COUNTS[ci]
        for r in range(n):
            if r == 0:
                rows.append((f"G{ci+1:02d}", "主記錄", "", "",
                             zh, email, phone_dashed(phone), SOURCES[ci % 8]))
            elif r == 1:
                # 姓名前後空白 + Email 全大寫 + 手機無分隔
                if ci == 2:   # 陳建宏 → 姓名誤拼為「陳建鴻」：Email 同但姓名差異大
                    nm, role, basis = "陳建鴻 ", "待確認", "Email 一致但姓名差異大，需人工判斷"
                    cnt["pending"] += 1
                else:
                    nm, role, basis = f" {zh}", "重複", "Email 小寫後一致"
                rows.append((f"G{ci+1:02d}", role, basis, "",
                             nm, email.upper(), phone_plain(phone), SOURCES[(ci+3) % 8]))
                cnt["space"] += 1
                cnt["emailcase"] += 1
                cnt["phonefmt"] += 1
            else:  # r == 2
                if ci % 2 == 0:   # 中英姓名同人
                    nm = en
                    cnt["enname"] += 1
                else:             # 姓名中間多餘空白
                    nm = f"{zh[0]} {zh[1:]}"
                    cnt["space"] += 1
                rows.append((f"G{ci+1:02d}", "重複", "Email 小寫後一致", "",
                             nm, email_mixed(email), PHONE_R2[ci % 3](phone),
                             SOURCES[(ci+5) % 8]))
                cnt["emailcase"] += 1
                cnt["phonefmt"] += 1

    # 同名不同人陷阱（姓名與既有客戶相同，但 Email / 手機 皆不同 → 不可合併）
    traps = [
        ("王志明", "wang.alt2024@gmail.com",   "0900111222", "展場名片"),
        ("李美華", "meihua.diff@hotmail.com",  "0900333444", "FB 私訊"),
    ]
    for ti, (nm, em, ph, src) in enumerate(traps):
        rows.append((f"T{ti+1}", "獨立", "姓名與他人相同，但 Email 與手機皆不同 → 不同人",
                     "同名不同人陷阱", nm, em, phone_dashed(ph), src))
        cnt["trap"] += 1

    # 確定性打散，讓重複列不相鄰（種子固定，可重現）
    order = list(range(len(rows)))
    order.sort(key=lambda i: (i * 37 + 11) % len(rows))
    rows = [rows[i] for i in order]

    data_rows, ans_rows = [], []
    for idx, (grp, role, basis, note, nm, em, ph, src) in enumerate(rows, 1):
        data_rows.append([nm, em, ph, src])
        ans_rows.append([idx, nm, em, ph, src, grp, role, basis, note])

    write_csv("crm-customers-66.csv", ["姓名", "Email", "手機", "來源"], data_rows)
    write_csv("crm-customers-66-answer.csv",
              ["列號", "姓名", "Email", "手機", "來源", "所屬群組",
               "角色", "合併依據", "備註"], ans_rows)

    unique = len(set(r[0] for r in rows))           # 群組數 = 去重後人數
    dup = sum(1 for r in rows if r[1] in ("重複", "待確認"))
    return dict(total=len(rows), unique=unique, dup=dup, **cnt)


# ─────────────────────────────────────────────────────────────
def main():
    a = build_crm()

    md = f"""# PRAC3-1 演練素材 — 埋入 Pattern 與正解清單

> 本檔為 PRAC3-1「混亂資料清理器」演練資料集的 **pattern 正解**。
> 由 `_local/gen-prac3-1-datasets.py` 與資料同源計算，重跑腳本即可重現。
> 用途：講師對照、結果驗證卡、course-validator 真跑驗收。**不對學員公開。**

---

## 資料集 A · crm-customers-66.csv（客戶名單去重 — 主線案例）

| 項目 | 正解 |
|------|------|
| 總列數 | {a['total']} |
| 去重後確定客戶數 | {a['unique']} |
| 待確認列數（Email 同、姓名差異大，需人工判斷）| {a['pending']} |
| 去重後輸出名單總列數（確定客戶 + 待確認）| {a['unique'] + a['pending']} |
| 已確定可合併的重複列數 | {a['dup'] - a['pending']} |
| 同名不同人陷阱列數 | {a['trap']} |
| 姓名空白差異筆數 | {a['space']} |
| Email 大小寫差異筆數 | {a['emailcase']} |
| 手機格式差異筆數 | {a['phonefmt']} |
| 中英姓名同人筆數 | {a['enname']} |

**驗收重點**：AI 去重後應得 **{a['unique']} 位確定客戶**，另有 **{a['pending']} 筆待確認**
（待確認列不可自動併入、須標記交人工 → 去重後輸出名單共 **{a['unique'] + a['pending']} 列**）；
不可把 {a['trap']} 筆同名不同人誤併。answer key：`crm-customers-66-answer.csv`。

---

*生成器：`part3/_local/gen-prac3-1-datasets.py`；重跑即可重現本表。*
"""
    with open(os.path.join(OUT, "prac3-1-patterns.md"), "w", encoding="utf-8") as f:
        f.write(md)

    print("=== 生成完成 ===")
    print(f"輸出目錄：{OUT}")
    print(f"A CRM   ：總 {a['total']} 列｜去重後 {a['unique']} 人｜重複 {a['dup']}（待確認 {a['pending']}）｜"
          f"陷阱 {a['trap']}｜空白 {a['space']}｜Email 大小寫 {a['emailcase']}｜手機 {a['phonefmt']}｜中英 {a['enname']}")


if __name__ == "__main__":
    main()
