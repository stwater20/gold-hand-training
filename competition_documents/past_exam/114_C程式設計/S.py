# 核心演算法：Kruskal 最小生成樹。先加總所有邊權重，再依權重排序；
# 用並查集選出不形成環的邊。最大可節省費用 = 全部邊總和 - MST 權重。
# 每組時間複雜度：O(n log n)，n 為邊數；空間複雜度：O(m + n)。

import sys


def main() -> None:
    data = iter(map(int, sys.stdin.buffer.read().split()))
    try:
        test_count = next(data)
    except StopIteration:
        return

    answers = []

    for _ in range(test_count):
        vertex_count = next(data)
        edge_count = next(data)
        edges = []
        total_weight = 0

        for _ in range(edge_count):
            start = next(data)
            end = next(data)
            weight = next(data)
            edges.append((weight, start, end))
            total_weight += weight

        edges.sort()

        # parent[root] 儲存負的集合大小；非根節點則儲存父節點編號。
        parent = [-1] * vertex_count

        def find(vertex: int) -> int:
            # 路徑折半，讓後續查找接近常數時間。
            while parent[vertex] >= 0:
                if parent[parent[vertex]] >= 0:
                    parent[vertex] = parent[parent[vertex]]
                vertex = parent[vertex]
            return vertex

        mst_weight = 0
        selected_edges = 0

        for weight, start, end in edges:
            root_start = find(start)
            root_end = find(end)
            if root_start == root_end:
                continue

            # 以集合大小合併：較小的樹接到較大的樹下。
            if parent[root_start] > parent[root_end]:
                root_start, root_end = root_end, root_start
            parent[root_start] += parent[root_end]
            parent[root_end] = root_start

            mst_weight += weight
            selected_edges += 1
            if selected_edges == vertex_count - 1:
                break

        answers.append(str(total_weight - mst_weight))

    sys.stdout.write("\n".join(answers))


if __name__ == "__main__":
    main()
