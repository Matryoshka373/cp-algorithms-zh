---
tags:
  - Translated
---

# 平衡三进制（Balanced Ternary）

平衡三进制是一种以 \(3\) 为基数的位值制数系统，但每一位不是 \(0,1,2\)，而是 \(-1,0,1\)。为了方便书写，通常用字符 Z 表示数字 \(-1\)。

一个数可以表示为：

\[
n=\sum_{i=0}^{k}d_i3^i,\qquad d_i\in\{-1,0,1\}
\]

例如：

\[
2_{10}=1Z,\qquad 3_{10}=10,\qquad
4_{10}=11,\qquad -1_{10}=Z
\]

## 转换算法

将整数转换为平衡三进制时，对当前数除以 3，并把余数规范化到 \(0,1,2\)：
- 余数为 \(0\) 或 \(1\)：直接作为当前位；
- 余数为 \(2\)：当前位写成 Z（即 \(-1\)），并把商加一。

因为 \(2=3+(-1)\)，当前位写成 \(-1\) 时需要向更高位进一。

~~~cpp
string to_balanced_ternary(long long n) {
    if (n == 0) return "0";

    string s;
    while (n != 0) {
        long long r = n % 3;
        n /= 3;

        if (r < 0) {
            r += 3;
            --n;
        }

        if (r == 2) {
            s.push_back('Z');
            ++n;
        } else {
            s.push_back(char('0' + r));
        }
    }

    reverse(s.begin(), s.end());
    return s;
}
~~~

该实现同时处理正数和负数。输出的字符从低位到高位生成，因此最后需要反转。

## 转回十进制

从左到右扫描，每次将当前结果乘以 \(3\)，再加上当前位的数值，其中 Z 对应 \(-1\)。

~~~cpp
long long from_balanced_ternary(const string& s) {
    long long value = 0;
    for (char c : s) {
        value *= 3;
        if (c == '1') value += 1;
        else if (c == 'Z') value -= 1;
    }
    return value;
}
~~~

## 性质与应用

- 正数和负数都可以直接表示，不需要额外负号；
- 每个整数都有唯一的平衡三进制表示；
- 加减法可以像普通位值制一样处理，只是每一位需要在 \(-1,0,1\) 之间规范化；
- 平衡三进制曾被用于 Setun 三进制计算机。
