# 同level C(4τ)/E(3τ)：15条低type函数与精确391/900费用证书
> 2026-10-03 后续审定：本稿的15函数与全部分母输入有效；费用已由相匹配的exact primal/dual闭合为τ=391/900。随后发现同一map上的无条件log子族能量下界阻断了此固定数组的基本CDT预算。因此第6节不再是值得继续盲目寻找的正预算目标。见 公开核验状态索引、NUMBER_FIELD_RELAXED_CDT_ZH.md、EXACT_PRIMAL_OPTIMALITY.json 及后续baseline审定。原函数构造和费用计算作为正确输入保留；未得原猜想。


2026-10-03，新工作草稿；尚待独立审定。旧Sun–Zhou共同分母结果保持冻结。本稿是正向新构造及完整有限处上界，不声称已经找到满足CDT的解析覆盖，更不声称N12获证。

## 1. 同level改变族：从1降到2/3

沿同目录共同C/E稿记号：

r²=(1−x)(1+3x)，s²=(1+x)(1−3x)，w=rs，R=(1−x)r，
λ=16x³/[(1−x)³(1+3x)]，y=(1−√(1−λ))/8。

均取原点值r=s=1。设

z=(1−3x²−w)/2，h=(5−9x²+3w)/8。

新的2-isogeny为z=x(2τ)，z²=t_C(4τ)，且h=A_C(4τ)/A_C(2τ)。原F=A_E(3τ)=R A_C(2τ)，故

U4=(R/h)B_C(z²)，V=B_E(y)，H=V−ρ√3 U4，ρ∈Q_(>0)。

它的原period系数仍是(G−ρ√3L3)/2；未改目标。C(4τ)和E(3τ)都在level24，不是把旧两函数同时q-dilate，也未增加common modular level。

### 所有素数的整性

u=x²，写z=u+4v，则二次方程给v=u²+5uv+4v²，唯一解v∈u²Z[[u]]；从而z∈x²Z[[x]]。又h=1−3u−3v∈1+x²Z[[x]]，所以h及其逆均整。R是已证integer unit；y∈x³Z[[x]]。故逐阶严格有

d_floor(n/4)²[x^n]U4∈Z，d_floor(n/3)²[x^n]V∈Z。

清除ρ的固定分母后，H的完整type是两列(1/3,1/3)。不忽略小素数，也没有把有理gauge分母当作free。

在原关系G=ρ√3L3下，H在原τ=0的真正curve cusp全纯；其它sheets未获此性质。负K=Q(√3)嵌入的Hσ=V+ρ√3U4仍需另选真实合法map，不能自动传播关系。

## 2. 同曲线、没有新cusp位置的一个稀疏对数

取同目录已构造η-unit

P6=η(6τ)^(-4)η(8τ)^9η(12τ)^(-6)η(24τ)，P6=1+4q^6−9q^8+⋯。

它在现有character double-cover内，不增加代数field；在原base cusp值1，在target cusp值81√3/128≠0。由integer q→x inverse，P6∈1+x^6Z[[x]]。置L=logP6，L(0)=0。

因此L的type是d_floor(n/6)。零极点及bad-lift范围见ETA_UNIT_AUXILIARIES_ZH.md。要求L∘φ亚纯时，它的每个零极点都必须真正避开；本稿不只因“位置已出现”便忽略任何新的sheet限制。

代数底场取E=K(x,r,s)，[E:K(x)]=4。取integer Taylor基

β0=1，β1=r，β2=s，β3=rs。

## 3. 15函数的严格独立性

取

β_i L^j，0≤i≤3，0≤j≤2（12条），
H L^j，0≤j≤2（3条）。 (F15)

在E上，H满足Legendre pullback的二阶非齐次方程LxH=a，a∈E、a≠0。其homogeneous PV group为SL2：Legendre两个标准unipotent monodromies生成Zariski-dense SL2，有限代数pullback不改变连通Zariski closure。

相应rank3齐次扩张的PV group G嵌入SL2⋉V（V为standard 2-vector）。其unipotent radical只能是0或V，因V不可约；即便split情形G°=SL2也perfect，非split时SL2⋉V仍perfect。这里实际在x=−1/3有H的forced sqrtδ(logδ)²项，U4没有同阶log²，故H不属于E加homogeneous solution span；这还直接排除了split扩张。特别H∉E。

另一方面，P6是非constant modular unit，在某cusp有非零valuation；L的monodromy平移非零，PV group为Ga。G没有非平凡abelian quotient，Ga没有可与其对应的共同quotient。PV Goursat therefore gives linear disjointness；L在H的PV场上transcendental。此步是标准PV Galois论证，不能以单纯“两个log看似不同”替代。

