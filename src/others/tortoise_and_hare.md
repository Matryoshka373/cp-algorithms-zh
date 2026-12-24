---
tags:
  - Translated
---

# Floyd 判圈算法：龟兔赛跑

Floyd 判圈算法（Tortoise and Hare）使用两个速度不同的指针，在 \(O(1)\) 额外空间内判断链表是否存在环，并找到环的入口。

## 第一步：判断是否存在环

令 slow 和 fast 都从链表头结点出发：
- slow 每次向后移动一步；
- fast 每次向后移动两步。

若链表无环，fast 最终会到达空指针；若存在环，fast 会在环中不断追赶 slow，二者最终相遇。

~~~cpp
bool has_cycle(ListNode* head) {
    ListNode* slow = head;
    ListNode* fast = head;

    while (fast != nullptr && fast->next != nullptr) {
        slow = slow->next;
        fast = fast->next->next;

        if (slow == fast)
            return true;
    }
    return false;
}
~~~

必须先判断 fast 和 fast->next 是否为空，才能安全执行两步移动。

## 第二步：找到环的入口

假设链表头到环入口的距离为 \(a\)，环长为 \(L\)，相遇点在环入口之后 \(b\) 步处。

slow 第一次相遇时走过：

\[
a+b+xL
\]

fast 走过：

\[
2(a+b+xL)
\]

由于 fast 比 slow 多走整数圈，二者距离满足：

\[
a+b\equiv0\pmod L
\]

因此：

\[
a\equiv-b\pmod L
\]

这意味着：从相遇点继续向前走 \(a\) 步，恰好到达环入口。与此同时，从链表头出发走 \(a\) 步也会到达环入口。

所以找到相遇点后，将 slow 重置到 head，再让 slow 与 fast 每次都移动一步，它们下一次相遇的位置就是环入口。

~~~cpp
ListNode* detect_cycle(ListNode* head) {
    ListNode* slow = head;
    ListNode* fast = head;

    while (fast != nullptr && fast->next != nullptr) {
        slow = slow->next;
        fast = fast->next->next;

        if (slow == fast) {
            slow = head;
            while (slow != fast) {
                slow = slow->next;
                fast = fast->next;
            }
            return slow;
        }
    }
    return nullptr;
}
~~~

若无环，返回 nullptr；若有环，返回环入口节点。

## 复杂度

设链表非环部分长度为 \(a\)，环长为 \(L\)：

- 时间复杂度：\(O(a+L)\)，即 \(O(n)\)；
- 额外空间复杂度：\(O(1)\)。

## 不仅适用于链表

该算法也可用于函数迭代：

\[
x_{i+1}=f(x_i)
\]

若状态空间有限，序列最终一定会进入一个循环。两个指针以不同速度推进，就可以找到循环存在性与循环入口。这一思想也用于 Pollard–Rho 整数分解算法。

## 练习题

- [LeetCode — Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/)
- [LeetCode — Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/)
- [LeetCode — Happy Number](https://leetcode.com/problems/happy-number/)
- [LeetCode — Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/)
