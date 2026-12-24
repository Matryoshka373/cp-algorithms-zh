---
tags:
  - Translated
---

# 搜索图中的连通分量

给定一个含 \(n\) 个顶点、\(m\) 条边的无向图。若两个顶点之间存在路径，则称它们连通。连通关系将顶点划分为若干个**连通分量**：同一分量内任意两个顶点都互相可达，不同分量之间不存在路径。

## 算法思想

可以使用 DFS 或 BFS 找出所有连通分量。做法是：

1. 将所有顶点标记为未访问；
2. 从第一个未访问顶点启动一次 DFS/BFS；
3. 本次搜索访问到的所有顶点，恰好属于同一个连通分量；
4. 继续寻找未访问顶点并启动下一次搜索；
5. 直到所有顶点都被访问。

若图有多个连通分量，外层循环会为每个分量启动一次搜索。

## DFS 实现

~~~cpp
int n;
vector<vector<int>> adj;
vector<bool> used;
vector<int> component;

void dfs(int v) {
    used[v] = true;
    component.push_back(v);

    for (int u : adj[v]) {
        if (!used[u])
            dfs(u);
    }
}

vector<vector<int>> find_components() {
    used.assign(n, false);
    vector<vector<int>> components;

    for (int v = 0; v < n; ++v) {
        if (!used[v]) {
            component.clear();
            dfs(v);
            components.push_back(component);
        }
    }
    return components;
}
~~~

## 迭代实现

递归 DFS 的每一次函数调用都会占用程序调用栈。若图中存在很长的链，递归深度可能达到 \(O(n)\)，在顶点数很大时有栈溢出的风险。

可以用显式栈模拟 DFS。下面的写法在顶点出栈时才检查并标记，可能把同一个顶点多次压入栈，但每条邻接边仍只会在其起点真正展开时被扫描。若希望避免重复入栈，也可以在入栈时就标记顶点。

~~~cpp
vector<int> get_component(int start,
                          const vector<vector<int>>& adj,
                          vector<bool>& used) {
    vector<int> component;
    stack<int> st;
    st.push(start);

    while (!st.empty()) {
        int v = st.top();
        st.pop();
        if (used[v]) continue;

        used[v] = true;
        component.push_back(v);

        for (int u : adj[v]) {
            if (!used[u])
                st.push(u);
        }
    }
    return component;
}
~~~

## 复杂度

邻接表存储图时，所有顶点总共只会被真正访问一次，每条无向边从两个端点各检查一次：

- 时间复杂度：\(O(n+m)\)。
- 辅助空间复杂度：\(O(n)\)，用于访问标记、搜索栈和分量列表。

## 练习题

- [CSES — Building Roads](https://cses.fi/problemset/task/1666)
- [CodeChef — GERALD07](https://www.codechef.com/MARCH14/problems/GERALD07)
