# 2026-10-04：原周期 Schur 辅助数、全素数格与共同因子

本目录收录已证明并交叉核验的科学源稿、精确检查程序和既有检查结果。原 Milnor 猜想、一般分母情形及 N12 线性无关性均未证明。有限检查用于恒等式回归，不能替代全阶证明。

## 进展与依赖索引

1. `foundations/`：原 half-step parity 合法性、实际数域算术与齐次 Jacobi 试探；证明条件 Schur 衰减常数 8 log 2 + 2π。实际完整分母需要后续格论输入
2. `MONOMIAL_SIGNED_KERNEL_ZH.md`：用 1/Q 与 t^h/Q 实现正负周期，保留原关系与全部嵌入，给真正非对称 bordered determinant。依赖上一项；尚无成功费用常数
3. `SIGNED_SOURCE_SCHUR_FAMILY_ZH.md`、`BETA_SIGNED_SOURCE_REFINEMENT_ZH.md`：两种合法前驱源构造。它们与最简族是不同辅助数，费用不能相加
4. `boundary-denominator/`：实际顶部逐行清分母定理和保留完整 Schur 的局部证书。精确固定例仅校验矩阵接口
5. `quadratic-cancellation/`：真实投影格共同因子、全部源共同边界像的 Fitting 理想、半周期两 chirality 剩余及 edge 降阶。新分子素数仍在实际小 presentation 中
6. `norm-bound/`：两实嵌入共轭 Christoffel 行列式的负二次 Arch 项及完整整化上界。负 Arch 项不意味着有限处分母免费消失
7. `stripe-reference/`：新的稀疏 stripe 辅助数、饱和像格、全素数 monic 二次商和完整小 border。保留同一顶部和共同输入；核格高度和联合理想仍须真实估计
8. 后续 `stripe-joint-next/`、`stripe-band-recursion/`、`stripe-terminal-height/`、`trial-span/` 分阶段补充到本目录；各稿的素数类、单位假设和适用族必须逐项保留，不将局部层抵扣当全局正预算

## 重现说明

Python 3.11+，SymPy 1.13+，mpmath 1.3+。每个检查文件注明自己的固定验证范围；本次发布复用已经完成的精确输出，不重新扫描参数。`foundations/actual-parity/cyclotomic_core.py` 是检查依赖的实分圆数域算术源，原始仓库接口的自包含副本。

`STAGE1_MANIFEST.json` 给出本阶段公开源文件哈希。数学正文之外的讨论、运行指令、未审探索、缓存及大规模扫描数据没有纳入。
