---
tags:
  - Translated
---

# 0-1 BFS

0-1 BFS 用于边权只有 \(0\) 或 \(1\) 的图上的单源最短路。它可以把普通 Dijkstra 的优先队列替换为双端队列，从而在线性时间内求出所有最短距离。

## 核心思想

Dijkstra 每次取出当前距离最小的顶点。对于 0/1 权图，从顶点 \(v\) 出发：
- 若边权为 \(0\)，新距离不变，应优先处理；
- 若边权为 \(1\)，新距离增加一，应放到稍后处理。

因此使用 deque：
- 松弛边权为 \(0\) 的边时，将目标顶点 push_front；
- 松弛边权为 \(1\) 的边时，将目标顶点 push_back。

## 实现

~~~cpp
vector<int> zero_one_bfs(
    int n, const vector<vector<pair<int, int>>>& adj, int source
) {
    const int INF = 1e9;
    vector<int> dist(n, INF);
    deque<int> dq;

    dist[source] = 0;
    dq.push_front(source);

    while (!dq.empty()) {
        int v = dq.front();
        dq.pop_front();

        for (auto [to, w] : adj[v]) {
            if (dist[to] > dist[v] + w) {
                dist[to] = dist[v] + w;
                if (w == 0)
                    dq.push_front(to);
                else
                    dq.push_back(to);
            }
        }
    }
    return dist;
}
~~~

## 正确性直觉

双端队列中的候选距离按非降顺序处理：当前顶点距离为 \(d\)，经零权边得到的状态距离仍为 \(d\)，被放到队首；经单位权边得到的距离为 \(d+1\)，被放到队尾。因此与 Dijkstra 的贪心顺序一致。

实现假设所有边权确实只可能为 0 或 1。若边权为任意非负数，应使用 Dijkstra。

## 复杂度

每条边在成功松弛时会触发常数次队列操作。对于 0/1 权图，算法时间复杂度为 \(O(V+E)\)，空间复杂度为 \(O(V)\)（不计输入邻接表）。

## 相关算法

- [Dijkstra 最短路](dijkstra.md)
- [Bellman–Ford](bellman_ford.md)
