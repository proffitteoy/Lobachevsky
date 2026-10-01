# 六分之一候选的完整剩余 origin 行：两条显式有理障碍与一阶 Euler 有限部分

2026-10-01 03:24 UTC。已独立审读通过的前置推导。主猜想未证明；没有新可填 cusp、scalar stabilizer 或 CDT 证书。

## 0. 本次结论

对本文 §1 自足重证且配套审读 §1 已核准的特殊最高 forcing 核，取奇 M、奇有理系数 c、c_(4a)=−c_a、β=1/6 或5/6，保持原 canonical f、仅假设 η_c=0。此处不依赖先前特殊核稿的其它断言或成本讨论。但返回 g=BAB⁻¹ 的 Y 还有以下**完整**条件：

1. 两条明确的有理 Bernoulli 行 ρ₃(c)=ρ₂(c)=0；它们控制整个 log³、log² 系数函数，而非只留下任意高阶 jets
2. 对所有 n≥0，一条显式一阶 Euler target 有限部分行 E_n 作用于 A₀A₁⁻¹v，须等于下文已知局部项的负值；这些恰是剩余全部 log¹ 条件

第二次 Euler 的未知有限部分完全不进入任何 logarithmic 行。新的未归约 connection 数据只需来自**第一次** Euler 的 target 块。

本稿没有证明这些有限部分行独立于原 η，也没有证明其在剩余有理子空间上不可能全部消失。不能把“显式表达仍含未知 period”说成其数值独立性定理。

## 1. 对最新 torsion 符号证明的独立检查

在 level2M，X(a,b)=(a−2b,b)、S(a,b)=(a,b+2a)。对 gcd(a,M)=1，S⁻¹(a,0)=(a,−2a)，SXS⁻¹(a,0)=(5a,8a)。固定偶数第二坐标及第一坐标的奇偶后，X 轨道长恰 M。

取 μ≡−4a mod M、μ≡a mod2，则 −2μ≡8a mod2M，且 5a 与 μ 奇偶一致，所以两个轨道和严格相等。axis 两列 c_(2⁻¹j)−4c_j 与−4c_j 均在 μ 下不变：由奇性和 c_(4j)=−c_j 得 c_(−4j)=c_j。因此 Tv=Qv 是自由符号空间中的恒等式，下降实际 forcing quotient 不需独立性假设。

同时 distribution F_w(2τ)=2 Σ_(z²=w)F_z(τ) 给 G_w=F_w−4ΣF_z，规范与最新稿一致。没有把该 forcing 商恒等式提升成原函数或卷积函数固定。

## 2. 返回向量与局部最高次数

本节 X=A₀、S=A₁ **现在表示完整原输入行 F 的矩阵**，不是仅 forcing 商。v 为 canonical 指定向量，Xv=v，u=S⁻¹v，z=e(β)，s=2−z−z⁻¹=1。

直接由完整四块矩阵得

D_g e=(v,−u,u−v,(z−1)u)。                         (2.1)

令第一次卷积矩阵 B₁=[[I,0],[X−z⁻¹,z⁻¹S]]。则

(B₁−I)(u−v,(z−1)u)=(0,Xu)。                    (2.2)

这是未丢掉任何 η-cocycle 的完整式。

设 Z=K(h)_g，h=L₂f。已核 forcing 核给 Z=a(x)logx+b(x)+非整数非负 Puiseux；不存在 log²。由 L₄Y_g=Θ²Z，Y_g 的 log⁴ 系数函数满足齐次 L₄ 方程，其原点常数须为0：Θ⁴(c₄log⁴x) 的常数是24c₄，而 Θ²Z 没有 x⁰ 常数。因此整条 log⁴ 函数为0。这里用了 L₄ 的唯一 ordinary analytic 齐次方向，不把 Θ² 的常数例外漏掉。

下面所有 logarithmic 项均为整数幂；原 torsion 非整数 Puiseux 部分不含 log，两次 Euler 只有整数共振增添 log。无负幂由已审闭 Euler 缩圈估计保证。

## 3. 全部 n 的实际 period-row：统一有限差分推导

记 t=2πi、L=logx。将原完整行的**整数 Puiseux 部分**写为

Σ_(n≥0) x^n (f_(0,n)+f_(1,n)L+f_(2,n)L²)。

f_(j,n) 均来自已知 theta/torsion Fourier 展开。特别在 n=0，令 h₀=log16，ell 只在 π²τH 列为−iπ，hrow 只在 π²H 列为π²，则

f₂=f_(2,0)， f₁=−2h₀f₂+ell， f₀=h₀²f₂−h₀ell+hrow。

普通 torsion 列 f₂=(2/3)B₃(b)，2-old 列 f₂=(8/3)B₃(b)。

对 α=β 或1−β 定义实际 origin Pochhammer 乘子

