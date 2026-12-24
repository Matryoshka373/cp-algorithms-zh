---
tags:
  - Translated
---

# 欧几里得算法：求最大公约数

给定两个非负整数 \(a,b\)，最大公约数（Greatest Common Divisor，GCD）记作 \(\gcd(a,b)\)，表示同时整除二者的最大正整数。

约定当其中一个数为 \(0\) 时，\(\gcd(a,0)=a\)；当两个数都为 \(0\) 时，通常约定结果为 \(0\)，以便保持一些代数性质。

欧几里得算法能够在对数级时间内计算最大公约数。

## 算法原理

关键恒等式是：

\[
\gcd(a,b)=\gcd(b,a\bmod b)
\]

为什么成立？若整数 \(d\) 同时整除 \(a,b\)，那么它也整除 \(a-qb\)，特别是整除 \(a\bmod b\)。反过来，若 \(d\) 同时整除 \(b\) 和 \(a\bmod b\)，也就整除 \(a\)。因此两组数的公约数完全相同。

不断用较小数和余数替换原来的两个数，直到余数为零。此时另一个数就是最大公约数。

## 递归实现

~~~cpp
long long gcd(long long a, long long b) {
    return b == 0 ? a : gcd(b, a % b);
}
~~~

## 迭代实现

~~~cpp
long long gcd(long long a, long long b) {
    while (b != 0) {
        a %= b;
        swap(a, b);
    }
    return a;
}
~~~

C++17 起，标准库在 numeric 头文件中提供了 std::gcd。

## 时间复杂度

欧几里得算法的最坏情况与 Fibonacci 数列有关。连续的 Fibonacci 数是算法的最坏输入之一；而 Fibonacci 数列按指数速度增长，因此算法的迭代次数为：

\[
O(\log\min(a,b))
\]

## 多个数的最大公约数

GCD 满足结合律：

\[
\gcd(a,b,c)=\gcd(\gcd(a,b),c)
\]

所以可以从左到右累计计算多个整数的最大公约数。对 \(n\) 个数分别应用欧几里得算法即可。

## 最小公倍数

最小公倍数（Least Common Multiple，LCM）可以通过最大公约数求得：

\[
\operatorname{lcm}(a,b)=\frac{|a\cdot b|}{\gcd(a,b)}
\]

实现时先除以 GCD 再乘另一个数，可以降低中间结果溢出的风险：

~~~cpp
long long lcm(long long a, long long b) {
    return a / gcd(a, b) * b;
}
~~~

如果输入可能为负数，需根据题目要求处理绝对值；即使先除后乘，也仍需确认最终结果能放入所选整数类型。

## 二进制 GCD（Stein 算法）

二进制 GCD 尽量避免取模运算，只使用移位、比较和减法。它利用以下性质：

- 两数均为偶数：\(\gcd(2a,2b)=2\gcd(a,b)\)；
- 仅一个数为偶数：可以从偶数中去掉因子 \(2\)；
- 两数均为奇数：\(\gcd(a,b)=\gcd(|a-b|,\min(a,b))\)。

在某些环境中，这些操作可能比取模更快。实际表现取决于编译器、硬件和输入范围，普通竞赛代码通常直接使用标准库 GCD 即可。
