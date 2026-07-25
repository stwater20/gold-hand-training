# -*- coding: utf-8 -*-
"""建立 A~S 的 DOMjudge problem package zip。

- 題目敘述：從 114_C程式設計正式試卷_術科.pdf 拆頁
- sample 測資：PDF 上抄錄的 Sample Input/Output（會用標準解驗證一致）
- secret 測資：generators.py 產生輸入，用術科附的 A.py~S.py 產生答案
"""

import io
import os
import shutil
import subprocess
import sys
import time
import zipfile

import pypdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from samples import PROBLEMS, SAMPLES          # noqa: E402
from generators import GENERATORS              # noqa: E402

SRC = "/sessions/sharp-eager-tesla/mnt/114_C程式設計"
EXAM_PDF = os.path.join(SRC, "114_C程式設計正式試卷_術科.pdf")
BUILD = "/sessions/sharp-eager-tesla/mnt/outputs/build"
OUT = "/sessions/sharp-eager-tesla/mnt/114_C程式設計/domjudge"


def run_solution(probid, data, timeout=120):
    """用術科附的標準解跑測資，回傳標準輸出（結尾補一個換行）。"""
    proc = subprocess.run(
        [sys.executable, os.path.join(SRC, f"{probid}.py")],
        input=data.encode() if isinstance(data, str) else data,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"{probid}.py 執行失敗: {proc.stderr.decode()[:500]}")
    out = proc.stdout.decode()
    if not out.endswith("\n"):
        out += "\n"
    return out


def split_pdf(reader, pages, dest):
    writer = pypdf.PdfWriter()
    for p in pages:
        writer.add_page(reader.pages[p])
    with open(dest, "wb") as fh:
        writer.write(fh)


def norm(text):
    """以 token 比較（DOMjudge 預設比較器忽略空白差異）。"""
    return text.split()


def main():
    shutil.rmtree(BUILD, ignore_errors=True)
    os.makedirs(BUILD, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):
        if f.endswith(".zip"):
            os.remove(os.path.join(OUT, f))

    reader = pypdf.PdfReader(EXAM_PDF)
    report = []

    for probid, (title, pages, tl, color) in PROBLEMS.items():
        t0 = time.time()
        root = os.path.join(BUILD, probid)
        os.makedirs(os.path.join(root, "data", "sample"), exist_ok=True)
        os.makedirs(os.path.join(root, "data", "secret"), exist_ok=True)
        os.makedirs(os.path.join(root, "submissions", "accepted"), exist_ok=True)
        os.makedirs(os.path.join(root, "problem_statement"), exist_ok=True)

        # ---- 題目敘述 PDF ----
        split_pdf(reader, pages, os.path.join(root, "problem.pdf"))
        shutil.copy(os.path.join(root, "problem.pdf"),
                    os.path.join(root, "problem_statement", "problem.pdf"))

        # ---- 設定檔 ----
        with open(os.path.join(root, "domjudge-problem.ini"), "w", encoding="utf-8") as fh:
            fh.write(f"probid = {probid}\n")
            fh.write(f"name = {title}\n")
            fh.write(f"timelimit = {tl}\n")
            fh.write(f"color = {color}\n")
        with open(os.path.join(root, "problem.yaml"), "w", encoding="utf-8") as fh:
            fh.write(f"name: {title}\n")
            fh.write("validation: default\n")
            fh.write("limits:\n")
            fh.write("    memory: 1024\n")
            fh.write("    output: 16\n")
        with open(os.path.join(root, ".timelimit"), "w") as fh:
            fh.write(f"{tl}\n")

        # ---- 標準解 ----
        shutil.copy(os.path.join(SRC, f"{probid}.py"),
                    os.path.join(root, "submissions", "accepted", f"{probid}.py"))

        # ---- sample 測資（同時驗證 PDF 上的答案與標準解一致）----
        n_sample = 0
        for idx, (sin, sout) in enumerate(SAMPLES[probid], 1):
            data = sin if sin.endswith("\n") else sin + "\n"
            produced = run_solution(probid, data)
            if norm(produced) != norm(sout):
                raise AssertionError(
                    f"[{probid}] sample {idx} 不符!\n輸入:\n{sin}\n"
                    f"PDF 答案:\n{sout}\n標準解:\n{produced}"
                )
            base = os.path.join(root, "data", "sample", f"{idx:02d}")
            open(base + ".in", "w", encoding="utf-8").write(data)
            open(base + ".ans", "w", encoding="utf-8").write(
                sout if sout.endswith("\n") else sout + "\n")
            n_sample += 1

        # ---- secret 測資 ----
        max_ms = 0
        cases = GENERATORS[probid]()
        for idx, (name, sin) in enumerate(cases, 1):
            data = sin if sin.endswith("\n") else sin + "\n"
            t = time.time()
            ans = run_solution(probid, data)
            max_ms = max(max_ms, int((time.time() - t) * 1000))
            base = os.path.join(root, "data", "secret", f"{idx:03d}-{name}")
            open(base + ".in", "w", encoding="utf-8").write(data)
            open(base + ".ans", "w", encoding="utf-8").write(ans)

        # ---- 打包 ----
        zpath = os.path.join(OUT, f"{probid}.zip")
        with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
            for dirpath, _, files in os.walk(root):
                for f in sorted(files):
                    full = os.path.join(dirpath, f)
                    z.write(full, os.path.relpath(full, root))

        size_mb = os.path.getsize(zpath) / 1024 / 1024
        report.append((probid, title, n_sample, len(cases), tl, max_ms, size_mb))
        print(f"{probid} {title}: sample={n_sample} secret={len(cases)} "
              f"TL={tl}s 標準解最慢={max_ms}ms zip={size_mb:.2f}MB "
              f"({time.time() - t0:.1f}s)", flush=True)

    # ---- 合併包 ----
    allzip = os.path.join(OUT, "problems.zip")
    with zipfile.ZipFile(allzip, "w", zipfile.ZIP_STORED) as z:
        for probid in PROBLEMS:
            z.write(os.path.join(OUT, f"{probid}.zip"), f"{probid}.zip")
    print(f"\nproblems.zip = {os.path.getsize(allzip) / 1024 / 1024:.2f}MB")

    with open(os.path.join(BUILD, "report.txt"), "w", encoding="utf-8") as fh:
        for row in report:
            fh.write("\t".join(map(str, row)) + "\n")


if __name__ == "__main__":
    main()
