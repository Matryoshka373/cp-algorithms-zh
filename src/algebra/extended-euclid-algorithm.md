---
tags:
  - Translated
---

# 扩展欧几里得算法

普通欧几里得算法求两个整数的最大公约数。**扩展欧几里得算法**进一步求出整数 \(x,y\)，使得：

\[
ax+by=\gcd(a,b)
\]

这一等式称为 Bézout 等式。它在求模逆元、解线性丢番图方程等问题中非常重要。

## 算法推导

设 \(g=\gcd(a,b)\)。当 \(b=0\) 时：

\[
a\cdot1+0\cdot0=a
\]

因此可以取 \(x=1,y=0\)。

当 \(b\ne0\) 时，先递归求解：

\[
bx'+(a\bmod b)y'=\gcd(b,a\bmod b)
\]

根据欧几里得算法，右侧等于 \(\gcd(a,b)\)。又因为

\[
a\bmod b=a-\left\lfloor\frac ab\right\rfloor b
\]

代入并整理：

\[
by'+\left(a-\left\lfloor\frac ab\right\rfloor b\right)x'
=ax'+b\left(y'-\left\lfloor\frac ab\right\rfloor x'\right)
\]

所以原方程的一组系数为：

\[
x=y',\qquad
y=x'-\left\lfloor\frac ab\right\rfloor y'
\]

## 递归实现

~~~cpp
long long extended_gcd(long long a, long long b,
                       long long& x, long long& y) {
    if (b == 0) {
        x = 1;
        y = 0;
        return a;
    }

    long long x1, y1;
    long long g = extended_gcd(b, a % b, x1, y1);

    x = y1;
    y = x1 - (a / b) * y1;
    return g;
}
~~~

在常见竞赛场景中通常输入非负整数。若允许负数，应统一处理符号，保证返回的 GCD 为非负数。

## 线性丢番图方程

考虑方程：

\[
ax+by=c
\]

整数解存在的充要条件是：

\[
\gcd(a,b)\mid c
\]

扩展欧几里得算法先求出：

\[
ax_0+by_0=g,\quad g=\gcd(a,b)
\]

如果 \(g\mid c\)，将系数乘以 \(c/g\)，就得到一组整数解：

\[
x=x_0\frac cg,\qquad y=y_0\frac cg
\]

所有整数解还可以通过参数 \(t\in\mathbb Z\) 表示：

\[
x=x_0\frac cg+\frac bg t,\qquad
y=y_0\frac cg-\frac ag t
\]

## 复杂度

扩展欧几里得算法与普通欧几里得算法进行相同数量级的递归步骤，时间复杂度为：

\[
O(\log\min(a,b))
\]

## 相关算法

- [欧几里得算法](euclid-algorithm.md)
- [模逆元](module-inverse.md)
- [线性丢番图方程](linear-diophantine-equation.md)
