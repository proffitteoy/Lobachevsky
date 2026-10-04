# 全部大素数的移动筛与精确延迟 period 修复

2026-10-03。一个新的正向构造及其真实高度账本。前 N jets 的分母可从 exp(2N/3) 降到 exp(O(√N))，而原 period 关系和 target 全阶全纯性仍保持。修复费用被明确推迟到 N 之后，不能遗漏。

## 1. 明确构造

给定 N，令 Z=N/3，

T={p>3:√Z<p≤Z}，Sχ=Σ_{p∈T}χ(p)/p²。

令 D 为严格大于 Z 的最小 2 的幂，因而 Z<D≤2Z。定义

c_N=S_{χ₋₄}−S_{χ₋₃}，

h_N(q)=g₄(q³)−κg₃(q⁴)
 −Σ_{p∈T} [χ₋₄(p)p⁻²g₄(q^{3p})−κχ₋₃(p)p⁻²g₃(q^{4p})]
 +c_N g₄(q^{3D})，

H_N=Fh_N。                                                   (1)

这使用全部大素数，包括 χ₁₂(p)=−1 的 inert primes，并仅增加一个延迟修复 source。源的总数是 O(N/logN)，每个有限 N 都是固定 holonomic germ。

## 2. 前 N jets 的 exp(O(√N)) 共同分母

修复项首阶为 3D>N，因此不影响前 N 系数。对 χ₋₄ 和 χ₋₃ 分别应用精确 Euler identity；任意两个 T 中素数之积 >Z，所以加性筛和全 Euler 乘积的前 N jets 一致。这些 jets 的积分指标 m≤Z 没有 >√Z 的素因子。

因此可用

D_small(Z)=∏_{p≤√Z}p^{floor(log_p Z)}

的平方清掉两个字符的共同前缀分母，再清 κ 的固定分母 B。F、q(x) 和逆坐标都是整数 unit，故

B D_small(Z)² [xⁿ]H_N∈O_K，0≤n≤N。                           (2)

这在全部 embeddings/素理想上成立。

更精确地，Chebyshev θ(u)=O(u) 给

log D_small(Z)=Σ_{j≥1}θ(min(√Z,Z^{1/j}))
 ≤2θ(√Z)+Σ_{3≤j≤log₂Z}θ(Z^{1/j})
 =O(√Z)+O(Z^{1/3}logZ)=O(√Z)。                                (3)

所以 log den_{≤N}(H_N)=O(√N)。这里 (3) 明确计入小素数的高幂，未把它们误删。

(2) 只是移动前缀界。N 固定后令 jet 长度趋无限，固定 Euler 集不能改变永久 type。

## 3. 原 period 条件和真正全阶 target 全纯

在 q→1，所有 gχ(qᵃ) 的径向值是 L(2,χ)/2。式(1)中 E、C 两种 period 的总系数分别为

1−S₄+c_N=1−S₃，qquad 1−S₃。

因此

h_N(1)=(1−S₃)(G−κL)/2。                                    (4)

在原关系 G=κL 下，它严格为0。这里没有新增未知 period，也没有使用 conjugate embedding 上不存在的关系。

每个有限 N 的共同 congruence level 可取 24·lcm(D,∏_{p∈T}p)。D_q²h_N 是这个有限 level 的 holomorphic weight3 Eisenstein form。已审 Bol 桥适用：在 target γz，u=(cz+d)h_N(γz) 的二阶导数有全纯 cusp Fourier 展开；h_N 径向有界且值0，依次迫使 u 的二次项、一次项都为0。乘 F(γz)/(cz+d) 后，H_N 在该指定 cusp 的实际有限覆盖参数中全阶全纯。

因此修复不是只消有限阶 log。另一数域 embedding 的 maps 与范数仍须独立处理，不能由(4)代替。

## 4. 全嵌入 q-disk 范数保持一致

对任意固定 0<R<1，gχ(q)=O_R(q)，绝对值 Euler majorant 收敛。所有 p-source 系数绝对值和被 Σp⁻² 控制，且 |c_N|≤2Σ_{p>√Z}p⁻²。故所有 σ:K→C 下，

