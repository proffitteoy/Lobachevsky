# 实际 stripe Schur 的局部层：准确的 Hankel 模型、单跳残项与 M12 固定证书

2026-10-04。这里处理实际的 T_i=B_i^0−E_iᵀD_i⁻¹E_i 与 b_q^stripe=det(Σ_i w_iT_i)，不换辅助数，不丢 Ui 新素数，不由 residue rank 推断 determinant denominator。没有得到足以胜过 CJ 的整段素数共同抵扣定理；下面明确给出未闭合的下一层，并给一个真正两源混合符号的固定诊断。

## 1. 假设与精确二阶极点分解

M 偶，h=M/2，L=Mk，a∈{0,h}，A=a+1，ε=1 或 −1，Q(t)=1−zt+t²。固定有理素数

p>2k，p∤M，p²>2L+h+3。

在 p 上方局部环计算；M12 时 p>3，K=Q(√3) 在 p 处不分歧，可用 p 作 uniformizer。以下 residue 公式对非分歧情形直接读作模 p；一般场应相应保留 p 的赋值。

链 j 的 monomial 为 x^(M j_++r)y^(M(−j)_++r)，0≤r≤m_j=L−M|j|。行链 j 与列链 ell 的两个积分分母相差 M(j+ell)。由 |j+ell|≤2k<p，可知若二者同时被 p 整除，则必有 ell=−j。当 ell=−j 时两分母相等，是否同时整除还由该相等指数是否为 p 的倍数决定。因所有分母因子小于 p²，每个因子最多含一个 p。

记 d=M|j|、m=L−d，并记

λ_N=1_(p|(N+1))/((N+1)/p)²；未整除时置 0。

在对链 j,−j 的块中，模 p 有

p²H_A[r,s]=λ_(d+a+r+s)，
p²D[r,s]=Σ_(u=0,1,2) Q_u λ_(d+a+r+s+u)，
p²E[r, boundary_(−j)]=λ_(d+a+r)。

所有非对链的 p² residue 为 0。边界有限部分只有 j,−j 可能留下二阶项：

p²B^0[j,−j]=−ε Σ_(1≤v≤floor((d+a)/p)) α_(pv)/v²，

其中 α_0=0、α_1=1、α_(n+2)=zα_(n+1)−α_n。这里不把 1/v² 误写成 1；v<p，故这些都是局部单位分母。

这些式子不仅是支撑关系，且能把输入精确写成三层。对任一基本 moment，若两个正整数分母 f,g 分别含 p 的个数为 τ∈{0,1,2}，则

p²/(fg)=p^(2−τ)/((f/p^(v_p(f)))(g/p^(v_p(g))))。

右侧去掉 p 的分母都是局部单位。这给每个 H,E,D 精确的“二阶极点层 + p·一阶极点层 + p²·整层”。对 B^0：

- u=v 时，二阶层为 −εΣ_(p|r≤u+a) α_r/(r/p)²，一阶层为 0
- u≠v 时，二阶层为 0，一阶层为 ε/(v−u) 乘以 Σ_(p|r≤v+a) α_r/(r/p) 减 Σ_(p|r≤u+a) α_r/(r/p)
- 余下非 p 倍数项进入 p² 整层

边界 u−v=M(j+ell)，在非零时是局部单位。上述分层是原矩阵的精确有理分解；分层系数本身仍可继续作 p-adic 展开。

## 2. 顶部与内部确实来自同一个形式

把 α 延伸到全部整数，使 α_(−n)=−α_n。定义形式序列

β_N=−Σ_(1≤pv<N) α_(pv−N)/v²
    =Σ_(1≤pv<N) α_(N−pv)/v²。

所需范围内出现的 v 都小于 p；用 pv<N 可直接避开本来系数 α_0=0 的末项。直接使用 α 的 recurrence 得

β_N−zβ_(N+1)+β_(N+2)=λ_N。                 (1)

证明中所有旧项互消，惟 pv=N+1 时留下 α_1/v²=1/v²。因此在一条对链上定义 Hankel 形式 ℬ(t^r,t^s)=β_(d+a+r+s)，就得到

ℬ(1,1)=p²B^0[j,−j] mod p，
ℬ(1,Qt^r)=p²E[r,boundary_(−j)] mod p，
ℬ(Qt^r,Qt^s)=p²D[r,s] mod p。              (2)

