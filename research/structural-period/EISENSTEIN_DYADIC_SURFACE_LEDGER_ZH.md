# Dyadic family 的统一真实曲面与全共轭成本账本

相关：[一般zero-cusp条件](EISENSTEIN_GENERAL_ZERO_CUSP_CRITERION_ZH.md)、[dyadic中性满射](EISENSTEIN_DYADIC_NEUTRAL_SURJECTIVITY_ZH.md)、[真实曲面与全共轭账本](EISENSTEIN_DYADIC_SURFACE_LEDGER_ZH.md)。单一关系的合法运输及逐嵌入cusp条件仍须保留。

2026-09-30。依赖已审DYADIC_NEUTRAL_SURJECTIVITY。新增几何/账本已通过独立审定。结论限于本文构造的parabolic模板及已用两half-column分母证书，不声称排除其它模板或更优实际分母profile。

## 0. 主要结果

对每个M,H，本文给出所有新增cusps的实际安全最小congruence宽度、一个真实Schottky disk模板、字段/degree与分母率。全部dyadic填点数增长，不代表容量无限增长：最近未填的root相位±3始终省去，给统一|φ′(0)|<6<e²。

进一步，在**只运输原单一relation的已知形式线性后果、其它嵌入用未填q-disk**这一明确全共轭协议下，正预算嵌入比例至多1/2。因此归一化S<½log6<1，而当前rate1分母矩阵加整数行的能量必要条件要求S≥1以上。本协议的整个H族均不能完成CDT证书。

这里没有宣称其它η_σ都非零；若另行证明更多独立relation、扩大合法cusps或找到不同分母profile，须重算，不属于这项no-go。

## 1. 实际forcing群及精确width

沿用L=2^(H+2)M，J=2L。取

Γ_eff={ (a,b;C,d)∈Γ(2): a≡d≡1 modL，C≡0 mod4L }。

这使全部G_w(τ)、G_w(2τ)的weight3 forcing及A_theta规范成立；T²也在群中。对于cusp a/c、a奇、c=2^h，写parabolic为σT^(2k)σ⁻¹，则其矩阵是

(1−2kac,2ka²;−2kc²,1+2kac)。

因此进入Γ_eff恰需

L|2kac，2L|kc²。

记L=2^e m（m奇），e=H+2+v₂(M)。因为h≤H，最小正k与numerator无关，等于

k₁=L/2，
k_h=L/2^(h+1)，2≤h≤H。                             (1.1)

证明：第一整除条件给2^(e−h−1)m/gcd(a,m)，第二给2^max(e+1−2h,0)m，取lcm。其odd部分总为m，比较2-adic指数即得(1.1)。

∞的k为1；目标0 cusp的k为J=2L。每条已正则化分支的Bol/Fourier展开无多项式log项，并且其forcing周期为此congruence宽度，故对应parabolic确实固定实际B_H。不是只核矩阵level而忽略原函数的积分常数。

## 2. 全部selected cusps与真实基本域

选实轴代表

S_H={±a/2^h:1≤h≤H，a奇，1≤a≤2^(h−1)}。

共2^H个distinct点，均在[−1/2,1/2]且非0。令G_H由T²、U^J及每个s∈S_H的上述parabolic生成。

取竖条−1<Reτ<1。目标0 cusp的两半圆半径1/(4L)，在0相切。每个s=a/2^h的两半圆在s相切，半径

r₁=1/(4L)，
r_h=1/(L2^h)，h≥2。                                (2.1)

这来自parabolic下左项2k_hc²。所有circle pairs相互严格分离：两个dyadic点的距离至少2^(−H)，所有pair的半径和远小于该值，因为L≥12·2^H。目标0与最近dyadic点也严格分离；所有圆都在竖条内。

区间配对均为相切的相邻两区间，彼此不交错。圆盘ping-pong及配对基本域给自由秩2^H+2、genus0、2^H+2个cusps与一个funnel。没有其它parabolic cycle。填入∞、0及S_H的全部合法cusps后得到一个diskY_H。

t=λ/16在该disk全纯：selected cusps只有λ=0及λ=1两类型，没有λ=∞ cusp。其零点为base∞（阶1）和S_H（阶k_h）；t−1/16只有目标点，阶J。B_H也在此单值全纯（指定嵌入η_c=0）。

故有真实disk模板φ_H，而不是从一个上界假想其可达。与只取T²、U^J的旧thin disk比较，商映射提升f满足φ_old=φ_H∘f，且f非automorphism（新图有更多零点），所以|φ_H′(0)|>|φ_old′(0)|>1。

各层pair在实轴上占据的总长度都是2/L，目标pair长度1/L，总和(2H+1)/L。这只是精确几何账本；本文不把长度趋0直接冒充capacity趋1的证明。

## 3. 真正H一致的capacity上界

