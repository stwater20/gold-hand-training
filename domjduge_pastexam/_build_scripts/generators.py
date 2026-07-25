# -*- coding: utf-8 -*-
"""依各題 Input Format 的限制產生 secret 測資輸入（答案一律由術科附的 A.py~S.py 產出）。

每個 gen_X() 回傳 [(測資名稱, 輸入字串), ...]。
"""

import random
import string

R = random.Random(20251201)


def _lines(rows):
    return "\n".join(rows)


# ---------- A 西元年：1 <= y <= 200 ----------
def gen_A():
    cases = [("edge_min", "1"), ("edge_max", "200"), ("roc_100", "100")]
    for i, y in enumerate(sorted(R.sample(range(1, 201), 12)), 1):
        cases.append((f"rand{i:02d}", str(y)))
    return cases


# ---------- B 負數轉正數：-2147483647 < N < 2147483647 ----------
def gen_B():
    fixed = [-2147483646, 2147483646, -2147483647 + 1, 0, -1, 1, -100000, 999999999]
    cases = [(f"fix{i:02d}", str(v)) for i, v in enumerate(fixed, 1)]
    for i in range(1, 11):
        cases.append((f"rand{i:02d}", str(R.randint(-2147483646, 2147483646))))
    return cases


# ---------- C 奇數：0 <= N < 2147483647 ----------
def gen_C():
    fixed = [0, 1, 2, 2147483646, 2147483645, 1000000000, 999999999]
    cases = [(f"fix{i:02d}", str(v)) for i, v in enumerate(fixed, 1)]
    for i in range(1, 11):
        cases.append((f"rand{i:02d}", str(R.randint(0, 2147483646))))
    return cases


# ---------- D 奇數加總：T<=100, 0 <= a <= b <= 100 ----------
def gen_D():
    cases = []
    edge = ["0 0", "0 1", "99 100", "100 100", "0 100", "1 1", "2 2", "1 100"]
    cases.append(("edge", _lines([str(len(edge))] + edge)))
    # 全部 (a,b) 組合掃過一輪（每檔 100 筆）
    allpairs = [(a, b) for a in range(0, 101) for b in range(a, 101)]
    R.shuffle(allpairs)
    for i in range(1, 6):
        chunk = allpairs[(i - 1) * 100: i * 100]
        cases.append((f"full{i:02d}", _lines([str(len(chunk))] + [f"{a} {b}" for a, b in chunk])))
    return cases


# ---------- E 數字翻轉：整數 <= 2^31 ----------
def gen_E():
    fixed = [0, 5, 10, 100000, 2147483647, 2147483648, 1000000000, 1200000021, 900000000]
    cases = [(f"fix{i:02d}", str(v)) for i, v in enumerate(fixed, 1)]
    for i in range(1, 11):
        digits = R.randint(1, 10)
        v = R.randint(0, min(2 ** 31, 10 ** digits - 1))
        cases.append((f"rand{i:02d}", str(v)))
    # 大量後綴零
    for i, v in enumerate([70000000, 1230000000, 2000000000], 1):
        cases.append((f"zeros{i:02d}", str(v)))
    return cases


# ---------- F hello：小寫字串，長度 <= 200 ----------
def gen_F():
    target = "hello"
    cases = [
        ("exact", "hello"),
        ("no_short", "hell"),
        ("no_order", "olleh"),
        ("single", "h"),
        ("dup", "hheelllloo"),
        ("tail", "xxxxxhello"),
        ("head", "helloxxxxx"),
    ]
    # YES：把 hello 當子序列，隨機插入雜字元，長度撐到 200
    for i in range(1, 8):
        letters = list(target)
        total = R.randint(5, 200)
        while len(letters) < total:
            letters.insert(R.randint(0, len(letters)), R.choice(string.ascii_lowercase))
        cases.append((f"yes{i:02d}", "".join(letters)))
    # NO：純隨機字串（極不可能含 hello 子序列）
    for i in range(1, 6):
        n = R.randint(1, 200)
        cases.append((f"no{i:02d}", "".join(R.choice("abcdfgijkmnpqrstuvwxyz") for _ in range(n))))
    # 邊界：剛好 200 字元
    letters = list(target)
    while len(letters) < 200:
        letters.insert(R.randint(0, len(letters)), R.choice(string.ascii_lowercase))
    cases.append(("len200", "".join(letters)))
    return cases


