# Sun–Zhou 两点 germ 的真实共同分母：全阶、全素理想与亚线性滤波

2026-10-03。本地研究稿；§§2–7及§8新增全纯化桥已独立审定，见 公开核验状态索引。研究基线为实际读取的 main `00b5fa3a279ba3025a9fd231dde4c394580f24bb`。一般 Milnor 猜想及 N=12 均未证明。

## 0. 新增结论与准确作用

这里证明旧八函数 holonomy 构造中的强迫项 g 的真实前 n 项共同分母理想满足

log N D_n(g) = 13n + o(n)，K=Q(√3)。

平均到两个实嵌入的费用恰为 13/2。此前 N12-D §8 只有安全上界 L_(3n)L_(2n)L_floor(3n/2)。本稿证明这个上界的指数斜率实际不能被完整 numerator 求和降低，甚至对任意随 n 变化的本原整数方向 (a_n,b_n) 一致成立。这不是最终逼近数的分母下界，也不是对所有 holonomy 构造的排除。

另证明任意固定多项式 differential weights 的相同结论，以及共同系数理想为单位、次数 d_n=o(n) 的多项式 weights 的同斜率结论。这给出一个实际设计约束：若仅靠这种同源 coefficient filtering 降低指数费用，滤波阶数必须与截断阶 n 同阶，或者改变系数格/非线性构造；固定或亚线性阶滤波不能完成它。

文献接口方面，CDT 作者当前全文的 Remark 8.2.42 确有数域版本，允许各嵌入不同覆盖。旧 N12-D 中未核实的接口可以接通；现有小覆盖仍不满足费用要求。该发现是文献核验，不冒称新定理。

## 1. 对象

令 s=√3，O_K=Z[s]，

x1=288−168s，A1=7+3s，B1=2+s，
x2=14310−8262s，A2=81+51s，B2=27+16s。

h_k=k³ binom(2k,k)² binom(3k,k)=k³(2k)!(3k)!/(k!)⁵。

对本原整数对 (a,b)（gcd(a,b)=1），定义

v_k=b(A1 k−B1)x1^k−a(A2 k−B2)x2^k，g_k=v_k/h_k，g(t)=Σ_(k≥1)g_k t^k。

这恰为原文 g=b(A1θ−B1)F(x1t)−a(A2θ−B2)F(x2t)。由 Sun–Zhou 的两个值恒等式，目标关系是 g(1)=0；本稿的分母结论不使用、也不否定该假设。

对一列 y_1,…,y_n∈K，定义真实共同分母理想

D_n(y)={z∈O_K : zy_k∈O_K，1≤k≤n}。

其在素理想𝔭的指数是 max_(1≤k≤n) max(0,−v_𝔭(y_k))。这是同一 global ideal，不在不同𝔭选择不同 global auxiliary。此定义允许为证明每个 local exponent 使用不同 k。

## 2. 显示上界，覆盖全部素数和高幂

记 L_m=lcm(1,…,m)。对每个 k≥1，

h_k | L_(3k)L_(2k)L_floor(3k/2)。 (2.1)

证明：对每一层 q=p^j，令 x={k/q}。h_k 的该层贡献是

3·1_(q|k)+floor(2x)+floor(3x)。

若 q≤k，此量≤3，而三个 LCM 在这一层皆贡献 1。若 q>k，贡献恰等于

1_(q≤3k)+1_(q≤2k)+1_(q≤3k/2)。

逐层相加即得 (2.1)。因为 v_k∈O_K，

(L_(3n)L_(2n)L_floor(3n/2)) O_K ⊂ D_n(g)，

log N D_n(g) ≤ 2[log L_(3n)+log L_(2n)+log L_floor(3n/2)] =13n+o(n)。 (2.2)

方向 (a,b) 的高度不会影响这个 upper bound，因为它只进入整 numerator。

## 3. 模素理想的连续非消失，不借助 period 共轭

### 引理 3.1：confluent exponential block

在域 F 中，取不同非零 α1,…,αr。取多项式 P_i∈F[T]，deg P_i≤d，且至少一个非零；若 char F=0 或 char F>d，则列

u_k=Σ_i P_i(k)α_i^k

