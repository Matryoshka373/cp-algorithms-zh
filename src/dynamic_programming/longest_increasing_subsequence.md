---
tags:
  - Translated
---

# 最长递增子序列（LIS）

给定数组 \(a_1,a_2,\ldots,a_n\)，求一个最长的严格递增子序列。子序列要求保持原数组中的相对顺序，但不要求元素连续。

例如，数组 \(3,1,2,1,8,5,6\) 的一个最长递增子序列是 \(1,2,5,6\)，长度为 \(4\)。

## \(O(n^2)\) 动态规划

定义 \(d[i]\) 为**以 \(a_i\) 结尾**的最长递增子序列长度。

若 \(j<i\) 且 \(a_j<a_i\)，就可以把 \(a_i\) 接在以 \(a_j\) 结尾的子序列后面：

\[
d[i]=1+\max_{\substack{j<i\\a_j<a_i}}d[j]
\]

若不存在这样的 \(j\)，则 \(d[i]=1\)。答案为所有 \(d[i]\) 的最大值。

~~~cpp
vector<int> d(n, 1);
for (int i = 0; i < n; ++i) {
    for (int j = 0; j < i; ++j) {
        if (a[j] < a[i])
            d[i] = max(d[i], d[j] + 1);
    }
}
int ans = *max_element(d.begin(), d.end());
~~~

时间复杂度为 \(O(n^2)\)，空间复杂度为 \(O(n)\)。

## \(O(n\log n)\) 方法：维护结尾最小值

定义数组 \(tail\)，其中：

\[
tail[\ell-1]=
\text{长度为 }\ell\text{ 的递增子序列可能达到的最小结尾值}
\]

处理新元素 \(x\) 时：

- 若 \(x\) 大于所有 tail 中的元素，就把它追加到末尾；
- 否则，用 \(x\) 替换 tail 中第一个不小于 \(x\) 的元素。

因为 tail 始终保持有序，可以用二分查找定位替换位置。

~~~cpp
vector<int> tail;
for (int x : a) {
    auto it = lower_bound(tail.begin(), tail.end(), x);
    if (it == tail.end())
        tail.push_back(x);
    else
        *it = x;
}
int lis_length = (int)tail.size();
~~~

这里使用 lower_bound，因此求得的是**严格递增**子序列长度。若要求非递减子序列，应使用 upper_bound。

需要注意：tail 本身不一定是一条真实的子序列。它的作用是维护每种长度对应的最小结尾值，从而保证未来更容易接上新元素。

## 恢复一条 LIS

若需要输出具体子序列，可以额外记录每个位置的前驱下标，以及 tail 中每个长度对应的末尾元素下标。

~~~cpp
vector<int> tail, tail_idx(n), parent(n, -1);

for (int i = 0; i < n; ++i) {
    int x = a[i];
    int pos = lower_bound(tail.begin(), tail.end(), x) - tail.begin();

    if (pos > 0)
        parent[i] = tail_idx[pos - 1];

    if (pos == (int)tail.size())
        tail.push_back(x);
    else
        tail[pos] = x;

    tail_idx[pos] = i;
}

vector<int> lis;
if (!tail.empty()) {
    int v = tail_idx.back();
    while (v != -1) {
        lis.push_back(a[v]);
        v = parent[v];
    }
    reverse(lis.begin(), lis.end());
}
~~~

## 相关问题

- **最长非递减子序列**：允许相邻选择的值相等，二分位置改用 upper_bound。
- **LIS 的数量**：不仅要维护最大长度，还要汇总达到该长度的方案数，通常需要树状数组或线段树。
- **最少非递增子序列覆盖**：其最小数量等于原序列的 LIS 长度，这是 Dilworth 定理在序列上的一个典型应用。

## 复杂度

| 方法 | 时间复杂度 | 空间复杂度 |
|---|---:|---:|
| 朴素 DP | \(O(n^2)\) | \(O(n)\) |
| 二分优化 | \(O(n\log n)\) | \(O(n)\) |

## 练习题

- [CSES — Increasing Subsequence](https://cses.fi/problemset/task/1145)
- [AtCoder DP Q — Flowers](https://atcoder.jp/contests/dp/tasks/dp_q)
