# 实际 F-sensitive x-Hankel 的实切割跳跃：固定整段保留、符号反例与 delayed boundary layer

2026-10-03。新研究稿；旧包不改。本文没有证明 Lobachevsky N12，也没有给出 Hankel determinant 的负预算。

## 结果先行

这里得到一个适用于**真正完整 one-witness source**的新引理，而不只适用于它的有限 rational-in-q 代表：

1. 在 inverse cut 的整个开区间 `1<z<3`，jump 有下面 (J) 的显式 elliptic/Lambert 公式。对每个 p≥5，在两个实嵌入下该 jump 都不恒为零，因而其 support 的闭包包含整个 `[1,3]`。原关系 `G=κL` 不让这个实切割的任何开子段消失。
2. 对充分大的 p，指定嵌入的真实 jump 在三个固定内区间依次为负、正、负；共轭嵌入至少在两个固定内区间异号。此结论不依赖把 cover-holomorphy 误认成 x-plane 单值性。
3. 任意 Hankel shift 或减去任意 polynomial in x 都保留这段正实区间上的变号。因此通常的正 Markov measure/Gram determinant 路线不能直接用于实际对象。允许再乘一个变号 spectral polynomial 则是另一种辅助对象，必须支付对应 Christoffel determinant，而本文没有排除它。
4. 有限代表减去唯一主-log background `C_p F` 后，仍有显式非零 `1/(log Q)^2` 项，jump 为 `1/(log|Q|)^3` 级。该 background 有无限 Hankel rank，不能作为免费有限-rank 更新丢掉。

## 1. 对象与量词

沿冻结包定义 `N=6p², Z=2p², D>Z` 为最小 2 幂，`p∤6B`，以及

`h_p(q)=E₄g₄(q³)−κE₃g₃(q⁴)+c_p^rep g₄(q^{3D})`,

`H_p(x)=F(x)h_p(q(x))`, `c_p^rep=A₃−A₄`。

有限代表单独记作

`R_p(q)=Σ_(m=1,p,p²) [u_m q^{3m}/(1+q^{3m})−κ v_m q^{4m}/(1+q^{4m})]`,

其中 `(u₁,u_p,u_{p²})=(1,χ₋₄(p)/p²,1/p⁴)`，`(v₁,v_p,v_{p²})=(1,χ₋₃(p)/p²,1/p⁴)`。

`Ĥ_p=F R_p(q(x))` 与 `H_p` 只有前 N jets 必然相同；它们的全局函数和 target 奇性不同。相同 jets 足以使这里所关心的 s×s Hankel 完全相同，其中 `s=3p²+1`，但不能把其中一个的全局解析性质赋给另一个。

baseline 记为 `R₁(q)=q³/(1+q³)−κq⁴/(1+q⁴)`，它并不是 p=1 的 moving family。

## 2. 整个正实 cut component 的精确 jump

使用已认证共同 Legendre 参数

`λ(x)=16x³/[(1−x)³(1+3x)]`, `F(x)=(2/π) K(λ(x))`。

本稿 `K(m)=∫₀^{π/2}(1−m sin²θ)^{-1/2}dθ` 使用 **parameter m**；DLMF 使用 modulus，换算为 `m=k²`。在 `1/3<x<1`，有 `1<λ<∞`，且 λ 严格递增。令

`a(x)=2K(1/λ)/(π√λ)>0`, `b(x)=2K(1−1/λ)/(π√λ)>0`,

`v=πab/[3(a²+b²)]`, `φ=πb²/[3(a²+b²)]`。

从上半 x-plane 到达该 interval 的 boundary branch 严格满足

`F₊=a+ib`, `6τ₊=ib/(a+ib)`, `q₊=exp(−v+iφ)`。

下侧是复共轭：`F₋=a−ib`, `q₋=conj(q₊)`。这里不是未经检查的 principal branch 替换：从 `0<x<1/3` 的 `6τ=iK(1−λ)/K(λ)` 沿 λ 上半平面连续延拓，并用 reciprocal-modulus formula，得到这三个等式。特别

