---
tags:
  - Translated
---

# 原根（Primitive Root）

若整数 \(g\) 与模数 \(m\) 互质，并且它生成模 \(m\) 的所有可逆剩余类，则称 \(g\) 是模 \(m\) 的原根。

形式上，\(g\) 的阶为最小正整数 \(k\)，满足：

\[
g^k\equiv1\pmod m
\]

若该阶等于 \(\varphi(m)\)，则 \(g\) 是模 \(m\) 的原根。

## 原根存在条件

模 \(m\) 存在原根，当且仅当：

\[
m\in\{1,2,4,p^k,2p^k\}
\]

其中 \(p\) 是奇素数，\(k\ge1\)。因此，并不是每个模数都存在原根。

## 判断一个候选值是否为原根

设 \(m\) 存在原根，令 \(\phi=\varphi(m)\)。候选数 \(g\) 为原根，当且仅当对 \(\phi\) 的每个不同质因子 \(q\)，都有：

\[
g^{\phi/q}\not\equiv1\pmod m
\]

因此需要：
1. 计算 \(\varphi(m)\)；
2. 分解 \(\varphi(m)\) 的不同质因子；
3. 对每个质因子执行快速幂检查。

## 寻找原根

从 \(g=2\) 开始枚举候选值，直到找到满足上述条件的原根。找到后即可停止。

~~~cpp
bool is_primitive_root(long long g, long long mod,
                       long long phi,
                       const vector<long long>& prime_factors) {
    if (gcd(g, mod) != 1) return false;

    for (long long p : prime_factors) {
        if (mod_pow(g, phi / p, mod) == 1)
            return false;
    }
    return true;
}
~~~

这里 prime_factors 应包含 \(\varphi(m)\) 的所有不同质因子，mod_pow 为模快速幂。

## 应用

原根可用于：
- 将乘法群中的元素表示为某个生成元的幂；
- 把某些同余方程转化为离散对数问题；
- 构造数论变换（NTT）所需的单位根；
- 分析模乘法群的阶和结构。

## 相关算法

- [欧拉函数](phi-function.md)
- [离散对数](discrete-log.md)
- [模逆元](module-inverse.md)
