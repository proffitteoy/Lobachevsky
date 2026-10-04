# 本轮最终增补：实际 x 辅助数保留，纯 q 候选已被精确求解

2026-10-03。主入口 README_RESEARCH_PASS_ZH.md 及其25项快照保持不变；此增补记录随后完成的固定尺寸结果。

## 可继续用于原猜想的已证输入

对 N=6p²、s=3p²+1，one-witness moving sieve 保留原 period 测试，并构造实际 x-Hankel

Δ_N^x=det([x^{i+j}]H_N^one)_{0≤i,j≤3p²}。

已独审证明：

- 全部 𝔭|p 的 valuation 为−4s，故严格非零
- (Bp⁴)^sΔ_N^x∈O_K\{0}，完整清分母的 log norm 为2NlogN+O_B(N)
- 这个整数没有未计的Γ/Δ、新分子素数、共轭分母或窗口外修复系数
- 原关系下，H_N^one 在指定 target 的真实有限覆盖上全阶全纯；全部embedding的固定 q-disk 范数统一

实际尚缺的是 period-dependent 的全局解析估计。原 x 单值 cut 的标准容量3/2只给正二次上界，不能直接获胜；局部 Blaschke 模型也不构成所需的合法全局 lift。

## 纯 q 支线现在有完整精确答案

固定块论文及两条独立核验在 fixed-block/。

对未乘 F 的 q-Hankel，归一化 α_p=p^{4s}Δ_N^q 有严格恒等式

α_p=δ_p^{p−8}detQ_p，δ_p=detH_p，

H_p为7×7，Q_p为8×8。固定p mod24后，全部条目是p、κ的固定有理系数多项式，deg_pδ≤21、deg_pdetQ≤216。p5/7通过多项式整除解释；p≥11没有分母。

而且对任意固定非零实代数κ，

log|α_p|=21p logp+p logC(κ)+Oκ(logp)，

C(κ)=κ⁴[(κ³+5)²+2][(κ⁴−7)²+32]/6912>0。

这个增长无条件成立，未使用原 period 关系。因此这个特定纯q辅助数不能再被估成趋零。固定尺寸公式保留了全部边框、index0修正和determinant因子，不是从残缺period行得出的压缩。

该结论不适用于 Δ_N^x：乘 F 和非有理 q(x) 会破坏这里的有理低秩分解。它指明后续必须真正保留 F、x 或另一个对 period continuation 敏感的对象，不能只优化已经显式解完的纯q模型。

## 检验与独审

主包7个小checker已全部重跑PASS。fixed-block的新增有限域检查逐格核边框、7阶核、adjugate收缩与76/148阶原det；另核p11小核和两例p-adic单位。大阶扫描未使用。

- 算术、Fricke、one-witness完整分母与7p+8阶压缩：公开核验状态索引
- 局部分歧/能量/有限jet、Hankel contour、整数坐标：公开核验状态索引
- 最终固定块及全素数增长：fixed-block/公开核验状态索引

原 Milnor/N12 独立性猜想仍未证明。本轮已从移动前缀高度走到具体非零辅助数，并将一条纯q候选彻底计算清楚；下一实际问题是对已明确的 x-Hankel 支付全局解析成本。