`τ₋=τ₊/(1−12τ₊)`, `F₋=(1−12τ₊)F₊`。

这是同一整个 cut component 上的真实 monodromy matching。

设 `g_p(z)=H_p(1/z)/z`，定义局部 Cauchy density 的约定为

`ω_p(z)=−[g_p(z+i0)−g_p(z−i0)]/(2πi)`。

因为取倒数交换上下侧，对整个 `1<z<3`，`x=1/z`，精确有

`ω_p(z) = Im[(a+ib)h_p(e^{−v+iφ})]/(πz)`。             **(J)**

该式只是 boundary jump，不预先假设 whole cut 上已有有限实测度的 Cauchy 表示；若那种表示成立，其在这个区间的 absolutely continuous density 必须等于 (J)。

对于有限代表，把 `h_p` 换成 `R_p`，令其六项写成 `Σ_d w_d q^d/(1+q^d)`，则 (J) 完全化为实初等式

`ω̂_p(z) = (πz)⁻¹ Σ_d w_d [a r_d sin(dφ)+b(r_d cos(dφ)+r_d²)]/[1+2r_d cos(dφ)+r_d²]`,

`r_d=e^{−dv}`。                                             **(J-fin)**

分母严格正，因为 `v>0`。两式沿开区间 real-analytic。

## 3. baseline 的严格符号，不靠数值扫描

令 `y=b/a>0`。从 `x=1/3` 到 `x=1`，y 从 0 单调走到 ∞。此时

`v=πy/[3(1+y²)]`, `φ=πy²/[3(1+y²)]`。

定义单个 d-term 的归一化密度

`T_d(y)=r[sin(dφ)+y cos(dφ)+yr]/[1+2r cos(dφ)+r²]`, `r=e^{−dv}`。

baseline 的密度符号等于 `T₃(y)−κT₄(y)`。

### 3.1 原关系提供的粗而严格 κ 区间

在指定嵌入，`κ=G/L`。交错级数给 `8/9<G<1`。对 `L=Σ_(n≥0)[(3n+1)⁻²−(3n+2)⁻²]`，首项给 `L>3/4`；余项由递减函数 f(n) 的 integral bound 给

`L<3/4+(1/16−1/25)+(1/3)(1/4−1/5)=947/1200<4/5`。

因此 `10/9<κ<4/3`。共轭嵌入是 `−κ`，不另假称它满足原 period relation。

### 3.2 近 target：指定嵌入负，共轭正

对每个固定 d，`T_d(y)=y/2+O_d(y³)`。故

`T₃−κT₄=(1−κ)y/2+O_κ(y³)`。

指定 κ>1 时为负，替换 κ→−κ 后为正。

### 3.3 一个固定内部点严格为正

`y=1` 等价于 `λ=2`，其 x 是 `(1/3,1)` 内的唯一根 `3x⁴+6x²−1=0`，因此 `x²=−1+2/√3`。

令 `u=e^{−π/2}`, `v₀=e^{−2π/3}`，则

`T₃(1)=u(1+u)/(1+u²)`,

`T₄(1)=v₀[(√3−1)/2+v₀]/(1−v₀+v₀²)>0`。

使用 `1/5<u<1/4`, `v₀<1/8`, `√3<7/4`，得到

`T₃(1)>16/85`, `T₄(1)<1/14`。

所以在 `|κ|<4/3` 下，指定嵌入的 baseline 至少大于

`16/85−2/21=166/1785>0.09`；共轭更大。

### 3.4 近 x=1：两个嵌入都为负

对于 d=3m、m 奇数，`q₊^d→−1`，直接展开得到

`T_(3m)(y)=−y²/(πm)+O_m(y)`。

对于 d=4m、3∤m，`q₊^d→exp(4πim/3)≠−1`，只有 `T_(4m)(y)=O_m(y)`。

因此 baseline `T₃−κT₄=−y²/π+O_κ(y)`，两个嵌入均负。baseline 在三个固定内点可选出负、正、负；共轭可选出正、负。

同一计算对每个固定 p 的有限代表给

