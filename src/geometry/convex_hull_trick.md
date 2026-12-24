---
tags:
  - Translated
---

# 凸包优化（Convex Hull Trick）与 Li Chao Tree

凸包优化用于加速一类动态规划转移：

\[
dp_i=\min_{j<i}(m_jx_i+b_j)
\]

每个已有状态对应一条直线 \(y=m_jx+b_j\)，查询时需要求所有直线在 \(x_i\) 处的最小值。

## 从 DP 转化为直线

例如：

\[
dp_i=toll_i+\min_{j<i}
\left(cost_j(x_i-x_j)+dp_j\right)
\]

整理得到：

\[
dp_i=toll_i+\min_{j<i}
\left(cost_jx_i+(dp_j-cost_jx_j)\right)
\]

因此状态 \(j\) 对应直线：

\[
y=cost_jx+(dp_j-cost_jx_j)
\]

在 \(x=x_i\) 处查询最小值，再加上 \(toll_i\)。

## 单调凸包

若新加入直线的斜率单调，且查询位置也单调，可以用双端队列维护下凸包。斜率按序排列时，若中间一条直线永远不可能成为最优，就将它删除。判断可以通过相邻直线交点的先后顺序完成，也可交叉相乘避免浮点除法。

每条直线最多加入、删除一次，因此总复杂度为 \(O(n)\)，摊还到每次插入和查询为 \(O(1)\)。

## Li Chao Tree

若斜率或查询位置不单调，可以在整数定义域 \([L,R]\) 上建立 Li Chao 线段树。

每个节点保存一条在该区间某个位置最优的直线。插入新直线时：
1. 比较新旧直线在区间中点的函数值；
2. 将中点处更优的直线保存在当前节点；
3. 另一条直线只可能在左半区间或右半区间的一侧更优；
4. 递归插入对应子区间。

查询 \(x\) 时，沿根到叶子的路径访问所有经过的节点，取这些直线在 \(x\) 处的最小值。

~~~cpp
struct Line {
    long long m, b;
    long long eval(long long x) const { return m * x + b; }
};

struct LiChao {
    struct Node {
        Line line;
        bool has = false;
        Node *left = nullptr, *right = nullptr;
    };

    long long L, R;
    Node* root = new Node();

    LiChao(long long l, long long r) : L(l), R(r) {}

    void add_line(Line nw) { add_line(root, L, R, nw); }

    void add_line(Node* t, long long l, long long r, Line nw) {
        if (!t->has) {
            t->line = nw;
            t->has = true;
            return;
        }

        long long mid = l + (r - l) / 2;
        bool lef = nw.eval(l) < t->line.eval(l);
        bool middle = nw.eval(mid) < t->line.eval(mid);

        if (middle) swap(nw, t->line);
        if (l == r) return;

        if (lef != middle) {
            if (!t->left) t->left = new Node();
            add_line(t->left, l, mid, nw);
        } else {
            if (!t->right) t->right = new Node();
            add_line(t->right, mid + 1, r, nw);
        }
    }

    long long query(long long x) const {
        return query(root, L, R, x);
    }

    long long query(Node* t, long long l,
                    long long r, long long x) const {
        const long long INF = (1LL << 62);
        if (!t || !t->has) return INF;

        long long ans = t->line.eval(x);
        if (l == r) return ans;

        long long mid = l + (r - l) / 2;
        if (x <= mid) return min(ans, query(t->left, l, mid, x));
        return min(ans, query(t->right, mid + 1, r, x));
    }
};
~~~

代码实现整数定义域上的最小值查询。应确保斜率、坐标与截距的乘积不会溢出；定义域必须覆盖所有查询点。

## 复杂度

- 单调斜率与单调查询：\(O(1)\) 摊还插入和查询；
- Li Chao Tree：每次插入与查询 \(O(\log(R-L+1))\)；
- 动态开点空间复杂度通常为 \(O(n\log C)\)，其中 \(C\) 是定义域大小。

## 相关算法

- [线段树](../data_structures/segment_tree.md)
- [动态规划分治优化](../dynamic_programming/divide-and-conquer-dp.md)
