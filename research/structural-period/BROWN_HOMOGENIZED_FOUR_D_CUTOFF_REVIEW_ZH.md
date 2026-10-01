# 齐次化 p>4D cutoff 的全结构审定

2026-10-01。结论：通过；冻结原稿保持不变。

源：`BROWN_HOMOGENIZED_FOUR_D_CUTOFF_ZH.md`。
SHA256：`4a065a82d4c0e9fc0752f0b98c150a7f46285474e1b575b6b3f822294b0342ff`。

## 1. 有效pole的实际tensor residue

t≤2D<p使完整有效pole降阶中的L_t分母均为单位。J≥D保证chord quotient合法，degree≤2m−2<p²，所以每个boundary integral最多一层p，对p²顶层没有贡献。由此实际A的顶层严格分离为径向K乘simple-pole scalar Λ_n。这一步直接作用于原entry，不使用任何entrywise逆算子rank推断。

p²>2m+2是本稿有限参数结论的明确条件；固定L、κ后m=O(D)，故它才对所有充分大D的p>4D自动成立。不能把κ随D任意增长时仍使用相同渐近。

## 2. harmonic-Lucas全部carry情况

所有mode的degree仍为2m。k=Ld不被p整除时，原harmonic primitive与Euler-chord exact-derivative证明只需2m<p²：可能的径向p分母所伴chord polynomial在模p下为精确导数，全部v^(ap−1)系数消失。因此仅d=pℓ存活。

写n=ap+r，0≤r<p。Ln≤m<p²/2确保2a<p。若2r≥p，binom(2n,n+pℓ)的低digit为binom(2r−p,r)=0；若2r<p，则是binom(2a,a+ℓ)binom(2r,r)。这包括n≥p及2n低digit进位，没有只证明旧n<p情形。

每个保留mode是固定m、k=pLℓ的实际homogeneous harmonic remainder，与r无关；因此Γ_a的定义确只依赖a、m、p和原q。central部分用同一原scalar remainder，非中央部分为实际代数项，不引入未知实period。

全部n的区间长度2D<p/2，相邻非零Lucas blocks最近的两个整数点距离(p+1)/2，所以最多遇到一个非零block。binom(2a,a)因2a<p为单位。于是整个angular矩阵T_p=η_pH，继而p²Ã=η_pB̃。

η_p可为零且其状态可因𝔭而异；本稿安全upper不需要任何非零分布。只有旧p>4(J+D)区间继续使用已知χ_h，不能把更宽区间的η_p一概替成固定c_h。

## 3. angular完整Smith，而不仅determinant

r₀≤e时，2D<p/2保证区间不跨p。非满秩情形的非零支持是j+l≤e−r₀，给上角反三角块，边界central binomial非零；其单位minor给rank=min(s,e−r₀+1)。达到s的情形也由det valuation零确认。

r₀>e时，跨p前全零；跨后支持j+l≥p−r₀，得到下角反三角块及rank=min(s,max(0,r₀+2D−p+1))。全部边界minor为单位。

Selberg determinant里的固定小factorial在p>4D处为单位，其余factorial arguments<p²，故p估值只需一次floor。n₀=2J的高digit在分子与两个分母中精确相消，得到正文(5)。

r₀≤e时该和恰等于s−k_H。r₀>e时令c=p−r₀：分子的跨p指示与第一个分母抵消，每项剩1−1_(i≥c−D)，亦给s−k_H。这包括完全不跨p及full-rank的端点。

模p rank说明恰有s−k_H个正Smith指数；det总估值也恰为该数，所以这些指数全部为1。这个结合才证明完整0/1 profile，没有把可能不整的Jacobi变换当成p整等价。

## 4. radial tensor及stack上界

原radial定理在p>2D适用；p²>2m+2保证每个root因子的非零估值为1。两个真实DVR Smith分解作Kronecker积，指数相加，得到正文0/1/2 multiplicities。特别可能存在指数2，不能沿用旧“正tail至多1”。

p²A reduction rank在η单位时为ρ=k_Kk_H，η=0时为0。其余指数至少−1，故忽略对upper有利的正内容后，g≤N+ρ始终有效；η=0其实有更强g≤N，但本稿未利用未知零状态。没有假设A₁可逆。

当2(J+D)<p≤4J时，2J<p且2J>(p−1)/2，而2J+2D<p，全部angular moments落在零block；因此确无−2层。区间在J=D时为空，其余长度2(J−D)，没有倒置边界。

## 5. 全有限位账本与确切节省

k_K/s的极限为R_κ(u)；由两种angular rank公式直接缩放得到A_κ(u)，其中单位数的离散误差为O(1/D)。固定κ下carry/root端点有限，可按分段PNT处理；η状态未知不妨碍使用统一upper。

p≤4D继续由同一实际entry的C L_mL_(2m)清除，第一次prime层付8r_fieldD³。高prime powers总对数为o(D)，乘N仍o(D³)；固定导子、ramification及C成本都只进入这一band与低阶项。p>2m时A整且B单位，无隐藏费用。

所以小band的8、过渡band的(a₀−4)+∫RA、旧大band的(2μ−a₀)+Σχ_hA_h相加，常数确为2μ+4，得到正文(10)。这是全部有限位的Γ上界，不只是p>4D窗口的节省。

与旧upper相减为r_field∫₄^a₀(1−RA)。在子区间(2κ+2,4κ+4)，因u>2κ而r(u)=2κ：A先在长度2κ−2区间为0，随后宽2从0线性增至1，再为1。故∫(1−A)=2κ−1；R≤1给所列下界，包括κ=1的三角面积1。

这是真实同对象certificate的严格改进，但不证明最终参数可行。旧saving-limit的p≤4(J+D)费用已被改变，不能直接套到此新upper。

## 6. 独立精确核算

独立精确核算（辅助脚本及输出指纹见本轮来源记录；不作为正文证明的额外前提）验证294个合法prime参数：

- 实际integer Hankel矩阵的有限域rank与精确det valuation，交叉确认angular0/1 profile
- 实际radial矩阵的rank与det valuation
- angular interval的单非零block、完整带不同mode权重的Lucas恒等式及scalar alignment

其中95例的初始angular n≥p，明确覆盖旧窗口没有的高digit及carry。另精确积分确认2κ−1节省系数。mode权重测试仅检查Lucas线性恒等式；actual harmonic residue的识别依赖上面的全参数证明，没有用测试权重冒充原q。
