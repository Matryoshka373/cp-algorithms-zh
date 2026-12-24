---
tags:
  - Translated
---

# 0-1 BFS

0-1 BFS 用于求解边权只有 \(0\) 或 \(1\) 的图上的单源最短路。它是 Dijkstra 算法在特殊边权条件下的优化版本。

普通 BFS 适用于所有边权相同的图；若边权只可能为 \(0\) 或 \(1\)，可以利用双端队列进一步优化。

## 核心思想

Dijkstra 使用优先队列维护当前距离最小的顶点。对于 0-1 图，队列中的候选距离具有特殊结构：

- 经过权值为 \(0\) 的边，距离不变；
- 经过权值为 \(1\) 的边，距离增加 \(1\)。

因此不需要通用优先队列，只需使用双端队列 deque：

- 松弛一条权值为 \(0\) 的边时，把新顶点加入队首；
- 松弛一条权值为 \(1\) 的边时，把新顶点加入队尾。

这使得距离较小的状态优先处理，同时保持操作的常数时间。

## 实现

假设图使用邻接表存储，每条边表示为目标顶点和边权的二元组。

~~~cpp
const int INF = 1'000'000'000;

vector<int> zero_one_bfs(
    int s,
    const vector<vector<pair<int, int>>>& adj
) {
    int n = (int)adj.size();
    vector<int> d(n, INF);
    deque<int> q;

    d[s] = 0;
    q.push_front(s);

    while (!q.empty()) {
        int v = q.front();
        q.pop_front();

        for (auto [u, w] : adj[v]) {
            if (d[v] + w < d[u]) {
                d[u] = d[v] + w;
                if (w == 0)
                    q.push_front(u);
                else
                    q.push_back(u);
            }
        }
    }
    return d;
}
~~~

这里的边权必须确实只有 \(0\) 和 \(1\)。若边权包含其他非负整数，应使用 Dijkstra 等一般算法。

## 正确性直觉

队列始终优先处理当前距离较小的候选顶点。距离为 \(d\) 的顶点通过零权边产生的状态仍为 \(d\)，被放到队首；通过一权边产生的状态为 \(d+1\)，被放到队尾。因此队列的处理顺序与 Dijkstra 的最小距离优先原则一致。

## 复杂度

每条边在其起点被处理时检查一次，每个顶点在距离改善时可能被重新加入双端队列。对 0-1 BFS，可得到 \(O(n+m)\) 的时间复杂度和 \(O(n+m)\) 的图存储空间。

## 相关算法

- [广度优先搜索（BFS）](breadth-first-search.md)：无权图最短路。
- [Dijkstra 单源最短路](dijkstra.md)：非负权图最短路。
- [稀疏图上的 Dijkstra](dijkstra_sparse.md)：利用堆或有序集合优化。
