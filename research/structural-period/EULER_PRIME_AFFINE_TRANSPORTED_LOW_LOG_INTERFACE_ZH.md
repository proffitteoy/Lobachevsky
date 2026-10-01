# Prime affine neutral 的 transported low-log 行：显式 η 系数与原单关系检验

2026-10-01。已独立审读通过。依赖已审 PRIME_AFFINE_BERNOULLI_NEUTRAL_KERNEL、REPORT、EVEN_DYADIC_COMPLETE_ORIGIN_ROW_CRITERION。本文给完整可执行的 η-coefficient propagation，不宣称这些行已能消掉。

## 1. 定义处的 Fricke 恒等式，与 transported periods 分开

采用原 axis sum F_d=Σ_b d_b F_(b/p,0)，η_d=Σ_b d_bη_(b/p)，以及

A_d=(2π²/3)B₃[d]，C_d=−(π²/3)B₁[d]。

已审原 S 展开给 affine lift 的准确恒等式（τ 在上半平面，使用相同 q-series 分支）

E_d^aff(τ)=−τF_d(−1/(pτ))−τη_d−C_d/p。             (1.1)

核算：原 S 式中的 R_d 是本 affine nome sum 的 −p 倍；解出 R_d(pτ)，并减去 affine 的 pA_dτ²，即得 (1.1)。其常数 −C_d/p 与已审 π²B₁[d]/(3p) 相同。

若 d 在已审两行 kernel 中，定义 Φ_d 的三尺度组合于是精确等于

τ[−F_(Dd)(−1/(pτ))+F_(Dd)(−1/(2pτ))
  +4F_d(−1/(2pτ))−4F_d(−1/(4pτ))]。                (1.2)

这里所有 η_d、η_(Dd) 在定义处的 coefficients 恒等消掉；剩余 C_d 项由 B₁ row 消掉。恒等式随后可以沿任何共同路径解析继续，但不能因此把混合 word 产生的新 η_(transformed d) rows 置零。以下显式保留它们。

## 2. 同 level4p 的完整原输入，含所有尺度因子

对任意 torsion parameter (a,b) 和正整数 L，原 normalized E 有准确 distribution

E_(a,b)(Lτ)=L Σ_(j=0)^(L−1) E_((a+j)/L,b)(τ)。       (2.1)

其 Θ² 两边同为 L² A_(a,b)(Lτ)，而两边 origin 的 τ² coefficient 相同且没有常数或 τ 项，故无遗漏的 homogeneous correction。

因此 Φ_d 的 common level4p coefficient vector（只用 ordinary E columns）为

Σ_(a modp,b≠0) (Dd)_b e_(a/p,b/p)
−Σ_(a,b,j=0,1)[(Dd)_b+4d_b]e_((a/p+j)/2,b/p)
+4Σ_(a,b,j=0,…,3)d_b e_((a/p+j)/4,b/p)。             (2.2)

其显式 H、τH coordinates 为零。B₃ row 保证初始 log² 也为零；B₁ row 给 target 常数零。

去掉 forcing 公因子 4/[(1−x)H³] 后，(2.2) 的 mod4 (+1,−1) primitive 表示是

4 eχ⊗β_(D²d)，                                     (2.3)

其中 eχ 是 e_(1,0)+e_(3,0) 的 (+1,−1) 投影，p 标签采用 common numerator。理由：只有最高 scale4 项通过该投影；Θ² dilation 给16、isogeny trace给1/4，所以系数4。old p numerator变为 (a,4b)，即 D²d。低scale项属于被杀掉的 mod2 old部分。

相同规范下，已审一般 two-scale base G_u+G_v(2τ)（u=A_pc、v=B_pc）给 −8eχ⊗α_(B_pc)。故原 base 加 Φ_d 的 forcing input，去掉公共4eχ后，恰为

−2α_(B_pc)+β_(D²d)。                               (2.4)

(2.4) 不要求已取得 base 的 infinity cyclic return；完整 origin-return 判据本来只要求指定 input 在 origin 全纯及已审局部增长界。

