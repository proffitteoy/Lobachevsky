# Cyclotomic-ideal rank-one auxiliary：独立复核

2026-10-01。结论：通过。作者已加入相对 covolume 的显式定义；核对删除这一句后逐字恢复初始 source hash，确认无其他修改。

被审文件：`BROWN_CYCLOTOMIC_IDEAL_RANK_ONE_AUXILIARY_ZH.md`。最终冻结 SHA256：`2989dc6284a14adb624e675bacd322afda00a969393abfa266d754fcfc1d46f1`。

初始 SHA256：`8eabe77cd5ca1d50325009994c15492b122911e6bcfaabdfb7e141e75e6cd18b`。

## 1. 原 period 与所有乘积

quadratic kernel 展开为 Σ_(n≥0) sin((n+1)θ)y^n/sinθ。乘 −log y 后各项绝对积分之和有限，故逐项积分给 Cl₂(θ)/sinθ，恰是原 normalized triangle integral I(α)。与原 Stieltjes 表示也一致，无额外因子 2。加权仍是原 wθ=qθνθ，未把 ν 删除或改变 rational direction。

每对 primitive conjugate roots 组成一个不同的二次因子，其乘积正是 Φ_M。各角二次因子互素；在任一该因子的根取值可看出非零 wθ 不会被别项消去，所以 Q_q≠0。Q 的系数在同一实域 K 中，固定分母可一次清除。任一实嵌入保持 Q 非零，Φ 则不变且在 [0,1] 上正。

J 为 M 的倍数给 Φ|(y^(2J)−1)。任意 f=y^J(c+Φp)、g=y^J(c′+Φp′) 都有 fg−cc′ 被 Φ 整除。因此整个双线性空间的原 period coefficient 是 cc′，而不只是列出的对角项。由 ∫₀¹(−log y)y^n dy=(n+1)^−2，正文 (3) 全部是真实代数余项。corner、交叉项与 C 的指数全部核对正确。

## 2. 增长空间的 signed localization

对每个 σ，取 εσ 使 εσQσ 在靠近 1 的区间内为正。非正部分包含于 [0,a]，可选 a<b<c<1 使密度在 [b,c] 有固定正下界。端点 1 的固定阶零点不影响这个紧子区间。

令 P 是次数至多 N=D+d₀−1 的任意实多项式，系数向量为 u。固定区间 [b,c] 的平移缩放 Legendre 基给 ∫_b^c P²≥exp(−CN)||u||²；其依据是这些正交多项式的单项式系数仅指数增长。另一方面 [0,1] 上 |P|²≤(N+1)||u||²，负测度的 total variation 有限。因而正贡献至少常数 b^(2J)exp(−CN)||u||²，负贡献至多常数 a^(2J)(N+1)||u||²。

固定 κ 足够大即使后二者之比指数趋零。这证明的是整个次数增长空间的定号性，故当然覆盖实际受约束空间 c+Φp；没有将固定维度论证误用于增长维度。有限多个 σ 可统一选择 κ_*。这些基的线性独立性由 Φ 非常数直接保证，故所有 Gσ 及 Cσ 非奇异。

## 3. 真正非零且指数小的 Schur error

对 εσGσ 作标准配方，固定首坐标为 1 的二次型最小值正是 εσ(σ(s)+Ξσ)。即使原 measure 在远处有负号，有限维 Gram 的正定性已足够，不能要求 measure 全局为正。变号 p→−p 不改变最小值，故正文 (4) 的符号正确。

Φ 的全部根在 [0,1] 外，所以首次相交的 Bernstein ellipse 参数 ρ_*>1。对任意固定 1<ρ<ρ_*，1/Φ 在一个更大闭 ellipse 上解析；Chebyshev 截断到 D−1 阶给统一 O(ρ^−D) 误差。乘固定 Φ 后仍如此。将该实际试验多项式代入最小值，并以 total variation 控制，给 0<|Eσ|≤Cσρ^−2D；y^(2J)≤1 不增加成本。

若 designated 原关系 Ξ_q=0，则 s=E_id≠0、det A=det C·s≠0。其他 σ(s)=Eσ−Ξσ 用真实积分 Ξσ 表示；没有将未知实关系作代数共轭。所有这些值有界，故一个关系嵌入已足以给 |Norm(s)|≤Cρ^−2D。其他零嵌入可以加强但未被预设。

