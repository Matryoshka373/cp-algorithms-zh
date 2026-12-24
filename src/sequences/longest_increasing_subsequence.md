---
tags:
  - Translated
---

# 最长递增子序列

最长递增子序列（LIS）是序列算法中的经典问题。它要求从原数组中选出若干元素，保持相对顺序且数值严格递增，使长度最大。

本项目的完整讲解、\(O(n^2)\) 动态规划、\(O(n\log n)\) 二分优化以及路径恢复代码统一放在：

[最长递增子序列（LIS）——动态规划章节](../dynamic_programming/longest_increasing_subsequence.md)

## 核心结论

- 朴素 DP：\(O(n^2)\)；
- 维护每种长度的最小结尾值并二分：\(O(n\log n)\)；
- 严格递增使用 lower_bound，非递减序列使用 upper_bound。
