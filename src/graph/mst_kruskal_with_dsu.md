---
tags:
  - Translated
---

# Kruskal 最小生成树：结合并查集实现

Kruskal 算法将所有边按权值从小到大排序，并依次尝试加入答案。若一条边连接的两个端点已经处于同一连通分量，则加入它会形成环，应跳过；否则加入该边并合并两个集合。

并查集可以高效维护连通分量，使 Kruskal 总复杂度达到：

\[
O(E\log E+E\alpha(V))
\]

## 实现

~~~cpp
struct DSU {
    vector<int> p, sz;

    explicit DSU(int n) : p(n), sz(n, 1) {
        iota(p.begin(), p.end(), 0);
    }

    int find(int v) {
        return p[v] == v ? v : p[v] = find(p[v]);
    }

    bool unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return false;
        if (sz[a] < sz[b]) swap(a, b);
        p[b] = a;
        sz[a] += sz[b];
        return true;
    }
};

struct Edge {
    int u, v;
    long long w;
    bool operator<(const Edge& other) const {
        return w < other.w;
    }
};

long long kruskal(int n, vector<Edge> edges,
                  vector<Edge>& chosen) {
    sort(edges.begin(), edges.end());
    DSU dsu(n);
    long long total = 0;
    chosen.clear();

    for (const Edge& e : edges) {
        if (dsu.unite(e.u, e.v)) {
            total += e.w;
            chosen.push_back(e);
            if ((int)chosen.size() == n - 1)
                break;
        }
    }

    if (n > 0 && (int)chosen.size() != n - 1)
        throw runtime_error("graph is disconnected");

    return total;
}
~~~

并查集使用路径压缩和按大小合并。对于有 \(V\) 个顶点的连通图，最小生成树恰好包含 \(V-1\) 条边。

## 复杂度

排序需要 \(O(E\log E)\)，并查集操作总共需要 \(O(E\alpha(V))\)。通常排序是主导项，因此总时间复杂度为 \(O(E\log E)\)，空间复杂度为 \(O(V+E)\)。

## 相关算法

- [Kruskal 最小生成树](mst_kruskal.md)
- [并查集](../data_structures/disjoint_set_union.md)