m_(α,n)(r)=Γ(α+n+r)/[Γ(α)Γ(1+n+r)] · [e(α)e^(tr)−1]/[e(α)−1]。

设 k_(α,n)=m_(α,n)(0)，b_(α,n)=m'_(α,n)(0)/k_(α,n)，d_(α,n)=m''_(α,n)(0)/k_(α,n)，e_(α,n)=m'''_(α,n)(0)/k_(α,n)。这是对 x^(n+r) 的归一化闭周期直接 Beta 计算；对 log 多项式按 r 求导。因此无需另猜 connection 常数。

以下每个 n 单独应用，省略 n 下标；置 k=k_(β,n)、b=b_(β,n)、d=d_(β,n)、Y=S−I。第一次实际 period-row Pβ 的 x^n L^j 行记 r_j，按 origin、target 两块排列：

r₃=(0, k f₂Y/(3t))，
r₂=(k f₂, k[f₁+(2b−t)f₂]Y/(2t))，
r₁=(k[f₁+2bf₂], k[f₀+(b−t/2)f₁+(d−tb+t²/6)f₂]Y/t)，
r₀=(k[f₀+bf₁+df₂], E_n)。                       (3.1)

E_n 是第一次 target Pochhammer 块的真实 x^nL⁰ **有限部分行**，路径及支取已审 REPORT 的同一 corridor：

P_(β,1)(x)=cβ ∫_[α_x,α_1] u^(β−1)F(u)(x−u)^(-β)du，
cβ=(sinπβ/π)/[(z−1)(1−z⁻¹)]。

精确定义 E_n：从此归一化闭积分的收敛 Puiseux-log 展开中删去所有低于 n 的 Puiseux 幂、x^n 的非零 log 幂，取 x^(−n) 后的有限部分。等价于其局部 Mellin transform 在 s=−n 处的 (s+n)⁻¹ 系数；高 log 对应高阶 pole，不混入该 residue。该定义包括 integrand 的所有实际继续支，不能换成未指定支的普通 [0,1] 积分，也不能遗漏 endpoint regularization。E_n 是明确一阶 Euler 全局周期，非可任意选定的常数。

(3.1) 可独立由实际 monodromy 检查：origin 块 A(L) 已由 m 给出；target 块 C(L) 满足 C(L+t)−C(L)=A(L)(S−I)。用

1/(e^(tD)−1)=1/(tD)−1/2+tD/12−⋯

求其正次 log 系数，得到恰上述 r₃,r₂,r₁；只有常数 E_n 未被该差分方程决定。

现在置 k'=k_(1−β,n)、b'=b_(1−β,n)、d'=d_(1−β,n)、e'=e_(1−β,n)。第二次 origin 块的四行是

C₃=k'r₃，
C₂=k'[r₂+3b'r₃]，
C₁=k'[r₁+2b'r₂+3d'r₃]，
C₀=k'[r₀+b'r₁+d'r₂+e'r₃]。

第二次完整 Q 的正次 log 行 q_j=(origin块,target块) 为

q₄=(0, C₃(B₁−I)/(4t))，
q₃=(C₃, [C₂−3tC₃/2](B₁−I)/(3t))，
q₂=(C₂, [C₁−tC₂+t²C₃/2](B₁−I)/(2t))，
q₁=(C₁, [C₀−tC₁/2+t²C₂/6](B₁−I)/t)。          (3.2)

这是**所有 n≥0 的整条 coefficient function**，不是有限 jet。第二次 target 的常数从不进入 q_j，j≥1。

对本候选，代入(2.1)–(2.2)：

