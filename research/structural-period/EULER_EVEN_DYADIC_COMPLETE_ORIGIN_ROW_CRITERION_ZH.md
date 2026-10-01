# dyadic neutral 输入的偶 level 完整 origin 行：保留真正的 infinity +1 通道

2026-10-01。已独立审读通过。只给完整全word判据和实际有限模块中的 +1 通道；尚未构造非1 root 相位返回。

## 0. 输入、关系与已有 neutral 结果的边界

固定奇 M≥3、原非零有理奇 primitive c。允许

f_J=H Σ_(j=0)^J λ_j G_c(2^jτ)，λ_j∈Q，Σλ_j=1。

每个 G_c(2^jτ) 在原target的常数都是 η_c，所以只用同一 η_c=0；Taylor仍在 K=Q(ζ_M)。原 direct average 是 λ₀=λ₁=1/2，已证明一个新增target闭路。本稿不把该例的 target 继承引理扩为任意word。

已读 DYADIC_NEUTRAL_SURJECTIVITY、MIXED_NEUTRAL_RANK、ZERO_CUSP_NEUTRAL_REPAIR：它们允许额外 roots、较大Taylor字段，且验证的是原输入 cusp/cocycle 行，不能当成本族 full Euler 行的满射证明。EULER_PARAMETER_FORCING_PENCIL 的实际像商限制继续保留。

取包含全部所需分支及 Legendre 齐次空间的实际原函数空间 V；F为函数行，原矩阵 X₀=A₀、S₀=A₁。L₂映到真实有限forcing空间W，π:V→W，作用记 X,S。后者可取有限酉表示。所有方程都在实际商上；不要求冗余torsion列字面相等。

β任意0<β<1，z=e(β)。四块实际双Euler状态为 w=(a,b,c,d)。置

κ=(X₀−z⁻¹)c+(z⁻¹S₀−I)d，k=πκ。

选 n>0 使 X^n=I，P=n⁻¹Σ_(j=0)^(n−1)X^j，T=Σ_(j=0)^(n−1)(n−1−j)X^j。定义

R=P(S−I)k，
p=P(S−I)πb+(T/n)(S−I)k。                         (0.1)

### 完整判据

Qw 在origin经有限覆盖全纯，当且仅当：

(E1) R=0，(SX)p=p；
(E2) 令ρ为p的唯一 (S₀X₀)-固定原lift，则
       (S₀−I)κ=(I−X₀)ρ 作为实际原函数；
(E3) 4f₂a−Tc((S₀−I)b−ρ)=0；
(E4) 2Tc(a)−4f₂a+Hc((S₀−I)b−ρ)=0。

ρ的存在、唯一性与原η协议见§3。f₂、Tc、Hc采用已审未平移原行的origin常数规范；如用无冗余实际基，可直接用局部 f₀,f₁,f₂ 行替代。所有原period必须按实际原η关系保留。

若实际W无Fix(SX)，则p=ρ=0，上式退回已审odd-center的OC1–4。偶level不能先把p删掉。

## 1. 本dyadic模块的三个局部增长界

对任何有限dyadic oldform及其Γ(2)返回：

- origin：原f只有非负Puiseux，至多log²；forcing h=L₂f只有非负Puiseux，无log。
- target：G_c(2^jτ)采样的约分cusp分母仍奇，因此没有Mellin的pole项。原f至多log¹及非负Puiseux，log方向是Legendre target齐次解。forcing h的指数严格大于−1（无simple-pole S-fixed例外）。
- infinity：Γ(2) infinity型cusp的theta分支为 θ₂²，具有 Q^(1/2) 因子；G在相应有理cusp至多 ε⁻¹、常数、ε倍收敛Puiseux。故原f是至少 x^(−1/2) 的Puiseux乘有限log；forcing h至多增长 x^(1/2)。

有限dyadic dilation只细化Puiseux分母，不改变这些增长界。target的奇分母无pole理由与已审 direct average §1完全相同，逐个2^j成立。

## 2. 常数一次Euler通道的正确偶level形式

完整forcing origin差分给最高条件R=0。此时 origin logarithm的首对为(p,k)，并有

(X−I)p+(S−I)k=0。                                (2.1)

由 (X−I)T/n=P−I 直接核验。实际Qw可填迫一次forcing period Pβ(p,k)为常数（保留Θ²允许的常数例外）。target差与已审局部注入给

S(p−Sk)=p−Sk。

结合(2.1)等价于 (SX)p=p。写 q=p−Sk，则 Sq=q、k=S⁻¹p−q。

反过来，若R=0、(SX)p=p，pair (p,S⁻¹p) 被两次 full 一次Euler矩阵 B₀、B₁同时固定。其真实period函数全球单值。由§1及Euler积分的局部增长，它在0和1的可能指数都严格大于−1，在∞增长至多 x^(1/2) 加log；单值性去掉fractional/log，故在有限点全纯、∞增长小于一次。Liouville定理使其为常数。

Sq=q且h_q target指数>−1使h_q在target全纯，故闭target Pochhammer P_(β,1)q=0。因而 Pβ(p,k)也为常数。

于是(E1)恰是完整forcing origin log在Θ²后消失的条件，不只最高log条件。此处不使用半参数正性。

## 3. 唯一原infinity lift与真实零period

若(SX)p=p，选任意原lift r。则 (S₀X₀−I)r在Legendre二维齐次核中。该齐次空间的infinity monodromy特征值是−1（可有Jordan），所以 S₀X₀−I 在此核上可逆。唯一扣去相应齐次向量得到

πρ=p，S₀X₀ρ=ρ。

这是原完整矩阵中的有限线性运算。它没有添加新的η关系；若基矩阵含η，ρ也保留这些原数值。

