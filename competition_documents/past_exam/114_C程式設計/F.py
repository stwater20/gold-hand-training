# 核心演算法：用指標依序比對目標字串 "hello"，判斷它是否為輸入字串的子序列。
# 掃描時只能向右移動，因此保證保留原字母順序。
# 時間複雜度：O(n)；空間複雜度：O(1)。

import sys


def main() -> None:
    text = sys.stdin.buffer.readline().decode().strip()
    target = "hello"
    matched = 0

    for character in text:
        if matched < len(target) and character == target[matched]:
            matched += 1

    print("YES" if matched == len(target) else "NO")


if __name__ == "__main__":
    main()
