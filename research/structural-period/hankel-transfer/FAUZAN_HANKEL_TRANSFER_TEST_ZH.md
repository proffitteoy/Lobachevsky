# Fauzan 正矩与全素数泛函的固定方向迁移检验

2026-10-01。结论是一个有明确范围的迁移障碍，不是 Milnor 猜想的证明，也不是对所有 determinant 方法的否定。本稿的原始推导见第4–6节；尚待独立数学复核。

## 结论

这条新来源的有效信息并非“Hankel determinant 有正性”，而是：同一个仅含一个 period 参数的完整有理泛函，同时具有正矩实现、可控的多项式部分、simple-pole 部分和全部素数处的 coefficient-wise 归一化。

直接将 ζ(5) 的 harmonic pole assignment 换成固定 Lobachevsky 方向的周期加权二阶尾和，会失去原 Bernoulli 泛函的 unit-translation 恒等式。第4节证明：任何有限阶的原点导数修补都不能恢复它。第5节又说明，若逐个保留原 p-divisible block，则一般 q 的标签不在一变量 affine 空间中闭合。第6节给同一 M=12、q=(1,−2) 的明确负平方矩证书。

这些检验淘汰的是上述直接迁移协议。既有 Bezout 正化仍然有效，向量泛函、orbit-product、改变辅助族等也未被排除；它们须另给同一关系的算术闭合及全地方预算。

## 1 来源与证据层次

1. Aabir Fauzan, *ζ(5) is irrational*, 标题页日期2026-09-17，Zenodo v1：<https://zenodo.org/records/22826419>。记录页面另显示创建日期2026-09-18、修改日期2026-09-30；不能将这些日期混成首次版本日期。本文阅读了32页PDF的相关构造和估计段落，并渲染核对第5、7页公式。文件 SHA256：`a42c05ccc46b9a7c36428913453c4617202c59109713ba20f464ab9ec640d0da`。该稿 all rights reserved；本交付不附PDF、全文或页面截图。
2. mo271/Zeta5 固定 commit：`7fe736760f4b96bfdb4334b68e3b3124ecbe10b0`。下列链接均锁定该 commit；读取了源文件，没有安装、构建或运行该第三方项目。
3. 本轮只读核对了以下上游外部CI运行：
   - <https://github.com/mo271/Zeta5/actions/runs/36345939791>
   - <https://github.com/mo271/Zeta5/actions/runs/36345939756>
   它们是外部 Lean / ComparatorCI 运行证据，本稿没有本地复跑，也没有独立审完全部形式证明依赖。源码陈述、外部验证、本文迁移推导和数学界共识是不同层次；本稿不据此宣布共识已改变。