sup_{|q|≤R}|σ(H_N)|≤C_{R,σ}，
H_N−H₀→0 在紧 q-disk 上一致。

修复项甚至被 O_R(R^{3D}/√Z) 控制。不能把这直接改名成跨 target 的统一 x-disk/y-disk bound。

## 5. 修复系数的真实算术高度

split p 满足 χ₋₄(p)=χ₋₃(p)，不进入 c_N。每个 inert p∈T 则有差 ±2。对任何这样的 p，

p²c_N≡χ₋₄(p)−χ₋₃(p)=±2 mod p。

其它素数项都 p 整。因此 c_N 的约分后分母精确为

den(c_N)=∏_{p∈T, χ₁₂(p)=−1}p²。                           (5)

只要 T 含 inert prime，c_N≠0。由固定模12素数定理，

log den(c_N)=Z+o(Z)=N/3+o(N)。                              (6)

这是实际约分后分母，不是一个方便的 LCM 上界。其 archimedean 绝对值虽很小，算术高度并没有消失。

## 6. 费用在一个明确的后续系数重现

D 是2的幂，所以 3D 不被 T 中任意 p 整除。取式(1)的 q^{3D} 系数：所有 p-dilate 项都为0；原始 g₄、g₃ 项只有2、3素因子的积分指标；修复项贡献恰为 c_N。因此

[q^{3D}]h_N = c_N + r_N，

其中 r_N 的分母仅含2、3及 κ 的固定坏素数。故这个单系数已经同时取得(5)的全部 inert 大素数分母。

还可把它严谨搬回原 H_N 的 x 坐标。若 p∈T inert 且 p>2√Z，则在次数≤3D≤6Z 内：

- p 自己的原始分母被其 p-filter 精确消除
- 其它 q∈T 的 source 若要含 p 分母，至少需要 integrator p，首阶≥3pq>6Z≥3D
- 修复项在3D以前为0，在3D处有 p⁻² 单位系数

所以3D是 h_N 首个 p 非整系数，赋值恰−2。乘 F 及整数可逆坐标 q(x) 不改变首个非整 coefficient。于是

v_p([x^{3D}]H_N)=−2

对所有充分大的 inert p∈(2√Z,Z] 成立。这一个 x 系数的共同分母理想 log norm 至少是

2Z+o(Z)=2N/3+o(N)。                                       (7)

(7) 已计 K 的两个 embeddings；对应 rational denominator 的 log 为 Z+o(Z)。首个窗口 N 内的高度节省不能未经证明延续到任何需要 3D≤2N jets 的辅助构造。

## 7. 几何与可观测性仍需支付

每个 p-source 的 target fractional Fourier series 至少含一个 primitive 2p character，延迟 E-source 还含 primitive 2D character。非零性可由本目录 Fricke Fourier 恒等式检查：primitive coefficients 的主因子分别是 χ₋₄(p)−(8ρ/3)χ₋₃(p)，它不为0。选取 D 为2幂，使其 characters 不与奇素数 p 的 primitive characters 重叠。

因此真实 target ramification 仍至少含 2D∏_{p∈T}p；各 source 的展开也给这个上界，故它恰等于此值。其 log 为

log ram=N/3+o(N)。

这比 split-only 的 N/6 大一倍。显式 Blaschke 模型显示局部分歧本身不强迫能量指数增长，但 target 填回相对 punctured cover 的导数增益为 ram⁻²，即 exp(−2N/3+o(N))。这与原始两层分母 exp(2N/3+o(N)) 的尺度恰好对应；只是一项精确模型尺度比较，尚非所有全局方法的等式或失败定理。

本构造的实质是：原 period 关系允许以一个高阶 source 修复 inert 筛的 target；算术节省、修复的单一高系数、以及实际几何退化现在都可明确核算。是否存在使用其特殊结构的非零整数辅助数，仍是未闭合步骤。
