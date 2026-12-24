---
tags:
  - Translated
---

# Bellman–Ford 最短路算法

Bellman–Ford 用于求解带有负权边的单源最短路，并能够检测从源点可达的负权环。与 Dijkstra 不同，它不要求边权非负。

## 松弛操作

对一条有向边 \(u\to v\)，边权为 \(w\)，若：

\[
d[u]+w<d[v]
\]

则更新：

\[
d[v]\gets d[u]+w
\]

这种操作称为松弛。

## 算法过程

初始化源点距离为 \(0\)，其他顶点为无穷大。随后重复 \(V-1\) 轮，每轮扫描所有边并执行松弛。

不存在可从源点到达的负权环时，最短简单路径最多包含 \(V-1\) 条边，因此经过 \(V-1\) 轮后所有距离都已确定。

第 \(V\) 轮如果仍能松弛某条边，就说明存在从源点可达的负权环。

## 实现

~~~cpp
struct Edge {
    int from, to;
    long long weight;
};

vector<long long> bellman_ford(
    int n, const vector<Edge>& edges, int source
) {
    const long long INF = (1LL << 60);
    vector<long long> d(n, INF);
    d[source] = 0;

    for (int i = 0; i < n - 1; ++i) {
        bool changed = false;
        for (const Edge& e : edges) {
            if (d[e.from] == INF) continue;
            if (d[e.to] > d[e.from] + e.weight) {
                d[e.to] = d[e.from] + e.weight;
                changed = true;
            }
        }
        if (!changed) break;
    }
    return d;
}
~~~

该函数计算距离，但没有返回负环状态。若要检测负环，再额外扫描一次边，看是否还能继续松弛；检测任意位置的负环时，可以把所有顶点距离初始化为零，相当于增加一个超级源点。

## 复杂度

- 时间复杂度：\(O(VE)\)；
- 空间复杂度：\(O(V)\)，另需存储边列表 \(O(E)\)。

## 适用场景

当图中存在负权边、顶点数较小，或需要检测负权环时，可以使用 Bellman–Ford。若所有边权非负，Dijkstra 通常更高效。

## 相关算法

- [负权环检测](finding-negative-cycle-in-graph.md)
- [Dijkstra 最短路](dijkstra.md)
