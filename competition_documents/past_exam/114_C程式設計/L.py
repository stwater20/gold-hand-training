# 核心演算法：Kadane 演算法。掃描每一天時，維護「以今天結尾的最大連續收益」，
# 若累積值變成負數就歸零，因為負的前綴不可能幫助後續區間。
# 每組時間複雜度：O(N)；空間複雜度：O(1)（不計輸入儲存）。

import sys


def main() -> None:
    values = iter(map(int, sys.stdin.buffer.read().split()))
    try:
        test_count = next(values)
    except StopIteration:
        return

    answers = []
    for _ in range(test_count):
        length = next(values)
        current_sum = 0
        best_sum = 0

        for _ in range(length):
            profit = next(values)
            current_sum = max(0, current_sum + profit)
            best_sum = max(best_sum, current_sum)

        if best_sum > 0:
            answers.append(f"The maximum winning streak is {best_sum}.")
        else:
            answers.append("Losing streak.")

    sys.stdout.write("\n".join(answers))


if __name__ == "__main__":
    main()