**重要版本差异。** [固定 README](https://github.com/mo271/Zeta5/blob/7fe736760f4b96bfdb4334b68e3b3124ecbe10b0/README.md) 明确声明：代码用 cutoff 400、outer correction 的损失 r，以及直接按余类 partial fractions；论文用 cutoff 200、损失 min(r,z)，并用 Tate-algebra distribution。代码的 `main_estimate` 只需某个 c>0 的 exp(−cn²)，不宣称复现论文的139/5。故不得说成功CI逐字验证了论文全部局部估计或该常数。

## 2 实际正矩构造

为免与本题分母 M、数域 K 混淆，以下把原论文的 K 暂记 J。设 J=40n、N=3n、h=37n，D_m(t)=∏_{j=1}^m(t+j²)。其泛函对多项式和极点分别给定为

    μ_X(t^e)=(-1)^e B_{2e+2}(2e+3)(2e+4)(2e+5)/24,
    μ_X(1/(t+j²))=j⁴(X−H_j^(5))−1/4+1/(2j).

先 polynomial division，再 simple partial fractions，便定义全部所用有理函数的 μ_X。Hankel矩阵及缩放为

    G_J(X)_{ij}=μ_X(D_N(t)^6 t^(i+j)/D_J(t)), 0≤i,j<h,
    Δ_J(X)=det G_J(X),
    S_J=(J!)^(2h)4^(h−1)/[(N!)^(12h)∏_{i=1}^{h−1}((2i)!)²],
    F_J=S_JΔ_J.

这里被消去的 N 个极点之外恰有 h 个节点，Vandermonde 最高项非零，故 degree Δ_J=h，不只是 degree≤h。精确定义见 [Construction.lean](https://github.com/mo271/Zeta5/blob/7fe736760f4b96bfdb4334b68e3b3124ecbe10b0/Apery/Construction.lean)。

关键真实实现是

    μ_{ζ(5)}(R)=∫₀^∞R(y²)w(y)dy,
    w(y)=(2π)^4 y⁵/12 · Σ_{ℓ≥1}ℓ⁴e^(−2πℓy)>0.

所以 G_J(ζ(5)) 是权 D_N(y²)^6w(y)/D_J(y²) 下的正Gram矩阵；其 determinant 是 Vandermonde平方的 h 重积分。Hermite公式控制极点，Euler公式控制多项式矩。见论文 §2.4、§6.2；源码 [HermiteFormula.lean](https://github.com/mo271/Zeta5/blob/7fe736760f4b96bfdb4334b68e3b3124ecbe10b0/Apery/HermiteFormula.lean) 的 `hermite_pole` 与 [Positivity.lean](https://github.com/mo271/Zeta5/blob/7fe736760f4b96bfdb4334b68e3b3124ecbe10b0/Apery/Positivity.lean) 的 `moment_rep`、`Δ_pos`。

**适用性条件不可省略：** 所有这些 affine entries 都在 Q[X] 中，X 专指同一个 ζ(5)；w 是在该特值处已建立的正权。正Gram结论并不适用于把任意 signed period 直接放进 X 的替换。

## 3 真正的全素数机制

令 L(x^k)=B_k、τ(P)=L(P''')/24；整数极点的值为

    τ_X(1/(x−r))=H_{d(r)}^(5)−X,
    d(r)=r (r≥0), d(r)=−r−1 (r<0).

整个泛函满足 μ_X(R)=τ_X(x⁵R(−x²))。不是先舍去 polynomial quotient，再只估有利 residues。见 [PoleFun.lean](https://github.com/mo271/Zeta5/blob/7fe736760f4b96bfdb4334b68e3b3124ecbe10b0/Apery/Arith/PoleFun.lean)、[Pullback.lean](https://github.com/mo271/Zeta5/blob/7fe736760f4b96bfdb4334b68e3b3124ecbe10b0/Apery/Arith/Pullback.lean)。

论文 §3 的结构恒等式为

    τ_X(g(−1−x))=−τ_X(g(x)),
    τ_X(g(x+1)−g(x))=g^(4)(0)/24,
    τ_X(g)=p^(−4)Σ_{a=0}^{p−1}τ_Y^ext(g(a+px)),
    Y=p⁵X+C_p,  C_p∈p⁵Z_p  (p≥7).

第二式要求 g 在0正则。第三式的 far poles 必须按收敛解析展开处理；C_p 是对应的 p-adic 常数，不是新实数值恒等式中的任意可调常数。near poles 的 harmonic indices、leading quotient degree 与 p 的关系是局部整性假设的一部分。

整体预算分三段：small primes 用 integer-valued binomial basis 控制全部泛函；inner primes 用模p极点余类分配行消失阶，并保持 unimodular basis；outer primes 将 polynomial-moment 的非整部分作为低秩 correction 留账。论文的低秩式是

    v_p^G det(A+p^(−1)L)≥2Σ_iw_i−min(r,z),
    w_i∈(1/2)Z_(≤0)，z=#{i:w_i=0}。

此处固定素数p并规范v_p(p)=1、v_p(0)=+∞；A∈Mat_h(Q_p[X])，L∈Mat_h(Z_p)且与X无关，v_p^G(A_ij)≥w_i+w_j，r为非负整数且rank_(Q_p)L≤r。秩是特征零上的实际秩，不是mod p秩；无需对称或可逆假设。非正半整数条件不可略去或放宽成任意实数。该引理本身不需p≥7，先前具体构造的prime-range前提仍须另行满足。

这里 v_p^G 是全部多项式系数的最小赋值。最后保留正、负两类赋值下界 L_p，以 ∏p^(−L_p) 归一化。只“清分母”而不除去已证公共正内容，会失去原预算。

固定代码没有直接形式化上述 Tate-algebra distribution；完整`tauX_direct`见[DirectPoly.lean](https://github.com/mo271/Zeta5/blob/7fe736760f4b96bfdb4334b68e3b3124ecbe10b0/Apery/Arith/DirectPoly.lean#L265)，其前置residue bound见 [DirectBound.lean](https://github.com/mo271/Zeta5/blob/7fe736760f4b96bfdb4334b68e3b3124ecbe10b0/Apery/Arith/DirectBound.lean) 用零点数、极点数、p²范围和 polynomial-part 控制取得 class-wise 整体下界；[LowRank.lean](https://github.com/mo271/Zeta5/blob/7fe736760f4b96bfdb4334b68e3b3124ecbe10b0/Apery/Arith/LowRank.lean) 付完整 rank loss。归一化在 [Norm.lean](https://github.com/mo271/Zeta5/blob/7fe736760f4b96bfdb4334b68e3b3124ecbe10b0/Apery/Norm.lean)，最终相加见 [MainEstimate.lean](https://github.com/mo271/Zeta5/blob/7fe736760f4b96bfdb4334b68e3b3124ecbe10b0/Apery/MainEstimate.lean)。

因此真正可借鉴的是“同一个完整泛函、全部 coefficients、全部 primes、同一实衰减”的账本。仅复制正Hankel、挑一个prime或者把旧构造的局部估计拼接过来，并未继承该结果。

## 4 对任意原 q 的有限 jet 迁移障碍

固定 M≥3，A_M={0<a<M/2:(a,M)=1}，q∈Q^{A_M}非零，θ_a=2πa/M，K=Q(ζ_M+ζ_M^(−1))。定义

    U_q(k)=Σ_a q_a sin(kθ_a)/sinθ_1 ∈K,
    Ξ_q=Σ_{k≥1}U_q(k)/k²
       =2Σ_aq_aΛ(πa/M)/sinθ_1,
    H_r(q)=Σ_{k=1}^rU_q(k)/k², H_0(q)=0.

U_q 是 M 周期的奇序列，且不恒零。最后一点可用有限Fourier基独立性直接证明：不同 a 与 −a 的指数特征标互异，sinθ_1≠0。没有把 algebraic Fourier 变换当作数值的 Q-independence theorem。

**命题1。** 设拟构造的 K-线性泛函 T_X 对每个整数 r≥0 满足

    T_X(1/(x−r))=H_r(q)−X.

不存在固定有限 d 和 c_0,…,c_d∈K，使它对所有 g_r=1/(x−r)、r≥1 满足

    T_X(g_r(x+1)−g_r(x))=Σ_{j=0}^d c_j g_r^(j)(0).       (T)

**证明。** 左端精确为 −U_q(r)/r²，而 g_r^(j)(0)=−j!/r^(j+1)。故(T)要求

    U_q(r)=Σ_{j=0}^d c_j j! r^(1−j)  对全部r≥1。         (4.1)

在指定实嵌入中，左端有界，因此 c_0=0。右端随r趋∞有有限极限（d=0时为0；d≥1时为c_1）。有极限的周期序列必须恒定；又 U_q(M)=0，故它恒为0，与 q≠0 矛盾。证毕。

**范围。** 命题1仅针对“原加权harmonic尾和作全部pole values＋unit translation由原点有限jet表示”的精确协议。X 换成 X+c 的固定代数平移在差分中消掉，不能修复它。它没有排除带周期状态的泛函、twisted Bernoulli 系统、M步协议、新pole assignment、向量值方法或直接partial-fraction估计。尤其代码已绕过论文的 distribution，所以本命题不能被说成代码方法本身绝无迁移可能；代码路线仍须重新给本题的 polynomial-part 与 residue 联合估计。

## 5 同一 q 的一变量 affine 闭合测试

对(p,M)=1，定义原有理坐标上的带符号置换 P_p：将每个 a 的 pa modM 化到上半圆，进入下半圆时取负号。由定义直接有

    U_q(pk)=U_{P_pq}(k),
    H_{pL}(q)−Σ_{1≤k≤pL,p∤k}U_q(k)/k²=p^(−2)H_L(P_pq). (5.1)

这是有限代数恒等式，不涉及任何待证period关系。令L趋∞（绝对收敛），p-divisible block的真实极限为p^(−2)Ξ_{P_pq}。

为准确界定“没有引入别的period”，暂在多项式环 K[Z_a:a∈A_M] 中用 Z_q=Σq_aZ_a 表示形式标签。这些自由变量只是测试 bookkeeping；**没有假定真实periods代数独立，也不用这些自由变量替代真实periods作范数。** 比较系数得到

    Z_{P_pq}∈K+K Z_q ⇔ P_pq∈Kq ⇔ P_pq∈Qq.              (5.2)

常数项必须为0；因q有一个非零有理坐标，比值标量必在Q。P_p有限阶，所以该标量只能为±1。

**命题2。** 若同一非零q对全部充分大的p∤M都满足(5.2)，则Qq在全部P_u、u∈(Z/MZ)^×下稳定。

**证明。** 固定unit u；用CRT选正整数n≡u modM，同时n≡1 modℓ，对所有不除M的有限个小素数ℓ。n与M互素，且不含任何这些小素因子。分解n，全部prime factors均落在已假设的范围；P_n是它们的乘积，所以P_u保Qq。无需调用等差素数定理。证毕。

这种一维有理Galois eigenline已在既有 full-regulator kernel 审计中可以证明非零，不覆盖一般 mixed direction。这里的新用途是把“scalar all-prime 标签闭合”逐步化到这个已知窄类，而不是重新宣称得到原猜想。

**同一个精确测试。** M=12，q=(1,−2)，坐标顺序为(1,5)。p=5给

    P_5q=(−2,1), det[q,P_5q]=−3≠0,
    Ξ_q=x−2y, Ξ_{P_5q}=−2x+y,
    x=Ξ_(1,0), y=Ξ_(0,1)>0.

反设Ξ_q=0时，x=2y，因此Ξ_{P_5q}=−3y≠0。这个条件推论只用单项period的正性；绝没有将原未知关系共轭。于是自然5-block不能再标成同一X的纯标量倍数。欲有实际 affine relation Ξ_{P_5q}=cΞ_q+d、c,d∈K，仍须独立证明d的算术性；形式计算不提供它，本文也没有证明它数值上绝不可能。

**不作过宽结论。** orbit-product ∏_g Z_{gq}确会在一个因子Z_q=0时为零，不需要所有因子同时为零。但这不自动使其他 invariant coefficients 成为有理/代数数，不建立正矩实现，也不完成有限处预算。只用split primes或满足P_pq=±q的prime classes是另一条允许研究的路线，仍须支付其余primes并重算主率；本稿不将“只取split primes”认作免费修复。迹操作也不能免费保留原指定实坐标。

## 6 原自然Hankel的一个有限精确负平方证书

仍取M=12、q=(1,−2)。原compact实现为

    Ξ_q=∫₀¹(−logu)R(u)du,
    R(u)=1/(1−√3u+u²)−2/(1+√3u+u²)
        =(−1+3√3u−u²)/(1−u²+u⁴).

分母在[0,1]介于3/4与1之间；分子在0为负、在1为正。令m_j=∫₀¹u^j(−logu)R(u)du。下面不作任何数值扫描，直接给 degree100 的square witness。

取P(u)=(1−u)^100。由√3<7/4，在[0,1/10]有R≤−19/40；在全部[0,1]有|R|<10。对u∈[0,1/200]，Bernoulli不等式给

    (1−u)^200≥(199/200)^200≥(1/2)²=1/4,
    −logu≥log200.

中间[1/200,1/10]仍是非正贡献；尾部用(9/10)^200<2^(−20)，得

    ∫₀¹P(u)²(−logu)R(u)du
    ≤−19log200/32000+10/2²⁰
    <−19/32000+10/2²⁰<0.                              (6.1)

这里(9/10)^10<1/2和最后的有理比较均可整数精确核验；log200>1。故101×101的自然moment矩阵(m_{i+j})_{0≤i,j≤100}不是半正定。若有[0,1]正测度保留全部原矩，P²积分理应非负，与(6.1)矛盾。这个证书甚至无需用moment determinacy。

**正化仍可行。** 既有 `BROWN_CYCLOTOMIC_FIXED_SIGN_CORRECTION_ZH.md` 已给 Φ=∏active quadratic、Q/Φ=R_q，选S>0且QS≡1 modΦ，使新权(−logu)Q²S/Φ≥0，并精确记录代数shift a_*。本稿不否定它。只是新moment functional、cofactor理想及其finite-prime估计须重新建立，不能继承ζ(5)的Bernoulli分布或把shift删去。

## 7 去重和下一步的实际验收要求

本次已对照：
- `POSITIVE_REALIZATION_ROUTE_TESTS_ZH.md`：旧结论是manifold cone及Mahler inverse realization的范围测试；本稿没有把那些测试重写成新结果
- `BROWN_CYCLOTOMIC_FIXED_SIGN_CORRECTION_ZH.md`：全q、全实嵌入合法正化早已存在；“解决signed positivity”不是本次贡献
- `BROWN_NUMBER_FIELD_CRITERION_ZH.md`：保留其他嵌入Ξ_σ、真实coefficient lattice及Norm账本
- `BROWN_ACTUAL_TOP_RANK_HANKEL_ZH.md`及`research/routes/combined-tail-hankel.md`：已有实际Hankel秩、共同二次衰减和关系差额，不能把它们当作新引入的方法
- foundational `ROUTE_QUANTIFIERS_AUDIT_ZH.md`、`RELATION_KERNEL_IMPLICATION_MAP_ZH.md`：原题只要求Ξ_q≠0；无条件排除Ξ_q∈K会强很多；Galois-stable numerical kernel不能免费添加

因此从这条新source继续推进，最小的新deliverable必须是下列之一：

1. 真正的新一变量泛函，说明如何避开命题1–2的具体假设，仍精确保留同一个原q，并控制poly part＋poles的全部finite places；或
2. 一个诚实的多参数/周期状态系统，另证明在**仅Ξ_q=0**下产出的同一辅助量落在固定数域且非零，并给其他嵌入与全部有限处的严格净负预算；或
3. 对已有正化Gram的完整cofactor/normalization给出新的、可审查的全参数定理，而非沿用新source中的数字常数或local root-count。

上述任何一项目前均未从已读source取得。本次增量是新来源的正确机制和版本边界、有限jet no-go、scalar prime-block闭合判据，以及一个确定的负平方矩证书。没有新增任意固定q的齐次非零定理，没有启动有限数值搜索，也没有改变主猜想未证的状态。
