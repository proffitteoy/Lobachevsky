# 同一 bisector 增量与固定素数公共 content 独立审读

2026-10-01。初审 BISECTOR_BETA_INCREMENT_CONTENT_ZH.md 的 SHA256 为 753338076a2e536fe84108dee816e7e239fd6a040e9b4f08493f1f8562952ddb。按审读意见仅修订 §7 的 analytic 引用与量词，修订终源 SHA256 为 0c1789adf84a7296712e58cf6700cd8ae96a847197ccd2d5b07905975eb2b6a1。正文 (0.1)–(6) 的同对象恒等式和固定素数结论通过；没有认证完整 Hankel 分母或比值 height。

基本族输入为 PRIMITIVE_BISECTOR_HERMITE_ZH.md，SHA256 f52266912bd9a77f0d1b6ab8f51282f81e31d1118efbf0e825070e6d7f52483a，及其 PRIMITIVE_BISECTOR_HERMITE_REVIEW_ZH.md。复核没有改动基本稿。

## 1. CRT 确实连接原 A_n，而非另造 Beta 序列

写 R=A^n f^(2n+1)𝒬。直接微分得 D(R)=−W^n𝒯_n(𝒬)。所以 W^(n+1)BP−W^nP=D(R)，对应的是原 normalized circle state 的下一阶。R 在 f=0 处消失，圆周 primitive 的端点条件和 mean 归一均保留；原二分量圈矩系统唯一性遂给 BS_n=S_(n+1)。D 在奇多项式上的 injectivity 也保证 primitive 与原构造相同。

独立改用 z=X²、𝒬=Xr(z) 重建三个 remainder 方程，系数矩阵的 determinant 为 16U²t²(U−4)³(t+1)。对于实际 0<U<4、t=2n+1≥1 不为零，因此 CRT 的存在唯一性包括 n=0。自然延拓 S₀=1、P₀=0、m=1 给 A₀=−1/2，与主稿和 analytic 稿一致。

## 2. 真实几何增量、常数及 denominator cancellation

以原角积分直接相减。径向 F_(m+3)−F_m 的有限和结合 dψ=sinθ·dw/(2q)，给 (1.2) 第一项的 −1/4；W^n=H_U^n/q^(3n)，m=3n+1，恰产生所写 q^j 与 Uq^(j−1)。

第二项由 D(R) 的角分部积分获得。使用 sinψ=Sw/√q、f=U(1−q)/q、𝒬=√U(q₁+q₃U/q+q₅U²/q²)/√q、dq=Vw·dw/2，sinθ 和 1−q 完全抵消，结果正是 −UV·w²(q₁q²+q₃Uq+q₅U²)/2。端点 f^(2n+1) 的零使与 log 的乘积消失，包括 n=0。

四个 Beta ratios 由 (n+1/2)_j/(3n+3/2)_j 直接给出。独立 z 变量脚本把 CRT 解代入上述幅度并收缩，逐项核准 N₀/(288H)、2N₂/(288H)，得到正文全部整数系数。所有 U、V 分母确在完整收缩行中消去，而非遗漏其成本。

进一步从基本族的原 primitive 与完整 A_n 积分公式独立计算，在 U=1,2,3、n=0,1,2,3 共 12 个增量精确核对成功；包含 −79/90−(−1/2)=−17/45 的规范校准。符号恒等式是主证据，有限数值核验仅为交叉检查。独立复算脚本与输出的来源指纹见本轮来源记录。

## 3. 精确 factorial valuations 与全部固定有限处

b_n 的 factorial 公式保留常数4和两项 offset。Legendre 的线性项相消至常数，其余为 digit sums，所以每个固定 p 都有双向 O_p(log(n+2))。具体使用 s₂(2n)=s₂(n)、s₂(6n+2)=s₂(3n+1) 得 v₂(b_n)=1−s₂(n)；使用 s₃(3n+1)=s₃(n)+1、s₃(6n+2)=s₃(2n)+2 得 v₃(b_n)=−s₃(2n)/2。后二式也对 n=0 成立。

