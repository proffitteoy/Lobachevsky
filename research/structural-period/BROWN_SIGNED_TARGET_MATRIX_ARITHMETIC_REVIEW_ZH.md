# SIGNED_TARGET_MATRIX §§5–6 的独立算术审读

2026-10-01。审读源 SHA256：`03967c3f869f0788b84b5681982bb4b817d8f7dcb90db51720d7bb62953646ac`。
本审范围严格为 §§5–6，使用 §§2、4 所宣称的同目标分解和实际非退化作为输入；前面几何与高极点评价由另一审者独审。

**结论：§§5–6 通过，无需数学修改。**

1. B 是整数矩阵，故定义 Λ 时 Bc∈O_K^N 的条件自动满足。一个清 A 分母的整数 d 保证 dO_K^N⊂Λ，故 Λ 满格、有限指数；不要求它在 O_K 上自由。
2. 固定整数基后，C=dA 的乘法矩阵 ρ(C) 是 rN×rN 整数矩阵。Λ 是其模 d 的核，每个 Smith 对角 s_i 的像大小为 d/gcd(d,s_i)，零项按正文约定为1。因此 (Index) 精确；不依赖 d 或所选整数基。
3. 反设仅在指定嵌入令 Ξ_q=0，才得到 G_q=A。前置非退化迫 detA≠0，随后 AΛ⊂O_K^N 满格。实 Minkowski 空间 determinant 为 Norm_(K/Q)detA，covolume比立即给

[O_K^N:AΛ]=I_D·|Norm detA|∈Z_(≥1)。

O_K 的 discriminant 在同一格比中消去。没有从 detG 非零直接推出原关系不成立。
4. (Conjugates) 是代数余项的各嵌入身份：σ(A)=G_(q,σ)−BΞ_(q,σ)。Ξ_(q,σ) 只按运输后的几何数据定义，不由未知实数关系共轭而来；原反设没有被非法复制。
5. signed Andréief 需用 total variation ||μ_q||，正文正如此使用；1/N! 与 Vandermonde 的平方均正确。模块中已有整数 Legendre basis 与 V^J，其高度/shift 成本被保留在同一个 t_(M_D) 中。
6. 其它嵌入使用完整 correction matrix 的 Hadamard 或更强矩阵界是合法的。不可只相加两个 determinants 的绝对值；那会漏 mixed minors。源稿没有犯此误用。
7. 最后一条乘积严格小于1是原关系反证的正确充分目标，但目前尚未证明。没有将该 exact lattice 当最小 determinant-only ideal，也没有与 primitive W^nS_n 的旧预算混用。

更完整的独立数域准则、signed边界与 mixed-minor公式见 `BROWN_NUMBER_FIELD_CRITERION_ZH.md`（已审研究报告）。本审结论不依赖 Brown Lemma7.8 的简写 determinant criterion。

## 修订版：最终单项式 module 与重新定义的格

已完整读回新源 `54af98303814d7bd02ef2b8e2c1c77f42a8e34ad3036c786b8c6505db9492a76`。本算术审定延至其 §§5–6：最终 basis 已改成 f_(i,j)=V^J R^iV^j，Legendre basis 仅用于实非退化证明；G、B、A 同时作相同 congruence，随后以最终 A 重新定义 Λ。旧版第5项关于“模块中已有 Legendre basis”的对象说明因此由本段更新；没有将非幺模的 determinant 因子免费删去。

(Index)、covolume 等式与 (Conjugates) 的数学不变，并且仍是最终同一矩阵。新 §6 只使用各有限 module 的 Andréief 界，明确 J(D) 改变时 module 通常不嵌套，不直接套 Brown 的递增 filtration 极限，这个范围正确。

另独立核准新增的小代数公式：实对称定号 G 与非零对称 B 使 det(A+TB) 的次数恰 rankB；CT_z((1+z)²/z)^j=binom(2j,j)、CT_t(1+t)^(Lj+i)t^(−2j)=binom(Lj+i,2j)，故 β 的两变量 CT 式正确；径向改基后的 binomial 式由连续差分 Δ^k binom(N+i,m)|_(i=0)=binom(N,m−k) 得到（下标为负时 binomial 取0）。这些只确认目标变量与后续 rank 接口，不建立全N rank 或 norm 阈值。

修订后的 §§5–6 通过，无需修改。

## 最终状态版读回

最终正文 SHA256：`e7fc38f855c6835a1454e94dcd341d374a962337b8832095496565110454cd2f`。精确恢复首段审定状态/双审链接，并去掉新增的越界 binomial 取0约定后，hash 恰回到已审修订版 `54af98303814d7bd02ef2b8e2c1c77f42a8e34ad3036c786b8c6505db9492a76`。该约定正是前述差分公式的标准约定；其它数学逐字不变。最终算术读回通过，本审稿冻结。
