---
tags:
  - Translated
---

# 判断二分图

如果一个无向图的顶点可以划分为两个互不相交的集合 \(A\) 和 \(B\)，并且每条边都连接两个不同集合中的顶点，那么这个图称为**二分图**。换句话说，图中不存在连接同一集合内两个顶点的边。

等价地说，一个图是二分图，当且仅当它可以用两种颜色给顶点染色，并且每条边的两个端点颜色不同。

还有一个重要判定条件：**无向图是二分图，当且仅当它不含奇数长度的环。**

## BFS 染色算法

对每个尚未访问的连通分量分别进行 BFS。给起点染色为 \(0\)，每次访问邻接点时，令其颜色为当前顶点颜色异或 \(1\)：

\[
color[u] = color[v] \oplus 1
\]

如果一条边的两个端点已经被染成相同颜色，则图不是二分图。

必须遍历所有连通分量，不能只从顶点 \(0\) 开始一次 BFS，否则可能漏掉其他分量中的奇环。

~~~cpp
bool is_bipartite(int n, const vector<vector<int>>& adj) {
    vector<int> color(n, -1);
    queue<int> q;

    for (int s = 0; s < n; ++s) {
        if (color[s] != -1) continue;

        color[s] = 0;
        q.push(s);

        while (!q.empty()) {
            int v = q.front();
            q.pop();

            for (int u : adj[v]) {
                if (color[u] == -1) {
                    color[u] = color[v] ^ 1;
                    q.push(u);
                } else if (color[u] == color[v]) {
                    return false;
                }
            }
        }
    }
    return true;
}
~~~

若需要输出二分图的两个部分，只需保留 color 数组：颜色为 \(0\) 的顶点属于一侧，颜色为 \(1\) 的顶点属于另一侧。

## 复杂度

- 时间复杂度：\(O(n+m)\)，每个顶点入队一次，每条无向边至多从两端各检查一次。
- 空间复杂度：\(O(n)\)，用于颜色数组和队列；邻接表本身占用 \(O(n+m)\)。

## 典型应用

二分图判定常用于判断冲突关系能否被分成两组，例如把互相冲突的对象安排到不同组。二分图还是二分图匹配、最大流建模等问题的重要基础。

## 练习题

- [CSES — Building Teams](https://cses.fi/problemset/task/1668)
- [Codeforces — Beautiful Graph](https://codeforces.com/contest/1093/problem/D)
- [SPOJ — BUGLIFE](https://www.spoj.com/problems/BUGLIFE)