`Σ_d w_dT_d(y)=−(y²/π)[1+χ₋₄(p)/p³+1/p⁶]+O_(p,κ)(y)`，

前面的方括号严格正。而近 target 的主系数为

`C_p = [(1+χ₋₄(p)/p²+1/p⁴)−κ(1+χ₋₃(p)/p²+1/p⁴)]/2`。

对 p≥5，前两个括号的比值小于 `13/12<10/9`，所以指定嵌入 `C_p<0`；共轭 `C_p>0`。有限代表本身因此在每个 p≥5 都具有上述变号。

## 4. 从有限代表推进到真正完整 source

这是 main moving-family lemma 的关键量词。任取固定 compact interval `I⊂(1,3)`，在整个 I 上有

`|q₊|=|q₋|≤r_I<1`。

筛后 integrator 指标除 m=1 外，均至少为 p。直接对 retained Lambert sum 作绝对值估计，不展开指数多个 Euler divisors，得到对 `|q|≤r<1`

`|h_p(q)−R₁(q)| ≤ (1+|κ|)r^{3p}/[p²(1−r³)²]+4r^{3D}/(1−r³)²`。   **(U)**

这里 `|c_p^rep|≤4` 来自绝对收敛 Euler product；常数与 p 无关。于是

`sup_I |ω_p−ω₁| = O_(I,κ)(p⁻² r_I^{3p}+r_I^{3D}) →0`。         **(UC)**

完全相同的论证也给 `ω̂_p→ω₁`，以及 full source 与 finite representative 在每个固定 I 上的指数小差。这是合法的 boundary estimate，因为 I 的上下 boundary images 都在真正的 |q|<1 内；没有穿过 unit circle。

因此第 3 节选定三个固定点后，可选三个固定小区间，指定嵌入的真实完整 `ω_p` 对所有充分大的 p 在上面分别负、正、负。共轭同理至少有一次变号。

此外，内部点 `y=1` 的 positivity 对**每个 p≥5**都成立，而无需等 p→∞：在该点 `r³=u<1/4`，(U) 乘 `|F₊|/a=√2<2` 后的扰动小于 0.001，远小于 `166/1785`。因为 `ω_p` 在连通区间 `(1,3)` real-analytic 且在该点非零，它不可能在任何开子区间恒为零。因此其非零集合的闭包是整个 `[1,3]`。这不等于证明所有复平面 admissible cuts 都必须包含该实区间；这里只确定当前真实 branch 的 real-cut jump support。

### 稳健的正性阻挡

若使用 `c_(n+k)` 的 Hankel shift，其候选实 density 是 `z^kω_p(z)`，在 `(1,3)` 上因子为正，不能改变变号。

若减去任意 polynomial `P(x)`，其 inverse transform `P(1/z)/z` 在 `(1,3)` 没有 jump，所以也不能修复变号。这个结论比 `c₀=0` 导致无正 measure 更强，不会被删去有限开头系数绕开。

若另乘变号 polynomial W(z)，则确可能改变符号；但新 moments 是旧 moments 的非平凡线性组合，Hankel determinant 发生 Christoffel-type 变换，不是同一实际 determinant 的正 Gram 表示。本文不证明这种新辅助对象不可能有用。

## 5. 有限代表的精确 universal background subtraction

以下只对 `Ĥ_p`，绝不套给 full source。设 `t=−log q`，`Q=exp(−π²/(6t))`，`A(Q)=θ₃(4z_mod)²`，`Q=e^{2πiz_mod}`。已认证 Fricke identity 为

`F=πA/(3t)=−(2/π)A log Q`, `x=1/3−(4/3)Q²+O(Q⁴)`。

因 `q^d/(1+q^d)=1/(1+e^{dt})`，定义 `S_j=Σ_d w_dd^j`，精确 Taylor 展开给

`R_p(e^{−t})=C_p−S₁t/4+S₃t³/48−S₅t⁵/480+⋯`，

`Ĥ_p−C_pF = A[−πS₁/12+πS₃t²/144+O_(p,κ)(t⁴)]`。

特别

