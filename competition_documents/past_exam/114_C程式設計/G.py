# 核心演算法：逐字轉為小寫，略過母音 a、o、y、e、u、i，
# 其餘每個輔音前加上一個句點後串接輸出。
# 時間複雜度：O(n)；空間複雜度：O(n)。

import sys


def main() -> None:
    text = sys.stdin.buffer.readline().decode().strip().lower()
    vowels = set("aoyeui")
    result = []

    for character in text:
        if character not in vowels:
            result.append(".")
            result.append(character)

    print("".join(result))


if __name__ == "__main__":
    main()
