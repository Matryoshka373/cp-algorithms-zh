---
tags:
  - Translated
---

# 双机流水车间调度：Johnson 规则

有 \(n\) 个任务，每个任务必须先在机器 \(A\) 上处理，再在机器 \(B\) 上处理。任务 \(i\) 在两台机器上的处理时间分别为 \(a_i,b_i\)。

两台机器都一次只能处理一个任务，任务不能中断。目标是安排任务顺序，使最后一个任务完成的时间（makespan）最小。

## Johnson 规则

把任务分成两组：

- 第一组：\(a_i\le b_i\)，按 \(a_i\) 从小到大排列；
- 第二组：\(a_i>b_i\)，按 \(b_i\) 从大到小排列。

最终顺序为第一组接第二组。

## 直观解释

若某个任务在第一台机器上处理时间很短，而在第二台机器上处理时间较长，应尽早安排它，以便第二台机器更早获得后续工作。

反之，若某个任务在第一台机器上耗时较长，而在第二台机器上耗时较短，可以把它放在靠后位置，避免过早占用第一台机器的处理顺序。

Johnson 规则能够通过相邻任务交换论证得到最优性，但它依赖于严格的两阶段流水车间模型。

## 实现

~~~cpp
struct Job {
    int id;
    long long a, b;
};

vector<Job> first, second;
for (int i = 0; i < n; ++i) {
    if (jobs[i].a <= jobs[i].b)
        first.push_back(jobs[i]);
    else
        second.push_back(jobs[i]);
}

sort(first.begin(), first.end(), [](const Job& x, const Job& y) {
    return x.a < y.a;
});

sort(second.begin(), second.end(), [](const Job& x, const Job& y) {
    return x.b > y.b;
});

vector<Job> order = first;
order.insert(order.end(), second.begin(), second.end());
~~~

得到顺序后，可以模拟两台机器的完成时间：

~~~cpp
long long end_a = 0, end_b = 0;

for (const Job& job : order) {
    end_a += job.a;
    end_b = max(end_b, end_a) + job.b;
}

long long makespan = end_b;
~~~

排序时间复杂度为 \(O(n\log n)\)，模拟计算为 \(O(n)\)。

## 注意事项

- 每个任务必须先经过机器 A，再经过机器 B；
- 两台机器均不可同时处理多个任务；
- 所有任务按同一个排列顺序经过两台机器；
- 目标是最小化最后一个任务的完成时间，而不是所有完成时间之和。

若有三台或更多机器，Johnson 规则一般不能直接使用；需要额外条件或其他调度算法。
