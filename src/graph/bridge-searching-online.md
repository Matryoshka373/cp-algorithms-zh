---
tags:
  - Translated
---

# 在线维护无向图中的桥

普通 DFS 桥算法需要预先知道整张图。在线桥维护则从空图开始，每次加入一条无向边，并立即更新当前桥的数量。

算法使用两套并查集：
- 一套维护连通分量；
- 一套维护 2-边连通分量。

此外还维护 2-边连通分量收缩后森林中的父指针。

## 加入一条边的三种情况

设新增边为 \((a,b)\)，先把两个端点映射到各自的 2-边连通分量代表元。

1. 若二者属于同一个 2-边连通分量，则新边不会产生桥，状态不变。
2. 若二者属于不同连通分量，新边会成为一座桥，并连接两棵树。
3. 若二者属于同一连通分量但不同 2-边连通分量，新边会与森林中的路径构成环；该路径上的所有桥都不再是桥，路径上的分量会被收缩成一个新的 2-边连通分量。

## 维护的数据结构

- dsu_2ecc：当前顶点所在 2-边连通分量的代表元；
- dsu_cc：当前顶点所在连通分量的代表元；
- dsu_cc_size：连通分量大小，用于小树挂到大树；
- parent：收缩森林中的父指针；
- last_visit：寻找两个顶点路径 LCA 时的访问标记；
- bridges：当前桥的数量。

## 核心实现

~~~cpp
struct OnlineBridges {
    int n, lca_iteration = 0, bridges = 0;
    vector<int> dsu_2ecc, dsu_cc, dsu_cc_size;
    vector<int> parent, last_visit;

    explicit OnlineBridges(int n) : n(n) {
        dsu_2ecc.resize(n);
        dsu_cc.resize(n);
        dsu_cc_size.assign(n, 1);
        parent.assign(n, -1);
        last_visit.assign(n, 0);
        iota(dsu_2ecc.begin(), dsu_2ecc.end(), 0);
        iota(dsu_cc.begin(), dsu_cc.end(), 0);
    }

    int find_2ecc(int v) {
        if (v == -1) return -1;
        if (dsu_2ecc[v] == v) return v;
        return dsu_2ecc[v] = find_2ecc(dsu_2ecc[v]);
    }

    int find_cc(int v) {
        v = find_2ecc(v);
        if (dsu_cc[v] == v) return v;
        return dsu_cc[v] = find_cc(dsu_cc[v]);
    }

    void make_root(int v) {
        v = find_2ecc(v);
        int root = v, child = -1;

        while (v != -1) {
            int p = find_2ecc(parent[v]);
            parent[v] = child;
            dsu_cc[v] = root;
            child = v;
            v = p;
        }
        dsu_cc_size[root] = dsu_cc_size[child];
    }

    void merge_path(int a, int b) {
        ++lca_iteration;
        vector<int> path_a, path_b;
        int lca = -1;

        while (lca == -1) {
            if (a != -1) {
                a = find_2ecc(a);
                path_a.push_back(a);
                if (last_visit[a] == lca_iteration) {
                    lca = a;
                    break;
                }
                last_visit[a] = lca_iteration;
                a = parent[a];
            }

            if (b != -1) {
                b = find_2ecc(b);
                path_b.push_back(b);
                if (last_visit[b] == lca_iteration) {
                    lca = b;
                    break;
                }
                last_visit[b] = lca_iteration;
                b = parent[b];
            }
        }

        for (int v : path_a) {
            dsu_2ecc[v] = lca;
            if (v == lca) break;
            --bridges;
        }
        for (int v : path_b) {
            dsu_2ecc[v] = lca;
            if (v == lca) break;
            --bridges;
        }
    }

    void add_edge(int a, int b) {
        a = find_2ecc(a);
        b = find_2ecc(b);
        if (a == b) return;

        int ca = find_cc(a);
        int cb = find_cc(b);

        if (ca != cb) {
            ++bridges;
            if (dsu_cc_size[ca] > dsu_cc_size[cb]) {
                swap(a, b);
                swap(ca, cb);
            }

            make_root(a);
            parent[a] = b;
            dsu_cc[a] = b;
            dsu_cc_size[cb] += dsu_cc_size[a];
        } else {
            merge_path(a, b);
        }
    }
};
~~~

## 复杂度与适用范围

该数据结构只支持加边，不直接支持删除边。路径压缩与按大小合并使整个加边序列具有近线性摊还复杂度；常见简化实现的总复杂度为 \(O(n\log n+m\log n)\)，经过更严格的并查集优化可进一步改善。

每次加入边后，当前桥的数量保存在 bridges 中。

## 相关算法

- [静态桥与割点](bridge-searching.md)
- [并查集](../data_structures/disjoint_set_union.md)
