---
tags:
  - Translated
---

# 阶乘模质数

在组合数学中，经常需要计算包含阶乘的表达式对质数 \(p\) 取模后的结果，例如二项式系数。若直接计算 \(n!\bmod p\)，当 \(n\ge p\) 时结果会变成 \(0\)，但在分子、分母同时含有 \(p\) 因子的分数中，这些因子可能先约去，最终结果仍可能非零。

为处理这种情况，定义**去掉所有质因子 \(p\) 后的阶乘** \(n!_{\%p}\)：把 \(n!\) 的质因数分解中所有因子 \(p\) 去掉后，再对 \(p\) 取模。

## 分块观察

把 \(1,2,\ldots,n\) 按每 \(p\) 个数分成一块。每个完整块中，除去能被 \(p\) 整除的数后，剩下的非零余数恰好是 \(1,2,\ldots,p-1\)。

根据 Wilson 定理，当 \(p\) 为质数时：

\[
(p-1)!\equiv-1\pmod p
\]

因此，每个完整块的贡献都是 \(-1\)。完整块共有 \(\lfloor n/p\rfloor\) 个，最后一个不完整块的贡献为 \((n\bmod p)!\)。此外，被去掉的 \(p\) 因子还会留下一个更小的阶乘问题。

于是得到递推：

\[
n!_{\%p}\equiv
(-1)^{\lfloor n/p\rfloor}
(n\bmod p)!\,
\left\lfloor\frac np\right\rfloor!_{\%p}
\pmod p
\]

## 预处理与迭代实现

预处理 \(0!,1!,\ldots,(p-1)!\) 的模 \(p\) 值：

~~~cpp
vector<long long> fact(p);
fact[0] = 1;
for (int i = 1; i < p; ++i)
    fact[i] = fact[i - 1] * i % p;
~~~

然后按递推关系迭代：

~~~cpp
long long factorial_without_p(long long n, int p,
                              const vector<long long>& fact) {
    long long res = 1;
    while (n > 1) {
        if ((n / p) & 1)
            res = (p - res) % p;
        res = res * fact[n % p] % p;
        n /= p;
    }
    return res;
}
~~~

模数较小且预处理数组能够放入内存时，预处理时间与空间为 \(O(p)\)，单次查询需要 \(O(\log_p n)\) 次迭代。

## 阶乘中质因子 p 的指数

若要计算二项式系数模 \(p\)，还需要知道 \(n!\) 中质因子 \(p\) 的指数。Legendre 公式给出：

\[
\nu_p(n!)=
\left\lfloor\frac np\right\rfloor+
\left\lfloor\frac n{p^2}\right\rfloor+
\left\lfloor\frac n{p^3}\right\rfloor+\cdots
\]

实现如下：

~~~cpp
long long factorial_valuation(long long n, long long p) {
    long long count = 0;
    while (n > 0) {
        n /= p;
        count += n;
    }
    return count;
}
~~~

对于组合数：

\[
\binom nk=\frac{n!}{k!(n-k)!}
\]

其质因子 \(p\) 的指数为：

\[
\nu_p(n!)-\nu_p(k!)-\nu_p((n-k)!)
\]

若这个指数大于 \(0\)，组合数模 \(p\) 的结果为 \(0\)。若指数为 \(0\)，则还需要结合去 \(p\) 阶乘和模逆元计算剩余部分。

## 注意事项

- 本算法假设 \(p\) 是质数。
- 它计算的是去掉阶乘中所有 \(p\) 因子后的剩余乘积，不是普通的 \(n!\bmod p\)。
- 当 \(p\) 很大时，长度为 \(p\) 的阶乘预处理数组可能不可行。
- 乘法中间结果应根据模数范围选择足够宽的整数类型。

## 相关算法

- [快速幂](binary-exp.md)
- [模逆元](module-inverse.md)
- [二项式系数](../combinatorics/binomial-coefficients.md)
