---
tags:
  - Translated
---

# 单机任务调度：最短处理时间优先

考虑一台机器和 \(n\) 个任务。每个任务需要处理时间 \(p_i\)，所有任务在时刻 \(0\) 都已就绪，机器一次只能处理一个任务且不能中断。

如果目标是最小化所有任务完成时间之和（等价于最小化平均完成时间），最优策略是按处理时间从小到大排序，称为最短处理时间优先（Shortest Processing Time First，SPT）。

## 为什么按处理时间升序

考虑相邻两个任务 \(i,j\)，它们开始前机器已经工作了时间 \(t\)。

若先处理 \(i\) 再处理 \(j\)，两项完成时间之和为：

\[
(t+p_i)+(t+p_i+p_j)=2t+2p_i+p_j
\]

若先处理 \(j\) 再处理 \(i\)，则为：

\[
2t+2p_j+p_i
\]

前一种顺序更优，当且仅当：

\[
p_i\le p_j
\]

因此任何最优顺序都不能存在相邻的逆序任务，按处理时间升序排列即可得到最优解。

## 实现

~~~cpp
vector<int> order(n);
iota(order.begin(), order.end(), 0);

sort(order.begin(), order.end(), [&](int i, int j) {
    return p[i] < p[j];
});

long long elapsed = 0;
long long sum_completion = 0;

for (int id : order) {
    elapsed += p[id];
    sum_completion += elapsed;
}
~~~

排序时间复杂度为 \(O(n\log n)\)，计算完成时间和为 \(O(n)\)。

## 加权完成时间

若每个任务还有权重 \(w_i>0\)，目标改为最小化：

\[
\sum_i w_i C_i
\]

此时最优排序规则不再是单纯按处理时间升序，而是按：

\[
\frac{p_i}{w_i}
\]

从小到大排序，等价于按 \(w_i/p_i\) 从大到小排序，称为 Smith 规则。

## 适用条件

SPT 规则依赖于所有任务同时就绪、单机处理、不可抢占，以及目标为完成时间之和。若任务有不同释放时间、截止时间、优先级或机器数量，最优策略可能改变，不能直接套用该排序。
