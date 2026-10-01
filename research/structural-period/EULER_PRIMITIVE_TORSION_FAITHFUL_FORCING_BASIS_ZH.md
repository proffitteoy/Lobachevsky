# 原 weight-3 forcing 的忠实 primitive-torsion 模型与有理下降

2026-10-01 04:05 UTC。已独立审读通过；support独立性的使用须保持本稿的canonical奇系数范围。此稿不改变原输入、Taylor域或分母规范。

## 0. 精确结论

令L≥3，p=(a/L,b/L)，定义归一化additive格点式

A_p(τ)=1/(4π³i) Σ'_(m,n) e(ma/L+nb/L)/(mτ+n)³。        (0.1)

每个和绝对收敛。取primitive指标 gcd(a,b,L)=1，并模奇性A_(−p)=−A_p任选一半。

**结论：**这些A_p在C上线性独立，且张成全部level L additive torsion weight-3格点式。所有非primitive A_p均可通过精确distribution关系**在Q上**写成它们的组合。因此这里确是忠实基，不是未经证明的自由符号模型。

与原Eichler输入的连接为

L₂(H E_p)=4 A_p/[(1−x)H³]，x=λ(τ)，H=θ₃²。           (0.2)

右侧公共非零因子保持全部线性关系，因此同一primitive基给实际原forcing的忠实ambient模型。原canonical循环模块W只是其中一个不变子空间，不声称W等于整个ambient。

## 1. 原输入的精确归一化，不仅泛称Eisenstein

沿用REPORT §6：q=e^(2πiτ)，0<b/L<1时

F_p=Σ_(m≥1)[e(ma/L)q^(m(1−b/L))−e(−ma/L)q^(mb/L)]/[m²(1−q^m)]，
E_p=F_p−(2π²/3)B₃(b/L)τ²。

b=0采用同稿轴定义。Lipschitz求和给(0.1)的正频部分

Σ_(m≥1,j≥0)[ e(ma/L)(j+1−b/L)²q^(m(j+1−b/L))
            −e(−ma/L)(j+b/L)²q^(m(j+b/L)) ]，

constant为B₃(b/L)/3。逐项两次τ微分遂精确给

E_p''(τ)=−4π² A_p(τ)。                              (1.1)

核常数：Σ_(n≠0)e(nb/L)/n³=(4π³i/3)B₃(b/L)，与quadratic correction的二阶导数−(4π²/3)B₃(b/L)吻合。

原Legendre算子为L₂=Θ²−x(Θ+1/2)²。H、τH是其齐次解，且

dx/dτ=πi x(1−x)H²。

对任意G直接chain rule（G'项因H、τH均齐次而消失）给

L₂(HG)=−G''/[π²(1−x)H³]。

代(1.1)得到(0.2)。特别该映射无额外p依赖常数，不会把不同torsion方向重标成不明数域。

A_p的q^(1/L) Fourier系数在Q(ζ_L)，constant在Q；公共theta/λ因子有有理nome展开。选择x-Puiseux参数时可能引入坐标根的有限代数扩张，但这不改变原指定canonical普通Taylor系数域。

## 2. primary source所核的基础范围

已直接读取S. Sahu，*A note on the spaces of Eisenstein series on general congruence subgroups of SL₂(Z)*，arXiv:2312.10627v2，§2.1 Proposition2.1、§2.2(2.3),(2.7)、§2.3 Construction2.4及§7.1：

https://arxiv.org/html/2312.10627v2

其primitive gcd-one residue Eisenstein基按Γ(L) cusps modulo±参数化，odd weight须L≥3；constant-term的符号及regular-cusp限制明确。下面给针对本项目additive归一化的独立完整推导，而不把原文的residue基误认成additive基。

## 3. 全部additive空间的维数，含正确odd字符与cusp计数

暂忽略公共归一化4π³i。对v∈(Z/L)²定义residue-class格点和

G_v=Σ'_(m,n)≡v (mτ+n)^(-3)，
C_v=Σ_(gcd(m,n)=1,(m,n)≡v) (mτ+n)^(-3)，v primitive。

它们均有G_(−v)=−G_v、C_(−v)=−C_v。有限离散Fourier变换在**所有**residue指标上可逆，所以全部additive A_p与全部G_v有相同C线性包。

每个非零整数pair唯一写为正gcd d乘primitive integer pair。因此任意G_v是有限个C_w的组合，其系数是绝对收敛的Σd^(-3)；精确地按 d w≡v modL 分组即可。对primitive v，只有(d,L)=1能出现，故

G_v=Σ_(d≥1,(d,L)=1) d^(-3) C_(d⁻¹v)。              (3.1)

在unit-scalar action的奇字符分量χ(−1)=−1上，该有限卷积的eigenvalue为L(3,χ)或L(3,χ̄)，依选择χ/χ⁻¹标记而定。它非零，因为Re3>1的绝对Euler乘积非零；imprimitive Dirichlet字符同样有非零Euler factors。这里只分解已知有限单位群表示，不作用于任何未知η关系。

