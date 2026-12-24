---
tags:
  - Translated
---

# 线段相交

给定两条线段 \(AB\) 和 \(CD\)，判断它们是否有公共点。两条线段可能在端点相交、内部相交、共线重叠，也可能完全分离。

## 叉积与方向

定义二维向量叉积：

\[
cross(u,v)=u_xv_y-u_yv_x
\]

对于三个点 \(A,B,C\)，若：

\[
cross(B-A,C-A)>0
\]

则从 \(A\to B\) 到 \(A\to C\) 是逆时针转向；小于零表示顺时针；等于零表示三点共线。

## 一般相交判定

若两条线段真正相交，并且不考虑共线退化情况，则线段 \(AB\) 的两个端点应位于直线 \(CD\) 的两侧或其上，同时 \(CD\) 的两个端点也应位于直线 \(AB\) 的两侧或其上。

此外必须单独处理共线情形：两条共线线段相交，当且仅当它们在 x 轴和 y 轴上的投影都相交。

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

bool on_segment(Point a, Point b, Point p) {
    return cross(a, b, p) == 0 &&
           min(a.x, b.x) <= p.x && p.x <= max(a.x, b.x) &&
           min(a.y, b.y) <= p.y && p.y <= max(a.y, b.y);
}

bool segments_intersect(Point a, Point b, Point c, Point d) {
    i128 ab_c = cross(a, b, c);
    i128 ab_d = cross(a, b, d);
    i128 cd_a = cross(c, d, a);
    i128 cd_b = cross(c, d, b);

    if (ab_c == 0 && on_segment(a, b, c)) return true;
    if (ab_d == 0 && on_segment(a, b, d)) return true;
    if (cd_a == 0 && on_segment(c, d, a)) return true;
    if (cd_b == 0 && on_segment(c, d, b)) return true;

    return ((ab_c > 0 && ab_d < 0) || (ab_c < 0 && ab_d > 0)) &&
           ((cd_a > 0 && cd_b < 0) || (cd_a < 0 && cd_b > 0));
}
~~~

该实现使用整数坐标并通过 __int128 计算叉积，避免常见的 64 位中间乘积溢出。若坐标范围更大，需要采用更宽的精确算术。

## 复杂度

判断两条线段是否相交只进行常数次叉积与比较，时间复杂度为 \(O(1)\)，额外空间复杂度为 \(O(1)\)。

## 相关算法

- [直线相交](intersection-of-lines.md)
- [凸包](convex-hull.md)
