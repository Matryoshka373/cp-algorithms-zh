---
tags:
  - Translated
---

# 点分治（Centroid Decomposition）

点分治是树上的分治算法。它反复寻找当前树连通块的重心，删除重心后对剩余连通块递归处理，常用于树上路径计数、距离查询和路径性质统计。

## 树的重心

若删除顶点 \(c\) 后，所有连通块的大小都不超过原树顶点数的一半，则称 \(c\) 为树的重心。

任意一棵树至少有一个重心，最多有两个；若有两个，它们必定相邻。

## 分治性质

删除重心后，每个剩余连通块的大小至多为原来的 \(1/2\)。因此递归深度为 \(O(\log n)\)。

任意一条树上路径，要么经过当前重心，要么完全位于删除重心后某个连通块中。因此可以先统计经过重心的路径，再对各连通块递归统计不经过当前重心的路径。

## 找重心

先 DFS 计算当前未删除分量的子树大小。对于顶点 \(v\)，令：

\[
mx(v)=\max\left(n-sz[v],\max_{u\text{ 为子节点}}sz[u]\right)
\]

若 \(mx(v)\le n/2\)，则 \(v\) 是重心。

## 实现框架

~~~cpp
vector<vector<int>> adj;
vector<int> sz;
vector<bool> removed;

int calc_size(int v, int p) {
    sz[v] = 1;
    for (int u : adj[v]) {
        if (u == p || removed[u]) continue;
        sz[v] += calc_size(u, v);
    }
    return sz[v];
}

int find_centroid(int v, int p, int total) {
    for (int u : adj[v]) {
        if (u == p || removed[u]) continue;
        if (sz[u] > total / 2)
            return find_centroid(u, v, total);
    }
    return v;
}

void decompose(int entry) {
    int total = calc_size(entry, -1);
    int c = find_centroid(entry, -1, total);

    // 在这里处理所有经过重心 c 的路径或查询
    removed[c] = true;

    for (int u : adj[c])
        if (!removed[u])
            decompose(u);
}
~~~

## 常见用法

例如统计距离不超过 \(K\) 的点对：
1. 找到当前分量的重心 \(c\)；
2. 收集 \(c\) 到各子树节点的距离；
3. 统计跨不同子树、且路径经过 \(c\) 的点对；
4. 递归处理每个子树。

统计时通常先把所有距离放在一起计数，再减去同一子树内部的点对，避免重复。

## 复杂度

每层处理所有顶点一次，递归深度为 \(O(\log n)\)，常见总时间复杂度为 \(O(n\log n)\)，具体取决于每层路径统计操作。

## 相关算法

- [树上重链剖分](hld.md)
- [倍增 LCA](lca_binary_lifting.md)
