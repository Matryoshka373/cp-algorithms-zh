---
tags:
  - Translated
---

# 离散对数（Discrete Logarithm）

离散对数问题是：给定整数 \(a,b,m\)，求最小的非负整数 \(x\)，使得：

\[
a^x\equiv b\pmod m
\]

与普通对数不同，离散对数是在有限模乘法结构中求指数。它在数论、密码学和模运算算法中都有重要应用。

## Baby-step Giant-step（BSGS）

先考虑 \(\gcd(a,m)=1\) 的情况。令：

\[
n=\lceil\sqrt m\rceil
\]

把指数写成 \(x=pn-q\)，其中 \(0\le q<n\)。于是：

\[
a^{pn-q}\equiv b\pmod m
\]

等价于：

\[
a^{pn}\equiv ba^q\pmod m
\]

预先保存所有 baby step：

\[
b a^q\bmod m,\quad 0\le q<n
\]

再枚举 giant step：

\[
a^{pn}\bmod m,\quad p=0,1,\ldots,n
\]

若两边出现相同值，就得到一个候选指数 \(x=pn-q\)。

## 实现框架

~~~cpp
long long discrete_log(long long a, long long b, long long mod) {
    a %= mod;
    b %= mod;

    long long n = (long long)sqrt((long double)mod) + 1;
    unordered_map<long long, long long> baby;

    long long cur = b;
    for (long long q = 0; q < n; ++q) {
        baby.emplace(cur, q);
        cur = (__int128)cur * a % mod;
    }

    long long factor = mod_pow(a, n, mod);
    cur = 1;

    for (long long p = 1; p <= n + 1; ++p) {
        cur = (__int128)cur * factor % mod;
        auto it = baby.find(cur);
        if (it != baby.end())
            return p * n - it->second;
    }
    return -1;
}
~~~

其中 mod_pow 是快速幂函数。该框架通过哈希表保存 baby step，期望查找时间为 \(O(1)\)。实际实现还应对输入化简、指数最小性和整数溢出作完整处理。

## 复杂度

- 时间复杂度：\(O(\sqrt m)\) 次模乘与哈希操作；
- 空间复杂度：\(O(\sqrt m)\)。

## 非互质情况

若 \(\gcd(a,m)\ne1\)，上述直接使用模逆元的标准推导不再适用。可以先通过反复提取最大公约数，将问题化简为互质情形；这一过程需要额外维护指数偏移和当前模数。不能直接把互质版本套在任意输入上。

## 相关算法

- [扩展欧几里得算法](extended-euclid-algorithm.md)
- [模逆元](module-inverse.md)
- [快速幂](binary-exp.md)
