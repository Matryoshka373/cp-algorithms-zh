---
tags:
  - Translated
---

# 最近公共祖先：倍增算法（Binary Lifting）

给定一棵以根节点 \(root\) 为根的树，顶点 \(u,v\) 的最近公共祖先（Lowest Common Ancestor，LCA）是同时为二者祖先、且深度最大的顶点。

倍增算法通过预处理每个顶点向上跳 \(2^k\) 步到达的祖先，将单次 LCA 查询降为 \(O(\log n)\)。

## 预处理祖先表

定义：

\[
up[v][k]=\text{顶点 }v\text{ 向上跳 }2^k\text{ 条边到达的祖先}
\]

基础情况：

\[
up[v][0]=parent[v]
\]

递推：

\[
up[v][k]=up[up[v][k-1]][k-1]
\]

同时通过 DFS/BFS 计算每个顶点的深度 depth[v]。

## 查询过程

首先让两个顶点深度相同。若深度差的二进制表示中第 \(k\) 位为 1，就将较深顶点向上跳 \(2^k\) 步。

若此时两个顶点相同，该顶点就是 LCA。

否则从最大的 \(k\) 开始向下枚举：若 \(up[u][k]\ne up[v][k]\)，就同时把两个顶点向上跳 \(2^k\) 步。最终二者的父节点就是 LCA。

## 实现

~~~cpp
int n, LOG;
vector<vector<int>> adj, up;
vector<int> depth;

void dfs(int v, int p) {
    up[v][0] = p;
    for (int k = 1; k < LOG; ++k)
        up[v][k] = up[up[v][k - 1]][k - 1];

    for (int u : adj[v]) {
        if (u == p) continue;
        depth[u] = depth[v] + 1;
        dfs(u, v);
    }
}

int lca(int u, int v) {
    if (depth[u] < depth[v])
        swap(u, v);

    int diff = depth[u] - depth[v];
    for (int k = LOG - 1; k >= 0; --k)
        if (diff >> k & 1)
            u = up[u][k];

    if (u == v) return u;

    for (int k = LOG - 1; k >= 0; --k) {
        if (up[u][k] != up[v][k]) {
            u = up[u][k];
            v = up[v][k];
        }
    }
    return up[u][0];
}
~~~

需要预先设置一个根节点，并令根节点的父亲为它自身，这样祖先表访问越过根的结果仍然是根。LOG 应满足 \(2^{LOG}>n\)。

## 复杂度

- 预处理：\(O(n\log n)\)；
- 单次查询：\(O(\log n)\)；
- 空间复杂度：\(O(n\log n)\)。

## 应用

LCA 常用于树上距离、路径信息合并、树上差分、虚树构建以及查询两点路径上的公共祖先。

无权树上两点距离可以通过：

\[
dist(u,v)=depth[u]+depth[v]-2depth[LCA(u,v)]
\]

计算。

## 相关算法

- [树上重链剖分](hld.md)
