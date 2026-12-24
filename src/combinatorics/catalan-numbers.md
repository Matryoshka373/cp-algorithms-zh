---
tags:
  - Translated
---

# Catalan 数

Catalan 数列是组合数学中常见的一类整数序列，记作 \(C_n\)，定义为：

\[
C_0=1,\qquad C_n=\sum_{i=0}^{n-1}C_iC_{n-1-i}
\]

前几项为 \(1,1,2,5,14,42,132,\ldots\)。

## 常用公式

Catalan 数的闭式为：

\[
\boxed{C_n=\frac{1}{n+1}\binom{2n}{n}}
\]

也可以写成：

\[
C_n=\frac{(2n)!}{n!(n+1)!}
\]

递推式还可以写成：

\[
C_n=C_{n-1}\frac{4n-2}{n+1}
\]

使用整数运算时，要注意先约分或采用足够宽的整数类型，避免中间乘积溢出。

## 动态规划计算

根据定义直接计算：

~~~cpp
vector<long long> catalan(n + 1, 0);
catalan[0] = 1;

for (int i = 1; i <= n; ++i) {
    for (int j = 0; j < i; ++j)
        catalan[i] += catalan[j] * catalan[i - 1 - j];
}
~~~

时间复杂度为 \(O(n^2)\)，空间复杂度为 \(O(n)\)。

## 模质数计算

若需要对质数 \(p\) 取模，且 \(2n<p\)，可以使用二项式系数与模逆元：

\[
C_n\equiv \binom{2n}{n}(n+1)^{-1}\pmod p
\]

该条件可以保证相关阶乘不被 \(p\) 整除。若 \(n+1\equiv0\pmod p\)，逆元不存在，需要使用适合当前范围的其他方法。

## 典型计数问题

Catalan 数可以计数许多具有相同递推结构的问题：

- 长度为 \(2n\) 的合法括号序列数量；
- \(n\) 对括号的合法嵌套方式；
- \(n\) 个节点构成的不同形状二叉树数量；
- \(n\) 个元素的合法出栈序列数量；
- 凸 \(n+2\) 边形的三角剖分数量。

## 相关算法

- [二项式系数](binomial-coefficients.md)
- [括号序列](bracket_sequences.md)
