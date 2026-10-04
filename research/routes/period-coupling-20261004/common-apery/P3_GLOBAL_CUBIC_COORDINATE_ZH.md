# 真正的全局 degree-3 η-unit 坐标，以及 character-sheet 警告

2026-10-03。新输入：在 X₀(24) 上得到全局 degree3、原 base cusp 全 ramified 的整数坐标。其 formal 3-branch trace 有严格分母上界；但 full character cover 上是 degree6，不能自动删掉非cuspidal critical values。

## 1. 最初 P3 与其优化

一个直接破 q↦−q collision 的单位是

P3=η₃⁴η₆⁶/(η₄⁹η₁₂)
  =(1−x)(1+x)³r/(1+3x)，r²=(1−x)(1+3x)。

它的 cusp orders（c=1,2,3,4,6,8,12,24）为

(0,−1,6,−4,3,−4,0,0)，

故坏 cusp c2 是 pole，而 target c1 非零有限。P3 的 character 是既有 χ₁₂，不引入新 field；但在完整 character curve 上 degree18，不能误称 global degree3。

将它与已验证 P4、P6 相乘，得到更好的

P=P3·P4⁻⁵·P6⁻²
 =η₃⁴η₈²η₁₂⁶/(η₄⁴η₆⁶η₂₄²)。

其 exponent vector（d=3,4,6,8,12,24）为

(4,−4,−6,2,6,−2)。

weight、Σde_d、Σe_d/d 均严格为0，且 ∏d^{e_d}=9/4 是平方。所以 P 是 X₀(24) 上 trivial-character modular unit。

## 2. 显式 cubic coordinate

设 w=rs、S=(1+x)s/((1−x)r)、y=(1−S)/8。精确恒等式为

P=(1+x)/2 · [1+w/((1−x)(1+3x))]
 =(1+x+(1−x)S)/2
 =1−4(1−x)y。

因此定义

u=(1−P)/4=(1−x)y。

这一步除4没有产生 arithmetic 费用，因为最后一个表达式严格在 x³Z[[x]]。由 x(q)∈qZ[[q]]、y(q)=t_E(q³)，有

u(q)=q³−q⁴−2q⁶+4q⁷−3q⁸+4q⁹−8q¹⁰+⋯。

显式 degree3 equation 为

(1−3u)x³+u(5−12u)x²+u(8u−1)x+u(4u−1)=0。  (C)

它来自 y=u/(1−x) 与 y(1−4y)=x³/[(1−x)³(1+3x)]，不依赖数值拟合。反过来 x,u 确定 y，再确定 w，故 Q(X₀(24))=Q(x,w) 是 Q(u) 的 degree3 extension。

P 的 pole divisor 是三个 simple poles：c2、c4、c6。因此 global degree 恰为3。原 cusp c24=∞ 上 P−1 恰有 order3（首项−4q³）；degree已用尽，u=0 的全部三枝都来自这个原 base cusp，没有其他 cusp 被遗漏在 u=0 fibre。

对完整 Q(x,r,s) character curve，map degree是6：原 q=0 有 R 正、负两个 lifts，各自 ramification3。以下 local trace 只选原 R≈+1 那个 lift 的三枝。

## 3. 全部 cusp images

按 c=1,2,3,4,6,8,12,24，P 的 orders 为

(0,−1,2,−1,−1,0,1,0)。

对应 u images：

- c1，原 target τ=0：u=1/12（P=2/3）
- c2，x=−1/3：u=∞
- c3，x=−1：u=1/4
- c4，一个 x=∞ lift：u=∞
- c6，x=1：u=∞
- c8，另一个 x=∞ lift：u=1/3（P=−1/3）
- c12，旧 S-flipped x=0 bad lift：u=1/4
- c24，原 base：u=0

由此，旧 forced bad cusp x=−1/3 已推到∞，旧返0 bad cusp也不再与新 u=0 碰撞。P 是 trivial character，所以 R-deck 的两点仍有同一个 u；这个问题没有被坐标选择自动解决。

在 target u=1/12，(C) 分解为

(3x−1)(9x²+7x+2)/36=0。

除 target x=1/3 外，两个 preimages 为

x=(−7±i√23)/18。

它们不属于原 cusps {0,±1,±1/3,∞}，因此是原 differential system 的 ordinary points。这里只是位置上的 normality；specific analytic continuations 仍须从原三枝跟踪。

## 4. 全部 critical values

(C) 对 x 的 discriminant 是

