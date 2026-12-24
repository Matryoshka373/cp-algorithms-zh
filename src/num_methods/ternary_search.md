---
tags:
  - Translated
---

# 三分搜索（Ternary Search）

三分搜索用于在单峰或单谷函数上寻找极大值或极小值。它通过比较区间内部两个点的函数值，排除不可能包含最优点的一侧。

## 连续函数上的三分搜索

假设函数在区间 \([l,r]\) 上先单调递增、后单调递减，即存在一个极大点。取：

\[
m_1=l+\frac{r-l}{3},\qquad
m_2=r-\frac{r-l}{3}
\]

若 \(f(m_1)<f(m_2)\)，则极大点不可能位于 \([l,m_1]\)，令 \(l=m_1\)。

若 \(f(m_1)>f(m_2)\)，则极大点不可能位于 \([m_2,r]\)，令 \(r=m_2\)。

若两者相等，可以缩小到 \([m_1,m_2]\)。求极小值时，比较方向相反。

~~~cpp
double ternary_search(double l, double r) {
    for (int iter = 0; iter < 200; ++iter) {
        double m1 = l + (r - l) / 3.0;
        double m2 = r - (r - l) / 3.0;

        if (f(m1) < f(m2))
            l = m1;
        else
            r = m2;
    }
    return (l + r) / 2.0;
}
~~~

迭代次数固定时，时间复杂度为常数次函数求值；若按精度 \(\varepsilon\) 分析，则需要 \(O(\log((r-l)/\varepsilon))\) 次迭代。

## 整数区间上的三分搜索

若自变量只能取整数，可以不断缩小区间，直到剩余元素数量很少，再逐个检查。

~~~cpp
long long ternary_search_integer(long long l, long long r) {
    while (r - l > 3) {
        long long m1 = l + (r - l) / 3;
        long long m2 = r - (r - l) / 3;

        if (f(m1) < f(m2))
            l = m1;
        else
            r = m2;
    }

    long long best = l;
    for (long long x = l + 1; x <= r; ++x)
        if (f(x) > f(best))
            best = x;
    return best;
}
~~~

以上示例求最大值；求最小值时改变比较方向。

## 适用条件

三分搜索要求函数在搜索区间上具有单峰或单谷结构。若函数存在多个局部极值、平坦区间或不连续点，简单三分可能排除真正的全局最优点。

对于整数序列上具有单调性的离散目标，也可以根据相邻两点的函数值使用二分搜索。应先证明单峰性，再选择搜索方法。

## 相关算法

- [二分查找](binary_search.md)
