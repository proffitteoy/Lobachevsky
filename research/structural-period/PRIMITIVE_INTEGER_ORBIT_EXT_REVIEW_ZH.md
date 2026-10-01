# INTEGER_ORBIT_EXT 独立审读

2026-10-01。审读对象：`PRIMITIVE_INTEGER_ORBIT_EXT_ZH.md`，SHA256
`1858e3b4c5f13d35172b8e3768fb552e31d327e71ee318c6af486bacaabe2b72`。
本审读不改源稿或仓库。结论：源稿 §§0–5 在明确范围内通过；证明的是指定完整形式状态的 rational extension 非分裂。没有证明任意实际周期 quotient 上的扩张非分裂。

## 1. 同对象、状态方向与前置结果

逐式对照已审 `PRIMITIVE_RESONANT_INITIAL_TRANSPORT_ZH.md` §§1–3、`PRIMITIVE_ORDINARY_MODULE_ZH.md` §§3–5，以及同一 inverse increment 公式；前置现为已审 PRIMITIVE_POLYNOMIAL_CHORD_INCREMENT_ZH.md，修订读回见末尾。

普通弦 period 行满足 E(n+1)=E(n)C_a(n)，其转置列满足 E(n+1)^T=C_a(n)^T E(n)^T。实际圈系数列满足 s(n+1)=B(n)s(n)。以 F=E^T⊗s 排列 tensor 坐标，确有

F(n+1)=[C_a(n)^T⊗B(n)]F(n)。

逆增量已经把 B 吸入振幅 a_P，故 η 是对 P 的系数行，不应再在 η 上多乘一次 B。若 J(n+1)−J(n)=η(n)F(n)，则减去 u(n)F(n) 后恒定的充要条件正是

u(n+1)Q(n)−u(n)=η(n)。

这里没有把裸转置误当作原模同构，也没有倒置 extension 的求值方向。

## 2. 振幅其实直接是多项式；整数 pole 账本成立

设 R=2r、d=R+1、s=R。径向项中每个 P 的单项 X^(2k) 满足 k≤r，因此

q^(r+j−1) X^(2k)=(2x)^(2k)q^(r+j−1−k)

是多项式。CRT 商 𝒬_n(P) 为奇多项式，degree≤2d−1；f𝒬 为奇多项式，degree≤3R+1。于是

q^((3R+1)/2) f(2x/√q)𝒬_n(P)(2x/√q)

也是多项式，degree≤3R+1。再用

vq′/(1−q)=q′/[2(1−c)(1−v)]，

分子在 v=1 因 f(2c)=0 而整除 1−v，得 a_P∈K(n)[v]，degree≤3d−2。这个核验甚至不需要 degree-saving 假设；它只用于确认本稿已限制的同一对象。源稿经过 q-pole 消元的论证没有造成错误，但在 s=R 的本稿范围内该步骤可以省去。

振幅参数分母只有 2n+1、2n+2 与 dn+r+j（1≤j≤d）。整数轨道上前两者仅 −1 是 pole；后一族仅 j=d−r=(d+1)/2 在 n=−1 为零。

普通降度 T_n^g(v^k) 的首项为 lc(g)[d(2n+1)+k]v^(d+k−1)。为降至 degree<d−1，最多需要 0≤k≤2d−1；这些首项分母的唯一整数零点是 n=−1、k=d。因此 η 的整数 poles 仅可能在 −1，不要求其 simple。

## 3. Q 的整轨道局部格

前置普通弦 CRT 给 C_a^−1 至多在 −1/2、−1 有 simple poles。其 Dixon determinant 在 −1 恰有零阶 d−1，即 ordinary rank；故 C_a(n)=(n+1)U_a(n)，U_a 在 −1 regular 且可逆。其余整数点的 C_a 与 C_a^−1 皆 regular。

圈 B 由精确 CRT 得在 −1 至多 simple pole，其余整数点 regular。物理偶 determinant

const·[(2n+1)(2n+2)]^(r+1)/[(n+1)∏_(j=1)^d(dn+r+j)]

的零/pole，在整数中也只有 −1，故 B 在其它整数点可逆。因此 Q=C_a^T⊗B 在所有整数点 holomorphic，且除 −1 外可逆。

这使用的是完整矩阵的局部格：在 −1 处仅断言 holomorphic，未把 determinant 的净阶误作 residue rank，也未宣称 Q 在该点为单位。

## 4. −1 principal part 在真正 ordinary de Rham 商中非零

以 ε=n+1。𝒬_n(P) 的 ε^−1 系数为 Q₁(P)/2，Q₁=AfZ_P。径向族只有 j₀=(d+1)/2 贡献。将 a_P 的 ε^−1 系数除 H，逐因子复算得到源稿 (3.1)：

ω_P=[−P(X)/(2d qW(X))−T_Z(v)(2v−1)/(2(1−v))]dv，
T_Z=q^((R−1)/2)Z_P(2x/√q)。

在 v=0，有 qW=4σ²v² f(X)²，且 X=2+O(v²)。故第一项虽允许二重 pole，其展开没有 v^−1；第二项 regular。于是 Res₀ω_P=0。

