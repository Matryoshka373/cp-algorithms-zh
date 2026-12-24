---
tags:
  - Translated
---

# 使用高斯消元计算行列式

给定一个 \(n\times n\) 方阵 \(A\)，计算它的行列式 \(\det(A)\)。

高斯消元可以在 \(O(n^3)\) 时间内把矩阵化为上三角矩阵。上三角矩阵的行列式等于主对角线元素的乘积。

## 行变换对行列式的影响

- 将某一行加上另一行的倍数：行列式不变。
- 交换两行：行列式变号。
- 将某一行乘以常数 \(c\)：行列式也乘以 \(c\)。

因此，消元时可以通过行相减消去当前列下方的元素，只需要记录行交换造成的符号变化。最终将所有主元相乘，就得到原矩阵的行列式。

若当前列在剩余行中找不到非零主元，则矩阵奇异，行列式为 \(0\)。

## 实现

~~~cpp
double determinant(vector<vector<double>> a) {
    const double EPS = 1e-9;
    int n = (int)a.size();
    double det = 1.0;

    for (int col = 0; col < n; ++col) {
        int pivot = col;
        for (int row = col + 1; row < n; ++row) {
            if (abs(a[row][col]) > abs(a[pivot][col]))
                pivot = row;
        }

        if (abs(a[pivot][col]) < EPS)
            return 0.0;

        if (pivot != col) {
            swap(a[pivot], a[col]);
            det = -det;
        }

        double value = a[col][col];
        det *= value;

        for (int row = col + 1; row < n; ++row) {
            double factor = a[row][col] / value;
            for (int j = col + 1; j < n; ++j)
                a[row][j] -= factor * a[col][j];
        }
    }
    return det;
}
~~~

代码在每一列选择绝对值最大的候选主元。若交换了两行，行列式符号翻转；每个主元都会被乘入答案。消元只更新主元下方的矩阵元素，因此最终得到上三角结构。

## 复杂度与数值精度

时间复杂度为 \(O(n^3)\)，额外空间复杂度为 \(O(n^2)\)（若原地修改输入矩阵，则额外空间可降为 \(O(1)\)）。

对于浮点矩阵，EPS 是判断数值是否接近零的阈值。阈值选择取决于数据规模与数值范围；若矩阵元素差异很大，必要时应采用缩放或更稳定的数值方法。

若矩阵元素为整数且需要精确行列式，可以使用整数消元、Bareiss 算法或其他精确算术方法，避免浮点舍入误差。

## 相关算法

- [Gauss–Jordan 消元求解线性方程组](linear-system-gauss.md)
- [矩阵的秩](rank-matrix.md)
- [LU 分解计算行列式](determinant-kraut.md)
