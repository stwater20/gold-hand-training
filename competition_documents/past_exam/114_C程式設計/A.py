# 核心演算法：民國元年是西元 1912 年，因此西元年份 = 民國年份 + 1911。
# 時間複雜度：O(1)；空間複雜度：O(1)。

import sys


def main() -> None:
    data = sys.stdin.buffer.readline()
    if data:
        roc_year = int(data)
        print(roc_year + 1911)


if __name__ == "__main__":
    main()
