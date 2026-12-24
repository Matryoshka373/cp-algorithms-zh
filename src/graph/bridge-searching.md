---
tags:
  - Translated
---

# 桥与割点

在无向图中，**桥（bridge）**是指删除后会使连通分量数量增加的边；**割点（articulation point）**是指删除后会使连通分量数量增加的顶点。

两者都可以通过一次深度优先搜索，在 \(O(n+m)\) 时间内求出。

## DFS 时间戳与 low 值

对 DFS 树中的顶点 \(v\)，记录：

- \(tin[v]\)：顶点首次被访问的时间戳；
- \(low[v]\)：从 \(v\) 出发，沿 DFS 树边向下走若干步，再至多使用一条返祖边，能够到达的最小时间戳。

若 \(u\) 是 \(v\) 的 DFS 子节点，则：

\[
low[v]=\min(low[v],low[u])
\]

若 \(v\) 通过非树边连接到一个祖先 \(to\)，则：

\[
low[v]=\min(low[v],tin[to])
\]

## 桥的判定

对于 DFS 树边 \(v\to u\)，若：

\[
low[u]>tin[v]
\]

则 \(u\) 的子树无法通过返祖边到达 \(v\) 或更早的祖先，删除边 \((v,u)\) 就会切断这棵子树，因此它是桥。

注意图中可能存在平行边，所以实现时应跳过父边的**边编号**，而不能只跳过父顶点。

## 割点的判定

若 \(v\) 不是 DFS 根，并且存在一个子节点 \(u\) 满足：

\[
low[u]\ge tin[v]
\]

那么删除 \(v\) 后，子树 \(u\) 无法连接到 \(v\) 的祖先，因此 \(v\) 是割点。

若 \(v\) 是 DFS 根，则需要至少有两个 DFS 树子节点，才是割点。

## 实现

~~~cpp
struct Edge {
    int to, id;
};

vector<vector<Edge>> adj;
vector<int> tin, low;
vector<bool> is_bridge, is_cut;
int timer;

void dfs(int v, int parent_edge = -1) {
    tin[v] = low[v] = timer++;
    int children = 0;

    for (auto e : adj[v]) {
        int to = e.to;
        if (e.id == parent_edge) continue;

        if (tin[to] == -1) {
            ++children;
            dfs(to, e.id);
            low[v] = min(low[v], low[to]);

            if (low[to] > tin[v])
                is_bridge[e.id] = true;

            if (parent_edge != -1 && low[to] >= tin[v])
                is_cut[v] = true;
        } else {
            low[v] = min(low[v], tin[to]);
        }
    }

    if (parent_edge == -1 && children > 1)
        is_cut[v] = true;
}
~~~

对每个未访问顶点启动 DFS，即可处理非连通图。初始化 tin 为 -1，并按输入边编号初始化 is_bridge。

## 复杂度

- 时间复杂度：\(O(n+m)\)；
- 空间复杂度：\(O(n+m)\)，包括邻接表与 DFS 辅助数组。

## 相关算法

- [深度优先搜索](depth-first-search.md)
- [强连通分量](strongly-connected-components.md)