不能在 r(d+1) 个连续整数处同时为零。

证明：它满足 characteristic polynomial ∏_i(E−α_i)^(d+1) 的 recurrence，常数项非零。所以一个全零 block 将向前、向后传播，得到全部整数 k 为零。对某个 P_i≠0，以 ∏_(j≠i)(E−α_j)^(d+1) 作用，留下 α_i^k Q(k)，其中 Q 与 P_i 同次数，最高项乘非零 ∏_(j≠i)(α_i−α_j)^(d+1)。再以 (E−α_i)^deg P_i 作用，得到非零常数乘 α_i^k；阶乘不因 characteristic>d 而消失，矛盾。这个证明在 residue field F_(p^f) 也成立，不要求 p split。

对本稿两底数可写出更具体的 certificate：行索引 k=m,…,m+2d+1，列为 (k^j x^k)_(j=0..d) 接 (k^j y^k)_(j=0..d)，其 determinant 精确为

(xy)^((d+1)m+d(d+1)/2) (y−x)^((d+1)²) · (∏_(j=0)^d j!)²。 (3.1)

这是标准 confluent Vandermonde 经 ordinary powers 到 falling factorials 的整三角换基所得，也可逐列用 (x∂x)^j 从 Vandermonde confluence 推导。d=1 给 (xy)^(2m+1)(y−x)^4。故在 p>d 且 x,y,x−y 为 unit 时 block matrix 可逆。该精确式由独立审阅者另行推导，与上面的 recurrence 证明互为核验。

实际数的范数为

N(x1)=−1728=−2⁶3³，N(x2)=−5832=−2³3⁶，
N(x1−x2)=77976=2³3³19²，N(B1)=1，
N(A2)=−1242，N(B2)=−39，gcd(1242,39)=3。

所以对 p∉{2,3,19}、任意𝔭|p，x1,x2 是两个不同的非零 residue，且实际两项 polynomial 不会同时成为零 polynomial：若 b不为0，第一项常数 bB1非零；若 b=0 mod𝔭，则 p|b，因 (a,b) 本原，a≠0 mod𝔭，且 A2、B2 至少一个为 unit。于是引理3.1给出：

任意四个连续 v_k 中，至少一个在𝔭处为 unit。 (3.2)

这是对任意本原 (a,b) 一致的 statement；没有假设 (a,b) 高度有界，也没有把指定实 period 关系作 Galois 传播。

## 4. 三个 moving-prime 区间和真实下界

设 p>sqrt(3n)，因此各 k≤n 的 factorial valuation 在 p 处只有第一层。只在 k<p 的区间取 k，则 p∤k，严格有

v_p(h_k)=floor(2k/p)+floor(3k/p)。

从而：

p/3≤k<p/2 时值为1；
p/2≤k<2p/3 时值为2；
2p/3≤k<p 时值为3。 (4.1)

取固定安全 margin 12。对充分大 n，且 p>max(sqrt(3n),30)、p∉{2,3,19}：

- p≤3n/2−12 时，[ceil(2p/3),min(p−1,n)] 至少含四个连续整数，故某项满足 v_𝔭(g_k)=−3
- 3n/2−12<p≤2n−12 时，[ceil(p/2),min(ceil(2p/3)−1,n)] 至少含四个连续整数，故某项满足 v_𝔭(g_k)=−2
- 2n−12<p≤3n−12 时，[ceil(p/3),min(ceil(p/2)−1,n)] 至少含四个连续整数，故某项满足 v_𝔭(g_k)=−1

前提 p>sqrt(3n) 及 p≠2,3 保证 p 在 K 中 unramified，所以 v_𝔭(h_k)=v_p(h_k)。每个𝔭可以选不同 k；这正是共同分母的定义。对每个 p，Σ_(𝔭|p)f_𝔭=2，因此

log N D_n(g) ≥ 2[θ(3n/2−12)+θ(2n−12)+θ(3n−12)−3θ(max(sqrt(3n),30))]−O(1)。 (4.2)

θ(X)=Σ_(p≤X)log p。用 PNT 得 13n+o(n)。联合 (2.2)：

