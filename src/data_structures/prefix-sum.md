---
tags:
  - Translated
---

# 前缀和（Prefix Sums）

前缀和用于把静态数组上的区间求和从线性时间降低到常数时间。

## 一维前缀和

给定数组 \(a_0,a_1,\ldots,a_{n-1}\)，定义：

\[
pref[0]=0,\qquad pref[i+1]=pref[i]+a_i
\]

于是半开区间 \([l,r)\) 的和为：

\[
\boxed{\sum_{i=l}^{r-1}a_i=pref[r]-pref[l]}
\]

预处理需要 \(O(n)\) 时间，单次区间查询为 \(O(1)\)。

~~~cpp
vector<long long> pref(n + 1, 0);
for (int i = 0; i < n; ++i)
    pref[i + 1] = pref[i] + a[i];

long long range_sum(int l, int r) { // [l, r)
    return pref[r] - pref[l];
}
~~~

## 二维前缀和

对矩阵 \(a\)，定义：

\[
pref[i+1][j+1]
=a[i][j]+pref[i][j+1]+pref[i+1][j]-pref[i][j]
\]

矩形区域 \([x_1,x_2)\times[y_1,y_2)\) 的和为：

\[
\begin{aligned}
S={}&pref[x_2][y_2]-pref[x_1][y_2]\\
&-pref[x_2][y_1]+pref[x_1][y_1]
\end{aligned}
\]

预处理时间和空间复杂度均为 \(O(nm)\)，单次矩形查询为 \(O(1)\)。

## 差分数组

前缀和适合查询，差分数组适合区间加、单点恢复：
- 对区间 \([l,r)\) 全部加 \(x\)，只需 \(diff[l]+=x\)、\(diff[r]-=x\)；
- 对差分数组做一次前缀和，就能还原每个位置的增量。

若需要动态区间修改和查询，可将差分数组与 Fenwick 树结合。

## 注意事项

- 必须统一使用闭区间或半开区间，避免边界错一位；
- 负数数组也适用；
- 区间和可能超过 int，应按数据范围选择 long long 或更宽类型；
- 若数组会修改，静态前缀和不再直接适用，可考虑 Fenwick 树或线段树。

## 相关数据结构

- [树状数组](fenwick.md)
- [线段树](segment_tree.md)
