# 核心演算法：1 到 n 的奇數總和為 k^2，其中 k = (n + 1) // 2。
# 所以區間 [a, b] 的答案為 prefix(b) - prefix(a - 1)。
# 每組時間複雜度：O(1)；空間複雜度：O(1)。

import sys


def odd_prefix_sum(n: int) -> int:
    if n < 1:
        return 0
    odd_count = (n + 1) // 2
    return odd_count * odd_count


def main() -> None:
    values = list(map(int, sys.stdin.buffer.read().split()))
    if not values:
        return

    test_count = values[0]
    answers = []
    index = 1
    for _ in range(test_count):
        a, b = values[index], values[index + 1]
        index += 2
        answers.append(str(odd_prefix_sum(b) - odd_prefix_sum(a - 1)))

    sys.stdout.write("\n".join(answers))


if __name__ == "__main__":
    main()
