---
tags:
  - Translated
---

# Dinic 最大流算法

Dinic 算法是一种高效的最大流算法。它每轮先在残量网络中用 BFS 构造分层图，再通过 DFS 寻找阻塞流，直到无法继续增广。

## 分层图

在残量网络中，从源点 \(s\) 出发进行 BFS，定义：

\[
level[v]=\text{从 }s\text{ 到 }v\text{ 的最少边数}
\]

只允许沿着满足：

\[
level[v]=level[u]+1
\]

的残量边前进。这样构成的图称为分层图。

## 阻塞流

在分层图中反复寻找增广路径，直到不存在从源点到汇点的可行路径。此时得到一个阻塞流：每条从源点到汇点的路径至少包含一条已经饱和的边。

下一轮重新 BFS，构造新的分层图。每轮阻塞流完成后，最短增广路径长度会严格增加。

## 实现

~~~cpp
struct Dinic {
    struct Edge {
        int to, rev;
        long long cap;
    };

    int n;
    vector<vector<Edge>> g;
    vector<int> level, ptr;

    explicit Dinic(int n) : n(n), g(n), level(n), ptr(n) {}

    void add_edge(int v, int u, long long cap) {
        Edge a{u, (int)g[u].size(), cap};
        Edge b{v, (int)g[v].size(), 0};
        g[v].push_back(a);
        g[u].push_back(b);
    }

    bool bfs(int s, int t) {
        fill(level.begin(), level.end(), -1);
        queue<int> q;
        q.push(s);
        level[s] = 0;

        while (!q.empty()) {
            int v = q.front();
            q.pop();

            for (const Edge& e : g[v]) {
                if (e.cap > 0 && level[e.to] == -1) {
                    level[e.to] = level[v] + 1;
                    q.push(e.to);
                }
            }
        }
        return level[t] != -1;
    }

    long long dfs(int v, int t, long long pushed) {
        if (pushed == 0) return 0;
        if (v == t) return pushed;

        for (int& cid = ptr[v]; cid < (int)g[v].size(); ++cid) {
            Edge& e = g[v][cid];
            if (e.cap <= 0 || level[e.to] != level[v] + 1)
                continue;

            long long tr = dfs(e.to, t, min(pushed, e.cap));
            if (tr == 0) continue;

            e.cap -= tr;
            g[e.to][e.rev].cap += tr;
            return tr;
        }
        return 0;
    }

    long long max_flow(int s, int t) {
        const long long INF = (1LL << 60);
        long long flow = 0;

        while (bfs(s, t)) {
            fill(ptr.begin(), ptr.end(), 0);
            while (long long pushed = dfs(s, t, INF))
                flow += pushed;
        }
        return flow;
    }
};
~~~

这里每条正向边都配有一条容量为零的反向边。增广时减少正向剩余容量，并增加反向剩余容量。ptr 当前弧优化避免在同一轮中反复检查已经确定无用的边。

## 复杂度

一般容量网络中，Dinic 的常见上界为 \(O(V^2E)\)。在单位容量网络、二分图匹配等特殊图结构上，可以得到更好的复杂度界。

空间复杂度为 \(O(V+E)\)。

## 注意事项

- 容量必须非负；
- 需要为每条边正确建立反向边索引；
- 若图中存在平行边，应分别保存；
- 若需要恢复最终流量，可以根据正向边的初始容量减去剩余容量得到已发送流量；
- 递归 DFS 在极深网络中可能触发调用栈限制，可以改为显式栈。

## 相关算法

- [网络最大流与最小割](flow.md)
- [二分图最大匹配](kuhn_maximum_bipartite_matching.md)
