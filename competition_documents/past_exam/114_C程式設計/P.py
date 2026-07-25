# 核心演算法：從 2 開始試除；每找到一個因數，就反覆除掉並把該質因數累加。
# 當試除數平方大於剩餘值時，若剩餘值 > 1，它本身就是最後一個質因數。
# 每組最壞時間複雜度：O(sqrt(N))；空間複雜度：O(1)。

import sys


def prime_factor_sum(number: int) -> int:
    result = 0

    while number % 2 == 0:
        result += 2
        number //= 2

    factor = 3
    while factor * factor <= number:
        while number % factor == 0:
            result += factor
            number //= factor
        factor += 2

    if number > 1:
        result += number

    return result


def main() -> None:
    values = list(map(int, sys.stdin.buffer.read().split()))
    if not values:
        return

    answers = [str(prime_factor_sum(number)) for number in values[1:values[0] + 1]]
    sys.stdout.write("\n".join(answers))


if __name__ == "__main__":
    main()
