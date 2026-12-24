---
tags:
  - Translated
---

# 轮廓线动态规划（Broken Profile DP）

轮廓线 DP 常用于网格铺砖、棋盘覆盖等问题。它通过一个二进制掩码，记录当前处理边界上哪些格子已经被占用，从而把二维网格问题压缩为逐行状态转移。

## 例题：多米诺骨牌铺满棋盘

给定 \(N\times M\) 的棋盘，使用 \(2\times1\) 的多米诺骨牌铺满棋盘，要求每个格子恰好被覆盖一次，求铺法总数。

按行从上到下处理。定义：

\[
dp[i][mask]
\]

表示已经处理完前 \(i\) 行，且当前边界状态为 mask 的方案数。掩码的第 \(j\) 位为 \(1\)，表示第 \(i\) 行第 \(j\) 列对应位置已经被上一行延伸下来的骨牌占据；为 \(0\) 表示尚未占据。

初始状态为 \(dp[0][0]=1\)。处理完 \(N\) 行后，只有没有延伸到棋盘之外的状态合法，因此答案为 \(dp[N][0]\)。

## 状态转移

枚举当前行的每一种 mask，再从左向右填充当前行，递归决定骨牌方向：

- 若当前位置已经被 mask 占据，跳到下一列；
- 若未被占据，可以放一块竖放骨牌，它会占据下一行同一列，因此在 next_mask 对应位置置位；
- 也可以在当前位置与右侧相邻空格放一块横放骨牌，前提是右侧存在且未被占据。

当当前行全部处理完毕时，将方案数累加到下一行对应的 next_mask。

## 实现

~~~cpp
int n, m;
vector<vector<long long>> dp;

void dfs(int row, int col, int mask, int next_mask) {
    if (row == n) return;

    if (col == m) {
        dp[row + 1][next_mask] += dp[row][mask];
        return;
    }

    int bit = 1 << col;

    if (mask & bit) {
        dfs(row, col + 1, mask, next_mask);
        return;
    }

    // 竖放：占据下一行的同一列
    dfs(row, col + 1, mask, next_mask | bit);

    // 横放：占据当前行相邻的两个空格
    if (col + 1 < m && !(mask & (bit << 1)))
        dfs(row, col + 2, mask, next_mask);
}

long long count_tilings(int n, int m) {
    dp.assign(n + 1, vector<long long>(1 << m, 0));
    dp[0][0] = 1;

    for (int row = 0; row < n; ++row)
        for (int mask = 0; mask < (1 << m); ++mask)
            dfs(row, 0, mask, 0);

    return dp[n][0];
}
~~~

上述代码把最后一行之后的延伸状态排除在答案之外。实际实现还需要按题目限制选择合适的数据类型，因为铺法数量可能很大。

## 复杂度

状态数为 \(O(N2^M)\)，每个状态枚举当前行的填法。更准确地说，转移数量与每行宽度 \(M\) 以及可达掩码有关，常见复杂度可写为 \(O(N\cdot M\cdot 2^M)\) 的上界。

因此轮廓线 DP 通常要求网格较窄：应将较小的维度作为掩码维度。

## 适用问题

- 用多米诺骨牌铺满棋盘；
- 网格上的最小代价覆盖；
- 带障碍的棋盘铺设；
- 统计满足局部相邻限制的网格方案。

## 练习题

- [UVA 10918 — Tri Tiling](https://onlinejudge.org/external/109/10918.pdf)
- [Codeforces 26C — Parquet](https://codeforces.com/problemset/problem/26/C)
