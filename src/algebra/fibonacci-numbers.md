---
tags:
  - Translated
---

# Fibonacci 数列

Fibonacci 数列定义为：

\[
F_0=0,\quad F_1=1,\quad
F_n=F_{n-1}+F_{n-2}\quad(n\ge2)
\]

数列开头为：

\[
0,1,1,2,3,5,8,13,21,34,55,\ldots
\]

## 线性迭代

从 \(F_0,F_1\) 开始，每次只保留最近两项即可：

~~~cpp
long long fib(int n) {
    long long a = 0, b = 1;
    for (int i = 0; i < n; ++i) {
        long long c = a + b;
        a = b;
        b = c;
    }
    return a;
}
~~~

时间复杂度为 \(O(n)\)，额外空间复杂度为 \(O(1)\)。注意 Fibonacci 数增长很快，普通 64 位整数只能存储有限范围内的项。

## 矩阵快速幂

递推关系可以写成矩阵乘法：

\[
\begin{pmatrix}F_{n+1}\\F_n\end{pmatrix}
=
\begin{pmatrix}1&1\\1&0\end{pmatrix}
\begin{pmatrix}F_n\\F_{n-1}\end{pmatrix}
\]

因此：

\[
\begin{pmatrix}1&1\\1&0\end{pmatrix}^{n}
=
\begin{pmatrix}F_{n+1}&F_n\\F_n&F_{n-1}\end{pmatrix}
\]

矩阵乘法满足结合律，可以使用[快速幂](binary-exp.md)将时间复杂度降到 \(O(\log n)\)。若题目要求对某个模数取余，每次矩阵乘法后都应取模，并注意中间乘积的溢出。

## 快速倍增法

矩阵恒等式还可以推出：

\[
F_{2k}=F_k(2F_{k+1}-F_k)
\]

\[
F_{2k+1}=F_k^2+F_{k+1}^2
\]

因此，只要求出 \(F_k,F_{k+1}\)，就能同时得到偶数下标和奇数下标对应的 Fibonacci 数。

下面的函数返回一对数 \((F_n,F_{n+1})\)，并在每一步取模：

~~~cpp
pair<long long, long long> fib(long long n, long long mod) {
    if (n == 0) return {0, 1};

    auto [a, b] = fib(n >> 1, mod);
    long long c = a * ((2 * b % mod - a + mod) % mod) % mod;
    long long d = (a * a % mod + b * b % mod) % mod;

    if (n & 1)
        return {d, (c + d) % mod};
    return {c, d};
}
~~~

该实现适用于中间乘积能够安全放入所选整数类型的模数范围。若模数可能接近 64 位上限，需要用更宽整数类型完成乘法。

快速倍增法的时间复杂度为 \(O(\log n)\)，递归深度为 \(O(\log n)\)。

## 一些性质

**Cassini 恒等式：**

\[
F_{n-1}F_{n+1}-F_n^2=(-1)^n
\]

**加法公式：**

\[
F_{n+k}=F_kF_{n+1}+F_{k-1}F_n
\]

**GCD 恒等式：**

\[
\gcd(F_m,F_n)=F_{\gcd(m,n)}
\]

连续 Fibonacci 数还是欧几里得算法的最坏情况输入之一，参见[欧几里得算法](euclid-algorithm.md)。

## 复杂度对比

| 方法 | 时间复杂度 | 额外空间 |
|---|---:|---:|
| 线性迭代 | \(O(n)\) | \(O(1)\) |
| 矩阵快速幂 | \(O(\log n)\) | 取决于矩阵实现 |
| 快速倍增 | \(O(\log n)\) | \(O(\log n)\) 递归栈 |
