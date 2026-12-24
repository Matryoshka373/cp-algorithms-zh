---
tags:
  - Translated
---

# 使用 Kraut（LU 分解）计算行列式

Kraut 方法通过将矩阵分解为下三角矩阵 \(L\) 与上三角矩阵 \(U\)，来计算行列式。

若 \(A=LU\)，则：

\[
\det(A)=\det(L)\det(U)
\]

三角矩阵的行列式等于主对角线元素的乘积。若令 \(L\) 的主对角线全为 \(1\)，那么：

\[
\boxed{\det(A)=\prod_{i=1}^{n}U_{ii}}
\]

## LU 分解

令 \(L_{ii}=1\)。按列计算 \(U\) 和 \(L\) 的元素：

\[
U_{ij}=A_{ij}-\sum_{k=1}^{i-1}L_{ik}U_{kj},
\qquad i\le j
\]

\[
L_{ij}=
\frac{A_{ij}-\sum_{k=1}^{j-1}L_{ik}U_{kj}}{U_{jj}},
\qquad i>j
\]

整个计算过程需要三重循环，因此时间复杂度为 \(O(n^3)\)。

## 不带主元交换的实现

~~~cpp
bool lu_determinant(
    const vector<vector<double>>& a,
    double& det
) {
    const double EPS = 1e-12;
    int n = (int)a.size();

    vector<vector<double>> L(n, vector<double>(n, 0));
    vector<vector<double>> U(n, vector<double>(n, 0));

    for (int i = 0; i < n; ++i)
        L[i][i] = 1.0;

    for (int j = 0; j < n; ++j) {
        for (int i = 0; i <= j; ++i) {
            double sum = 0;
            for (int k = 0; k < i; ++k)
                sum += L[i][k] * U[k][j];
            U[i][j] = a[i][j] - sum;
        }

        if (abs(U[j][j]) < EPS)
            return false;

        for (int i = j + 1; i < n; ++i) {
            double sum = 0;
            for (int k = 0; k < j; ++k)
                sum += L[i][k] * U[k][j];
            L[i][j] = (a[i][j] - sum) / U[j][j];
        }
    }

    det = 1.0;
    for (int i = 0; i < n; ++i)
        det *= U[i][i];
    return true;
}
~~~

这里返回 false 不代表原矩阵一定不可逆，只表示在不交换行的当前分解顺序下遇到了零主元。某些可逆矩阵仍然需要行交换才能完成 LU 分解。

## 主元交换

为了处理更一般的矩阵，可以使用带部分主元选择的分解：

\[
PA=LU
\]

其中 \(P\) 是置换矩阵。此时：

\[
\det(A)=\det(P)\det(L)\det(U)
\]

\(\det(P)\) 等于行交换次数奇偶性对应的 \(+1\) 或 \(-1\)。因此每交换一次行，就需要翻转最终行列式的符号。

数值计算中常用部分主元选择，即在当前列的剩余行中选择绝对值最大的元素作为主元。这样通常比固定顺序的无交换 LU 分解更稳定。

## 适用场景与复杂度

- 时间复杂度：\(O(n^3)\)。
- 存储 \(L,U\)：空间复杂度 \(O(n^2)\)。
- 若需要反复求解多个右端项的线性方程组，LU 分解可以复用。
- 若只需计算一次行列式，高斯消元实现往往更直接。

## 相关算法

- [高斯消元计算行列式](determinant-gauss.md)
- [Gauss–Jordan 消元求解线性方程组](linear-system-gauss.md)
- [矩阵的秩](rank-matrix.md)
