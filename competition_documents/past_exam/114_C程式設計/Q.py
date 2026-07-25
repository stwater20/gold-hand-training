# 核心演算法：不大於 x 的正完全平方數共有 floor(sqrt(x)) 個，
# 因此區間 [a, b] 的數量為 isqrt(b) - isqrt(a - 1)。
# 每組時間複雜度：O(log N)（整數平方根）；空間複雜度：O(1)。

import math
import sys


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
        answers.append(str(math.isqrt(b) - math.isqrt(a - 1)))

    sys.stdout.write("\n".join(answers))


if __name__ == "__main__":
    main()
