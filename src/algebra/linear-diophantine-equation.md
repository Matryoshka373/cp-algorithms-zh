---
tags:
  - Translated
---

# 线性丢番图方程

二元线性丢番图方程具有形式 \(ax+by=c\)，其中 \(a,b,c\) 已知，要求 \(x,y\) 为整数。

## 解存在的充要条件

令 \(g=\gcd(a,b)\)。方程有整数解，当且仅当 \(g\mid c\)。

这是因为 \(g\) 整除 \(a,b\)，所以任何线性组合 \(ax+by\) 都必须是 \(g\) 的倍数。反过来，贝祖定理保证存在整数 \(u,v\)，使得 \(au+bv=g\)。若 \(g\mid c\)，将等式两边乘以 \(c/g\)，即可得到一组解：

\[
x_0=u\frac cg,\qquad y_0=v\frac cg
\]

其中 \(u,v\) 可以由[扩展欧几里得算法](extended-euclid-algorithm.md)求出。

## 求一组整数解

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

bool find_solution(long long a, long long b, long long c,
                   long long& x, long long& y) {
    long long u, v;
    long long g = extended_gcd(llabs(a), llabs(b), u, v);
    if (g == 0) return c == 0;
    if (c % g != 0) return false;

    x = u * (c / g) * (a < 0 ? -1 : 1);
    y = v * (c / g) * (b < 0 ? -1 : 1);
    return true;
}
~~~

这里假设运算中间结果不会超出 long long。若 \(a=b=0\)，则 \(c=0\) 时任意整数对都是解，否则无解。

## 所有整数解

假设 \((x_0,y_0)\) 是一组解，且 \(g=\gcd(a,b)\)。那么对任意整数 \(k\)：

\[
\boxed{
x=x_0+k\frac bg,\qquad
y=y_0-k\frac ag
}
\]

仍然满足原方程。这就是全部整数解，因为两个解之差必须满足对应的齐次方程 \(a\Delta x+b\Delta y=0\)。

## 与线性同余方程的联系

将方程对 \(b\) 取模，可以得到 \(ax\equiv c\pmod b\)。因此，二元线性丢番图方程与线性同余方程密切相关。

## 复杂度与边界

- 使用扩展欧几里得算法求一组解：\(O(\log\min(|a|,|b|))\)。
- 若限制 \(x,y\) 的范围，可以先求参数 \(k\) 的可行区间，再枚举或计数。
- \(a=b=0\) 时必须单独处理。

## 相关算法

- [扩展欧几里得算法](extended-euclid-algorithm.md)
- [线性同余方程](linear_congruence_equation.md)
- [模逆元](module-inverse.md)
