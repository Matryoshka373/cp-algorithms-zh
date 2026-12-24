---
tags:
  - Translated
---

# 二叉堆（Binary Heap）

二叉堆是一种满足堆序性质的完全二叉树。小根堆中，每个节点的值不大于其孩子；大根堆则相反。

由于堆是一棵完全二叉树，可以用数组连续存储，不需要显式指针。

## 数组下标

若使用从 0 开始的数组：
- 父节点：\((i-1)/2\)；
- 左孩子：\(2i+1\)；
- 右孩子：\(2i+2\)。

堆顶位于数组下标 0。

## 上滤与下滤

**上滤（sift up）**：插入新元素到数组末尾，若它违反与父节点的堆序关系，就交换并继续向上。

**下滤（sift down）**：删除堆顶后，将最后一个元素放到根节点，再与优先级更高的孩子交换，直到恢复堆序。

## 小根堆实现

~~~cpp
struct MinHeap {
    vector<int> a;

    bool empty() const { return a.empty(); }
    int top() const { return a.front(); }

    void push(int x) {
        a.push_back(x);
        int i = (int)a.size() - 1;

        while (i > 0) {
            int p = (i - 1) / 2;
            if (a[p] <= a[i]) break;
            swap(a[p], a[i]);
            i = p;
        }
    }

    void pop() {
        if (a.empty())
            throw out_of_range("pop from empty heap");

        a[0] = a.back();
        a.pop_back();

        int n = (int)a.size();
        int i = 0;

        while (true) {
            int l = 2 * i + 1;
            int r = 2 * i + 2;
            int best = i;

            if (l < n && a[l] < a[best]) best = l;
            if (r < n && a[r] < a[best]) best = r;

            if (best == i) break;
            swap(a[i], a[best]);
            i = best;
        }
    }
};
~~~

调用 top 前应确保堆非空；pop 对空堆的调用会抛出异常。

## 建堆

若逐个插入 \(n\) 个元素，需要 \(O(n\log n)\) 时间。更高效的方法是从最后一个非叶子节点开始倒序下滤：

~~~cpp
for (int i = (int)a.size() / 2 - 1; i >= 0; --i)
    sift_down(i);
~~~

这种自底向上的建堆算法总时间复杂度为 \(O(n)\)。

## 复杂度

| 操作 | 时间复杂度 |
|---|---:|
| 查看堆顶 | \(O(1)\) |
| 插入 | \(O(\log n)\) |
| 删除堆顶 | \(O(\log n)\) |
| 建堆 | \(O(n)\) |

## 标准库

C++ 的 priority_queue 默认是大根堆。若需要小根堆，可写：

~~~cpp
priority_queue<int, vector<int>, greater<int>> pq;
~~~

## 相关数据结构

- [随机化可并堆](randomized_heap.md)
- [Treap（树堆）](treap.md)
