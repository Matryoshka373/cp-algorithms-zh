---
tags:
  - Translated
---

# 动态规划分治优化（Divide and Conquer DP）

分治优化是一类利用**最优决策点单调性**降低动态规划转移复杂度的方法。它常用于分组、区间代价以及划分序列等问题。

## 适用的转移形式

考虑如下状态转移：

\[
dp[i][j]=
\min_{0\le k\le j}
\left(dp[i-1][k-1]+C(k,j)\right)
\]

其中 \(i\) 表示分组数或阶段数，\(j\) 表示当前处理范围，\(C(k,j)\) 是将某段区间作为一组的代价。

直接枚举 \(k\) 时，有 \(O(n)\) 个状态，每个状态需要 \(O(n)\) 次转移；若有 \(m\) 层，朴素复杂度为 \(O(mn^2)\)。

定义最优决策点：

\[
opt(i,j)=
\arg\min_k
\left(dp[i-1][k-1]+C(k,j)\right)
\]

若能证明：

\[
opt(i,j)\le opt(i,j+1)
\]

即同一层中，右端点越大，最优分割点不会向左移动，那么就能使用分治优化。

满足四边形不等式的代价函数是证明这种单调性的一种常见充分条件，但并不是唯一方式。必须结合具体问题证明，不能仅凭转移式长得相似就直接套用优化。

## 分治计算一层

固定 DP 层数 \(i\)，要计算区间 \([l,r]\) 上的状态。先计算中点 \(mid\)，枚举当前允许的分割点范围 \([opt_l,opt_r]\)，找到最佳位置 \(best\)。

根据最优点单调性：
- 左半部分的最优点不超过 \(best\)；
- 右半部分的最优点不小于 \(best\)。

因此递归处理两侧时，可以缩小决策点范围。

~~~cpp
int n;
vector<long long> dp_before, dp_cur;

long long cost(int l, int r);

void compute(int l, int r, int opt_l, int opt_r) {
    if (l > r) return;

    int mid = (l + r) / 2;
    pair<long long, int> best = {LLONG_MAX, -1};

    for (int k = opt_l; k <= min(mid, opt_r); ++k) {
        long long candidate =
            (k == 0 ? 0 : dp_before[k - 1]) + cost(k, mid);
        if (candidate < best.first)
            best = {candidate, k};
    }

    dp_cur[mid] = best.first;
    int opt = best.second;

    compute(l, mid - 1, opt_l, opt);
    compute(mid + 1, r, opt, opt_r);
}
~~~

上面假设第 \(i\) 层从前一层转移、且 \(k=0\) 时的边界状态为 \(0\)。具体题目可能需要调整合法下标、不可达状态和初始 DP 层。

一层的常见复杂度为 \(O(n\log n)\)，共 \(m\) 层时为 \(O(mn\log n)\)。

## 正确使用时的检查

1. 先写出未优化的转移，确认每个状态的合法决策区间。
2. 定义清楚最优决策点，明确相同代价时如何选择（例如取最左或最右）。
3. 证明最优点随状态下标单调。
4. 分治递归时，确保左右两侧传入的决策边界与证明一致。
5. 处理不可达状态，避免无穷大参与加法导致溢出。

## 与其他优化的区别

分治优化通常把一层 \(O(n^2)\) 的转移降为 \(O(n\log n)\)。如果问题满足更强的条件，可能还可以使用凸包优化、单调队列优化或 Knuth 优化。不同优化的适用条件并不相同。

## 练习题

- [Codeforces 321E — Ciel and Gondolas](https://codeforces.com/contest/321/problem/E)
- [Codeforces 868F — Yet Another Minimization Problem](https://codeforces.com/contest/868/problem/F)
- [Codeforces 834D — The Bakery](https://codeforces.com/problemset/problem/834/D)
