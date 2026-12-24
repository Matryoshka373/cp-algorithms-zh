---
tags:
  - Translated
---

# 最大子段和与最小子段和

给定数组 \(a_0,a_1,\ldots,a_{n-1}\)，求一个非空连续子数组，使得元素之和最大：

\[
\max_{0\le l\le r<n}\sum_{i=l}^{r}a_i
\]

最小子段和问题完全类似，只需把最大化改为最小化，或将所有元素取相反数。

## 前缀和与最小前缀

定义前缀和：

\[
s[0]=0,\qquad s[r+1]=\sum_{i=0}^{r}a_i
\]

区间 \([l,r]\) 的和为：

\[
s[r+1]-s[l]
\]

固定右端点 \(r\)，要使区间和最大，就需要在所有 \(0\le l\le r\) 的前缀和中找到最小值。

因此从左到右扫描时，只需维护：
- 当前前缀和 sum；
- 之前出现过的最小前缀和 min_sum；
- 最小前缀和对应的位置。

## 实现：同时恢复区间端点

~~~cpp
long long max_subarray_sum(
    const vector<long long>& a,
    int& best_l, int& best_r
) {
    long long sum = 0;
    long long min_sum = 0;
    int min_pos = -1;

    long long best = LLONG_MIN;
    best_l = best_r = 0;

    for (int r = 0; r < (int)a.size(); ++r) {
        sum += a[r];

        if (sum - min_sum > best) {
            best = sum - min_sum;
            best_l = min_pos + 1;
            best_r = r;
        }

        if (sum < min_sum) {
            min_sum = sum;
            min_pos = r;
        }
    }
    return best;
}
~~~

这里将当前区间作为候选答案后，再更新最小前缀和，确保子数组非空。若有多个答案，代码保留首次遇到的最大值。

## Kadane 算法

另一种等价写法是维护以当前位置结尾的最大子段和：

\[
dp[r]=\max(a_r,dp[r-1]+a_r)
\]

也就是：要么从当前位置重新开始，要么把当前元素接到之前的最优子段后面。

~~~cpp
long long kadane(const vector<long long>& a) {
    long long current = a[0];
    long long answer = a[0];

    for (int i = 1; i < (int)a.size(); ++i) {
        current = max(a[i], current + a[i]);
        answer = max(answer, current);
    }
    return answer;
}
~~~

初始化为 \(a[0]\) 能正确处理全部元素均为负数的情况。若错误地把答案初始化为 \(0\)，就会把“允许空子数组”的版本与非空子数组版本混淆。

## 复杂度

两种算法都只扫描数组一次：

- 时间复杂度：\(O(n)\)；
- 额外空间复杂度：\(O(1)\)。

## 带长度限制的变形

若要求子数组长度处于 \([L,R]\)，可以使用前缀和与单调队列：

对于右端点 \(r\)，合法左端点对应的前缀下标位于 \([r-R,r-L]\)。在这个滑动窗口内维护最小前缀和，就能在线性时间内求解。

## 二维最大子矩阵

把矩阵的上下边界固定，将这两行之间每一列的元素求和，压缩成一维数组，再运行最大子段和算法。

若矩阵大小为 \(n\times m\)，枚举两条边界并扫描另一维，时间复杂度可达到 \(O(\min(n,m)^2\max(n,m))\)。

## 相关算法

- [前缀和](../data_structures/prefix-sum.md)
- [单调队列](../data_structures/stack_queue_modification.md)
