---
tags:
  - Translated
---

# 矩阵的秩

矩阵的秩（rank）是矩阵中线性无关的行或列的最大数量。矩阵不必是方阵。若矩阵大小为 \(n\times m\)，则 \(rank(A)\le\min(n,m)\)。

矩阵的秩也等于其所有非零子式的最高阶数。若 \(A\) 是 \(n\times n\) 方阵且行列式非零，则 \(rank(A)=n\)。

## 使用高斯消元求秩

通过初等行变换，可以把矩阵化为阶梯形。每找到一个新的主元（非零主元位置），秩就增加一。扫描某一列时，若剩余行中没有非零元素，应跳过这一列并继续寻找后面的主元列。

~~~cpp
int matrix_rank(vector<vector<double>> a) {
    const double EPS = 1e-9;
    int n = (int)a.size();
    int m = (int)a[0].size();
    int rank = 0;

    for (int col = 0; col < m && rank < n; ++col) {
        int pivot = rank;
        for (int i = rank; i < n; ++i)
            if (abs(a[i][col]) > abs(a[pivot][col]))
                pivot = i;

        if (abs(a[pivot][col]) < EPS)
            continue;

        swap(a[pivot], a[rank]);
        for (int i = rank + 1; i < n; ++i) {
            double factor = a[i][col] / a[rank][col];
            for (int j = col; j < m; ++j)
                a[i][j] -= factor * a[rank][j];
        }
        ++rank;
    }
    return rank;
}
~~~

时间复杂度为 \(O(\min(n,m)\cdot nm)\)，方阵时为 \(O(n^3)\)。代码使用绝对值最大的候选主元，以改善数值稳定性。

## 与线性方程组的关系

对增广矩阵 \([A\mid b]\) 做消元，可以分别计算 \(rank(A)\) 和 \(rank([A\mid b])\)。根据 Rouché–Capelli 定理：

- 若二者不相等，方程组无解；
- 若二者相等且等于未知数个数，则有唯一解；
- 若二者相等但小于未知数个数，则有无穷多解。

对于整数或有理数矩阵，若要求精确秩，可以使用分数消元或整数消元，避免浮点误差。

## 相关算法

- [Gauss–Jordan 消元求解线性方程组](linear-system-gauss.md)
- [使用高斯消元计算行列式](determinant-gauss.md)
