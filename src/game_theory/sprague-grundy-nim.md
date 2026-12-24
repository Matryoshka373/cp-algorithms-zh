---
tags:
  - Translated
---

# Sprague–Grundy 定理与 Nim 游戏

组合博弈论研究双方轮流行动、规则明确且没有随机性的游戏。这里主要讨论无偏博弈：任一时刻可执行的操作只取决于当前状态，与轮到哪位玩家无关。

在正常玩法（normal play）下，无法行动的一方失败。

## 必败态与必胜态

对一个状态：
- 若存在一种合法操作可以到达必败态，则当前状态是必胜态；
- 若所有合法操作都只能到达必胜态，则当前状态是必败态。

若游戏状态图是 DAG，可以按逆拓扑顺序计算所有状态。若存在环，则需要根据具体规则分析，不能直接套用有限 DAG 的递推。

## Nim 游戏

Nim 游戏有若干堆石子。每一步选择一堆，取走至少一颗、至多整堆的石子。无法行动的玩家失败。

设各堆大小为 \(a_1,\ldots,a_n\)，定义 Nim-sum：

\[
S=a_1\oplus a_2\oplus\cdots\oplus a_n
\]

Sprague–Grundy 理论给出：当且仅当 \(S\ne0\) 时，当前 Nim 状态为必胜态；当 \(S=0\) 时为必败态。

## 为什么异或和为零是必败态？

如果当前异或和为零，那么任意取走一堆石子，都会改变这一堆的二进制表示，使新的异或和非零。因此无法一步走到另一个异或和为零的状态。

反过来，若异或和非零，可以选择某一堆，将它减少到一个更小的非负整数，使新的异或和变为零。因此必胜态总能一步走到必败态。

## Sprague–Grundy 数

对于任意有限无偏无环游戏，定义状态 \(v\) 的 Grundy 值：

\[
g(v)=\operatorname{mex}\{g(u):v\to u\}
\]

其中 mex（minimum excluded value）表示集合中没有出现的最小非负整数。例如：

\[
mex\{0,1,3\}=2,\qquad mex\{1,2\}=0
\]

终止状态没有后继，因此 Grundy 值为 \(0\)。

## 多个独立游戏的和

若多个游戏彼此独立，每一步只能在其中一个游戏中行动，那么整个组合游戏的 Grundy 值为各部分 Grundy 值的异或：

\[
g=g_1\oplus g_2\oplus\cdots\oplus g_k
\]

因此组合状态必胜，当且仅当异或和非零。这就是 Sprague–Grundy 定理。

## 计算 Grundy 值

若状态图是 DAG，可以按拓扑逆序计算。若每个状态的合法后继可直接枚举，则可以记忆化 DFS：

~~~cpp
int grundy(int v) {
    if (computed[v]) return memo[v];

    vector<bool> used(adj[v].size() + 1, false);
    for (int u : adj[v]) {
        int g = grundy(u);
        if (g < (int)used.size())
            used[g] = true;
    }

    int mex = 0;
    while (mex < (int)used.size() && used[mex])
        ++mex;

    computed[v] = true;
    return memo[v] = mex;
}
~~~

由于 mex 不会大于不同后继状态的数量，标记数组可以按当前状态的出度大小分配。若游戏图有环，记忆化 DFS 必须额外处理递归环，不能直接使用这一 DAG 写法。

## 相关知识

- [图上的博弈](games_on_graphs.md)
- [MEX 的计算](../sequences/mex.md)
