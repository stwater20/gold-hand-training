# 核心演算法：以句點切開 IPv4 的四段十進位數，
# 每段用 08b 格式轉成固定 8 位二進位，再依序串接成 32 位。
# 時間複雜度：O(1)；空間複雜度：O(1)（IPv4 長度固定）。

import sys


def main() -> None:
    address = sys.stdin.buffer.readline().decode().strip()
    if not address:
        return

    octets = map(int, address.split("."))
    print("".join(format(value, "08b") for value in octets))


if __name__ == "__main__":
    main()