这里整个 input module 确实在所述 sector，而不只是取出了一个非零投影。对 base，已审 GENERAL_DYADIC_NEUTRAL_HALF_MODE_ROW 的 A_p/B_p 解给 forcing (SX)^p v=v，且原点 Xv=v；在 p-odd/mod4-even sector中，X^p、S^p、(SX)^p 都是中心算子，并有 (SX)^p=−X^pS^p，故 S^p v=−v。对 affine Φ_d，已审 Bernoulli kernel (3.3) 直接给整个 forcing 为 S^p=−1 eigenvector，且原点全纯给 Xv=v。中心性将这些事实延伸到二者生成的全部实际 cyclic module。因此全模块 Fix(S)=0，后文 pvec=Sk 有效。此处不扩张到任意 dyadic 输入。

## 3. 所有 transported η 都显式降到原 p-root period 列

令 θ_r=η_(r/p)/π²，r=1,…,(p−1)/2，并以 θ_(−r)=−θ_r、θ_0=0 延拓。共同 level4p 的 p-odd/mod4-even torsion sector 对

u₄=2p+1 mod4p

不变。u₄ 在 mod4 为 −1，在 modp 为1。取 symmetric torsion columns (E_s+E_(u₄s))/2；它们的 X、S finite action仍封闭。

定义 averaged axis period

η⁺(a)= [η_(a/(4p))+η_(u₄a/(4p))]/2。

它有下列精确 rational reduction，Λ(a) 表示其在 θ 列中的 coefficient vector：

- a=4r：η⁺(a)/π²=θ_r
- a=2c、c odd：η⁺(a)/π²=(1/2)θ_c−θ_((c+p)/2)
- a odd：η⁺(a)/π²=(1/8)θ_a−(1/4)θ_((a+p)/2)

所有 subscripts 最后按 modp/oddness 约简。a=0 或 a=p,3p 等退化例也按该式给零。

这些公式只用 Li₂(z)+Li₂(−z)=Li₂(z²)/2 及其再一次应用；不是对未知 η 关系作 Galois conjugation。因此没有引入未控制的 conductor4p period。

## 4. 原 block matrices 的每个 η coefficient

采用原 normalized homogeneous coordinates (π²H,π²τH)，记 finite torsion quotient为 W，实际 forcing X,S；其 homogeneous blocks为

L_X=[[1,2],[0,1]]， L_S=[[1,0],[−2,1]]。

原完整作用为

X₀=[[L_X,U_X],[0,X]]，
S₀=[[L_S,U_S(θ)],[0,S]]。

先在 ordinary level4p columns上使用 REPORT §6，再对 u₄-pairs平均并下降 exact torsion relations。记

κ(a,b)=C_(a,b)/π²，
κ(a,0)=−η_a/π²，
κ(a,b)=2 B̄₁(b)B₂(a)（b≠0）。

period indices a,b 按实际 rational torsion 参数取代表。U_X 的两行都是 −8B₃(b)/3。U_S 对 column (a,b) 的两行是

U_S,H=κ(a,b)+(8/3)B₃(a)−κ(a,b+2a)，
U_S,T=−2κ(a,b)+κ(b,−a)−(8/3)B₃(a)−κ(b+2a,−a)。      (4.1)

所有 Bernoulli 值按 periodic representatives。

对 symmetric columns，令 K_r(a,b) 是 averaged κ 的 θ_r coefficient：b≠0 时为0，b=0时为 −Λ_r(4pa)。于是

(U_S^r)_H=K_r(a,b)−K_r(a,b+2a)，
(U_S^r)_T=−2K_r(a,b)+K_r(b,−a)−K_r(b+2a,−a)。        (4.2)

U_S^0 则由所有 rational Bernoulli 项及 non-axis κ 值直接按 (4.1) 计算。故

U_S(θ)=U_S^0+Σ_r θ_r U_S^r

完全显式，所有系数 matrices 都是 rational。

## 5. 任意 word 的 rational coefficient propagation

将原状态写为 (h,w)，h∈C² 是 homogeneous coordinates，w∈W。保存

h=h^0+Σ_r θ_r h^r。

X₀ 一步更新：

w′=Xw， h^0′=L_Xh^0+U_Xw， h^r′=L_Xh^r。

S₀ 一步更新：

w′=Sw， h^r′=L_Sh^r+U_S^r w，r=0,…,(p−1)/2。         (5.1)

