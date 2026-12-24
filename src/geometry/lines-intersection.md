---
tags:
  - Translated
---

# 两条直线的交点

给定两条直线：

\[
a_1x+b_1y+c_1=0,\qquad
a_2x+b_2y+c_2=0
\]

若 \(D=a_1b_2-a_2b_1\ne0\)，则两条直线有唯一交点：

\[
x=\frac{b_1c_2-b_2c_1}{D},\qquad
y=\frac{c_1a_2-c_2a_1}{D}
\]

若 \(D=0\)，两条直线平行或重合。进一步检查系数的其他二阶行列式即可区分。

完整推导、浮点实现和等价直线判定见[直线相交](intersection-of-lines.md)。
