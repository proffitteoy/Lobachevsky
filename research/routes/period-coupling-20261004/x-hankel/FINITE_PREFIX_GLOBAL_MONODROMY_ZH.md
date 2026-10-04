# 有限前缀代表的全局 monodromy 与最小 cut 容量

2026-10-03。新稿。研究对象是保留一个见证素数的实际 x-Hankel；旧包不变。下面的全局定理只约束有限 rational-in-q 代表，明确不冒用于具有相同有限 jets 的完整 moving source。

## 1. 对象与已证几何输入

使用既定归一化

x(τ)=η(2τ)²η(12τ)⁴/[η(4τ)⁴η(6τ)²]，q=e^{2πiτ}，F(τ)=θ₃(6τ)²。

x 是 X₀(12) 的 degree-one Hauptmodul。Γ₀(12)/{±I} 无椭圆元，六个 cusp 的 x 值为 0, ±1/3, ±1, ∞。F 是该群的 weight-one modular form，

F(γτ)=χ₋₄(d)(cτ+d)F(τ)。                              (1)

F 在上半平面不为零，q=0 的 Fourier 常数项为1。x=0 对应∞ cusp，稳定子 Γ∞={τ↦τ+n:n∈Z}。这些事实亦可从 θ² 的标准 weight-one 变换及既有 eta divisor 证书独立核验。

令 R(q)∈C(q) 非零，在0全纯且 R(0)=0，定义基点 germ

f_R(x)=F(τ(x))R(q(x))。

对 one-witness 家族，R=R_p 是精确六项式

R_p(q)=q³/(1+q³)−κq⁴/(1+q⁴)
 +p⁻²[χ₄(p)q^{3p}/(1+q^{3p})−κχ₃(p)q^{4p}/(1+q^{4p})]
 +p⁻⁴[q^{3p²}/(1+q^{3p²})−κq^{4p²}/(1+q^{4p²})]。

它与完整 H_N 在 x=0 的前 N=6p² jets 完全相同，故给出同一个实际 x-Hankel，而不是另一个 determinant。

## 2. 精确稳定子定理

**定理。** f_R 的 modular monodromy 稳定子恰为 Γ∞。

**证明。** Γ∞ 保持 q 与 F，故包含在稳定子中。反过来，假设 γ 的 c≠0 且保持 f_R。由 (1)，在上半平面有恒等式

R(e^{2πiτ})=χ₋₄(d)(cτ+d)R(e^{2πiγτ})。                (2)

令 w=(cτ+d)⁻¹，ζ=e^{2πia/c}。行列式 ad−bc=1 给

e^{2πiγτ}=ζ exp(−2πiw/c)。

因为 R 有理，R(ζ exp(−2πiw/c)) 在 w=0 为非零 meromorphic germ：ζ exp(−2πiw/c) 非常数，不能把非零有理函数拉回成零。因此右边等于 Cw^{j−1}(1+O(w))，某个整数 j 和 C≠0。沿 τ=iT、T→∞，它有非零的幂次主项。

左边因 R(0)=0 为 O(e^{−2πrT})，其中 r=ord₀R≥1，与任何非零幂次主项不相容。故 c=0。在 Γ₀(12) 中这正是 Γ∞，且中心符号由 (1) 的字符抵消。证毕。

这里允许 R 在 ζ 处有零或极点，均由整数 j 覆盖；没有遗漏通过零点消掉 F 主 log 的特殊情形。对当前 R_p，其最初 q³ 系数为1，所以定理对两个实嵌入都适用，不需要原 period 假设。

## 3. 从稳定子到全局 cut 连通性

考虑 reciprocal germ g_R(z)=f_R(1/z)/z 于 z=∞。五个有限 cusp 位置是

A={−3,−1,0,1,3}。

每个位置的 peripheral monodromy 不是 Γ∞，故都是真正 branchpoint。设紧集 K 使 g_R 在无穷远分支的外域单值全纯。先填 K 的有界互补分支；这不改变对数容量，也不改变外域。

**拓扑引理。** 若某这样的 full compact 的不同连通分支分别包含 A 的非空部分，则其外域存在一条简单闭曲线，绕 A 中某个非空真子集一次，对其余点绕数为零。