整数逆/幂使用同一 block inverse 或迭代，仍完全 rational。因为 η 只在单个 upper off-diagonal block 中出现，任何 product 都最多线性于 η；没有 η² 项。

将已审 compressed A^j/B^j Euler recurrence 应用于这些 coefficient arrays，即可得到 a^0,b^0,κ 与 forcing a,b,k 的全部 θ coefficients。σ 可保留为参数或在其 exact number field 取余。这里传播的是完整 original matrices，不只 forcing quotient。

## 6. 唯一原 lift 和四条显式 low-log scalar rows

先检查完整 forcing F1、F2。通过后，在现有 mod4 sector有 pvec=Sk，且 (SX)pvec=pvec。令

L_C=L_S L_X=[[1,2],[−2,−3]]，
U_C=L_S U_X+U_S X。

选 canonical torsion section，则唯一 C-fixed original lift ρ=(hρ,pvec) 满足

hρ=(I−L_C)⁻¹U_C pvec，
(I−L_C)⁻¹=[[1,1/2],[−1/2,0]]。                    (6.1)

所以 hρ 的每个 θ coefficient 也是由 (4.2) 明确给出的 rational row。

设 word 返回原 compressed states为 (h_a,a)、(h_b,b)、(h_κ,k)。F3 的 finite部分已由 F1/F2 为零，剩下恰为两个 homogeneous coordinates：

δ_h=(L_S−I)h_κ+U_S k−(I−L_X)hρ+U_X pvec=0。        (6.2)

记 Q_h=(L_S−I)h_b+U_S b−hρ。其余两条正是

4f₂(a)−(Q_h)_T=0，
2(h_a)_T−4f₂(a)+(Q_h)_H=0。                         (6.3)

在 ordinary level4p columns，f₂(a)=(2/3)Σ a_(u,v)B₃(v)。f₂ 在 actual forcing quotient 上良定义。所有 η dependence 都来自 (4.2)、(5.1)、(6.1)，所以 (6.2)–(6.3) 是四条完全显式 affine-linear θ rows。

同 level 的 torsion A relations 在 E 中也是 exact relations：Θ² 差为零，而 origin normalization 排除了常数、τ及剩余τ²。因此采用 faithful forcing basis 时不会暗中增加 homogeneous constants。

## 7. 原单一关系允许的消去范围

最终每条 scalar row 有形式

R(θ)=r₀+Σ_r r_r θ_r。

保留实际数值意义时，完整 E1–E4 仍是 iff；未知 periods 可能存在尚未知道的关系，本文不宣称它们独立。

若要出具“仅由原 η_c=0 与已证分布恒等式”推出该 row 为零的形式证书，则必须检验

r₀=0， (r_r)_r 属于原 coefficient row c 的一维 span，

系数域取当前明确的 σ-field。对 mixed character c，只用完整 c；不得将其 character projections分别设零。

定义处 (1.2) 中 η_d 的取消只说明该 neutral input 的初始 target 常数为0。一个 mixed word的 (6.2)–(6.3) 仍可能产生非零 (r_r)，除非它满足上述已知关系检验，不能删除。这正是本接口保留的剩余障碍。

## 8. 合法 neutral kernel 的显式 rational basis

令 k=(p−1)/2。对 a=1,…,k−2，取只在 a,a+1,a+2 支撑的 half-array

(4a+6−p，2p−8a−8，4a+2−p)，

并 odd 延拓。它满足 Σd=0 与 Σ a(p−2a)d_a=0。其首 coefficient 是非零奇整数，故这些 vectors 线性独立，正好构成全部 (p−5)/2 维合法空间。

本节的维数 (p−5)/2 按 p≥5 理解；p=5 时为空基，p=3 时合法 kernel 另为零，不能写成维数 −1。非零 basis 从 p≥7 开始。

因此可以把 (2.4)、(5.1)、(6.1)–(6.3) 全部作用于这组 rational columns，得到对 c 与 neutral parameters 的精确系统；无需 numerical nullspace 或新的 unknown-period 假设。本文尚未解出这个完整系统的非零共同 kernel。

## 阅读导航

[独立审读与准确范围](EULER_PRIME_AFFINE_TRANSPORTED_LOW_LOG_INTERFACE_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#14-r35完整五状态单period行与双变量算术接口)。
