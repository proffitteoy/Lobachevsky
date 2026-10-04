# 实际 F 的 twisted parity、整 gauge 新辅助与双嵌入精确 pencil

2026-10-03。独立正向研究；旧稿不改。不证明原 N12 关系，也未得到强反共振或负预算。

## 结果先行

1. 实际 F 不是偶函数。标准 q=e^(2πiτ) 下 F=θ₃(6τ)²=1+4q³+4q⁶+…，实际 H 的 c₇=39−4κ（p≥5），所以原 Hankel 的 odd crossblock 并不独立于κ。
2. 除以整 unit R=√((1−x)³(1+3x)) 后，得到合法新辅助 J=H/R，F/R=A_C(x²) 偶。该新辅助保留完整清分母及 p⁴首坏项；其 κ-independent odd crossblock B 本身全阶非零，v_𝔭(det B)=−4k，k=(3p²+1)/2。
3. B 不能当正定块。去掉 x³ 后的最初 folded moments 是 1,9,72，二阶 minor=−9。更强地，有限实际 representative 的 folded odd spectral density 在正区间(1,9)必变号，任何 Hankel shift 都不能修复。
4. 可进一步构造 parity-symmetrized 新辅助 Kκ=O−κC，保留同清分母/首坏项，且 K_{−κ}(x)=−Kκ(−x)。由于 n=3p²+1 为偶数，两个嵌入的 Hankel determinants **严格相等**，在 κ=ρ√3、ρ∈Q 下该 determinant 属Q。其同尺寸 determinant 有下面 (12) 的 κ²-pencil 全阶公式。
5. 这些是具体的新辅助与精确关系；不是正定性或定量下界。两个最自然 folded scalar weights 都有负的二阶 minors，而 κ²-pencil 在 archimedean 处仍须控制真实近共振。新辅助改变 target continuation，原 source 的 period 消 log 不会自动继承。

## 1. 归一化与最低项反例

令

D(x)=(1−x)³(1+3x)=1−6x²+8x³−3x⁴，R(x)=√D(x)，R(0)=1。

冻结共同曲线恒等式为

F(x)=R(x)A_C(x²)，A_C(t)=1+3t+15t²+93t³+639t⁴+… 。    (1)

x(q)=q−2q³+3q⁵−…，因此 q(x)=x+2x³+9x⁵+… 为奇函数。不过 R 非偶，F=1+4x³+24x⁵+4x⁶+… 也非偶。theta convention 可独立核对：θ₃(w)=Σ exp(πin²w)，所以 θ₃(6τ)=1+2q³+…；不可把它换成 θ₃(12τ)。

对 p≥5，额外 witness 项从 degree15 起，所以

[x⁷]F(q³/(1+q³)−κq⁴/(1+q⁴))=39−4κ。                 (2)

这已经反驳原 actual Hankel odd block 独立κ，而无须任何大阶计算。

真实 twisted involution 则为

(TH)(x)=R(x)H(−x)/R(−x)，T²=1。                       (3)

因为 D(−x)/D(x)=1−λ(x)，F(−x)/F(x)=R(−x)/R(x)=√(1−λ(x))，在基点选1的根。(3) 位于同一个已知有限 algebraic cover。它是 germs 的真实 involution，**不是**已证明的有限 Hankel congruence。乘 algebraic unit 不一般保持 Hankel determinant；例如 polynomial x³ 的 Hankel 有有限 rank，而 Rx³ 非有理，故无限 Hankel rank。也不可能对所有 sources 有一个 uniform finite-rank correction 来填平这项差别。

## 2. 免费整 gauge 的准确算术意义

写 M(t)=Σ M_jt^j 为 Motzkin series，满足 M=1+tM+t²M²，M_j∈Z。其标准根式直接给

√(1+2x−3x²)=1+x−2x²M(−x)。                            (4)

于是 R=(1−x)√(1+2x−3x²)∈1+xZ[[x]]，形式逆 R⁻¹ 也 integral。因此定义 J_p=H_p/R 不增加任何逐项清分母，且 degree0 gauge 系数1保持首个坏 p-adic 系数不变。

finite representative 与 full source 原来前 N jets 相同；乘同一个 R⁻¹ 后前 N jets 仍相同。因此下面 J 的 determinant 有真正完整 source J_p 作代表，但这是**一个新 determinant**，不与原 Δ_p^x 混同。

记

