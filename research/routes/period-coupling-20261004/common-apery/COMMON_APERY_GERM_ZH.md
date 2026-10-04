# C/E 的显式共同 Legendre germ：严格低 type、真实消 log，以及 deck cocycle 阻断

日期：2026-10-03。结论状态：新的、可验证的候选 germ / differential-module 输入；**不是** Milnor N12 的证明，也不是满足 CDT 全部不等式的证书。

## 1. 基础正规化

令 L=L(2,χ₋₃)，G=L(2,χ₋₄)。对 (A,B,ℓ)=(10,9,3) 或 (12,32,4)，记 A_i(t)=Σuₙtⁿ、B_i(t)=Σvₙtⁿ，u₀=1,u₁=ℓ,v₀=0,v₁=1，n≥1 时满足

(n+1)²wₙ₊₁−(An(n+1)+ℓ)wₙ+Bn²wₙ₋₁=0。

相应自伴算子为

L_i=((t(1−At+Bt²)∂t)′)+(Bt−ℓ)，L_i A_i=0，L_i B_i=1。

以下仅用 Zagier 的标准输入：C、E 分别有 Apéry 常数 L/2、G/2，且对应的差 B_C−(L/2)A_C 在 t=1/9 全纯，B_E−(G/2)A_E 在 t=1/8 全纯。

取 q=e^{2πiτ}，η_d=η(dτ)：

- t_C(τ)=η₁⁴η₆⁸/(η₂⁸η₃⁴)
- t_E(τ)=η₁⁴η₄²η₈⁴/η₂¹⁰
- A_C(t_C(τ))=(θ₃(τ)+θ₃(2τ))/2，其中 θ₃=1+6Σ(Σ_{d|n}χ₋₃(d))qⁿ
- A_E(t_E(τ))=θ₄(τ)=1+4Σ(Σ_{d|n}χ₋₄(d))qⁿ
- g_χ(τ)=Σ_{m≥1}χ(m)qᵐ/[m²(1+qᵐ)]
- B_i(t_i(τ))=A_i(t_i(τ))g_{χ_i}(τ)