可先用紧集分支的 clopen 分离取得正距离分割，再用有限方格邻域的外边界构造该曲线。与 branchpoints 无关的额外 compact 分支可以忽略。若某些点原先落在一个分支包围的孔中，填孔后已经归入同一分支。

Γ₀(12)/{±I} 是六 punctured sphere 的基本群。取五个有限 cusp 的 peripheral classes 作 H₁ 的基；基点 cusp 的 class 是其负总和。上面简单曲线的 class 是一个非空真子集的 0/1 指示向量，绝不等于基点 peripheral class 的整数倍。因此它的 monodromy 不属于 Γ∞，由 §2 不可能保持 g_R。

故 K 的某个连通分支必须同时包含全部 A，特别包含 −3、3。

## 4. 该代表的最小容量恰为 3/2

任一连通紧集含 −3、3，其实轴投影包含 [−3,3]。正交投影不增加 transfinite diameter，故

cap K ≥ cap[−3,3]=3/2。

反向，[−3,3] 本身是合法 cut：既有主分支 q(x) 在 C\((−∞,−1/3]∪[1/3,∞)) 单值且 |q|<1，F 同域全纯；R_p 在 |q|<1 无极点。因此对当前六项代表，最小 admissible-cut 容量确为 3/2。

这是对所有 admissible compacts 的全局结论，强于只计算某个自然 cut；它没有声称实际 Hankel 必然正增长。复的或变号测度仍可能产生巨大抵消，capacity 上界不是 determinant 下界。

对一般 R，若它在 |q|<1 有极点，§§2–3 与 cap≥3/2 仍成立；cap=3/2 的反向只在此类额外极点不存在时使用。

## 5. 为什么不能把定理套到完整 moving source

完整 H_N=Fh_N 的 h_N 是有限 Euler operators 作用于 Eichler/Lambert germs 再作延迟 period 修复，并非有理 q 函数。其 root-of-unity asymptotic 包含非零 Fourier 指数小量，§2 的 meromorphic-in-w 论证不成立。

尤其在关系 G=κL 下，指定 target 的适当 peripheral power 确实固定完整 H_N；有限代表 F R_p 却不被任何非基点 parabolic power固定。二者相同的前 N jets，不能决定其 monodromy 稳定子。

因此下一步若要胜过 3/2 的 cut 门槛，必须使用完整 H_N 的全球 period cocycle 或别的真实抵消机制，而不能仅把六项有限代表的 local target 改名为可填。

## 6. 不丢 F 的精确二变量 Hankel 接口

设 X(q)=x(q)，U(q)=X(q)F(q)，H(x)=F(x)h(q(x))。H 的 Hankel kernel 是

K_H(x,y)=[xH(x)−yH(y)]/(x−y)=Σ_{i,j≥0}c_{i+j}x^iy^j。

令 C_s 为 substitution x=X(q) 在次数<s 的下三角矩阵。X(q)=q+… 故 det C_s=1。于是实际 principal Hankel determinant 严格满足

det(c_{i+j})_{0≤i,j<s}
 =det([q^ir^j]{[U(q)h(q)−U(r)h(r)]/[X(q)−X(r)]})_{0≤i,j<s}。 (3)

这是 congruence C_s H_s C_sᵀ，不是把 F 乘法或非线性坐标变换误当普通 q-Hankel 不变性。(3) 明确保留了 universal divided-difference kernel 1/[X(q)−X(r)] 与 gauge U，今后的谱或核分析可以从这一份同一 determinant 出发。

## 核验来源

weight-one theta 的变换使用 NIST DLMF §20.7(viii) 的生成元公式，平方后再作 τ↦3τ；椭圆 period 与 nome 的归一化可对照 DLMF §§19.7、20.9。原 source modular 归一化使用 Zagier, Integral solutions of Apéry-like recurrence equations, §6。

https://dlmf.nist.gov/20.7.viii
https://dlmf.nist.gov/19.7
https://people.mpim-bonn.mpg.de/zagier/files/tex/AperylikeRecEqs/fulltext.pdf
