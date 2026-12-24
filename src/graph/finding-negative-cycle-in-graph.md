---
tags:
  - Translated
---

# 在有向图中寻找负权环

负权环是指一个有向环上所有边权之和为负数。若从某个起点能够到达负权环，那么最短路就不存在有限下界：沿负环重复绕行，可以不断降低路径权值。

Bellman–Ford 算法不仅可以处理负权边，还能检测从源点可达的负权环。

## Bellman–Ford 的第 n 轮

对每条边 \((u,v,w)\) 执行松弛：

\[
d[v]\gets\min(d[v],d[u]+w)
\]

若图中不存在可从源点到达的负权环，那么最短简单路径最多包含 \(n-1\) 条边，因此进行 \(n-1\) 轮后即可稳定。

如果第 \(n\) 轮仍然发生松弛，则说明存在从源点可达的负权环。

## 检测任意位置的负权环

若希望检测整个图中是否存在负权环，而不指定源点，可以把所有顶点的初始距离设为 \(0\)。这等价于添加一个连接到所有顶点、边权均为零的超级源点。

## 实现与恢复环

~~~cpp
struct Edge {
    int from, to;
    long long weight;
};

bool find_negative_cycle(
    int n, const vector<Edge>& edges, vector<int>& cycle
) {
    const long long INF = (1LL << 60);
    vector<long long> d(n, 0);
    vector<int> parent(n, -1);

    int x = -1;
    for (int i = 0; i < n; ++i) {
        x = -1;
        for (const Edge& e : edges) {
            if (d[e.to] > d[e.from] + e.weight) {
                d[e.to] = max(-INF, d[e.from] + e.weight);
                parent[e.to] = e.from;
                x = e.to;
            }
        }
    }

    if (x == -1)
        return false;

    for (int i = 0; i < n; ++i)
        x = parent[x];

    int v = x;
    do {
        cycle.push_back(v);
        v = parent[v];
    } while (v != x);

    cycle.push_back(x);
    reverse(cycle.begin(), cycle.end());
    return true;
}
~~~

这里所有距离初始化为零，因此检测的是整个图中的负权环。执行 \(n\) 轮后若仍有更新，沿 parent 回退 \(n\) 次可进入一个负环，再沿前驱指针恢复环。

若输入数据范围很大，需要谨慎设置距离下界并防止加法溢出。恢复出的序列按 parent 方向连接，若还需要输出边编号，应在松弛时一并记录前驱边。

## 复杂度

每轮扫描全部 \(m\) 条边，共进行 \(n\) 轮：

- 时间复杂度：\(O(nm)\)；
- 空间复杂度：\(O(n+m)\)。

## 相关算法

- [Bellman–Ford 最短路](bellman_ford.md)
- [最短路算法总览](dijkstra.md)
