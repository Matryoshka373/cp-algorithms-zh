---
tags:
  - Translated
---

# Prim 最小生成树算法

给定一个连通无向带权图，最小生成树（Minimum Spanning Tree，MST）是连接所有顶点、总边权最小的生成树。

Prim 算法从任意顶点开始，逐步把尚未加入生成树的顶点接入当前树。

## 贪心策略

维护一个已加入生成树的顶点集合 \(S\)。每一步选择一条连接 \(S\) 与 \(V\setminus S\) 的最小权边，把边的另一端顶点加入集合。

割性质保证：跨越任意一个顶点割的最小权边都属于某棵最小生成树。因此每一步选择当前最小跨割边是安全的。

## 优先队列实现

维护每个未访问顶点当前连接生成树的最小边权。用最小堆取出代价最小的候选边；若顶点尚未加入树，就接受该边并更新它的邻居。

~~~cpp
long long prim(const vector<vector<pair<int, int>>>& adj) {
    const long long INF = (1LL << 60);
    int n = (int)adj.size();

    vector<long long> best(n, INF);
    vector<bool> used(n, false);
    priority_queue<
        pair<long long, int>,
        vector<pair<long long, int>>,
        greater<pair<long long, int>>
    > pq;

    best[0] = 0;
    pq.push({0, 0});

    long long total = 0;
    int visited = 0;

    while (!pq.empty()) {
        auto [w, v] = pq.top();
        pq.pop();

        if (used[v]) continue;
        used[v] = true;
        ++visited;
        total += w;

        for (auto [to, cost] : adj[v]) {
            if (!used[to] && cost < best[to]) {
                best[to] = cost;
                pq.push({cost, to});
            }
        }
    }

    if (visited != n)
        return -1; // 原图不连通，不存在生成树
    return total;
}
~~~

该实现假设顶点编号从 0 到 n-1，图为无向图，邻接表中每条边都以两个方向存储。若边权可以为负数，Prim 仍然适用。

## 复杂度

使用二叉堆和邻接表时，时间复杂度为 \(O(E\log V)\)，空间复杂度为 \(O(V+E)\)。

对于稠密图，使用邻接矩阵和线性扫描选择下一个顶点，时间复杂度为 \(O(V^2)\)，有时比堆优化实现更简单。

## Prim 与 Kruskal

- Prim 从一个顶点开始，维护一棵逐渐扩展的树；
- Kruskal 将所有边排序，按权值从小到大尝试加入，并使用并查集避免形成环；
- 稀疏图通常适合 Kruskal 或堆优化 Prim；
- 稠密图可以考虑 \(O(V^2)\) 的 Prim。

## 相关算法

- [Kruskal 最小生成树](mst_kruskal.md)
- [并查集](../data_structures/disjoint_set_union.md)
