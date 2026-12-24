---
tags:
  - Translated
---

# 支持常数时间查询最小值的栈与队列

普通栈和队列并不支持 \(O(1)\) 时间查询最小值。通过为每个元素维护额外信息，或使用单调队列，可以让最小值查询达到常数时间。

本篇讨论三种结构：最小栈、单调队列，以及用两个最小栈实现的最小队列。

## 最小栈

栈中每个元素除了保存自身值，还保存“从该元素到栈底”范围内的最小值。

~~~cpp
stack<pair<int, int>> st;

void push(int x) {
    int mn = st.empty() ? x : min(x, st.top().second);
    st.push({x, mn});
}

void pop() {
    st.pop();
}

int minimum() {
    return st.top().second;
}
~~~

每个元素入栈时计算一次当前最小值。查询最小值只需读取栈顶附带的信息，因此 push、pop、minimum 都是 \(O(1)\)。

调用 pop 或 minimum 前需要确保栈非空。

## 单调队列：维护滑动窗口最小值

维护一个从队首到队尾单调递增的双端队列。队列中保存的是候选最小值，而不是窗口中的全部元素。

插入新元素 \(x\) 时，不断删除队尾所有大于 \(x\) 的元素，再把 \(x\) 放入队尾。因为这些被删除的元素比新元素大，而且比它更早进入窗口，所以它们以后永远不可能成为最小值。

当窗口左端删除元素 \(y\) 时，若队首正好等于 \(y\)，就把队首弹出；否则无需操作。

~~~cpp
deque<int> q;

// 插入新元素
while (!q.empty() && q.back() > x)
    q.pop_back();
q.push_back(x);

// 删除窗口左端的元素 x
if (!q.empty() && q.front() == x)
    q.pop_front();

// 当前窗口最小值
int mn = q.front();
~~~

每个元素至多入队一次、出队一次，因此连续执行 \(n\) 次操作的总时间复杂度为 \(O(n)\)，摊还到每次操作为 \(O(1)\)。

若数组中可能出现重复元素，使用“值 + 下标”存储会更稳妥，删除窗口元素时按下标判断，避免相同值混淆。

## 带下标的单调队列

~~~cpp
deque<pair<int, int>> q; // {value, index}

for (int i = 0; i < n; ++i) {
    while (!q.empty() && q.back().first >= a[i])
        q.pop_back();

    q.push_back({a[i], i});

    while (!q.empty() && q.front().second <= i - k)
        q.pop_front();

    if (i >= k - 1)
        answer.push_back(q.front().first);
}
~~~

上述代码求所有长度为 \(k\) 的滑动窗口最小值。队列中下标始终递增，且值严格递增。

## 双栈实现最小队列

如果需要保留队列中的所有元素，并且按正常队列语义出队，可以使用两个最小栈：

- 入队时压入栈 in；
- 出队时从栈 out 弹出；
- 若 out 为空，则把 in 中所有元素依次弹出并压入 out；
- 队列最小值等于两个栈当前最小值的较小者。

每个元素最多从 in 转移到 out 一次，因此入队、出队为摊还 \(O(1)\)，最小值查询为 \(O(1)\)。

~~~cpp
using MinStack = stack<pair<int, int>>;
MinStack in, out;

void push_stack(MinStack& st, int x) {
    int mn = st.empty() ? x : min(x, st.top().second);
    st.push({x, mn});
}

void push_queue(int x) {
    push_stack(in, x);
}

void transfer() {
    if (!out.empty()) return;
    while (!in.empty()) {
        int x = in.top().first;
        in.pop();
        push_stack(out, x);
    }
}

void pop_queue() {
    transfer();
    out.pop();
}

int queue_min() {
    if (in.empty()) return out.top().second;
    if (out.empty()) return in.top().second;
    return min(in.top().second, out.top().second);
}
~~~

调用出队或查询前必须保证队列非空。

## 复杂度总结

| 结构 | 插入 | 删除 | 查询最小值 |
|---|---:|---:|---:|
| 最小栈 | \(O(1)\) | \(O(1)\) | \(O(1)\) |
| 单调队列 | 摊还 \(O(1)\) | 摊还 \(O(1)\) | \(O(1)\) |
| 双栈最小队列 | 摊还 \(O(1)\) | 摊还 \(O(1)\) | \(O(1)\) |

## 练习题

- [CSES — Sliding Window Minimum](https://cses.fi/problemset/task/3221)
- [HackerRank — Queries with Fixed Length](https://www.hackerrank.com/challenges/queries-with-fixed-length/problem)
