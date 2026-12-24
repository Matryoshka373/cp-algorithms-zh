---
tags:
  - Translated
---

# 无向图的强定向（Strong Orientation）

给一个无向图的每条边指定一个方向，使得到的有向图强连通，称为该无向图的强定向。

并非所有无向图都能强定向。Robbins 定理指出：一个无向图存在强定向，当且仅当它连通且没有桥。

## DFS 定向

对无向图进行 DFS：
- DFS 树边统一从父节点指向子节点；
- 非树边从 DFS 树中较深的端点指向较浅的祖先。

这样可以保证每条边只被定向一次。

为什么没有桥时得到的方向强连通？DFS 树边可以从根沿树边向下到达任意顶点；由于每条树边都不是桥，子树之外存在一条返祖边，可以沿返祖边向上，再通过 DFS 树继续到达祖先。因此每个顶点都能够回到根，图也就强连通。

## 实现框架

~~~cpp
struct Edge {
    int to, id;
};

vector<vector<Edge>> adj;
vector<int> tin, low;
vector<pair<int, int>> directed;
vector<bool> used;
int timer;

void dfs(int v, int parent_edge = -1) {
    tin[v] = low[v] = timer++;

    for (auto e : adj[v]) {
        if (e.id == parent_edge || used[e.id])
            continue;

        used[e.id] = true;
        int to = e.to;

        if (tin[to] == -1) {
            directed.push_back({v, to});
            dfs(to, e.id);
            low[v] = min(low[v], low[to]);
        } else {
            directed.push_back({v, to});
            low[v] = min(low[v], tin[to]);
        }
    }
}
~~~

对每个未访问顶点调用 DFS。若图不连通，不能得到整个图的强定向；若存在桥，则对应的 DFS 树边会满足 \(low[to]>tin[v]\)，算法可据此报告失败。

这段代码把每条无向边按首次遇到的方向记录。若需要完整判定，还应在 DFS 结束后检查所有顶点均被访问，并检查每条 DFS 树边均满足无桥条件。

## 复杂度

每个顶点与每条边只处理常数次：

- 时间复杂度：\(O(V+E)\)；
- 空间复杂度：\(O(V+E)\)。

## 相关算法

- [桥与割点](bridge-searching.md)
- [深度优先搜索](depth-first-search.md)
- [强连通分量](strongly-connected-components.md)
