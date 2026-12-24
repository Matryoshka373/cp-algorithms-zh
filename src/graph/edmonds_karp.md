---
tags:
  - Translated
---

# 最大流：Ford–Fulkerson 与 Edmonds–Karp

给定有向流网络，源点为 \(s\)，汇点为 \(t\)，每条边有非负容量 \(c(u,v)\)。流量需要满足容量限制和中间顶点的流量守恒，目标是最大化从源点到汇点的总流量。

## 残量网络

对一条正向边，剩余容量为：

\[
c_f(u,v)=c(u,v)-f(u,v)
\]

同时加入反向边，容量为当前流量 \(f(u,v)\)。反向边允许撤回之前发送的流量，并重新分配到其他路径。

若残量网络仍存在从 \(s\) 到 \(t\) 的路径，就可以沿路径增加流量。这条路径称为增广路。

## Ford–Fulkerson 方法

从零流开始，反复寻找增广路。设路径上的最小剩余容量为 \(b\)，沿路径增加 \(b\) 单位流量，并更新正向和反向边。若不再存在增广路，当前流就是最大流。

若所有容量为整数，每次增广至少增加一个单位流量，因此算法会终止。但运行时间依赖容量大小与增广路径选择。

## Edmonds–Karp 算法

Edmonds–Karp 使用 BFS 寻找边数最少的增广路。它保证每次 BFS 选择残量网络中的最短增广路径，因此总复杂度为 \(O(VE^2)\)，与容量数值大小无关。

## 实现

~~~cpp
struct EdmondsKarp {
    struct Edge { int to, rev; long long cap; };
    int n;
    vector<vector<Edge>> g;

    explicit EdmondsKarp(int n) : n(n), g(n) {}

    void add_edge(int u, int v, long long cap) {
        Edge a{v, (int)g[v].size(), cap};
        Edge b{u, (int)g[u].size(), 0};
        g[u].push_back(a);
        g[v].push_back(b);
    }

    long long max_flow(int s, int t) {
        const long long INF = (1LL << 60);
        long long flow = 0;
        vector<int> pv(n), pe(n);

        while (true) {
            fill(pv.begin(), pv.end(), -1);
            queue<int> q;
            q.push(s);
            pv[s] = s;

            while (!q.empty() && pv[t] == -1) {
                int v = q.front(); q.pop();
                for (int i = 0; i < (int)g[v].size(); ++i) {
                    const Edge& e = g[v][i];
                    if (e.cap > 0 && pv[e.to] == -1) {
                        pv[e.to] = v;
                        pe[e.to] = i;
                        q.push(e.to);
                        if (e.to == t) break;
                    }
                }
            }

            if (pv[t] == -1) break;

            long long add = INF;
            for (int v = t; v != s; v = pv[v])
                add = min(add, g[pv[v]][pe[v]].cap);

            for (int v = t; v != s; v = pv[v]) {
                Edge& e = g[pv[v]][pe[v]];
                e.cap -= add;
                g[v][e.rev].cap += add;
            }
            flow += add;
        }
        return flow;
    }
};
~~~

## 最大流最小割定理

一个 \(s-t\) 割把顶点分为 \(S,T\)，其中 \(s\in S,t\in T\)。割容量为所有从 \(S\) 指向 \(T\) 的边容量之和。最大流最小割定理指出：

\[
\boxed{\text{最大流值}=\text{最小割容量}}
\]

算法结束后，在残量网络中从 \(s\) 可达的顶点构成一个最小割的集合 \(S\)。

## 相关算法

- [网络最大流与最小割](flow.md)
- [Dinic 最大流](dinic.md)
- [最小费用最大流](min_cost_flow.md)
