---
tags:
  - Translated
---

# 强连通分量（SCC）

在有向图中，如果两个顶点 \(u,v\) 可以互相到达，即存在 \(u\to v\) 的路径且存在 \(v\to u\) 的路径，则称它们强连通。

极大的强连通顶点集合称为**强连通分量（Strongly Connected Component，SCC）**。每个顶点恰好属于一个 SCC。

## Kosaraju 算法

Kosaraju 算法使用两次 DFS：

1. 在原图上进行 DFS，顶点完成搜索时加入数组 order；
2. 反转所有边，得到转置图；
3. 按 order 的逆序，在转置图上依次启动 DFS；
4. 每次 DFS 访问到的顶点构成一个 SCC。

第一轮 DFS 的完成时间顺序保证：在缩点后的 DAG 中，沿着出边方向处理时，能够先找到适合在转置图中完整遍历的分量。

## 实现

~~~cpp
vector<vector<int>> g, gr;
vector<bool> used;
vector<int> order, comp;

void dfs1(int v) {
    used[v] = true;
    for (int u : g[v])
        if (!used[u])
            dfs1(u);
    order.push_back(v);
}

void dfs2(int v, int c) {
    comp[v] = c;
    for (int u : gr[v])
        if (comp[u] == -1)
            dfs2(u, c);
}

int kosaraju(int n) {
    used.assign(n, false);
    order.clear();

    for (int v = 0; v < n; ++v)
        if (!used[v])
            dfs1(v);

    comp.assign(n, -1);
    reverse(order.begin(), order.end());

    int components = 0;
    for (int v : order) {
        if (comp[v] == -1)
            dfs2(v, components++);
    }
    return components;
}
~~~

构建转置图时，对原图中的每条边 \(v\to u\)，在转置图中加入 \(u\to v\)。

## 缩点 DAG

将每个 SCC 收缩为一个新顶点。若原图中存在跨越两个 SCC 的边，就在新图中连接对应分量。

缩点图一定是有向无环图。否则若缩点图存在有向环，环上的所有分量彼此可达，本应属于同一个强连通分量，与极大性矛盾。

缩点 DAG 常用于分析可达关系、依赖关系、2-SAT 以及图上的动态规划。

## 复杂度

每次 DFS 都只访问每个顶点和边常数次：

- 时间复杂度：\(O(n+m)\)；
- 空间复杂度：\(O(n+m)\)。

递归实现可能受调用栈深度限制。若顶点数很大，可以改用显式栈实现 DFS。

## 相关算法

- [拓扑排序](topological-sort.md)
- [2-SAT](2SAT.md)
- [深度优先搜索](depth-first-search.md)
