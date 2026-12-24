---
tags:
  - Translated
---

# 离线删除：把修改转化为可回滚操作

有些数据结构很容易添加元素，却难以高效删除元素。对于离线问题，可以使用“时间线段树 + 回滚”技巧，把删除转化为撤销先前的添加。

假设一个元素从时间 \(l\) 开始存在，到时间 \(r\) 被删除，那么它只在时间区间 \([l,r)\) 内有效。

## 时间线段树

把所有操作时刻看作线段树上的叶子。一个元素的生存区间 \([l,r)\) 可以分解为 \(O(\log Q)\) 个线段树节点所代表的区间，其中 \(Q\) 是操作总数。

把该元素添加到这些节点的列表中。然后对时间线段树做 DFS：

1. 进入节点时，应用节点列表中的所有添加操作；
2. 若是叶子，回答该时刻的查询；
3. 否则递归处理左右子树；
4. 离开节点时，撤销进入时做过的所有修改。

这样，在一个节点的整个子树范围内都有效的元素只需添加一次。回溯离开子树时，再将其撤销。

## 回滚数据结构

如果一次添加会修改若干字段，就把这些字段的旧值压入栈。撤销时按后进先出的顺序恢复。

以并查集为例，为了支持回滚，通常使用按秩或按大小合并，但**不使用路径压缩**。路径压缩会在 find 操作中修改许多父指针，回滚记录变得复杂；不做路径压缩时，按秩合并可以保证树高为 \(O(\log n)\)。

## 回滚并查集核心代码

~~~cpp
struct Change {
    int child;
    int root;
    int old_size;
};

struct RollbackDSU {
    vector<int> parent, sz;
    vector<Change> history;
    int components;

    explicit RollbackDSU(int n)
        : parent(n), sz(n, 1), components(n) {
        iota(parent.begin(), parent.end(), 0);
    }

    int find(int v) const {
        while (v != parent[v])
            v = parent[v];
        return v;
    }

    bool unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return false;

        if (sz[a] > sz[b]) swap(a, b);

        history.push_back({a, b, sz[b]});
        parent[a] = b;
        sz[b] += sz[a];
        --components;
        return true;
    }

    int snapshot() const {
        return (int)history.size();
    }

    void rollback(int snap) {
        while ((int)history.size() > snap) {
            auto c = history.back();
            history.pop_back();
            parent[c.child] = c.child;
            sz[c.root] = c.old_size;
            ++components;
        }
    }
};
~~~

对于每一个时间线段树节点，进入时记录 snapshot，离开时回滚到该快照。若某次 unite 没有真正合并两个集合，代码没有产生修改，因此也不需要撤销记录。

## 复杂度

设有 \(Q\) 次操作、\(K\) 个元素区间。每个生存区间被分解到 \(O(\log Q)\) 个节点，因此添加记录总数为 \(O(K\log Q)\)。

若底层每次添加或撤销的代价为 \(T(n)\)，整体离线处理通常为：

\[
O(Q+K\log Q\cdot T(n))
\]

对按秩合并且不做路径压缩的并查集，单次 find/unite 为 \(O(\log n)\)，因此可得到 \(O((Q+K\log Q)\log n)\) 的典型上界。

## 适用场景

- 动态连通性：边会被添加、删除，并查询两个点是否连通；
- 维护随时间变化的约束集合；
- 只支持加入、但可以回滚的数据结构；
- 离线处理一系列区间生效的操作。

该技巧依赖所有操作能够提前获知，因此不适合必须实时回答、且未来操作未知的在线问题。
