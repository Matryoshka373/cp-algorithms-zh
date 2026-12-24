---
tags:
  - Translated
---

# 牛顿法（Newton's Method）

牛顿法用于求解方程 \(f(x)=0\)。它从初始近似值 \(x_0\) 出发，利用函数在当前点的切线与横轴交点，生成下一个近似值。

## 迭代公式

在当前近似值 \(x_k\) 处，用切线近似函数：

\[
f(x)\approx f(x_k)+f'(x_k)(x-x_k)
\]

令右侧近似值为零，解得：

\[
\boxed{x_{k+1}=x_k-\frac{f(x_k)}{f'(x_k)}}
\]

不断重复，直到函数值足够接近零，或者相邻两次近似值变化足够小。

## 实现框架

~~~cpp
double newton(double x) {
    const double EPS = 1e-12;

    for (int iter = 0; iter < 100; ++iter) {
        double fx = f(x);
        double dfx = df(x);

        if (abs(fx) < EPS)
            return x;
        if (abs(dfx) < EPS)
            throw runtime_error("derivative too small");

        double next = x - fx / dfx;
        if (abs(next - x) < EPS)
            return next;
        x = next;
    }
    return x;
}
~~~

其中函数 \(f\) 与导数 \(f'\) 需要由具体问题提供。实际实现还应根据数值尺度选择容差，并检查结果是否满足原方程。

## 收敛性

若根 \(r\) 是单根、函数在根附近足够光滑，且初始点足够接近根，牛顿法通常具有局部二次收敛：误差在每轮迭代中近似平方下降。

但牛顿法并不保证从任意初始值都收敛：
- 若 \(f'(x_k)\) 接近零，更新步长可能非常大；
- 初始值不合适时，迭代可能发散或进入循环；
- 对重根，收敛速度通常会下降；
- 函数可能存在多个根，最终结果依赖初始值。

## 与二分法比较

二分法要求先找到函数值异号的区间，并在连续性条件下保证区间内有根。它收敛稳健，但通常是线性收敛。

牛顿法在根附近往往更快，但需要导数且对初值敏感。工程中常结合两者：先用二分法缩小根区间，再使用牛顿法加速。