THEOREM 4.3：log N D_n(g)=13n+o(n)。

上下界中的 o(n) 都与本原 (a,b) 无关。因此即使每阶选择不同本原 (a_n,b_n)，对该阶的前 n 项共同分母仍有同一一致渐近。此处并不把变动方向用作 Milnor 反证，只陈述更强算术性质。

## 5. 固定微分权重与亚线性阶的全阶扩充

保持 x1,x2，改用 v_(n,k)=P_(1,n)(k)x1^k+P_(2,n)(k)x2^k，其中 P_(i,n)∈O_K[T]，deg≤d_n。假设所有两个 polynomial 的 coefficients 所生成的 ideal 为 O_K（共同本原），且 d_n=o(n)。

令 R_n=2(d_n+1)，L_n^*=max(sqrt(3n),6R_n+6,30)。对于 p>L_n^*，char p>d_n，引理3.1保证每 R_n 个连续项有一个 unit。在(4.1)三个区间分别取一个长 R_n block。保守地只计

p≤(3/2)(n−R_n−2)，p≤2(n−R_n−2)，p≤3(n−R_n−2)

的三重/二重/一重层，即得到(4.2)的相同结构，仅用这些阈值替代原阈值、用 L_n^* 替代 cutoff。因 R_n=o(n)、L_n^*=o(n)，PNT仍给

log N D_n(v_(n,k)/h_k)=13n+o(n)。 (5.1)

全素数 upper bound (2.2)完全不变。无需控制 coefficients 高度；共同本原性确保每𝔭都至少一个 coefficient不消失。

若只有“把代数 coefficients 写成整基坐标后，全部整数坐标的 Z-gcd=1”，而不是 coefficients ideal=O_K，不能直接沿用该量词；例如单系数4+√3的坐标gcd为1，但在Norm=13的一侧素理想中消失。真正Z系数的全部系数gcd=1当然足够推出O_K理想本原。固定 polynomial weights 的 nonzero content 只涉及固定有限 primes，可另列坏集，从而仍得 (5.1)。

### 5.2 有效形式：亚线性滤波的费用节省至多次线性

记 D_n^safe=L_(3n)L_(2n)L_floor(3n/2)。存在绝对常数C（本稿固定x1,x2），使R=2(d+1)≤n/10时，上述共同本原weights满足

0 ≤ 2log D_n^safe−log N D_n ≤ C[√n log(3n)+R log(en/R)]。 (5.2)

证明不需短区间PNT。未被§5覆盖的p只在small-prime区p≤Y=max(√(3n),6R+6,30)，及三个terminal intervals，其长度O(R)、位置~n。small-prime部分由

Σ_(p≤Y) floor(log_p(3n))logp=Σ_(j≥1)θ(min(Y,(3n)^(1/j)))

和Chebyshev θ(x)=O(x)界为O(Y+√nlogn)。每个terminal interval可包在整数区间(N−H,N]，H=O(R)；它涉及的primes满足p>H，故其乘积整除binom(N,H)，其log≤Hlog(eN/H)=O(Rlog(en/R))。每层最多3，两个embeddings只改常数，给出(5.2)。固定度时error为O(√nlogn)，且对任意本原(a,b)一致。

因此即使不断增大weight polynomial，只要d=o(n)，节省仍是o(n)，因为(R/n)log(en/R)→0。此处全素数误差可控，不依赖coefficients高度、不依赖finite sampling。

## 6. 任意固定 LCM type 必须保留三层

对任意固定非零 actual g，假设存在固定整数 C≠0、固定 e≥0 和有限 nonnegative constants β1≥β2≥…≥βr，使对全部 k≥1

C·k^e ∏_j L_floor(βj k) · g_k ∈O_K。

则必要有

β1≥3，β2≥2，β3≥3/2（不足三列者补0），所以 Σβj≥13/2。 (6.1)

证明：令 p趋∞避开固定坏集。在 k=ceil(p/3),…,+3 的 block，有某 unit numerator，v_p(h_k)=1，且 p∤k。因此至少一个 LCM须含p，迫使 maxβj≥p/k→3。对 k=ceil(p/2),…,+3 重复，需两个 LCM含p，迫使β2≥2。对 k=ceil(2p/3),…,+3 重复，需三个 LCM含p，迫使β3≥3/2。所有 β固定，所以 p充分大时这些LCM不含p²；固定 C和 k^e都不能支付这三次检查的p层。

