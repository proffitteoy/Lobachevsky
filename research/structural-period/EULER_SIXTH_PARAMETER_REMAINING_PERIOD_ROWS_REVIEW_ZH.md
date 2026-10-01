# 六分之一候选完整剩余 period-row 独立审读

2026-10-01。审读源 EULER_SIXTH_PARAMETER_REMAINING_PERIOD_ROWS_ZH.md，SHA256 4dfb2c41eb2b3a8116ae545783c3de07d67a416194d50fa284098a9f836a2aa3。**在正文明确范围内通过，无需数学修订。** 未改动原稿或冻结接口，

输入接口为本目录已审 EULER_FULL_MONODROMY_ZH.md §§1–2、6 的实际 Pochhammer 路径、完整冗余输入行及 cocycle，以及正文 §1 自足重证、本审 §1 独立核准的 canonical 奇 level、c_(−a)=−c_a、c_(4a)=−c_a、β=1/6或5/6 的最高 forcing 核。下文独立核验其与新稿所用对象的一致性；不套用 homogeneous rank4 quotient 给一般 forcing 减秩。

## 1. 同一输入、torsion 核与完整四块返回

直接分奇偶项求和，Σ_(z²=w)F_z(τ)=F_w(2τ)/2。因此 canonical G_w=F_w−2F_w(2τ)=F_w−4ΣF_z，原 ordinary/2-old 权重1、−2与 level2M 的1、−4、−4严格一致。

在 forcing 符号上 S⁻¹(a,0)=(a,−2a)、SXS⁻¹(a,0)=(5a,8a)。相关固定偶数第二坐标、固定第一坐标 parity 的 X 轨道长度为M。μ≡−4a modM、μ≡a mod2 确给 −2μ≡8a mod2M，故所写两个平均轨道相同。由奇性及 anti-4 条件，axis 两列在 μ 下不变，得到整个 forcing 向量 Tv=Qv，而非仅零 cusp 值。

然后必须切换回完整输入矩阵 X=A₀、S=A₁，不能沿用 forcing quotient 的坐标。令 u=S⁻¹v。独立用 full D₀,D₁ 及 Xv=v、z+z⁻¹=1 求逆和相乘，确得 D_g e=(v,−u,u−v,(z−1)u)。再次直接相乘得 (B₁−I)(u−v,(z−1)u)=(0,Xu)。这里保留全部齐次与 η-cocycle 坐标。

原输入局部由 log²乘 ordinary series、log乘 ordinary series、ordinary series 和无 log 的非整数非负 Puiseux series组成。局部 Euler origin 项只乘同指数的 Beta 系数；target 项的非整数部分解非共振有限差分，整数共振至多增加一层 log。每次近 u≈x 的缩放保持非负 exponent，远段展开只产生非负整数幂。因此两次 Euler 后没有遗漏负 Laurent 主部，也没有非整数幂乘 log 的隐藏条件。

## 2. origin Pochhammer multiplier 的精确规范

在原闭轮廓、原 commutator convention 下，将局部输入替为 x^(n+r)，origin monodromy 变为 e(α)e^(2πir)。闭区间系数相对于 r=0 正好多出

[e(α)e^(tr)−1]/[e(α)−1]，t=2πi。

开 Beta 积分另给 Γ(α+n+r)/[Γ(α)Γ(1+n+r)]，故正文 m_(α,n)(r) 正确。对于 r 接近0，两端实指数仍可积；在 r 上求导得到全部 log 多项式，无遗漏的 factorial。r=0 给 k_(α,n)=(α)_n/n!，特别 n=0 给1。

独立求 logarithmic derivative 后，在 n=0 得

b_β+b_(1−β)=ψ(β)+ψ(1−β)−2ψ(1)+t=t−d₀。

其中两项 monodromy derivative 之和恰为t，而不是0或2t。这正是后面 log16+d₀ 的规范来源，不能随意改成开 Euler 积分的 multiplier 后仍沿用同一 full 矩阵。

## 3. 所有 n 的正次 log 行及唯一新有限部分

