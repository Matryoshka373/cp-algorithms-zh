---
tags:
  - Translated
---

# 阶乘中某个整数的最大幂次

给定正整数 \(n,k\)，求最大的整数 \(x\)，使得：

\[
k^x\mid n!
\]

核心是计算质因子在阶乘中的指数。

## k 为质数

若 \(k=p\) 为质数，那么 \(n!\) 中质因子 \(p\) 的指数为：

\[
\nu_p(n!)=
\left\lfloor\frac np\right\rfloor+
\left\lfloor\frac n{p^2}\right\rfloor+
\left\lfloor\frac n{p^3}\right\rfloor+\cdots
\]

这是 Legendre 公式。第一项统计至少含一个 \(p\) 的倍数，第二项额外统计至少含两个 \(p\) 因子的倍数，依此类推。

~~~cpp
long long factorial_prime_power(long long n, long long p) {
    long long ans = 0;
    while (n > 0) {
        n /= p;
        ans += n;
    }
    return ans;
}
~~~

循环只需 \(O(\log_p n)\) 次。

## k 为合数

先分解：

\[
k=p_1^{e_1}p_2^{e_2}\cdots p_t^{e_t}
\]

若 \(k^x\) 整除 \(n!\)，则对每个质因子 \(p_i\) 都必须满足：

\[
xe_i\le \nu_{p_i}(n!)
\]

因此答案为：

\[
\boxed{
x=\min_i
\left\lfloor
\frac{\nu_{p_i}(n!)}{e_i}
\right\rfloor
}
\]

若已知 \(k\) 的质因数分解，总复杂度为 \(O(t\log n)\)，其中 \(t\) 是不同质因子数量。