若(F15)有K(x)-线性关系，把它按L的次数j分组；L在PV(H)上transcendental，故每个coefficient

a_jH+Σ_i b_(i,j)β_i

都为0。H∉E强迫a_j=0；β_i是K(x)-基又强迫所有b_(i,j)=0。因此15条严格独立。全体均holonomic（代数composition、integration及product的闭性），无需再作未经证明的维数乘法。

## 4. 完整convolution分母矩阵

用“阈值s”表示一列d_floor(n/s)，即CDT参数b=1/s。下面每行给其非零s列表：

- β_i：[]，共4行
- β_i L：[6]，共4行
- β_i L²：[6,12]，共4行
- H：[3,3]
- H L：[3,3,9]
- H L²：[3,3,9,15]

前12行由log卷积直接得。最后3行不能把旧type机械乘起来；以下证明给出更窄的完整certificate。

在一个乘积项里，若H的下标n0有p分母最高2a，则n0≥3p^a；L的每个log展开项有分母k，其贡献阶数至少6k。把H的a重复记两次，与各log denominator valuations排序。若第h大的valuation为b_h，则总degree至少C_h p^(b_h)，其中

C1=C2=3，C3=9，C4=15。

理由是H以degree成本3一次购买两层p；每个额外log层至少再花6，且不用H而仅用log不会更便宜。逐h相加即得到上述LCM-product，覆盖任意p和p^a。β_i整系数乘法保持界。ρ的固定分母只需一次全局整数，故不贡献渐近fee。

## 5. 任意非单调数组的费用：精确可行dual上界

CDT τ^(♭♭)可表示为如下transport integral：对x≥0，令t在[0,1]均匀，每个函数行质量1/15，行i的奖励为

c_i(t;x)=Σ_(s in row i) 1_(t≥sx)。

令F(x)为所有row/t配对的最大奖励，则τ^(♭♭)=2∫F(x)dx。本稿使用这一完整非单调定义，没有强行共用一项非法row排序。

文件 C4_LOG_POWERS_REFINED.json 中 log_power_bound=2 的certificate给出

τ^(♭♭) ≤ 391/900 =0.4344444444…。 (5.1)

这是有理可核的上界，不依赖floating LP正确性。算法仅用LP建议整数dual potentials u_i,v_j；之后逐条exact验证u_i+v_j≥c_ij。每个fixed-threshold regime内，column masses是x的有理仿射函数，故dual给一条全区间的仿射majorant。取多个majorants的pointwise minimum并用Fraction精确积分，得到(5.1)。附属validator无须调用LP，仅重算不等式、覆盖和积分。因此即便建议器不最优，上界也仍严格有效。

本稿不必声称391/900是最小τ；更细证书可能继续降低。

## 6. 现在实际剩下的解析不等式

对K的两个实embeddings，必须构造φ_+、φ_-，在全部命中lifts上让(F15)亚纯，并付清可能的finite-place maps。

若finite-place maps取id，记

S=(log|φ_+'(0)|+log|φ_-'(0)|)/2，
E=(E(φ_+)+E(φ_-))/2。

用本稿证书，足够的完整CDT目标是

15S−E > 15·391/900 =391/60。 (6.1)

还须按所用number-field theorem的确切形式核其holonomic前提与正分母条件；本稿没有用一个普通平均半径替代能量，也没有给出满足(6.1)的map。

对于任何共同合法map，四个β_i是independent integer algebraic germs，所以已有arithmetical algebraicity bound也给E≥4S（适用的闭盘全纯化需同时处理）。因此仅有S>391/900远远不够；甚至在最乐观E=4S边界也须S>391/660≈0.592424。

这不是对所有新构造的否定。它明确给出一个新的、低于旧source费的真实15维arithmetical input，以及需要真正达到的analytic witness。新的maps、能量/convexity优化仍可探索；不能把source构造或15维rank本身当最终证明。

## 7. 证据与边界

- C4 source的exact pullback来自同目录derive_c4.py和后续C4稿
- P6 explicit field/divisor/type在ETA_UNIT_AUXILIARIES_ZH.md
- 费用certificate：new-budget/C4_LOG_POWERS_REFINED.json中k=2
- 建议器：new-budget/transport_upper_certificate.py、refine_c4_log_powers.py
- 纯有理validator：new-budget/verify_transport_certificate.py

本稿全部source在本地；primary CDT source为作者全文 Theorem8.0.1、(8.0.2)、Remark8.2.42：https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf 。PV标准论证的具体适用性保留给独立审阅逐项核验。
