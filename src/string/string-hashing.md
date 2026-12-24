---
tags:
  - Translated
---

# 字符串哈希

字符串哈希把字符串映射为一个整数，使得可以快速比较子串或判断两个字符串是否可能相等。它常用于大量子串相等性查询。

哈希值是压缩表示，不是无碰撞的唯一编码：不同字符串可能映射到相同哈希值，这种情况称为哈希冲突。

## 多项式哈希

将字符串看成一个多项式。设字符映射为整数 \(c_i\)，选择基数 \(p\) 和模数 \(m\)，定义前缀哈希：

\[
h[0]=0,\qquad
h[i+1]=(h[i]\cdot p+c_i)\bmod m
\]

则子串 \([l,r)\) 的哈希可以通过前缀哈希在 \(O(1)\) 时间计算：

\[
hash(l,r)=h[r]-h[l]\cdot p^{r-l}\pmod m
\]

实现时将结果规范化到非负范围。

## 预处理与查询

~~~cpp
struct StringHash {
    static const long long mod = 1000000007;
    static const long long base = 911382323;

    vector<long long> h, power;

    explicit StringHash(const string& s) {
        int n = (int)s.size();
        h.assign(n + 1, 0);
        power.assign(n + 1, 1);

        for (int i = 0; i < n; ++i) {
            int c = (unsigned char)s[i] + 1;
            h[i + 1] = (h[i] * base + c) % mod;
            power[i + 1] = power[i] * base % mod;
        }
    }

    long long get(int l, int r) const {
        long long value =
            (h[r] - h[l] * power[r - l]) % mod;
        if (value < 0) value += mod;
        return value;
    }
};
~~~

上面的基数与模数只是示例参数。实践中常使用两个不同模数进行双哈希，以降低碰撞概率；也可以随机选择基数，减少刻意构造冲突数据的风险。

## 复杂度

- 预处理：\(O(n)\) 时间和空间。
- 子串哈希查询：\(O(1)\)。
- 比较两个子串：比较它们的哈希值，通常为 \(O(1)\)。

## 碰撞风险

单哈希并不能严格证明两个字符串相等，只能以较高概率判断相等。若题目要求严格正确性，或者输入可能刻意攻击哈希，应考虑 KMP、Z 函数、后缀数组等确定性字符串算法。

哈希参数应按字符集和输入规模选择；模数应足够大，乘法中间值要避免整数溢出。

## 应用

字符串哈希可以用于比较两个子串是否相等、查找重复子串、二分查找最长公共前缀长度，以及通过正向和反向哈希判断回文。

## 相关算法

- [Rabin–Karp 字符串匹配](rabin-karp.md)
- [前缀函数与 KMP](prefix-function.md)
