---
tags:
  - 已翻译
e_maxx_link: dijkstra
---

# Dijkstra 最短路算法

**Dijkstra 算法**用于求解边权非负的有向图或无向图中，从单个源点 (s) 到其他所有顶点的最短距离。它是经典的单源最短路径算法。

使用邻接表和二叉堆（优先队列）的实现，时间复杂度通常为 (O((n+m)\log n))，其中 (n) 为顶点数，(m) 为边数。

## 算法思想

维护数组 (d[v])，表示当前已知的从源点 (s) 到顶点 (v) 的最短距离估计。初始化：

[
d[s]=0,qquad d[v]=+\inftyquad(v\ne s).
]

每次从尚未确定最短距离的顶点中，选取 (d[v]) 最小的顶点，将其距离确定下来，然后尝试用它更新所有出边指向的顶点。

对边 ((v,u))，边权为 (w)，执行**松弛**：

[
d[u]\leftarrow\min(d[u],d[v]+w).
]

由于所有边权非负，当前距离最小的未确定顶点不可能再通过其他未确定顶点得到更短路径，因此可以安全地确定其最短距离。

## 优先队列实现

```cpp
using pii = pair<long long, int>;
const long long INF = (1LL << 60);

vector<vector<pair<int, int>>> adj(n); // {to, weight}
vector<long long> dist(n, INF);
vector<int> parent(n, -1);

priority_queue<pii, vector<pii>, greater<pii>> pq;
dist[s] = 0;
pq.push({0, s});

while (!pq.empty()) {
    auto [d, v] = pq.top();
    pq.pop();

    // 丢弃优先队列中的过期状态
    if (d != dist[v])
        continue;

    for (auto [to, w] : adj[v]) {
        if (dist[to] > dist[v] + w) {
            dist[to] = dist[v] + w;
            parent[to] = v;
            pq.push({dist[to], to});
        }
    }
}
```

优先队列中可能保留同一顶点的旧距离，因此弹出时要检查它是否仍等于当前的 `dist[v]`。不相等则说明该状态已经过期，应跳过。

## 恢复最短路径

每次成功松弛时令 `parent[to] = v`，即可记录最短路径树中的前驱。若目标点 (t) 可达，从 (t) 不断沿 `parent` 回溯到 (s)，再将得到的序列反转，即为一条最短路径。

## 复杂度与适用条件

- 邻接表 + 二叉堆：(O((n+m)\log n))。
- 邻接矩阵 + 线性寻找最小距离顶点：(O(n^2))。
- 空间复杂度：(O(n+m))。

**重要限制：Dijkstra 要求所有边权非负。** 若存在负权边，算法的贪心确定过程不再可靠，应考虑 Bellman–Ford 等算法。若图中有不可达顶点，其距离会保持为无穷大。
