# 核心演算法：把每個點存成 (x, y) 元組，使用 Python 的字典序排序；
# 元組會先比較 x，x 相同時再比較 y，恰好符合題目規則。
# 時間複雜度：O(n log n)；空間複雜度：O(n)。

import sys


def main() -> None:
    values = list(map(int, sys.stdin.buffer.read().split()))
    if not values:
        return

    point_count = values[0]
    points = [
        (values[index], values[index + 1])
        for index in range(1, 2 * point_count + 1, 2)
    ]
    points.sort()

    sys.stdout.write("\n".join(f"{x} {y}" for x, y in points))


if __name__ == "__main__":
    main()
