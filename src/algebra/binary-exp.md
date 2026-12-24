---
tags:
  - Translated
---

# 快速幂（二进制幂）

快速幂用于高效计算 \(a^n\)，其中 \(n\) 是非负整数。朴素方法需要 \(O(n)\) 次乘法，而快速幂只需要 \(O(\log n)\) 次乘法。

它的核心是利用指数的二进制表示，也称为**平方求幂（exponentiation by squaring）**。

## 算法思想

例如：

\[
3^{13}=3^{1101_2}=3^8\cdot3^4\cdot3^1
\]

指数 \(13\) 的二进制表示为 \(1101\)，因此只需要计算 \(3^1,3^2,3^4,3^8\)，再把对应二进制位为 \(1\) 的幂相乘。

相邻的幂可以通过平方得到：

\[
a^{2^{k+1}}=(a^{2^k})^2
\]

所以我们每次将底数平方，同时将指数右移一位。

## 迭代实现

~~~cpp
long long binpow(long long a, long long b) {
    long long res = 1;
    while (b > 0) {
        if (b & 1)
            res = res * a;
        a = a * a;
        b >>= 1;
    }
    return res;
}
~~~

循环不变量可以理解为：已经处理过的二进制位所对应的因子，已经全部乘入答案 res；当前 a 对应尚未处理的最低位权值。

## 递归实现

利用指数的奇偶性：

\[
a^n=
\begin{cases}
1,&n=0,\\
(a^{n/2})^2,&n>0\text{ 且 }n\text{ 为偶数},\\
(a^{\lfloor n/2\rfloor})^2\cdot a,&n\text{ 为奇数}.
\end{cases}
\]

~~~cpp
long long binpow(long long a, long long b) {
    if (b == 0) return 1;
    long long res = binpow(a, b / 2);
    if (b & 1) return res * res * a;
    return res * res;
}
~~~

两种写法的时间复杂度都是 \(O(\log n)\)。迭代版没有递归调用开销，通常更简洁。

## 取模快速幂

竞赛中常见的问题是计算：

\[
a^n\bmod m
\]

利用模运算与乘法的相容性：

\[
(ab)\bmod m=((a\bmod m)(b\bmod m))\bmod m
\]

可以在每一步乘法后取模：

~~~cpp
long long binpow(long long a, long long b, long long mod) {
    a %= mod;
    long long res = 1 % mod;
    while (b > 0) {
        if (b & 1)
            res = (__int128)res * a % mod;
        a = (__int128)a * a % mod;
        b >>= 1;
    }
    return res;
}
~~~

这里使用 __int128 暂存乘积，避免两个 long long 相乘时先发生溢出。若编译器不支持该类型，需要根据模数范围选用其他安全乘法方法。要求模数 mod 为正数，指数 b 为非负数。

## 重要应用

**矩阵快速幂。** 矩阵乘法满足结合律，因此可以用同样的二进制拆分方式计算矩阵的 \(n\) 次幂。常用于 Fibonacci 数列、固定长度路径计数、线性递推等问题。

**置换快速幂。** 如果一个置换需要重复应用 \(k\) 次，可以通过置换的复合与平方完成幂运算。

**快速重复变换。** 只要运算满足结合律，并且可以高效地执行“平方”和“合并”，就可能使用快速幂思想。

## 复杂度

- 时间复杂度：\(O(\log n)\) 次乘法。
- 额外空间复杂度：迭代版为 \(O(1)\)，递归版为 \(O(\log n)\) 调用栈。

## 相关算法

- [模逆元](module-inverse.md)：使用快速幂求质数模数下的乘法逆元。
- [Fibonacci 数](fibonacci-numbers.md)：可用矩阵快速幂求第 \(n\) 项。
