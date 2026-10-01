# Axis 与 affine forcing 的全 word 正交：neutral 不能修复原非零 forcing 行

2026-10-01。已独立审读通过。适用于奇 prime p 的已审 common level4p (+1,−1) sector，以及任意实际 complementary Euler 参数 0<β<1。没有枚举 words/conductors。

## 1. finite-module 定理

在 primitive F_p² coefficient 模型上，令

A_c=Σ_(x≠0)c_x e_(x,0)，
B_d=Σ_(b≠0)d_b Σ_(a∈F_p)e_(a,b)，

其中 c,d 都 odd，允许 complex coefficients。使用 standard positive counting Hermitian inner product；转到 global odd quotient 只改变共同正因子，不改变以下等式。

对任意 g=[[u,v],[w,z]]∈SL₂(F_p)，有

⟨A_c,gB_d⟩=−⟨A_c,g⁻¹B_d⟩。                        (1.1)

证明：若 w=0，g 与 g⁻¹ 都把 affine support留在 b≠0，两边为0。若 w≠0，则 gB_d 在 axis point (x,0) 的 coefficient为 d_(−wx)，因为 g⁻¹(x,0)=(zx,−wx)。相反，g⁻¹B_d 在该点的 coefficient为 d_(wx)。d odd给 (1.1)。c 的共轭系数不影响这个逐项恒等式。

现取任意 real group-ring operator

R=Σ_g r_g g，r_g∈R。

R*R 的 coefficient满足 a_g=a_(g⁻¹)，且均为 real。因此 (1.1)逐对给

⟨R A_c,R B_d⟩=⟨A_c,R*R B_d⟩=0。                   (1.2)

于是精确有

||R(A_c+B_d)||²=||RA_c||²+||RB_d||²。                (1.3)

特别

R(A_c+B_d)=0 ⇔ RA_c=0 且 RB_d=0。                   (1.4)

对任意有限个 real group-ring rows，把 (1.3)求和即可。定理不要求 d 满足 Bernoulli neutral constraints，故尤其覆盖已审合法 affine kernel。

这是同一个 R 作用后两类输入像的正交；没有声称 axis 与 affine 各自张成的 G-submodules 正交。它们通常确实属于同一个实际 irreducible module。

## 2. 为什么直接适用于完整 Euler forcing 条件

在 common level4p (+1,−1) sector，actual forcing作用为

X=ρ([[1,−2],[0,1]])， S=−ρ([[1,0],[2,1]])。

由于 p factor为global odd，−I作用为−1，故 S本身也是一个 SL₂(F_p) group element的表示。所有 word 的已审 compressed recurrence只使用 X,S、整数幂、H_j、T_j以及

σ=4sin²(πβ)∈R。

因此每个返回 a,b,k 都是 real group-ring operator作用于初始 forcing v。origin averaging P，以及 F1=(XS−I)k、F2=P[(S−I)b−k]，仍是这样的 operators。更一般，完整 E1 的两条 vector rows也具有相同性质。

已审 faithful forcing basis使这些 finite-vector零等价于真实 forcing functions零；可在其正定 permutation inner product中使用 (1.3)，没有将冗余 symbols误当作独立函数。

对 reviewed general two-scale base和prime-affine correction，去掉共同 scalar后，初始 forcing正是

v=−2A_(B_pc)+B_(D²d)。

于是，对任何 word w，完整 forcing条件满足

F1(v)=F2(v)=0
⇔ F1(A_(B_pc))=F2(A_(B_pc))=0
   且 F1(B_(D²d))=F2(B_(D²d))=0。                  (2.1)

D、B_p 为固定 rational unit/relabel operators，不影响 axis/affine 类型。即使允许 d 取 complex或更大数域系数，(1.2)仍成立；不能靠系数域扩大绕过这个 forcing 障碍。

## 3. 结论的精确范围

已审 prime-affine Bernoulli neutral space不能消掉一个原本非零的 axis forcing residual。这一事实对所有 p、所有 integer signs/lifts、所有 words、所有 0<β<1 成立。

它不证明 axis forcing residual总是非零；也不排除在 base 已通过 F1/F2 后，用同时通过这些行的 affine correction修复 rational original low-log rows或最后的 η row。因此没有宣称完整 scalar stabilizer或 all-Euler impossibility。

同样，它不直接覆盖“只在一个 even-character p factor作 affine、其余 odd factor保持axis”的复合 conductor构造：那并非这里的全局 odd affine B_d，不能据本文否定已审 same-conductor even-quadratic selection。

若经过别的 neutral 操作，实际输入已不再是 displayed axis+affine形状，必须重新核其像；不能把 (2.1)套到任意 ambient module。

没有新 fixed loop、capacity或CDT正预算。新的可执行边界是：先独立解决原axis的完整 forcing kernel，再检查 affine 的共同 forcing kernel及全部 rational low-log / single-period rows，不能再把 affine 参数数目当作修复 forcing 的自由度。

## 4. 可选的同样证明的扩展

对任意奇 N，若 axis只在 unit x支撑、affine coefficient d_b在 nonunits上定义为0，且 d odd，则 g⁻¹(x,0)的第二坐标仍为−wx，反向为wx。(1.1)仍逐项成立，甚至不需要 w可逆。因此同一 real group-ring正交引理在该具体 full unit-axis/full unit-affine模型上也成立。

本稿对 Euler 应用只使用已审 prime level4p的实际像；复合N的 input及faithful quotient需另核，不凭此补充自动推广所有应用。

## 阅读导航

[独立审读与准确范围](EULER_AXIS_AFFINE_FORCING_NONCANCELLATION_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#14-r35完整五状态单period行与双变量算术接口)。
