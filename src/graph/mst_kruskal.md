---
tags:
  - 已翻译
e_maxx_link: mst_kruskal
---

# Kruskal 最小生成树算法

给定一个带权无向图，**最小生成树**（Minimum Spanning Tree，MST）是连接所有顶点、且边权总和最小的生成树。

若图不连通，则不存在覆盖全部顶点的生成树；Kruskal 算法仍可求出每个连通分量内的最小生成树，合称**最小生成森林**。

## 算法思想

Kruskal 算法按照边权从小到大的顺序考虑每条边：

1. 将所有边按权值非递减排序。
2. 依次取出边 ((u,v))。
3. 如果 (u) 和 (v) 当前属于不同连通分量，就选择这条边，并合并两个分量。
4. 若已选择 (n-1) 条边（图连通时），算法结束。

判断两个端点是否属于不同连通分量、以及合并分量，都可以用**并查集（DSU）**高效完成。

## 实现

```cpp
struct Edge {
    int u, v, w;
    bool operator<(const Edge& other) const {
        return w < other.w;
    }
};

struct DSU {
    vector<int> p, sz;

    DSU(int n) : p(n), sz(n, 1) {
        iota(p.begin(), p.end(), 0);
    }

    int find(int x) {
        if (p[x] != x)
            p[x] = find(p[x]);
        return p[x];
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

sort(edges.begin(), edges.end());
DSU dsu(n);
long long total = 0;
vector<Edge> mst;

for (const Edge& e : edges) {
    if (dsu.unite(e.u, e.v)) {
        total += e.w;
        mst.push_back(e);
    }
    if ((int)mst.size() == n - 1)
        break;
}
```

若最终选出的边数为 (n-1)，原图连通且得到一棵最小生成树；否则得到的是最小生成森林。

## 正确性直觉

算法每次选择当前不会形成环的最轻边。根据最小生成树的**割性质**：对任意一个将顶点划分为两部分的割，跨越该割的最轻边是某棵最小生成树中的安全选择（若权值相同，最小生成树可能不唯一）。

因此，按权值递增加入不会形成环的边，可以始终保持已选边集包含于某棵最小生成树，最终得到最小生成树。

## 复杂度

排序需要 (O(m\log m))。并查集的路径压缩与按大小合并使一系列操作的均摊复杂度近似为 (O(\alpha(n)))，因此总复杂度为：

[
O(m\log m+n+m\alpha(n))=O(m\log m).
]

常见写法也记为 (O(m\log n))。空间复杂度为 (O(n+m))。

**注意：** Kruskal 适用于带权无向图。若边权相同，算法仍正确，但可能得到多棵不同的最小生成树。
