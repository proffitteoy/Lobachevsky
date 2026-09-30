# 有限 determinant 评价之后：实际外幂连接及未消去的 rank-one 周期

[正文](QUANTUM_CONNECTION_MINORS_ZH.md)、[独立审定](QUANTUM_CONNECTION_MINORS_REVIEW_ZH.md)，前置[完整行列式评价](QUANTUM_DETERMINANT_SELBERG_ZH.md)。

2026-09-30。独立续稿，已通过独立审核，见 QUANTUM_CONNECTION_MINORS_REVIEW_ZH.md。已审 K 评价见 QUANTUM_DETERMINANT_SELBERG_ZH.md；其公式不在本稿改动。

## 0. 实际得到什么

完整 determinant 的 rank-zero 评价确实延伸到各阶连续 minor，但大小 s 的 minor 转成 **dual rank D−s** 的收敛 hyperbolic integral。只有 s=D 时该剩余积分消失。特别大小 D−1 的连续 minor留下一个明确、参数已固定的 rank-one 周期。

一般 cofactor 还带有限 Schur 插入。因而显式 K 控制 determinant line，并没有自动给出逆矩阵每个条目或指定 CRT 谱线的连接系数。下面给准确公式和根点仍需测定的数据，而不将 det 消失阶误当秩亏。

## 1. 每个连续 minor 的精确 dual-rank 公式

沿用 K 稿的 N=n²−1、t=A+C、Ω、S=Σδ、R=Σδ²、C₀=ζ_b^k exp[πir²/(2τ)]。

对 0≤s≤D 定义

Δ_s(μ)=det(I_b(μ+jτ+a))_{0≤j,a<s}，Δ₀=1，
λ_s=−i[(2μ+nr)/b+(s−1)(b+b^{-1})]，
λ_s′=−nkΩ−λ_s.

Andréief 和同样的 Gamma 乘法给

Δ_s(μ)=C₀^s J_{s,(N,k),t}(Ω+δ;Ω^k;λ_s).                (A_s)

文献 Def5.5.2 的标签仍为 (A+2,C+2)b，但 dual rank 变为 D−s。反用 Theorem5.5.11，起始 a 型参数仍为 (0^k;−δ)，得到

**Δ_s(μ)=C₀^s ζ_b^{AC+2} exp[πi E_s(μ)/2] M_b
 ×J_{D−s,(k,N),−t}(0^k;−δ;λ_s′),**                   (Minor)

其中

M_b=∏_{δ≠0}Γ_h(2Ω+δ)^k
 =n^k[∏_{j=1}^{k/2}2sin(πjτ)∏_{l=1}^{k/2+r}2sin(πl/τ)]^k，
E_s=(λ_s−S)²/2+[2s²−ts+tD/2]Ω²+2(s−C)SΩ−CR.

核对：把文献起始 rank=D−s、dual rank=s 代入，其 (m−n) 是 2s−D，平方项为 (2sΩ+S)²/2。这给上述 E_s；s=D 时严格恢复 K 稿的 E。s=0 时左边1，公式是相应 rank D 负 level 积分的评价，而不是额外假设。

参数和仍为 −δ，B 域与 K 稿相同。右边 level −t<−|N−k|，故改用文献 A_- hook（正斜角），不能偷用原负斜角。上极点来自 Γ_h(−x)^k，下极点来自 Γ_h(x−δ)；由 B 域存在合法分离 hook，原定理提供的是这些规范轮廓的真实转换。它不要求把右边轮廓视为原左边的无残数平移。

## 2. 连续 cofactor 留下的明确 rank-one 核

取 s=D−1，右边剩余归一化为

J_{1,(k,N),−t}(0^k;−δ;λ′)
 =∫_{C_-} Γ_h(−x)^k∏_{δ≠0}Γ_h(x−δ)
          c(2λ′x−t x²)dx.

乘法式进一步精确写成

∏_{δ≠0}Γ_h(x−δ)
 =Γ_h(nx−pΩ₁−dΩ₂)/Γ_h(x)，p=k/2，d=k/2+r.

故剩余周期是

**∫_{C_-} Γ_h(−x)^k Γ_h(nx−pΩ₁−dΩ₂)/Γ_h(x)
            c(2λ′x−t x²)dx。**                        (Rank1)

这是有明确定义、真实收敛的连接对象。rank D−1→1 并没有把它变成有限 Gamma 乘积；继续使用同一变换只返回 rank D−1。其算术性或特殊 μ 的固定幂下降尚无证明。

## 3. 任意孔洞 minor 和逆矩阵

取递增非负整数行集 J={j₁<⋯<j_s}、列集 B={a₁<⋯<a_s}。相应 minor 精确为

1/s!∫∏Fμ(t_l) det(u_l^{j_i})det(v_l^{a_i})∏dt_l.

两 alternant 分别等于 Vandermonde 乘 Schur 多项式；分拆为

λ_J=(j_s−s+1,j_{s−1}−s+2,…,j₁)，同理 λ_B。

因此一般孔洞 minor 是 (A_s) 的有限 Schur(u)Schur(v) 插入版。它仍绝对收敛。文献此处已用的无插入变换不能直接删掉这些 Schur 因子。