E_p(q)=Σ_(m=1,p,p²)u_m q^(3m)/(1+q^(3m))，
C_p(q)=Σ_(m=1,p,p²)v_m q^(4m)/(1+q^(4m))，
u_m=χ₋₄(m)/m²，v_m=χ₋₃(m)/m²。

因为 m 奇，逐项严格有

(E_p)_odd=Σu_m q^(3m)/(1−q^(6m))，
(E_p)_even=−Σu_m q^(6m)/(1−q^(6m))。                  (5)

A=A_C(x²) 偶，C_p(q(x)) 偶，所以

Jκ=V−κC+O，
V=A(E_p)_even，C=AC_p，O=A(E_p)_odd。                 (6)

V,C 偶，O 奇且不含κ。以下同尺寸矩阵全都只读 degree≤N jets，故 (5) 可在 finite representative 中使用。

## 3. κ-independent crossblock 本身严格非零

n=3p²+1=2k，a=3p²=2k−1。把 J 的 monomial indices 按偶后奇排列，实际新 Hankel 为

Mκ=[[Aκ,B],[B,Dκ]]，
Aκ=(j_(2i+2j))，Dκ=(j_(2i+2j+2))，B=(j_(2i+2j+1))，0≤i,j<k。 (7)

B 来自 O，完全独立κ，且为对称 Hankel。

在任一 𝔭|p，p∤6Bκ-denominator，所有 p⁴j_l 均 integral。p⁴j_l≡0 对 l<a，而 p⁴j_a≡1。故 p⁴B 在 i+j<k−1 处为0，在 i+j=k−1 处为1。倒序一侧后为 triangular unit matrix，所以

det B≠0，v_𝔭(det B)=−4k。                            (8)

这是全阶反对角证明，无须扫描随 p² 增大的 determinant。p⁴ 同样清除 (6) 三个分量的 witness 分母；若 bκ algebraic integral，则 (bp⁴)^n det Mκ integral，与原 finite-jet 清分母一致。

因 B 可逆，交换两组 block columns 再 Schur，得到精确公式

det Mκ=(−1)^k(det B)² det[I−B⁻¹DκB⁻¹Aκ]。             (9)

这不需要 Aκ 或 Dκ 可逆。两个 embeddings 的乘积含 (det B)^4 乘两个明确耦合 determinants。B 的 p-adic 非零不提供它的 archimedean 大小下界。

## 4. odd block 的正性严格排除，不靠 sampled signs

由 q=x+2x³+9x⁵+… 和 A=1+3x²+15x⁴+…，p≥5 时

O=x³+9x⁵+72x⁷+… 。

因此原 crossblock 左上 [[0,1],[1,9]] 有 determinant−1；自然去掉 x³ 后 folded sequence 的左上 [[1,9],[9,72]] 有 determinant−9。两个都 indefinite。

还能排除任意 shift 后的正 scalar measure。沿 x∈(1/3,1)，使用已认证 boundary branches F₊=a+ib，a,b>0，令 η=b/a，

u=πη/(1+η²)，v=πη²/(1+η²)，q₊³=e^(−u+iv)。

此区间 R>0。第 m 项 O 的 upper-side imaginary part，除正因子 a/(2R)，恰为

L_m(η)=[cosh(mu)sin(mv)+ηsinh(mu)cos(mv)]
        /[sinh²(mu)+sin²(mv)]。                       (10)

直接展开给

L_m(η)=2/(πm)+O_m(η²)（η→0），
L_m(η)=−η²/(πm)+O_m(1)（η→∞，m奇）。

后式只用 mv=mπ−mπ/η²+O(η⁻⁴)、mu=mπ/η+O(η⁻³)。三项带权和的主系数均包含

Σu_m/m=1+χ₋₄(p)/p³+1/p⁶>0。

所以它在同一正实 branch component 两端严格异号。令 W(y)=O(√y)/y^(3/2)，其 inverse-folded transform 在 z∈(1,9)的 candidate density 等于 Im O₊(1/√z) 乘一个严格正实因子。因而该 density 必变号。任何 Hankel shift 都仅乘 z^r>0，不能修复。此论证不需要先假设正测度存在；若有正 Markov 表示，其 jump 必与这个真实 jump 相等，已矛盾。

## 5. 更强 parity-symmetrized 新辅助：两嵌入 determinant 相等

把 (6) 的 E-even 项 V 明确删除，定义

Kκ=O−κC。                                             (11)

