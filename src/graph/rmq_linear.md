---
tags:
  - Translated
---

# 线性预处理 RMQ：笛卡尔树与 LCA

静态区间最小值查询（RMQ）给定数组 \(A[0\ldots n-1]\)，对每个查询区间 \([l,r]\) 求其中最小元素的位置或最小值。

一个渐近最优的方案是把 RMQ 转化为 LCA，再使用线性预处理、常数时间查询的 Farach–Colton–Bender 算法。

## 构造最小笛卡尔树

最小笛卡尔树同时满足：
- 中序遍历顺序与原数组下标顺序相同；
- 父节点值不大于其子节点值。

因此，区间 \([l,r]\) 的最小值位置，就是笛卡尔树中节点 \(l,r\) 的 LCA。

可以使用单调栈在线性时间构建笛卡尔树。以下实现返回每个节点的父节点：

~~~cpp
vector<int> cartesian_parent(const vector<int>& a) {
    int n = (int)a.size();
    vector<int> parent(n, -1);
    stack<int> st;

    for (int i = 0; i < n; ++i) {
        int last = -1;

        while (!st.empty() && a[st.top()] > a[i]) {
            last = st.top();
            st.pop();
        }

        if (!st.empty())
            parent[i] = st.top();

        if (last != -1)
            parent[last] = i;

        st.push(i);
    }
    return parent;
}
~~~

构建后，笛卡尔树的根是 parent 为 -1 的节点。若数组中存在相同最小值，上述严格大于比较会保留先出现的最小值；改用大于等于则会采用另一种一致的并列规则。

## 从 RMQ 到 LCA

把笛卡尔树以根为起点执行 DFS，对任意下标 \(l,r\)，有：

\[
RMQ(l,r)=LCA(l,r)
\]

因此可使用任意 LCA 数据结构回答 RMQ：
- 倍增：\(O(n\log n)\) 预处理，\(O(\log n)\) 查询；
- FCB：\(O(n)\) 预处理，\(O(1)\) 查询。

结合线性时间的笛卡尔树构造与 FCB LCA，可以得到线性预处理、常数时间查询的静态 RMQ。

## 复杂度

- 笛卡尔树构造：\(O(n)\)；
- FCB 预处理：\(O(n)\)；
- 单次 RMQ：\(O(1)\)。

## 相关算法

- [Farach–Colton–Bender LCA](lca_farachcoltonbender.md)
- [稀疏表](../data_structures/sparse-table.md)
- [线段树](../data_structures/segment_tree.md)
