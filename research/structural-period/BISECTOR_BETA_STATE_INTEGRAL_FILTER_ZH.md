# 无 Hankel 逆的实际 Beta 两状态与整系数滤波接口

2026-10-01。已独立审读通过，范围见配套审读。全部符号沿用已审 bisector 基本族和精确 increment 稿。不是完整主猜想证明，也不把新接口称为已找到净量优势。

## 1. Beta 归一后，state transfer 的全部角参数分母消失

令 z_n=β_n(s₀(n),s₂(n))^t，z_0=(2,0)^t，V=4−U。前置 inverse CRT 给 s_(n+1)=B_n s_n（此处 B_n 是2×2矩阵，仅本节使用该字母）。阶乘约分精确给

β_(n+1)/β_n=U²V³(n+1)(2n+1)/[6(6n+5)(6n+7)]。

因此 z_(n+1)=R_n(U)z_n，R_n=A_n(U)/[12(6n+5)(6n+7)]，其中整数多项式矩阵各项为

A00=−U³(n+1)²+6U²(n+1)(2n+1)−U(48n²+90n+38)+64n²+128n+60；
A01=−2U[U²(n+1)+U(7n+6)−8n−10]；
A10=(U−1)(3n+4)[U(n+1)+8n+6]；
A11=U(3n+4)[U(9n+8)−2]。

所以 transfer 无 U、V 逆幂。所有 finite-prime 分母均在明示整数 12(6n+5)(6n+7) 中，不涉及任何 Hankel numerator。

精确 determinant 为

det R_n=U²V³(n+1)²(3n+2)(3n+4)/[48(6n+5)²(6n+7)²]。

这是实际 state，而不是通过拟合得到的 recurrence。独立符号复算的来源指纹见本轮来源记录；推导是把已给 inverse CRT 矩阵逐项乘上上面的 Beta ratio。

## 2. 完整 Beta scalar 的一个整性强化

令

b_n=4((2n)!)²(3n+1)!/[n!(6n+2)!]， β_n=U^(2n)V^(3n)b_n。

则对每个 n≥1，B_n:=1/b_n 是正整数，而且

B_n | lcm(1,…,6n+2)。 (B-int)

这里 B_n 是 scalar 整数，不是§1的临时 CRT 矩阵记号。

证明：对任意 prime power Q=p^e，n=qQ+r，0≤r<Q，Legendre 中每层的 factorial 差为

g_Q(r)=floor((6r+2)/Q)−floor((3r+1)/Q)−2floor(2r/Q)。

若 Q 为奇数，则 r<Q/2 时 (3r+1)/Q<3/2，g_Q∈{0,1}；r≥Q/2 时 (3r+1)/Q∈[3/2,3)，再减2，仍为{0,1}。2处不使用上述分层断言，而直接使用既有 v₂(b_n)=1−s₂(n)，故 v₂(B_n)=s₂(n)−1≥0，且≤floor(log₂(6n+2))。

对奇p，超过6n+2的 Q 层为0，所以0≤v_p(B_n)≤floor(log_p(6n+2))。结合dyadic式，即证(B-int)。n=0单独为b_0=2，不适用整数倒数。

于是实际 state 的完整分母有

2T L_(2n) B_n z_n∈O_K²，

而保留完整向量中的 U^(2n)V^(3n) 正 content。此界不以孤立 Beta 代替原 A_n。

## 3. 所有 period-preserving integral filters 的 exact state 表达

固定 m,d，任取 c_0,…,c_d∈O_K、Σc_j=1。定义 tails

t_k=Σ_(j=k+1)^d c_j∈O_K，0≤k<d。

精确 summation by parts 给

Σ_(j=0)^d c_j J_(m+j)=J_m+Σ_(k=0)^(d−1)t_k ΔJ_(m+k)。 (F)

反之任意 integral tails 给 c_0=1−t_0、c_j=t_(j−1)−t_j、c_d=t_(d−1)，故这是完整参数化，不是挑选的一小类平方滤波。它允许d增长。

由前置精确增量行 η_n（ΔA_n=η_n z_n），(F)变为

Xi+A_m+W_(m,d)z_m，
W_(m,d)=Σ_(k=0)^(d−1)t_k η_(m+k)R_(m+k−1)…R_m。

空乘积为I。此表达从头到尾只乘2×2矩阵，没有逆 Hankel、没有未知 determinant numerator primes。

## 4. 有限处的完整账目，以及仍需证明的 cancellation

直接矩阵表达的一个共同分母为

E_(m,d)=lcm_(0≤k<d)[288H(2(m+k)+1)·∏_(i=m)^(m+k−1)12(6i+5)(6i+7)]，

其中H(t)=t(t+1)(3t+1)(3t+2)(3t+4)(3t+5)。于是 E_(m,d)W_(m,d)∈O_K²。该分母只由显示的 linear integer factors 组成；不能把它误说成小height，因为乘积可能付出阶乘级成本。

另一方面同一实际 output 是 integral coefficients 的原 moments 组合，所以基本稿的更强共同格仍给

D_(m+d)·[A_m+W_(m,d)z_m]∈O_K，
D_r=2T L_(3r+1)L_(6r+1)。

这两条都是完整分母界；前者展示 recurrence 确无新 cofactor primes，后者避免把中间 transfer 的阶乘代价当作不可避免。新的 arithmetic cancellation 若存在，必须在同一个 scalar A_m+Wz_m 内证明，不能分别剥去 z_m content 后宣称已取消 A_m 的移动层。

## 5. 与 Eskandari 机制的严格区分

Eskandari arXiv:2609.26354v1 §2 的改进来自原 Rivoal–Zudilin forms 含指数级16^n denominator，filter coefficients 的16^j恰取消新增指数。这一来源在本族不存在：基本稿对每个固定p已给 v_p(D_n)=O(log n)。因此任意固定有限prime集合可从该显示格中节约的log成本仅O(log n)，不可能提供正线性n的改进。

本族仍可能有 moving-prime cancellation，且§3提供了不经C逆的 exact接口来寻找它；目前尚未找到 integral tails t_k，使 actual scalar denominator 相比D_(m+d)获得足够的全prime改进并同时保持最终非零与全部嵌入净量优势。

## 阅读导航

[独立审读与准确范围](BISECTOR_BETA_STATE_INTEGRAL_FILTER_REVIEW_ZH.md)；[本轮当前结论](ACTIVE_PROOF_MAP_ZH.md#7-r28实际算术接口与完整三段词分类)。