注意此结论比“共同前 n 项分母斜率13”强：它同时排除了用一个自由的 coefficient-index factor k^e 偷付三层 moving-prime费用。它不排除 genuinely finer、非这种 LCM product的 denominator profile。

## 7. 对原积分 J 的直接推论及准确停点

原 J(t)=∫_0^t g(v)/(1−v)dv，j_m=[t^m]J=(1/m)Σ_(k=1)^(m−1)g_k。于是

g_k=(k+1)j_(k+1)−k j_k。

所以 D_(n+1)(J) ⊂ D_n(g)，直接得到

13n+o(n) ≤ log N D_n(J) ≤15n+o(n)。 (7.1)

上界是原安全 L_n L_(3n)L_(2n)L_floor(3n/2)，下界只是包含关系；本稿没有证明 J 的 exact slope=15，也没有把 (7.1)转成某一个 j_n 的下界。

同样，对固定 F(x_it)、θF(x_it)、θ²F(x_it)，分子为 k^j x_i^k，使用一个 exponential block或直接选k<p可得真实共同分母斜率13。对固定 type C k^e ∏L_(βjk)，三层(6.1)仍必需。

J 本身也有同样的 fixed-type三层必要条件：若 j_k 有某 fixed type，使用 g_k=(k+1)j_(k+1)−k j_k。在§6三个 blocks内，k,k+1都与p互素；一个g_k的p层只能来自j_k或j_(k+1)。索引增加1不改变 p/k 的极限，故仍有β1≥3、β2≥2、β3≥3/2。

因此对于原自然八函数 (1, f1,θf1,θ²f1,f2,θf2,θ²f2,J)，若采用旧稿的 basic staircase denominator array，七个 nonconstant rows的row sum均≥13/2。即使不付J的额外积分层，最乐观basic fee也至少

τ ≥ (13/2)(3+5+7+9+11+13+15)/8² =819/128=6.3984375。 (7.2)

旧安全array给849/128；本稿没有认定849/128最优。(7.2)只针对basic staircase fee，不能冒充CDT所有finer denominator profiles/convexity refinements的普遍下界。

原八函数的换成不同 rational differential gauge、增加 low-denominator auxiliaries、改变 Apéry family、采用 linear-order或非线性 filtering、精细 adelic profile 都不在排除范围内。尤其不能把 germ coefficient理想 D_n 当成 MAIN 的 b_m(q)、Mellin的Γ/Δ或任何最终 HP线性形式的真实分母。

## 8. 数域 holonomy 来源修补与全纯化接通

直接核读 CDT 作者版 https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf ，Remark 8.2.42，印刷 p.144。该 Remark允许K[[x]]的K(x)-独立函数、每个σ:K→C各自的φσ及O_K numerator。它要求嵌入后的拉回在disk全纯；不能只引用旧N12-D的“亚纯”结论。充分前提包括平均log|φσ′(0)|>σ_m，维数界还使用全部σ的Bost–Charles能量与完整分母费用。本稿仅核读并引用此外部结果，没有自行重证或宣称满足其正预算。

### 8.1 明确共同清极点，不增加原LCM array

置 P(t)=∏_(i=1)^2(108−x_i t)²∈O_K[t]，P(0)=108⁴。把旧八函数全部同时乘P。它们仍在K(t)上线性无关，且保留各自的原LCM type：第n系数是固定有限个P_j f_(n−j)之和，而L_floor(β(n−j))整除L_floor(βn)；P_j皆整。本节用的是旧e=0的纯LCM array，没有引入新的n-dependent integer factor。

旧合法二次cover为T(w)=(a−bw²)/(1−w²)，中心r=√(a/b)，φρ(z)=T(r+ρz)，ρ<2r。a,b是相应embedding的两个finite branch values，且pole±1、另一个t=0 lift及坏t=1 lift均在旧稿已核域之外。只能使用该实际范围，不把其它sheet自动填入。

