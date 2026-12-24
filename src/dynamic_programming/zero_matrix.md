---
tags:
  - Translated
---

# 最大全零子矩阵

给定一个由 \(0\) 和 \(1\) 组成的 \(n\times m\) 矩阵，求只包含 \(0\) 的最大矩形子矩阵面积。

核心思路是把二维矩阵逐行转化为“柱状高度”，再使用单调栈解决每一行对应的最大矩形问题。

## 维护每列最近的障碍

处理第 \(i\) 行时，令 \(d[j]\) 表示第 \(j\) 列在当前行上方最近一个值为 \(1\) 的行号。若此前没有出现过 \(1\)，则令 \(d[j]=-1\)。

扫描到新的一行时，只要当前格子为 \(1\)，就更新：

\[
d[j]=i
\]

于是，以第 \(i\) 行为底、以第 \(j\) 列为内部列的全零矩形，其最大高度为：

\[
h[j]=i-d[j]
\]

## 单调栈寻找最大宽度

固定底边为第 \(i\) 行。对于每一列 \(j\)，希望向左右扩展，直到遇到某列 \(k\) 满足：

\[
d[k]>d[j]
\]

因为这意味着该列最近的障碍比当前列更靠下，会阻断当前高度的矩形。

分别从左向右、从右向左扫描，使用单调栈找到最近的严格更大元素位置：

- \(L[j]\)：左侧最近的 \(d[k]>d[j]\) 的位置，不存在时为 \(-1\)；
- \(R[j]\)：右侧最近的 \(d[k]>d[j]\) 的位置，不存在时为 \(m\)。

于是以第 \(j\) 列为代表的矩形面积为：

\[
(i-d[j])\cdot(R[j]-L[j]-1)
\]

枚举所有行和列取最大值即可。

## 实现

~~~cpp
int max_zero_submatrix(const vector<vector<int>>& a) {
    int n = (int)a.size();
    int m = (int)a[0].size();

    int ans = 0;
    vector<int> d(m, -1), left(m), right(m);
    stack<int> st;

    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < m; ++j)
            if (a[i][j] != 0)
                d[j] = i;

        while (!st.empty()) st.pop();
        for (int j = 0; j < m; ++j) {
            while (!st.empty() && d[st.top()] <= d[j])
                st.pop();
            left[j] = st.empty() ? -1 : st.top();
            st.push(j);
        }

        while (!st.empty()) st.pop();
        for (int j = m - 1; j >= 0; --j) {
            while (!st.empty() && d[st.top()] <= d[j])
                st.pop();
            right[j] = st.empty() ? m : st.top();
            st.push(j);
        }

        for (int j = 0; j < m; ++j)
            ans = max(ans, (i - d[j]) * (right[j] - left[j] - 1));
    }
    return ans;
}
~~~

## 复杂度

每一行中，每个下标最多入栈、出栈一次，因此单行处理为 \(O(m)\)。总时间复杂度为：

\[
O(nm)
\]

除输入矩阵外，额外空间复杂度为 \(O(m)\)。

## 相关问题

若要求最大全 1 子矩阵，可以把矩阵中的 \(0\) 与 \(1\) 角色互换。若矩阵元素是任意字符或布尔值，只需调整障碍条件。
