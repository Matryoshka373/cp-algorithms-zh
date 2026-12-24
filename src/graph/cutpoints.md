---
tags:
  - Translated
---

# 割点：在 \(O(V+E)\) 时间内寻找

在无向图中，若删除顶点 \(v\) 及其关联边后，连通分量数量增加，则称 \(v\) 为割点（articulation point）。

可以通过一次 DFS 和 low 值在线性时间内找出所有割点。

## DFS 时间戳与 low 值

记录：
- \(tin[v]\)：顶点 \(v\) 首次被访问的时间戳；
- \(low[v]\)：从 \(v\) 的 DFS 子树出发，沿树边向下，再至多使用一条返祖边，能够到达的最小时间戳。

对 DFS 树边 \(v\to u\)，回溯时执行：

\[
low[v]=\min(low[v],low[u])
\]

若存在子节点 \(u\) 满足：

\[
low[u]\ge tin[v]
\]

则删除 \(v\) 后，\(u\) 的子树无法连接到 \(v\) 的祖先，因此 \(v\) 是割点。

DFS 根需要单独处理：只有当根在 DFS 树中至少有两个子节点时，它才是割点。

## 实现

~~~cpp
vector<vector<int>> adj;
vector<int> tin, low;
vector<bool> is_cut;
int timer;

void dfs_cut(int v, int parent_edge = -1) {
    tin[v] = low[v] = timer++;
    int children = 0;

    for (auto [to, id] : adj_edges[v]) {
        if (id == parent_edge) continue;

        if (tin[to] != -1) {
            low[v] = min(low[v], tin[to]);
        } else {
            ++children;
            dfs_cut(to, id);
            low[v] = min(low[v], low[to]);

            if (parent_edge != -1 && low[to] >= tin[v])
                is_cut[v] = true;
        }
    }

    if (parent_edge == -1 && children > 1)
        is_cut[v] = true;
}
~~~

这里 adj_edges[v] 中每项存储邻接点和无向边编号。使用边编号跳过父边，可以正确处理平行边。若使用普通邻接表且保证无平行边，也可以用父顶点编号。

对每个尚未访问的顶点启动 DFS，即可处理非连通图。

## 复杂度

每个顶点与每条边只处理常数次：
- 时间复杂度：\(O(V+E)\)；
- 空间复杂度：\(O(V+E)\)。

## 与桥的区别

桥是删除后会增加连通分量数量的边；割点是删除后会增加连通分量数量的顶点。二者都使用 tin/low，但判定条件不同：
- 桥：\(low[u]>tin[v]\)；
- 非根割点：存在子节点 \(u\) 满足 \(low[u]\ge tin[v]\)；
- 根割点：DFS 子节点数大于 1。

## 相关算法

- [桥与割点综合算法](bridge-searching.md)
- [在线维护桥](bridge-searching-online.md)
