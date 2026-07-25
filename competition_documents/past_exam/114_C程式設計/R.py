# 核心演算法：動態規劃。dp[j] 表示走到目前列第 j 格的最小消耗，
# 轉移為目前格消耗 + min(由上方到達, 由左方到達)。使用一維陣列節省空間。
# 時間複雜度：O(NM)；空間複雜度：O(M)。

import sys


def main() -> None:
    values = list(map(int, sys.stdin.buffer.read().split()))
    if not values:
        return

    row_count, column_count = values[0], values[1]
    infinity = 10**30
    dp = [infinity] * column_count
    index = 2

    for row in range(row_count):
        for column in range(column_count):
            cost = values[index]
            index += 1

            if row == 0 and column == 0:
                dp[column] = cost
            elif column == 0:
                # 第一欄只能從上方到達。
                dp[column] += cost
            else:
                dp[column] = min(dp[column], dp[column - 1]) + cost

    print(dp[-1])


if __name__ == "__main__":
    main()
