---
tags:
  - Translated
---

# 素性测试（Primality Tests）

素性测试用于判断一个整数是否为质数。根据输入范围和精度要求，可以选择试除法、Fermat 测试或 Miller–Rabin 测试。

## 试除法

若 \(n\) 是合数，则必然存在一个不超过 \(\sqrt n\) 的非平凡因子。因此只需检查从 \(2\) 到 \(\sqrt n\) 的整数：

~~~cpp
bool is_prime(long long n) {
    if (n < 2) return false;
    for (long long d = 2; d <= n / d; ++d) {
        if (n % d == 0)
            return false;
    }
    return true;
}
~~~

时间复杂度为 \(O(\sqrt n)\)。若只测试单个较小整数，这种方法通常已经足够。

## Fermat 素性测试

费马小定理指出，如果 \(p\) 是质数，且 \(a\) 与 \(p\) 互质，那么：

\[
a^{p-1}\equiv1\pmod p
\]

如果随机选择一个基数 \(a\)，发现上式不成立，就能确定 \(p\) 是合数；如果成立，则只能说它通过了这次测试，不能证明它一定是质数。

某些合数（Carmichael 数）会对所有与其互质的基数通过 Fermat 测试，因此单独使用该测试并不可靠。

## Miller–Rabin 素性测试

Miller–Rabin 测试比 Fermat 测试更强。对奇数 \(n>2\)，将 \(n-1\) 写成：

\[
n-1=2^s d,\qquad d\text{ 为奇数}
\]

对基数 \(a\)，先计算 \(x=a^d\bmod n\)。若 \(x=1\) 或 \(x=n-1\)，该基数通过测试；否则不断平方：

\[
x\gets x^2\bmod n
\]

若在最多 \(s-1\) 次平方中出现 \(x=n-1\)，该基数通过；否则证明 \(n\) 是合数。

下面给出适用于 64 位无符号整数的确定性版本。对完整的 uint64_t 范围，使用这组固定基数即可完成确定性判定。

~~~cpp
using u64 = uint64_t;
using u128 = __uint128_t;

u64 mul_mod(u64 a, u64 b, u64 mod) {
    return (u128)a * b % mod;
}

u64 pow_mod(u64 a, u64 e, u64 mod) {
    u64 res = 1;
    while (e) {
        if (e & 1) res = mul_mod(res, a, mod);
        a = mul_mod(a, a, mod);
        e >>= 1;
    }
    return res;
}

bool is_prime(u64 n) {
    if (n < 2) return false;
    for (u64 p : {2ULL, 3ULL, 5ULL, 7ULL, 11ULL, 13ULL, 17ULL, 19ULL, 23ULL, 29ULL, 31ULL, 37ULL}) {
        if (n % p == 0) return n == p;
    }

    u64 d = n - 1;
    int s = 0;
    while ((d & 1) == 0) {
        d >>= 1;
        ++s;
    }

    for (u64 a : {2ULL, 325ULL, 9375ULL, 28178ULL,
                  450775ULL, 9780504ULL, 1795265022ULL}) {
        if (a % n == 0) continue;

        u64 x = pow_mod(a % n, d, n);
        if (x == 1 || x == n - 1) continue;

        bool passed = false;
        for (int r = 1; r < s; ++r) {
            x = mul_mod(x, x, n);
            if (x == n - 1) {
                passed = true;
                break;
            }
        }
        if (!passed) return false;
    }
    return true;
}
~~~

该实现依赖编译器支持 __uint128_t（例如 GCC/Clang）。Miller–Rabin 的随机基数版本是概率算法；上面给出的固定基数集合针对 64 位整数范围是确定性的。

## 如何选择

- \(n\) 较小或只需少量查询：试除法简单直接。
- 需要对大量较大整数进行测试：考虑 Miller–Rabin。
- 需要分解大整数：通常将 Miller–Rabin 与 Pollard Rho 等整数分解算法结合。
