---
tags:
  - Translated
---

# 生成所有 K-组合

给定自然数 \(N,K\)，从集合 \(\{1,2,\ldots,N\}\) 中选出恰好 \(K\) 个元素。目标是生成所有大小为 \(K\) 的子集。

## 按字典序生成

第一个组合为：

\[
(1,2,\ldots,K)
\]

假设当前组合为 \(a_0<a_1<\cdots<a_{K-1}\)。从右向左寻找最右侧仍能增大的位置 \(i\)。该位置的最大允许值为：

\[
a_i\le N-K+i+1
\]

找到后，将 \(a_i\) 加一，并把它之后的元素依次设为前一个元素加一。若不存在这样的位置，说明已经生成最后一个组合。

~~~cpp
bool next_combination(vector<int>& a, int n) {
    int k = (int)a.size();

    for (int i = k - 1; i >= 0; --i) {
        if (a[i] < n - k + i + 1) {
            ++a[i];
            for (int j = i + 1; j < k; ++j)
                a[j] = a[j - 1] + 1;
            return true;
        }
    }
    return false;
}
~~~

完整枚举：

~~~cpp
vector<int> a(k);
iota(a.begin(), a.end(), 1);

do {
    // 处理当前组合 a
} while (next_combination(a, n));
~~~

每次生成下一个组合的时间复杂度为 \(O(K)\)，组合总数为 \(\binom NK\)。

## 相邻组合只改变少量元素

若希望相邻组合之间只发生一次删除和一次添加，可以使用 Gray Code 的思想。把子集表示为二进制掩码，Gray Code 的相邻项只改变一个二进制位；筛选其中恰好含有 \(K\) 个 1 的掩码，可以得到相邻组合之间只交换一个元素的循环顺序。

直接枚举全部 \(2^N\) 个掩码再筛选的方式，时间复杂度为 \(O(2^N)\)。若 \(K\) 固定且 \(N\) 较大，应考虑只生成合法组合的递归算法。

## 练习与应用

组合生成常用于枚举子集、搜索、回溯以及构造测试数据。若组合总数本身非常大，输出全部组合的时间也会很大，这是输出规模带来的下界。

## 相关算法

- [二项式系数](binomial-coefficients.md)
- [Gray Code](../algebra/gray-code.md)
