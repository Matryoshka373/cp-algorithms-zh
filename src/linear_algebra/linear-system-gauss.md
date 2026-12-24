---
tags:
  - Translated
---

# 使用 Gauss–Jordan 消元求解线性方程组

给定 \(n\) 个线性方程、\(m\) 个未知数，需要判断方程组是无解、唯一解还是无穷多解，并在有解时求出一组解。矩阵形式为：

\[
Ax=b
\]

其中 \(A\) 是 \(n\times m\) 系数矩阵，\(b\) 是常数列向量。把 \(b\) 追加到 \(A\) 的最后一列，得到增广矩阵。

## 初等行变换

Gauss–Jordan 消元通过交换两行、将一行乘以非零常数、将一行加上另一行的倍数，保持方程组的解集不变。

目标是让每个主元所在列除主元行外的元素都变成零。若方阵满秩，最终系数矩阵会变为单位矩阵；一般情况下则可能有自由变量。

## 主元选择

处理当前变量列时，在尚未处理的行中选择绝对值最大的非零元素作为主元，并将所在行交换到当前行。若该列剩余元素都接近零，则当前变量是自由变量候选，跳过该列并继续处理后续变量。

选择较大绝对值的主元通常能改善浮点消元的数值稳定性，但不能完全消除舍入误差。

## 实现

函数返回：
- 0：无解；
- 1：唯一解；
- 2：无穷多解。

若有解，向量 ans 返回一组特解。对于自由变量，将其设为零。

~~~cpp
int gauss(vector<vector<double>> a, vector<double>& ans) {
    const double EPS = 1e-9;
    int n = (int)a.size();
    int m = (int)a[0].size() - 1;

    vector<int> where(m, -1);
    int row = 0;

    for (int col = 0; col < m && row < n; ++col) {
        int sel = row;
        for (int i = row; i < n; ++i)
            if (abs(a[i][col]) > abs(a[sel][col]))
                sel = i;

        if (abs(a[sel][col]) < EPS)
            continue;

        swap(a[sel], a[row]);
        where[col] = row;

        for (int i = 0; i < n; ++i) {
            if (i == row) continue;
            double factor = a[i][col] / a[row][col];
            for (int j = col; j <= m; ++j)
                a[i][j] -= factor * a[row][j];
        }
        ++row;
    }

    ans.assign(m, 0);
    for (int col = 0; col < m; ++col)
        if (where[col] != -1)
            ans[col] = a[where[col]][m] / a[where[col]][col];

    for (int i = 0; i < n; ++i) {
        double lhs = 0;
        for (int j = 0; j < m; ++j)
            lhs += a[i][j] * ans[j];
        if (abs(lhs - a[i][m]) > EPS)
            return 0;
    }

    for (int col = 0; col < m; ++col)
        if (where[col] == -1)
            return 2;

    return 1;
}
~~~

输入的每一行应包含 \(m\) 个系数和一个常数项。该实现使用浮点数，返回的特解是数值近似解。

## 解的数量与矩阵秩

若 \(A\) 为系数矩阵，\([A\mid b]\) 为增广矩阵，则：

- \(rank(A)\ne rank([A\mid b])\)：无解；
- 两个秩相等且等于 \(m\)：唯一解；
- 两个秩相等但小于 \(m\)：无穷多解。

当存在自由变量时，代码将其赋值为零，从而得到一组特解，但这并不意味着解只有一个。

## 模意义下的线性方程组

消元过程也可以用于模数运算，但除法必须改为乘以模逆元，而且要求主元在该模数下可逆。若模数为质数，非零主元一定存在逆元；若模数为合数，则需要额外检查主元与模数是否互质。

在模 \(2\) 的情形，行变换可以用异或和位集实现，通常比浮点消元更高效。

## 复杂度

若矩阵有 \(n\) 行、\(m\) 个未知数，时间复杂度为 \(O(\min(n,m)\cdot nm)\)。方阵情况下为 \(O(n^3)\)。

## 相关算法

- [矩阵的秩](rank-matrix.md)
- [高斯消元计算行列式](determinant-gauss.md)