出处：[Zagier, §§5–6](https://people.mpim-bonn.mpg.de/zagier/files/tex/AperylikeRecEqs/fulltext.pdf)。

## 2. 新的共同代数曲线与同一个 period

定义

D=(1−x)³(1+3x)，λ=16x³/D，R=√D（R(0)=1），S=√(1−λ)（S(0)=1），y=(1−S)/8。

恒等式 D−16x³=(1+x)³(1−3x) 给出

R A_C(x²)=₂F₁(1/2,1/2;1;λ)=A_E(y)=:F(x)。

这是严格恒等式：把 Legendre ODE 拉回 λ(x)，并把 C 算子拉回 t=x² 后以 R gauge，所得两个二阶算子的有理系数完全相同；初始值同为 1。E 部分是更简单的 λ=16y(1−4y) 二次变换。`derive.py` 精确输出两个算子差为零。

定义非齐次 germs

U(x)=R(x) B_C(x²)，V(x)=B_E(y(x))。

可把完整代数曲线写成

r²=(1−x)(1+3x)，s²=(1+x)(1−3x)，
R=(1−x)r，S=(1+x)s/((1−x)r)。

它是到 x-line 的 degree-4 biquadratic cover，分歧值仅 ±1、±1/3。Riemann–Hurwitz 给 genus 1。只保留 S（或 y）的 degree-2 cover 也为 genus 1；再添加 R 是非平凡、无分歧的二次 cover。

精确模参数是

x(τ)²=t_C(2τ)，y(x(τ))=t_E(3τ)，R(x(τ))=A_E(t_E(3τ))/A_C(t_C(2τ))。

这里

x(τ)=η(2τ)²η(12τ)⁴/[η(4τ)⁴η(6τ)²]=q−2q³+3q⁵−4q⁷+7q⁹−12q¹¹+⋯。

x 是 Γ₀(12) 的参数；(x,y) 在 X₀(24)；R 的 character 为 χ₋₄/χ₋₃=χ₁₂，需上述无分歧 double character cover。**不是同 τ 的 C/E 对齐，而是 C(2τ)、E(3τ) 的退化映射。** 在选定 q=0 cusp，对 C、E 的 ramification 分别为 2、3。

上述模恒等式也不必依赖猜系数：用 Zagier 的 D_q t=tP(t)A(t)²，代入 x²=t_C(q²)，再用已验证的 period 恒等式，得到 D_q y=3yP_E(y)A_E(y)²，且 y=q³+⋯，所以 y=t_E(q³)。

## 3. 严格 arithmetic type

R∈Z[[x]]：写 R=(1−x)√((1+x)²−4x²)，展开中央二项式即可；常数项 1，因此其逆也 integral。

y∈x³Z[[x]]：令 z=x³/D∈x³Z[[x]]，则 y−4y²=z，故

y=Σ_{k≥1}4^{k−1}Catalan_{k−1} zᵏ。

原始 B_i 的分母 dₙ² 清除可以直接从模表达式证明：g_χ 的 qⁿ 系数是整数/n²；t_i=q+q²Z[[q]]，其反函数 q_i(t)∈t+t²Z[[t]]；乘整数 A_i、再代入整数 inverse 均保留 dₙ² 类型。

因此精确有

d_{⌊n/2⌋}² [xⁿ]U∈Z，d_{⌊n/3⌋}² [xⁿ]V∈Z。

没有因代数 gauge 额外支付逐次指数坏素数费用。已逐项 exact 检验到 n=60；全 n 证明是上述 integral composition 论证。

开头系数：

R=1−3x²+4x³−6x⁴+12x⁵−26x⁶+⋯

y=x³+6x⁵−4x⁶+39x⁷−48x⁸+284x⁹+⋯

U=x²+(11/4)x⁴+4x⁵+13x⁶+35x⁷+(1285/16)x⁸+⋯

V=x³+6x⁵+3x⁶+39x⁷+36x⁸+(2456/9)x⁹+⋯。

## 4. 共同二阶算子、四阶闭包与可用 type array

记 Lx=∂x²+p∂x+q，其中

p=(3x³−9x²−3x+1)/[x(x−1)(x+1)(3x−1)]，
q=36x(x+1)/[(x−1)²(3x−1)(3x+1)²]。

则 Lx F=0，且

Lx U=c=4R/[(1−x²)(1−9x²)]，
Lx V=e=λ′²/[16λ(1−λ)^{3/2}]。

c,e∈Z[[x]]；e 开头为 9x。二者的 logarithmic derivatives α=c′/c、β=e′/e 均为 Q(x) 有理函数，且 α≠β。故存在明确二阶有理算子 M annihilating c,e，M∘Lx annihilates U,V。可用

M=∂²−[(α′+α²−β′−β²)/(α−β)]∂−(α′+α²)−M₁α。

`derive.py` 给出 α、β、M 的完整因式分解表达式；M 的额外四次多项式零点只是此标量表示的 apparent singularities。

若假设 G=ρ√3 L，ρ∈Q_{>0}，令 K=Q(√3)，H=V−ρ√3U。可取候选 differential basis H, θH, c,e（θ=x∂x）。在固定非零 ρ 下它的 rank 为 4：forcing characters 独立；齐次 Legendre rank-2 系统在有限代数 pullback 下仍不可约；下面的 forced log² 证明扩张非平凡。

类型数组可用两行 (0,0)、两行 (1/2,1/2)，基础 CDT 加权费用 τ(b)=(5+7)/16=3/4。这里没有声称对应解析映射已满足 CDT 不等式；更没有把 U、V 各自误列成在目标 cusp 都 overconvergent 的四个函数。

## 5. 目标 cusp 真实消 log，但必须在正确局部参数上

x=1/3 时，λ=1，y=1/8，x²=1/9，R=4/(3√3)。因此

H=[B_E−(G/2)A_E](y)−ρ√3 R [B_C−(L/2)A_C](x²)

在该 genus-1 curve 的局部参数上全纯；不涉及未知 logarithmic period。由于 S 有 √(1−3x)，这不自动等于 x-plane 上全纯。可用 integral pullback x=z(2−3z) 在 z=1/3 解开这处二次分歧，且仍保留第3节的 denominator types。

任何容量/holonomy 估计都必须计入该分歧与所有其他 bad lifts，不能把“消 log”偷换成“在 x-plane 删除 +1/3”。

## 6. 三个其他有限 bad points 的精确原因

### x=−1/3：不可抵消的 forced log²

令 δ=x+1/3→0⁺。有 R∼(8/3)√δ，λ∼−1/(12δ)，y∼−1/(16√3√δ)。原 E 非齐次方程在 y=∞ 强制

B_E(y)=(log(−y))²/(64y)+O(log(−y)/y)。

系数 1/64 由直接代入 L_E B_E=1 得到，和 connection constants 无关。因此

V(x)=−(√3/16)√δ(logδ)²+O(√δ logδ)，
U(x)=O(√δ logδ)。

任何 ρ 都不能抵消该 log²；有限 ramification 也不能去掉 log²。

### x=1：同样有 E 的 forced log²

D 在 x=1 是三阶零，y→∞，R∼const·(1−x)^{3/2}。U 至多为 (1−x)^{3/2}log(1−x)，而 V 有非零 (1−x)^{3/2}log²(1−x)。仍不可消。

### x=−1：纯已知 π² 的剩余 log

从 0 经上半 x-plane 绕过 −1/3，再趋近 −1，E 的 y 从上半平面趋近 1/8；C 的 t=x² 则从下侧越过 1/9 后趋近 1。C 对应 τ_C=−1/3 的连接常数

g₃(−1/3)=L/2−(4i√3/9)ζ(2)，而 E 为 G/2。

所以 H/F 的局部常数为 +(4iρ/3)ζ(2)，非零。反向绕路给相反符号。这里不是未知 log 周期，而是明确的 Tate/π² 项。

∞ 也不能随意填掉：C 方程在 t=∞ 强制 log²(t)/(18t)，故 U 的 continuation 在 x=∞ 有非零 log² 项。

## 7. 用户指定 character deck 的精确 affine transport

取

γ=[[5,1],[24,5]]，j=24τ+5。

它在 Γ₀(24)，保持 x,y，翻 R。对 C(2τ)、E(3τ) 对应

γ_C=[[5,2],[12,5]]，χ₋₃(5)=−1；
γ_E=[[5,3],[8,5]]，χ₋₄(5)=+1。

令 c₀(τ)=g₃(2τ)，e₀(τ)=g₄(3τ)。确切公式是

j c₀(γτ)+c₀(τ)=(12τ+3)L+(4i√3π²/9)(6τ+1)，

j e₀(γτ)−e₀(τ)=(12τ+2)G−3iπ²(τ+1/4)。

证明：weight-3 Eisenstein 的 Eichler transform 给右侧次数≤1；在 τ→0 和 τ→i∞ 的边界值确定常数项与一次项。所需精确边界值：

g₃(2/5)=L/2+(4i√3π²/45)，g₃(5/12)=L/2+(i√3π²/9)，
g₄(3/5)=G/2−3iπ²/20，g₄(5/8)=G/2−iπ²/8。

它们通过有限 cyclotomic field sums 严格计算，见 `cocycle.py`。另在两个复 τ 上各自验证，误差 <5×10⁻⁵⁹；数值只作 regression，不作为证明。

设 H₊=V−ρ√3U，H₋=V+ρ√3U。因 F(γτ)=jF(τ)，在 G=ρ√3L 假设下

H₋(γτ)=H₊(τ)+F(τ){jG+iπ²[−3τ−3/4+(4ρ/3)(6τ+1)]}。

**结论：deck 的实际 transport 确实翻 C period character，但还留下 jG·F。剩余不只是已知 π² cocycle。仅用固定 π² translation 不能修复；直接减 G-period 会引入未获代数性的 period 系数，失去原 K[[x]] arithmetic germ 的输入。**

中心化 gχ−Lχ/2 的 transport 只有 π² 多项式，正好解释这个现象：H₊ 在原关系下自动中心化，而 H₋ 中心化后仍多一个 G。

## 8. 共轭 embedding 的一般 cusp 检查

对任意有理 cusp，沿 q=rζ 的径向极限，gχ 的有限部实部总是 Lχ(2)/2。非极项使用 Re(z/(1+z))=1/2（|z|=1,z≠−1）；极项使用 −1/(e^{εm}−1)=−1/(εm)+1/2+O(εm)，先减去明确的 1/ε 项再取极限。

所以 H₋/F=g₄(3τ)+ρ√3g₃(2τ) 的有限部实部恒为 G；换另一个普通 modular cusp 不会自动给负 embedding 同等消 log。

X₀(24) 的 cusp 代表可选 ∞,0,1/2,1/3,1/4,1/6,1/8,1/12。除原 q=0 的 ∞ 外：

- 0：正 embedding 的目标 cusp；原关系可消 log
- 1/2、1/4、1/6、1/8：至少一条 Eichler integral 有非零极项，导致 forced log²
- 1/3：正 embedding 仍留 +(4iρ/3)ζ(2)
- 1/12：正 embedding 仍留 iπ²/16=3iζ(2)/8（此处 g₃(1/6)=L/2）

对每个坏 cusp 仍须区分具体 branches、gauge zeros 和 meromorphy；以上数据已经足够否定“character deck 自动给另一个 embedding 可去性”。

## 9. 与 CDT 的关系和精确剩余问题

CDT [Remark 8.2.42](https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf) 的 number-field 版本允许每个 embedding 使用各自解析映射。本构造提供新的 arithmetic 输入：rank-4、基础费用 3/4、显式 genus-1 cover、一个 embedding 下的真 overconvergence 和完整主要 bad-cusp 原因。

尚未证明的关键：在一个 embedding 有目标 cusp 填充、另一个没有时，能否构造满足 CDT 高阶 holonomy / characteristic 数值门槛的 separate maps。不能把 rank/type 的下降当作已经跨过这个门槛。

## 可重放文件

- `derive.py`：共同 Legendre 算子、forcing、四阶闭包的 symbolic exact 验算
- `check_series.py`：至 n=60 的有理数系数、模退化恒等式、分母清除 regression
- `EXACT_CHECKS.json`：系数和通过结果
- `cocycle.py`：cyclotomic exact 边界值与 affine transport regression

只使用低计算量有理多项式/级数和少量高精度 Lambert sums；

## 独立审读补充：rank 与目标极点清除

2026-10-03 arithmetic 审读已核验核心 pullback、R/y 全素数整性、U/V types、c/e 整性和 period 相消式。补全两处严谨性：

1. rank-4 可用 monodromy 直接证明。c,e 的不同二次 characters 给 forcing image dimension 2。若 H,H′,c,e 在 C(x) 上有关系 aH′+bH+Ac+Be=0，先在有限代数 cover 上杀掉 c,e 的有限 monodromy；绕 −1/3 的 forced log² 产生非零齐次差 ΔH，并且它也满足 a(ΔH)′+bΔH=0。这与有限 pullback 后 Legendre rank-2 系统的 irreducibility 矛盾。

2. CDT number-field statement 要 holomorphic pullbacks，不能只说 meromorphic 足够。目标 curve 参数记 s，则 c=O(s⁻²)、e=O(s⁻³)、θH=O(s⁻¹)。用 x=z(2−3z) 解目标平方根后，把全部四个 basis functions 共同乘 (1−3z)³；这是常数项1的整数多项式，清除该处全部极点，同时保持 types 与线性独立性。其他 maps 的极点也必须单独清除，不能仅凭这一个局部 multiplier 宣称全局 holomorphic。