在t=a或b，原F有“解析函数+√(t−a)乘解析函数”的局部式（有限order-two monodromy，没有log）。因此θF最坏指数−1/2，θ²F最坏指数−3/2；二次pullback t−a~w²后，P提供至少w⁴，三类状态的拉回均全纯。J的微分为 g(T(w))T′(w)/(1−T(w))dw；在ramification点g至多w⁻¹、T′有一阶零，且a,b≠1，故无residue或log，J自身也可去。其它potential singularities已由ρ<2r的合法域排除。对每个ρ严格小于极限，稍放大disk仍可保持这一性质。

故乘P后的八函数在两套相应σ-cover上均全纯，满足Remark8.2.42的这一项确切要求。全过程只共轭Taylor coefficients，不共轭未知period值。

在所有p∤108处，前n项向量f↦Pf是lower-triangular O_(K,𝔭)-可逆变换，其diagonal为P(0)unit。因此共同germ denominator的这些local exponents不变。全纯化不会躲过§4–7的moving-prime费用。固定type的三层必要性还需如下prefix论证：取n_ℓ(p)=ceil(t_ℓp)+3<p（t_ℓ=1/3,1/2,2/3）；原g该prefix的共同分母至少含p^ℓ，乘P后仍然如此。若新系数有Ck^e∏L_floor(β_jk) type，则所有k≤n_ℓ的k^e都是unit，∏L_floor(β_jn_ℓ)便清掉整个prefix；每列至多付一层，故至少ℓ个β_j≥p/n_ℓ→1/t_ℓ。J使用多一个索引仍<p，同理成立。这只针对共同固定polynomial gauge。

### 8.2 已接通的范围和仍失败的费用

旧两套cover的平均log derivative上确界为0.436347405236…；它们的arithmetically meaningful对比对象现在可合法留在K的八维系统中，不必为了Q版定理膨胀为十五维。与此同时，自然germ三层必要费用仍为13/2；若用旧basic staircase预算，(7.2)已给6.3984375的下限。故这两套cover并不能靠同一numerator的自然隐藏约消达到正预算。

这里只说已显示的standard/基础array和这两套cover不赢；更强CDT profile、不同新覆盖、换Apéry family或其它非线性机制仍未被排除。特别不得把“数域Remark可以使用”写成“N12已证”。

版本核验：arXiv:2408.15403首投2024-08-27，v2为2024-09-16且目录页注明218页；本次实际读取作者URL的PDF为220页，故页码及Remark编号以作者版为准，不未经逐页核对把它标作arXiv v2。同作者ICM稿arXiv:2510.04156v1为2025-10-05，Theorem2.1只用于对照旧basic staircase fee的定义。

## 9. 来源与新旧边界

- 固定远端基线： https://github.com/proffitteoy/Lobachevsky/commit/00b5fa3a279ba3025a9fd231dde4c394580f24bb
- 原实际构造： `experiments/results/2026-09-23-n12-D/N12_BLOCKER_D_2026-09-23.md` §§1、5、8–10；原LCM整除复用并在§2重证
- 周期目标约化： `docs/N12_REDUCTION.md`；Sun–Zhou Theorem1.2(b)的引用本稿仅按当前仓库转述，未把该论文重新核验计作新工作
- 数域定理：CDT作者全文 Remark8.2.42，以及有关 denominator array和成本定义的 Theorems6.0.2、8.0.1

新增全阶数学是§3–7，不依赖有限数值。配套脚本只核对 algebraic norms、有限prime arithmetic、四项非消失和有限共同分母，不能充当全阶证明。

## 10. 独立审定补充：固定有理张成与 strong-σ 入口

独立审阅者另证明：若有限germ族Z_i通过固定K(t)系数仍张成原g，则任何覆盖Z_i的staircase LCM array，其最高行排序参数仍至少包含3、2、3/2，所以σ_m≥13/2。证明见 公开核验状态索引 §11：固定有理系数只损失有限prefix与固定坏素数，在三个n_ℓ(p)<p的prefix上仍不能用k^e付moving-prime层。这个补充只约束strong-σ版本入口，不给逐行τ或finer profile的普遍下界，也不排除换构造。
