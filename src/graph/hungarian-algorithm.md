---
tags:
  - Translated
---

# 匈牙利算法（Hungarian Algorithm）

匈牙利算法用于求解二分图最小权完美匹配，也称指派问题（Assignment Problem）。

给定 \(n\) 个任务和 \(m\) 个工作人员，分配每个任务给一个工作人员，每人至多承担一个任务，并使总成本最小。矩阵形式为：

\[
\min \sum_{i=1}^{n} a_{i,p_i}
\]

其中 \(p_i\) 互不相同。以下实现支持 \(n\le m\)，即每行必须匹配一个不同的列。

## 势能与相等子图

维护行势能 \(u_i\) 与列势能 \(v_j\)，使：

\[
u_i+v_j\le a_{ij}
\]

当某个位置满足等号时，称其为相等边。若相等边中存在覆盖所有行的匹配，则该匹配一定最优：对匹配边求和后，匹配成本恰好等于势能总和，而任何匹配成本都不小于该势能下界。

算法不断调整势能，使相等子图中的匹配逐渐扩展，直到找到覆盖所有行的匹配。

## O(n²m) 实现

~~~cpp
long long hungarian(const vector<vector<long long>>& a,
                    vector<int>& assignment) {
    int n = (int)a.size();
    int m = (int)a[0].size();
    const long long INF = (1LL << 62);

    // 要求 n <= m
    vector<long long> u(n + 1), v(m + 1);
    vector<int> p(m + 1), way(m + 1);

    for (int i = 1; i <= n; ++i) {
        p[0] = i;
        int j0 = 0;
        vector<long long> minv(m + 1, INF);
        vector<bool> used(m + 1, false);

        do {
            used[j0] = true;
            int i0 = p[j0];
            long long delta = INF;
            int j1 = 0;

            for (int j = 1; j <= m; ++j) {
                if (used[j]) continue;

                long long cur = a[i0 - 1][j - 1] - u[i0] - v[j];
                if (cur < minv[j]) {
                    minv[j] = cur;
                    way[j] = j0;
                }
                if (minv[j] < delta) {
                    delta = minv[j];
                    j1 = j;
                }
            }

            for (int j = 0; j <= m; ++j) {
                if (used[j]) {
                    u[p[j]] += delta;
                    v[j] -= delta;
                } else {
                    minv[j] -= delta;
                }
            }
            j0 = j1;
        } while (p[j0] != 0);

        do {
            int j1 = way[j0];
            p[j0] = p[j1];
            j0 = j1;
        } while (j0 != 0);
    }

    assignment.assign(n, -1);
    for (int j = 1; j <= m; ++j)
        if (p[j] != 0)
            assignment[p[j] - 1] = j - 1;

    return -v[0];
}
~~~

返回最小总成本，assignment[i] 表示第 i 行匹配到的列。矩阵应非空且每行长度相同。若某些指派不允许，可以用足够大的 INF 表示，但需确保运算不溢出且存在可行匹配。

## 最大权匹配

若目标是最大化权值，可以把每个权值取相反数，转化为最小化问题。若矩阵为长方形且 \(n>m\)，需要转置矩阵或调整匹配方向。

## 复杂度

时间复杂度为 \(O(n^2m)\)，空间复杂度为 \(O(n+m)\)。对于方阵 \(n=m\)，时间复杂度为 \(O(n^3)\)。

## 相关算法

- [二分图最大匹配](kuhn_maximum_bipartite_matching.md)
- [最小费用最大流](min_cost_flow.md)
