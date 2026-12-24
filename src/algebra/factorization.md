---
tags:
  - Translated
---

# 整数质因数分解

质因数分解是将正整数 \(n>1\) 表示为若干质数幂的乘积：

\[
n=p_1^{e_1}p_2^{e_2}\cdots p_k^{e_k}
\]

其中 \(p_i\) 是互不相同的质数，\(e_i\) 是正整数。根据算术基本定理，这种分解在忽略因子顺序后是唯一的。

## 试除法

若 \(n\) 是合数，则它至少有一个不超过 \(\sqrt n\) 的质因子。因此可以从小到大尝试除数，并在每次找到因子后将其所有幂次除尽。

~~~cpp
vector<pair<long long, int>> factorize(long long n) {
    vector<pair<long long, int>> factors;

    for (long long p = 2; p <= n / p; ++p) {
        if (n % p != 0) continue;

        int exponent = 0;
        while (n % p == 0) {
            n /= p;
            ++exponent;
        }
        factors.push_back({p, exponent});
    }

    if (n > 1)
        factors.push_back({n, 1});

    return factors;
}
~~~

最后剩余的 \(n\) 若大于 \(1\)，它必然是一个质数，且只出现一次。上面用 p <= n / p 判断循环边界，避免直接计算 p*p 时发生整数溢出。

时间复杂度为 \(O(\sqrt n)\)，适合中小范围整数的分解。

## 最小质因子筛

如果需要分解大量不超过 \(N\) 的整数，可以预处理每个数的最小质因子 SPF（smallest prime factor）。

~~~cpp
vector<int> spf(N + 1);
for (int i = 2; i <= N; ++i) {
    if (spf[i] == 0) {
        spf[i] = i;
        if ((long long)i * i <= N) {
            for (int j = i * i; j <= N; j += i)
                if (spf[j] == 0)
                    spf[j] = i;
        }
    }
}
~~~

分解一个数时，不断取出 spf[n] 并除去该因子即可。预处理可使用埃拉托斯特尼筛法或线性筛法完成；在已建立 SPF 数组后，单个数的分解步数与质因子个数及其指数总和有关。

## 大整数分解

当整数很大时，\(O(\sqrt n)\) 的试除法通常不可行。竞赛中常见的组合是：

- Miller–Rabin：快速判断一个大整数是否为质数；
- Pollard Rho：寻找大合数的非平凡因子；
- 递归分解：对找到的因子继续进行素性测试和分解。

这些算法实现细节较多，尤其需要使用安全的模乘避免 64 位整数溢出。应根据题目的整数范围选择算法，而不是对任意大整数直接套用试除法。

## 相关算法

- [埃拉托斯特尼筛法](sieve-of-eratosthenes.md)
- [素性测试](primality_tests.md)
- [约数个数与约数和](divisors.md)
- [欧拉函数](phi-function.md)
