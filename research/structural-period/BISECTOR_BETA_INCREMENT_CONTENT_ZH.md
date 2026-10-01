# 同一 bisector 增量的精确 Beta 行与 Hankel 固定素数公共 content

2026-10-01。已通过独立审定，见 [BISECTOR_BETA_INCREMENT_CONTENT_REVIEW_ZH.md](BISECTOR_BETA_INCREMENT_CONTENT_REVIEW_ZH.md)。前置为本目录已审基本稿；这里计算同一原A_n的真实增量，不以孤立Beta因子冒充完整分母。结果是若干固定ramified primes的正numerator content，尚非完整Hankel分母预算。

## 0. 范围与主要结果

U=2+2cosθ，V=4−U，f=X²−U，A=4−X²，W=Af²，m=3n+1。记原S_n=s₀(n)+s₂(n)X²，Jn=Ξ+A_n。自然n=0固定分支为P₀=0、Q₀=S₀=1、m=1，所以A₀=−1/2；以下所有增量对n≥0成立，采用L₀=1。

令t=2n+1，

H(t)=t(t+1)(3t+1)(3t+2)(3t+4)(3t+5)。

本稿给出显式整数polynomials N₀(U,t)、N₂(U,t)，使

ΔA_n=ΔJ_n=β_n(U)[N₀(U,t)s₀(n)+2N₂(U,t)s₂(n)]/[288H(t)]。 (0.1)

重要的是这里没有U或V的分母，尽管未收缩inverse CRT自身有U²V³分母。所有固定prime的估计必须作用于完整右侧。

由此，在K的任一prime ideal 𝔭上，

v_𝔭(ΔA_n)≥n[2v_𝔭(U)+3v_𝔭(V)]−O_(M,𝔭)(log(n+2))。 (0.2)

进而，Hankel determinant的两个period coefficients同时具有quadratic固定prime content。对prime-power导子，leading norm-content分别为：M=2^k时5log2；M=p^k、p odd时3logp；M=2p^k、p odd时2logp。它们乘N²，误差O(NlogN)。这不是消掉一个scalar后免费改善全norm；完整其它prime账目仍需证明。

## 1. inverse circle CRT与同一角分部积分

对任意偶P=p₀+p₂X²，定义唯一奇polynomial𝒬=q₁X+q₃X³+q₅X⁵，使

P−𝒯_n(𝒬) divisible by W，
𝒯_n(𝒬)=Af𝒬′+tX(U+8−3X²)𝒬。

商BP=(P−𝒯_n𝒬)/W是原圈inverse contiguity A_+^−1作用于P的结果。这是原constant/rank2圈状态，不增维。

写q(w)=(U+Vw²)/4，κ=U²V³/16，H_U(w)=κw²(1−w²)²，β_n=∫_(-1)^1H_U^n dw。原geometry的increment恰为

V_(n+1)(BP)−V_n(P)=∫_(-1)^1 H_U(w)^n a_P(n,w)dw， (1.1)

其中

a_P=−¼Σ_(j=1)^3 [p₀q^j+p₂Uq^(j−1)]/(m+j)
−(UV/2)w²[q₁q²+q₃Uq+q₅U²]。 (1.2)

**常数核验。** 从Jnew−Jold写成P乘F_(m+3)−F_m，再减𝒯_n(𝒬)乘F_(m+3)。前项用dψ=(sinθ)/(2q)dw给−1/4。后项角分部积分中√A=2Sw/√q、f=U(1−q)/q，原1−q完全抵消；𝒬奇又给√U=2C，与1/sinθ=1/(2CS)抵消，最终正是−UV/2。端点f零乘log严格消失。

(1.2)为even degree≤6 polynomial。没有q-pole、half-angle扩域或未记录的vertex ideal。

## 2. exact Beta contraction与两个显式整数分子

Beta moments给

E_n(1)=1，E_n(w²)=1/3，
E_n(w⁴)=(t+2)/[3(3t+2)]，
E_n(w⁶)=(t+2)(t+4)/[3(3t+2)(3t+4)]，

其中E_n(P)=β_n^−1∫H_U^n P。

