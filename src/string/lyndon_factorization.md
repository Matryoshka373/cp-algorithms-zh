---
tags:
  - Translated
---

# Lyndon 分解与 Duval 算法

若一个非空字符串严格小于自己的每个非空真后缀（按字典序比较），则称它为 Lyndon 字。

例如，在通常的字母顺序下，a、ab、aab、abb、abcd 都是 Lyndon 字。

任意字符串 \(s\) 都存在唯一分解：

\[
s=w_1w_2\cdots w_k
\]

其中每个 \(w_i\) 都是 Lyndon 字，并且：

\[
w_1\ge w_2\ge\cdots\ge w_k
\]

这称为 Lyndon 分解。

## Duval 算法

Duval 算法可以在线性时间内求出 Lyndon 分解，并且只需要常数级额外空间（不计输出）。

算法维护三个位置：
- \(i\)：当前尚未分解部分的起点；
- \(j\)：正在向右探索的位置；
- \(k\)：用于比较的周期位置。

当 \(s[k]=s[j]\) 时，继续向右比较；当 \(s[k]<s[j]\) 时，当前候选 Lyndon 字可以继续延长，并将 \(k\) 重置到起点；当 \(s[k]>s[j]\) 时，当前预备字符串已经不能继续延长，需要输出其中一个或多个 Lyndon 因子。

## 实现

~~~cpp
vector<string> duval(const string& s) {
    int n = (int)s.size();
    int i = 0;
    vector<string> factors;

    while (i < n) {
        int j = i + 1;
        int k = i;

        while (j < n && s[k] <= s[j]) {
            if (s[k] < s[j])
                k = i;
            else
                ++k;
            ++j;
        }

        while (i <= k) {
            factors.push_back(s.substr(i, j - k));
            i += j - k;
        }
    }
    return factors;
}
~~~

## 最小循环表示

字符串 \(s\) 的循环移位是将前缀移动到末尾得到的字符串。若需要寻找字典序最小的循环移位，可以对 \(s+s\) 进行 Lyndon 分解，找到起点位于第一个 \(s\) 中、终点跨入第二个 \(s\) 的相应因子，其起点就是一个最小循环移位的起点。

实现时需要仔细处理重复最小循环移位的情况；若题目只要求最小表示字符串，返回任意一个达到最小值的起点通常即可。

## 复杂度

- 时间复杂度：\(O(n)\)。
- 额外空间复杂度：若直接存储分解结果为 \(O(n)\)；只输出因子边界时可做到 \(O(1)\) 额外工作空间。

算法的线性复杂度来自指针单调向右移动：每轮输出的部分会推进 \(i\)，而内部比较的总次数也可以摊还到字符串长度上。

## 相关算法

- [Z 函数](z-function.md)
- [后缀数组](suffix-array.md)