第一个等式用 d 是 M 倍数和 α_(n−a)=εα_n。这里 ℬ 是明确构造的 residue 形式；不需要替所有中间 monomial 宣称额外 period 的消失。式 (2) 证明顶部和内部的领先项确实是同一个 bordered Hankel Gram。

## 3. 全阶单跳公式：单位块消去后，边界残项通常不为零

若一条链满足

d+a<p≤L+A，且 2L−d+A+2<2p，                 (3)

令 c=p−d−A。则 0≤c≤m，全部 D entries 的分母范围只遇到一个 p 倍数 p。于是其领先 Hankel 块严格为

K_(r,s)=1_(r+s=c)−z1_(r+s=c−1)+1_(r+s=c−2)，0≤r,s≤m，
h_r=1_(r=c)，C=0。                           (4)

K 的 0,…,c 子块反三角且反对角为 1，det 为 ±1；r>c 的行列全部为零。对该单位子块，向量

x_r=α_(r+1)，0≤r≤c

严格满足 Kx=h，因此

hᵀK⁻¹h=α_(c+1)=α_(p−d−a)=εα_p。

所以只消真实内部单位块以后，对应边界 j,−j 的 residue 是

C−hᵀK⁻¹h=−εα_p。                           (5)

这是该块的实际消元等式，不是只给 rank，也不是最终 T 的赋值结论。它说明“有对链 squared-Cauchy 结构，所以二阶顶部一定被内部吸收”的推理方向相反：在这整类块里，第一轮消元明确留下一个单位。

M12 中 z=±√3，任意 p∤12 都满足 α_p=1（p≡1,5 mod12）或 −1（p≡7,11 mod12），两个共轭源取值相同。若同时对两种 a 都要求 (3)，足够且明确的范围是

2L+h+3−2p<d<p−h，p≤L+1。

其区间在 3p>2L+2h+3 时非空，是否有实际链只再检查 d∈12Z。若这两个源均在该范围，第一轮单位块消元后的加权残项为

−α_p(q_1+q_5)。                              (6)

这没有依据 ξ_q=0 擅自令 q_1+q_5=0；也没有把下一层 radical 扔掉。

## 4. 为什么 (5) 仍不能当成 determinant 的最终极点

令 A_i=p²D_i，Y_i=p²E_i，X_i=p²w_iE_iᵀ，C=p²Σw_iB_i^0。精确恒等式是

p²Σw_iT_i=C−ΣX_i A_i⁻¹Y_i。                 (7)

在局部环上消 A_i mod p 的单位块。若所考察边界列的 Y_i mod p 在该块的像内，消元后对应的余下 cross 至少含 p。这一点在 §3 的单跳块里已由 Kx=h 直接证明，不能对所有别的链未经检查照搬。

在这些边界方向上，消第一轮单位块后精确形状为

内部 pG，顶部 C′，上下 cross pX′、pY′，

所以其剩余贡献为

p²Σw_iT_i=C′−pΣX′_i G_i⁻¹Y′_i。             (8)

- 若所有相关 G_i mod p 可逆，则修正项含 p，(5)/(6) 就是实际 p² Schur residue
- 若 G_i mod p 奇异，继续消其单位块，令剩下内部是 pH_i，cross 为 X″_i、Y″_i，则下一轮产生的是阶 0 修正 X″_i H_i⁻¹Y″_i，而非仍含 p
- 若 H_i mod p 可逆，实际 residue 为 C′ mod p 减 Σ(X″_i mod p)(H_i mod p)⁻¹(Y″_i mod p)
- 若 H_i 仍奇异，须继续局部 Smith/Schur 分层；还可能出现更深极点或新的实际 determinant prime

因此尚未闭合的具体对象是：所有 source 的同一批边界列在第一层 radical 上的 p-cross、第二层有效内部形式 H_i，以及它们组成的上述**加权共同配对**。它不是各个内部 determinant 的独立估计，也不能被 leading rank 取代。

在完整 block F_q 上始终保留精确校验式

ν(b_q)=ν(det(p²F_q))−Σ_iν(det(p²D_i))−2s。   (9)

## 5. 一个 M12 实际两源诊断，已完成所有奇异层

