# Balanced factorial-ratio germs：完整共同分母的首层到达公式

2026-10-03。本地推导，核心§§1–5经独立审定（公开核验状态索引 §10）；未核查文献首创性。此稿推广同包N12证明，提供新多点Hermite–Padé/holonomy输入的全阶高度预筛，而非主猜想证明。原始period反证必须另行检查目标保持、全部嵌入、非零性与最终辅助数，不能把此共同germ分母定理冒充最终scalar高度。

## 1. 全部假设和精确结论

固定正整数列表 a_1,…,a_u，b_1,…,b_v，满足 Σa_i=Σb_j。定义周期Landau step

L(t)=Σ_i floor(a_i t)−Σ_j floor(b_j t)。

假设 L(t)≥0（全实t；检查[0,1)即够），且M=max_[0,1)L(t)>0。对1≤ℓ≤M定义首个达到第ℓ层的断点

t_ℓ=inf{t∈(0,1):L(t)≥ℓ}，β_ℓ=1/t_ℓ。

这些t_ℓ是(0,1)内正有理数，且每个t_ℓ右边都有正长度区间满足L≥ℓ。令0≤e≤M为固定整数，

h_k=k^e ∏_i(a_i k)! / ∏_j(b_j k)!∈Z_(>0)。

固定数域K，d_K=[K:Q]，以及r个两两不同的非零α_i∈O_K。对每n，选P_(i,n)∈O_K[T]，次数≤d_n；全部P_(i,n)的系数生成unit ideal O_K。设d_n=o(n)，并定义

v_(n,k)=Σ_(i=1)^r P_(i,n)(k) α_i^k，g_(n,k)=v_(n,k)/h_k，1≤k≤n。

D_n={z∈O_K : z g_(n,k)∈O_K，1≤k≤n} 是同一个前缀的真实共同分母理想。

**定理。** 固定上述degree envelope d_n=o(n)后，对所有满足该degree bound和本原条件的coefficient values一致有

log N D_n = d_K(Σ_(ℓ=1)^M β_ℓ)n+o(n)。 (1.1)

系数height没有被限制；共同ideal本原性不能省略。若weights固定不随n变且非全零，只须把固定content所支撑的有限primes列入坏集，不必假设其content为unit ideal。

特别，本原O_K-polynomial exponential filters的次数若为o(n)，不能在同一germ前缀获得正比例的分母指数节省。此处没有讨论degree≥cn、非本原/有理系数格或非线性auxiliaries。

## 2. 上界：原全素数证书正好由首次到达点给出

置D_n^safe=∏_(ℓ=1)^M L_floor(β_ℓ n)，其中L_N=lcm(1,…,N)。则逐个k有

h_k | D_k^safe。 (2.1)

证明：对q=p^j，factorial ratio在该层贡献L(k/q)。balanced条件保证L周期1。若q≤k，safe denominator的M列都含这一层，因为β_ℓ>1；实际层≤M。唯一需单列的是q|k：此时L(k/q)=L(0)=0，额外k^e贡献e≤M。若q>k，k^e不贡献；设m=L(k/q)，则前m个首次达到点均≤k/q，所以相应m列均含q。逐层相加证明(2.1)，也自行证明h_k整。

因此D_n^safe O_K⊂D_n，

log N D_n≤d_KΣ log L_floor(β_ℓn)=d_K(Σβ_ℓ)n+o(n)。 (2.2)

这不是逐素数选择不同global系数：D_n^safe是一个确定整数，覆盖全部finite places和所有prime powers。

## 3. 下界：任意短滤波仍必须支付每个first-crossing layer

取固定坏集S，包含K的ramified primes，以及全部α_i、α_i−α_j的nonunit支持。令R_n=r(d_n+1)。在p∉S、p>d_n的每个𝔭|p，所有α_i给不同非零residues，且至少一个polynomial coefficient不为0。Confluent-exponential block引理给：

任意R_n个连续v_(n,k)中至少有一个𝔭-unit。 (3.1)

完整证明见同包SHARP_GERM_DENOMINATOR_ZH §3；该引理适用于全部residue degrees，不要求rational prime split。它是全阶线性递推/差分恒等式，不是数值检测。

对每个ℓ，取固定η_ℓ>0使(t_ℓ,t_ℓ+η_ℓ)⊂(0,1)且L(t)≥ℓ。令A=max(a_i,b_j)，并令Y_n大于sqrt(An)、d_n、(R_n+2)/minη_ℓ及S中全部primes。可取Y_n=o(n)。

