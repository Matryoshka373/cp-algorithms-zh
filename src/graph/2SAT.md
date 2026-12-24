---
tags:
  - Translated
---

# 2-SAT

2-SAT 是一类布尔可满足性问题。给定若干布尔变量，以及由多个二文字析取式组成的合取范式，判断是否存在一种赋值使所有条件同时成立。

每个子句包含两个文字，例如：

\[
(x_1\lor \neg x_2)\land(\neg x_1\lor x_3)
\]

2-SAT 可以通过构造蕴含图，并求强连通分量，在 \(O(n+m)\) 时间内解决。

## 从子句构造蕴含边

逻辑等价关系：

\[
(a\lor b)\equiv(\neg a\Rightarrow b)\land(\neg b\Rightarrow a)
\]

因此，对每个子句 \((a\lor b)\)，在蕴含图中加入两条有向边：

\[
\neg a\to b,\qquad \neg b\to a
\]

这里每个文字和它的否定都作为独立顶点。

## 可满足性判定

求出蕴含图的强连通分量。若某个变量 \(x_i\) 的两个文字 \(x_i\) 与 \(\neg x_i\) 位于同一个 SCC，则存在：

\[
x_i\Rightarrow\neg x_i,\qquad
\neg x_i\Rightarrow x_i
\]

无论赋值为真还是假都会产生矛盾，因此问题无解。

反之，如果每个变量及其否定都位于不同 SCC，则存在满足赋值。

## 实现框架

下面约定每个变量使用两个顶点：偶数编号表示正文字，奇数编号表示否定文字。异或 1 可以得到文字的否定。

~~~cpp
int literal(int variable, bool value) {
    return 2 * variable + (value ? 0 : 1);
}

void add_clause(int a, int b) {
    g[a ^ 1].push_back(b);
    g[b ^ 1].push_back(a);
}

bool satisfiable(int n) {
    int components = kosaraju(2 * n);

    for (int i = 0; i < n; ++i)
        if (comp[2 * i] == comp[2 * i + 1])
            return false;

    return true;
}
~~~

其中 g、转置图 gr、Kosaraju 函数与 comp 数组来自[强连通分量算法](strongly-connected-components.md)。add_clause 接收两个文字的顶点编号，表示要求它们至少有一个为真。

## 恢复一组满足赋值

SCC 缩点图是 DAG。根据 SCC 的拓扑顺序，可以为每个变量选择其文字所在分量中靠后的一个作为真值。不同实现的 SCC 编号方向可能相反，因此赋值比较符号取决于 Kosaraju 的第二轮遍历顺序。

使用本页前面的 Kosaraju 实现时，第二轮按逆完成时间顺序分配递增的 SCC 编号；可按该顺序恢复赋值，并用原始子句逐一验证结果。若只需判断可满足性，无需恢复赋值。

## 复杂度

设变量数为 \(n\)，子句数为 \(m\)：

- 顶点数：\(2n\)；
- 每个子句添加两条蕴含边；
- 强连通分量计算：\(O(n+m)\)；
- 总时间复杂度：\(O(n+m)\)。

## 应用

2-SAT 常用于布尔约束、二选一决策、排班冲突、变量取值限制以及“两个条件至少满足一个”的组合约束问题。
