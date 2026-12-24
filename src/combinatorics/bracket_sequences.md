---
tags:
  - Translated
---

# 括号序列

一个括号序列由左括号和右括号组成。若它可以正确匹配、嵌套，则称为合法括号序列。例如，"()"、"(())"、"()()" 合法；")("、"(()" 不合法。

## 合法条件

设左括号记为 \(+1\)，右括号记为 \(-1\)。从左到右扫描序列，维护当前前缀平衡值：

\[
balance=\#(\text{左括号})-\#(\text{右括号})
\]

一个长度为 \(2n\) 的括号序列合法，当且仅当：
1. 任意前缀的 balance 都不小于 \(0\)；
2. 整个序列结束时 balance 等于 \(0\)。

第一条保证不会出现右括号先于其匹配左括号的情况；第二条保证所有左括号最终都被匹配。

## 合法括号序列数量

含 \(n\) 对括号的合法序列数量为第 \(n\) 个 Catalan 数：

\[
C_n=\frac{1}{n+1}\binom{2n}{n}
\]

## 生成所有合法序列

可以使用 DFS 回溯构造。当前左括号数量还没达到 \(n\) 时，可以放入左括号；只有右括号数量少于左括号数量时，才允许放入右括号。

~~~cpp
void generate(int n, int open, int close, string cur) {
    if ((int)cur.size() == 2 * n) {
        cout << cur << '\n';
        return;
    }

    if (open < n)
        generate(n, open + 1, close, cur + '(');

    if (close < open)
        generate(n, open, close + 1, cur + ')');
}
~~~

每个合法序列只会生成一次。由于合法序列数量本身是 Catalan 数量级，总运行时间至少与输出规模成正比。

## 计数的动态规划

定义 \(dp[pos][balance]\) 为构造了前 pos 个字符、当前平衡值为 balance 的方案数。

每一步可以追加左括号，使 balance 加一；或者在 balance 大于零时追加右括号，使 balance 减一。最终答案是 \(dp[2n][0]\)。

## 相关算法

- [Catalan 数](catalan-numbers.md)
- [二项式系数](binomial-coefficients.md)