若p>Y_n且 p≤(n−R_n−2)/t_ℓ，则从ceil(t_ℓp)+1开始的R_n个k全≤n且k<p，且k/p位于上述小区间。此时p²>An保证factorial valuation仅有第一层；p∤k，所以

v_𝔭(h_k)=v_p(h_k)=L(k/p)≥ℓ。

由(3.1)某个numerator为unit，故D_n的𝔭 exponent≥ℓ。对每p，按所有满足p≤(n−R_n−2)/t_ℓ的层累计；因t_ℓ有序，最大层恰给相应个数的贡献。求全部𝔭的norm，利用unramified时Σ_(𝔭|p)f_𝔭=d_K，得到

log N D_n ≥ d_K[Σ_(ℓ=1)^M θ((n−R_n−2)/t_ℓ)−M θ(Y_n)]。 (3.2)

固定r、d_n=o(n)给R_n=o(n)、Y_n=o(n)。PNT θ(x)∼x应用于各实际移动上界，给(1.1)。无需把短区间错误估成O(d_n logn)再要求该量o(n)。

## 4. 固定LCM-product type 的componentwise最优性

考虑一个固定非zero exponential-polynomial numerator v_k；本节每一条germ的polynomials都先固定，再让全部k变化，不以随截断阶变化的germ混用此量词。若对g_k=v_k/h_k有固定type

C k^E ∏_(j=1)^s L_floor(γ_j k) · g_k ∈O_K，全部k，

其中C≠0固定整数、E≥0固定且γ_1≥…≥γ_s≥0，则必有（不足M列补0）

γ_ℓ≥β_ℓ，1≤ℓ≤M。 (4.1)

证明：取p→∞的good primes，在ceil(t_ℓp)+1开始的固定长度block中找unit numerator。该k<p，故k^E及C都是p-unit；h_k至少含p^ℓ。每LCM因γ固定至多含一层p，于是至少ℓ列满足γ_jk≥p。令p趋∞得γ_ℓ≥1/t_ℓ。

即使自由允许固定的coefficient-index幂k^E，也不能支付这些位于k<p的moving-prime层。故first-crossing LCM certificate不仅有正确共同前缀斜率，而且在这一固定type类别中componentwise最小。

不能由(4.1)排除CDT的所有finer adelic denominator profiles；它只约束显示的LCM-product类型。给出一种不同类型时，应直接核算其完整成本，不能只移去旧符号。

## 5. 共同多项式gauge保留moving-prime结论

若P(t)∈O_K[t]、P(0)≠0固定，则在p∤N(P(0))处，前n个Taylor coefficients的乘P映射是lower-triangular GL_n(O_(K,𝔭))。因此真实共同分母的这些local exponents完全不变。

固定type的必要层也有独立prefix证明：令n_ℓ(p)=ceil(t_ℓp)+R，p大时n_ℓ<p。原prefix共同den至少p^ℓ；乘P后仍然如此。若乘P后的coefficients有Ck^E∏L_(γ_jk) type，则所有k≤n_ℓ的k^E都是unit，∏L_floor(γ_j n_ℓ)就清整个prefix；故至少ℓ个γ_j≥p/n_ℓ→β_ℓ。这一证明只针对固定共同polynomial gauge，不声称任意rational differential gauge保持点态type。

## 6. N12验算与用途

N12实际h_k=k³(2k)!(3k)!/(k!)⁵，对应

L(t)=floor(2t)+floor(3t)−5floor(t)，M=3，e=3，
(t1,t2,t3)=(1/3,1/2,2/3)，Σβ=3+2+3/2=13/2。

K=Q(√3)给d_K=2，故(1.1)是13n+o(n)。实际two-point numerator允许任意本原整数(a_n,b_n)，因为除p=3外其coefficient ideal自动在每个𝔭处本原，且α差的统一坏集仅{2,3,19}；细节在同包专稿。

这个工具先检验候选germ的全阶arithmetical cost。若一条新路线依赖原ratio的安全LCM被固定/亚线性order滤波大幅降低，它现在必须改变至少一项显示假设。反之，它不对原period线性无关性、最终Hermite–Padé integer form的真分母或同一形式的解析衰减作任何结论。
