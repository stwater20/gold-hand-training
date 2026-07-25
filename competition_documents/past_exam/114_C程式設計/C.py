# 核心演算法：以除以 2 的餘數判斷奇偶；偶數加 1，奇數直接輸出。
# 時間複雜度：O(1)；空間複雜度：O(1)。

import sys


def main() -> None:
    data = sys.stdin.buffer.readline()
    if data:
        number = int(data)
        if number % 2 == 0:
            number += 1
        print(number)


if __name__ == "__main__":
    main()
