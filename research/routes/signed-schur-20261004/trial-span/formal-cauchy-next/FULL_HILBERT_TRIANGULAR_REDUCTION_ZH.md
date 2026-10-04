# 实际 low 空间的全 r 降阶：固定 Hilbert 核 × 三角带算子 + 明确有限秩更新

2026-10-04。接同目录 `EXACT_GREEN_TRANSFER_AND_NONCANCELLATION_ZH.md`。这是针对实际 low 单项式空间的精确因式分解，不只是对任意初值的形式主符号观察。它尚未给新的正长度 prime 带共同因子；不能改动完整分母预算。

补充：本稿 §4 的“全部三角对角 unit”条件已在 `FULL_Q_RESIDUE_CORE_REDUCTION_ZH.md` 中解除。结合谱多项式的至多 r 个零节点，最新稿无需逆 R 或 H0，把完整真实 Q* 精确降为总阶≤9r+2 的 residue core；不声称新预算或全高-lift 压缩。

## 1. 固定核，不再有随 r 平移的 Cauchy 分母

沿用 N=2k、n=2N−r，sector epsilon=0,1，M=N−2epsilon。实际初值为

`f_h(Y)=Y^(M−2h)`。

前稿精确 bulk 算子为 Omega_r。定义

`Lambda_r=Y^r Omega_r`。                               (1)

则对每个实际初值有

`Lambda_r f_h = sum_(d=0)^r tau_d(h) f_(h−d)`。          (2)

这是一个带宽 r+1 的三角作用；右侧必要时把 f_j=Y^(M−2j) 延拓到负整数 j，仅作有限多项式记号。

证明：L_M 和 L_M^dagger 的每一项均使单项式次数改变 ±1。A_a 只含与 a 同 parity、且≤a 的 x 幂。minus 的 Y² A_(a−2) 则相对最低次数多四。故 (11) 中 ell+a+b=r 的每一项只能使次数改变 −r,−r+2,...,r。乘 Y^r 得 (2)。这一论证包括全部 lower terms，没有用最高阶替代整个算子。

而且有精确泛函身份

`T_n(f Omega_r g)=T_(n+r)(f Lambda_r g)
                 =T_(2N)(f Lambda_r g)`。              (3)

因此定义固定 Cauchy 核

`H_(h,j)=−1/[6(h+j+2epsilon)]`，                         (4)

就得到

`B_bulk(f_h,f_l)=sum_(d=0)^r H_(h,l−d) tau_d(l)`。        (5)

r 的全部复杂性都进入一个明确三角带算子；(4) 恰是已审 r0 的原 Hilbert/Cauchy 核（去掉 w_-）。这不是 shifted-Cauchy 项的另一份逐项列表。

## 2. 实际 low 方块的无条件精确因式分解

设

`h0=r+1`，epsilon=0；
`h0=max(0,r−1)`，epsilon=1；

`I={h0,...,k−epsilon}`，`J={h0−r,...,h0−1}`。

r=0 时 J 为空。令 T_(j,l)=tau_(l−j)(l)，在 0≤l−j≤r 时取此值，其余为0。由 (2)–(5)

`C_bulk = H_II T_II + H_IJ T_JI`。                     (6)

T_II 在递增 h 顺序下为上三角，带宽 r+1。第二项秩至多 r。

前稿的端点 jets 矩阵记 V_I，其 h 行为

`(f_h(1),f_h'(1),...,f_h^(r−1)(1))`；

端点系数矩阵记 E_r。真实裸边界 overlap 矩阵记 u_I，原顶部 Hankel 块记 R。则在 R 为 p-unit 的情形，实际 low Schur 方块精确为

`Ctilde = H_II T_II + A B`，                            (7)

其中可以完全明确取

`A = [ H_IJ | V_I | u_I ]`，

`B = [ T_JI
       E_r V_I^T/3
       −2 R^{-1} u_I^T ]`。                           (8)

此处 A 的列数

`m=r+r+floor(r/2)+1`。                                 (9)

允许其中列相关，(9) 只是无需额外假设的上界。r=0 时前两组为空，仍保留真实顶部一列。

### 2.1 H_II 始终为 p-unit

I 中节点互异，(4) 的 Cauchy determinant 为节点差乘积除以全部节点和。plus 的最小和为 2(r+1)>0，最大和≤2k；minus 的最小和≥2，最大和≤2k。所有非零节点差的绝对值<p，6 也是 p-unit。因此 H_II 可逆且其 determinant 为 p-unit。

外节点 J 也不会产生非法分母。plus 有 J=1,...,r；minus 在 r≥1 时有 J=−1,...,r−2，与 h≥r−1 配对的最小分母为 r≥1。r=0 时没有外节点。所有出现的分母仍≤2k。