所有生成parabolic的κ modJ都为0，故规范J次root在Y_H单值。base∞的root值为1；±1/2处分别为ζ_J^(±1)。h≥2的dyadic cusp代表σ下左项被4整除，因此κ(σ)偶，root值只能是偶数相位。

所以±3相位在全部t=0零点均不存在。令w=(1−16φ_H)^(1/J)、ψ=(1−w)/16，则ψ全局省去

y_±3=(1−ζ_J^(±3))/16，φ_H=P_J∘ψ。

此处枚举了整个基本域的全部cusps，故不存在“另一个未计算zero-cusp轨道”漏洞。

与已审TP相同的两穿孔metric计算（角改为3π/J）给

|φ_H′(0)|≤J tan(3π/J) K(1/2)²/(2π)。

J=2L≥48。用K(1/2)≤5π/8、sin x≤x、cos x≥1−x²/2以及π²<10，得到

|φ_H′(0)|<75π²/[128(1−π²/512)]<6<e²。              (3.1)

任意closed-disk应用先缩盘，仍保持这个上界。

## 4. Degree、字段与分母

Taylor字段K=Q(ζ_L)，[K:Q]=φ(L)。为避免把全部congruence代数basis的定义域也无证压到K，安全地扩至K⁺=Q(ζ_{4L})（相对K次数为4），取K⁺(X(Γ_eff))；下述degree是几何degree。令R=4L，Γ_eff modR包含R/L=4个对角选择及R/2个偶b，故projective index为

[PSL₂(Z):Γ_eff]=4L²∏_{p|L}(1−p⁻²)。

相对t-field（Γ(2)）的degree为

d₀=(2/3)L²∏_{p|L}(1−p⁻²)。                         (4.1)

这是一个安全可用域，未声称为具体B_H的最小forcing域。其T²-ordinary Taylor整数basis及全部系数共轭可用既有congruence模函数/trace方法处理；Γ_eff被determinant-unit的有限Galois共轭保持。

DYADIC构造确保q首项非零。有限个固定坏素数/λ分母之外，显示LCM分母仍为d_floor(k/2)²，真实共同分母主率1。H增长并没有给稀疏1/n收益。

## 5. 一个明确的whole-conjugate运输协议

本节限定：在实际采用的K或安全K⁺的各复嵌入，只使用原η_c=0的形式线性后果来许可填点；其它嵌入采用未填q-disk。不能由数值关系自动作Galois投影。

把原c延为units模M上的odd有理函数q。令

H_q={u∈(Z/MZ)^×: u·q∈Qq}。

原单一relation通过已知oddness/distribution identities在这些嵌入给η=0。这里没有把H_q之外的η宣称非零；仅没有把未获证明的关系拿来建模板。

如果H_q是整个Galois群，则q是一个一维有理character，即odd quadratic character的倍数。该方向不可能满足非零relation：若χ由primitive χ*（conductor f）诱导，有限Möbius展开及Li₂ distribution给

Σ_{a modM,(a,M)=1}χ(a)Li₂(ζ_M^a)
=(f/M)∏_{p|M,p∤f}(1−pχ*(p))·τ(χ*)L(2,χ̄*)，

全部因子非零（Re s=2的Euler product）。因此对假想非零relation，H_q必是真子群，|H_q|/φ(M)≤1/2。

K以及K⁺→Q(ζ_M)的restriction都等纤维，故本协议中可能获准使用filled图的嵌入比例至多1/2。还须逐处核查：η_σ=0并不自动使指定嵌入选出的rational λ在root共轭后仍满足全部P、R=0；这些Bernoulli值会随root置换改变，不能对解析π²系数作未经授权的Galois运输。H_q内只使用实际核准的dyadic填点子集，其图仍满足(3.1)；为了上界也可宽松地给每个H_q地方理想容量6，而不声称同一完整filled图已实现。其它嵌入用derivative≤1的q-disk，CDT数域规范的平均size因此满足

S=(1/[F:Q])Σ_{σ:F→C}log|φ_σ′(0)|<½log6<1，F=K或K⁺。              (5.1)

数域归一化可直接对照CDT主文Remark8.2.42（所读作者稿第143–144页）；本式不是把单复地方的logR当作全局size。

## 6. 当前证书的统一净量障碍

对当前两half-column rate1矩阵及u条同图真实整数行，能量基线E≥uS和完整不等式m(S−τ)>E要求

S>1+u/m≥1。

这与(5.1)严格冲突。因此整个有限H family，在§5的one-relation运输协议及现有分母证书下均不能完成CDT矛盾。更大的安全degree不会消除此冲突；省略energy更不合法。

本节不是所有可能period-neutral构造的no-go：若有额外可证明的独立relation、非dyadic合法填点、不同全共轭协议、不同auxiliary functions或更优实际denominator profile，都要重新分析。本文也没有断言H_q外的实际η值非零，或证明其不存在别的可用analytic模板。
