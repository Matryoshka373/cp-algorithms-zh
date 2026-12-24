---
tags:
  - Translated
---

# Knuth 优化（Knuth–Yao Speedup）

Knuth 优化用于一类特定的区间动态规划，可以把朴素的 \(O(n^3)\) 转移优化到 \(O(n^2)\)。

它的适用条件比一般分治优化更严格，重点是证明最优分割点满足两侧单调性。

## 转移形式

考虑区间 DP：

\[
dp[i][j]=
\min_{i\le k<j}
\left(dp[i][k]+dp[k+1][j]+C(i,j)\right)
\]

其中 \(C(i,j)\) 表示区间 \([i,j]\) 的代价。

定义使转移取得最小值的最优分割点为 \(opt[i][j]\)。Knuth 优化要求：

\[
\boxed{
opt[i][j-1]\le opt[i][j]\le opt[i+1][j]
}
\]

当代价函数满足适当条件时，可以证明这一单调性。常见的一组充分条件是，对任意 \(a\le b\le c\le d\)：

**区间包含单调性：**

\[
C(b,c)\le C(a,d)
\]

**四边形不等式：**

\[
C(a,c)+C(b,d)\le C(a,d)+C(b,c)
\]

只有在具体问题中证明相关条件成立，才可以使用该优化。

## 算法

计算 \(dp[i][j]\) 时，需要先计算 \(dp[i][j-1]\) 与 \(dp[i+1][j]\)，因此可以令左端点 \(i\) 从大到小枚举，右端点 \(j\) 从小到大枚举。

根据最优点单调性，不必枚举所有 \(k\in[i,j-1]\)，只需检查：

\[
k\in[opt[i][j-1],opt[i+1][j]]
\]

~~~cpp
for (int i = 0; i < n; ++i) {
    dp[i][i] = 0;       // 依题目初始化
    opt[i][i] = i;
}

for (int i = n - 2; i >= 0; --i) {
    for (int j = i + 1; j < n; ++j) {
        dp[i][j] = INF;

        int left = opt[i][j - 1];
        int right = min(j - 1, opt[i + 1][j]);

        for (int k = left; k <= right; ++k) {
            long long candidate =
                dp[i][k] + dp[k + 1][j] + cost(i, j);

            if (candidate < dp[i][j]) {
                dp[i][j] = candidate;
                opt[i][j] = k;
            }
        }
    }
}
~~~

这里的初始化和边界值应按具体题目调整。若多个分割点取得相同最优值，必须统一选择最左或最右的规则，并确保与所使用的单调性证明一致。

## 为什么能降到 \(O(n^2)\)？

对固定的左端点 \(i\)，每个区间只枚举一段最优点范围。把所有区间的枚举次数相加时，单调性使相邻区间的边界大量抵消，单个左端点对应的总枚举量为 \(O(n)\)。再对所有左端点求和，总复杂度为：

\[
O(n^2)
\]

DP 表和最优点表都需要 \(O(n^2)\) 空间。

## 与分治优化的区别

| 优化 | 核心条件 | 常见复杂度 |
|---|---|---:|
| 分治 DP | 同一层最优决策点单调 | \(O(mn\log n)\) |
| Knuth 优化 | 区间最优点满足左右夹逼单调 | \(O(n^2)\) |

两者都利用最优决策点单调性，但状态转移形式与证明条件不同，不能混用。

## 常见应用

Knuth 优化常见于某些区间合并代价问题、最优二叉搜索树等。对于区间 DP，先写出朴素 \(O(n^3)\) 转移，再检查代价函数是否满足相应条件，是比较稳妥的思考路径。

## 练习题

- [UVA 10003 — Cutting Sticks](https://onlinejudge.org/external/100/10003.pdf)
- [UVA 10304 — Optimal Binary Search Tree](https://onlinejudge.org/external/103/10304.pdf)
- [SPOJ — Breaking String](https://www.spoj.com/problems/BRKSTRNG/)
