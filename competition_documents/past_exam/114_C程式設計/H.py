# 核心演算法：直接用集合記錄玩家 1 會獲勝的四種有向組合。
# 若組合在集合中輸出 1，反向組合在集合中輸出 2，其他情況輸出 0。
# 時間複雜度：O(1)；空間複雜度：O(1)。

import sys


def main() -> None:
    choices = sys.stdin.buffer.readline().decode().split()
    if len(choices) < 2:
        return

    player1, player2 = choices
    winning_pairs = {("B", "T"), ("T", "C"), ("C", "W"), ("W", "B")}

    if (player1, player2) in winning_pairs:
        print(1)
    elif (player2, player1) in winning_pairs:
        print(2)
    else:
        print(0)


if __name__ == "__main__":
    main()
