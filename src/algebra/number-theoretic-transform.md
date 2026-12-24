---
tags:
  - Translated
---

# 数论变换（NTT）

数论变换（Number Theoretic Transform，NTT）是有限域上的离散傅里叶变换。它可以在模意义下精确完成多项式卷积，避免复数 FFT 的浮点舍入误差。

## 原根与单位根

取质数模数 \(p\)，并选择满足 \(n\mid p-1\) 的变换长度 \(n\)。若 \(g\) 是模 \(p\) 的原根，则：

\[
\omega=g^{(p-1)/n}\pmod p
\]

是一个 \(n\) 次单位根。它满足 \(\omega^n\equiv1\pmod p\)，且对 \(0<k<n\)，有 \(\omega^k\not\equiv1\pmod p\)。

## 蝴蝶变换

将多项式按偶数次幂和奇数次幂拆分：

\[
A(x)=A_{\rm even}(x^2)+xA_{\rm odd}(x^2)
\]

于是长度为 \(n\) 的变换可以递归拆成两个长度为 \(n/2\) 的变换。迭代实现通常先按二进制反转顺序重排，再执行长度为 \(2,4,8,\ldots,n\) 的蝴蝶运算。

## 代码：模数 998244353

下面实现支持 \(n\) 为二次幂且 \(n\le2^{23}\)，因为：

\[
998244353-1=119\cdot2^{23}
\]

~~~cpp
#include <bits/stdc++.h>
using namespace std;

const int MOD = 998244353;
const int G = 3;

int mod_pow(int a, int e) {
    long long r = 1, x = a;
    while (e) {
        if (e & 1) r = r * x % MOD;
        x = x * x % MOD;
        e >>= 1;
    }
    return (int)r;
}

void ntt(vector<int>& a, bool invert) {
    int n = (int)a.size();
    if (n == 0 || (n & (n - 1)))
        throw invalid_argument("NTT length must be a power of two");
    if (n > (1 << 23))
        throw invalid_argument("NTT length exceeds modulus capacity");

    for (int i = 1, j = 0; i < n; ++i) {
        int bit = n >> 1;
        for (; j & bit; bit >>= 1) j ^= bit;
        j ^= bit;
        if (i < j) swap(a[i], a[j]);
    }

    for (int len = 2; len <= n; len <<= 1) {
        int wlen = mod_pow(G, (MOD - 1) / len);
        if (invert) wlen = mod_pow(wlen, MOD - 2);

        for (int i = 0; i < n; i += len) {
            long long w = 1;
            for (int j = 0; j < len / 2; ++j) {
                int u = a[i + j];
                int v = (int)(a[i + j + len / 2] * w % MOD);
                a[i + j] = u + v < MOD ? u + v : u + v - MOD;
                a[i + j + len / 2] = u - v >= 0 ? u - v : u - v + MOD;
                w = w * wlen % MOD;
            }
        }
    }

    if (invert) {
        int inv_n = mod_pow(n, MOD - 2);
        for (int& x : a)
            x = (long long)x * inv_n % MOD;
    }
}

vector<int> convolution(vector<int> a, vector<int> b) {
    if (a.empty() || b.empty()) return {};

    int need = (int)a.size() + (int)b.size() - 1;
    int n = 1;
    while (n < need) n <<= 1;

    a.resize(n);
    b.resize(n);
    ntt(a, false);
    ntt(b, false);

    for (int i = 0; i < n; ++i)
        a[i] = (long long)a[i] * b[i] % MOD;

    ntt(a, true);
    a.resize(need);
    return a;
}
~~~

## 复杂度

长度为 \(n\) 的 NTT 需要 \(O(n\log n)\) 次模运算，卷积时间复杂度为 \(O(n\log n)\)，空间复杂度为 \(O(n)\)。

## 模数与长度限制

- 变换长度必须整除 \(p-1\)；
- 模数应为质数，并存在相应阶数的单位根；
- 998244353 支持最大 \(2^{23}\) 长度的二次幂变换；
- 若要求普通整数卷积，需要保证系数范围可由模数表示，或使用多个模数配合 CRT 重构。

## 相关算法

- [快速傅里叶变换（FFT）](fft.md)
- [Garner 算法](garners-algorithm.md)
- [中国剩余定理](chinese-remainder-theorem.md)
