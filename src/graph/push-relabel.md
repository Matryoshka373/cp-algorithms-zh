---
tags:
  - Translated
---

# 最大流：Push–Relabel 算法

Push–Relabel（预流推进）算法通过维护预流（preflow）和顶点高度求解最大流，而不是不断寻找源点到汇点的增广路径。常见基础实现的时间复杂度为 \(O(V^2E)\)。

## 预流与超额流

预流满足边容量限制，但允许中间顶点暂时流入大于流出。定义顶点 \(v\) 的超额流：

\[
excess(v)=\sum_{u}f(u,v)-\sum_{w}f(v,w)
\]

算法不断把超额流从一个顶点推向其他顶点，直到除源点和汇点以外的顶点都没有超额流，此时预流成为合法流。

## 高度标号

为每个顶点维护高度 \(h(v)\)。有效标号满足：

\[
h(s)=V,\qquad h(t)=0
\]

且对每条残量容量为正的边 \(u\to v\)，有：

\[
h(u)\le h(v)+1
\]

只有满足 \(h(u)=h(v)+1\) 的残量边才能执行 push。若一个有超额流的顶点没有可推送的边，就把它的高度设置为：

\[
h(u)=1+\min_{(u,v)\text{ 为残量边}}h(v)
\]

称为 relabel。

## 实现

下面的基础版本使用当前弧优化，按顶点编号扫描活动顶点，便于理解流程。

~~~cpp
struct PushRelabel {
    struct Edge { int to, rev; long long cap; };

    int n;
    vector<vector<Edge>> g;
    vector<long long> excess;
    vector<int> height, ptr;

    explicit PushRelabel(int n)
        : n(n), g(n), excess(n), height(n), ptr(n) {}

    void add_edge(int u, int v, long long cap) {
        Edge a{v, (int)g[v].size(), cap};
        Edge b{u, (int)g[u].size(), 0};
        g[u].push_back(a);
        g[v].push_back(b);
    }

    long long max_flow(int s, int t) {
        fill(excess.begin(), excess.end(), 0);
        fill(height.begin(), height.end(), 0);
        fill(ptr.begin(), ptr.end(), 0);

        height[s] = n;

        // 初始化预流：饱和源点的所有出边
        for (Edge& e : g[s]) {
            long long f = e.cap;
            if (f == 0) continue;
            e.cap -= f;
            g[e.to][e.rev].cap += f;
            excess[e.to] += f;
            excess[s] -= f;
        }

        while (true) {
            int v = -1;
            for (int i = 0; i < n; ++i) {
                if (i != s && i != t && excess[i] > 0) {
                    v = i;
                    break;
                }
            }
            if (v == -1) break;

            if (ptr[v] == (int)g[v].size()) {
                int best = INT_MAX;
                for (const Edge& e : g[v])
                    if (e.cap > 0)
                        best = min(best, height[e.to]);

                if (best == INT_MAX)
                    throw logic_error("active vertex has no residual edge");

                height[v] = best + 1;
                ptr[v] = 0;
                continue;
            }

            Edge& e = g[v][ptr[v]];
            if (e.cap > 0 && height[v] == height[e.to] + 1) {
                long long pushed = min(excess[v], e.cap);
                e.cap -= pushed;
                g[e.to][e.rev].cap += pushed;
                excess[v] -= pushed;
                excess[e.to] += pushed;
            } else {
                ++ptr[v];
            }
        }

        return excess[t];
    }
};
~~~

## 正确性直觉

有效高度标号保证残量网络不存在从源点到汇点的增广路：若存在这样的路径，沿路径高度每条边最多下降 1，但源点高度为 \(V\)，汇点为 0，而简单路径最多只有 \(V-1\) 条边，产生矛盾。

算法终止时所有中间顶点的超额流为零，因此预流成为合法流；同时残量网络不存在增广路，所以它是最大流。

## 复杂度与优化

基础 Push–Relabel 算法有 \(O(V^2E)\) 的时间上界。常用优化包括最高标号优先、全局重标号和间隙启发式，这些优化在实际网络流问题中通常能显著改善性能。

## 相关算法

- [网络最大流与最小割](flow.md)
- [Dinic 最大流](dinic.md)
- [Edmonds–Karp](edmonds_karp.md)
