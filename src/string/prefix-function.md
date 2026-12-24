---
tags:
  - Translated
---

# 前缀函数与 KMP 算法

字符串 \(s\) 的前缀函数 \(\pi[i]\)，定义为子串 \(s[0\ldots i]\) 的最长真前缀长度，且该前缀同时也是这个子串的后缀。

例如，字符串 ababa 的前缀函数为：

\[
\pi=[0,0,1,2,3]
\]

前缀函数是 Knuth–Morris–Pratt（KMP）字符串匹配算法的核心，也可用于周期、重复结构等问题。

## 线性时间计算前缀函数

计算位置 \(i\) 时，先令 \(j=\pi[i-1]\)，表示当前已知的最长相等前后缀长度。

若 \(s[i]=s[j]\)，就可以把相等前后缀延长一位；否则，将 \(j\) 回退到 \(\pi[j-1]\)，继续尝试更短的候选前后缀。

~~~cpp
vector<int> prefix_function(const string& s) {
    int n = (int)s.size();
    vector<int> pi(n, 0);

    for (int i = 1; i < n; ++i) {
        int j = pi[i - 1];

        while (j > 0 && s[i] != s[j])
            j = pi[j - 1];

        if (s[i] == s[j])
            ++j;

        pi[i] = j;
    }
    return pi;
}
~~~

每次失配时，候选长度都通过前缀函数严格减小，因此总回退次数是线性的。算法时间复杂度为 \(O(n)\)，空间复杂度为 \(O(n)\)。

## KMP 字符串匹配

给定文本串 \(t\) 与模式串 \(p\)，寻找模式串在文本串中的所有出现位置。

可以在文本串末尾拼接一个不会出现在原字符串中的分隔符，再拼接模式串：

\[
s=p+\#+t
\]

计算整个字符串的前缀函数。若某个位置的前缀函数值等于模式串长度 \(|p|\)，说明模式串在文本串中出现了一次。

~~~cpp
vector<int> find_occurrences(const string& text,
                             const string& pattern) {
    string s = pattern + "#" + text;
    vector<int> pi = prefix_function(s);
    vector<int> positions;
    int m = (int)pattern.size();

    for (int i = m + 1; i < (int)s.size(); ++i) {
        if (pi[i] == m)
            positions.push_back(i - 2 * m);
    }
    return positions;
}
~~~

分隔符必须保证不出现在输入字符集中；对于任意字节字符串，可以改用整数序列或其他不会冲突的表示方式。

## 周期与重复结构

若字符串长度为 \(n\)，令 \(k=n-\pi[n-1]\)。若 \(n\) 能被 \(k\) 整除，则 \(k\) 是字符串的最短周期长度，整个字符串由长度为 \(k\) 的子串重复构成。

## 相关算法

- [Z 函数](z-function.md)
- [字符串哈希](string-hashing.md)
- [Rabin–Karp](rabin-karp.md)
