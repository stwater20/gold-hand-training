# 核心演算法：先用 Miller-Rabin 判斷 N 是否為質數；若是，再反轉十進位數字，
# 判斷反轉值是否為「不同的質數」。題目 N < 10^9，所用底數可做確定性判斷。
# 每次質數測試約 O(log N) 次模乘；空間複雜度：O(1)。

import sys


def is_prime(number: int) -> bool:
    if number < 2:
        return False

    small_primes = (2, 3, 5, 7, 11)
    for prime in small_primes:
        if number % prime == 0:
            return number == prime

    # 將 number - 1 寫成 odd_part * 2^power，其中 odd_part 是奇數。
    odd_part = number - 1
    power = 0
    while odd_part % 2 == 0:
        odd_part //= 2
        power += 1

    for base in small_primes:
        if base >= number:
            continue
        value = pow(base, odd_part, number)
        if value == 1 or value == number - 1:
            continue

        for _ in range(power - 1):
            value = value * value % number
            if value == number - 1:
                break
        else:
            return False

    return True


def main() -> None:
    values = list(map(int, sys.stdin.buffer.read().split()))
    if not values:
        return

    answers = []
    for number in values[1:values[0] + 1]:
        if not is_prime(number):
            answers.append(f"{number} is not a prime number.")
            continue

        reversed_number = int(str(number)[::-1])
        if reversed_number != number and is_prime(reversed_number):
            answers.append(f"{number} is an emirp number.")
        else:
            answers.append(f"{number} is a prime number.")

    sys.stdout.write("\n".join(answers))


if __name__ == "__main__":
    main()
