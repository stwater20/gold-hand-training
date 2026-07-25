# 核心演算法：取輸入整數的絕對值，負數會變成正數，零與正數維持不變。
# 時間複雜度：O(1)；空間複雜度：O(1)。

import sys


def main() -> None:
    data = sys.stdin.buffer.readline()
    if data:
        print(abs(int(data)))


if __name__ == "__main__":
    main()
