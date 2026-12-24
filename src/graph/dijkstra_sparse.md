---
tags:
  - Translated
---

# 稀疏图上的 Dijkstra

[Dijkstra 算法](dijkstra.md)用于求解边权非负图中的单源最短路。朴素实现每次线性扫描所有顶点，寻找尚未确定最短距离的顶点，时间复杂度为 \(O(n^2+m)\)。

当图比较稀疏、边数远小于 \(n^2\) 时，线性寻找最小距离的开销可能成为瓶颈。可以使用堆或有序集合维护待处理顶点，将复杂度降低到 \(O((n+m)\log n)\) 量级。

## 优先队列实现

C++ 的 priority_queue 默认是大根堆。使用 greater 可以将它改成小根堆，让距离最小的状态先出队。

~~~cpp
const long long INF = (1LL << 60);

vector<long long> dijkstra(
    int s,
    const vector<vector<pair<int, int>>>& adj
) {
    int n = (int)adj.size();
    vector<long long> d(n, INF);
    using State = pair<long long, int>;

    priority_queue<State, vector<State>, greater<State>> pq;
    d[s] = 0;
    pq.push({0, s});

    while (!pq.empty()) {
        auto [d_v, v] = pq.top();
        pq.pop();

        // 丢弃距离已经过期的旧状态
        if (d_v != d[v]) continue;

        for (auto [to, w] : adj[v]) {
            if (d[v] + w < d[to]) {
                d[to] = d[v] + w;
                pq.push({d[to], to});
            }
        }
    }
    return d;
}
~~~

priority_queue 不支持直接删除某个旧元素，也不支持 decrease-key。因此每次距离改善时，直接把新的二元组压入队列即可。旧状态可能仍留在堆中；顶点出队时，通过比较队列中的距离和数组 d[v]，就能识别并跳过过期状态。

这个检查非常重要。若不跳过过期状态，同一顶点可能被重复展开很多次，复杂度可能显著恶化。

## set 实现

也可以使用 set<pair<距离,顶点>>。当顶点距离改善时，先删除旧的二元组，再插入新的二元组。set 能够维护唯一且有序的元素，因此队首始终是距离最小的状态。

与 priority_queue 相比，set 可以显式删除旧状态，但红黑树操作通常有更大的常数开销。实践中，带过期状态检查的 priority_queue 往往更简单，也经常更快。

## 复杂度

使用二叉堆时，每次成功松弛至多插入一个新状态，最多有 \(O(m)\) 次插入和删除：

- 时间复杂度：\(O((n+m)\log n)\)，常写作 \(O(m\log n)\)（连通且 \(m\ge n-1\) 时）。
- 空间复杂度：\(O(n+m)\)，包括图、距离数组和堆中的候选状态。

算法要求边权非负。存在负权边时不能使用 Dijkstra，应考虑 Bellman–Ford。
