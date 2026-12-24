---
tags:
  - Translated
---

# 直线相交

在二维平面中，一条直线可以用一般式表示为：

\[
Ax+By+C=0
\]

给定两条直线：

\[
A_1x+B_1y+C_1=0,\qquad
A_2x+B_2y+C_2=0
\]

可以通过求解二元一次方程组，判断它们平行、重合还是相交于唯一一点。

## 行列式判定

定义：

\[
D=A_1B_2-A_2B_1
\]

若 \(D\ne0\)，两条直线有唯一交点：

\[
x=\frac{B_1C_2-B_2C_1}{D},\qquad
y=\frac{C_1A_2-C_2A_1}{D}
\]

若 \(D=0\)，则两条直线平行或重合。再比较系数是否成比例，即可区分两种情况。

## 通过两点确定直线

给定点 \(P_1(x_1,y_1)\)、\(P_2(x_2,y_2)\)，可以写成：

\[
A=y_1-y_2,\quad B=x_2-x_1,\quad
C=x_1y_2-x_2y_1
\]

代码中通常使用向量叉积表示方向关系，避免反复构造直线方程。

## 向量实现

~~~cpp
struct Point {
    double x, y;
};

Point operator-(Point a, Point b) {
    return {a.x - b.x, a.y - b.y};
}

double cross(Point a, Point b) {
    return a.x * b.y - a.y * b.x;
}

bool line_intersection(Point a, Point b,
                       Point c, Point d,
                       Point& out) {
    Point r = b - a;
    Point s = d - c;
    double den = cross(r, s);

    const double EPS = 1e-12;
    if (abs(den) < EPS)
        return false; // 平行或重合，没有唯一交点

    double t = cross(c - a, s) / den;
    out = {a.x + t * r.x, a.y + t * r.y};
    return true;
}
~~~

函数返回 true 表示存在唯一交点。若需要区分平行与重合，还应检查 \(cross(c-a,r)\) 是否也接近零。

## 数值精度

使用浮点数时，不应直接判断表达式是否等于零，而应使用适当的 EPS。EPS 的取值与坐标范围、运算次数和精度要求有关。

若输入坐标为整数且只需判断平行、共线或方向，可以使用整数叉积；当坐标较大时，应使用 __int128 等更宽类型避免乘法溢出。
