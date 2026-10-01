# Non-complementary Euler：真实 complex rows 与 forcing repair 的字段门槛

2026-10-01。已独立审读通过。本文不把已审 real-row 正交定理自动套到 complex rows；给出新的精确 norm/descent 论证，并说明真正尚开放的 escape 范围。

## 1. Complex row 一般没有共同 real phase

两个参数 β,γ∈(0,1)，z=e(β)、w=e(γ)，实际 compressed target update为

k′=tSk+Fa+Gb，
t=(zw)⁻¹，u=z⁻¹+w⁻¹，
F=X²−uX+tI，G=X(S−I)−tS+(u−1)I。

这由完整两次 Euler blocks直接乘出，不是假设。

例如 β=γ=1/3，ω=e(1/3)。在 B A² B 的第二 forcing row中，去掉公共非零factor后，Q=PSP 与I的coefficients是

A=−3−2ω，B=8+7ω。

conjugate(A)B=−22−5ω 非real。Q与I是 linearly independent real matrices，因此不存在一个共同phase使该row的全部coefficients real。

所以不能仅说“Taylor kernel coefficients rational”就把monodromy rows视为real。

## 2. 但 rational neutral 系数仍有更强的 norm 障碍

沿用已审 axis A_c、full odd affine B_d。若 c,d均real，则

C_g=⟨A_c,gB_d⟩∈R，C_(g⁻¹)=−C_g。

对任意 complex group-ring operator R，R*R 的coefficients满足 a_(g⁻¹)=conjugate(a_g)。因此

⟨RA_c,RB_d⟩=Σ_g a_g C_g

是 purely imaginary。故仍有精确 norm splitting

||R(A_c+B_d)||²=||RA_c||²+||RB_d||²。                (2.1)

于是 rational/real affine corrections不能修复一个非零axis forcing row，即使该row genuinely complex。

这比已审 real-row theorem多一个不同的假设交换：

- real R：允许complex c,d，cross inner product精确为0
- complex R：这里要求real c,d，只证明其real part为0，但仍足够推出noncancellation

不能把第二条再推广到任意complex d。

## 3. Selected Taylor field 与parameter field的精确下降

本节及以下 field-intersection/degree 结论明确要求 β,γ∈Q∩(0,1)，所以 E=Q(z,w) 是有限 cyclotomic Abelian Galois field。§1–2 的纯矩阵/norm陈述不需要此 rationality 假设。

现在允许 d 的coefficients在原 selected cyclotomic subfield K中，c也在K中；新增affine函数的target period仍因其Bernoulli kernel独立为零。

令 E=Q(z,w)，F=E∩K。如果 F totally real，则任何 forcing row R∈E[G] 可沿 E/F 的basis展开

R=Σ_i e_i R_i，R_i∈F[G]。

E、K均是abelian Galois extensions，因而在F上线性无关的 e_i 在K上仍线性无关。R(A_c+B_d)=0因此迫每个

R_i(A_c+B_d)=0。

R_i有real coefficients，所以已审real-row theorem适用，即使c,d为complex：每个 R_iA_c、R_iB_d分别为零。于是

R(A_c+B_d)=0 ⇒ RA_c=RB_d=0。                       (3.1)

对整组forcing rows逐个使用即可。该结论不对未知period作Galois conjugation；它只分解actual finite forcing matrix entries。

以上是固定 coefficient field 的结论。这里 K 同时包含原 normalization 下的有限 torsion coefficient arrays；若先把整个 Lambert输入除以一个已知algebraic scalar以降到real Taylor field，finite-array coefficients未必仍在该较小field，不能只按新的Taylor field套用上述intersection条件。必须把 normalization scalar显式放回 coefficient-field计算。

在这个明确的固定-field范围，真正可能越过现有forcing noncancellation的范围至少要求：

1. 允许某些neutral coefficients genuinely nonreal，而不是只取rational组合
2. E∩K不是totally real

这两个条件只是必要的 escape 门槛，不证明任何kernel非零。它们也不排除受控扩域：可以把parameter field加入coefficient/Taylor field，但必须支付真实degree、全部embeddings及其实际analytic domains。

## 4. Prime conductor 的具体方向

若原conductor是prime p，K⊂Q(ζ_p)，而两个参数denominators与p互素，则 E∩K=Q，(3.1)排除affine forcing repair。

所以 β=γ=1/3 虽然提供了明确complex rows，在 p≠3 的prime输入上仍不能在原complex Lambert normalization的同一field内靠affine修正救活forcing。若扩域加入Q(√−3)，则这个field-preserving障碍不再适用；不能把disjoint parameters宣布为普遍不可能。

一个真正未被上述字段门槛排除的选择是参数denominator含p，例如 β=1/p、γ=1/2 或 β=γ=1/p，并要求实际K的非real部分确实包含于E∩K。对generic K=Q(ζ_p)这点成立；对proper selected field必须逐案用其实际field核验。

可用原输入的一个非零purely imaginary Taylor coefficient作为已知algebraic scalar，乘到rational neutral basis上，得到同K中的nonreal correction；这不插入π²，也不改变其已知零target period。但是否能使完整forcing rows相消，仍须真正求解。

## 5. Arithmetic 费用不能省略

若 β=a/b、γ=c/d为约分rational numbers，Taylor kernel coefficients仍rational，因此parameter field E本身只是monodromy计算域，不自动扩大Taylor field。实际新增scalar若取在K外，则那个真实扩域必须另收费。

核的指数bad-prime cost是

C(b)C(d)， C(b)=b∏_(ℓ|b)ℓ^(1/(ℓ−1))。

故 β=1/p、γ=1/2 的kernel cost为4p^(p/(p−1))；β=γ=1/p为p^(2p/(p−1))。这些是kernel的精确费用，不是完整输入乘积的已证exact local radius。现在parameter prime就在conductor中，不能套用旧的coprime bad-prime半径定理。

同-field常数倍只带固定代数分母，但最终first frequency、moving-good-prime profile、实际cover/rank及capacity仍需重新核算。没有新增fixed loop或预算改善。

## 6. 最小受控扩域测试与 normalization 账本

一个较小的真实测试是 β=1/3、γ=1/2，parameter field E=Q(√−3)，kernel cost为12√3；原K不含E时，先按degree≤2的受控扩域处理。取certified rational affine basis的coefficient乘√−3，已知target零period仍然保持，而real-coefficient norm论证不再自动适用。

原 Lambert coefficients为purely imaginary。若选择其一个非零algebraic coefficient α₀并将整个输入除以α₀，则base的Taylor ratios在real field中；若同时取raw neutral coefficient √−3，最终neutral multiplier是√−3/α₀。这个ratio可能落在一个real quadratic extension中，不能因此删去其第二个embedding，也不能把parameter conjugation当成Taylor-kernel参数改变。两种embedding的mixed-word填点需分别证明。

这里只选择一个有明确费用的escape，不把所有complex coefficients当作免费资源。

## 7. 下一条实际问题

在上述同-field nonreal系数/共享parameter field范围，仍须对一个多origin-block word求解完整forcing、rational低log以及保留原单η的最终period row。最短 B A^r B 已有独立的全参数forcing障碍稿；本门槛不将更长word宣布可行。

## 阅读导航

[独立审读与准确范围](EULER_NONCOMPLEMENTARY_PARAMETER_FIELD_REPAIR_GATE_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#15-r36实际frobenius层字段门槛与条件carry递归)。
