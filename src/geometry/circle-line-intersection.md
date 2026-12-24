---
tags:
  - Translated
---

# 圆与直线相交

给定圆心 \(C\)、半径 \(r\)，以及直线 \(P+tV\)，其中 \(V\ne0\)，求直线与圆的交点。

## 从投影求交点

先求圆心 \(C\) 在直线上的投影点：

\[
t_0=\frac{(C-P)\cdot V}{V\cdot V}
\]

\[
H=P+t_0V
\]

点 \(H\) 是圆心到直线的垂足。设圆心到直线的距离为 \(d\)，则：
- \(d>r\)：没有交点；
- \(d=r\)：相切，有一个交点；
- \(d<r\)：相交，有两个交点。

由直角三角形可知，从垂足到每个交点沿直线方向的参数偏移量满足：

\[
\Delta t=\frac{\sqrt{r^2-d^2}}{\sqrt{V\cdot V}}
\]

所以两个交点为：

\[
H\pm \Delta t V
\]

## 实现

~~~cpp
struct Point {
    double x, y;
};

Point operator+(Point a, Point b) {
    return {a.x + b.x, a.y + b.y};
}
Point operator-(Point a, Point b) {
    return {a.x - b.x, a.y - b.y};
}
Point operator*(Point a, double k) {
    return {a.x * k, a.y * k};
}
double dot(Point a, Point b) {
    return a.x * b.x + a.y * b.y;
}

vector<Point> circle_line_intersection(
    Point center, double r, Point p, Point v
) {
    const double EPS = 1e-10;
    double vv = dot(v, v);
    double t = dot(center - p, v) / vv;
    Point h = p + v * t;

    double d2 = dot(center - h, center - h);
    double delta = r * r - d2;

    if (delta < -EPS)
        return {};

    if (delta < 0) delta = 0;
    double shift = sqrt(delta / vv);

    if (shift < EPS)
        return {h};

    return {h - v * shift, h + v * shift};
}
~~~

代码假设直线方向向量非零。使用 EPS 处理浮点误差；若输入坐标为整数且只需判断是否相交，可以尽量使用精确整数运算。

## 复杂度

一次点积、投影和平方根运算即可完成，时间复杂度和额外空间复杂度均为 \(O(1)\)。