`S₃=27(1+χ₋₄(p)p+p²)−64κ(1+χ₋₃(p)p+p²)`。

指定 `10/9<κ<4/3` 时 `S₃<0`，共轭时 `S₃>0`，所以均非零。设 `L_Q=log Q`，则减背景后的第一个非全纯项为

`A · [π⁵S₃/(5184 L_Q²)]`。                             **(B)**

在 `x>1/3` 的上侧，`Q=−ir`, `L_Q=T−iπ/2`, `T=log r<0`，而 A 为实数。对应 inverse density 为

`ω̂_p−C_pb/(πz) = [π⁵S₃A/(5184z)] T/(T²+π²/4)² + O_(p,κ)(|T|⁻⁵)`。

因此主项是非零的 `const·T⁻³`。去掉 logarithmic F background 仍没有去掉 endpoint 或有限分歧后的 monodromy；`1/log²` 不是 Puiseux-holomorphic 项。

两个必要限制：

- 这是先固定 p 再趋 endpoint 的展开；要求最大 `d|t|` 小，即 `|log Q|≫p²`。不能对角地把它当成 p-uniform whole-cut estimate
- `C_pF` 的 Hankel rank 无限，因为 F 非有理。减去它会改掉同一实际 Hankel，不能免费应用 finite-rank determinant lemma

## 6. 原 period relation 实际作用在哪里

关系确实给 `h_p(1)=A₃(G−κL)/2=0`，并给完整 source 在指定有限 cover 参数中的 target holomorphy。这与 (UC) 和 full-cut persistence 完全兼容，因为 convergence 到 baseline 只在固定 compact 上统一，绝不统一到 target。

更具体，Euler products 绝对收敛，p→∞ 时

`A₃→1/L`, `A₄→1/G`, `c_p^rep→1/L−1/G`。

在原关系下，delayed term 在 q=1 的极限值为

`c_p^rep G/2→(κ−1)/2`，

恰补偿 baseline `R₁(1)=(1−κ)/2`。它在每个固定 |q|≤r<1 上指数消失，却在 q=1 保留非零值。其自然 q-boundary layer 是 `−log q=O(1/D)`，经 target cusp 映射变成 `|x−1/3|≈exp(−const·D)` 的极薄区域。

这里的 layer 描述不是 determinant 渐近或 whole-cut total variation 界。它精确说明为什么消掉 target log 可以只靠 N-jet 不可见的 delayed correction，而不迫使任何固定 cut 子区间的 jump 消失。

## 7. 对下一步负预算的明确接口

已经得到：真实对象、真实 cut 的全 component jump、两个嵌入、fixed-compact uniform bound，以及不能靠 shifts/polynomial backgrounds 修复的正性反例。

仍没有得到：whole-cut signed-measure 的总 variation 一致控制、determinant 的下界或负上界、随 p 收缩到 cusps 的一致估计，或经变号 spectral polynomial 改造后所需 Christoffel determinant 的可控非零性。

因此不应再把“原关系消 target log”当作将 cap `[−3,3]` 降低的证明。若继续走 spectral 路线，真正剩下的是精确 signed cancellation / indefinite orthogonal-polynomial mechanism，而不是正 measure 的免费 Heine/Selberg 估计。

## 文献与复核

- Don Zagier, *Integral solutions of Apéry-like recurrence equations*, §§5–6：原 modular/Eichler integral 归一化及两种 period。https://people.mpim-bonn.mpg.de/zagier/files/tex/AperylikeRecEqs/fulltext.pdf
- NIST DLMF 19.7.2–19.7.3：complete elliptic integrals 的 imaginary/reciprocal modulus connection；特别注意上下 half-plane 的符号。https://dlmf.nist.gov/19.7
- NIST DLMF 20.9、23.15：theta、elliptic nome 与 modular lambda 的定义/归一化。https://dlmf.nist.gov/20.9 ；https://dlmf.nist.gov/23.15
- 本目录 `check_jump_identities.py` 仅作轻量 exact identities 与明确标注的数值 regression；证明依赖上述全阶推导，不扫描大 determinant。