因此primitive G_v与primitive C_v的跨度相同。C_v在某个cusp取constant时，仅对应的primitive residue pair ±v有非零constant，符号为odd parity；其余为0。故任选±代表后的C_v线性独立。

对L≥3，primitive residue pair无自反±轨道。Γ(L)不含−I，也不含任何共轭负parabolic −T^h，因为其对角modL要求−1≡1，会迫L|2。因此全部cusps regular，数目恰

D_L=(L²/2)∏_(p|L)(1−p^(-2))。

可直接用primitive pairs modulo±计数，无需混用Γ₁或Γ₀的cusp公式。L=1,2的odd空间为0，明确排除；项目L=2M≥6没有这些边界例外。

所以全部additive空间的复维数恰D_L。接下来证明primitive additive A_p已张成这个空间，才可推出它们独立。

## 4. distribution系数恰为p，及有理primitive消元

对素数p|L和可被p整除的向量a modL，有限Fourier正交性直接给

Σ_(pu=a) A_u=p^(-1)A_a，
即 A_a=p Σ_(pu=a) A_u。                            (4.1)

原因：对固定lattice pair，p²个preimages求和仅保留m,n同时被p整除；分母贡献p^(-3)，所以总系数p²p^(-3)=p^(-1)。不得把该式误写成p²、p³或weight-2 distribution。

写p^e||L。若a的两个局部坐标共同p-adic valuation为r，0<r<e，则所有preimages共同valuation恰r−1，(4.1)降低该指标。

若a的p^e-local component为0，则preimages中恰一个p^e-local component仍为0，其余的共同valuation为e−1。唯一仍为0的preimage在其它prime components上乘p⁻¹，因此在这类有限指标集合上给一个有限置换R。把这些关系一起写成

(I−pR) A_bad=p Σ A_better。

若R阶为h，则

(I−pR)⁻¹=(I+pR+⋯+p^(h−1)R^(h−1))/(1−p^h)，

确在Q上存在。先消bad，再逐级降低valuation到0。其它素数q≠p处，preimage只是乘unit p⁻¹，所以已经取得的q-primitivity不会被破坏。逐prime归纳得到所有imprimitive A_a均由primitive A_u在Q上表示。

primitive奇代表恰有D_L个；§3的维数恰D_L，所以它们确为C线性独立基。全部实际关系由这里的有理消元得到，Q-symbol quotient经张量C与实际函数空间同构。

## 5. 原canonical level2M向量的忠实轴投影

M奇，L=2M。以下c始终是单位群上的明确奇系数列，c_(−a)=−c_a，且非零指此奇系数空间中的非零向量（等价于±商中非零）；绝不允许把非零偶数组当成非零原输入。primitive基按(a mod2,b mod2)分为三个非零parity sectors：(1,0)、(0,1)、(1,1)。X:(a,b)→(a−2b,b)、S:(a,b)→(a,b+2a)分别保持这三个sector，所以它们给真正的invariant direct-sum decomposition。

记E_a=A_(2a,0)，a∈(Z/M)×；令U_a=A_(a_odd,0)，a_odd是唯一奇数且a_odd≡a modM。再令V_a,W_a为2u=(2a,0)的其余两个primitive lifts，第二坐标均为M，第一坐标分别偶、奇。

令R作用于指标a为a→2⁻¹a modM，并按此规则线性作用于系数列。2-distribution精确给

E(c)=2E(Rc)+2[U(c)+V(c)+W(c)]。

于是其(1,0) primitive sector投影为

pr_(1,0)E(c)=2U((I−2R)⁻¹c)。

原canonical G=F_w−4Σ_(z²=w)F_z的forcing指定向量为

v=E(c)−4E(Rc)−4U(c)。

所以

pr_(1,0)v=−2 U((I−2R)⁻¹c)。                         (5.1)

这个系数算子在Q上可逆，故任何非零奇系数c在该sector都有非零**纯primitive轴**分量；不是只声称一个冗余symbol非零。它仍为奇向量，因为R与a→−a交换。

W本身可能斜嵌入三个isomorphic sectors；不要求sector projection的像仍在W。但任何实际W向量为0，三个faithful ambient sector投影必分别为0。因此可合法地用(5.1)所在sector检验后续group-ring必要条件。

## 6. 算术及后续使用边界

原实际f、Y、输入c、首频、β multiplier与Taylor域未变。M奇时Q(ζ_(2M))=Q(ζ_M)。上述(I−pR)⁻¹的分母只属于**检测用的有理基变换**，不是对原Taylor系数作新的缩放，不能据此扣除或增加物理denominator成本。

同理，若未来拿投影后的轴向量另造新scalar输入，那是另一对象，必须重新核η、Taylor域、首频和逐prime账本；本稿不授权这种偷换。

本文建立的是原forcing的忠实ambient模型与可执行Q-linear reduction，不证明任何新word可填，也不改变完整OC1–OC4中的原η约束。新support论证只能在本稿独审通过后使用。

## 阅读导航

[独立审读与准确范围](EULER_PRIMITIVE_TORSION_FAITHFUL_FORCING_BASIS_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#8-r29整滤波有限行与新辅助族)。
