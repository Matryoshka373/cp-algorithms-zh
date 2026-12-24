---
tags:
  - Translated
---

# 区间最值查询（RMQ）

RMQ（Range Minimum Query）通常指静态数组上的区间最小值查询：给定数组 \(a\)，反复查询闭区间 \([l,r]\) 中的最小元素。

## 常见数据结构

**稀疏表（Sparse Table）**：静态数组、查询很多、没有修改时，预处理 \(O(n\log n)\)，区间最小值查询 \(O(1)\)。

**线段树（Segment Tree）**：支持单点修改以及区间查询，查询和修改均为 \(O(\log n)\)。

**分块（Sqrt Decomposition）**：实现简单，常见区间查询复杂度为 \(O(\sqrt n)\)，适合操作种类灵活、约束不太严格的问题。

## 如何选择

- 数组完全不修改：优先考虑稀疏表；
- 需要频繁修改：考虑线段树；
- 需要快速实现或特殊区间操作：可以考虑分块。

具体算法和实现见：
- [稀疏表](../data_structures/sparse-table.md)
- [线段树](../data_structures/segment_tree.md)
- [分块](../data_structures/sqrt_decomposition.md)
