# 固定 degree-2 bisector Hermite 族独立审读

2026-10-01。审读源 PRIMITIVE_BISECTOR_HERMITE_ZH.md，SHA256 645ff82dcfc968cb2b07f0151c5ad2fec32a1dabf637dc803e7859d7b633b08e；仅首段状态与审稿链接终修后的源 f52266912bd9a77f0d1b6ab8f51282f81e31d1118efbf0e825070e6d7f52483a 已读回核准。全M基本同对象结论通过；Hankel 后续不包含在此审稿。

## 1. 同一系数格与原 period

独立在 Laurent 坐标核验 D(P)=z·d[(z−z^(-1))P]/dz，代入两份截断 log 得正文(1.1)。T=2M 偶数使整个 μ_T 网格都适用，并保证 inverse symmetry 与 X 的奇性。除 z−z^(-1) 的整 Laurent 性及 Z[X] 对称基不添分母。

对 monic modulus (X²−U)^(2n+1)(X²−4)^n 取余，D 作用恰保留所需内点2n阶与端点n阶，次数给 W_U^n S_n、S_n 偶且 degree≤2。两个 successive monic/unit-leading 除法均保持 2T L_(2n) 的完整整数格。M 奇、a 偶的非 primitive-2M 端点没有遗漏。

旋转后 simplex 的 x²、y² 和 r² 都由 U、V、c 表示于原 K。角 primitive 在两端消失，mean coefficient 为1。直接重新做角分部积分，得到与(3.2)相同的两项：第一项来自 F_m−F_0，第二项中半角及 sinθ 归一恰全部抵消。R_n 的两个端点为0，除 v(1−v) 后仍是同域多项式，不含新的 vertex 理想。

作为独立规范校验，n=1、M=4 的精确余项为 −79/90；直接积分同一新 Q_n、m=4 得 J_1=G−79/90，与原 Cl₂/sinθ 基准相符。此校验不代替前面的全参数推导。

## 2. 所有有限处与共轭

被积多项式次数界是2m−2；系数格、1/j 和 polynomial integration 共同由 2T L_m L_(2m−1) 清除。2处指数与其它素数同时计入，没有隐藏的半角指数代价。这只是显示格，未认证最小理想。

同一个 rational 全网格源、同一个 monic remainder 与代数余项公式给 σA_n(U)=A_n(Uσ)。其它嵌入的 period 是各自真实几何分解，未由指定嵌入的零关系作非法共轭。

## 3. 实际小量与非零首阶

独立代入旋转弦 x=C、y=Sw，得到 H_U=U²V³ w²(1−w²)²/16，最大值 U²V³/108、两个镜像极值及 curvature18 均正确。圈中央和外部两峰分别4U²、4V³/27；triangle 最大点的 z*=6U/(U+2) 严格在0与外峰位置之间。

因此实际二分量 Lagrange 解的 dominant 振幅在两种分支都正且非零。radial endpoint、angular Gaussian 与 circle inverse mass 的 n 幂合为 n^(-1)，常数为 π 乘正代数数。U=1 的 M3 特例用常数 S_n 单独处理，固定 m=3n+1 的额外径向规范没有被忽略。

真实率 λ=max(U²/16,V³/432) 属于[1/16,1)，不是绝对值估计。跨分支 equality 的数域 norm 必给 3^(3h)Φ_M(−1)²=Φ_M(1)³；圆分值分类只留单角 M3。故全部M的不同本原上半角 rates 两两不同，任意固定非零有理方向有唯一最大率项，最终非零。

## 4. Beta 接口与边界

whole-domain 反射去掉 odd moments。Beta ratio、j=1 的1/3、duplication 式(9.1)与 β_n/τ_n=4/binom(6n+2,3n+1) 均独立核准。scalar factorial 部分的2进赋值为1−s₂(n)，但 U、V 的理想幂仍须保留。degree≤7 的一般 increment 在新对称弦上取 even 部分后至多degree6，确可由 j≤3 的 Beta ratios 约化；这不是旧 generic ordinary GL 族。

所得新族对所有M提供原 period coefficient1、最终非零小量、原K余项及 bounded conjugates。显示格成本9h尚不能给负范数净量；没有证明实际 content、Hankel 阈值或主猜想。也不能把新族的结果回填成旧固定阶滤波的成功。
