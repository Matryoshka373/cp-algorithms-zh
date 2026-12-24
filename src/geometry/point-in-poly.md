---
tags:
  - Translated
---

# 点在多边形内（Point in Polygon）

给定一个简单多边形和查询点 \(P\)，判断点在多边形内部、外部还是边界上。

最常见的方法是射线法：从查询点向某个固定方向发射射线，统计射线与多边形边界的交点数量。

## 奇偶规则

若射线与多边形边界相交次数为奇数，则点在内部；若为偶数，则点在外部。

实现时要特别处理射线恰好经过顶点的情况，否则同一个顶点可能被相邻两条边重复计数，导致奇偶性错误。

另一种等价视角是沿多边形每条边判断它是否跨过查询点所在的水平线，再检查交点是否位于查询点右侧。

## 边界判定

必须先检查点是否在线段上。若点 \(P\) 与某条边的两个端点共线，且坐标落在该边的投影范围内，则点属于多边形边界。

## 浮点实现框架

~~~cpp
struct Point {
    double x, y;
};

double cross(Point a, Point b, Point c) {
    return (b.x - a.x) * (c.y - a.y)
         - (b.y - a.y) * (c.x - a.x);
}

bool on_segment(Point a, Point b, Point p) {
    const double EPS = 1e-10;
    return abs(cross(a, b, p)) < EPS &&
           min(a.x, b.x) - EPS <= p.x &&
           p.x <= max(a.x, b.x) + EPS &&
           min(a.y, b.y) - EPS <= p.y &&
           p.y <= max(a.y, b.y) + EPS;
}

// 返回 0 表示外部，1 表示内部，2 表示边界
int point_in_polygon(const vector<Point>& poly, Point p) {
    bool inside = false;
    int n = (int)poly.size();

    for (int i = 0; i < n; ++i) {
        Point a = poly[i];
        Point b = poly[(i + 1) % n];

        if (on_segment(a, b, p))
            return 2;

        bool crosses = (a.y > p.y) != (b.y > p.y);
        if (crosses) {
            double x = a.x + (b.x - a.x) *
                       (p.y - a.y) / (b.y - a.y);
            if (x > p.x)
                inside = !inside;
        }
    }

    return inside ? 1 : 0;
}
~~~

## 复杂度

每条边只检查一次，单次查询时间复杂度为 \(O(n)\)，额外空间复杂度为 \(O(1)\)。

若多边形是凸多边形，可以进行更快的二分定位，查询复杂度可降至 \(O(\log n)\)。

## 相关算法

- [点在凸多边形内](point-in-convex-polygon.md)
- [凸包](convex-hull.md)