[x^nL]Y_g
 =C₁(v,−u)+[C₀−tC₁/2+t²C₂/6](0,Xu)/t
 = (k'/t) E_n Xu + J_n，                         (3.3)

其中 J_n 就是上一行删掉 C₀ 中的 k'(0,E_n) 后剩余的完全已知局部表达。该式明确指定了 period 的向量及系数；不把整个 q₁ 重新命名成“未知行”。k'≠0。

## 4. n=0 的 log³/log² 精确简化

令 δ=(S−I)Xu。以 Hcoeff、τcoeff 指完整输入坐标中 π²H、π²τH 两个坐标的线性行（不是实际函数值）。最高 forcing 已消失给 f₂δ=0。

定义

ρ₃=τcoeff(δ)−4f₂u，
ρ₂=4f₂u−2τcoeff(u)−Hcoeff(δ)。

设 d₀=2ψ(1)−ψ(β)−ψ(1−β)，h=log16+d₀。由(3.2)直接代数化简：

[x⁰L³]Y_g = −ρ₃/(24πi)，
[x⁰L²]Y_g +3h[x⁰L³]Y_g = ρ₂/8。               (4.1)

符号规范 ell=−iπ τcoeff、t=2πi；第一式的负号不可漏。

具体核第二式时，bβ+b_(1−β)=t−d₀；所有二阶 multiplier 导数乘 f₂δ 而消失。故

c₂+3h c₃=ell(u)/(2t)+f₂u/2+hrow(δ)/(2t²)，

恰为ρ₂/8。这提供了对 trigamma 项消失的独立检验。

## 5. 两条行仅用原 η 与有理 Bernoulli

给出无需大矩阵的单项公式。对 d∈{1,2}，权重 w₁=1,w₂=−2，a∈(Z/M)×，令 k=−2/d，p=(a/M,0)，p'=(a/M,{ka/M})，p''=({5a/M},{ka/M})。

使用 REPORT §6 的无量纲 cocycle A_l/π²、B_l/π²（下文简称 A_l、B_l）。D(a)=(2/3)B₃(a/M)，C(a,0)=−η_(a/M)/π²，其它 C 是明确有理 Bernoulli。则

ρ₃(c)=Σ_(a,d)c_a w_d[-2B_k(p)−4dA_k(p)+dA_(−k)(p'')+(8/3)d²B₃({ka/M})]，
ρ₂(c)=Σ_(a,d)c_a w_d[(8/3)d²B₃({ka/M})−2dA_k(p)−B_(−k)(p'')]。 (5.1)

由 cocycle 公式逐项：

ρ₃(c)=−10η_c/π²+R₃(c)，
ρ₂(c)=−4η_c/π²+R₂(c)，                         (5.2)

R₃、R₂ 是完全有理行。没有对 η_c 施任何 Galois/字符投影。唯一可能看似出现其它 η 的项是 C_(b,−5a)−C_(b−(2/d)5a,−5a)：在 M=5 时两点相同，严格相消；其它奇 M≥3 时其第二坐标非零。因此(5.2)全参数成立。

在原 η_c=0 下，(4.1)所需两条条件恰为 R₃(c)=R₂(c)=0。

## 6. 为什么两个常数控制整个 log³/log² 函数

写 Y_g=Σ_(j=0)^3 y_j(x)L^j+非整数 Puiseux，Z=a(x)L+b(x)+非整数 Puiseux。L₄=Θ⁴−x(Θ+1/2)²(Θ+β)(Θ+1−β)。

L₄Y_g=Θ²Z 的右侧至多 log¹。故 y₃ 满足 homogeneous L₄；其 ordinary analytic 解空间一维，给 y₃(0)=0⇒y₃≡0。随后 y₂ 同样满足 homogeneous L₄，给 y₂(0)=0⇒y₂≡0。

因此在本 family 里，R₃=R₂=0 确切消掉**整条** log³ 与 log²，而不需额外检查后续系数。没有把它推广到最高 forcing 核以外的输入。

综上，gY 经有限覆盖在 origin 全纯，当且仅当

R₃(c)=R₂(c)=0，
(k_(1−β,n)/t) E_n Xu+J_n=0，对所有 n≥0。          (6.1)

所有非整数幂都非负，故没有另漏 Laurent 主部。该判据保留完整 log¹ 周期条件；不是稳定子字面坐标判据。

一个独立等价压缩：若 Z=a(x)L+⋯，则最后一行等价于 a(x) 为常数且 y₁(0)=0。因为 positive-log recurrence 的右端是 Θ²a(x)，而 L₄ 只有一个 ordinary analytic 齐次方向。a(0) 本身被 Θ² 消掉，不应错误要求为0。

## 7. 精确有限层检查，及其边界

原推导脚本（指纹见本轮来源记录） 使用原普通/2-old 规范，完整 U_l cocycle 和 T² action。它检验 U₂U_(−2)=I，并在有理候选子空间 c_(−a)=−c_a、c_(4a)=−c_a 上精确计算 R₃,R₂。

例：M=5，按脚本 nullspace 基得到两行

R₃=(−88,−112)/25，R₂=(−48,−72)/25，

行列式为960/625≠0。因此 M=5 的所有非零候选已被 log³/log² 排除，无需新 Euler period。

M=13、29、37、61 的候选维数亦为2，两行秩2，同样排除这些具体层。

M=25 的候选维数2，R₃=(32,48)/625，R₂=(−48,−72)/625，秩1；这是真实尚未排除的有理方向，不应误报秩2。M=41 维数4，两行秩2；M=65、85 维数8，两行秩2。有限表仅验证实现及展示新增筛选；不替代任意 M 的定理。

当前剩余：在 R₃=R₂=0 的非零候选空间，需计算/约束(6.1)的实际 E_n Xu。尚未证明仅原 η_c=0 会使它们自动满足，也未证明额外 period 的独立性或必非零。主猜想、完整新 cusp 及 adelic 容量问题均保持未完成。

## 阅读导航

[独立审读与准确范围](EULER_SIXTH_PARAMETER_REMAINING_PERIOD_ROWS_REVIEW_ZH.md)；[本轮当前结论](ACTIVE_PROOF_MAP_ZH.md#7-r28实际算术接口与完整三段词分类)。
