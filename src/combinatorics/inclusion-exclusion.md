---
tags:
  - Translated
---

# 容斥原理（Inclusion–Exclusion）

容斥原理用于计算多个集合并集的大小。它通过先加上各集合大小，再减去两两交集，随后加回三重交集，以此交替修正重复计数。

## 两个集合

对两个有限集合 \(A,B\)：

\[
|A\cup B|=|A|+|B|-|A\cap B|
\]

## 三个集合

\[
\begin{aligned}
|A\cup B\cup C|
={}&|A|+|B|+|C|\\
&-|A\cap B|-|A\cap C|-|B\cap C|\\
&+|A\cap B\cap C|
\end{aligned}
\]

三重交集中的元素最初被计算三次，又在两两交集里被减去三次，因此需要再加回一次。

## 一般形式

对有限集合 \(A_1,\ldots,A_n\)：

\[
\left|\bigcup_{i=1}^{n}A_i\right|
=
\sum_{\emptyset\ne S\subseteq\{1,\ldots,n\}}
(-1)^{|S|+1}
\left|\bigcap_{i\in S}A_i\right|
\]

对所有非空子集求交集大小，奇数个集合的交集加上，偶数个集合的交集减去。

## 例子：统计不被若干数整除的整数

求区间 \([1,N]\) 中，不能被给定整数 \(a_1,\ldots,a_k\) 中任何一个整除的整数个数。

先用容斥原理计算至少被一个数整除的个数：

\[
\left|\bigcup_i A_i\right|
=
\sum_{\emptyset\ne S}
(-1)^{|S|+1}
\left\lfloor\frac{N}{\operatorname{lcm}(a_i:i\in S)}\right\rfloor
\]

其中 \(A_i\) 表示能被 \(a_i\) 整除的数。最终用 \(N\) 减去并集大小即可得到答案。

## 位掩码实现

当集合数量 \(k\) 较小时，可以枚举所有非空子集。子集符号由其中元素个数的奇偶性决定。

~~~cpp
long long count_divisible_union(long long n,
                                const vector<long long>& a) {
    int k = (int)a.size();
    long long ans = 0;

    for (int mask = 1; mask < (1 << k); ++mask) {
        long long l = 1;
        int bits = 0;
        bool too_large = false;

        for (int i = 0; i < k; ++i) {
            if (mask >> i & 1) {
                ++bits;
                long long g = std::gcd(l, a[i]);
                long long factor = a[i] / g;
                if (l > n / factor) {
                    too_large = true;
                    break;
                }
                l *= factor;
            }
        }

        if (too_large) continue;
        long long term = n / l;
        if (bits & 1) ans += term;
        else ans -= term;
    }
    return ans;
}
~~~

当最小公倍数超过 \(N\) 时，对应交集为空，可以跳过。代码在乘法前进行检查，避免计算 lcm 时溢出。子集枚举时间复杂度为 \(O(2^k\cdot k)\)，适合 \(k\) 较小的场景。

## 常见应用

容斥原理常用于统计至少满足若干条件之一的对象数量、计算互质数数量、处理错排与限制排列，以及计数字符串、集合或图中满足多个限制的方案。

## 相关算法

- [欧拉函数](../algebra/phi-function.md)
- [二项式系数](binomial-coefficients.md)
