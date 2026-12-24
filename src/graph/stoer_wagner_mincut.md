---
tags:
  - Translated
---

# 全局最小割：Stoer–Wagner 算法

给定一个连通无向带权图，求一个非空真子集 \(S\)，使跨越 \(S\) 与 \(V\setminus S\) 的边权和最小。该问题称为全局最小割，与给定源点、汇点的最小 \(s-t\) 割不同。

Stoer–Wagner 算法在非负边权无向图上求全局最小割，使用邻接矩阵的朴素实现时间复杂度为 \(O(V^3)\)。

## 最大邻接搜索

在每一轮中，维护已经加入集合 \(A\) 的顶点集。对未加入的顶点 \(v\)，定义：

\[
w(v,A)=\sum_{u\in A}c(u,v)
\]

每一步选择与 \(A\) 连接边权和最大的顶点加入集合。设最后加入的两个顶点为 \(s,t\)，本轮得到的割权值为 \(w(t,A\setminus\{t\})\)。

随后把 \(t\) 合并到 \(s\)：对其他顶点 \(v\)，更新：

\[
c(s,v)\gets c(s,v)+c(t,v)
\]

重复进行 \(V-1\) 轮，所有阶段得到的割权值最小值就是全局最小割。

## 实现

~~~cpp
long long stoer_wagner(vector<vector<long long>> w) {
    int n = (int)w.size();
    if (n < 2) return 0;

    vector<int> vertices(n);
    iota(vertices.begin(), vertices.end(), 0);
    long long answer = LLONG_MAX;

    while (vertices.size() > 1) {
        vector<long long> weight(n, 0);
        vector<bool> used(n, false);
        int prev = -1;

        for (int it = 0; it < (int)vertices.size(); ++it) {
            int sel = -1;
            for (int v : vertices) {
                if (!used[v] &&
                    (sel == -1 || weight[v] > weight[sel]))
                    sel = v;
            }

            if (it == (int)vertices.size() - 1) {
                answer = min(answer, weight[sel]);

                for (int v : vertices) {
                    if (v == sel || v == prev) continue;
                    w[prev][v] += w[sel][v];
                    w[v][prev] = w[prev][v];
                }

                vertices.erase(find(vertices.begin(), vertices.end(), sel));
            } else {
                used[sel] = true;
                prev = sel;
                for (int v : vertices)
                    if (!used[v])
                        weight[v] += w[sel][v];
            }
        }
    }
    return answer;
}
~~~

输入矩阵应为对称矩阵，边权非负；无边位置为零。算法返回最小割权值。若要恢复割的顶点集合，还需在每次合并时维护每个收缩顶点所代表的原始顶点集合。

## 复杂度

每一阶段需要 \(O(V^2)\) 时间执行最大邻接搜索，共有 \(V-1\) 个阶段：
- 时间复杂度：\(O(V^3)\)；
- 空间复杂度：\(O(V^2)\)。

## 与最大流的区别

全局最小割没有指定源点和汇点。可以通过多次运行最大流得到，但 Stoer–Wagner 直接求解无向图的全局最小割。
