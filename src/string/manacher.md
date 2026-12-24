---
tags:
  - Translated
---

# Manacher 算法

Manacher 算法用于在线性时间内求出一个字符串所有位置的回文半径，从而快速解决最长回文子串等问题。

朴素方法以每个位置为中心向两侧扩展，最坏时间复杂度为 \(O(n^2)\)。Manacher 利用已经计算过的回文区间信息，避免重复比较。

## 奇数长度回文

定义 \(d_1[i]\) 为以位置 \(i\) 为中心的奇数长度回文半径，包含中心字符本身。因此对应回文区间为：

\[
[i-d_1[i]+1,\ i+d_1[i]-1]
\]

单个字符的半径为 \(1\)。

## 偶数长度回文

定义 \(d_2[i]\) 为以 \(i-1\) 与 \(i\) 之间间隙为中心的偶数长度回文半径。对应区间为：

\[
[i-d_2[i],\ i+d_2[i]-1]
\]

若中心两侧字符不相等，半径为 \(0\)。

## 线性算法

维护当前最右侧的回文区间 \([l,r]\)。若新中心落在该区间内，可以利用关于区间中心的对称位置初始化半径；随后再尝试向外扩展。只有成功扩展到更右侧时，才更新 \([l,r]\)。

~~~cpp
vector<int> manacher_odd(const string& s) {
    int n = (int)s.size();
    vector<int> d1(n);
    int l = 0, r = -1;

    for (int i = 0; i < n; ++i) {
        int k = (i > r) ? 1 : min(d1[l + r - i], r - i + 1);

        while (i - k >= 0 && i + k < n &&
               s[i - k] == s[i + k])
            ++k;

        d1[i] = k;
        if (i + k - 1 > r) {
            l = i - k + 1;
            r = i + k - 1;
        }
    }
    return d1;
}

vector<int> manacher_even(const string& s) {
    int n = (int)s.size();
    vector<int> d2(n);
    int l = 0, r = -1;

    for (int i = 0; i < n; ++i) {
        int k = (i > r) ? 0 : min(d2[l + r - i + 1], r - i + 1);

        while (i - k - 1 >= 0 && i + k < n &&
               s[i - k - 1] == s[i + k])
            ++k;

        d2[i] = k;
        if (i + k - 1 > r) {
            l = i - k;
            r = i + k - 1;
        }
    }
    return d2;
}
~~~

两个数组都可以在 \(O(n)\) 时间内计算，空间复杂度为 \(O(n)\)。

## 最长回文子串

奇数回文的最大长度为 \(2d_1[i]-1\)，偶数回文的最大长度为 \(2d_2[i]\)。遍历两个数组即可得到最长回文子串的长度与左右端点。

## 相关算法

- [字符串哈希](string-hashing.md)：可通过比较正向与反向子串哈希判断回文。
- [Z 函数](z-function.md)
