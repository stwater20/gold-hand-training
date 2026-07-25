# 114 商業類技藝競賽 程式設計 術科 — DOMjudge 題目包

19 題（A~S），每題一個標準 DOMjudge / Kattis problem package。

## 上傳方式

**逐題上傳（最保險）**
DOMjudge 管理介面 → Problems → Import problem → 選 `A.zip` ~ `S.zip`（可一次多選）→ 選要匯入的 contest。

**批次**
`problems.zip` 內含 19 個題目 zip，供支援「zip of zips」批次匯入的版本使用。若匯入失敗就改用逐題上傳。

## 每個 zip 的內容

```
domjudge-problem.ini        probid / name / timelimit / color
problem.yaml                name / validation: default / limits
.timelimit                  時間限制（秒）
problem.pdf                 題目敘述（從術科試卷 PDF 拆頁）
problem_statement/problem.pdf
data/sample/NN.in|.ans      試卷上的 Sample Input/Output
data/secret/NNN-name.in|.ans
submissions/accepted/X.py   標準解（術科資料夾內附的 X.py）
```

## 測資來源

- **sample**：逐字抄錄試卷上的 Sample Input/Output，並已用標準解跑過確認一致。
- **secret**：依各題 Input Format 的限制寫產生器（含邊界、極端、最大規模），**答案全部由術科附的 `A.py`~`S.py` 產生**。

驗證結果：19 題共 304 筆測資，標準解全部 AC；最慢一筆 0.42s（S 最小生成樹，m=n=200000）。

## 各題設定

| 題 | 題名 | 測資數 | TL |
|---|---|---|---|
| A | 西元年 | 17 | 3s |
| B | 負數轉為正數 | 21 | 3s |
| C | 奇數 | 20 | 3s |
| D | 奇數加總 | 7 | 3s |
| E | 數字翻轉 | 25 | 3s |
| F | hello | 22 | 3s |
| G | 字串 | 18 | 3s |
| H | 棒打老虎雞吃蟲 | 26 | 3s |
| I | 提款卡密碼 | 24 | 3s |
| J | IPv4地址轉換 | 24 | 3s |
| K | 電話客服中心 | 30 | 3s |
| L | 投資收益 | 8 | 5s |
| M | Fibonacci費氏數列 | 8 | 5s |
| N | 二維點排序 | 10 | 8s |
| O | 質數Emirp | 7 | 8s |
| P | 質因數之和 | 6 | 5s |
| Q | 完全平方數 | 7 | 5s |
| R | 最小路徑 | 14 | 3s |
| S | 最小生成樹 | 10 | 10s |

TL 是以 Python 標準解為基準放寬後的值；若比賽只收 C/C++，可在 DOMjudge 內把時限往下調（1~2s 都很寬鬆）。

## 注意事項

- 比較器用 DOMjudge 預設（token 比較，忽略空白差異、大小寫敏感）。
- **D、L、M、O、P、Q、S** 是多筆測資（第一列 T）；**A、B、C、E、F、G、H、I、J、K、N、R** 是單筆。
- **K 電話客服中心**：已濾掉「無任何合法字母」的輸入，所以每筆答案都非空。
- **E 數字翻轉**：secret 只放非負整數（試卷未明確定義負數行為）。
- **S 最小生成樹**：所有測資的圖都保證連通（MST 才有定義）。
- `submissions/accepted/` 內是 Python 標準解；若 DOMjudge 匯入時會自動驗證提交，需先啟用 Python 語言，否則可忽略該提交的結果。