## 4. Dedekind 有限模与精确取消

式(8)采用相对 covolume：covol(O_K^(D+1))=1。若改用未归一化 Minkowski Euclidean covolume，右侧必须乘基准 O_K^(D+1) 的 covolume；这不应混入声称精确的恒等式。

设 O=O_K。A 可逆，AΓ 是 O^(D+1) 中映射

y↦s^−1(y₀−zᵗy′) mod O

的 kernel。其像准确为 (O+s^−1O+Σs^−1z_iO)/O，而不是仅由一个主理想给出的猜测。记该 fractional ideal 为 M=s^−1𝔍；因 M⊃O，商有限，阶数为 Norm(M)^−1。这可逐 DVR 验证，再按所有 prime ideals 相乘，不需要 O 为 PID。

A 对相对 covolume 的乘子是 |Norm(det A)|，故

|Norm(det A)|covol(Γ)=[O^(D+1):AΓ]
=Norm(M)^−1=|Norm(s)|/Norm(𝔍)。

这个值是正整数。式(9) 完整保留 C 的逆所引入的 cofactor 分母，包括原 moment entry 分母之外的素理想。det C 的显式 D² determinant 因子确实从最终恒等式消失，但它的算术影响可以留在 𝔍 中，不能据此声称获得 D² 免费优势。

若要利用误差上界制造矛盾，必须有足够严格的线性理想费用界，例如某个固定 δ>0 下 −logNorm(𝔍)≤(2logρ−δ)D+O(1)。正文并未证明此界。本身份自身反而说明：在假定 relation 成立时，理想费用必须补足实际 Norm(s) 的小量。

## 5. 一手 determinant 公式与适用条件

已实际阅读 Krattenthaler《Advanced Determinant Calculus》PDF 第29页 Eq.(3.9)：
https://arxiv.org/pdf/math/9902004

其 squared-Cauchy determinant 等于 Cauchy determinant 乘 permanent。取 X_i=2J+i+1、Y_j=−j（0≤i,j<D），所有差非零，正好得到 (11)。permanent 为正并不意味着它在算术上是 unit。

已实际阅读 Krattenthaler《Hankel determinants of linear combinations of moments of orthogonal polynomials, II》Theorem 1 的假设与公式：
https://doi.org/10.1007/s11139-021-00514-8

基准测度 y^(2J)(−log y)dy 在 (0,1) 正，所有阶矩有限且所有 orthogonal norms 非零。对每个 D、J 分别应用该定理，取其变量 x_a=−β_a 并转置小 determinant，分母成为 ∏_(i<j)(β_j−β_i)。故正文 (12) 的 (−1)^(Dd)、w_d^D 和次数 D,…,D+d−1 均正确。重根时取带相应阶乘归一化的标准 confluent limit；公式并不要求变换后 measure 本身为正。d 固定而 J 随 D 变化不破坏逐次恒等式。

这两个文献公式均未给出 Smith 指数或共同 cofactor ideal 的高度；正文没有将它们误当作这种定理。

## 6. 完整分母范围与独立检查

v、C 的所有 moment 分母确在 [2J+1,2J+2D+O_M(1)]。corner 的 quotient 可含从低次数开始的长 prefix，但其分母只需对一个坐标额外清除；固定 κ 时这额外费用为 O(D)，不贡献 D² 主项。这个局部结构事实不控制求逆后的 𝔍。

独立脚本 独立精确核算（辅助脚本指纹见本轮来源记录；正文全参数证明自足），SHA256：`13a58f7c19c56396443aa5c4affc70923af4f44fac5bf20682c37f254f98953c`。

检查了 24 个实际 M=3,4,6、J=M 或 2M、D=1,…,4 的全乘积 reduction、精确 det A=det C·s、inverse-row 有限模 index 与 fractional ideal 恒等式；另作 24 个 squared-Cauchy / Christoffel 精确检查，含不同根和重根。Schur error 的高精度正性只作实现核对，不替代上述全维度定号证明。这些有理域例子也不替代已给出的任意 Dedekind 域证明。

认证结论：新的 rank-one 空间及其实际非零指数小误差成立，精确全算术恒等式成立；真正未完成的仍是 cofactor ideal 的完整线性费用。没有证明新的 period 不等式胜出，没有转移旧 D² 维空间预算，也没有遗漏新 prime 的成本。