pair (ρ,X₀ρ) 被一次Euler的B₀、B₁同时固定。其实际period因此全球单值。由§1，原输入在∞衰减至少 x^(−1/2)，Euler结果在∞亦衰减（至多 x^(−min(β,1/2)) 乘有限log）。有限0、1点无负整数指数。故该全球单值函数恒为0：

Pβ(ρ,X₀ρ)=0。                                   (3.1)

这里证明的是实际period核，不是把full convolution形式不变量自动宣布为零。

## 4. 三次log迫使(E2)，从而消掉全部未知Euler finite parts

置 q₀=X₀ρ−κ。由(E1)、(2.1)得πq₀为S固定，因此原q₀的target forcing全纯。Legendre局部方程迫(S₀−I)q₀为τH的某个倍数。记

Δ=(S₀−I)q₀=(I−X₀)ρ−(S₀−I)κ。

令t₀=2πi。原origin常数行满足

f₂X₀=f₂，f₁X₀=f₁+2t₀f₂，
f₀X₀=f₀+t₀f₁+t₀²f₂。

f₂下降forcing，且由(0.1)、R=0得 f₂ρ=f₂(S₀−I)b。已审完整三次log行于是化为

c₃=f₂(S₀−I)b/(3t₀)+f₁(S₀−I)κ/(6t₀²)
   =−f₁Δ/(6t₀²)。                               (4.1)

因为Δ是τH的倍数，f₁在该方向非零，c₃=0恰好迫Δ=0，即(E2)。

此时q₀在target全纯，其闭target period为0。结合(3.1)给完整函数恒等式

P_(β,1)κ=−P_(β,0)ρ。                            (4.2)

所以所有 E_nκ 都被原origin闭period的已知Taylor/log行替代，无一项未知一次Euler有限部分残留。

## 5. 最后两行的精确消去

令 f₂a=D，f₂ρ=A=f₂(S₀−I)b，f₁(S₀−I)b=B，f₀(S₀−I)b=C，f_jρ=R_j。由(E2)得

f₂(S₀−I)κ=0，
f₁(S₀−I)κ=−2t₀A，
f₀(S₀−I)κ=−t₀R₁−t₀²A。

若b_β、d_β为已审origin乘子一、二阶对数规范，(4.2)给

E₀κ=−(R₀+b_βR₁+d_βA)。

代入已审全部有限差分行(remaining-period rows §3)，所有digamma/trigamma项相消，得到

c₂=f₂a+[f₁(S₀−I)b−f₁ρ]/(2t₀)。

在c₂=0时，

c₁=f₁a+t₀f₂a+[f₀(S₀−I)b−f₀ρ]/t₀。

用 f₁=−2log16 f₂−iπTc、f₀=(log16)²f₂+iπlog16 Tc+π²Hc，以及f₂((S₀−I)b−ρ)=0，便精确得到(E3)、(E4)。特别 t₀f₂a 的系数不可漏。

## 6. 全部log的充分性

(E1)使forcing双Euler返回的origin非finite部分至多常数倍logx；Θ²将其杀掉。因此L₄Qw右边无log。log⁴常数为0；随后log³由(E2)消失，log²由(E3)消失，log¹由(E4)消失。每层用L₄的唯一ordinary analytic齐次方向由原点常数确定，故消掉整条函数，而非只消有限jet。

全部原输入和两次Euler返回在origin无负幂，故剩余Puiseux经有限覆盖全纯。必要性已经在§§2–5证明。

## 7. even层真正的 +1-sector：忠实primitive basis中的闭式轨道判据

在已审primitive additive forcing基的共同level L=2^hM（h≥1）上，取primitive p=(a,b)，e_(−p)=−e_p。矩阵

C=SX=−I+N，N p=2(a−b)(1,1)，N²=0，

故 C^k p=(−1)^k[p−2k(a−b)(1,1)]。

若某C轨道含−p，其odd轨道和为0，无 +1 向量。primitive L>2排除偶k使C^kp=−p；奇k能做到恰当且仅当存在奇k使L|2k(a−b)，即

v₂(a−b)≥h−1。

因此 +1sector 的基恰来自与其负轨道不同的C轨道对，条件是

v₂(a−b)<h−1。                                  (7.1)

每对取一个有符号完整orbit sum。h=1时为空，恢复odd-M全level2M中心符号。h≥2时包含primitive axis轨道，所以**ambient真实forcing模块**确有非零+1sector。对指定dyadic输入的真正循环子模块，必须再取该模块与上述sector的交；不能把ambient方向自动宣称由允许λ_j取得。

实际可计算且全参数的投影为 E_C=ord(C)⁻¹ΣC^k。在已审忠实primitive basis中，将每个允许seed π(HG_c(2^jτ))作精确distribution展开，先取所有seed的群轨道之线性张成W，再将E_C作用于这些轨道向量；所得E_C W=W∩Fix(C)就是实际sector。不能先投影seed再取群轨道，因为C在偶level不中心，后一步不保持Fix(C)。这里无符号独立性假设。没有在此宣称neutral λ_j的像满射。

## 8. 尚待建设性求解的准确剩余问题

现在偶层候选的全Euler障碍已是(E1)–(E4)，不存在另需猜独立性的Euler E_n。寻找λ_j∈Q、Σλ_j=1与非1相位word时，必须同时满足这些实际函数/原period行，保证输入及首频非零，并保留原K和dyadic尺度成本。

本稿尚不给出这样的word或all-family排除。它提供的是偶层的完整剩余行及真实 +1sector，不把有限原cusp满射移植为这些新行的满射。

## 阅读导航

[独立审读与准确范围](EULER_EVEN_DYADIC_COMPLETE_ORIGIN_ROW_CRITERION_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#9-r30精确局部分母与新矩阵边界)。
