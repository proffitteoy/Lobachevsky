# parity 真实分母研究：连续内部、固定向量权与精确共同理想

2026-10-03。本目录是旧解析包之后的新研究，旧包未修改。

## 已严格完成

1. **真正包含新分子素数的二次上界**：保留原周期/边界，把内部扩成连续指数。固定次数 W(xy) 经 Hilbert 左归一化后仅 O(n) 条末列非整；每列只需一个中央二项式级分母。完整辅助数精确写成 b=Z/(a^sU)，所以全部分裂素理想、新 Δ 素数及共同理想约消都在同一账本中，log norm denominator=O(k²)
2. **关系系数移至边界**：固定正矩阵密度的 star 提升，使内部 D 和 U 不依赖 q。q 的高度只付在 O(k) 维边界，旧 Jacobi 解析常数 8log2+2π 完整保留
3. **统一分母的精确理想**：Newton 有限差分给所有非零整数 q 的最小共同分母理想，而非只给方便的 scalar LCM
4. **必要范围纠正**：该统一理想也必须清 q=0。此时辅助数在全部嵌入无条件为正且具有 Jacobi 小值，所以统一分母下限已至少是 r(8log2+2π)k²。故“统一覆盖所有 q 后压到单嵌入门槛”的方案不能成功；指定非零 q 的额外共同因子仍未排除

## 尚未完成

原冻结 parity 商的目标分母上界仍未证明。新连续内部商的显式二次常数仍远高于所需门槛。没有据此解决 Milnor 或 N12，没有把有限检查当作渐近证明。

## 阅读顺序

- ACTUAL_CONTINUOUS_SCHUR_DENOMINATOR_ZH.md：完整辅助数、原周期与解析接口、逐阶真实分母式
- Q_FREE_VECTOR_DENSITY_LIFT_ZH.md：q-free 内部构造及统一预算的 q=0 基准
- CONTINUOUS_HILBERT_SMALL_COLUMN_CERTIFICATE_ZH.md：单列 Legendre 整性、矩阵权推广及精确对数权均值
- NEWTON_UNIVERSAL_DENOMINATOR_CONTENT_ZH.md：最优统一理想、N12 共轭及整数 clearer
- BORDER_DETERMINANT_IDEAL_CANCELLATION_ZH.md：适用于原 parity 商的充分 Fitting 理想约消；没有补齐其渐近主常数

## 精确检查与独立审读

三个 checker 只核小型证明接口：Hilbert 末列、一次19维向量块恒等式、一次 N12 k1 的9维符号多项式与28项Newton内容。检查均通过；未做 q 方向扫描或高阶巨矩阵。

交叉核验覆盖完整矩阵归一化及全部素数账本。PNT 的总渐近误差已正确保留 o(k²)，未误写为 O(klogk)。


