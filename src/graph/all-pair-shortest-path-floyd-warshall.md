---
tags:
  - Translated
---

# Floyd–Warshall：多源最短路

Floyd–Warshall 算法用于求解所有顶点对之间的最短路径。它适用于顶点数较少、需要回答大量点对查询的图，并允许存在负权边，但不能存在负权环。

## 动态规划思想

定义：

\[
d^{(k)}[i][j]
\]

表示从 \(i\) 到 \(j\) 的路径中，只允许编号不超过 \(k\) 的顶点作为中间点时的最短距离。

处理顶点 \(k\) 时，最短路径要么不经过 \(k\)，要么经过 \(k\)：

\[
\boxed{
d[i][j]=\min(d[i][j],d[i][k]+d[k][j])
}
\]

由于状态只依赖上一阶段，可以原地更新二维矩阵。

## 实现

~~~cpp
const long long INF = (1LL << 60);
vector<vector<long long>> d(n, vector<long long>(n, INF));

for (int i = 0; i < n; ++i)
    d[i][i] = 0;

// 对每条边 u -> v，边权 w：
// d[u][v] = min(d[u][v], w)

for (int k = 0; k < n; ++k) {
    for (int i = 0; i < n; ++i) {
        if (d[i][k] == INF) continue;
        for (int j = 0; j < n; ++j) {
            if (d[k][j] == INF) continue;
            d[i][j] = min(d[i][j], d[i][k] + d[k][j]);
        }
    }
}
~~~

三重循环顺序不能随意交换：中间点 \(k\) 必须位于最外层，才能对应动态规划阶段。

## 负权边与负环

Floyd–Warshall 允许负权边。若存在负权环，最短路径可能没有有限下界。

算法结束后，若某个顶点 \(i\) 满足 \(d[i][i]<0\)，则存在负权环。若要判断点对 \((u,v)\) 的最短路是否因负环而无界，还需要检查是否存在负环顶点 \(k\)，使得 \(u\) 能到达 \(k\)，且 \(k\) 能到达 \(v\)。

## 复杂度

- 时间复杂度：\(O(V^3)\)；
- 空间复杂度：\(O(V^2)\)。

## 相关算法

- [Dijkstra 最短路](dijkstra.md)
- [Bellman–Ford](bellman_ford.md)
