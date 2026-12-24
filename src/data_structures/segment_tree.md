---
tags:
  - 已翻译
e_maxx_link: segment_tree
---

# 线段树（Segment Tree）

**线段树**将数组区间组织成一棵二叉树，每个节点维护一个区间的汇总信息。它适合处理大量区间查询，并支持数组元素动态修改。

典型的区间和、区间最小值查询，以及单点赋值都可以在 (O(\log n)) 时间内完成。标准递归实现通常分配 (4n) 个节点，空间复杂度为 (O(n))。

## 结构

根节点表示整个区间 ([0,n))，每个非叶节点将当前区间分成左右两半。叶节点对应单个数组元素。

每个节点保存其区间的汇总值。例如区间和问题中，父节点的值等于左右子节点之和：

[
tree[v]=tree[2v]+tree[2v+1].
]

这里的合并操作也可以是最小值、最大值、最大公约数，或其他满足问题要求的运算。

## 建树

```cpp
int n;
vector<long long> a, tree;

void build(int v, int tl, int tr) {
    if (tr - tl == 1) {
        tree[v] = a[tl];
        return;
    }
    int tm = tl + (tr - tl) / 2;
    build(v * 2, tl, tm);
    build(v * 2 + 1, tm, tr);
    tree[v] = tree[v * 2] + tree[v * 2 + 1];
}
```

本文统一使用半开区间 ([tl,tr))。叶节点满足 (tr-tl=1)。建树时间复杂度为 (O(n))。

## 区间查询

查询区间 ([l,r)) 时，当前节点区间与目标区间有三种关系：

1. 完全不相交：返回合并运算的单位元（区间和为 0）。
2. 当前区间完全包含于查询区间：直接返回节点保存的值。
3. 部分相交：递归查询左右子树，再合并结果。

```cpp
long long query(int v, int tl, int tr, int l, int r) {
    if (r <= tl || tr <= l)
        return 0;
    if (l <= tl && tr <= r)
        return tree[v];

    int tm = tl + (tr - tl) / 2;
    return query(v * 2, tl, tm, l, r)
         + query(v * 2 + 1, tm, tr, l, r);
}
```

## 单点修改

将位置 (pos) 的值改为 (value)，沿根到对应叶节点的路径递归更新，回溯时重新合并节点信息。

```cpp
void update(int v, int tl, int tr, int pos, long long value) {
    if (tr - tl == 1) {
        tree[v] = value;
        return;
    }
    int tm = tl + (tr - tl) / 2;
    if (pos < tm)
        update(v * 2, tl, tm, pos, value);
    else
        update(v * 2 + 1, tm, tr, pos, value);

    tree[v] = tree[v * 2] + tree[v * 2 + 1];
}
```

## 复杂度

| 操作 | 时间复杂度 |
|---|---:|
| 建树 | (O(n)) |
| 单点修改 | (O(\log n)) |
| 区间查询 | (O(\log n)) |
| 空间 | (O(n)) |

## 延伸

当需要对整个区间执行修改（例如区间加、区间赋值）时，可以使用**懒标记**（lazy propagation），将更新暂存于节点，必要时再向子节点下传。二维线段树、持久化线段树、动态开点线段树等则用于更复杂的场景。

**注意：** 上面的查询代码以区间和为例，空区间返回 0。若维护最小值，应将不相交区间的返回值改为适当的正无穷，并将合并操作改为取最小值。
