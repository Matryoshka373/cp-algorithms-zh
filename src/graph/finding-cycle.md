---
tags:
  - Translated
---

# 检测图中的环并恢复一条环

给定有向图或无向图，判断是否存在环；若存在，恢复任意一条环。深度优先搜索可以在线性时间内解决。

## 有向图：三色 DFS

将顶点分为三种颜色：
- 白色：尚未访问；
- 灰色：正在当前 DFS 递归路径上；
- 黑色：已经完成搜索。

若 DFS 从顶点 \(v\) 沿边走到一个灰色顶点 \(u\)，说明当前递归路径中已经包含 \(u\)，因此发现了一个有向环。

维护 parent 数组，若回边为 \(v\to u\)，就从 \(v\) 沿 parent 回溯到 \(u\)，即可恢复环。

~~~cpp
vector<vector<int>> adj;
vector<int> color, parent;
int cycle_start = -1, cycle_end = -1;

bool dfs(int v) {
    color[v] = 1;
    for (int u : adj[v]) {
        if (color[u] == 0) {
            parent[u] = v;
            if (dfs(u)) return true;
        } else if (color[u] == 1) {
            cycle_start = u;
            cycle_end = v;
            return true;
        }
    }
    color[v] = 2;
    return false;
}
~~~

找到环后，从 cycle_end 沿 parent 回溯至 cycle_start，再反转路径，并在末尾补上起点。

## 无向图

无向图中，DFS 总会看到刚刚经过的父边，因此不能把“访问到已访问顶点”直接当成环。应跳过父边，再检查是否遇到其他已访问顶点。

若图允许平行边，应使用边编号跳过父边，而不只是跳过父顶点；否则两条连接同一对顶点的平行边可能被漏判为长度为 2 的环。

## 复杂度

每个顶点和每条边最多处理常数次：
- 时间复杂度：\(O(V+E)\)；
- 空间复杂度：\(O(V+E)\)。

递归深度最坏可能达到 \(O(V)\)，若图很大，可以使用显式栈实现 DFS。

## 相关算法

- [深度优先搜索](depth-first-search.md)
- [拓扑排序](topological-sort.md)
- [强连通分量](strongly-connected-components.md)