在无穷处，deg g=d 等价于此弦方向不是 f 的零线，因而 W(X(∞))≠0。第一项 O(v^−2)。第二项由 (2v−1)/(1−v)=−2+1/(1−v) 得

Res_∞ω_P=−T_Z(1)/2=−Z_P(2c)/2。

取 α=2c 与 P=X²−α²（合法偶列组合，degree≤R），CRT 条件给

Z_P(α)=2α/[A(α)f′(α)]²≠0。

这里 α≠0 由 M≠4，A(α)与 f′(α)非零由内点单根性。

关键的商判定也成立，且确实允许 primitive 的二重 pole。若 ordinary 余式 regular，则 a_P−regular polynomial=∇_nR。令 R 最高 ε-pole 为 k≥2；最高项解 ∇_(−1)R_(−k)=0，故 R_(−k)=cH。若 k≥3，则次项强迫某个 rational 导数等于 −cH′/H；在 g 的任一简单根处比较 residue 得 2c=0，矛盾。因此至多 k=2。

比较 ε^−1 后必有

ω_P=d(R_(−1)/H)+c·dlog H。

因 0 是 g 的简单根，Res₀ω_P=0 迫 c=0，随后 Res_∞ω_P≠0 排除 rational exactness。这严格证明 η 的非零 pole 保留在 ordinary de Rham 商；不是只检查未约化振幅。

## 5. 最大/最小 pole 证明与饱和性

若 rational 行 u 有整数 poles，取最大 j_max。在 n=j_max，u(n+1) regular，Q holomorphic，所以 −u(n) 的 pole 必与 η 唯一可能的整数 pole 匹配，得 j_max=−1。

再取最小 j_min，考察 n=j_min−1≤−2。此处 u(n) regular，而 u(n+1)有 pole；Q 是局部单位矩阵，故不能消掉该非零向量 principal part。但 η regular，矛盾。

故 u 在全部整数点 regular，方程左边在 −1 也 regular，与 §4 矛盾。非整数 poles 不影响这一独立整数轨道的论证。

此处在原完整自由局部格中工作，不要求选择任何未证明饱和的 cycle 子格。若以后转入 quotient，必须另取子空间与各整数自由局部格的饱和交并验证 polar class 没有被杀，不能直接搬用本结论。

## 6. 全部 2 幂导子的实际次数

对 M=2^k≥8，R=2^(k−2) 为偶，W(2cosφ)=16sin²φ cos²(Rφ)。最外半 lobe 的峰点 φ_*∈(0,π/(2R))。平移 jπ/R，1≤j≤R/2−1，保留 cos²(Rφ) 而严格增大 sin²φ，因此每个非中央内 lobe 的峰严格高于外峰。中央峰 16 也严格较高；镜像后只有两个最外 lobe 达到最小峰。

已审 Angelesco 极限的两个对应 Lagrange 最高系数均为正，因为 R 偶，最左节点的 Vandermonde 分母符号 (−1)^R=1，最右节点也为正。其权 ℓ_i/c_i>0，故最高系数不消去。系数收敛推出实际 deg S_n=R 对所有充分大 n 成立。R=2 时内部平移指标为空，中央峰比较仍完成证明。

因此这里固定 s=R 确与该无限导子族的原辅助 tail 相同。

## 7. 审定范围

上述审查未发现数学错误，无需修改公式。完整 state extension 的非分裂已证明。实际周期求值产生的稳定核、坏 cyclic quotient 的 trace/target 位置，以及 quotient 后该 principal part 是否存活，仍是独立未解问题。不能把本稿升级成“每个坏周期包含目标”或“全部滤波被封死”。

## 8. 直接 polynomial 前置的窄修订读回

新源 SHA256 为 `6e3ef2c148f94ec0fe682c0799ecb80b0d5e7f419b1355d5034f186099b33286`。独立复核仅有两处数学叙述变化：§0 前置改引 `PRIMITIVE_POLYNOMIAL_CHORD_INCREMENT_ZH.md`；§2 以直接 polynomial 次数界替代不必要的 q-pole 消元段。

已用精确字符串反向替换这两处，恢复文本的 SHA256 恰为最初审读的 `1858e3b4c5f13d35172b8e3768fb552e31d327e71ee318c6af486bacaabe2b72`。因此其余 principal-part、局部格、pole 支撑及实际次数证明逐字未变。

新前置的 s=R 多项式 lemma 已在本 review §2 独立完整证明，故这两处修订通过，审定范围延至上述新源。一般 s 及其算术格由前置稿的独立审者另审，本 Ext 不需要借用超出 s=R 的本节范围之外的结论。

## 9. 最终冻结读回

最终正文 SHA256：`c6d2c27cac563846394fae842c8c46ed54224093ba67ad8823a45a2b3a8b7db5`。把首段审定状态/链接句恢复成初审状态句后，文件 hash 恰回到 §8 的 `6e3ef2c148f94ec0fe682c0799ecb80b0d5e7f419b1355d5034f186099b33286`。数学逐字不变，最终读回通过，正文与本 review 冻结。
