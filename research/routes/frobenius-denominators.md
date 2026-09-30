# 原始母函数的 Frobenius 分母剖面

角色：独立的算术 holonomy 输入与方法障碍，不参与当前 [MAIN](../../proof/MAIN.md) 的 Rodrigues 依赖链。**主猜想和原 BLOCKER 均未完成。**

[完整有理方向证明](../../experiments/results/2026-09-30-frobenius-denominators/REPORT_ZH.md)处理同一个原始母函数

\[
F_q(z)=\sum_{n\ge1}\frac{U_q(n)}{n^2}z^n.
\]

对任意固定非零有理方向 q，首次非零位置 k₀=min{n:U_q(n)≠0} 必为 M 的真因子。在固定有限素数集外，前 X 项的真实共同分母理想在每个 𝔭|p 处的指数恰为 2⌊log_p(X/k₀)⌋。因此其对数范数为 (2r/k₀)X+o(X)，标量公分母为 (2/k₀)X+o(X)。全部部分和具有逐 X 相同的共同分母。

固定有理函数 gauge、常系数有限移位/差分不能降低这一移动素数主项；有限坏素数可能额外带来指数成本，所以一般只断言下界。CDT 允许亚纯延拓，故仅令 F_q/(1−z) 的人为极点在关系假设下变成可去奇点，不产生所需的额外解析增益。单纯乘一个代数分支因子也不能由有限阶零点消去分支。

[代数行基证明](../../experiments/results/2026-09-30-frobenius-denominators/ALGEBRAIC_GAUGE_ZH.md)允许 q∈K^r，定义 k_g 为 U_{g⁻¹q} 的首次非零位置。第 e 层必须用 k_{σ_p^e}。真实标量共同分母斜率为

\[
\gamma(q)=\frac2r\sum_{g\in\operatorname{Gal}(K/\mathbb Q)}\frac1{k_g}.
\]

任意 K-常数行基的总斜率至少为 2H_r。M=10 的一对共轭行达到总斜率3，说明可合法重新分配行成本，但不能把指定嵌入中的消项免费搬到所有素数。γ 的平均主项也不能直接替代 CDT25 Theorem 2.1 所需的统一 LCM 分母类型。

下一项输入应是完整微分空间的逐 Frobenius 类分母矩阵、适用的 holonomy 版本及关系依赖的解析域；仅有行成本优化仍不能完成点值无关性。本页所有共同分母结论均不等同于单个完整 Rodrigues 加权和 b_m(q) 的分母估计。

精确检查：有理方向49例、341420项好素数指数；代数方向8例、30682项好素数指数。脚本和 JSON 结果同在[成果目录](../../experiments/results/2026-09-30-frobenius-denominators/)。它们检查实现，无限阶结论由报告证明承担。
