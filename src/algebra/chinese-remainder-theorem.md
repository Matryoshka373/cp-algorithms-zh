---
tags:
  - Translated
---

# 中国剩余定理（CRT）

中国剩余定理研究如何求解一组同余方程，在模运算、数论构造以及大整数表示中都有重要应用。

## 两两互质模数下的定理

设模数 \(m_1,m_2,\ldots,m_k\) 两两互质，并给定：

\[
\begin{cases}
x\equiv a_1\pmod{m_1}\\
x\equiv a_2\pmod{m_2}\\
\vdots\\
x\equiv a_k\pmod{m_k}
\end{cases}
\]

令 \(M=m_1m_2\cdots m_k\)。中国剩余定理指出：该方程组存在解，并且解在模 \(M\) 意义下唯一。所有整数解相差 \(M\) 的整数倍。

例如：

\[
x\equiv2\pmod3,\quad
x\equiv3\pmod5,\quad
x\equiv2\pmod7
\]

其解为 \(x\equiv23\pmod{105}\)。

## 两个模数的构造

考虑：

\[
x\equiv a_1\pmod{m_1},\qquad
x\equiv a_2\pmod{m_2}
\]

且 \(\gcd(m_1,m_2)=1\)。

由扩展欧几里得算法，可以求出 \(u,v\)，使得：

\[
um_1+vm_2=1
\]

于是 \(u\) 是 \(m_1\) 模 \(m_2\) 的逆元，\(v\) 是 \(m_2\) 模 \(m_1\) 的逆元。构造：

\[
x=a_1(vm_2)+a_2(um_1)
\]

对 \(m_1\) 取模时，第一项化为 \(a_1\)，第二项为 \(0\)；对 \(m_2\) 取模时则相反。因此构造满足两个同余条件，最后对 \(m_1m_2\) 取模即可。

## 一般两两互质模数

令：

\[
M=\prod_{i=1}^{k}m_i,\qquad M_i=\frac{M}{m_i}
\]

由于模数两两互质，\(M_i\) 与 \(m_i\) 互质，因此存在逆元 \(N_i=M_i^{-1}\pmod{m_i}\)。于是：

\[
\boxed{
x\equiv\sum_{i=1}^{k}a_iM_iN_i\pmod M
}
\]

每一项在模 \(m_i\) 下只保留对应的 \(a_i\)，其余项均为零。

## 代码框架

以下代码假设模数两两互质，并且总模数与中间乘积均能放入 long long。大模数场景需要使用安全模乘或更宽整数。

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

long long mod_inverse(long long a, long long mod) {
    long long x, y;
    long long g = extended_gcd(a, mod, x, y);
    if (g != 1) return -1;
    return (x % mod + mod) % mod;
}

long long crt(const vector<long long>& a,
              const vector<long long>& m) {
    long long M = 1;
    for (long long mi : m) M *= mi;

    long long ans = 0;
    for (int i = 0; i < (int)m.size(); ++i) {
        long long Mi = M / m[i];
        long long Ni = mod_inverse(Mi, m[i]);
        if (Ni == -1) return -1;
        ans = (ans + a[i] * Mi % M * Ni) % M;
    }
    return (ans % M + M) % M;
}
~~~

## 模数不两两互质时

对于两个同余方程：

\[
x\equiv a_1\pmod{m_1},\qquad
x\equiv a_2\pmod{m_2}
\]

存在解的充要条件是：

\[
a_1\equiv a_2\pmod{\gcd(m_1,m_2)}
\]

若条件满足，解在模 \(\operatorname{lcm}(m_1,m_2)\) 意义下唯一。多个方程可以逐个合并，并在每一步检查是否存在解。

## Garner 算法

CRT 还可以用于用多个较小的互质模数表示一个较大的数。Garner 算法进一步将这种表示转换为混合进制形式，以便在不直接构造巨大乘积的情况下进行运算。详见 [Garner 算法](garners-algorithm.md)。

## 相关算法

- [扩展欧几里得算法](extended-euclid-algorithm.md)
- [模逆元](module-inverse.md)
- [线性同余方程](linear_congruence_equation.md)
