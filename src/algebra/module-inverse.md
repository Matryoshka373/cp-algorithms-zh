---
tags:
  - Translated
---

# 模逆元（Modular Multiplicative Inverse）

给定整数 \(a\) 和正整数模数 \(m\)，若存在整数 \(x\) 满足

\[
ax\equiv1\pmod m
\]

则称 \(x\) 为 \(a\) 模 \(m\) 的乘法逆元，记作 \(a^{-1}\)。

模逆元并不总是存在。它存在的充要条件是：

\[
\gcd(a,m)=1
\]

例如，\(2\) 模 \(4\) 不存在逆元，因为无论取什么整数 \(x\)，\(2x\) 都不可能模 \(4\) 余 \(1\)。

## 方法一：扩展欧几里得算法

若 \(\gcd(a,m)=1\)，扩展欧几里得算法可以求出整数 \(x,y\)，使得：

\[
ax+my=1
\]

两边对 \(m\) 取模，得到：

\[
ax\equiv1\pmod m
\]

因此 \(x\) 就是所求逆元。

~~~cpp
long long inv_mod(long long a, long long m) {
    long long x, y;
    long long g = extended_gcd(a, m, x, y);
    if (g != 1) return -1; // 逆元不存在
    return (x % m + m) % m;
}
~~~

扩展欧几里得算法需要先实现，参见[扩展欧几里得算法](extended-euclid-algorithm.md)。最后的归一化操作用于把可能为负数的系数转换为模 \(m\) 意义下的标准非负余数。

时间复杂度为 \(O(\log m)\)。

## 方法二：费马小定理与欧拉定理

若 \(m\) 是质数，费马小定理给出：

\[
a^{m-1}\equiv1\pmod m
\]

当 \(a\not\equiv0\pmod m\) 时，两边乘以 \(a^{-1}\)，得到：

\[
a^{-1}\equiv a^{m-2}\pmod m
\]

因此可以用快速幂计算：

~~~cpp
long long inv_mod_prime(long long a, long long p) {
    return binpow(a, p - 2, p);
}
~~~

其中 p 必须是质数，且 a 不能被 p 整除。

更一般地，若 \(\gcd(a,m)=1\)，欧拉定理给出：

\[
a^{\varphi(m)}\equiv1\pmod m
\]

于是：

\[
a^{-1}\equiv a^{\varphi(m)-1}\pmod m
\]

但当模数为合数时，求 \(\varphi(m)\) 往往需要先分解模数，因此未必比扩展欧几里得算法更方便。

## 质数模数下批量求逆元

若模数 \(p\) 为质数，可以在线性时间内预处理所有 \(1\le a<p\) 的逆元。对 \(a>1\)，令

\[
p=\left\lfloor\frac pa\right\rfloor a+(p\bmod a)
\]

整理可得递推式：

\[
inv[a]=p-\left\lfloor\frac pa\right\rfloor
inv[p\bmod a]\bmod p
\]

~~~cpp
vector<long long> inv(p);
inv[1] = 1;
for (int a = 2; a < p; ++a) {
    inv[a] = p - (p / a) * inv[p % a] % p;
}
~~~

该递推依赖于 p 为质数，且 \(1\le a<p\)。实际使用时，乘法中间结果也应根据模数范围选择足够宽的整数类型。

## 复杂度与注意事项

| 方法 | 条件 | 时间复杂度 |
|---|---|---:|
| 扩展欧几里得 | \(\gcd(a,m)=1\) | \(O(\log m)\) |
| 快速幂 + 费马小定理 | 模数为质数且 \(a\not\equiv0\) | \(O(\log m)\) |
| 递推批量求逆元 | 模数为质数，预处理 \(1\ldots p-1\) | \(O(p)\) |

使用逆元前，首先确认逆元是否存在。不能仅因为模数很常见或代码能输出一个数，就认为该数一定是合法逆元。
