---
tags:
  - Translated
---

# 二分图最大匹配：Kuhn 算法

二分图的顶点可以划分为左右两个集合 \(L,R\)，所有边都连接左右两侧。匹配是一个边集合，其中任意两条边都不共享端点。最大匹配要求匹配边数尽可能多。

Kuhn 算法通过不断寻找增广路，求出二分图最大匹配。

## 增广路

交替路径是指未匹配边、已匹配边交替出现的路径。若一条交替路径的两个端点都未匹配，则称它为增广路。

沿增广路翻转边的匹配状态后，匹配边数会增加一。因此，只要还能找到增广路，就可以继续增加匹配规模。

## DFS 寻找增广路

依次尝试让左侧每个顶点匹配。对于左侧顶点 \(v\)，枚举所有相邻的右侧顶点 \(u\)：
- 若 \(u\) 尚未匹配，则直接将它匹配给 \(v\)；
- 若 \(u\) 已匹配给另一个左侧顶点，则递归尝试为原匹配顶点寻找新的匹配对象；
- 若递归成功，就把 \(u\) 改为匹配给 \(v\)。

每轮 DFS 使用 visited 数组，防止在一次增广搜索中重复访问右侧顶点。

## 实现

~~~cpp
vector<vector<int>> adj;
vector<int> mt;
vector<bool> used;

bool try_kuhn(int v) {
    if (used[v]) return false;
    used[v] = true;

    for (int u : adj[v]) {
        if (mt[u] == -1 || try_kuhn(mt[u])) {
            mt[u] = v;
            return true;
        }
    }
    return false;
}

int maximum_matching(int n_left, int n_right) {
    mt.assign(n_right, -1);
    int matching = 0;

    for (int v = 0; v < n_left; ++v) {
        used.assign(n_left, false);
        if (try_kuhn(v))
            ++matching;
    }
    return matching;
}
~~~

邻接表 adj 只保存左侧顶点到右侧顶点的边。mt[u] 表示与右侧顶点 u 匹配的左侧顶点；-1 表示未匹配。

## 复杂度

朴素 Kuhn 算法的时间复杂度为 \(O(VE)\)，空间复杂度为 \(O(V+E)\)。对于规模较大的二分图，可以考虑 Hopcroft–Karp 算法，将复杂度改善为 \(O(E\sqrt V)\)。

## 相关算法

- [网络最大流与最小割](flow.md)
- [Dinic 最大流算法](dinic.md)
