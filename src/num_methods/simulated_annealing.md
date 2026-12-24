---
tags:
  - Translated
---

# 模拟退火（Simulated Annealing）

模拟退火是一种随机化全局优化启发式算法。它借鉴物理退火过程：在高温阶段允许较大概率接受较差状态，随着温度降低，逐渐转向局部改进。

它适合目标函数复杂、搜索空间巨大、难以直接求最优解的问题，但通常不能保证得到全局最优解。

## 状态与邻域

定义候选解 \(s\)，目标函数为 \(E(s)\)，假设目标是最小化 \(E\)。

每一步随机生成邻近状态 \(s'\)：
- 若 \(E(s')\le E(s)\)，直接接受新状态；
- 若 \(E(s')>E(s)\)，仍以一定概率接受。

记 \(\Delta=E(s')-E(s)\)。接受较差状态的概率为：

\[
\boxed{P=\exp\left(-\frac{\Delta}{T}\right)}
\]

其中 \(T\) 是当前温度。温度越高，越容易接受较差解；温度越低，算法越倾向于局部贪心改进。

## 基本流程

1. 选择初始解和初始温度 \(T_0\)；
2. 随机生成邻近状态；
3. 根据目标函数差值和当前温度决定是否接受；
4. 按冷却计划降低温度；
5. 达到终止温度或迭代次数上限时结束；
6. 记录整个过程中见过的最优解，而不只是最终状态。

## 伪代码

~~~cpp
State simulated_annealing(State current) {
    State best = current;

    for (double T = T0; T > Tmin; T *= cooling) {
        for (int iter = 0; iter < steps_per_temperature; ++iter) {
            State next = random_neighbor(current);
            double delta = energy(next) - energy(current);

            if (delta <= 0 ||
                random_real(0.0, 1.0) < exp(-delta / T)) {
                current = next;
            }

            if (energy(current) < energy(best))
                best = current;
        }
    }
    return best;
}
~~~

其中 random_neighbor、energy 和随机数生成器由具体问题实现。若目标是最大化，需要相应调整差值符号或将目标函数取负。

## 参数选择

常见冷却计划是几何冷却：

\[
T_{k+1}=\alpha T_k,\qquad 0<\alpha<1
\]

\(\alpha\) 越接近 \(1\)，降温越慢，搜索时间越长。初始温度过低容易陷入局部最优，过高则搜索接近随机游走。

## 复杂度与局限

若每个温度执行 \(S\) 次尝试，共进行 \(K\) 个温度阶段，则总时间复杂度为 \(O(KS)\) 次邻域评估。

模拟退火是一种启发式方法，结果具有随机性。多次独立运行、保存全局最优状态以及设计合理的邻域，通常比只运行一次更可靠。
