---
tags:
  - Translated
---

# 后缀自动机（Suffix Automaton）

后缀自动机是一种能够表示字符串所有不同子串的有限状态自动机。对于长度为 \(n\) 的字符串，它最多包含 \(2n-1\) 个状态（长度较短的特殊情形除外），可以在线性时间内构建。

它常用于判断子串是否出现、统计不同子串数量、寻找两个字符串的最长公共子串等问题。

## 状态含义

自动机中的每个状态对应一类子串。这些子串具有相同的结束位置集合（endpos 集合）。

每个状态 \(v\) 维护：

- \(len[v]\)：该状态所表示子串的最大长度；
- \(link[v]\)：后缀链接，指向其最长的、属于另一个状态的真后缀；
- \(next[v][c]\)：追加字符 \(c\) 后的转移。

初始只有根状态，长度为 \(0\)。逐字符加入原串时，每次创建一个新终止状态，再通过后缀链接补齐缺失转移。若遇到需要分裂状态的情况，就创建克隆状态，以保持自动机结构。

## 构建算法

~~~cpp
struct State {
    int len = 0;
    int link = -1;
    map<char, int> next;
};

vector<State> st;
int last;

void sa_init() {
    st.clear();
    st.push_back(State{});
    last = 0;
}

void sa_extend(char c) {
    int cur = (int)st.size();
    st.push_back(State{});
    st[cur].len = st[last].len + 1;

    int p = last;
    while (p != -1 && !st[p].next.count(c)) {
        st[p].next[c] = cur;
        p = st[p].link;
    }

    if (p == -1) {
        st[cur].link = 0;
    } else {
        int q = st[p].next[c];
        if (st[p].len + 1 == st[q].len) {
            st[cur].link = q;
        } else {
            int clone = (int)st.size();
            st.push_back(st[q]);
            st[clone].len = st[p].len + 1;

            while (p != -1 && st[p].next[c] == q) {
                st[p].next[c] = clone;
                p = st[p].link;
            }

            st[q].link = st[cur].link = clone;
        }
    }
    last = cur;
}
~~~

使用有序映射存储转移时，复杂度还会包含映射操作的对数因子；若字符集固定且较小，可以使用数组。构建完毕后，状态数量为 \(O(n)\)。

## 判断子串是否出现

从根状态开始，按查询字符串中的字符逐个走转移。若某一步不存在对应转移，则该字符串不是原串的子串；若所有字符都能匹配，则它是原串的一个子串。

## 统计不同子串数量

对于每个非根状态 \(v\)，它贡献的不同子串长度为：

\[
len[v]-len[link[v]]
\]

因此不同非空子串数量为：

\[
\boxed{
\sum_{v\ne root}(len[v]-len[link[v]])}
\]

## 两个字符串的最长公共子串

先为第一个字符串构建后缀自动机，再用第二个字符串沿自动机匹配。

扫描过程中，如果当前字符没有转移，就沿后缀链接回退，并相应缩短当前匹配长度；若存在转移，则沿转移前进并增加长度。整个过程中记录最大匹配长度，即可得到两个字符串的最长公共子串长度。

## 复杂度

- 状态数量：\(O(n)\)。
- 固定小字符集时构建：\(O(n)\)。
- 使用平衡树映射转移时，构建通常为 \(O(n\log\sigma)\)。
- 不同子串计数：\(O(n)\)。

## 相关算法

- [后缀数组](suffix-array.md)
- [Aho–Corasick 自动机](aho_corasick.md)
