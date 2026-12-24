# CP-Algorithms 中文版

本仓库旨在将 [CP-Algorithms](https://github.com/cp-algorithms/cp-algorithms) —— 面向算法竞赛的算法与数据结构知识库 —— 翻译、整理为简体中文版本。

**当前状态：上游 170 个算法 Markdown 路径均已建立中文对应页面，94 个非 Markdown 资源也已迁入。** 这表示路径覆盖完成，不代表每篇都已逐段完整翻译并校对；目前仍有少数兼容入口/精简页面，全文对照、代码示例回归和正式部署尚未完成。

## 上游项目与署名

- 上游项目：[cp-algorithms/cp-algorithms](https://github.com/cp-algorithms/cp-algorithms)
- 网站：[cp-algorithms.com](https://cp-algorithms.com/)
- 本仓库是非官方中文翻译/改编项目，与上游维护团队没有隶属或背书关系。
- 原项目内容采用 **Creative Commons Attribution-ShareAlike 4.0 International（CC BY-SA 4.0）**。本项目保留上游许可证全文，并遵循署名、相同方式共享等要求；详见 [LICENSE](LICENSE)。

## 翻译约定

| English | 中文 |
|---|---|
| Disjoint Set Union (DSU) | 并查集 |
| Binary Exponentiation | 快速幂（二进制幂） |
| Segment Tree | 线段树 |
| Fenwick Tree / Binary Indexed Tree | 树状数组 |
| Sparse Table | 稀疏表 |
| Sqrt Decomposition | 分块（平方分解） |
| Lowest Common Ancestor (LCA) | 最近公共祖先 |
| Strongly Connected Components (SCC) | 强连通分量 |
| Breadth-First Search (BFS) | 广度优先搜索 |
| Depth-First Search (DFS) | 深度优先搜索 |
| Binary Search | 二分查找 |
| Bellman–Ford | Bellman–Ford 最短路 |
| Floyd–Warshall | Floyd–Warshall 全源最短路 |
| Topological Sorting | 拓扑排序 |
| Bipartite Graph | 二分图 |
| Connected Components | 连通分量 |
| Bridges and Articulation Points | 桥与割点 |
| Strongly Connected Components | 强连通分量 |
| 2-SAT | 2-SAT 布尔可满足性 |
| Eulerian Path | 欧拉路径 |
| Dinic's Algorithm | Dinic 最大流 |
| Maximum Flow / Minimum Cut | 最大流最小割 |
| Negative Cycle | 负权环 |
| Strong Orientation | 强定向 |
| 0-1 BFS | 0-1 BFS 最短路 |
| Bellman–Ford | Bellman–Ford 最短路 |
| Floyd–Warshall | Floyd–Warshall 多源最短路 |
| Lowest Common Ancestor | 最近公共祖先 |
| Bipartite Matching | 二分图匹配 |
| Min-Cost Flow | 最小费用最大流 |
| Prim's Algorithm | Prim 最小生成树 |
| Heavy-Light Decomposition | 重链剖分 |
| Treap | 树堆 / 笛卡尔树 |
| Sqrt Tree | 平方树 |
| Rollback Data Structure | 可回滚数据结构 |
| Binary Exponentiation | 快速幂（二进制幂） |
| Euclidean Algorithm | 欧几里得算法 |
| Extended Euclidean Algorithm | 扩展欧几里得算法 |
| Sieve of Eratosthenes | 埃拉托斯特尼筛法 |
| Modular Multiplicative Inverse | 模逆元 |
| Euler's Totient Function | 欧拉函数 |
| Prime Factorization | 质因数分解 |
| Primality Test | 素性测试 |
| Divisor Count / Sum | 约数个数与约数和 |
| Fibonacci Numbers | Fibonacci 数列 |
| Linear Diophantine Equation | 线性丢番图方程 |
| Linear Congruence | 线性同余方程 |
| Chinese Remainder Theorem (CRT) | 中国剩余定理 |
| Linear Sieve | 线性筛 |
| Factorial Modulo Prime | 阶乘模质数 |
| Dynamic Programming | 动态规划 |
| 0-1 Knapsack | 0-1 背包 |
| Longest Increasing Subsequence | 最长递增子序列 |
| Divide and Conquer DP | 动态规划分治优化 |
| Knuth Optimization | Knuth 优化 |
| Binomial Coefficient | 二项式系数 |
| Catalan Numbers | Catalan 数 |
| Inclusion–Exclusion | 容斥原理 |
| Stars and Bars | 隔板法 |
| Generating Combinations | 生成组合 |
| Burnside's Lemma | Burnside 引理 |
| Labeled Graphs | 标号图计数 |
| Bishops on a Chessboard | 棋盘放置象 |
| Prefix Function / KMP | 前缀函数与 KMP |
| Z Function | Z 函数 |
| String Hashing | 字符串哈希 |
| Rabin–Karp | Rabin–Karp 字符串匹配 |
| Manacher | Manacher 回文算法 |
| Aho–Corasick | AC 自动机 |
| Suffix Array | 后缀数组 |
| Suffix Automaton | 后缀自动机 |
| Expression Parsing | 表达式解析 |
| Lyndon Factorization | Lyndon 分解 |
| Main–Lorentz Algorithm | Main–Lorentz 重复串检测 |
| Ukkonen Suffix Tree | Ukkonen 后缀树 |
| Matrix Rank | 矩阵的秩 |
| Line Intersection | 直线相交 |
| Segment Intersection | 线段相交 |
| Convex Hull | 凸包 |
| Point in Polygon | 点在多边形内 |
| Polygon Area | 多边形面积 |
| Circle-Line Intersection | 圆与直线相交 |
| Circle-Circle Intersection | 两圆相交 |
| Common Tangents | 两圆公切线 |
| Minkowski Sum | Minkowski 和 |
| Closest Pair of Points | 最近点对 |
| Lattice Points | 格点计数 |
| Pick's Theorem | Pick 定理 |
| Sprague–Grundy | SG 函数 |
| MEX | 最小未出现非负整数 |
| Order Statistics | 第 k 小元素 |
| Newton's Method | 牛顿法 |
| Simpson's Rule | Simpson 数值积分 |
| Simulated Annealing | 模拟退火 |
| Ternary Search | 三分搜索 |
| Gaussian Elimination | 高斯消元 |

代码标识符、算法逻辑和数学公式原则上保持不变；中文译名以准确、统一为优先。

## 当前进度

### 已完成首轮中文整理
- [x] 并查集
- [x] 树状数组
- [x] 线段树基础
- [x] 稀疏表
- [x] 分块（平方分解）
- [x] 最小栈与最小队列
- [x] 随机化可并堆
- [x] 离线删除与回滚
- [x] Sqrt Tree
- [x] Treap（树堆）
- [x] 广度优先搜索（BFS）
- [x] 0-1 BFS
- [x] 深度优先搜索（DFS）
- [x] 二分查找
- [x] Dijkstra 单源最短路
- [x] 稀疏图 Dijkstra
- [x] Kruskal 最小生成树
- [x] Prim 最小生成树
- [x] Bellman–Ford 单源最短路
- [x] Floyd–Warshall 全源最短路
- [x] 拓扑排序
- [x] 二分图判定
- [x] 连通分量
- [x] 桥与割点
- [x] 强连通分量
- [x] 2-SAT
- [x] 欧拉路径与欧拉回路
- [x] 负权环检测
- [x] 网络最大流与最小割
- [x] Dinic 最大流
- [x] 无向图强定向
- [x] 0-1 BFS
- [x] Bellman–Ford 最短路
- [x] Floyd–Warshall 多源最短路
- [x] 拓扑排序
- [x] 倍增 LCA
- [x] 二分图最大匹配（Kuhn）
- [x] 最小费用最大流
- [x] Prim 最小生成树
- [x] 重链剖分
- [x] 带上下界需求的网络流

### 其他专题
- [x] 15 数码问题
- [x] Josephus 问题
- [x] 最大子段和与最小子段和
- [x] Stern–Brocot 树与 Farey 序列
- [x] Floyd 判圈算法

### 数值方法
- [x] 牛顿法求根
- [x] Simpson 数值积分
- [x] 模拟退火
- [x] 三分搜索

### 计算几何
- [x] 垂直分解
- [x] 由线段构造直线
- [x] 平面划分中的点定位
- [x] 平面图的面
- [x] 线段完整交集
- [x] Pick 定理兼容入口
- [x] 最近点对兼容入口
- [x] 直线相交兼容入口
- [x] 扫描线寻找相交线段
- [x] 半平面交兼容入口
- [x] 线段相交判定
- [x] 简单多边形面积入口
- [x] 三角形有向面积
- [x] 曼哈顿距离
- [x] 线段并集长度
- [x] Delaunay 三角剖分与 Voronoi 图
- [x] 最小覆盖圆
- [x] 凸包优化与 Li Chao Tree
- [x] 计算几何基础
- [x] 直线相交
- [x] 线段相交
- [x] 凸包
- [x] 点在多边形内
- [x] 多边形面积
- [x] 圆与直线相交
- [x] 两圆相交
- [x] 两圆公切线
- [x] 点在凸多边形内
- [x] Minkowski 和
- [x] 最近点对
- [x] 多边形边界格点数
- [x] Pick 定理
- [x] 简单多边形面积入口

### 博弈论
- [x] Sprague–Grundy 定理与 Nim
- [x] 图上的博弈

### 序列算法
- [x] 第 k 小元素
- [x] MEX
- [x] 最长递增子序列导航
- [x] 区间最值查询导航

### 调度算法
- [x] 单机任务调度（SPT / Smith 规则）
- [x] 双机流水车间调度（Johnson 规则）
- [x] 带截止时间的任务调度

### 线性代数
- [x] 矩阵的秩
- [x] Gauss–Jordan 消元求解线性方程组
- [x] 高斯消元计算行列式
- [x] LU 分解计算行列式

### 字符串
- [x] 前缀函数与 KMP
- [x] Z 函数
- [x] 字符串哈希
- [x] Rabin–Karp
- [x] Manacher
- [x] Aho–Corasick 自动机
- [x] 后缀数组
- [x] 后缀自动机
- [x] 表达式解析
- [x] Lyndon 分解
- [x] Main–Lorentz 重复串检测
- [x] Ukkonen 后缀树

- [x] 快速傅里叶变换（FFT）

- [x] Montgomery 模乘

### 数论与代数
- [x] 数论变换（NTT）
- [x] 枚举子掩码

### 数论与代数
- [x] 平衡三进制

### 数论与代数
- [x] 阶乘中质因子指数

### 数论与代数
- [x] 格雷码

### 数论与代数
- [x] Garner 算法

### 数论与代数
- [x] 高精度整数

### 数论与代数
- [x] 位运算技巧

### 数论与代数
- [x] 连分数

### 数论与代数
- [x] 模 2 的幂下的特殊快速幂

### 数论与代数
- [x] 多项式与形式幂级数

### 组合数学
- [x] 二项式系数
- [x] Catalan 数
- [x] 括号序列
- [x] 容斥原理
- [x] 隔板法
- [x] 生成 K-组合
- [x] Burnside 引理与 Pólya 计数
- [x] 标号图计数
- [x] 棋盘放置象

### 动态规划
- [x] 动态规划入门
- [x] 背包问题
- [x] 最长递增子序列（LIS）
- [x] 分治优化
- [x] Knuth 优化
- [x] 轮廓线 DP
- [x] 最大全零子矩阵

### 数论与代数
- [x] 快速幂（二进制幂）
- [x] 欧几里得算法
- [x] 扩展欧几里得算法
- [x] 埃拉托斯特尼筛法
- [x] 模逆元
- [x] 欧拉函数
- [x] 质因数分解
- [x] 素性测试
- [x] 约数个数与约数和
- [x] Fibonacci 数列
- [x] 线性丢番图方程
- [x] 线性同余方程
- [x] 中国剩余定理
- [x] 线性筛
- [x] 阶乘模质数

### 站点基础
- [x] GitBook 风格三栏阅读布局（左侧导航、正文、右侧目录）
- [x] 搜索高亮、面包屑、章节展开与前后篇导航
- [x] 中文首页、导航和 MkDocs 配置
- [x] GitHub Actions 文档构建工作流
- [x] 保留上游 CC BY-SA 4.0 许可证
- [x] 为上游所有算法文章和 4 个协作/站点辅助 Markdown 页面建立中文对应页
- [x] 覆盖上游图论、几何、数论及全部其他算法目录的原始 Markdown 路径
- [x] 迁移上游 src/ 下的 94 个上游 src/ 下的非 Markdown 图片、图标、样式与脚本资源，并保留原始相对路径
- [ ] 全站内部链接、图片和代码示例回归检查
- [ ] 构建通过并部署公开文档站点

## 本地构建

```bash
python -m pip install -r requirements.txt
mkdocs serve
```

## 参与项目

欢迎通过 [GitHub 仓库](https://github.com/Matryoshka373/cp-algorithms-zh) 提交勘误、术语建议和翻译改进。提交翻译时请注明对应的上游文章链接。


## 自动检查

GitHub Actions 会运行 `scripts/check_internal_links.py`，检查 Markdown 内部链接、图片和 HTML 资源引用是否指向仓库中存在的文件。


## GitHub Pages 发布

当前站点使用 MkDocs Material，构建输出目录为 `public/`。首次发布需要在仓库的 **Settings → Pages → Build and deployment → Source** 中选择 **GitHub Actions**，随后在 **Actions → Deploy documentation to GitHub Pages → Run workflow** 手动运行部署工作流。发布地址为：

https://matryoshka373.github.io/cp-algorithms-zh/
