# simple-pole 第二份素理想密度的独立审定

对象：[原正幂族专用binomial格](GEOMETRIC_BINOMIAL_SPECIFIC_NORMALIZATION_ZH.md)、[大素数profile](GEOMETRIC_LARGE_PRIME_PROFILE_ZH.md)、[真实第二层密度](GEOMETRIC_SECOND_LAYER_DENSITY_ZH.md)。这些属于原 H_L^(2n) 族，不自动套到 primitive W^nS_n。

2026-09-30。审定 [GEOMETRIC_SECOND_LAYER_DENSITY_ZH.md](GEOMETRIC_SECOND_LAYER_DENSITY_ZH.md)，初始 SHA256：0a546e5596dbc2ec49c31dc9ef55a6db3406866c4a12b8f15b4e04a7e73a11c2。数学结论通过，采用已审 LARGE_PRIME_PROFILE §4 的 Direction0；只计算所定义的大素数第二层，不把第一层、坏素数或小素数高层补满。

## 1. 固定截断与全部素理想

对0<x=n/p≤R，a=floor x与l=floor(L{x})仅取有限值。每个𝒜_(a,l)(q)都是固定原数域中的明确代数数。排除所有非零值的固定分母与norm素数后，Direction0的因子b_b在{n/p}<1/2时为单位，在carry时为0；ν_p为圆分单位，σ_p只排列共轭。因此非零case在所有𝔭|p同时给v_𝔭(a_n)=−2，零case或carry则全部无第二层。

当n→∞，截断内p≥n/R自动避开这个有限坏集合，且自动满足p²>2Ln+2。这里没有要求对不受限a的norm坏素数统一控制。

p∤2M使原圆分子域未分歧，Σ_(𝔭|p)f_𝔭=[K:Q]。同时纳入全部𝔭时，norm的对数恰为该次数乘logp，与split型无关。若a_n=0，定义中不列任何素理想，与各局部的“整性”一致。

## 2. PNT 与两端控制

每个固定截断的χ₂是有限有理端点的step function。x∈(u,v)对应p∈(n/v,n/u)，PNT给对数素数和/n→1/u−1/v。有限端点处至多各有一个可能等号素数，贡献O(logn)，不影响极限。

x<1/L时a=l=0、权重1的代数余项为0，故χ₂恒零，0端不产生发散。

对x>R，所计第二层每𝔭只出现一次，逐p的剩余域次数总和至多r=[K:Q]。因此尾≤rθ(n/R)。由PNT的θ(y)=y+o(y)，limsup尾/n≤r/R。正文若写“Chebyshev估计”，应明确是采用其PNT渐近；仅粗Chebyshev上界不能给系数恰为1。

先n→∞再R→∞给所列极限；同时0≤χ₂≤1使尚未计算的积分尾严格≤r/R。所有步骤均是全参数证明，未从有限prime表外推。

## 3. 可计算性与范围

固定R只有有限组低degree权重，可在固定数域精确判定𝒜是否为零；截断积分因此可由有理端点精确求和。尾界为严格认证，不依赖未来的模p非零分布猜测。

结果给真实第二份大素理想分母成本。第一层仍需完整modp²残余；固定2的指数、顶点与较小素数高层另计。本结论不等于完整最小理想或净量定理。

最终读回：正文已将尾界的精确常数1改用 PNT θ(y)=y+o(y)，并更新审定状态/引用，最终 SHA256：ae60314fd2d212b5e0d9860b046d6f29f6ae6bae049e8f9c21b3980478d6a458。数学结论不变，全文通过并冻结。
