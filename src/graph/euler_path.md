---
tags:
  - Translated
---

# 欧拉路径：在线性时间内遍历所有边

欧拉路径是恰好经过每条边一次的路径；若起点和终点相同，则称为欧拉回路。这里讨论允许重边和自环的无向多重图。

## 存在条件

忽略孤立顶点后，所有度数非零的顶点必须位于同一个连通分量中。

- 欧拉回路存在，当且仅当所有顶点度数均为偶数；
- 欧拉路径存在但不是回路，当且仅当恰有两个顶点度数为奇数；
- 若奇度顶点数量超过 2，则不存在欧拉路径。

若存在两个奇度顶点，它们分别是欧拉路径的起点和终点；若所有顶点度数均为偶数，可以从任意非孤立顶点开始。

## Hierholzer 算法

算法逐条使用边，并在当前顶点没有未使用边时把它加入答案：
1. 从合法起点开始，把起点压入栈；
2. 若栈顶顶点还有未使用边，则取一条边并把另一端压入栈；
3. 若栈顶没有未使用边，则将它加入答案并弹栈；
4. 最后反转得到的顶点序列。

必须按边编号标记是否使用，才能正确处理平行边和自环。

## 无向多重图实现

~~~cpp
vector<vector<pair<int,int>>> adj;
vector<bool> used;
vector<int> euler_path;

bool find_euler_path(int start, int edge_count) {
    vector<int> ptr(adj.size(), 0);
    vector<int> st = {start};
    euler_path.clear();

    while (!st.empty()) {
        int v = st.back();

        while (ptr[v] < (int)adj[v].size() &&
               used[adj[v][ptr[v]].second])
            ++ptr[v];

        if (ptr[v] == (int)adj[v].size()) {
            euler_path.push_back(v);
            st.pop_back();
        } else {
            auto [to, id] = adj[v][ptr[v]++];
            if (used[id]) continue;
            used[id] = true;
            st.push_back(to);
        }
    }

    reverse(euler_path.begin(), euler_path.end());
    return (int)euler_path.size() == edge_count + 1;
}
~~~

输入每条无向边 \((u,v)\) 时，需要分别把 \((v,id)\) 加入 adj[u]、把 \((u,id)\) 加入 adj[v]，并将 used 初始化为 false。先检查度数条件，再选择合法起点。若最终顶点序列长度不是 \(E+1\)，说明有边位于另一个连通分量，不能构成完整欧拉路径。

## 复杂度

每条边恰好被使用一次，每个邻接表项只向前扫描：
- 时间复杂度：\(O(V+E)\)；
- 空间复杂度：\(O(V+E)\)。

## 相关算法

- [欧拉路径与欧拉回路](eulerian_path.md)
- [图的连通分量](search-for-connected-components.md)
