---
tags:
  - Translated
---

# 最小生成树：Prim 算法

给定一个含 \(n\) 个顶点、\(m\) 条边的带权无向图，寻找一棵连接所有顶点且边权总和最小的生成树，称为**最小生成树（MST）**。

生成树是包含图中全部顶点的连通无环子图，因此恰好有 \(n-1\) 条边。只有原图连通时，生成树才存在。

## 算法思想

Prim 算法逐步扩展当前已经选中的顶点集合：

1. 任意选择一个起点，将它加入生成树；
2. 在所有连接“已选顶点”和“未选顶点”的边中，选择权值最小的一条；
3. 将这条边及其未选端点加入生成树；
4. 重复上述过程，直到所有顶点都被选中。

每次选取的都是横跨当前割的最小边。根据最小生成树的割性质，这条边是安全的，可以加入某棵最小生成树。

如果图不连通，算法无法选满 \(n\) 个顶点，说明不存在覆盖全部顶点的生成树。

## 稠密图实现：\(O(n^2)\)

对每个尚未选中的顶点 \(v\)，维护它连接到已选集合的最小边权 min_e[v]。每轮线性扫描所有顶点，找出 min_e 最小的顶点，再用新加入顶点的边更新其他顶点的最小连接边。

~~~cpp
const long long INF = (1LL << 60);

long long prim_dense(const vector<vector<long long>>& adj) {
    int n = (int)adj.size();
    vector<bool> selected(n, false);
    vector<long long> min_e(n, INF);
    vector<int> parent(n, -1);
    min_e[0] = 0;

    long long total = 0;
    for (int i = 0; i < n; ++i) {
        int v = -1;
        for (int j = 0; j < n; ++j) {
            if (!selected[j] &&
                (v == -1 || min_e[j] < min_e[v])) {
                v = j;
            }
        }

        if (v == -1 || min_e[v] == INF)
            return -1; // 图不连通

        selected[v] = true;
        total += min_e[v];

        for (int to = 0; to < n; ++to) {
            if (!selected[to] && adj[v][to] < min_e[to]) {
                min_e[to] = adj[v][to];
                parent[to] = v;
            }
        }
    }
    return total;
}
~~~

该实现使用邻接矩阵，时间复杂度为 \(O(n^2)\)，额外辅助空间为 \(O(n)\)。对于稠密图或完全图，往往比基于堆的实现更合适。

实现时需要约定矩阵中无边的表示方式，并避免把 INF 当作真实边权参与计算。若允许负权边，Prim 算法仍然适用。

## 稀疏图实现：\(O(m\log n)\)

对于稀疏图，可以使用邻接表和有序集合或优先队列。下面使用 set，维护每个未选顶点到已选集合的当前最小边。

~~~cpp
struct Edge {
    int to;
    int w;
};

long long prim_sparse(const vector<vector<Edge>>& adj) {
    int n = (int)adj.size();
    const int INF = 1'000'000'000;

    vector<int> best(n, INF);
    vector<int> parent(n, -1);
    vector<bool> selected(n, false);
    set<pair<int, int>> q;

    best[0] = 0;
    q.insert({0, 0});
    long long total = 0;

    for (int step = 0; step < n; ++step) {
        if (q.empty()) return -1; // 图不连通

        auto [w, v] = *q.begin();
        q.erase(q.begin());

        selected[v] = true;
        total += w;

        for (auto e : adj[v]) {
            int u = e.to;
            if (!selected[u] && e.w < best[u]) {
                q.erase({best[u], u});
                best[u] = e.w;
                parent[u] = v;
                q.insert({best[u], u});
            }
        }
    }
    return total;
}
~~~

对于每条边，最小连接边至多因它而改善一次；集合中的插入、删除和取最小值均为 \(O(\log n)\)。因此总时间复杂度为 \(O(m\log n)\)。

若用 priority_queue，也可以采用类似 Dijkstra 的惰性删除策略：新值直接入堆，出堆时检查是否过期。

## Prim 与 Kruskal

两种算法都能求最小生成树，但扩展方式不同：

- Prim 从一个顶点开始，始终选择连接已选集合和未选集合的最小边。
- Kruskal 按边权从小到大扫描，若一条边连接两个不同连通分量，就将其加入答案，通常结合并查集。

稠密图常用 \(O(n^2)\) 的 Prim；稀疏图常用堆优化 Prim 或 Kruskal。

## 复杂度总结

| 实现 | 时间复杂度 | 常见适用场景 |
|---|---:|---|
| 邻接矩阵 Prim | \(O(n^2)\) | 稠密图 |
| set / 堆优化 Prim | \(O(m\log n)\) | 稀疏图 |
| Kruskal + 并查集 | \(O(m\log m)\) | 稀疏图，边集易排序 |

## 相关算法

- [Kruskal 最小生成树](mst_kruskal.md)
- [并查集](../data_structures/disjoint_set_union.md)
