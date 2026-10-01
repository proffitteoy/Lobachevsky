# 全多角 tensor / trace Ext 与真实 rate 独立审读

2026-10-01。初审源 PRIMITIVE_MULTIANGLE_TENSOR_EXT_ZH.md，SHA256 135df928e7e6675285bec5623237699a54bd1fc1cbe2c1709d1710f9cdedc23d；修订源 26ba1f7afcbff14f64858056da767cbd21c3389ff681a784fb0ea9df8ba47752 已读回，前置 projective 审定状态和一般复权的解析存在性限定均已落实。仅状态和审稿链接终修的源 3eaea33d2016133450c2aec226eb9bb203938640dc141c14d08a3f8d201aea3a 已读回核准。本文主论证通过。

## 1. 联合群及同时求值

任意两个同 rank factors 的非全 Lie subdirect product 必为标准或 dual graph。全共同群正规化该连通 derived image，scalar centralizer 因而给定义在全群上的代数 character，确对应 C(n) rank-one twist。已审 projective 分离排除这两类 graph；circle 与 ordinary 的不同 rank 或 M8 专门排除同样适用。

对有限多个简单 Lie factors，逐次 Goursat 只可能把新增 factor 与先前某一个 simple quotient 识别，故 pairwise 排除足以得全 derived 直积。各 ordinary⊗circle-dual 是互不同构的简单模，直和为 multiplicity-free semisimple。实际求值在各分量非零，因而直和 kernel 为零；这里没有误用“各自忠实即联合忠实”。

## 2. 任意固定方向的 extension

完整 cocycle 按角分量分解。任一 rational section 都将给每个活跃分量一个单角 section，违背同一 C(n) integer-pole 非分裂。增广实际 kernel 若非零又会向平凡 quotient 同构，故不能存在。cocycle 在每个分量非零，cyclic 闭包因此含全部简单分量并覆盖 quotient，维数 1+|supp w|RN 正确。

这些是全序列的结论，不是原 n=0 数值 period 的线性独立性。

## 3. 全部候选群的非消失

所有相邻实根区间的 ordinary moment 矩阵，其 determinant 是有序互不相交区间上的严格正 Vandermonde 积分，故对每个 n 非零。与完整 circle Cramer basis 作 Kronecker product，得到每个 n 上的 RN 维 basis。

physical lobes 只是该 basis 索引的子集。按一个候选 λ 选取 distinct (B,i) pairs，其固定权 ℓ_i 均非零，故 forcing 不会点态变成零向量。简单性把实际求值提升为忠实，η 非零遂排除 ΔJ_λ 恒零。多角群再由互不同构简单直和排除跨角全阶抵消。

因此已审 signed-saddle 解析渐近的每个候选端点确留下有限阶首项，真实最大指数等于正文显示的最大值。即使允许任意固定复常数权，有限线性组合的 convergent Puiseux germ 也足以给有限首阶的存在性；不应为此声称具备对任意复权的代数可计算 jet 检验。

## 4. 固定阶过滤与指数

每个完整群的实际 cyclic extension 有平凡 quotient，所以精确消去必迫 L(1)=0。进一步保指数的证明使用旧完整模型，不误用偶模型可能为整数的端点指数：乘回 determinant、作有理 Ore gauge、清 n 分母后，有限 shift 对应紧支撑 density 上的 polynomial differential operator。

原正端点的半整数指数在整数阶微分后仍非整数，不产生未计的 δ_E 接触项。若全部该端点 jets 消失，解析性迫内部密度消失，只余0支撑，故 tail 精确为零，与 L(1)≠0 冲突。于是保持 period 通道的固定阶算子不能仅以“非精确”的方式改善真实指数。

结论严格针对全部2幂导子 M≥8 的这一个原 primitive family。它不排增长阶算子、不同权构造、Brown 扩大族或新的角适配族，不给 finite-place 改善，也不证明主猜想。
