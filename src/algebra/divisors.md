---
tags:
  - Translated
---

# 约数个数与约数和

设正整数 \(n\) 的质因数分解为：

\[
n=p_1^{e_1}p_2^{e_2}\cdots p_k^{e_k}
\]

其中 \(p_i\) 两两不同且均为质数。可以直接从质因数分解得到 \(n\) 的约数个数和约数之和。

## 约数个数

一个约数中，质因子 \(p_i\) 可以出现 \(0,1,\ldots,e_i\) 次，共有 \(e_i+1\) 种选择。每种质因子的选择相互独立，因此：

\[
\boxed{d(n)=\prod_{i=1}^{k}(e_i+1)}
\]

例如 \(60=2^2\cdot3\cdot5\)，其约数个数为：

\[
d(60)=(2+1)(1+1)(1+1)=12
\]

## 约数之和

对每个质因子 \(p_i\)，可以选择 \(1,p_i,p_i^2,\ldots,p_i^{e_i}\)。根据乘法展开：

\[
\boxed{
\sigma(n)=
\prod_{i=1}^{k}
(1+p_i+p_i^2+\cdots+p_i^{e_i})
}
\]

每一项是等比数列，因此也可以写成：

\[
\sigma(n)=
\prod_{i=1}^{k}
\frac{p_i^{e_i+1}-1}{p_i-1}
\]

## 试除法实现

~~~cpp
pair<long long, long long> divisor_count_sum(long long n) {
    long long count = 1;
    long long sum = 1;

    for (long long p = 2; p <= n / p; ++p) {
        if (n % p != 0) continue;

        int e = 0;
        long long power = 1;
        long long geometric_sum = 1;

        while (n % p == 0) {
            n /= p;
            ++e;
            power *= p;
            geometric_sum += power;
        }

        count *= (e + 1);
        sum *= geometric_sum;
    }

    if (n > 1) {
        count *= 2;
        sum *= (1 + n);
    }

    return {count, sum};
}
~~~

代码返回约数个数与约数之和。对于足够大的输入，约数之和可能超出 long long 范围；此时需要使用更宽的数据类型或题目指定的模数。

## 乘法函数

若算术函数 \(f\) 满足：当 \(\gcd(a,b)=1\) 时，

\[
f(ab)=f(a)f(b)
\]

则称 \(f\) 为乘法函数。约数个数函数 \(d(n)\) 与约数和函数 \(\sigma(n)\) 都是乘法函数。

这个性质能把一个数的计算拆成互质因子部分的乘积，在数论问题中十分常见。

## 复杂度

使用试除法分解质因数的时间复杂度为 \(O(\sqrt n)\)，额外空间复杂度为 \(O(1)\)。若需要处理大量整数，可以结合筛法预处理最小质因子。
