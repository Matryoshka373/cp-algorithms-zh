---
tags:
  - Translated
---

# 高精度整数运算（Big Integer）

高精度整数用于表示超过内置整数类型范围的大整数。常见做法是把一个数拆成若干个较小的数位，再模拟手算中的加减乘除。

## 存储方式

选择基数 \(B=10^9\)，用数组保存每一段九位十进制数，并按低位到高位排列：

\[
a=a_0+a_1B+a_2B^2+\cdots
\]

~~~cpp
using BigInt = vector<int>;
const int BASE = 1000000000;
~~~

例如十进制数 \(1234567890123\) 可以存成低位优先的数组 \([456789123,1234]\)。

## 规范化

运算后删除最高位多余的零，但要保持零的表示约定一致：

~~~cpp
void trim(BigInt& a) {
    while (a.size() > 1 && a.back() == 0)
        a.pop_back();
}
~~~

## 加法

对每一段逐位相加，并传播进位：

~~~cpp
BigInt add(BigInt a, const BigInt& b) {
    int carry = 0;
    for (size_t i = 0; i < max(a.size(), b.size()) || carry; ++i) {
        if (i == a.size()) a.push_back(0);
        long long cur = carry + a[i];
        if (i < b.size()) cur += b[i];
        a[i] = int(cur % BASE);
        carry = int(cur / BASE);
    }
    return a;
}
~~~

时间复杂度为 \(O(\max(n,m))\)，其中 \(n,m\) 是两个数的段数。

## 减法

假设 \(a\ge b\)，逐位减去并处理借位：

~~~cpp
BigInt subtract(BigInt a, const BigInt& b) {
    int carry = 0;
    for (size_t i = 0; i < a.size(); ++i) {
        long long cur = (long long)a[i] - carry
                      - (i < b.size() ? b[i] : 0);
        carry = cur < 0;
        if (carry) cur += BASE;
        a[i] = int(cur);
    }
    trim(a);
    return a;
}
~~~

## 乘以小整数

~~~cpp
BigInt multiply_small(BigInt a, int b) {
    long long carry = 0;
    for (size_t i = 0; i < a.size() || carry; ++i) {
        if (i == a.size()) a.push_back(0);
        long long cur = carry + 1LL * a[i] * b;
        a[i] = int(cur % BASE);
        carry = cur / BASE;
    }
    trim(a);
    return a;
}
~~~

## 整数除以小整数

从高位到低位维护余数：

~~~cpp
pair<BigInt, long long> divide_small(const BigInt& a, long long b) {
    BigInt q(a.size());
    long long rem = 0;

    for (int i = (int)a.size() - 1; i >= 0; --i) {
        long long cur = rem * BASE + a[i];
        q[i] = int(cur / b);
        rem = cur % b;
    }
    trim(q);
    return {q, rem};
}
~~~

其中 \(b>0\)，返回商和余数。

## 一般乘法与除法

两个高精度整数的朴素乘法通过双重循环累加每一段乘积，复杂度为 \(O(nm)\)。更大的数可以使用 Karatsuba 或 FFT/NTT 乘法降低复杂度。

一般高精度除法通常使用长除法：从高位到低位逐段处理，每一步确定当前商位并更新余数。实现时需要仔细处理估商、借位和最高位规范化。

## 负数

以上代码讨论的是非负整数。若需要支持负数，可以额外维护符号位，并把绝对值运算与符号规则分开处理。

## 相关算法

- [快速傅里叶变换](fft.md)
- [数论变换](number-theoretic-transform.md)