# ---------- G 字串：字母字串，至少 1 個輔音，長度 <= 200 ----------
def gen_G():
    vowels = "aoyeui"
    consonants = "".join(c for c in string.ascii_lowercase if c not in vowels)
    cases = [
        ("one_consonant", "b"),
        ("all_vowels_plus", "aeiouyAEIOUYb"),
        ("upper", "ABCDEFGHIJKLMNOPQRSTUVWXYZ"),
        ("lower", "abcdefghijklmnopqrstuvwxyz"),
        ("mixed", "TouR"),
    ]
    for i in range(1, 11):
        n = R.randint(1, 200)
        s = [R.choice(string.ascii_letters) for _ in range(n)]
        s[R.randrange(n)] = R.choice(consonants + consonants.upper())
        cases.append((f"rand{i:02d}", "".join(s)))
    s = [R.choice(string.ascii_letters) for _ in range(200)]
    s[0] = "Z"
    cases.append(("len200", "".join(s)))
    return cases


# ---------- H 棒打老虎雞吃蟲：兩個出拳 ----------
def gen_H():
    hands = "BTCW"
    cases = []
    for a in hands:
        for b in hands:
            cases.append((f"{a}{b}", f"{a} {b}"))
    return cases


# ---------- I 提款卡密碼：大寫字串，6 <= len <= 10 ----------
def gen_I():
    cases = [
        ("all_same6", "AAAAAA"),
        ("all_same10", "ZZZZZZZZZZ"),
        ("max_dist", "AZAZAZAZAZ"),
        ("asc", "ABCDEFGHIJ"),
        ("desc", "JIHGFEDCBA"),
    ]
    for i in range(1, 16):
        n = R.randint(6, 10)
        cases.append((f"rand{i:02d}", "".join(R.choice(string.ascii_uppercase) for _ in range(n))))
    return cases


# ---------- J IPv4：合法位址 ----------
def gen_J():
    cases = [
        ("zero", "0.0.0.0"),
        ("max", "255.255.255.255"),
        ("loopback", "127.0.0.1"),
        ("broadcast", "255.0.255.0"),
        ("one", "0.0.0.1"),
        ("mask", "255.255.255.0"),
    ]
    for i in range(1, 16):
        ip = ".".join(str(R.randint(0, 255)) for _ in range(4))
        cases.append((f"rand{i:02d}", ip))
    return cases


# ---------- K 電話客服中心：身分證後 9 碼 ----------
LETTER_CODES = [
    10, 11, 12, 13, 14, 15, 16, 17, 34,
    18, 19, 20, 21, 22, 35, 23, 24, 25,
    26, 27, 28, 29, 32, 30, 31, 33,
]