只固定 M=12，k=1，p=7，K=Q(z)，z²=3。7 在 K 中惰性，residue field 是 F49。内部 dimension=15，边界 B=(1,x¹²,y¹²)。所有计算为模 7^60 的精确二元整数运算，不用浮点数。

对 z=√3 的单源，结果为：

- a=0：p²D 的局部 Smith 指数是 0×9、1×6；p²F 的指数是 0×12、1×6
- a=6：p²D 的15个指数全为0；p²F 的18个指数全为0
- 两种源的 ν_7(detT) 都是 −6

另外解实际线性系统 (p²D)Z=p²E，验证 Z=D⁻¹E 局部整，并在 a=0 时严格保留至少54位精度。由实际 C−EᵀZ 得到

p²T_(z,a=0) mod7 = [[2+2z,0,0],[0,0,1],[0,1,0]]，
p²T_(z,a=6) mod7 = [[−2−2z,0,0],[0,0,−1+2z],[0,−1+2z,0]]。  (10)

另一源 z=−√3 由共轭得到；这一操作固定7并保持赋值。式 (9) 和实际 residue determinant 两条独立路径一致。

M12 的 u_1=u_5=1。现在任取 primitive 的混合符号整数 q=(q_1,q_5)，不扫描 q。加权 p²Σ|q_i|T_i 仍是形状 [[c,0,0],[0,0,e],[0,e,0]]，其中

c=2[(q_1+q_5)+(q_1−q_5)z]，
e=(q_1+q_5)+2q_5z，若 q_1>0>q_5；
e=(q_1+q_5)−2q_1z，若 q_5>0>q_1。

因为 1,z 在 F49 上对 F7 线性独立，c=0 或 e=0 都迫使 q_1=q_5=0 mod7，与 primitive 矛盾。故这整个混合符号方向族都严格满足

ν_(7)(b_q^stripe) = −6，M12,k1。              (11)

这是一个固定阶的真实 joint 结论，且已经处理奇异内部层；绝不是无穷阶渐近下界。它排除“所有 M12 signed stripe 自动消掉这一类二阶 poles”的说法，不能排除更精细的其它素数/其它阶共同抵扣。

固定 checker 另验证 M12,k2,p23,d12 的单跳公式：a0 的 c=10、剩余链 radical dimension2；a6 的 c=4、剩余链 radical dimension8。在 √3=7 mod23 处 (5) 分别给1与−1。这一步只检查两个13阶以下的链块，没有构造 k2 的整体 Gram。

## 6. 与全素数 Q-remainder presentation 的接合

见同目录上级 MONIC_REMAINDER_PRESENTATION_AND_FULL_BORDER_ZH.md，特别是其 §5 的显式 joint-minor 对象。新的饱和核整 presentation 可把每条链的核列除以 monic Q，写成 N=r+Qq，r 次数<2；记 remainder 矩阵 Rbar 与 quotient 矩阵 Nquot。其全素数精确边界对象是

[[Ctop, −Ftop Nquot],[B0,Rbar]]，
K⁻¹B=−Nquot Rbar⁻¹B0，detRbar=±δdetK。

这里 Ctop 是原逐行清整顶部，Ftop 的第i块为相同行缩放后的 w_iE_iᵀ。该对象与 (7)–(9) 是同一个完整 Schur numerator/denominator 的坐标版本。它适合把剩余 radical 配对压到 O(k) 阶，但 Nquot、Rbar 的局部 elementary divisors 与 coefficients 都必须保留。缩小阶数不证明 (8) 中的阶0修正消失，也不控制未处理的新 prime。

## 7. 本次结论与可复核材料

得到的是准确的全阶局部 Hankel/三层输入定理、整类单跳块的明确非零残项、下一奇异层的确切 Schur 对象，以及 M12 固定 k1 的真实两源混合符号 pole。尚没有证明一个足够大的素数区间在所有 k 上获得所需 numerator common factor；不能据此宣布预算胜出或原猜想已解决。

复核命令：

taskset -c 3 nice -n 10 python check_m12_fixed_local.py

文件：check_m12_fixed_local.py；m12_fixed_local_certificates.json。最大方阵18阶。没有 q 扫描、prime 扫描或大矩阵实验。