这是进一步的新辅助，不是原 J 的 congruence。它仍 integral-gauge/type-compatible，p⁴首坏项位于 a 而首项1；因此原反对角证明也给其 n阶 Hankel 非零及 v_𝔭=−4n。

由 O 奇、C 偶，K_{−κ}(x)=−Kκ(−x)。若 P=diag(1,−1,…)，则 Hankel matrices 满足 M_{−κ}=−PMκP。n 偶，故 det M_{−κ}=det Mκ。在当前 κ=ρ√3，ρ∈Q 的二次域设定下，det Mκ 属Q、norm=(det Mκ)²。

按同一偶/奇排序，令 C0=(c_(2i+2j))、C1=(c_(2i+2j+2)) 为 C 的两个 even blocks，便得到

Mκ=[[−κC0,B],[B,−κC1]]，

det Mκ=(−1)^k(det B)² det[I−κ²B⁻¹C1B⁻¹C0]。           (12)

另有具体的 p-adic pencil 证书。置 B′=p⁴B、Cj′=p⁴Cj，Jrev 为倒序矩阵。在模𝔭下 U=Jrev B′ 为 upper triangular unit，C0′在 i+j<2p² 时为0，C1′在 i+j<2p²−1 时为0。因此 B′⁻¹C0′的非零项只可能在 j−i≥(p²+1)/2，B′⁻¹C1′只可能在 j−i≥(p²−1)/2。两者皆 strictly upper triangular，且 T=B⁻¹C1B⁻¹C0 在𝔭处 integral、模𝔭为 nilpotent。特别 det(I−κ²T)≡1 (mod𝔭)。这是 (12) 中 residual 非零的独立精确证书，仍不是 archimedean 下界。

(12) 是具体的 κ²-pencil，且所有矩阵除κ外皆有理。它把两个 embeddings 的相关性完全显式化。可是 C/y² 的最初 folded coefficients 为1,11,98，minor=98−121=−23，因此 C 的自然 shifted functional 也不是正的。不能凭 (12) 声称 product spectrum 在负半轴，或 det(I−κ²T)≥1。

一般的 rational symmetric block 数据甚至可以使这种 pencil 在指定 κ² 有根。当前 p-adic anti-diagonal 排除了 exact zero，却没有给 archimedean distance-to-resonance。将 (12) 误写为正 Gram determinant，会丢掉这项真实问题。

## 6. 仍需的具体输入与用途边界

- J 保留完整 one-witness source 的 period-dependent target continuation（再精确除以 R）；在 target x=1/3，R非零，所以这里的局部全纯性不受该 gauge破坏。但其它 R零点的全球估计必须重新支付
- K 删除 V 后改变 target behavior；V 自身有 cusp poles/logs，因此 K **不能**直接继承原 G=κL 消 log
- (8) 提供可逆 crossblock，(9)、(12)提供比笼统两嵌入 norm 更具体的 algebraic coupling，但未压缩到固定维，也没有得到 exp(−cn²) 抵消的排除定理
- 如果继续这条新辅助线，应直接研究 (12) 中具体 operator T=B⁻¹C1B⁻¹C0 的谱位置/特定距离界，或选择可严格证明正性的另一个 arithmetic-compatible gauge/source。这里两个最自然 scalar positive-weight候选已经由全阶 jump 和精确 minors排除

## 来源与复核

- 冻结共同曲线：`../../common-apery/COMMON_APERY_GERM_ZH.md` §2，给 (1)、x(q)、原 C/E归一化
- 冻结 theta convention：`../../wronskian/EULER_SIEVE_TARGET_RAMIFICATION_ZH.md` §1，明写 θ₃(w)=Σexp(πin²w)
- [NIST DLMF 20.2](https://dlmf.nist.gov/20.2)，标准 theta Fourier definitions；[20.7.E14](https://dlmf.nist.gov/20.7.E14)，theta squares duplication，可独立拆分 F 的偶/奇部分
- [Zagier, Integral solutions of Apéry-like recurrence equations](https://people.mpim-bonn.mpg.de/zagier/files/tex/AperylikeRecEqs/fulltext.pdf)，§§5–6，原 Apéry 与 Lambert输入
- 本目录 `check_twisted_parity.py` 只核小阶确切 coefficients、2阶 minors、block determinant恒等式和明确 endpoint limits；不是大 Hankel determinant实验。全 p 结论来自 (5)、(8)、(10) 的全阶证明
