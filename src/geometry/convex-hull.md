---
tags:
  - Translated
---

# 凸包（Convex Hull）

给定平面上的若干点，包含所有点的最小凸多边形称为这些点的凸包。若所有点共线，凸包退化为一条线段或一个点。

凸包是计算几何的基础结构，可用于最远点对、最小外接矩形、点包含测试和多边形合并等问题。

## Andrew 单调链算法

将所有点按 x 坐标升序、再按 y 坐标升序排序。随后分别构造下凸壳和上凸壳：

- 从左到右扫描，若加入新点会让最后三个点形成非左转（叉积小于等于零），就弹出中间点；
- 从右到左重复操作，构造另一侧凸壳；
- 拼接两部分并去掉重复端点。

每个点至多入栈、出栈常数次，因此排序后构造为线性时间。

## 实现

~~~cpp
struct Point {
    long long x, y;
};

using i128 = __int128_t;

i128 cross(Point a, Point b, Point c) {
    return (i128)(b.x - a.x) * (c.y - a.y)
         - (i128)(b.y - a.y) * (c.x - a.x);
}

vector<Point> convex_hull(vector<Point> p) {
    sort(p.begin(), p.end(), [](const Point& a, const Point& b) {
        return tie(a.x, a.y) < tie(b.x, b.y);
    });

    p.erase(unique(p.begin(), p.end(), [](const Point& a, const Point& b) {
        return a.x == b.x && a.y == b.y;
    }), p.end());

    if (p.size() <= 1) return p;

    vector<Point> h;

    for (const Point& x : p) {
        while (h.size() >= 2 &&
               cross(h[h.size() - 2], h.back(), x) <= 0)
            h.pop_back();
        h.push_back(x);
    }

    int lower_size = (int)h.size();
    for (int i = (int)p.size() - 2; i >= 0; --i) {
        while ((int)h.size() > lower_size &&
               cross(h[h.size() - 2], h.back(), p[i]) <= 0)
            h.pop_back();
        h.push_back(p[i]);
    }

    h.pop_back();
    return h;
}
~~~

使用小于等于零的条件会删除位于凸包边界内部的共线点，只保留极端顶点。若题目要求保留边界上的所有点，需要调整共线处理，并小心避免重复点。

## 复杂度

- 排序：\(O(n\log n)\)；
- 构造上下凸壳：\(O(n)\)；
- 总时间复杂度：\(O(n\log n)\)；
- 空间复杂度：\(O(n)\)。

## 相关算法

- [线段相交](intersection-of-segments.md)
- [点在凸多边形内](point-in-convex-polygon.md)
- [多边形面积](polygon-area.md)
