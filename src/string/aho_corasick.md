---
tags:
  - Translated
---

# Aho–Corasick 自动机

Aho–Corasick（AC）自动机用于在一个文本串中同时查找多个模式串。它可以看作 Trie（字典树）与 KMP 失配转移思想的结合。

若有多个模式串，逐个使用 KMP 会重复扫描文本。AC 自动机把所有模式串放入同一棵 Trie，再通过失配指针在一次扫描中匹配多个模式。

## Trie 与失配指针

先把所有模式串插入 Trie。每个节点代表一个前缀，终止节点记录有哪些模式串在此结束。

定义节点 \(v\) 的失配指针 \(link[v]\)：它指向 Trie 中，既是当前节点所代表字符串的真后缀、又是 Trie 前缀的最长节点。

根节点的失配指针指向自身。对于根的子节点，其失配指针也指向根。

构建失配指针时按 BFS 层次遍历。若节点 \(v\) 通过字符 \(c\) 到达子节点 \(u\)，就沿 \(link[v]\) 不断回退，寻找能够继续沿字符 \(c\) 转移的节点，找到后将其对应转移设为 \(link[u]\)。

## 26 个小写字母版本

~~~cpp
struct Node {
    int next[26];
    int link = 0;
    vector<int> out;

    Node() {
        fill(next, next + 26, -1);
    }
};

vector<Node> trie(1);

void add_string(const string& s, int id) {
    int v = 0;
    for (char ch : s) {
        int c = ch - 'a';
        if (trie[v].next[c] == -1) {
            trie[v].next[c] = (int)trie.size();
            trie.emplace_back();
        }
        v = trie[v].next[c];
    }
    trie[v].out.push_back(id);
}

void build_automaton() {
    queue<int> q;

    for (int c = 0; c < 26; ++c) {
        int u = trie[0].next[c];
        if (u == -1)
            trie[0].next[c] = 0;
        else {
            trie[u].link = 0;
            q.push(u);
        }
    }

    while (!q.empty()) {
        int v = q.front();
        q.pop();

        int link = trie[v].link;
        for (int id : trie[link].out)
            trie[v].out.push_back(id);

        for (int c = 0; c < 26; ++c) {
            int u = trie[v].next[c];
            if (u == -1) {
                trie[v].next[c] = trie[link].next[c];
            } else {
                trie[u].link = trie[link].next[c];
                q.push(u);
            }
        }
    }
}
~~~

构建完成后，从根节点开始扫描文本。每读入一个字符，就沿自动机转移到新状态；该状态的输出集合包含所有在当前位置结束的模式串。

~~~cpp
vector<pair<int, int>> search_all(const string& text) {
    vector<pair<int, int>> matches;
    int v = 0;

    for (int i = 0; i < (int)text.size(); ++i) {
        int c = text[i] - 'a';
        v = trie[v].next[c];

        for (int id : trie[v].out)
            matches.push_back({i, id});
    }
    return matches;
}
~~~

输出记录中的第一个值是匹配结束位置，第二个值是模式串编号。若要得到起始位置，还需要知道对应模式串长度。

上面的实现会把失配节点的输出集合复制到当前节点，便于说明，但若模式串数量较大，可能造成额外内存开销。工程实现中常使用输出链或字典后缀链接，避免反复复制输出列表。

## 复杂度

设所有模式串总长度为 \(L\)，文本长度为 \(n\)，字母表大小为 \(\sigma\)。

- Trie 插入：\(O(L)\)。
- 自动机构建：使用固定字母表转移表时为 \(O(L\sigma)\)。
- 文本扫描：\(O(n+\text{匹配总数})\)。

若字母表很大或字符集不固定，应使用映射结构存储转移，复杂度会随具体容器而变化。

## 应用

AC 自动机常用于敏感词检测、多关键词搜索、病毒特征匹配、日志扫描，以及在长文本中查找大量短模式串。

## 相关算法

- [前缀函数与 KMP](prefix-function.md)
- [Trie 树](../data_structures/trie.md)