Δ(u)=u²(4u−1)³(576u³+48u²−148u+27)。

u=1/3 只是 polynomial leading coefficient 消失、一个 x-value 经过∞；map 本身在那里 unramified。u=∞ 的三个 poles 都简单，也 unramified。

所以 X₀(24)→P¹_u 的 critical values 恰为

0，1/4，以及 κ₁,κ₂,κ₃（三次多项式 576u³+48u²−148u+27 的根）。

数值为

κ₁≈−0.619856041456931，
κ₂,₃≈0.268261354061799±0.060483414931132i。

它们是非cuspidal branch values。其最小绝对值约0.275，因此在 |u|<1/12 中没有额外 critical value（除 base u=0 的既有三次 ramification）。事实上到 |u|<1/4 也没有它们。

## 5. Formal three-branch trace 的严格 arithmetic input

令 x₁(u),x₂(u),x₃(u) 是 (C) 在原 x=0 的三个 Puiseux branches。它们满足 x_j~ζ₃^j u^{1/3}。由于 (C) 的 leading coefficient 1−3u 是整数 unit，三个 elementary symmetric functions 都在 uZ[[u]]；Newton sums

S_k(u)=Σ_j x_j(u)^k

属于 Z[[u]]，并且 ord_u S_k≥ceil(k/3)。

因此对任意 H(x)=Σa_kx^k∈K[[x]]，local trace

Tr₃ H=Σ_j H(x_j(u))=Σ_{k≥0}a_k S_k(u)

是 K[[u]] 的良定 germ，每个 uⁿ 系数只使用 k≤3n。

具体：

- U4 的 trace 可用 d_{⌊3n/4⌋}² 清除
- V 的 trace 可用 d_n² 清除
- H4=V−ρ√3U4 的 trace 可用 d_n² 清除
- 涉及 U2 的补偿族 trace 可用 d_{⌊3n/2⌋}² 清除

以上是无 normalized 1/3 的 trace；若除3，只增加固定 scalar，不改变指数 type。没有把 x(q) 的可逆整性错误地应用于 u(q) 的 cubic inverse。

## 6. 全局 character monodromy：不能自动忽略 κ

完整 r-field 在 X₀(24) 上是非平凡 unramified double cover。对三个 x-roots，

Π_j r_j²=1/(1−3u)²，

原 local 三枝取 r_j≈+1 时 Π_jr_j=1/(1−3u)。因此 continuation 可以翻转偶数个 r-signs；这不保证全体三枝始终留在最初的 R-positive choice。

`check_p3_monodromy.py` 从 u=.001 出发，逐根连续追踪 x_j 与 r_j，绕三个 κ 各一圈。步数240、480、960给出完全一致的结果：每个被测试 loop 都将其中两个初始 r-signs 翻负。因此非cuspidal critical loops 可能把所取三个 branches 带入另一 character sheet。

**证据等级：**上述特定 loop 的符号报告是稳定数值 continuation，尚非 interval-certified monodromy proof。文件 `P3_MONODROMY_NUMERICAL.json` 完整保存 paths 规则、排列、符号及 refinement 数据。不得把它冒充 exact certification，也不得忽略其警报。

还有纯代数警报：T=Σ_j r_j 满足

(T²−a)²−4b−8T/(1−3u)=0，

a=Σ_j r_j²，b=Σ_{i<j}r_i²r_j²∈Q(u)。

清分母后，该 quartic 的 discriminant 含每个 κ 一次（另有0、1/4及平方 apparent factors）。因此此三枝 algebraic trace 已经存在非cuspidal branching 的可能性，不能只按 cusp images {1/4,1/3,∞} 选择全局 CDT map。

这不否定 formal K-Taylor trace，也不否定所选 target 的局部 overconvergence；它指出从 local trace 到全局 holomorphic continuation 仍有一个真实、需要单独解决的步骤。

## 7. exact certificate 与脚本

- `derive_p3_coordinate.py`：两η-units的exponents、55阶exact identity、cusp orders与values
- `P3_COORDINATE_EXACT.json`：原P3数据；optimized数据见脚本输出
- `check_p3_monodromy.py` / `P3_MONODROMY_NUMERICAL.json`：仅数值 monodromy 警报

优化 P 的 rational/w 表达有严格 finite divisor certificate：候选 poles 仅 x=1、−1/3、∞，总阶粗界≤6，η-side 同集合、阶不超该界；差在 base vanishes≥55，故恒等式成立。随后 cubic equation、map degree、cusp images和discriminant全由 exact algebra 得出。
