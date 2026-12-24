---
tags:
  - Translated
---

# Prüfer 编码与 Cayley 公式

Prüfer 编码把一棵带标号树唯一地编码为一个长度为 \(n-2\) 的整数序列，序列中的每个元素都来自 \(\{0,1,\ldots,n-1\}\)。它给出了完全图的生成树与长度为 \(n-2\) 的序列之间的一一对应关系。

## 从树构造 Prüfer 序列

重复 \(n-2\) 次：
1. 找到当前编号最小的叶子；
2. 删除该叶子；
3. 将它唯一的邻居编号追加到序列。

最后剩下两个顶点，算法结束。

## 实现：优先队列

~~~cpp
vector<int> encode_prufer(const vector<vector<int>>& adj) {
    int n = (int)adj.size();
    vector<int> deg(n);
    priority_queue<int, vector<int>, greater<int>> leaves;

    for (int v = 0; v < n; ++v) {
        deg[v] = (int)adj[v].size();
        if (deg[v] == 1) leaves.push(v);
    }

    vector<int> code;
    for (int i = 0; i < n - 2; ++i) {
        int leaf = leaves.top();
        leaves.pop();

        int parent = -1;
        for (int u : adj[leaf]) {
            if (deg[u] > 0) {
                parent = u;
                break;
            }
        }

        code.push_back(parent);
        deg[leaf] = 0;
        if (--deg[parent] == 1)
            leaves.push(parent);
    }
    return code;
}
~~~

这里假设树没有重边，顶点编号从 0 开始。使用优先队列维护最小叶子，时间复杂度为 \(O(n\log n)\)。

## 从 Prüfer 序列恢复树

初始化所有顶点度数为 1。每次读取序列中的一个数 \(x\)，取出当前编号最小的度数为 1 的顶点 \(v\)，加入边 \((v,x)\)，并将 \(v\) 从树中删除、将 \(x\) 的度数减一。

最后剩下的两个度数为 1 的顶点相连。

## Cayley 公式

因为每个长度为 \(n-2\) 的序列都唯一对应一棵带标号树，而每个位置有 \(n\) 种选择，所以完全图 \(K_n\) 的生成树数量为：

\[
\boxed{n^{n-2}}
\]

这就是 Cayley 公式。
