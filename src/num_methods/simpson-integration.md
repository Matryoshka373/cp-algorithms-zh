---
tags:
  - Translated
---

# Simpson 数值积分

Simpson 法是一种通过抛物线近似函数来计算定积分的数值方法，通常比简单的矩形法和梯形法具有更高精度。

## 基本公式

考虑区间 \([a,b]\)，令中点 \(m=(a+b)/2\)。用经过三个点 \((a,f(a))\)、\((m,f(m))\)、\((b,f(b))\) 的二次多项式近似函数，得到：

\[
\boxed{
\int_a^b f(x)\,dx
\approx
\frac{b-a}{6}
\left(f(a)+4f(m)+f(b)\right)
}
\]

该公式对次数不超过 \(3\) 的多项式可以精确积分。

## 复合 Simpson 公式

把区间等分为 \(n\) 段，其中 \(n\) 必须为偶数，步长为 \(h=(b-a)/n\)。复合公式为：

\[
\int_a^b f(x)\,dx
\approx
\frac h3\left[
f(x_0)+f(x_n)
+4\sum_{\substack{1\le i<n\\i\text{ 为奇数}}}f(x_i)
+2\sum_{\substack{2\le i<n\\i\text{ 为偶数}}}f(x_i)
\right]
\]

~~~cpp
double simpson(const function<double(double)>& f,
               double a, double b, int n) {
    if (n <= 0 || n % 2 != 0)
        throw invalid_argument("n must be a positive even number");

    double h = (b - a) / n;
    double sum = f(a) + f(b);

    for (int i = 1; i < n; ++i) {
        double x = a + i * h;
        sum += (i & 1 ? 4.0 : 2.0) * f(x);
    }
    return sum * h / 3.0;
}
~~~

## 误差与精度

若 \(f\) 有足够连续的四阶导数，复合 Simpson 公式的全局截断误差为 \(O(h^4)\)。减小步长通常可以提高精度，但同时会增加函数求值次数，并受到浮点舍入误差影响。

对于振荡强烈、存在奇点或不连续点的函数，简单均匀分割可能效果不佳，应考虑自适应 Simpson、区间分割或其他数值积分方法。

## 自适应 Simpson

自适应方法比较整个区间的一次 Simpson 近似与分成两半后的近似。如果二者差值足够小，就接受细分结果；否则递归细分左右两个子区间。

这种方法会把更多计算资源分配给变化较剧烈的区域。实现时应设置最大递归深度或最小区间长度，避免在奇点附近无限递归。
