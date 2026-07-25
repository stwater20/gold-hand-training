# 核心演算法：依序計算每一對相鄰大寫字母的 ASCII 編碼差之絕對值，
# 並把各距離轉成字串後直接串接；如此可保留距離為 0 時的零。
# 時間複雜度：O(n)；空間複雜度：O(n)。

import sys


def main() -> None:
    letters = sys.stdin.buffer.readline().decode().strip()
    password_parts = []

    for index in range(len(letters) - 1):
        distance = abs(ord(letters[index]) - ord(letters[index + 1]))
        password_parts.append(str(distance))

    print("".join(password_parts))


if __name__ == "__main__":
    main()
