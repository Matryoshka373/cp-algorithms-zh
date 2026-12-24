---
tags:
  - 已翻译
e_maxx_link: bfs
---

# 广度优先搜索（BFS）

**广度优先搜索**（Breadth-First Search，BFS）是图遍历的基础算法。它从起点开始，按与起点的距离由近及远访问顶点。

对于无权图，BFS 求得的起点到各可达顶点的路径具有最少边数，即无权最短路。使用邻接表时，时间复杂度为 (O(n+m))，其中 (n) 为顶点数，(m) 为边数。

## 算法思想

使用队列维护已经发现、等待处理的顶点：

1. 将起点 (s) 入队，并标记为已访问。
2. 每次取出队首顶点 (v)，遍历它的所有邻接点 (u)。
3. 若 (u) 尚未访问，则标记它、记录距离和前驱，并将其入队。
4. 队列为空时结束。

必须在**入队时**标记访问状态，避免同一顶点被重复加入队列。

## 实现

```cpp
vector<vector<int>> adj(n);
vector<int> dist(n, -1), parent(n, -1);
queue<int> q;

dist[s] = 0;
q.push(s);

while (!q.empty()) {
    int v = q.front();
    q.pop();

    for (int u : adj[v]) {
        if (dist[u] == -1) {
            dist[u] = dist[v] + 1;
            parent[u] = v;
            q.push(u);
        }
    }
}
```

若 `dist[u] == -1`，说明从起点无法到达 (u)。否则 `dist[u]` 就是最短距离，`parent[u]` 保存最短路径上 (u) 的前驱。

## 恢复路径

```cpp
vector<int> path;
if (dist[t] != -1) {
    for (int v = t; v != -1; v = parent[v])
        path.push_back(v);
    reverse(path.begin(), path.end());
}
```

## 常见应用

- 无权图单源最短路。
- 无向图连通分量划分：对尚未访问的顶点依次启动 BFS。
- 求最少操作次数：将状态视为顶点，将一次操作视为边。
- 求最短环、最短路上的顶点或边。
- 边权仅为 0 或 1 时，可使用双端队列优化为 0-1 BFS。

**注意：** 普通 BFS 不适用于一般非负权图的最短路；边权不同且不局限于 0/1 时，通常使用 Dijkstra 等算法。
