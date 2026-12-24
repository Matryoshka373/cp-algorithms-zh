---
tags:
  - Translated
---

# 第 k 小元素（Order Statistics）

给定一个数组，寻找按升序排列后位于第 \(k\) 个位置的元素，而不必真正对整个数组排序。这里假设 \(k\) 从 \(1\) 开始计数。

## 完全排序

最直接的方法是排序后返回第 \(k-1\) 个元素：

~~~cpp
sort(a.begin(), a.end());
int answer = a[k - 1];
~~~

时间复杂度为 \(O(n\log n)\)。

## Quickselect

快速选择算法借鉴快速排序的分区操作。选择一个 pivot，将数组分成小于 pivot、等于 pivot、大于 pivot 的三个区域，然后只递归处理包含目标排名的那一侧。

若目标排名落在等于 pivot 的区域，直接返回 pivot。

平均情况下，每轮分区后只需继续处理一个子区间，期望时间复杂度为 \(O(n)\)；最坏情况下可能退化到 \(O(n^2)\)。

## 实现思路

~~~cpp
int kth_smallest(vector<int>& a, int k) {
    int target = k - 1;
    int l = 0, r = (int)a.size() - 1;

    while (l <= r) {
        int pivot = a[l + (r - l) / 2];
        int i = l, j = r;

        while (i <= j) {
            while (a[i] < pivot) ++i;
            while (a[j] > pivot) --j;
            if (i <= j) {
                swap(a[i], a[j]);
                ++i;
                --j;
            }
        }

        if (target <= j)
            r = j;
        else if (target >= i)
            l = i;
        else
            return pivot;
    }
    throw out_of_range("k is invalid");
}
~~~

该版本使用中间位置元素作为 pivot，代码简洁但不保证最坏线性复杂度。对抗性数据可能让分区极不平衡。

## 标准库 nth_element

C++ 标准库提供 nth_element，可以将第 \(k\) 小元素放到指定位置，并保证左侧元素不大于它、右侧元素不小于它，但不保证两侧内部有序：

~~~cpp
nth_element(a.begin(), a.begin() + k - 1, a.end());
int answer = a[k - 1];
~~~

其平均复杂度为线性级别，通常是竞赛中最方便的选择。

## 复杂度对比

- 排序：\(O(n\log n)\)，会得到完整有序数组；
- Quickselect：期望 \(O(n)\)，最坏 \(O(n^2)\)；
- nth_element：平均线性复杂度，适合只求一个排名元素。

使用前应检查 \(1\le k\le n\)。数组可能包含重复值，因此“第 k 小”按多重集合排名理解。
