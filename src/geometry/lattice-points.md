---
tags:
  - Translated
---

# 多边形边界上的格点数量

格点是坐标均为整数的平面点。给定顶点均为格点的简单多边形，可以在线性时间内计算边界上的格点数量。

## 单条线段上的格点数

设线段端点为：

\[
A=(x_1,y_1),\qquad B=(x_2,y_2)
\]

令：

\[
dx=|x_2-x_1|,\qquad dy=|y_2-y_1|
\]

从 \(A\) 到 \(B\) 的格点步进方向可以约化为：

\[
\left(\frac{dx}{g},\frac{dy}{g}\right),
\qquad g=\gcd(dx,dy)
\]

因此，线段上的格点总数（包含两个端点）为：

\[
\boxed{g+1=\gcd(dx,dy)+1}
\]

## 多边形边界上的格点数

设多边形顶点依次为 \(P_0,\ldots,P_{n-1}\)，按模 \(n\) 循环。每条边的格点数为：

\[
\gcd(|x_{i+1}-x_i|,|y_{i+1}-y_i|)+1
\]

若直接求和，每个顶点会被相邻两条边重复计数一次。因此边界格点总数为：

\[
\boxed{
B=\sum_{i=0}^{n-1}
\gcd(|x_{i+1}-x_i|,|y_{i+1}-y_i|)
}
\]

## 实现

~~~cpp
long long boundary_lattice_points(
    const vector<pair<long long, long long>>& p
) {
    int n = (int)p.size();
    long long ans = 0;

    for (int i = 0; i < n; ++i) {
        auto [x1, y1] = p[i];
        auto [x2, y2] = p[(i + 1) % n];
        ans += gcd(llabs(x2 - x1), llabs(y2 - y1));
    }
    return ans;
}
~~~

## 与 Pick 定理的联系

若多边形是简单格点多边形，其内部格点数 \(I\)、边界格点数 \(B\) 和面积 \(A\) 满足：

\[
A=I+\frac B2-1
\]

因此：

\[
I=A-\frac B2+1
\]

这使得只需计算面积和边界格点数，就能得到内部格点数。

## 复杂度

每条边计算一次最大公约数，总时间复杂度为 \(O(n\log C)\)，其中 \(C\) 表示坐标差的数量级；额外空间复杂度为 \(O(1)\)。