def _k_answer(nine):
    s = sum(int(d) * w for d, w in zip(nine[:8], range(8, 0, -1))) + int(nine[8])
    return "".join(
        chr(ord("A") + i) for i, code in enumerate(LETTER_CODES)
        if (code // 10 + (code % 10) * 9 + s) % 10 == 0
    )


def gen_K():
    cases = [("all_zero", "000000000"), ("all_nine", "999999999"), ("sample_like", "112663836")]
    cases = [(n, v) for n, v in cases if _k_answer(v)]
    seen = set(v for _, v in cases)
    i = 1
    while i <= 25:
        v = "".join(str(R.randint(0, 9)) for _ in range(9))
        if v in seen or not _k_answer(v):
            continue
        seen.add(v)
        cases.append((f"rand{i:02d}", v))
        i += 1
    return cases


# ---------- L 投資收益：T<=100, N<=10000, |v|<1000 ----------
def gen_L():
    cases = []
    blocks = [
        ("1", "1", "-999"),
        ("1", "1", "999"),
        ("1", "1", "0"),
    ]
    rows = ["3"]
    for n, _, vals in blocks:
        rows += [n, vals]
    cases.append(("tiny", _lines(rows)))

    # 全負
    rows = ["5"]
    for _ in range(5):
        n = R.randint(1, 1000)
        rows += [str(n), " ".join(str(-R.randint(1, 999)) for _ in range(n))]
    cases.append(("all_negative", _lines(rows)))

    # 全正
    rows = ["5"]
    for _ in range(5):
        n = R.randint(1, 1000)
        rows += [str(n), " ".join(str(R.randint(1, 999)) for _ in range(n))]
    cases.append(("all_positive", _lines(rows)))

    # 混合、隨機
    for k in range(1, 4):
        t = R.randint(20, 100)
        rows = [str(t)]
        for _ in range(t):
            n = R.randint(1, 300)
            rows += [str(n), " ".join(str(R.randint(-999, 999)) for _ in range(n))]
        cases.append((f"rand{k:02d}", _lines(rows)))

    # 最大規模：T=100，其中含多筆 N=10000
    rows = ["100"]
    for j in range(100):
        n = 10000 if j < 20 else R.randint(1, 500)
        rows += [str(n), " ".join(str(R.randint(-999, 999)) for _ in range(n))]
    cases.append(("max_size", _lines(rows)))
    return cases


# ---------- M Fibonacci：T<=100, 0 <= a <= b <= 10^100 ----------
def gen_M():
    fib = [1, 2]
    while fib[-1] <= 10 ** 100:
        fib.append(fib[-1] + fib[-2])

    cases = []
    edge = ["0 0", "0 1", "1 1", "2 2", "0 " + "9" * 100, str(10 ** 100) + " " + str(10 ** 100)]
    cases.append(("edge", _lines([str(len(edge))] + edge)))

    # 精準落在費氏數上
    rows = []
    for f in fib[:60]:
        rows.append(f"{f} {f}")
    rows = rows[:100]
    cases.append(("exact_fib", _lines([str(len(rows))] + rows)))

    # 費氏數 ±1 的邊界
    rows = []
    for f in fib[2:52]:
        rows.append(f"{f - 1} {f + 1}")
    cases.append(("around_fib", _lines([str(len(rows))] + rows)))

    for k in range(1, 4):
        t = R.randint(50, 100)
        rows = []
        for _ in range(t):
            a = R.randint(0, 10 ** R.randint(1, 100))
            b = R.randint(a, 10 ** 100)
            rows.append(f"{a} {b}")
        cases.append((f"rand{k:02d}", _lines([str(t)] + rows)))
    return cases


# ---------- N 二維點排序：4 <= n <= 100000, 1 <= x,y <= 1000 ----------
def gen_N():
    cases = []

    def build(n, xs=None, ys=None):
        rows = [str(n)]
        for i in range(n):
            x = xs(i) if xs else R.randint(1, 1000)
            y = ys(i) if ys else R.randint(1, 1000)
            rows.append(f"{x} {y}")
        return _lines(rows)

    cases.append(("min4", "4\n1000 1000\n1 1\n1000 1\n1 1000"))
    cases.append(("all_same", build(1000, lambda i: 7, lambda i: 7)))
    cases.append(("same_x", build(2000, lambda i: 500, None)))
    cases.append(("reverse", build(1000, lambda i: 1000 - i, lambda i: 1000 - i)))
    cases.append(("sorted", build(1000, lambda i: i % 1000 + 1, lambda i: i % 1000 + 1)))
    for k in range(1, 4):
        cases.append((f"rand{k:02d}", build(R.randint(1000, 50000))))
    cases.append(("max_size", build(100000)))
    return cases


# ---------- O 質數 Emirp：T<=5000, 1 < N < 10^9 ----------
def _sieve(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[0] = flags[1] = 0
    for i in range(2, int(limit ** 0.5) + 1):
        if flags[i]:
            flags[i * i::i] = bytearray(len(flags[i * i::i]))
    return flags


def gen_O():
    flags = _sieve(200000)
    primes = [i for i, f in enumerate(flags) if f]
    cases = []

    fixed = [2, 3, 4, 5, 7, 11, 13, 17, 71, 79, 97, 101, 113, 149, 151, 157,
             999999937, 999999999, 1000000000 - 3, 2 ** 29, 999999893]
    cases.append(("small_fixed", _lines([str(len(fixed))] + [str(v) for v in fixed])))

    # 前 5000 個小數字全掃
    rows = [str(v) for v in range(2, 5002)]
    cases.append(("first5000", _lines([str(len(rows))] + rows)))

    # 全部是質數
    rows = [str(p) for p in primes[:5000]]
    cases.append(("all_primes", _lines([str(len(rows))] + rows)))

    # 大質數 / 大合數混合
    rows = []
    while len(rows) < 5000:
        rows.append(str(R.randint(2, 999999999)))
    cases.append(("rand_big", _lines([str(len(rows))] + rows)))

    # 全是接近上限的大數（最慢情形）
    rows = [str(R.randint(999000000, 999999999)) for _ in range(5000)]
    cases.append(("near_limit", _lines([str(len(rows))] + rows)))

    # 迴文質數（是質數但非 emirp）
    pal = [p for p in primes if str(p) == str(p)[::-1]][:200]
    rows = [str(p) for p in pal]
    cases.append(("palindromic", _lines([str(len(rows))] + rows)))
    return cases


# ---------- P 質因數之和：T<=100, 1 < N < 10^9 ----------
def gen_P():
    cases = []
    fixed = [2, 3, 4, 6, 8, 32, 19, 999999937, 999999999, 536870912,
             2 ** 29, 3 ** 18, 999999893, 715827883, 999999000]
    cases.append(("fixed", _lines([str(len(fixed))] + [str(v) for v in fixed])))

    # 最慢：100 個接近 10^9 的大質數/半質數
    big_primes = [999999937, 999999893, 999999883, 999999797, 999999761,
                  999999757, 999999751, 999999739, 999999721, 999999667]
    rows = [str(big_primes[i % len(big_primes)]) for i in range(100)]
    cases.append(("worst_big_prime", _lines(["100"] + rows)))

    rows = [str(R.randint(2, 999999999)) for _ in range(100)]
    cases.append(("rand01", _lines(["100"] + rows)))
    rows = [str(R.randint(2, 999999999)) for _ in range(100)]
    cases.append(("rand02", _lines(["100"] + rows)))

    # 2 的次方 / 完全平方
    rows = [str(2 ** e) for e in range(1, 30)] + [str(i * i) for i in range(2, 40)]
    cases.append(("powers", _lines([str(len(rows))] + rows)))
    return cases


# ---------- Q 完全平方數：T<=5000, 0 < a <= b <= 10^9 ----------
def gen_Q():
    cases = []
    edge = ["1 1", "1 1000000000", "999999999 1000000000", "1000000000 1000000000",
            "2 3", "4 4", "999950884 999950884", "999950883 999950885"]
    cases.append(("edge", _lines([str(len(edge))] + edge)))

    rows = []
    for i in range(2, 5002):
        rows.append(f"{i} {i}")
    cases.append(("singletons", _lines([str(len(rows))] + rows)))

    for k in range(1, 4):
        rows = []
        for _ in range(5000):
            a = R.randint(1, 10 ** 9)
            b = R.randint(a, 10 ** 9)
            rows.append(f"{a} {b}")
        cases.append((f"rand{k:02d}", _lines(["5000"] + rows)))

    # 精準卡在平方數邊界
    rows = []
    for _ in range(5000):
        n = R.randint(2, 31622)
        rows.append(f"{n * n} {(n + 1) * (n + 1) - 1}")
    cases.append(("square_edges", _lines(["5000"] + rows)))
    return cases


# ---------- R 最小路徑：2 <= N,M <= 101, 1 <= G <= 20，左上右下為 0 ----------
def gen_R():
    def build(n, m, filler):
        grid = [[filler(i, j) for j in range(m)] for i in range(n)]
        grid[0][0] = 0
        grid[n - 1][m - 1] = 0
        return _lines([f"{n} {m}"] + [" ".join(map(str, row)) for row in grid])

    cases = [
        ("min2x2", build(2, 2, lambda i, j: 1)),
        ("row", build(2, 101, lambda i, j: R.randint(1, 20))),
        ("col", build(101, 2, lambda i, j: R.randint(1, 20))),
        ("all_max", build(101, 101, lambda i, j: 20)),
        ("all_one", build(101, 101, lambda i, j: 1)),
        ("max_size", build(101, 101, lambda i, j: R.randint(1, 20))),
        ("cheap_path", build(101, 101, lambda i, j: 1 if i == j or i == j + 1 else 20)),
    ]
    for k in range(1, 6):
        n = R.randint(2, 101)
        m = R.randint(2, 101)
        cases.append((f"rand{k:02d}", build(n, m, lambda i, j: R.randint(1, 20))))
    return cases


# ---------- S 最小生成樹：T<=5000, 1<=m<=200000, m-1<=n<=200000 ----------
def _connected_graph(m, extra, wmax=1000000):
    """回傳連通圖的邊列表（m 個節點，先建隨機樹再加 extra 條邊）。"""
    edges = []
    for v in range(1, m):
        u = R.randrange(v)
        edges.append((u, v, R.randint(1, wmax)))
    for _ in range(extra):
        u = R.randrange(m)
        v = R.randrange(m)
        while v == u:
            v = R.randrange(m)
        edges.append((u, v, R.randint(1, wmax)))
    R.shuffle(edges)
    return edges


def _fmt(blocks):
    rows = [str(len(blocks))]
    for m, edges in blocks:
        rows.append(f"{m} {len(edges)}")
        for u, v, w in edges:
            rows.append(f"{u} {v} {w}")
    return _lines(rows)


def gen_S():
    cases = []

    # 最小規模 / 特例
    blocks = [
        (2, [(0, 1, 1)]),
        (2, [(0, 1, 5), (1, 0, 3), (0, 1, 3)]),
        (3, [(0, 1, 1), (1, 2, 1)]),
        (4, [(0, 1, 1000000), (1, 2, 1000000), (2, 3, 1000000), (0, 3, 1)]),
    ]
    cases.append(("tiny", _fmt(blocks)))

    # 樹（省不了）
    cases.append(("tree_only", _fmt([(50000, _connected_graph(50000, 0))])))

    # 稠密小圖：完全圖 K200
    m = 200
    edges = [(u, v, R.randint(1, 1000000)) for u in range(m) for v in range(u + 1, m)]
    R.shuffle(edges)
    cases.append(("complete_k200", _fmt([(m, edges)])))

    # 邊權全相同
    m = 30000
    edges = [(u, v, 7) for u, v, _ in _connected_graph(m, 30000)]
    cases.append(("equal_weights", _fmt([(m, edges)])))

    # 多筆中型測資
    blocks = []
    for _ in range(200):
        m = R.randint(2, 500)
        blocks.append((m, _connected_graph(m, R.randint(0, 500))))
    cases.append(("many_medium", _fmt(blocks)))

    # 大量極小測資（測 T 很大時的 I/O）
    blocks = []
    for _ in range(5000):
        m = R.randint(2, 6)
        blocks.append((m, _connected_graph(m, R.randint(0, 4))))
    cases.append(("t5000_small", _fmt(blocks)))

    # 最大規模：m = n = 200000
    m = 200000
    cases.append(("max_size", _fmt([(m, _connected_graph(m, 1))])))

    # 大且稠密：m=100000, n=200000
    cases.append(("max_edges", _fmt([(100000, _connected_graph(100000, 100001))])))

    return cases


GENERATORS = {name[4:]: fn for name, fn in list(globals().items()) if name.startswith("gen_")}
