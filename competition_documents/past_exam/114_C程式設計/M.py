# 核心演算法：先產生不超過所有查詢最大上界的 Fibonacci 數列（1, 2, 3, ...）。
# 對每個 [a, b] 用二分搜尋找第一個 >= a 與第一個 > b 的位置，位置差即為數量。
# 前處理 O(F)，每組查詢 O(log F)；F 為產生的 Fibonacci 項數。

import bisect
import sys


def main() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return

    test_count = data[0]
    queries = []
    index = 1
    maximum_b = 0

    for _ in range(test_count):
        a, b = data[index], data[index + 1]
        index += 2
        queries.append((a, b))
        maximum_b = max(maximum_b, b)

    fibonacci = [1, 2]
    while fibonacci[-1] <= maximum_b:
        fibonacci.append(fibonacci[-1] + fibonacci[-2])

    answers = []
    for a, b in queries:
        left = bisect.bisect_left(fibonacci, a)
        right = bisect.bisect_right(fibonacci, b)
        answers.append(str(right - left))

    sys.stdout.write("\n".join(answers))


if __name__ == "__main__":
    main()
