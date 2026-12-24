---
tags:
  - Translated
---

# D'Esopo–Pape 最短路算法

D'Esopo–Pape 算法使用双端队列维护待处理顶点，求解单源最短路。它可以处理负权边，但不能正确处理可达负权环；其最坏时间复杂度可能达到指数级，因此不能把它当成具有可靠多项式上界的 Dijkstra 替代品。

## 三类顶点

维护三种状态：
- \(M_0\)：顶点已经处理过，但距离之后仍可能被改善；
- \(M_1\)：顶点目前位于双端队列中，等待处理；
- \(M_2\)：顶点尚未进入队列。

每次从队首取出顶点 \(u\)，标记为 \(M_0\)，并松弛所有出边 \(u\to v\)：
- 若 \(v\in M_2\)，更新距离并放到队尾；
- 若 \(v\in M_1\)，更新距离，但不重复入队；
- 若 \(v\in M_0\)，且距离被改善，则重新放到队首。

## 实现

~~~cpp
struct Edge {
    int to;
    long long w;
};

vector<vector<Edge>> adj;

void desopo_pape(int source,
                 vector<long long>& dist,
                 vector<int>& parent) {
    const long long INF = (1LL << 60);
    int n = (int)adj.size();

    // 0: M0，1: M1，2: M2
    vector<int> state(n, 2);
    deque<int> q;

    dist.assign(n, INF);
    parent.assign(n, -1);
    dist[source] = 0;
    state[source] = 1;
    q.push_back(source);

    while (!q.empty()) {
        int u = q.front();
        q.pop_front();
        state[u] = 0;

        for (const Edge& e : adj[u]) {
            int v = e.to;
            if (dist[u] != INF && dist[v] > dist[u] + e.w) {
                dist[v] = dist[u] + e.w;
                parent[v] = u;

                if (state[v] == 2) {
                    state[v] = 1;
                    q.push_back(v);
                } else if (state[v] == 0) {
                    state[v] = 1;
                    q.push_front(v);
                }
            }
        }
    }
}
~~~

## 复杂度与局限

该算法在很多实际图上表现较快，也能处理负权边，但存在使其运行时间非常差的图。若需要明确的最坏时间保证：
- 非负边权：使用 Dijkstra；
- 允许负权边且顶点数较小：使用 Bellman–Ford；
- 需要检测负权环：使用 Bellman–Ford 的额外一轮松弛。

若图中存在从源点可达的负权环，最短路没有有限下界，算法也不应被期待返回有限最短距离。

## 相关算法

- [Dijkstra 最短路](dijkstra.md)
- [Bellman–Ford](bellman_ford.md)
- [0-1 BFS](01_bfs.md)
