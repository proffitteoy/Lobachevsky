# 同 level 24 的 C(4τ)/E(3τ) 升级与非代数补偿 D0

2026-10-03。此文件保留旧 C(2τ)/E(3τ) 冻结稿，并记录新升级。尚未得到 CDT 正预算或 Milnor N12 证明。

## 1. 显式 2-isogeny，不增加 level 或曲线

沿用 D=(1−x)³(1+3x)、R=√D、r²=(1−x)(1+3x)、s²=(1+x)(1−3x)。令

w=rs=√((1−x²)(1−9x²))，
z=(1−3x²−w)/2，
h=(5−9x²+3w)/8。

在 q=0 取 w(0)=1。精确恒等式为

z(x(q))=x(q²)，t_C(4τ)=z²，
h=A_C(t_C(4τ))/A_C(t_C(2τ))。

其中 z 的 eta quotient 为 η₄²η₂₄⁴/(η₈⁴η₁₂²)，h 的 eta quotient 为 η₂³η₈⁶η₁₂³/(η₄⁹η₆η₂₄²)。二者均为 Γ₀(24) 的 trivial-character functions，位于 Q(x,w)。

这两条恒等式可由有限 exact q-coefficient certificate 证明：右侧的 x-polynomial/w 表达只在两个 x=∞ points 有 poles，总 degree≤4；左侧 eta quotient 的 poles 也在该集合内，各阶≤2。`check_c4_series.py` 检验到 q⁵⁴，远超过 divisor bound，故不是数值猜测。

同时

h·h(w↦−w)=1/4，h⁻¹=(5−9x²−3w)/2。

所以新 gauge

R4=R/h=R(5−9x²−3w)/2

没有新的有限 pole；它仍属于原 full character curve Q(x,r,s)。

定义

U2=R B_C(x²)，U4=R4 B_C(z²)，V=B_E(y)。

它们共享同一齐次 period

F=R A_C(x²)=R4 A_C(z²)=A_E(y)，

并有模表达 U2=F g₃(2τ)、U4=F g₃(4τ)、V=F g₄(3τ)。

## 2. 更低的真实 arithmetic type

z∈x²Z[[x]]，h,h⁻¹,R4∈Z[[x]]。这可直接从 eta q-units、q(x)∈x+x²Z[[x]] 得到。

因此

d_{⌊n/4⌋}²[xⁿ]U4∈Z，d_{⌊n/3⌋}²[xⁿ]V∈Z。

开头

z=x²+4x⁴+20x⁶+116x⁸+740x¹⁰+⋯，
U4=x⁴+8x⁶+4x⁷+(235/4)x⁸+56x⁹+440x¹⁰+583x¹¹+⋯。

假设 G=ρ√3L，ρ∈Q_{>0}，取 H4=V−ρ√3U4。H4 与 θH4 可同用 type (1/3,1/3)，总 slope 2/3。

## 3. 同一个二阶算子，但 scalar differential rank 变成 5

Lx 为旧稿共同 Legendre 算子，仍有 LxF=0。旧 forcing c2=4R/w²，E forcing e=λ′²/[16λ(1−λ)^{3/2}]。

新 forcing 精确为

LxU4=c4=16Rz/w³，
c4=8R(1−3x²)/w³−2c2。

定义 c_s=c4+2c2=8R(1−3x²)/w³。则 c2、c_s、e 分别属于 biquadratic field 的 r-character、s-character、rs-character；均在 Z[[x]]，且在 C(x) 上独立。

所以 H4 的 forcing 为 e−ρ√3c_s+2ρ√3c2，涉及3个不同一维 algebraic differential species。共同 rank 是 5，而不是旧族的4。

可用 basis

H4，θH4，c2，c_s，e。

rank 的证明与旧稿一致：forcing characters 给3维 image；若 H4,H4′ 在这3个 algebraic species 模掉之后不足2维，杀掉 finite monodromy 后，绕 x=−1/3 的非零 forced log² 给一个同时满足 Legendre 二阶和有理一阶方程的非零齐次差，违反有限 pullback 后的 Legendre irreducibility。

基础 CDT type array 为3行 (0,0)、2行 (1/3,1/3)，故

τ_basic=(7+9)·(2/3)/25=32/75≈0.4266667。

这只是合法 arithmetic input，不等于解析预算已过门槛。

## 4. 目标与 bad cusps

原 τ=0 cusp 对应 x=1/3、z=1/3、y=1/8；此时 h=1/2、R4=8/(3√3)。在该 curve 局部参数上，两个 C4/E3 参数都对 cusp 有一阶退化。故在原关系下 H4 真正可去，无新的未知 period。

原始 finite values 是

[B_C−(L/2)A_C](1/9)=−π²/24，
[B_E−(G/2)A_E](1/8)=−π²/16，

