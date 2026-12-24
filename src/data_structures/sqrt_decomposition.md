---
tags:
  - Translated
---

# 分块（Sqrt Decomposition）

分块是一种把数组切分为若干小块、再为每个块维护汇总信息的技巧。它通常把一次线性扫描优化为约 \(O(\sqrt n)\) 的操作，常用于区间查询、区间修改以及离线查询。

## 基本思想：区间求和

给定数组 \(a[0\ldots n-1]\)，将它分成长度约为 \(\sqrt n\) 的连续块。令

\[
s=\lceil\sqrt n\rceil
\]

第 \(k\) 块包含下标 \(ks\) 到 \(\min((k+1)s-1,n-1)\) 的元素。维护每个块的元素和：

\[
b[k]=\sum_{i=ks}^{\min((k+1)s-1,n-1)}a[i]
\]

预处理所有块的和需要 \(O(n)\) 时间。

查询闭区间 \([l,r]\) 时，区间可以分为三部分：左侧不完整块、若干完整的中间块、右侧不完整块。两侧不完整部分逐个枚举，中间完整块直接累加块和。

若块长约为 \(\sqrt n\)，两侧最多扫描 \(O(\sqrt n)\) 个元素，中间最多累加 \(O(\sqrt n)\) 个块，因此单次查询为 \(O(\sqrt n)\)。

## 区间求和实现

~~~cpp
int n;
vector<long long> a, block_sum;
int len = (int)sqrt(n) + 1;

// 初始化块和
block_sum.assign((n + len - 1) / len, 0);
for (int i = 0; i < n; ++i)
    block_sum[i / len] += a[i];

long long query(int l, int r) {
    long long ans = 0;
    int c_l = l / len;
    int c_r = r / len;

    if (c_l == c_r) {
        for (int i = l; i <= r; ++i)
            ans += a[i];
    } else {
        int left_end = (c_l + 1) * len - 1;
        for (int i = l; i <= left_end; ++i)
            ans += a[i];

        for (int k = c_l + 1; k < c_r; ++k)
            ans += block_sum[k];

        for (int i = c_r * len; i <= r; ++i)
            ans += a[i];
    }
    return ans;
}
~~~

实际代码应保证查询下标合法，且最后一个块不越过数组末尾。

## 单点修改

若将 \(a[i]\) 从旧值修改为新值，只需更新它所在块的汇总值：

\[
b[i/s]\gets b[i/s]+a_{\text{new}}-a_{\text{old}}
\]

因此，单点修改可以在 \(O(1)\) 时间内完成；区间求和仍为 \(O(\sqrt n)\)。

对于区间最小值、最大值等操作，也可以为每块维护对应汇总信息。若某个块中的元素发生变化，重新扫描该块即可，代价为 \(O(\sqrt n)\)。

## 区间修改与单点查询

例如，操作是给区间 \([l,r]\) 内所有元素加上 \(\delta\)，查询单个位置 \(i\) 的值。

可以为每个块维护一个懒增量 tag[k]。区间修改时，对完整覆盖的块只修改 tag，对两端不完整块逐个修改原数组。查询时返回：

\[
a[i]+\operatorname{tag}[i/s]
\]

这样区间加法为 \(O(\sqrt n)\)，单点查询为 \(O(1)\)。

## Mo 算法：离线区间查询

分块思想还可以用于一类不能方便地合并块答案的问题。Mo 算法将所有区间查询提前读入，然后按特殊顺序排序，依次维护一个当前区间。

把左端点所在的块作为第一排序关键字，把右端点作为第二关键字。处理下一条查询时，只需从当前区间的左右两端逐个添加或删除元素，使当前区间变成目标区间。

需要实现三个操作：

- add(i)：将位置 i 加入当前数据结构；
- remove(i)：将位置 i 从当前数据结构中删除；
- get_answer()：取得当前区间的答案。

~~~cpp
struct Query {
    int l, r, idx;
};

int block_size;

bool cmp(const Query& a, const Query& b) {
    int block_a = a.l / block_size;
    int block_b = b.l / block_size;
    if (block_a != block_b) return block_a < block_b;
    return a.r < b.r;
}

vector<int> mo_algorithm(vector<Query> queries, int n) {
    block_size = max(1, (int)sqrt(n));
    sort(queries.begin(), queries.end(), cmp);

    vector<int> answer(queries.size());
    int cur_l = 0, cur_r = -1;

    // add、remove、get_answer 由具体题目实现
    for (const Query& q : queries) {
        while (cur_l > q.l) add(--cur_l);
        while (cur_r < q.r) add(++cur_r);
        while (cur_l < q.l) remove(cur_l++);
        while (cur_r > q.r) remove(cur_r--);
        answer[q.idx] = get_answer();
    }
    return answer;
}
~~~

Mo 算法要求离线处理：必须提前知道所有查询，才能重新排序。它的典型复杂度约为 \(O((n+q)\sqrt n)\)，具体还取决于排序方式以及 add/remove 操作的复杂度。实际竞赛中常用奇偶块交替排序右端点，以减少指针移动。

## 复杂度与适用范围

- 块长通常取 \(\sqrt n\)，使块数与块长处于同一数量级。
- 区间查询：常见为 \(O(\sqrt n)\)。
- 单点修改块汇总：对求和可为 \(O(1)\)，对最值等可能为 \(O(\sqrt n)\)。
- Mo 算法：适合离线、且区间状态容易增删维护的问题。

分块实现简单、灵活，但常数和复杂度往往不如针对特定操作设计的线段树。应根据题目允许的操作类型选择数据结构。
