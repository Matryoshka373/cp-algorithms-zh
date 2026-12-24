---
tags:
  - Translated
---

# 线性筛（Linear Sieve）

线性筛用于求出不超过 \(n\) 的所有质数。与埃拉托斯特尼筛法不同，它保证**每个合数只被筛掉一次**，因此时间复杂度为 \(O(n)\)。

线性筛还可以在预处理过程中求出每个整数的最小质因子，适合需要大量质因数分解的题目。

## 最小质因子

定义 \(lp[i]\) 为整数 \(i\) 的最小质因子。若 \(lp[i]=0\)，说明 \(i\) 尚未被标记；当扫描到这样的 \(i\) 时，它就是质数，因此令 \(lp[i]=i\)，并将它加入质数表。

对于当前整数 \(i\)，枚举质数表中的质数 \(p\)，只处理满足 \(p\le lp[i]\) 的质数，并将 \(i\cdot p\) 标记为最小质因子为 \(p\)。

## 实现

~~~cpp
vector<int> linear_sieve(int n) {
    vector<int> lp(n + 1, 0);
    vector<int> primes;

    for (int i = 2; i <= n; ++i) {
        if (lp[i] == 0) {
            lp[i] = i;
            primes.push_back(i);
        }

        for (int p : primes) {
            if (p > lp[i] || 1LL * i * p > n)
                break;
            lp[i * p] = p;
        }
    }
    return primes;
}
~~~

循环中的两个条件都很重要：当 \(p>lp[i]\) 时停止，避免同一个合数被不同质因子重复标记；使用 long long 计算 \(i\cdot p\)，避免 int 乘法溢出。

## 正确性直觉

任意合数 \(x\) 都可以唯一写成：

\[
x=lp[x]\cdot y
\]

其中 \(lp[x]\) 是 \(x\) 的最小质因子，并且 \(lp[x]\le lp[y]\)。

当算法处理 \(y\) 时，会枚举到质数 \(lp[x]\)，并且该质数不会超过 \(lp[y]\)，因此会将 \(x\) 标记为最小质因子为 \(lp[x]\)。使用更大的质数作为乘数会违反枚举条件；使用更小质数则不可能是 \(x\) 的最小质因子。因此每个合数恰好被标记一次。

## 利用最小质因子分解整数

建立 \(lp\) 数组后，分解一个 \(x\) 只需反复取出最小质因子：

~~~cpp
vector<int> factorize(int x, const vector<int>& lp) {
    vector<int> factors;
    while (x > 1) {
        int p = lp[x];
        factors.push_back(p);
        x /= p;
    }
    return factors;
}
~~~

若需要统计每个质因子的指数，可以在除法循环中计数相同质因子出现的次数。

## 复杂度与取舍

- 时间复杂度：\(O(n)\)。
- 空间复杂度：\(O(n)\)，需要保存最小质因子数组。
- 相比普通埃氏筛，线性筛额外占用较多内存。
- 若只需要质数列表且范围很大，优化后的埃氏筛或分段筛可能更快、更节省空间。
- 若需要频繁分解许多不超过 \(n\) 的整数，最小质因子数组非常有价值。

## 相关算法

- [埃拉托斯特尼筛法](sieve-of-eratosthenes.md)
- [整数质因数分解](factorization.md)
- [欧拉函数](phi-function.md)
