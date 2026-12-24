---
tags:
  - Translated
---

# 拓扑排序

给定一个含 \(n\) 个顶点、\(m\) 条边的有向图，寻找一个顶点排列，使得每条有向边 \(u\to v\) 都满足 \(u\) 在排列中位于 \(v\) 之前。这样的排列称为**拓扑序**。

拓扑序不一定唯一。只有**有向无环图（DAG）**才存在拓扑序：如果图中有环，那么沿环上的有向边会得到顶点必须依次排在下一个顶点之前的矛盾。

典型应用包括课程先修关系、任务调度、依赖分析，以及在满足先后约束的条件下安排事件。

## 方法一：基于 DFS 的拓扑排序

对图进行深度优先搜索。一个顶点 \(v\) 的所有出边都处理完毕、递归调用即将返回时，将 \(v\) 加入数组。

对于任意边 \(v\to u\)，顶点 \(u\) 会先于 \(v\) 完成搜索，因此先加入数组。最后将数组反转，就得到拓扑序。

为了判断图是否为 DAG，需要使用三种状态标记顶点：0 表示尚未访问，1 表示正在当前 DFS 路径中，2 表示已经完成搜索。

搜索过程中如果遇到状态为 1 的顶点，就发现了回边，图中存在有向环。

~~~cpp
vector<vector<int>> adj;
vector<int> state, order;
bool has_cycle = false;

void dfs(int v) {
    state[v] = 1;
    for (int u : adj[v]) {
        if (state[u] == 0) {
            dfs(u);
        } else if (state[u] == 1) {
            has_cycle = true;
        }
    }
    state[v] = 2;
    order.push_back(v);
}

bool topological_sort(int n) {
    state.assign(n, 0);
    order.clear();
    has_cycle = false;

    for (int v = 0; v < n; ++v) {
        if (state[v] == 0) dfs(v);
    }

    if (has_cycle) return false;
    reverse(order.begin(), order.end());
    return true;
}
~~~

若图中顶点数很大，递归 DFS 可能因为调用栈过深而溢出，可以改用显式栈模拟 DFS。

## 方法二：Kahn 算法（入度法）

入度是指进入一个顶点的边数。拓扑排序可以这样构造：

1. 统计每个顶点的入度；
2. 将所有入度为 0 的顶点加入队列；
3. 不断取出队首顶点并加入答案，同时删除它的所有出边，也就是把邻接点的入度减一；
4. 某个邻接点的入度变为 0 时，将它加入队列；
5. 若最终加入答案的顶点数等于 \(n\)，则拓扑排序成功；否则图中存在有向环。

~~~cpp
vector<int> topological_sort(int n, const vector<vector<int>>& adj) {
    vector<int> indeg(n, 0);
    for (int v = 0; v < n; ++v)
        for (int u : adj[v])
            ++indeg[u];

    queue<int> q;
    for (int v = 0; v < n; ++v)
        if (indeg[v] == 0) q.push(v);

    vector<int> order;
    while (!q.empty()) {
        int v = q.front();
        q.pop();
        order.push_back(v);

        for (int u : adj[v]) {
            if (--indeg[u] == 0)
                q.push(u);
        }
    }

    if ((int)order.size() != n)
        return {}; // 存在有向环
    return order;
}
~~~

这个实现用空数组表示失败。若图本身允许 \(n=0\)，应通过额外状态区分“空图的合法序列”和“排序失败”。

## 复杂度

两种方法都只需访问每个顶点和每条边常数次：

- 时间复杂度：\(O(n+m)\)。
- 空间复杂度：\(O(n+m)\)，包括邻接表、辅助数组与答案。

## 相关算法

- [深度优先搜索（DFS）](depth-first-search.md)
- [强连通分量](strongly-connected-components.md)