对于 cofactor（s=D−1，从0,…,D−1删去行 j、列 a），插入具体为

e_{D−1−j}(u₁,…,u_s) e_{D−1−a}(v₁,…,v_s).

逆矩阵条目为对应带符号 cofactor 除以已知 K×Gaussian。这确实把 scalar determinant 归一化问题解决了；余下 numerator 是这些插入周期。单独评价一个无插入 rank-one 核也尚不能自动给整个逆矩阵。

可行的后续正向接口是证明这些 elementary-symmetric 插入在上述 hyperbolic 变换下的精确差分算子对应，或独立计算其双 rank-one 周期。现有无插入 Theorem5.5.11 本身没有提供这个旗标连接数据。

## 4. 联合根单位 cusp：det 阶只给 Smith 指数之和

固定 τ₀=2/ℓ，ℓ充分大奇素数、ℓ≡1 mod2M，并沿同一已核上侧分支。原 I 的参数全纯性给矩形 Y(τ) 的局部全纯矩阵；记 ε=τ−τ₀。已审 K 公式给

ord_{ε=0} detY = v=k floor((k/2+r)/2).

在局部收敛幂级数 DVR 上存在可逆解析矩阵 U,V，使

U Y V=diag(ε^{e₁},…,ε^{e_D})，0≤e₁≤⋯≤e_D，Σe_i=v.

这只确定指数总和。确切根点秩是 #{i:e_i=0}，大小 s minors 的最小消失阶是 e₁+⋯+e_s；不能由 v 独自恢复这些数，更不能恢复对应的谱线/旗标。

(Minor) 为其中连续 minors提供真实周期表达，但其右边 rank D−s 积分在 cusp 也可能零或发散，并可能恰好抵消公共 M_b 的零。缺少这些积分的统一边界及非零首项，不能从公共 prefactor 直接宣布所有 minors 都有相同零阶。

尤其 (1+λ)^k 的 Floquet 因子并不由 det 零阶自动等于缺失扇区。det 的 v 随 r 改变，根点 dual 方程系数则只看 r 的奇偶；物理积分的 r-descendant 选择还携带额外信息。要识别具体消失的 regular flag，必须计算实际外幂的首非零项或相应 Smith 旗标。

## 5. 明确的 root-specialized descendant 因子

整数 r 的准周期给严格恒等式

I_r(μ)=∏_{j=0}^{r−1}(1+H Q^j S₁^n) I_0(μ).

这里 I₀ 取穿过0的合法斜线。将乘上显示 polynomial 的核移至原 r 轮廓时，β=0,…,r−1 的 inverse-Φ pole 已由相同有限因子消去；剩余首个下方极点在 −(r+1/2)i/(nb) 一侧，r/k<(r+1/2)/n（即 r<k/2）保证不穿越它。因此该积分恒等式不只是形式准周期。

在 τ₀=2/ℓ，Q=−1，H²=−1，因此每一对因子为

(1+H S₁^n)(1−H S₁^n)=1+S₁^{2n}.

这个固定 polynomial 确可用来追踪 r 对各中央谱分量的作用。在 λ=S₁²=−1 的 regular 中央分量，n奇使 1+λ^n=0；每一完整因子对会在该分量上施加一个消去算子。它可降低实际 generalized-eigenvector 链的长度，却不能仅凭这个零值确定 I₀ 原来激发了哪一条链或其首系数。

对目标 λ=−x，1+(−x)^n=1−x≠0（n=k+1且x^k=1），该成对因子在目标简单谱线上是非零标量。因此 determinant 的某些根点退化与 regular λ=−1 部分的消失相容，但没有导致目标周期被杀或其高次数被控制。

要把这条观察提升为确切 rank/Smith 指数，需要 I₀ 的 regular Jordan 连接数据；它尚未由 K 评价确定。本稿不把“相容”写成“恰等于”。

## 6. 原 relation 方向仍缺什么

原关系(H)涉及不同本原 x 的滤波周期乘积，而 determinant Y 将完整 D 维状态按交替和配对。某一 entry 的高次数可以被其它 entries 的乘积/和抵消；有限 determinant line 并不固定单个谱 entry。

整 μ 唯一性说明物理解在每个 τ 上只有一个 scalar normalization；K 的 D 次根能约束该 normalization。但它并未给出一套在 cusp 有固定算术域的参考解析基或其旗标：根点 det 本身还为0。要从这里控制指定 x 的连接，仍需

1. 目标谱线与物理整解之间的非零连接 minor，及它在 cusp 的首非零项；
2. 共振退化时解析 Smith 旗标与固定 CRT 旗标的精确对应；
3. 这些 scalar/flag 数据的固定系数域、根式次数和分支，而不只是其 determinant。

目前实际正向结果是 (Minor) 与 (Rank1)：未确定的连接量已落到具体的低 rank hyperbolic 周期及明确有限插入，而非一句“存在未知连接常数”。它尚不提供原目标乘积的 bounded-degree 下降。

原始源稿指纹确认审定版本；迁移副本指纹见本目录MANIFEST.sha256。