故可以无条件对真实 low 行乘 H_II^{-1}，将 (7) 变为

`T_II + (H_II^{-1}A)B`。                              (10)

这是真实 p-unit 消元，未改变 nullity 或引入新分母费用。没有假设 T_II、H0 或最终 Ctilde 可逆。

## 3. 三角对角的一个闭式

设 b=M−2h。令 rising factorial 记作 (x)_a，并置

`kappa_0=w_-`，
`kappa_ell=(w_+−w_-)(−1)^(ell−1)`，ell≥1。

则 (2) 的对角精确为

`tau_0(h)=sum_(ell+a+c=r)
 kappa_ell * (b−2N)_a² * (−b)_c²
 /[a!c!(-2M)_a(-2M)_c]`。                             (11)

等价的单一系数式为

`tau_0(h)=[x^r] (w_-+w_+x)/(1+x)
     * _2F_1(b−2N,b−2N;−2M;x)
     * _2F_1(−b,−b;−2M;x)`。                          (12)

只截断到 x^r，故所有参数分母均为已证明的 p-unit，不是在负整数参数处调用一个未定义的无限超几何级数。

证明：要得到 Omega_r f_h 的最低次 Y^(b−r)，只能在所有 L_M、L_M^dagger 中取 lowering 部分，并在 A_a 中取最高 x^a 项。L_M 连降 c 次贡献 `(b)_(fall c)^2=(-b)_c²`。右侧已降 c 且乘 Y^(−ell) 后，L_M^dagger 连降 a 次贡献

`(b−c−ell−n−1)_(fall a)^2=(b−2N)_a²`，

这里恰用 n+r=2N。minus 额外项比最低次高四，不能贡献此对角。再用前稿 A_a 首系数就得到 (11)。

不能从 (11) 的有限表示断言 tau_0(h) 一定为 unit；其可能的消失必须精确分析，不能以形式主符号的 unit 替代。

## 4. 当实际三角对角为 unit 时，完整 Q 的精确小 presentation

这一节是有明确可检验前提的进一步高斯消元，不是共同因子下界。假设该 sector 的全部实际 tau_0(h) 都为 p-unit，则 T=T_II 可逆。保留原高块及全部耦合，记

`L=H_II^{-1} Kbar`，`U=H_II^{-1} A`，`V=B`。

原完整 Q 在消去实际 R 后，再作 §2.1 的 p-unit low 行变换，成为

`W=[ H0   0
      L   T+UV ]`。                                  (13)

它与下列较小 presentation 有**完全相同的 nullity**：

`S=[ H0                  0
     V T^{-1} L    I_m+V T^{-1} U ]`。                 (14)

特别 H0 奇异时，左下角 `V T^{-1} L` 必须保留，不能只看右下方 m×m 矩阵。

证明：先给 (13) border 一个 I_m，将 low 方块写成

`[ T    U
  −V   I_m ]`。

消掉 I_m 恢复 T+UV；反过来消掉 p-unit T，精确得到 (14)。两种操作都只增删已知 unit block，并使用 p-unit 高斯变换，所以 nullity 完全相等，不只是必要条件。

若某个 tau_0(h) 不是 unit，则不能调用 (14)。此时 (7)–(10) 仍是无条件、保真的实际 presentation，三角零点也已由 (11) 明确定位。若 R 奇异，回到原完整 Q，不能先作 §2 的顶部 Schur 投影。

## 5. 本结果没有给出的东西

- 未证明 (11) 在一个正长度 prime 带上产生线性多的零点
- 即使三角对角有零点，有限秩更新以及 H0/Kbar 也可能将它们补回；未忽略这种可能
- 未证明 (14) 有统一新亏秩；故不能额外扣减任何 joint denominator 预算
- r0 时 (7) 恢复已知的一阶 Cauchy Christoffel 更新及 terminal radical，这不算新的二次收益

下一数学对象现在已具体收敛为：实际单项式节点上的三角算子 (2)/(11)，以及 (8)/(14) 的完整有限秩反馈；不再需要对所有 shifted-Cauchy 分母独立求 rank。

## 6. 固定 proof checks

同一 `check_green_transfer.py` 增加固定 k3,r2、符号权重的检查：

- 全部七个真实内部初值的 Lambda_r 三角支撑
- 七个对角 tau_0 与 (11) 的精确比较
- 10 个 low-to-all 配对与固定核 (4)/(5) 加端点项的精确比较

与前稿的 21 条 strip、10 个实际 Schur、10 个 H0 身份合并，core3 约四秒全部通过。仍没有 prime 选择、rank 或 determinant 计算。
