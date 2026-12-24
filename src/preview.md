---
title: 页面预览
search:
  exclude: true
---

# Markdown 页面预览

本页用于检查当前站点的 Markdown、公式、代码块、表格和提示内容的渲染效果。编辑文章后，可以通过本地 MkDocs 服务实时预览。

## 数学公式

行内公式：\(a^2+b^2=c^2\)。

独立公式：

\[
\gcd(a,b)=\gcd(b,a\bmod b)
\]

## 代码块

~~~cpp
int gcd(int a, int b) {
    while (b != 0) {
        int r = a % b;
        a = b;
        b = r;
    }
    return a;
}
~~~

## 表格

| 算法 | 时间复杂度 | 说明 |
|---|---:|---|
| 二分查找 | \(O(\log n)\) | 有序区间 |
| 归并排序 | \(O(n\log n)\) | 稳定排序 |
| BFS | \(O(V+E)\) | 邻接表 |

## 本地实时预览

在仓库根目录执行：

~~~bash
python -m pip install -r requirements.txt
mkdocs serve
~~~

编辑 Markdown 文件并保存后，MkDocs 会自动重新构建页面。浏览器刷新即可检查排版。

本项目当前使用 MkDocs Material 的标准页面模板；本页不依赖上游仓库中未迁移的自定义浏览器编辑器模板。
