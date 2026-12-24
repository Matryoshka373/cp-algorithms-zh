---
tags:
  - Translated
---

# Stern–Brocot 树与 Farey 序列

Stern–Brocot 树是一种枚举所有正有理数的结构。Farey 序列则是由分母不超过给定上限的既约分数组成的有序序列。两者都与分数的中值（mediant）密切相关。

## Stern–Brocot 树

从两个边界分数开始：

\[
\frac01,\qquad \frac10
\]

其中 \(1/0\) 可视作无穷大边界。对于任意两个相邻分数：

\[
\frac ab,\qquad\frac cd
\]

在它们之间插入中值：

\[
\frac{a+c}{b+d}
\]

不断重复这一过程，就得到 Stern–Brocot 树。

第一层为：

\[
\frac01,\frac11,\frac10
\]

下一层为：

\[
\frac01,\frac12,\frac11,\frac21,\frac10
\]

继续构造可以覆盖所有正有理数，而且每个正有理数恰好出现一次。

## 为什么中值仍然位于两数之间？

若：

\[
\frac ab<\frac cd
\]

且分母均为正，则：

\[
\frac ab<\frac{a+c}{b+d}<\frac cd
\]

因此中值严格位于两个相邻分数之间。

## 既约性：行列式恒等式

对于 Stern–Brocot 序列中两个相邻分数，始终有：

\[
bc-ad=1
\]

初始边界满足该性质。插入中值后，左右相邻分数分别为：

\[
\frac ab,\quad\frac{a+c}{b+d}
\]

以及：

\[
\frac{a+c}{b+d},\quad\frac cd
\]

两对相邻分数都继续满足交叉乘积差为 \(1\)。因此所有出现的分数均为既约分数。

## 在树中搜索分数

若目标分数为 \(p/q\)，从根节点 \(1/1\) 开始比较：
- 若 \(p/q\) 小于当前分数，向左走；
- 若大于当前分数，向右走；
- 相等时找到目标。

在实现中维护左右边界 \(a/b,c/d\)，中值为 \((a+c)/(b+d)\)。比较时应使用交叉乘法，避免浮点误差：

\[
p(b+d)\quad\text{与}\quad q(a+c)
\]

目标路径由 L、R 构成，唯一确定该正有理数。

若直接逐层构造整棵树，节点数量会指数增长；搜索单个分数通常更有意义。使用整数边界时，还要注意交叉乘积可能溢出。

## Farey 序列

\(F_n\) 表示所有满足以下条件的分数按升序排列得到的序列：

\[
0\le \frac ab\le1,\qquad
1\le b\le n,\qquad
\gcd(a,b)=1
\]

例如：

\[
F_5=
\left(
\frac01,\frac15,\frac14,\frac13,\frac25,
\frac12,\frac35,\frac23,\frac34,\frac45,
\frac11
\right)
\]

Farey 序列中相邻两项 \(a/b<c/d\) 满足：

\[
bc-ad=1
\]

因此它们的中值是既约分数，并且是两个相邻分数之间的重要候选。

## 生成 Farey 序列

给定最大分母 \(n\)，从：

\[
\frac01,\quad\frac1n
\]

开始。若当前相邻两项为 \(a/b,c/d\)，下一项可以通过：

\[
k=\left\lfloor\frac{n+b}{d}\right\rfloor
\]

\[
\boxed{
\frac ef=\frac{kc-a}{kd-b}
}
\]

得到。重复生成，直到到达 \(1/1\)。

该方法按升序生成所有分母不超过 \(n\) 的既约分数。

## 应用

Stern–Brocot 树与 Farey 序列常见于：
- 既约分数枚举；
- 有理数近似与搜索；
- 连分数和数论；
- 研究相邻分数的行列式性质。

## 相关算法

- [连分数](../algebra/continued-fractions.md)
- [扩展欧几里得算法](../algebra/extended-euclid-algorithm.md)
