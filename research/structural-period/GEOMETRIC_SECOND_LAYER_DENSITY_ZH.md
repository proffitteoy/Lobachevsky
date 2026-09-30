# 简单极点 raw 辅助数：真实第二份素理想分母的极限

对象：[原正幂族专用binomial格](GEOMETRIC_BINOMIAL_SPECIFIC_NORMALIZATION_ZH.md)、[大素数profile](GEOMETRIC_LARGE_PRIME_PROFILE_ZH.md)、[真实第二层密度](GEOMETRIC_SECOND_LAYER_DENSITY_ZH.md)。这些属于原 H_L^(2n) 族，不自动套到 primitive W^nS_n。

2026-09-30。LARGE_PRIME_PROFILE 第4节的独立短推论，已独立审核通过，见 GEOMETRIC_SECOND_LAYER_DENSITY_REVIEW_ZH.md。这里只计算第二份 p 分母，不将第一份未知剩余自动补满。

固定 M、L、K、非零整数方向 q。a_n(q) 始终是未除 b_n 的同一完整代数辅助数。对所有 p∤2M、p²>2Ln+2，赋值至多双层，定义

D_n^[2]=∏_{p}∏_{𝔭|p,,v_𝔭(a_n(q))=−2} 𝔭。

若某个 a_n=0，按其整数性不列入素理想；不需先假设未知 period 关系来定义此对象。

记 W_{a,l}=(r²)^l H_L^{2a}，

𝒜_{a,l}(q)=−Σ_j q_jν_j A[W_{a,l}] (X_j)，

并定义实变量 x>0 的 step function

χ₂(x)=1_{{x}<1/2}·1_{𝒜_{⌊x⌋,⌊L{x}⌋}(q)≠0}。

则

**lim_{n→∞} log N(D_n^[2])/n
 =[K:Q]∫₀^∞ χ₂(x) dx/x²。**                         (Density)

## 证明

在固定0<x≤R上，(⌊x⌋,⌊L{x}⌋)只有有限组。逐组使用已核 Dwork0：

p²a_n(q)≡b_b ν_p σ_p(𝒜_{a,l}(q)) modp，
a=⌊n/p⌋，b=n modp，l=⌊Lb/p⌋。

若 {n/p}≥1/2，中央carry使b_b=0，所有𝔭均无第二层。否则b_b是单位；固定𝒜若为0，同样无第二层；若非零，排除它的固定 denominator/norm 坏素数后，所有𝔭|p的赋值都恰为−2。

截断内只需一次排除有限个坏素数。当n→∞时，p≥n/R→∞，故这些坏素数自动离开。所有𝔭的剩余域次数之和为[K:Q]，因此每个该类p对log Norm的贡献恰为[K:Q]logp，与p的分裂型无关。

各step区间端点都是固定有理数；PNT逐区间给出相应∫dx/x²。对x>R，即p<n/R，第二层每个素理想只计一次，PNT 的 θ(y)=y+o(y) 给

limsup tail/n≤[K:Q]/R。

依次令n→∞、R→∞，得到(Density)。这一步不需要对随a增长的代数Norm坏素数作统一估计。

## 可执行性和边界

χ₂在x<1/L时为0，因为此时a=l=0、权重为1、代数余项为0。因此积分在0端没有奇性。

给定任意R，可用已证有限 monomial/boundary公式在固定数域中精确计算所有𝒜_{a,l}(q)，从而对截断积分进行完全代数的零测试；未计算尾的误差至多[K:Q]/R。这是带严格尾界的全参数 profile，不是把有限 prime 表外推为无限结论。

它给真实第二层成本，而完整分母还包含第一层、固定坏素数以及更小素数的高次层。后两类在这里未被擅自删去：固定2的4^n、顶点成本须另付；第一层是否存在仍由 LARGE_PRIME_PROFILE 的modp²完整残余判据决定。因此(Density)不是完整净量定理。
