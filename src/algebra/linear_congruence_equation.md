---
tags:
  - Translated
---

# 线性同余方程

线性同余方程具有形式：

\[
ax\equiv b\pmod n
\]

其中 \(a,b,n\) 已知，要求整数 \(x\)。通常先寻找模 \(n\) 意义下的解，即 \(0\le x<n\)。

## 当 a 与 n 互质时

若 \(\gcd(a,n)=1\)，则 \(a\) 存在模 \(n\) 的乘法逆元 \(a^{-1}\)。方程两边同乘逆元：

\[
\boxed{x\equiv ba^{-1}\pmod n}
\]

此时解在模 \(n\) 意义下唯一。

## 一般情况：使用最大公约数

令 \(g=\gcd(a,n)\)。

若 \(g\nmid b\)，则方程无解。若 \(g\mid b\)，将 \(a,b,n\) 同时除以 \(g\)，得到：

\[
\frac agx\equiv\frac bg\pmod{\frac ng}
\]

此时 \(\gcd(a/g,n/g)=1\)，可以使用模逆元求得一个解：

\[
x_0\equiv
\frac bg\left(\frac ag\right)^{-1}
\pmod{\frac ng}
\]

## 全部解的数量与形式

当 \(g\mid b\) 时，原方程在模 \(n\) 意义下恰好有 \(g\) 个不同解：

\[
\boxed{
x_i\equiv x_0+i\frac ng\pmod n,
\quad i=0,1,\ldots,g-1
}
\]

因此，解的数量要么为 \(0\)，要么为 \(\gcd(a,n)\)。

## 实现

~~~cpp
vector<long long> solve_linear_congruence(
    long long a, long long b, long long n
) {
    long long g = std::gcd(llabs(a), n);
    if (b % g != 0) return {};

    long long aa = a / g;
    long long bb = b / g;
    long long nn = n / g;

    long long x, y;
    long long d = extended_gcd(llabs(aa), nn, x, y);
    if (aa < 0) x = -x;

    long long x0 = (x * bb % nn + nn) % nn;
    vector<long long> ans;
    for (long long i = 0; i < g; ++i)
        ans.push_back((x0 + i * nn) % n);
    return ans;
}
~~~

该实现假设 \(n>0\)，扩展欧几里得函数已定义，并且乘法中间结果不会溢出。若 \(n=1\)，所有整数在模 \(1\) 意义下等价，可单独处理这一边界。

## 与丢番图方程的联系

同余方程可以改写为：

\[
ax+nk=b
\]

其中 \(x,k\) 都是整数。这正是二元线性丢番图方程，因此也可以直接用扩展欧几里得算法求解。

## 相关算法

- [模逆元](module-inverse.md)
- [欧几里得算法](euclid-algorithm.md)
- [扩展欧几里得算法](extended-euclid-algorithm.md)
- [线性丢番图方程](linear-diophantine-equation.md)
