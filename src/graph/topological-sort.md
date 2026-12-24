---
tags:
  - Translated
---

# 拓扑排序

拓扑排序是有向无环图（DAG）的顶点线性序列。若存在边 \(u\to v\)，那么在拓扑序中 \(u\) 必须出现在 \(v\) 之前。

拓扑排序并不一定唯一。若图中存在有向环，则不存在拓扑序列。

## Kahn 算法：基于入度

首先统计每个顶点的入度。把所有入度为零的顶点加入队列，随后反复取出一个顶点，将它加入答案，并删除它的所有出边。

删除边 \(u\to v\) 时，将 \(v\) 的入度减一；若入度降为零，则把 \(v\) 加入队列。

## 实现

~~~cpp
vector<int> topological_sort(const vector<vector<int>>& adj) {
    int n = (int)adj.size();
    vector<int> indeg(n, 0);

    for (int v = 0; v < n; ++v)
        for (int u : adj[v])
            ++indeg[u];

    queue<int> q;
    for (int v = 0; v < n; ++v)
        if (indeg[v] == 0)
            q.push(v);

    vector<int> order;
    while (!q.empty()) {
        int v = q.front();
        q.pop();
        order.push_back(v);

        for (int u : adj[v]) {
            if (--indeg[u] == 0)
                q.push(u);
        }
    }

    if ((int)order.size() != n)
        return {}; // 图中存在有向环
    return order;
}
~~~

若返回空数组，表示不存在拓扑序。不过要注意：空图本身也有合法的空拓扑序，实际工程实现可另外返回一个布尔值区分“空图”和“检测到环”。

## DFS 方法

也可以使用 DFS。顶点完成所有后继的搜索后加入结果数组，最后将数组反转。若 DFS 遇到当前递归路径上的顶点，则说明存在环。

## 复杂度

Kahn 算法中，每个顶点入队、出队一次，每条边处理一次：

- 时间复杂度：\(O(V+E)\)；
- 空间复杂度：\(O(V)\)，不计图存储。

## 应用

拓扑排序常用于课程先修关系、任务依赖、编译构建顺序、DAG 最短路/最长路，以及判断有向图是否无环。

## 相关算法

- [强连通分量](strongly-connected-components.md)
- [图上的博弈](../game_theory/games_on_graphs.md)
