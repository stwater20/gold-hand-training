# 核心演算法：依官方對照表逐一嘗試 A 到 Z，將字母代碼與輸入的後 9 碼
# 代入身分證加權公式；總和可被 10 整除的字母就是可能答案。
# 時間複雜度：O(26 * 9)，可視為 O(1)；空間複雜度：O(1)。

import sys


# 索引 0 到 25 依序代表 A 到 Z。
LETTER_CODES = [
    10, 11, 12, 13, 14, 15, 16, 17, 34,
    18, 19, 20, 21, 22, 35, 23, 24, 25,
    26, 27, 28, 29, 32, 30, 31, 33,
]


def main() -> None:
    id_digits = sys.stdin.buffer.readline().decode().strip()
    if not id_digits:
        return

    # 前八個數字的權重為 8 到 1，最後一碼（檢查碼）的權重也是 1。
    digit_sum = sum(int(digit) * weight for digit, weight in zip(id_digits[:8], range(8, 0, -1)))
    digit_sum += int(id_digits[8])

    possible_letters = []
    for index, code in enumerate(LETTER_CODES):
        letter_sum = code // 10 + (code % 10) * 9
        if (letter_sum + digit_sum) % 10 == 0:
            possible_letters.append(chr(ord("A") + index))

    print("".join(possible_letters))


if __name__ == "__main__":
    main()
