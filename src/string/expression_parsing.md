---
tags:
  - Translated
---

# 表达式解析

表达式解析用于把输入的算术表达式转换为可计算的结构。常见问题包括运算符优先级、括号、单目运算符和右结合运算符。

最常用的方法之一是递归下降解析：为不同优先级的语法规则编写不同函数。

## 文法设计

对于只包含整数、括号、加减乘除和乘方的表达式，可以设计如下层级：

\[
\begin{aligned}
Expr&\to Term\ ((+|-)\ Term)^*\\
Term&\to Unary\ ((*|/)\ Unary)^*\\
Unary&\to (+|-)\ Unary\ |\ Power\\
Power&\to Primary\ (^Unary)?\\
Primary&\to Number\ |\ (Expr)
\end{aligned}
\]

这里乘方通过右侧递归实现右结合。例如 \(2^{3^2}\) 解析为 \(2^{(3^2)}\)。单目正负号与乘方的优先级也由文法明确规定。

## 递归下降实现框架

下面示例解析非负整数和括号表达式，使用 double 计算结果。实际项目还需补充词法错误、除零和数值溢出处理。

~~~cpp
struct Parser {
    string s;
    int pos = 0;

    explicit Parser(string input) : s(move(input)) {}

    void skip_spaces() {
        while (pos < (int)s.size() && isspace(s[pos]))
            ++pos;
    }

    double parse_number() {
        skip_spaces();
        double x = 0;
        bool found = false;
        while (pos < (int)s.size() && isdigit(s[pos])) {
            found = true;
            x = x * 10 + (s[pos++] - '0');
        }
        if (!found) throw runtime_error("number expected");
        return x;
    }

    double primary() {
        skip_spaces();
        if (pos < (int)s.size() && s[pos] == '(') {
            ++pos;
            double x = expression();
            skip_spaces();
            if (pos == (int)s.size() || s[pos] != ')')
                throw runtime_error("missing )");
            ++pos;
            return x;
        }
        return parse_number();
    }

    double power() {
        double x = primary();
        skip_spaces();
        if (pos < (int)s.size() && s[pos] == '^') {
            ++pos;
            x = pow(x, unary());
        }
        return x;
    }

    double unary() {
        skip_spaces();
        if (pos < (int)s.size() && s[pos] == '+') {
            ++pos;
            return unary();
        }
        if (pos < (int)s.size() && s[pos] == '-') {
            ++pos;
            return -unary();
        }
        return power();
    }

    double term() {
        double x = unary();
        while (true) {
            skip_spaces();
            if (pos == (int)s.size()) break;
            char op = s[pos];
            if (op != '*' && op != '/') break;
            ++pos;
            double y = unary();
            if (op == '*') x *= y;
            else x /= y;
        }
        return x;
    }

    double expression() {
        double x = term();
        while (true) {
            skip_spaces();
            if (pos == (int)s.size()) break;
            char op = s[pos];
            if (op != '+' && op != '-') break;
            ++pos;
            double y = term();
            if (op == '+') x += y;
            else x -= y;
        }
        return x;
    }

    double parse() {
        double ans = expression();
        skip_spaces();
        if (pos != (int)s.size())
            throw runtime_error("unexpected token");
        return ans;
    }
};
~~~

这份文法把乘方设计为右结合，并使乘方优先级高于前缀正负号；因此负号会作用于完整的乘方表达式。若目标语言采用不同优先级规则，应相应调整文法。

## 另一种方法：运算符优先级分析

也可以先把中缀表达式转换成后缀表达式（逆波兰表达式），再用栈求值：

1. 操作数直接输出；
2. 左括号入栈；
3. 遇到运算符时，根据优先级和结合性弹出栈顶运算符；
4. 遇到右括号时，弹出直到左括号；
5. 扫描结束后弹出剩余运算符。

后缀表达式求值时，遇到操作数入栈，遇到二元运算符则弹出两个操作数计算，再把结果压回栈中。

## 复杂度

对于长度为 \(n\) 的表达式，每个字符通常只被扫描和处理常数次，因此解析时间为 \(O(n)\)，递归下降的额外空间取决于括号与运算符嵌套深度。

## 相关算法

表达式解析是编译器词法分析、语法分析和计算器实现的基础。更复杂的语法还可能包含变量、函数调用、数组下标、逻辑运算和类型检查。
