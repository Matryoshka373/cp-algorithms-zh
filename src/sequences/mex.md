---
tags:
  - Translated
---

# MEX：最小未出现的非负整数

MEX（minimum excluded value）是一个集合中没有出现的最小非负整数。

例如：

\[
mex\{0,1,2,4\}=3,\qquad
mex\{1,2,3\}=0
\]

MEX 常见于博弈论、组合游戏、数组和动态维护问题。

## 静态数组中的 MEX

长度为 \(n\) 的数组，其 MEX 一定不会大于 \(n\)：因为若 \(0,1,\ldots,n\) 全部出现，数组至少需要 \(n+1\) 个元素。

因此只需标记 \(0\) 到 \(n\)：

~~~cpp
int mex(const vector<int>& a) {
    int n = (int)a.size();
    vector<bool> used(n + 1, false);

    for (int x : a)
        if (0 <= x && x <= n)
            used[x] = true;

    for (int x = 0; x <= n; ++x)
        if (!used[x])
            return x;

    return n + 1;
}
~~~

时间复杂度为 \(O(n)\)，空间复杂度为 \(O(n)\)。

## 动态维护 MEX

若元素会插入或删除，可以维护每个非负整数的出现次数，以及当前缺失值的有序集合。

初始化时，把 \(0,1,\ldots,N\) 全部加入 missing。某个数的出现次数从 \(0\) 变为 \(1\) 时，从 missing 中删除它；出现次数从 \(1\) 变为 \(0\) 时，把它重新加入 missing。

~~~cpp
vector<int> cnt(N + 1, 0);
set<int> missing;

void init_mex() {
    for (int x = 0; x <= N; ++x)
        missing.insert(x);
}

void add_value(int x) {
    if (x < 0 || x > N) return;
    if (cnt[x]++ == 0)
        missing.erase(x);
}

void remove_value(int x) {
    if (x < 0 || x > N) return;
    if (--cnt[x] == 0)
        missing.insert(x);
}

int get_mex() {
    return *missing.begin();
}
~~~

这里假设 remove_value 只删除当前实际存在的元素，并且集合已经正确初始化。使用 set 时，插入和删除为 \(O(\log n)\)，读取最小缺失值只需访问 begin。

## 与 Grundy 数的关系

Sprague–Grundy 理论中，状态的 Grundy 值等于所有后继状态 Grundy 值集合的 MEX。因此，MEX 是组合博弈中计算必胜与必败状态的重要操作。

## 相关算法

- [Sprague–Grundy 定理与 Nim 游戏](../game_theory/sprague-grundy-nim.md)
