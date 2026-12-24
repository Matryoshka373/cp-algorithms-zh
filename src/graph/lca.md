---
tags:
  - Translated
---

# 最近公共祖先（LCA）

给定一棵以 \(root\) 为根的树，以及查询点 \(u,v\)，最近公共祖先（Lowest Common Ancestor，LCA）是同时为 \(u,v\) 的祖先、且深度最大的顶点。

## Euler Tour 转化为 RMQ

对树做 DFS，生成欧拉序列：首次访问顶点时记录一次，从子树返回父节点时再记录父节点。同步记录欧拉序列中每个位置对应的深度，并保存每个顶点第一次出现的位置 first[v]。

令：

\[
l=\min(first[u],first[v]),\qquad
r=\max(first[u],first[v])
\]

那么 \(LCA(u,v)\) 就是欧拉序列区间 \([l,r]\) 中深度最小的顶点。

因此，LCA 查询可以转化为静态 RMQ（Range Minimum Query）。

## 选择 RMQ 数据结构

- 线段树：预处理 \(O(n)\)，单次查询 \(O(\log n)\)；
- 稀疏表：预处理 \(O(n\log n)\)，单次查询 \(O(1)\)；
- Farach–Colton–Bender：预处理 \(O(n)\)，单次查询 \(O(1)\)。

另一种常用方法是直接在树上做倍增预处理，预处理 \(O(n\log n)\)，单次查询 \(O(\log n)\)。

## LCA 的常见应用

树上两点距离可以通过：

\[
dist(u,v)=depth[u]+depth[v]-2depth[LCA(u,v)]
\]

求出。路径上满足某些条件的点数、树上差分和虚树构建也经常依赖 LCA。

## 相关算法

- [倍增 LCA](lca_binary_lifting.md)
- [Tarjan 离线 LCA](lca_tarjan.md)
- [Farach–Colton–Bender LCA](lca_farachcoltonbender.md)
- [线性 RMQ](rmq_linear.md)