由实际 period monodromy，第一 target 的整数幂 log 多项式 C 满足 C(L+t)−C(L)=A(L)(S−I)。对 quadratic A，差分逆的正次部分为

(1/t)∫A dL−A/2+tA'/12，

常数另由实际积分确定。展开逐项给正文 (3.1) 的 r₃、r₂、r₁；origin 的 r₀为 k(f₀+bf₁+df₂)。该推导对每个 n≥0，未将 n=0 的 multiplier 偷用于其余 n。

第二次 origin 在三次 log 多项式上求参数导数，给 C₃=k'r₃、C₂=k'(r₂+3b'r₃)、C₁=k'(r₁+2b'r₂+3d'r₃)、C₀=k'(r₀+b'r₁+d'r₂+e'r₃)。再次对 cubic C 作同一差分逆，恰给 (3.2) 的 q₄、q₃、q₂、q₁，包括 −3t/2、t²/2、t²/6 的全部系数。下一 Bernoulli 导数项只影响常数，不改变任何正次 log 行。

所以第二 target 的未知常数不进入任何正次 log coefficient；第一 target 的常数 E_n 仅经 C₀进入最终 q₁。代入完整返回向量及上节 (B₁−I) 恒等式，E_n 的系数确为 (k'/t)E_n Xu，k'≠0。这保留了原 actual row，而不依赖 period row 满秩。

E_n 的有限部分规范由实际第一 target 闭 Pochhammer、c_β、原 corridor 和全部继续支共同固定。其定义不是一个可任意选择的 integration constant。局部 Mellin transform 中 x^nL^j (j≥1) 只贡献 s=−n 的高阶 pole，其 simple residue 为0；x^n 项贡献 simple residue。因此正文的有限部分与 Mellin residue 两种定义一致。有限分母 Puiseux 指数的非共振差有正下界，multiplier 及其有限阶导数至多 polynomial growth，故这些在较小圆盘内确为收敛的 coefficient functions，不只是形式 jets。

## 4. n=0 的两条有理障碍及所有符号

置 δ=(S−I)Xu。forcing 核给 f₂δ=0；也可直接看 δ 的 torsion 二次行是 B₃(−4ka/M)−B₃(ka/M)，由 c_(−4a)=c_a 求和为0。canonical axis 向量另有 f₂v=f₁v=0。

从 (3.2) 独立先化出

c₃=f₂u/(3t)+ell(δ)/(6t²)，

并使用 ell=−iπ·τcoeff=−t·τcoeff/2，得到 c₃=−ρ₃/(12t)=−ρ₃/(24πi)，负号核准。

再以 b+b'=t−d₀、h=log16+d₀ 化简第二行，得

c₂+3h c₃=f₂u/2+ell(u)/(2t)+hrow(δ)/(2t²)=ρ₂/8。

所有二阶 multiplier derivatives 都乘 f₂δ，因此严格消失；未把 trigamma 常数以未证的 period 关系置零。hrow=π²·Hcoeff 与 t²=−4π² 的符号同样核准。

## 5. 只使用原一条 η_c=0

独立从完整 U_l cocycle 求普通和2-old单项。令 k=−2/d，u 的齐次 coordinates 为 B_k(p)、dA_k(p)。X 的 torsion 参数从 (a,ka) 变为 (5a,ka)，并在两个齐次 coordinates 添加同一个 −(8/3)d²B₃(ka/M)。再作用 S 后，δ的齐次项给正文 (5.1) 的全部系数。

在一项中，A_k(p) 的 η 部分为 kη_a/π²，B_k(p) 的为 −η_a/π²。因此 ρ₃单项含10η_a/π²、ρ₂含4η_a/π²；乘 ordinary/2-old 权重并求和，1−2=−1，恰得 −10η_c/π²、−4η_c/π²。

其它 C 的第二参数为非零 rational residue。唯一例外条件为 M|5a；由于 a primitive 且 M奇≥3，只能 M=5。此时 C_(b,−5a) 与 C_(b−(2/d)5a,−5a) 的两个参数均相同，完全相消，不能将其中任何一项另设为0。由此全 M 的 rational R₃、R₂成立，不需对 η_c 作字符/Galois 投影，也不需置零其它 η_a。

审查者另写独立复算脚本，直接从上述单项 cocycle 公式计算，未运行作者脚本作替代证明。它逐 primitive 单项验证 odd M=3..101 的 η系数，精确重现正文所有列出的维数与秩：M=5,13,29,37,61 的二维候选均秩2；M=25 的两行为 (32,48)/625 和 (−48,−72)/625，确为秩1；M=41 为维4秩2，M=65,85 为维8秩2。M=5 的 determinant 为960/625。这些检查是实现校准，非全参数证明的替代。

## 6. 从常数到整条函数：必要与充分范围

forcing 核消去 Z 的整条 log²函数，所以 Z=a(x)L+b(x)+非整数非负Puiseux。两次 Euler 的最高可能 log 次数为4。由 L₄Y_g=Θ²Z，log⁴ coefficient 满足 homogeneous L₄；在 x⁰无 log项处，Θ⁴(c₄L⁴)=24c₄，而右端无此常数，故 c₄=0。

L₄=Θ⁴−x(Θ+1/2)²(Θ+β)(Θ+1−β) 在 origin 的 ordinary analytic 齐次解由常数项唯一确定：n≥1 时递推的首系数为 n⁴≠0。因此 y₄≡0。随后 y₃满足同一 homogeneous 方程；ρ₃=0 给 y₃(0)=0，故整条 y₃消失。再后 y₂同理，ρ₂=0 给整条 y₂消失。这里依次使用完整 forcing 核和前一层消失，不是把任意高-log常数的消失无条件升级为完整函数消失。

在此之后唯一剩余 logarithmic 条件正是每个 n 的 (k'/t)E_nXu+J_n=0。结合非负 Puiseux及有限分母，全部这些条件成立当且仅当该返回 scalar germ 在某有限覆盖上全纯。并非四块向量字面固定，更非 g 固定原 Y。

正文的等价压缩须理解为已消去 log³、log² 后：L₄y₁=Θ²a。故 y₁≡0 等价于 a为常数且 y₁(0)=0；a(0) 本身被 Θ²杀掉，无须也不应另加 a(0)=0。该压缩不把全部一阶 Euler connection 数据变成已知 Bernoulli 常数。

## 7. 审定范围与尚缺项

通过：同一 canonical 输入的最高 forcing 核衔接、完整四块返回、全部 n 的实际 origin/target log 行、第一 target 有限部分的严格规范、两条 rational Bernoulli 障碍、只保留原单一 η关系、log³/log²整函数消失及剩余完整 log¹ iff 判据。

未得到：E_n Xu 在剩余有理方向上的数值或线性独立性、全 M 无剩余方向、gY实际可填的新实例、g 的 scalar stabilizer、整个 filled surface、CDT有效独立秩或完整 adelic 不等式。有限矩阵维数及 finite scans 均未被用来推这些结论。原稿已正确保留这些边界。

## 8. 特殊最高核前提的独立性补记

本稿所用的特殊六分之一候选前提只有：canonical恒等式G_w=F_w−4Σ_(z²=w)F_z；奇M及奇、anti-4系数使两条parity轴列在μ下不变；level2M轨道恒等式给Tv=Qv；以及β=1/6或5/6使s=4sin²(πβ)=1，遂得完整最高forcing行R=0。源稿§1及本审§1已独立覆盖前三项，源稿§2和本审完整块计算覆盖最后的参数专化及实际forcing使用。

因此这些特殊前提并不需要将未刊前驱 特殊六分之一最高核前稿（未作为额外受信证明） 当作额外受信证明。该前驱的字符分类、候选存在性、Taylor域说明、432缩放、finite-place成本及其它研究边界均未被本篇剩余行定理使用。一般canonical非零性、完整输入矩阵、实际period-row与局部增长接口仍来自本审已明示的独立审定REPORT等接口，而不是从前驱的其它主张引入。本补记只澄清已审依赖范围，不增加新的数学结论。