因而 H4(τ=0)=π²(ρ/9−1/16)。

按 X₀(24) 的所选 cusp 代表，H4 的主要剩余障碍为：

- 1/2（x=−1/3）：E 有 forced log²；C2、C4 都没有
- 1/3（x=−1）：余下 −(4iρ/3)ζ(2)·F 的 log coefficient
- 1/4（一个 x=∞ lift）：C4 和 E 都非polar，但余下 −iπ²/16·F；旧 C2 在这里有 log²，新族只剩 log
- 1/6（x=1）：E 有 forced log²；C2、C4 都没有
- 1/8（另一个 x=∞ lift）：C4 有 forced log²
- 1/12（非原始 x=0 lift）：余下 iπ²(1/16−2ρ/9)·F；只有形式值 ρ=9/32 才消，此值由初等数值界即可排除为实际 G/(√3L)

这些都是所指定 upper-half-plane continuation 的 cusp 数据；不代表同一 x-fibre 的所有其他 paths/branches 同时可去。

## 5. 无条件可去补偿 D0：确实有用，但不是整数 germ

D0=U4−U2=F[g₃(4τ)−g₃(2τ)]。

它在原 τ=0 cusp 无条件可去，且 D0(0 cusp)=−π²/(18√3)。但 D0∉Z[[x]]，其开头是

D0=−x²−(7/4)x⁴−4x⁵−5x⁶−31x⁷−(345/16)x⁸+⋯。

可用 type d_{⌊n/2⌋}²。

在 x=−1/3 和 x=1，D0 的整条 log² coefficient 函数均为零：对应 C2/C4 的 Eichler functions 在各 cusp 都无 polar part。因此任何固定常数或代数函数乘 D0，都不能抵消 V 在这两处的 forced log²。这个否定不是只比较首项。

## 6. D0 的两个正向用途：增加一个 selected good cusp

### A. 平均 U2、U4，填 τ=1/3

令

Hav=V−ρ√3(U2+U4)/2=H4+(ρ√3/2)D0。

在共同 τ=1/3，

g₃(2τ)=L/2−2i√3π²/27，
g₃(4τ)=L/2+2i√3π²/27，
g₄(3τ)=G/2。

C 两项平均的整个 log coefficient 正好为 L/2；所有项同用 F，且此 cusp 无极化的 log²。因此 Hav 在原 τ=0 以及所选 τ=1/3 continuation 都可去。其 rank仍5，Hav/θHav type回到(1/2,1/2)，基础 τ=16/25=0.64。

### B. 固定 Tate 补偿，填 character deck 的另一个 target lift

仍取 γ=[[5,1],[24,5]]，j=24τ+5。新 C4 的 exact cocycle 是

j g₃(4γτ)+g₃(4τ)=(12τ+3)L。

它的 Tate 项完全为零；边界 g₃(4/5)=g₃(5/6)=L/2 可由有限 cyclotomic sums 精确计算。

结合旧 C2 cocycle 得

D0(γτ)=−D0(τ)−(4i√3π²/9)(6τ+1)F。

而 H4 的正 embedding 在 γ0=1/5 的 target lift 的残余是 −3iπ²F/4。因此定义固定补偿

Hdeck=H4−(9√3/16)D0

即可同时填原 τ=0 与所选 τ=1/5 两个 continuations。新增系数仅是 K=Q(√3) 中固定常数；原 target 不受影响，因为 D0 在那里本已全纯。rank5、type(1/2,1/2)、基础费16/25。

**仍不能宣称负 embedding 可去**：H4 的共轭在 γ transport 后保留 jG·F，D0 只有 Tate cocycle，不能消这个 G-period。也不能因两个 selected character lifts 已好，就把同一 x-fibre 的所有 analytic continuations 都删掉。

## 7. 全纯化和 auxiliary units

新族仍在同一代数曲线，P4/P6 η-units 不新增任何 fielddegree 或 bad locations。θH4、c2、c_s、e 在目标点可能有 poles，应用 CDT 前须统一清除。用 x=z₀(2−3z₀) 解开目标二次分歧后，共乘 (1−3z₀)³ 足以清除所列目标 poles，保 types 和线性独立性；其他 poles 仍必须按实际 map 检查。

与 η-log monomials 的独立性见独立文件 `MIXED_LOG_INDEPENDENCE_ZH.md`；解析 maps 与最终 arithmetic/archimedean budget 尚待完成。

## 重放

- `derive_c4.py`：field reduction、forcing identity 的精确 symbolic check
- `check_c4_series.py` / `C4_EXACT_CHECKS.json`：60阶全部素数 coefficient regression、period 和 degeneration identities
- `cocycle.py` / `COCYCLE_OUTPUT.txt`：新旧 character deck exact constants 与数值 regression
