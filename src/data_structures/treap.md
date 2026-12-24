---
tags:
  - Translated
---

# Treap（树堆 / 笛卡尔树）

Treap 是同时满足二叉搜索树性质和堆性质的一种随机化平衡树。名称来自 Tree 与 Heap 的组合。

每个节点维护两个值：
- key：作为二叉搜索树的键，左子树键值不大于当前键，右子树键值不小于当前键；
- priority：作为堆优先级，通常要求父节点的 priority 大于子节点。

若 priority 随机生成且相互独立，Treap 的高度期望为 \(O(\log n)\)，因此查找、插入、删除等操作的期望复杂度为 \(O(\log n)\)。

## 两个基础操作：Split 与 Merge

Treap 的大部分操作都可以通过分裂和合并实现。

### Split：按键值分裂

把树 \(T\) 分成两棵树 \(L,R\)，使得：
- \(L\) 中所有 key 不大于 \(x\)；
- \(R\) 中所有 key 大于 \(x\)。

~~~cpp
struct Node {
    int key, priority;
    Node *left = nullptr, *right = nullptr;

    Node(int k, int p) : key(k), priority(p) {}
};

using PNode = Node*;

void split(PNode t, int x, PNode& l, PNode& r) {
    if (!t) {
        l = r = nullptr;
    } else if (t->key <= x) {
        split(t->right, x, t->right, r);
        l = t;
    } else {
        split(t->left, x, l, t->left);
        r = t;
    }
}
~~~

递归时，当前根节点只可能属于左树或右树。将另一侧子树继续分裂，再把递归结果接回当前根节点即可。

### Merge：合并有序的两棵树

前提是 \(L\) 中所有 key 都不大于 \(R\) 中的 key。比较两棵树根节点的 priority，优先级较大的根作为合并结果的根，再递归合并其相应子树。

~~~cpp
PNode merge(PNode l, PNode r) {
    if (!l || !r)
        return l ? l : r;

    if (l->priority > r->priority) {
        l->right = merge(l->right, r);
        return l;
    } else {
        r->left = merge(l, r->left);
        return r;
    }
}
~~~

Split 与 Merge 的期望时间复杂度均为 \(O(\log n)\)。

## 插入与删除

插入键值 \(x\) 时，可以创建一个带随机 priority 的新节点。先把原 Treap 按 \(x\) 分成左右两部分，再依次合并：

~~~cpp
void insert(PNode& t, PNode item) {
    PNode l, r;
    split(t, item->key, l, r);
    t = merge(merge(l, item), r);
}
~~~

这里假设键值互异。若允许重复键，需要事先约定重复键放在哪一侧，或把 key 扩展为二元组（原键值、唯一编号）。

删除键值 \(x\) 时，找到对应节点，将它的左右子树合并，再用合并结果替换该节点。也可以通过两次 Split 分离出键值区间后再合并剩余部分。

## 维护子树大小：第 k 小元素

若每个节点额外维护：

\[
size(v)=1+size(v.left)+size(v.right)
\]

则可以在 \(O(\log n)\) 期望时间内查询第 \(k\) 小元素。

先计算左子树大小：
- 若 \(k\le size(left)\)，进入左子树；
- 若 \(k=size(left)+1\)，当前节点就是答案；
- 否则进入右子树，并令 \(k\gets k-size(left)-1\)。

每次旋转式的结构变化后，都要自底向上更新受影响节点的 size。

## 隐式 Treap：把数组变成可分裂序列

隐式 Treap 不显式存储 key，而是把节点在中序遍历中的位置作为隐式下标。维护子树大小后，可以按位置分裂：

- Split(T,k)：左树包含前 \(k\) 个元素，右树包含剩余元素；
- 合并仍使用 priority 决定根节点。

由此可以在期望 \(O(\log n)\) 时间内实现序列的插入、删除、区间查询与区间修改。

## 区间翻转与懒标记

若节点维护一个布尔标记 rev，表示整棵子树需要翻转。翻转整棵子树时，只需翻转标记；在递归访问该节点前，再将标记下传：交换左右孩子，并对两个孩子的 rev 标记取反。

~~~cpp
struct ImplicitNode {
    int value, priority, size = 1;
    bool rev = false;
    ImplicitNode *left = nullptr, *right = nullptr;
};

int size(ImplicitNode* t) {
    return t ? t->size : 0;
}

void pull(ImplicitNode* t) {
    if (t)
        t->size = 1 + size(t->left) + size(t->right);
}

void push(ImplicitNode* t) {
    if (t && t->rev) {
        swap(t->left, t->right);
        if (t->left) t->left->rev ^= true;
        if (t->right) t->right->rev ^= true;
        t->rev = false;
    }
}
~~~

对区间 \([l,r]\) 翻转时，先按位置分裂出前 \(l\) 个元素，再分裂出长度 \(r-l+1\) 的中间部分。给中间部分根节点打上 rev 标记，最后把三部分合并回去。

## 复杂度与注意事项

- 查找、插入、删除：期望 \(O(\log n)\)。
- Split、Merge：期望 \(O(\log n)\)。
- 隐式 Treap 的区间翻转：期望 \(O(\log n)\)。
- 最坏情况下 Treap 可能退化为高度 \(O(n)\) 的树。
- 随机 priority 应使用足够大的随机范围；若输入可以针对随机种子构造攻击，需考虑安全随机源或其他平衡树。

## 相关数据结构

- [随机化可并堆](randomized_heap.md)
- [支持最小值查询的栈与队列](stack_queue_modification.md)
- [线段树](segment_tree.md)
