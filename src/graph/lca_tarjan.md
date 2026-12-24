---
tags:
  - Translated
---

# 最近公共祖先：Tarjan 离线算法

给定一棵树，以及 \(m\) 个查询 \((u,v)\)，求每对顶点的最近公共祖先（LCA）。

Tarjan 离线算法假设所有查询事先已知，可以在一次 DFS 中配合并查集回答全部查询，时间复杂度为：

\[
O((n+m)\alpha(n))
\]

## 核心思想

DFS 处理顶点 \(v\) 时，先把 \(v\) 建立为一个独立的并查集集合，并令：

\[
ancestor[find(v)]=v
\]

递归处理完子节点 \(u\) 后，把 \(u\) 所在集合与 \(v\) 合并，并重新设置：

\[
ancestor[find(v)]=v
\]

当顶点 \(v\) 的所有子树处理完毕后，将它标记为已完成。此时若查询 \((v,u)\) 的另一端 \(u\) 已经完成，那么：

\[
LCA(v,u)=ancestor[find(u)]
\]

## 实现

~~~cpp
struct DSU {
    vector<int> p, sz;
    explicit DSU(int n) : p(n), sz(n, 1) {
        iota(p.begin(), p.end(), 0);
    }

    int find(int v) {
        return p[v] == v ? v : p[v] = find(p[v]);
    }

    void unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return;
        if (sz[a] < sz[b]) swap(a, b);
        p[b] = a;
        sz[a] += sz[b];
    }
};

vector<vector<int>> adj;
vector<vector<pair<int, int>>> queries;
vector<int> ancestor, answer;
vector<bool> black;
DSU* dsu;

void dfs_lca(int v, int parent) {
    ancestor[dsu->find(v)] = v;

    for (int u : adj[v]) {
        if (u == parent) continue;
        dfs_lca(u, v);
        dsu->unite(v, u);
        ancestor[dsu->find(v)] = v;
    }

    black[v] = true;
    for (auto [other, id] : queries[v]) {
        if (black[other])
            answer[id] = ancestor[dsu->find(other)];
    }
}
~~~

初始化时，对每个查询 \((u,v)\) 同时将 \((v,id)\) 加入 queries[u]，将 \((u,id)\) 加入 queries[v]。从树根调用 dfs_lca 即可。自查询 \((u,u)\) 也能正确回答。

## 为什么是离线算法？

算法在某个查询的另一端完成 DFS 后才回答它，因此所有查询必须提前存储。若查询在线到达，不能直接使用这一流程。

## 复杂度

- DFS 与并查集合并：\(O(n\alpha(n))\)；
- 每个查询处理两次：\(O(m\alpha(n))\)；
- 总复杂度：\(O((n+m)\alpha(n))\)；
- 空间复杂度：\(O(n+m)\)。

## 相关算法

- [倍增 LCA](lca_binary_lifting.md)
- [重链剖分](hld.md)
- [并查集](../data_structures/disjoint_set_union.md)
