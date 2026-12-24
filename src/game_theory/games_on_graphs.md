---
tags:
  - Translated
---

# 图上的博弈（Games on Graphs）

可以把一个有限状态游戏表示为有向图：每个顶点代表一个游戏状态，每条有向边代表一次合法操作。玩家轮流沿有向边移动，无法移动的一方失败。

若状态图是 DAG，必胜态和必败态可以通过逆拓扑递推确定；若状态图含有环，还可能出现双方都能无限移动的平局状态，具体取决于游戏规则。

## DAG 上的必胜与必败状态

定义：
- 必败态（P-position）：当前玩家无论如何行动，都会把对手带到必胜态；
- 必胜态（N-position）：当前玩家存在一步操作，可以把对手带到必败态。

对于终止状态（出度为零），它是必败态。之后按逆拓扑顺序处理：
- 若某状态存在一个后继必败态，则它是必胜态；
- 若所有后继都是必胜态，则它是必败态。

## 含环状态图的分类

在有限有向图中，如果允许无限移动，状态可以分为三类：

- 必胜态：存在一条边通向必败态；
- 必败态：所有出边都通向必胜态；
- 平局态：既不能证明为必胜，也不能证明为必败。

可以使用反向图和队列从终止状态开始传播：

1. 所有出度为零的顶点先标记为必败态并入队；
2. 从队列取出一个已知状态 \(v\)，遍历所有前驱 \(u\)；
3. 如果 \(v\) 是必败态，那么 \(u\) 至少有一个后继为必败态，故 \(u\) 为必胜态；
4. 如果 \(v\) 是必胜态，则把 \(u\) 尚未被证明为必败态的后继计数减一；当计数降为零时，\(u\) 为必败态；
5. 最终仍未被标记的顶点为平局态。

## 实现

~~~cpp
enum Result { UNKNOWN, WIN, LOSE };

vector<int> classify_game(const vector<vector<int>>& adj) {
    int n = (int)adj.size();
    vector<vector<int>> rev(n);
    vector<int> remaining(n);
    vector<int> result(n, UNKNOWN);
    queue<int> q;

    for (int v = 0; v < n; ++v) {
        remaining[v] = (int)adj[v].size();
        for (int u : adj[v])
            rev[u].push_back(v);

        if (remaining[v] == 0) {
            result[v] = LOSE;
            q.push(v);
        }
    }

    while (!q.empty()) {
        int v = q.front();
        q.pop();

        for (int u : rev[v]) {
            if (result[u] != UNKNOWN)
                continue;

            if (result[v] == LOSE) {
                result[u] = WIN;
                q.push(u);
            } else {
                --remaining[u];
                if (remaining[u] == 0) {
                    result[u] = LOSE;
                    q.push(u);
                }
            }
        }
    }
    return result;
}
~~~

最终 UNKNOWN 状态表示无法从必胜/必败传播规则中确定，在这类有限图模型下可解释为平局态。若游戏规则中某些环状态有额外终止条件，需要根据题意扩展模型。

## 复杂度

使用邻接表和反向图时，每个顶点最多入队一次，每条边最多处理一次：

- 时间复杂度：\(O(n+m)\)；
- 空间复杂度：\(O(n+m)\)。

## 相关算法

- [Sprague–Grundy 定理与 Nim 游戏](sprague-grundy-nim.md)
- [拓扑排序](../graph/topological-sort.md)
