---
tags:
  - Translated
---

# 欧拉函数（Euler's Totient Function）

欧拉函数记作 \(\varphi(n)\)，表示从 \(1\) 到 \(n\) 中与 \(n\) 互质的整数个数。若 \(\gcd(a,n)=1\)，则称 \(a\) 与 \(n\) 互质。

例如：

\[
\varphi(1)=1,\quad \varphi(6)=2,\quad
\varphi(10)=4
\]

其中与 \(10\) 互质且不超过 \(10\) 的数为 \(1,3,7,9\)。

## 重要性质

若 \(p\) 是质数，则：

\[
\varphi(p)=p-1
\]

若 \(p\) 是质数且 \(k\ge1\)，则：

\[
\varphi(p^k)=p^k-p^{k-1}
=p^k\left(1-\frac1p\right)
\]

若 \(\gcd(a,b)=1\)，欧拉函数满足乘法性：

\[
\varphi(ab)=\varphi(a)\varphi(b)
\]

设 \(n\) 的不同质因子为 \(p_1,p_2,\ldots,p_k\)，那么：

\[
\boxed{\varphi(n)=n\prod_{i=1}^{k}\left(1-\frac1{p_i}\right)}
\]

这个公式只需要知道 \(n\) 的不同质因子，不需要知道每个质因子的指数。

## 单个数的计算

通过试除法分解质因数，逐个应用公式：

~~~cpp
long long phi(long long n) {
    long long result = n;
    for (long long p = 2; p <= n / p; ++p) {
        if (n % p == 0) {
            result -= result / p;
            while (n % p == 0)
                n /= p;
        }
    }
    if (n > 1)
        result -= result / n;
    return result;
}
~~~

上述实现的时间复杂度为 \(O(\sqrt n)\)。

## 预处理 \(1\) 到 \(n\) 的欧拉函数

如果需要查询很多个数的欧拉函数，可以使用类似埃拉托斯特尼筛法的过程：

~~~cpp
vector<int> phi(n + 1);
for (int i = 0; i <= n; ++i)
    phi[i] = i;

for (int p = 2; p <= n; ++p) {
    if (phi[p] == p) { // p 是质数
        for (int j = p; j <= n; j += p)
            phi[j] -= phi[j] / p;
    }
}
~~~

时间复杂度为 \(O(n\log\log n)\)，空间复杂度为 \(O(n)\)。

## 欧拉定理与费马小定理

若 \(\gcd(a,m)=1\)，欧拉定理指出：

\[
a^{\varphi(m)}\equiv1\pmod m
\]

当 \(m\) 是质数时，\(\varphi(m)=m-1\)，上式变为费马小定理：

\[
a^{m-1}\equiv1\pmod m
\]

它们是求模逆元、处理大指数模运算的重要工具。

## 相关算法

- [埃拉托斯特尼筛法](sieve-of-eratosthenes.md)
- [模逆元](module-inverse.md)
- [质数测试](primality_tests.md)