把唯一CRT解代入(1.2)，逐even coefficient用这四项收缩，得到(0.1)。可把整数分子紧凑写为

N₀=
3t(t+1)³(3t+1)U³
−8t(t+1)(3t+1)(9t²+18t+10)U²
−2t(891t⁴+3699t³+5223t²+2965t+630)U
−8(207t⁵+1176t⁴+2523t³+2434t²+980t+120)，

N₂=
6t(t+1)²(3t+1)U³
−t(3t+1)(243t³+840t²+927t+310)U²
−4(729t⁵+3384t⁴+5781t³+4446t²+1460t+120)U。 (2.1)

这是全U、全n的rational-function恒等式。验证只需：将𝒯_n的remainder modulo W的X⁰,X²,X⁴三个coefficients置为p₀,p₂,0；解三个线性方程；代(1.2)；用上述四个Beta ratios。已用独立符号脚本完整重算，来源指纹见本轮来源记录。

未收缩CRT解的共同分母含4U²(U−4)³t(t+1)，但(2.1)表明收缩后所有U、V分母都取消。不能先独立预算这两个固定ideal的逆幂。

作为常数sanity check，n=0、U=2时S₀=1，(0.1)给ηS=−17/90、β₀=2，故ΔA₀=−17/45。与基本稿精确A₀=−1/2、A₁=−79/90吻合。

## 3. 完整Beta与S系数的local账目

基本稿已证

β_n=U^(2n)V^(3n)b_n，
b_n=4((2n)!)²(3n+1)!/[n!(6n+2)!]，
2T L_(2n)S_n∈O_K[X]，T=2M。 (3.1)

对每个rational prime p，b_n的精确valuation为

v_p(b_n)=v_p(4)+2v_p((2n)!)+v_p((3n+1)!)−v_p(n!)−v_p((6n+2)!)。 (3.2)

Legendre公式的linear n项相消，剩下digit sums与常数。因此对每个固定p，v_p(b_n)=O_p(log(n+2))，包括上下两界。特别

v₂(b_n)=1−s₂(n)，
v₃(b_n)=−s₃(2n)/2。 (3.3)

这两式都保留了常数4及3n+1、6n+2的真实offset。

由N₀,N₂∈Z[U,t]及U∈O_K，完整(0.1)给严格下界

v_𝔭(ΔA_n)≥2n v_𝔭(U)+3n v_𝔭(V)
+e_𝔭 v_p(b_n)−v_𝔭(288H(2n+1)·2T L_(2n))。 (3.4)

右侧其它项对固定𝔭都O(log(n+2))，故(0.2)成立。Δ²A_n=ΔA_(n+1)−ΔA_n满足同一leading lower bound。

这里只在固定𝔭上使用O(logn)。这些n-polynomial denominators含移动primes，绝不能把逐entry的O(logn)全局height直接乘成一个已证O(NlogN) Hankel分母结论；完整移动prime determinant budget仍未处理。

## 4. 任意固定原域方向和unimodular rank1定位

令A_w(n)=Σ_a w_a A_n(U_a)，w_a∈K固定，非零方向可取w_a=q_aν_a。固定𝔭后取

c_𝔭=min_(w_a≠0){2v_𝔭(U_a)+3v_𝔭(V_a)}≥0。

有限求和和固定w分母只改O(logn)常数，所以

v_𝔭(ΔA_w(n)), v_𝔭(Δ²A_w(n))≥c_𝔭 n−O(log(n+2))。 (4.1)

定义a_N,b_N∈K由

det_(0≤i,j<N)[A_w(i+j)+Ξ]=a_N+b_NΞ。

等式对formal variable Ξ严格成立，因为其coefficient matrix是rank1 ones。用整数首一basis

1，(x−1)，(x−1)x，…，(x−1)x^(N−2)

同时变行列，矩阵transform determinant为1，得到

(0,0)=A_w(0)+Ξ，
(0,j)=ΔA_w(j−1)，
(i,j)=Δ²A_w(i+j−2)，i,j≥1。

因此

a_N=det H_N(A_w)，b_N=det H_(N−1)(Δ²A_w)。 (4.2)

