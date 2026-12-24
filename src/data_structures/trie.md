---
tags:
  - Translated
---

# Trie 树（字典树）

Trie 是一种按字符逐层存储字符串前缀的树形数据结构。它适合大量字符串的插入、精确查找和前缀查询。

## 结构

根节点表示空字符串。每条从根出发的路径对应一个字符串前缀。节点通常维护：
- 子节点指针；
- 当前节点是否为某个单词的结束位置；
- 可选的子树单词数或经过该节点的字符串数量。

## 小写英文字母实现

~~~cpp
struct Trie {
    struct Node {
        int next[26];
        bool terminal = false;

        Node() {
            fill(next, next + 26, -1);
        }
    };

    vector<Node> nodes;

    Trie() { nodes.emplace_back(); }

    void insert(const string& s) {
        int v = 0;
        for (char ch : s) {
            int c = ch - 'a';
            if (nodes[v].next[c] == -1) {
                nodes[v].next[c] = (int)nodes.size();
                nodes.emplace_back();
            }
            v = nodes[v].next[c];
        }
        nodes[v].terminal = true;
    }

    bool contains(const string& s) const {
        int v = 0;
        for (char ch : s) {
            int c = ch - 'a';
            if (nodes[v].next[c] == -1)
                return false;
            v = nodes[v].next[c];
        }
        return nodes[v].terminal;
    }

    bool has_prefix(const string& s) const {
        int v = 0;
        for (char ch : s) {
            int c = ch - 'a';
            if (nodes[v].next[c] == -1)
                return false;
            v = nodes[v].next[c];
        }
        return true;
    }
};
~~~

这份实现假设输入只包含 a 到 z。若字符集更大，可以使用映射结构或先对字符编码压缩。

## 复杂度

设字符串长度为 \(L\)：
- 插入：\(O(L)\)；
- 精确查找：\(O(L)\)；
- 前缀查询：\(O(L)\)。

若所有字符串总长度为 \(S\)，节点数量最多为 \(O(S)\)。数组型 Trie 的空间取决于字符集大小，每个节点保存固定数量的转移。

## 应用

字典与自动补全、前缀计数、最大异或数对（使用二进制 Trie），以及多模式字符串匹配的基础结构。

## 相关算法

- [Aho–Corasick 自动机](../string/aho_corasick.md)
- [字符串哈希](../string/string-hashing.md)
