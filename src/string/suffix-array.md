---
tags:
  - Translated
---

# 后缀数组（Suffix Array）

字符串 \(s\) 的所有后缀是：

\[
s[0\ldots n-1],\ s[1\ldots n-1],\ldots,s[n-1\ldots n-1]
\]

后缀数组 SA 按字典序排列这些后缀，保存排序后每个后缀的起始位置。

例如，字符串 banana 的后缀依次为 banana、anana、nana、ana、na、a。按字典序排序后，对应起始位置构成后缀数组。

后缀数组可用于最长公共前缀、不同子串计数、字符串匹配以及重复子串问题。

## 倍增构造

直接比较两个后缀可能需要 \(O(n)\) 时间。倍增算法先根据首字符对后缀排序，再逐步将已排序前缀长度从 \(1\) 扩展为 \(2,4,8,\ldots\)。

每一轮通过两个排名组成一个二元组：

\[
(rank[i],rank[i+len])
\]

按二元组排序后重新分配排名。若两个位置的二元组相同，则对应长度为 \(2len\) 的前缀相同。

为了统一处理越界位置，可以在字符串末尾加入一个小于所有原字符的唯一哨兵字符。

## 简洁实现

下面使用排序比较二元组，时间复杂度为 \(O(n\log^2 n)\)。若要达到 \(O(n\log n)\)，可以在每轮使用计数排序或基数排序。

~~~cpp
vector<int> suffix_array(string s) {
    s.push_back('$');
    int n = (int)s.size();

    vector<int> p(n), c(n);
    iota(p.begin(), p.end(), 0);

    sort(p.begin(), p.end(), [&](int i, int j) {
        return s[i] < s[j];
    });

    c[p[0]] = 0;
    for (int i = 1; i < n; ++i)
        c[p[i]] = c[p[i - 1]] + (s[p[i]] != s[p[i - 1]]);

    for (int len = 1; len < n; len <<= 1) {
        vector<pair<int, int>> key(n);
        for (int i = 0; i < n; ++i) {
            key[i] = {c[i], c[(i + len) % n]};
        }

        vector<int> order(n);
        iota(order.begin(), order.end(), 0);
        sort(order.begin(), order.end(),
             [&](int i, int j) { return key[i] < key[j]; });

        vector<int> nc(n);
        for (int i = 1; i < n; ++i)
            nc[order[i]] = nc[order[i - 1]] +
                           (key[order[i]] != key[order[i - 1]]);

        p = order;
        c = nc;
    }

    p.erase(p.begin()); // 删除哨兵后缀
    return p;
}
~~~

该循环使用循环移位的排序技巧，因此哨兵必须唯一且严格小于原字符串中的任何字符。若输入字符可能包含该哨兵，需要先进行字符压缩或使用整数序列表示。

## LCP：相邻后缀的最长公共前缀

定义 \(lcp[i]\) 为后缀 \(SA[i]\) 与 \(SA[i-1]\) 的最长公共前缀长度。Kasai 算法可以在 \(O(n)\) 时间计算所有相邻 LCP 值。

~~~cpp
vector<int> lcp_array(const string& s, const vector<int>& sa) {
    int n = (int)s.size();
    vector<int> rank(n), lcp(n, 0);

    for (int i = 0; i < n; ++i)
        rank[sa[i]] = i;

    int k = 0;
    for (int i = 0; i < n; ++i) {
        if (rank[i] == 0) {
            k = 0;
            continue;
        }

        int j = sa[rank[i] - 1];
        while (i + k < n && j + k < n &&
               s[i + k] == s[j + k])
            ++k;

        lcp[rank[i]] = k;
        if (k) --k;
    }
    return lcp;
}
~~~

## 不同子串数量

字符串长度为 \(n\)，所有非空子串总数（按出现位置计）为：

\[
\frac{n(n+1)}2
\]

按后缀数组顺序考虑每个后缀时，它与前一个后缀重复的前缀长度正好是对应的 LCP。因此不同子串总数为：

\[
\boxed{
\frac{n(n+1)}2-\sum_{i=1}^{n-1}lcp[i]
}
\]

## 复杂度

- 倍增 + 比较排序：\(O(n\log^2 n)\)。
- 倍增 + 基数排序：\(O(n\log n)\)。
- Kasai 计算 LCP：\(O(n)\)。
- 额外空间：\(O(n)\)。

## 相关算法

- [后缀自动机](suffix-automaton.md)
- [字符串哈希](string-hashing.md)