基本族的 2T L_(2n)S_n 整性，加上 N₀,N₂∈Z[U,t]，直接给 (3.4)。在 v_𝔭(𝔭)=1 的规范下，rational b_n 贡献 e_𝔭v_p(b_n)。H 的固定次数线性因子、LCM 和固定 288·2T 均只付固定 𝔭 的 O(log n)。该结论逐个固定 𝔭 成立；没有把 O_p 常数或移动素数加总成全局 O(NlogN)。Δ² 的同一下界由非 Archimedean triangle inequality 和非负 c_𝔭 得到。

## 4. 两个 coefficients 的同一 quadratic content

固定 w 的有限和只增加固定 valuation 常数。整数首一 basis 的双边变换 determinant 为1，(0,j) 恰为 ΔA_w(j−1)，下右块恰为 Δ²A_w(i+j−2)。formal Ξ 仅占 (0,0)，因此 b_N 是所写 cofactor；估值时从未把未知 period 当成代数数。

对各 i≥1 的行和列分别计 c_𝔭(i−1)，总数为 c_𝔭(N−1)(N−2)。每个剩余 entry 的 valuation ≥−E_N，E_N=O(log(N+2))，包括固定 A_w(0)。Leibniz 展开分别给 a_N 的 −NE_N 与 b_N 的 −(N−1)E_N。无需 principal ideal 假设，也无需选全局 uniformizer。零 coefficient 采用 valuation=+∞，不妨碍下界；N=1 的空 minor 为1。

## 5. 全 M 的 conductor 分类

基本族的正实 norms 为 Φ_M(−1)、Φ_M(1)。当 M=2^k≥4，二者均为2；当 M=p^k、p 奇时分别为1、p；当 M=2p^k 时分别为p、1。其余 M≥3 二者均为1，因此相应代数整数为 units。后三种非平凡情形的底层实圆分域在对应 p 处只有一个素理想，totally ramified 且 residue degree1；M=2p^k 的域与 p^k 的域相同。

于是 norm=p 的 U 或 V 在这个唯一 prime 上恰有 valuation1，所有共轭亦然。c_𝔭 分别5、3、2，局部公共 coefficient ideal 的 leading log norm 贡献为5log2、3logp、2logp 乘 N²。固定 w、T 的分母不会改变 leading 项。这是 numerator content 的正贡献，绝非完整 coefficient pair 或最终比值的全局 height 已被控制。

## 6. 唯一修订及结论边界

原 §7 把 moment/atom/capacity 结论写成紧接局部计算的断言，但本稿自身没有建立真实 moment 表示。修订明确引用另行已审的 BISECTOR_HANKEL_ANALYTIC_ZH.md（SHA256 d4f2d0d5d7e35425db363b106ac1e434aadf331474c484bc5fee3e798df90b0b），并保留未移位 sanity 的正确量词：所有充分大 N，或已知代数 determinant 无条件非零的子列。

对增长移位另明确引用 BISECTOR_HANKEL_EXACT_JACOBI_OUTLIER_ZH.md（SHA256 92b39ac0abecc6abbd7705f45cc898cec55d9f1d5b1eec2e5b79bff381d2cd1b）：固定 M、固定非零有理 q、固定 K>K₀(M)，m_N=ceil(KN)，最终阈值可依赖 q、M、K，主项应为 F_K(λ)。没有把未移位 log(λ/4) 套到增长移位，也没有把任意 K-系数方向的局部结论无证扩大成所有方向的 analytic 非零结论。该引用仅说明依赖边界，本审稿不重审另两篇完整 analytic 定理。

通过范围：同一 A_n 的 exact Beta row、全部 U/V cancellation、精确2/3 valuations、每个固定 prime 的完整局部下界、coefficient pair 的共同 quadratic content、全 M 的 conductor 分类。仍未通过或声称：移动素数的完整 determinant 分母、b_N numerator 的全部大素数、完整 gcd 后的比值 height、任何原 period 关系反证。

状态终修：仅将正文首段“待审”改为已审状态及本审稿链接；已逐字比较其余正文不变。终源 SHA256 为 5dfa5885b23525233bb6774ea16aae525382e37d53c148960121c1847bdfb278。
