# 核心演算法：反轉數字字串，再轉回整數，自動移除反轉後的前導零。
# 額外保留負號處理，使程式也能安全處理負整數。
# 時間複雜度：O(d)，d 為數字位數；空間複雜度：O(d)。

import sys


def main() -> None:
    text = sys.stdin.buffer.readline().decode().strip()
    if not text:
        return

    is_negative = text.startswith("-")
    digits = text.lstrip("+-")
    reversed_number = int(digits[::-1])

    if is_negative and reversed_number != 0:
        reversed_number = -reversed_number
    print(reversed_number)


if __name__ == "__main__":
    main()
