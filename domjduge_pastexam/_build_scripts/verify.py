# -*- coding: utf-8 -*-
"""驗證產出的 zip：結構合法 + 術科附的標準解對每一筆測資都 AC。"""

import os
import re
import subprocess
import sys
import tempfile
import time
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from samples import PROBLEMS  # noqa: E402

SRC = "/sessions/sharp-eager-tesla/mnt/114_C程式設計"
OUT = os.path.join(SRC, "domjudge")
NAME_RE = re.compile(r"^[A-Za-z0-9._/-]+$")

fails = []
rows = []

for probid, (title, pages, tl, color) in PROBLEMS.items():
    zpath = os.path.join(OUT, f"{probid}.zip")
    with tempfile.TemporaryDirectory() as tmp:
        with zipfile.ZipFile(zpath) as z:
            bad = [n for n in z.namelist() if not NAME_RE.match(n)]
            assert not bad, f"{probid}: 檔名含非法字元 {bad[:3]}"
            names = set(z.namelist())
            for need in ("domjudge-problem.ini", "problem.yaml", "problem.pdf",
                         ".timelimit", f"submissions/accepted/{probid}.py"):
                assert need in names, f"{probid}: 缺少 {need}"
            z.extractall(tmp)

        # PDF 頁數
        import pypdf
        assert len(pypdf.PdfReader(os.path.join(tmp, "problem.pdf")).pages) == len(pages)

        # 每個 .in 必須有對應 .ans
        n_case = 0
        slowest = 0
        max_in = 0
        for group in ("sample", "secret"):
            d = os.path.join(tmp, "data", group)
            ins = sorted(f for f in os.listdir(d) if f.endswith(".in"))
            assert ins, f"{probid}: data/{group} 沒有測資"
            for fn in ins:
                ans_fn = fn[:-3] + ".ans"
                assert os.path.exists(os.path.join(d, ans_fn)), f"{probid}: 缺 {ans_fn}"
                data = open(os.path.join(d, fn), "rb").read()
                expected = open(os.path.join(d, ans_fn)).read()
                max_in = max(max_in, len(data))
                t = time.time()
                p = subprocess.run([sys.executable, os.path.join(SRC, f"{probid}.py")],
                                   input=data, stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE, timeout=180)
                slowest = max(slowest, time.time() - t)
                if p.returncode != 0:
                    fails.append(f"{probid}/{group}/{fn}: RTE {p.stderr.decode()[:200]}")
                elif p.stdout.decode().split() != expected.split():
                    fails.append(f"{probid}/{group}/{fn}: WA")
                n_case += 1
        rows.append((probid, title, n_case, tl, round(slowest, 3), max_in))
        print(f"{probid} OK  測資={n_case}  TL={tl}s  標準解最慢={slowest:.2f}s  "
              f"最大輸入={max_in / 1024 / 1024:.2f}MB", flush=True)

print()
if fails:
    print("!! 失敗:")
    for f in fails:
        print("  ", f)
    sys.exit(1)
print(f"全部通過：{len(rows)} 題，共 {sum(r[2] for r in rows)} 筆測資")