没有改period normalization，也没有将unknown Ξ当作代数number参与finite-place估计。

## 5. 两个coefficients共同的quadratic content

对固定N，将(4.1)的log误差统一控制为E_N=O(log(N+2))，覆盖0≤n≤2N。给第i行、第i列（i≥1）分别记factor valuation c_𝔭(i−1)，第0行列记0。

每个transformed a_N entry减去这些行列valuations后均≥−E_N；A_w(0)的固定valuation也可吸收。取determinant得

v_𝔭(a_N)≥c_𝔭(N−1)(N−2)−N E_N。

b_N是下右块，完全同样给

v_𝔭(b_N)≥c_𝔭(N−1)(N−2)−(N−1)E_N。

所以完整coefficient pair的local content满足

min{v_𝔭(a_N),v_𝔭(b_N)}
≥c_𝔭(N−1)(N−2)−O(NlogN)。 (5.1)

可在local DVR中选uniformizer说明行列factor；本质是valuation不等式，不要求该prime ideal在global ring里选到原域的某个方便generator。其余primes的denominators暂未清除，这仍是精确fractional coefficient ideal的local断言。

## 6. 圆分导子的固定prime常数

基本稿给N_K/Q(U_a)=Φ_M(−1)、N_K/Q(V_a)=Φ_M(1)。只有下列prime-power情况出现非unit；相应conductor prime在实圆分域中totally ramified，Norm𝔭=p，所以norm值p迫每个相应U_a或V_a的v_𝔭恰为1。

- M=2^k≥4：U_a,V_a均在唯一2-prime有valuation1，c_𝔭=5；(5.1)的leading norm-content为5log2·N²
- M=p^k，p odd：V_a valuation1而U_a为unit，c_𝔭=3；leading为3logp·N²
- M=2p^k，p odd：U_a valuation1而V_a为unit，c_𝔭=2；leading为2logp·N²
- 其它M：U_a,V_a全为units，本机制不给固定prime的positive N²项

固定w分母和T只影响O(NlogN)。这些是numerator公共content的正项，不是应额外乘入共同分母的坏成本。

## 7. 与Hankel分析及下一缺口

本稿的增量恒等式和固定prime公共content完全不依赖原period关系。rank1行列变换本身只证明(4.2)，不能单独推出任何capacity渐近。对于原非零有理方向w_a=q_aν_a，实际紧支撑分布及δ₁原子表示、全部嵌入的未移位N²容量上界，另见 [Hankel analytic稿 §§1–7](BISECTOR_HANKEL_ANALYTIC_ZH.md)及其独立审稿；这些不是本稿局部估值的推论。该稿的无条件矛盾sanity仅针对所有充分大N，或一条已知detH_N(A_w)无条件非零的子列上的完整严格负leading预算；不能把这个margin冒充关系假设的收益。

若使用随N增长的移位m_N=ceil(KN)，必须另用 [精确Jacobi outlier稿 §§0、5](BISECTOR_HANKEL_EXACT_JACOBI_OUTLIER_ZH.md)的量词：固定M、固定非零有理q、固定K>K₀(M)，充分大N的阈值可依赖q、M、K。其移位N²主项是F_K(λ)，不应直接沿用未移位log(λ/4)；q不随N变化。本文(4.2)–(5.1)陈述的是未移位矩阵，没有自行证明移位analytic定理。

本稿的公共content必须与其余所有primes、完整a_N/b_N比例、全部embeddings一同计算。它可能是精确cofactor归一或低阶账目的实质输入，但不能因为局部找到5log2 N²就免费宣布Hankel净量获胜。

下一项是对(0.1)的真实moving-prime整格和(4.2)矩阵content作全阶分析，或在已认证公共content消去leading后研究O(NlogN)、O(N)项。主猜想、Catalan irrationality和任何完整Hankel反证均未由本稿得到。

## 阅读导航

[独立审读与准确范围](BISECTOR_BETA_INCREMENT_CONTENT_REVIEW_ZH.md)；[本轮当前结论](ACTIVE_PROOF_MAP_ZH.md#7-r28实际算术接口与完整三段词分类)。
