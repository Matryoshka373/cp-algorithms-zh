---
tags:
  - Translated
---

# 二项式系数

二项式系数记作 \(\binom nk=\frac{n!}{k!(n-k)!}\)，表示从 \(n\) 个不同元素中选出 \(k\) 个元素的方案数。约定当 \(k<0\) 或 \(k>n\) 时，二项式系数为 \(0\)。

## 基本性质

对称性：

\[
\binom nk=\binom n{n-k}
\]

Pascal 恒等式：

\[
\binom nk=\binom{n-1}{k-1}+\binom{n-1}{k}
\]

二项式定理：

\[
(x+y)^n=\sum_{k=0}^{n}\binom nkx^ky^{n-k}
\]

## Pascal 递推

直接使用二维动态规划：

~~~cpp
vector<vector<long long>> C(n + 1, vector<long long>(n + 1, 0));
for (int i = 0; i <= n; ++i) {
    C[i][0] = C[i][i] = 1;
    for (int j = 1; j < i; ++j)
        C[i][j] = C[i - 1][j - 1] + C[i - 1][j];
}
~~~

时间与空间复杂度均为 \(O(n^2)\)。若只需要最后一行，可以优化到 \(O(n)\) 空间，并让内层循环倒序更新。

## 阶乘与模逆元

若模数 \(p\) 是质数，且 \(n<p\)，可以预处理阶乘和阶乘逆元：

\[
fact[i]=i!\bmod p,\quad invfact[i]=(i!)^{-1}\bmod p
\]

于是：

\[
\binom nk\bmod p=
fact[n]\cdot invfact[k]\cdot invfact[n-k]\bmod p
\]

~~~cpp
vector<long long> fact(n + 1), invfact(n + 1);
fact[0] = 1;
for (int i = 1; i <= n; ++i)
    fact[i] = fact[i - 1] * i % p;

invfact[n] = binpow(fact[n], p - 2, p);
for (int i = n; i >= 1; --i)
    invfact[i - 1] = invfact[i] * i % p;

long long binom(int n, int k) {
    if (k < 0 || k > n) return 0;
    return fact[n] * invfact[k] % p * invfact[n - k] % p;
}
~~~

这里要求 \(p\) 为质数且 \(n<p\)，否则 \(n!\bmod p\) 可能为零，无法求逆。中间乘积应使用足够宽的整数类型。

## n 不小于模数时

当 \(n\ge p\) 时，阶乘法不能直接套用。常见方法包括 Lucas 定理、质因子指数计算，以及去掉模数质因子后的阶乘算法。具体方法取决于 \(n,p\) 的范围。

## 相关算法

- [模逆元](../algebra/module-inverse.md)
- [阶乘模质数](../algebra/factorial-modulo.md)
- [Catalan 数](catalan-numbers.md)
